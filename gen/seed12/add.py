#!/usr/bin/env python3
"""FP8 addition via shared fraction cofactors or a parity-rounded center.

The fact, trim and pool modes specialize rounding by gap and isolate
cancellation in the two closest rows. The virt prefix normalizes the
smaller subnormal operand to share the normal rows. The row and column
modes implement a separate signed integer sum with two residual corrections.
"""

import argparse
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(g, m, style):
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    AND = g.AND_n
    H = 1 << m
    E = 7 - m

    def OR(items):
        items = set(items) - {0}
        while len(items) > 1:
            a, b = sorted(items, key=lambda t: (g.depth(t), t))[:2]
            items -= {a, b}
            items.add(O(a, b))
        return next(iter(items), 0)

    def eq(bits, k):
        return AND(v ^ 1 ^ (k >> i & 1) for i, v in enumerate(bits))

    def gt(a, b):
        if len(a) == 1:
            return A(a[0], b[0] ^ 1)
        s = len(a) // 2
        same = AND(g.XNOR(x, y) for x, y in zip(a[s:], b[s:]))
        return O(gt(a[s:], b[s:]), A(same, gt(a[:s], b[:s])))

    def plus(bits, k):
        c = 0
        out = []
        for i, b in enumerate(bits):
            f = k >> i & 1
            out.append(X(b, c) ^ f)
            c = (O if f else A)(c, b)
        return out

    a, b = g.inputs[:8], g.inputs[8:]
    ea, eb = a[m:7], b[m:7]
    nan = O(AND(a[:7]), AND(b[:7]))
    sub = X(a[7], b[7])
    sign = A(
        nan ^ 1,
        OR([A(a[7], b[7]), A(a[7], gt(a[:7], b[:7])), A(b[7], gt(b[:7], a[:7]))]),
    )
    flip = gt(eb, ea)
    e = [M(flip, v, u) for u, v in zip(ea, eb)]
    z = A(OR(ea) ^ 1, OR(eb) ^ 1)
    e[0] = O(e[0], z)
    den = AND([z ^ 1, AND([OR(ea), OR(eb)]) ^ 1])

    def diff(u, v):
        n = 1 << len(u)
        return {
            k: OR(A(eq(u, i), eq(v, i - k)) for i in range(n) if 0 <= i - k < n)
            for k in range(1 - n, n)
        }

    lo = diff(ea[:2], eb[:2])
    hi = diff(ea[2:], eb[2:])
    gaps = [
        OR(A(h, l) for u, h in hi.items() for v, l in lo.items() if abs(u * 4 + v) == d)
        for d in range(m + 3)
    ]
    da = [eq(a[:m], i) for i in range(H)]
    db = [eq(b[:m], i) for i in range(H)]
    x = [M(flip, q, p) for p, q in zip(da, db)]
    y = [M(flip, p, q) for p, q in zip(da, db)]
    virtual = style.startswith("virt")
    if virtual:
        style = style[4:]
        original_y = y
        y = [
            OR(
                [A(den ^ 1, y[j])]
                + [
                    A(den, y[f])
                    for f in range(1, H)
                    if ((f << (m + 1 - f.bit_length())) - H) == j
                ]
            )
            for j in range(H)
        ]
        # In the zero-input case y[0] is arbitrary, keep one-hot.
        y[0] = O(y[0], A(den, original_y[0]))
        gap1 = A(gaps[1], den)
        offset = [
            OR(original_y[f] for f in range(1, H) if m - f.bit_length() == s)
            for s in range(m)
        ]
        gaps = [gaps[0], A(gaps[1], den ^ 1)] + [
            OR(
                [A(gaps[d], den ^ 1)]
                + [
                    AND([gaps[d - s], den, f])
                    for s, f in enumerate(offset)
                    if d - s >= 2
                ]
            )
            for d in range(2, m + 3)
        ]
    rotate = style.startswith(("rot", "min"))
    auto = style.startswith("min")
    if rotate:
        style = style[3:]

    def lattice():
        pooled = style.startswith(("pool", "cond"))
        narrow = style.startswith(("cond", "trim"))
        pending = {}
        # Allocate singleton equal-exponent products first so that mask
        # factoring retains a stable topological order across styles.
        for left_bit in da:
            for right_bit in db:
                A(left_bit, right_bit)
        size = H * H
        full = (1 << size) - 1

        @cache
        def select(bits, sortedpair):
            if bits.bit_count() > size // 2:
                return select(bits ^ full, sortedpair) ^ 1
            if bits == 0:
                return 0
            left = x if sortedpair else da
            right = (original_y if sortedpair == 2 else y) if sortedpair else db
            if rotate:
                mirror = sum(
                    1 << ((i % H) * H + i // H) for i in range(size) if bits >> i & 1
                )

                def cost(word):
                    return len(
                        {(word >> (i * H)) & ((1 << H) - 1) for i in range(H)} - {0}
                    )

                if not auto or cost(mirror) < cost(bits):
                    bits = mirror
                    left, right = right, left
            byrow = {}
            for i in range(H):
                field = (bits >> (i * H)) & ((1 << H) - 1)
                if field:
                    byrow.setdefault(field, []).append(i)
            return OR(
                A(
                    OR(left[i] for i in rows),
                    OR(t for j, t in enumerate(right) if field >> j & 1),
                )
                for field, rows in byrow.items()
            )

        frac = [[] for _ in range(m)]
        controls = {k: [] for k in range(-m - 1, 2)}
        residual = [[] for _ in range(2 * H)]
        sat = [nan]
        top = O(AND(ea), AND(eb))

        def emit(kind, j, term):
            if kind == "e":
                controls[j].append(term)
            elif kind == "s":
                sat.append(A(top, term))
            elif kind == "f":
                frac[j].append(term)
            else:
                residual[j].append(term)

        for d, f in enumerate(gaps):
            for minus in (0, 1):
                for tiny in (0, 1):
                    if virtual and d:
                        if tiny and d > 1:
                            continue
                        valid = A(gap1 if tiny else f, sub ^ 1 ^ minus)
                    else:
                        valid = AND([f, sub ^ 1 ^ minus, (den if d else z) ^ 1 ^ tiny])
                    if d == 0 and tiny:
                        for i in range(m + 1):
                            mask = sum(
                                1 << k
                                for k in range(size)
                                if (abs(k // H - k % H) if minus else k // H + k % H)
                                >> i
                                & 1
                            )
                            (frac + [controls[0]])[i].append(
                                A(valid, select(mask, False))
                            )
                        continue
                    outputs = {}

                    def tag(kind, j, k, outputs=outputs):
                        key = (kind, j)
                        outputs[key] = outputs.get(key, 0) | (1 << k)

                    for k in range(size):
                        i, j = divmod(k, H)
                        t = abs(
                            ((H + i) << d)
                            + (-1 if minus else 1) * (2 * j if tiny else H + j)
                        )
                        if t == 0:
                            continue
                        # A raw gap of one with a subnormal lower
                        # operand is an exact result in physical units.
                        if d == 1 and tiny and t < 2 * H:
                            for p in range(m):
                                if (t // 2) >> p & 1:
                                    tag("f", p, k)
                            continue
                        sh = max(0, t.bit_length() - m - 1)
                        q, r = divmod(t, 1 << sh)
                        q += int(r * 2 > 1 << sh or (r * 2 == 1 << sh and q & 1))
                        delta = sh - d + int(q == 2 * H)
                        if d <= 1 and t < H:
                            tag("r", t << (1 - d), k)
                            continue
                        if not narrow or delta != 0:
                            tag("e", delta, k)
                        if (delta == 0 and q == 2 * H - 1) or (
                            delta == 1 and not narrow
                        ):
                            tag("s", 0, k)
                        for p in range(m):
                            if q >> p & 1:
                                tag("f", p, k)
                    source = 2 if virtual and d and tiny else bool(d)
                    for (kind, j), mask in outputs.items():
                        pred = select(mask, source)
                        if pooled:
                            pending.setdefault((kind, j, pred), []).append(valid)
                        else:
                            emit(kind, j, A(valid, pred))
        for (kind, j, mask), gates in pending.items():
            emit(kind, j, A(OR(gates), mask))
        # In the nontiny gap-one case the exponent is at least two.
        for t in range(1, 2 * H):
            gate = OR(residual[t])
            shift = m + 2 - t.bit_length()
            controls[-shift].append(
                A(gate, OR(eq(e, j) for j in range(1, shift + 1)) ^ 1)
            )
            for i in range(m):
                opts = [
                    eq(e, j)
                    for j in range(1, shift + 1)
                    if (t << (j - 1)) >> (i + 1) & 1
                ]
                if t << (shift - 1) >> i & 1:
                    opts.append(OR(eq(e, j) for j in range(1, shift + 1)) ^ 1)
                frac[i].append(A(gate, OR(opts)))
        far = OR(gaps + ([gap1] if virtual else [])) ^ 1
        if narrow:
            sat.append(A(top, OR(controls[1])))
            # Equal subtractions and tiny differences may have no exponent.
            canceled = AND(
                [gaps[0], sub, AND(g.XNOR(p, q) for p, q in zip(a[:m], b[:m]))]
            )
            small1 = AND(
                [
                    (gap1 if virtual else gaps[1]),
                    den,
                    sub,
                    gt(
                        [M(flip, p, q) for p, q in zip(a[:m], b[:m])],
                        [M(flip, q, p) for p, q in zip(a[:m], b[:m])],
                    ),
                ]
            )
            controls[0].append(
                OR(
                    [
                        z,
                        canceled,
                        small1,
                        OR(controls[1]),
                        OR(controls[-1]),
                        OR(OR(row) for row in residual),
                    ]
                )
                ^ 1
            )
        else:
            controls[0].append(far)
        for row, p, q in zip(frac, a, b):
            row.append(A(far, M(flip, q, p)))
        sat.append(AND([gaps[0], eq(e, (1 << E) - 2), sub ^ 1, AND(a[:m] + b[:m])]))
        ov = OR(sat)
        exp = [[] for _ in e]
        for delta, flags in controls.items():
            for row, part in zip(exp, plus(e, delta)):
                row.append(A(OR(flags), part))
        return (
            [O(nan, A(ov ^ 1, OR(frac[0])))]
            + [OR(row + [ov]) for row in frac[1:] + exp]
            + [sign]
        )

    if style not in ("row", "column"):
        return lattice()
    # In raw exponent units a subnormal smaller operand contributes twice
    # its fraction. A raw gap of zero is handled as an exact sum below.
    small = [
        O(A(den, y[j // 2]) if j % 2 == 0 else 0, A(den ^ 1, y[j - H]) if j >= H else 0)
        for j in range(2 * H)
    ]
    centers = [[] for _ in range(4 * H)]
    byparity = [[[] for _ in range(H + 1)] for _ in range(2)]
    minus = [[], []]
    plusone = [[], []]
    pos = []
    exact = []
    for d, f in enumerate(gaps[1:], 1):
        for j, dec in enumerate(small):
            flag = A(dec, f)
            step = 1 << d
            base, r = divmod(j, step)
            if r == 0:
                exact.append(flag)
            if 0 < 2 * r < step:
                pos.append(flag)
            for p in range(2):
                q = base + int(2 * r > step or (2 * r == step and ((base + p) & 1)))
                byparity[p][q].append(flag)
                err = 4 * (j - q * step)
                if err > step:
                    minus[p].append(flag)
                elif err < -step:
                    plusone[p].append(flag)
    far = OR(gaps) ^ 1
    for p in range(2):
        byparity[p][0].append(far)

    def residual(parts):
        return M(M(flip, b[0], a[0]), OR(parts[1]), OR(parts[0]))

    neg = A(sub, residual(minus))
    inc = A(sub, residual(plusone))
    pos = OR(pos)
    exact = OR(exact + [far, gaps[0]])
    rounded = [[OR(xs) for xs in row] for row in byparity]
    for i in range(H):
        for q, r in enumerate(rounded[i & 1]):
            if q == 0:
                centers[H + i].append(A(x[i], r))
            elif style == "row":
                pair = A(x[i], r)
                centers[H + i + q].append(A(pair, sub ^ 1))
                centers[H + i - q].append(A(pair, sub))
            else:
                centers[H + i + q].append(A(x[i], A(r, sub ^ 1)))
                centers[H + i - q].append(A(x[i], A(r, sub)))
    for k in range(2 * H - 1):
        added = OR(A(da[i], db[k - i]) for i in range(H) if 0 <= k - i < H)
        centers[2 * H + k].append(AND([gaps[0], sub ^ 1, z ^ 1, added]))
        centers[k].append(AND([z, sub ^ 1, added]))
        if k < H:
            diffabs = OR(
                A(da[i], db[j]) for i in range(H) for j in range(H) if abs(i - j) == k
            )
            centers[k].append(AND([gaps[0], sub, diffabs]))
    c = [OR(xs) for xs in centers]
    frac = [[] for _ in range(m)]
    exp = [[] for _ in range(E)]

    def route(flag, k):
        for row, t in zip(exp, plus(e, k)):
            row.append(A(flag, t))

    # Upper bin. Odd integer centers never came from exact half ties.
    route(OR(c[2 * H :]), 1)
    for k, gate in enumerate(c[2 * H :], 2 * H):
        up = O(pos, exact if k & 2 else 0) if k & 1 else 0
        for i in range(m):
            frac[i].append(A(gate, M(up, ((k + 1) >> (i + 1)) & 1, (k >> (i + 1)) & 1)))
    route(OR([A(c[H], neg ^ 1)] + c[H + 1 : 2 * H]), 0)
    for i in range(m):
        frac[i].append(OR(c[j] for j in range(H, 2 * H) if j >> i & 1))
    # Lower bin. The rounded value in half units is 2*N plus -1,0 or 1.
    for t in range(1, 2 * H):
        k = t // 2
        gate = O(A(c[k], inc), A(c[k + 1], neg)) if t & 1 else A(c[k], O(inc, neg) ^ 1)
        shift = m + 2 - t.bit_length()
        route(A(gate, OR(eq(e, j) for j in range(1, shift + 1)) ^ 1), -shift)
        for i in range(m):
            opts = [
                eq(e, j) for j in range(1, shift + 1) if (t << (j - 1)) >> (i + 1) & 1
            ]
            if t << (shift - 1) >> i & 1:
                opts.append(OR(eq(e, j) for j in range(1, shift + 1)) ^ 1)
            frac[i].append(A(gate, OR(opts)))
    sat = O(A(AND(e), OR(c[2 * H - 1 :])), A(eq(e, (1 << E) - 2), c[4 * H - 2]))
    return (
        [O(nan, A(sat ^ 1, OR(frac[0])))]
        + [OR(row + [sat, nan]) for row in frac[1:] + exp]
        + [sign]
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bench", choices=["ex245", "ex240"])
    cli.add_argument("output", type=Path)
    cli.add_argument(
        "--style",
        choices=[
            "row",
            "column",
            "fact",
            "pool",
            "cond",
            "trim",
            "virtfact",
            "virtpool",
            "virttrim",
            "virtcond",
        ]
        + [a + t for a in ("rot", "min") for t in ("fact", "pool", "cond", "trim")],
        default="fact",
    )
    args = cli.parse_args()
    g = AIG(16)
    out = build(g, 2 if args.bench == "ex245" else 3, args.style)
    print(g.write(args.output, out))
