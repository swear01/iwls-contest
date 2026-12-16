"""Squared midpoint banks with parallel adjacent-exponent decoding for FP8 hypot.

    python3 gen/seed11/hypot.py ex244 out.aig --rel shared
    python3 gen/seed11/hypot.py ex249 out.aig --mode gates --rel shared

At gaps >=3 (E4M3) or >=2 (E5M2), the smaller squared mantissa
cannot reach the first midpoint. Only equal or neighboring exponents
need corrections. The exponent carry can be determined independently.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def relative(m, gap, hidden, i, j):
    """Rounded result relative to the larger raw exponent."""
    n = 1 << m
    x = i + (n if gap or hidden else 0)
    y = j + (n if hidden else 0)
    scale = 1 << max(0, gap - 1 + hidden)
    t = 4 * ((scale * x) ** 2 + y * y)
    for z in range(2 * n):
        boundary = (2 * z + 1) ** 2 * scale**2
        if t < boundary or (t == boundary and z % 2 == 0):
            return z if x < n else z - n
    for z in range(n, 2 * n):
        boundary = (4 * z + 2) ** 2 * scale**2
        if t < boundary or (t == boundary and z % 2 == 0):
            return z
    raise AssertionError


def build(m, mode="stairs", top="max", rel="prefix"):
    g = AIG(16)
    x = g.inputs
    a, b = x[m:7], x[8 + m : 15]
    u, v = x[:m], x[8 : 8 + m]
    mul, either, sel = g.AND, g.OR, g.MUX
    both, anyof = g.AND_n, g.OR_n
    w, n = len(a), 1 << m
    equal = [g.XNOR(i, j) for i, j in zip(a, b)]

    def adjacent(a, b, start):
        terms = []
        for i in range(start, w):
            terms.append(
                both(
                    [a[i], b[i] ^ 1]
                    + equal[i + 1 :]
                    + [z ^ 1 for z in a[start:i]]
                    + b[start:i]
                )
            )
        return both([anyof(terms)] + equal[:start])

    gt = 0
    for p, q in zip(a, b):
        gt = either(mul(p, q ^ 1), mul(either(p, q ^ 1), gt))
    if rel == "tree":
        gt = anyof(
            both([p, q ^ 1] + equal[i + 1 :]) for i, (p, q) in enumerate(zip(a, b))
        )
    elif rel == "shared":

        def adjacent(a, b, start):
            hit = 0
            for i in reversed(range(start, w)):
                hit = either(
                    both([a[i], b[i] ^ 1] + equal[i + 1 :]), both([a[i] ^ 1, b[i], hit])
                )
            return both([hit] + equal[:start])

    eq = both(equal)
    atmax = either(both(a), both(b))
    nan = either(both(a + u), both(b + v))

    rows = []
    big = []
    flags = []

    def threshold(d, h, U, V, fn):
        # Monotone threshold on the smaller mantissa per row.
        terms = {}
        for i in range(n):
            k = next((j for j in range(n) if relative(m, d, h, i, j) >= fn(i)), n)
            if k < n:
                terms.setdefault(k, []).append(i)

        def ge(bits, k):
            c = 1
            for j, y in enumerate(bits):
                c = (mul if k >> j & 1 else either)(y, c)
            return c

        def match(bits, vals):
            if len(vals) == len(range(vals[0], vals[-1] + 1)):
                return mul(
                    ge(bits, vals[0]),
                    ge(bits, vals[-1] + 1) ^ 1 if vals[-1] + 1 < n else 1,
                )
            return anyof(
                both(y ^ 1 ^ (i >> k & 1) for k, y in enumerate(bits)) for i in vals
            )

        if d == 0:
            return anyof(mul(ge(U, vals[0]), ge(V, k)) for k, vals in terms.items())
        return anyof(mul(match(U, vals), ge(V, k)) for k, vals in terms.items())

    def stairs(d, h, U, V):
        cols = [threshold(d, h, U, V, lambda i, k=k: k) for k in range(2 * n)] + [0]
        return [
            anyof(
                mul(cols[k], cols[k + (1 << i)] ^ 1)
                for k in range(1 << i, 2 * n, 2 << i)
            )
            for i in range(m + 1)
        ]

    if mode in ("roll", "gates", "sum"):
        # With equal maximum E5M2 exponents even the smallest result
        # reaches the largest finite code. No low table is needed there.
        assert m == 2
        eqtop = mul(both(a), both(b))
        eqnorm = both([eq, anyof(a), eqtop ^ 1])
        eqsub = anyof(a + b) ^ 1
        # For equal normal E5M2 exponents the only transitions occur
        # at u+v = 2, 3 and 5. The subnormal carry shares the last.
        lo = either(u[0], v[0])
        hi = either(u[1], v[1])
        pair = mul(u[1], v[1])
        s2 = either(hi, mul(u[0], v[0]))
        s3 = either(pair, mul(lo, hi))
        s5 = mul(pair, lo)
        t3 = anyof([pair, both(u), both(v)])
        tab = [
            [either(mul(lo, hi ^ 1), mul(t3, s5 ^ 1)), mul(hi, s5 ^ 1), s5],
            [either(mul(s2, s3 ^ 1), s5), s3 ^ 1, s3],
        ]
        gate = either(mul(eqnorm, tab[1][2]), mul(eqsub, tab[0][2]))
        pairs = []
        lt = either(gt, eq) ^ 1
        for U, V, A, B, win in ((u, v, a, b, gt), (v, u, b, a, lt)):
            need = either(both(V), mul(anyof(B), either(V[1], mul(V[0], 1 ^ U[1]))))
            act = both([adjacent(A, B, 0), need, mul(U[1], both(A)) ^ 1])
            roll = mul(act, both(U))
            if mode == "roll":
                # A carry requires the maximum fraction and the upper
                # half of the adjacent smaller significand.
                roll = both(
                    [
                        adjacent(A, B, 0),
                        both(U),
                        V[1],
                        either(V[0], anyof(B)),
                        both(A) ^ 1,
                    ]
                )
            pairs.append((act, roll, win, U, A))
        low = [nan, either(eqtop, nan)]
        for j in range(2):
            terms = [low[j], mul(eqsub, tab[0][j]), mul(eqnorm, tab[1][j])]
            for act, roll, win, U, A in pairs:
                if mode == "sum":
                    terms.append(
                        mul(win, g.XOR(U[j], act if j == 0 else mul(act, U[0])))
                    )
                else:
                    nxt = U[0] ^ 1 if j == 0 else g.XOR(*U)
                    terms.extend([both([act ^ 1, win, U[j]]), mul(act, nxt)])
            low[j] = anyof(terms)
        high = []
        for j in range(w):
            terms = []
            for act, roll, win, U, A in pairs:
                if A is b:
                    win = gt ^ 1
                    roll = either(roll, gate)
                terms.extend(
                    [both([win, roll ^ 1, A[j]]), mul(roll, g.XOR(A[j], both(A[:j])))]
                )
            high.append(anyof(terms))
        return g, low + high + [0]

    for U, V, B, A, win in [(u, v, b, a, gt), (v, u, a, b, 1 ^ either(gt, eq))]:
        deltas = [[], [], []]
        for d in range(1, m):
            hit = adjacent(A, B, d - 1)
            for h in range(2):
                en = mul(hit, anyof(B) ^ (1 - h))
                for i in range(3):
                    deltas[i].append(
                        mul(en, threshold(d, h, U, V, lambda t, i=i: t + i + 1))
                    )
                if d == 1:
                    big.append(mul(en, threshold(d, h, U, V, lambda t: n)))
                if h:
                    flags.append(mul(en, threshold(d, h, U, V, lambda t: n - 1)))
        q, r, t = [anyof(values) for values in deltas]
        # q, r, t denote code increments of at least 1, 2 and 3.
        for k, en in enumerate([mul(win, q ^ 1), mul(q, r ^ 1), mul(r, t ^ 1), t]):
            word = []
            carry = 0
            for j, y in enumerate(U):
                u0 = (k >> j) & 1
                word.append(g.XOR(y, carry) ^ u0)
                carry = (either if u0 else mul)(carry, y)
            rows.append((en, word + [carry]))
    for h in range(2):
        en = mul(eq, anyof(a) ^ (1 - h))
        rows.append((en, stairs(0, h, u, v)))
        big.append(mul(en, threshold(0, h, u, v, lambda t: n)))
        if h:
            flags.append(mul(en, threshold(0, h, u, v, lambda t: n - 1)))
    frac = [anyof(mul(en, r[i]) for en, r in rows) for i in range(m)]
    carry = anyof(big)
    hi = [sel(gt, i, j) for i, j in zip(a, b)]

    def inc(word, c):
        return [g.XOR(bit, both([c] + word[:i])) for i, bit in enumerate(word)]

    if top == "max":
        exponent = inc(hi, mul(carry, 1 ^ atmax))
    elif top == "par":
        exponent = [sel(mul(carry, 1 ^ atmax), p, q) for p, q in zip(inc(hi, 1), hi)]
    else:
        up = [sel(gt, i, j) for i, j in zip(inc(a, 1), inc(b, 1))]
        exponent = [sel(mul(carry, 1 ^ atmax), p, q) for p, q in zip(up, hi)]
    full = mul(atmax, anyof(flags))
    if mode == "cap":
        # Force saturation by directly decoding the two highest exponent
        # fields. Gap two never saturates a finite input.
        ea, eb = both(a), both(b)
        aa, bb = both([a[0] ^ 1] + a[1:]), both([b[0] ^ 1] + b[1:])
        full = anyof(
            [
                both([ea, eb, threshold(0, 1, u, v, lambda t: n - 1)]),
                both([ea, bb, threshold(1, 1, u, v, lambda t: n - 1)]),
                both([eb, aa, threshold(1, 1, v, u, lambda t: n - 1)]),
            ]
        )
    frac = [either(nan, mul(frac[0], full ^ 1))] + [
        either(f, either(full, nan)) for f in frac[1:]
    ]
    return g, frac + exponent + [0]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=["ex244", "ex249"])
    p.add_argument("out")
    p.add_argument(
        "--mode", choices=["stairs", "cap", "gates", "sum", "roll"], default="stairs"
    )
    p.add_argument("--top", choices=["max", "par", "dual"], default="max")
    p.add_argument("--rel", choices=["shared", "tree", "prefix"], default="prefix")
    opts = p.parse_args()
    if opts.mode in ("sum", "gates", "roll") and opts.bench != "ex249":
        p.error("E5M2 shortcuts require ex249")
    g, out = build(3 if opts.bench == "ex244" else 2, opts.mode, opts.top, opts.rel)
    print(g.write(opts.out, out), [g.depth(o) for o in out])
