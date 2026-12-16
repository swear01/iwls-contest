#!/usr/bin/env python3
"""FP8 addition by grouped unsigned digit sums, shared across all three rounding scales."""

import argparse
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(g, m, style):
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    AND, OR = g.AND_n, g.OR_n
    thresholds = style.startswith("drop")
    dual = "pair" in style
    direct = "direct" in style
    H = 1 << m
    E = 7 - m

    def eq(bits, n):
        return AND(b ^ 1 ^ (n >> i & 1) for i, b in enumerate(bits))

    def gt(x, y):
        if len(x) == 1:
            return A(x[0], y[0] ^ 1)
        k = len(x) // 2
        same = AND(g.XNOR(p, q) for p, q in zip(x[k:], y[k:]))
        return O(gt(x[k:], y[k:]), A(same, gt(x[:k], y[:k])))

    def pick(f, x, y):
        return [M(f, p, q) for p, q in zip(x, y)]

    def plus(e, k):
        c = 0
        out = []
        for i, v in enumerate(e):
            bit = k >> i & 1
            out.append(X(v, c) ^ bit)
            c = (O if bit else A)(v, c)
        return out

    a, b = g.inputs[:8], g.inputs[8:]
    ea, eb = a[m:7], b[m:7]
    same = AND(g.XNOR(p, q) for p, q in zip(a[:7], b[:7]))
    flip = gt(b[:7], a[:7])
    nan = O(AND(a[:7]), AND(b[:7]))
    sub = X(a[7], b[7])
    sign = AND([M(flip, b[7], a[7]), nan ^ 1, A(sub, same) ^ 1])
    xh = O(OR(ea), OR(eb))
    yhid = A(OR(ea), OR(eb))
    e = pick(flip, eb, ea)
    e[0] = O(e[0], xh ^ 1)
    x = pick(flip, b[:m], a[:m])
    y = pick(flip, a[:m], b[:m]) + [yhid]
    u = [O(ea[0], OR(ea[1:]) ^ 1)] + ea[1:]
    v = [O(eb[0], OR(eb[1:]) ^ 1)] + eb[1:]

    @cache
    def diff(k, d):
        if k == E:
            return int(d == 0)
        if d % 2 == 0:
            return A(g.XNOR(u[k], v[k]), diff(k + 1, d // 2))
        return O(
            A(A(u[k], v[k] ^ 1), diff(k + 1, (d - 1) // 2)),
            A(A(u[k] ^ 1, v[k]), diff(k + 1, (d + 1) // 2)),
        )

    def align(j):
        return OR(A(f, y[k + j]) for k, f in enumerate(gap) if 0 <= k + j <= m)

    if dual:
        # A two-bit low group and an upper group matched independently.
        def group(a, b):
            size = 1 << len(a)
            return {
                d: OR(
                    A(eq(a, k), eq(b, k - d)) for k in range(size) if 0 <= k - d < size
                )
                for d in range(1 - size, size)
            }

        lo, hi = group(u[:2], v[:2]), group(u[2:], v[2:])
        gap = [
            OR(
                A(f, h)
                for l, f in lo.items()
                for j, h in hi.items()
                if abs(l + 4 * j) == k
            )
            for k in range(m + 3)
        ]
    else:
        gap = [O(diff(0, k), diff(0, -k)) for k in range(m + 3)]
    yh = align(m)
    sm = [align(j) for j in range(m)]
    guard, quarter = align(-1), align(-2)
    sticky = OR(A(f, OR(y[: k - 2])) for k, f in enumerate(gap) if k > 2)
    half = X(guard, A(quarter, O(sticky, guard)))
    p = X(x[0], sm[0])
    if "pre" in style:
        # Apply the sign before alignment. The sentinel handles gaps
        # outside the active integer window.
        yc = []
        ysign = [X(q, sub) for q in y]
        for i in range(m):
            window = gap[: m + 1 - i]
            yc.append(
                OR(
                    [A(f, q) for f, q in zip(window, ysign[i:])]
                    + [A(sub, OR(window) ^ 1)]
                )
            )
    else:
        yc = [X(q, sub) for q in sm]

    def digits(xs, ys):
        size = 1 << len(xs)
        return [
            OR(A(eq(xs, k), eq(ys, j - k)) for k in range(size) if 0 <= j - k < size)
            for j in range(2 * size - 1)
        ]

    def borrowed(states, inj):
        # When hidden bits agree, cancellation removes H from the sum
        # of a fraction and its complemented counterpart. Otherwise keep
        # only the first half of the possible digit sums.
        width = (len(states) + 1) // 2
        samebin = O(xh ^ 1, yh)
        right = A(sub, samebin)
        left = A(sub, samebin ^ 1)

        def tag(i):
            return O(
                A(left, states[i]) if i >= 0 else 0,
                A(right, states[i + width]) if i + width < len(states) else 0,
            )

        return [M(inj, tag(i - 1), tag(i)) for i in range(width)]

    # Factor the common upper digit sum. Each rounding path decides
    # independently whether to advance one digit, before normalization.
    lanes = digits(x[1:], yc[1:])
    next_parity = X(x[1], sm[1])
    # In the add direction a propagated low digit rounds up on
    # every guard, while equal digits in subtraction borrow only
    # strictly above one half. Quarter ties round to even.
    genadd = A(x[0], sm[0])
    gensub = A(x[0], sm[0] ^ 1)
    if thresholds:
        above = OR(
            AND([f, y[k - 1], OR(y[: k - 1])])
            for k, f in enumerate(gap)
            if 1 < k <= m + 1
        )
        nonzero = OR(A(f, OR(y[:k])) for k, f in enumerate(gap) if k > 0)
        cl = (
            O(
                guard,
                OR(
                    AND([f, y[k - 2], OR(y[: k - 2])])
                    for k, f in enumerate(gap)
                    if k > 2
                ),
            )
            ^ 1
        )
    else:
        tail = O(quarter, sticky)
        cl = O(guard, A(quarter, sticky)) ^ 1
        above = A(guard, tail)
        nonzero = O(guard, tail)
    nl = M(sub, O(gensub, A(p ^ 1, above ^ 1)), O(genadd, A(p, guard)))
    ll = O(gensub, A(p ^ 1, cl))
    hl = O(genadd, A(p, O(nonzero, next_parity)))
    n0 = M(p, guard ^ 1, above)
    l0 = X(p, cl ^ 1)

    def result(inc):
        return [
            M(
                inc,
                OR(t for k, t in enumerate(lanes) if (k + 1) >> i & 1),
                OR(t for k, t in enumerate(lanes) if k >> i & 1),
            )
            for i in range(m)
        ]

    normal = [n0] + result(nl)[:-1]
    upper = result(hl)
    upper[-1] = X(upper[-1], yh ^ 1)
    carry = OR(lanes[H // 2 :])
    addcarry = O(carry, A(nl, lanes[H // 2 - 1]))
    subcarry = O(carry, A(ll, lanes[H // 2 - 1]))
    if direct:
        lowdigits = borrowed(lanes, ll)
    else:
        residue = [OR(lanes[k :: H // 2]) for k in range(H // 2)]
        lowdigits = [M(ll, residue[k - 1], residue[k]) for k in range(H // 2)]
    low = [A(lowdigits[k // 2], l0 ^ 1 ^ (k & 1)) for k in range(H)]
    up = AND([sub ^ 1, xh, O(yh, addcarry)])
    down = A(sub, OR([xh ^ 1, yh, subcarry ^ 1]))
    stay = O(up, down) ^ 1
    tiny = A(xh ^ 1, addcarry ^ 1)
    frac = [[A(up, h), A(stay, n)] for h, n in zip(upper, normal)]
    exp = [[A(up, p), AND([stay, tiny ^ 1, q])] for p, q in zip(plus(e, 1), e)]
    if direct:
        # Once the integer is known, every bit of the normalized fraction
        # is either constant or the fractional half bit. Exponent masks
        # cap the shift for subnormals without a normalizer in series.
        for shift in range(1, m + 2):
            lo, hi = H >> shift, H >> (shift - 1)
            lead = OR(low[lo:hi]) if lo else A(low[0], half)
            use = A(lead, OR(eq(e, j) for j in range(1, shift + 1)) ^ 1)
            for bits, part in zip(exp, plus(e, -shift)):
                bits.append(A(use, part))
        for k, flag in enumerate(low):
            needed = m + 1 - k.bit_length()
            for i in range(m):
                terms = []
                for s in range(needed + 1):
                    f = (
                        eq(e, s + 1)
                        if s < needed
                        else OR(eq(e, j) for j in range(1, s + 1)) ^ 1
                    )
                    if i == s - 1:
                        terms.append(A(f, half))
                    elif (k << s) >> i & 1:
                        terms.append(f)
                frac[i].append(A(flag, OR(terms)))
    else:
        for shift in range(m + 2):
            active = A(down, OR(eq(e, j) for j in range(1, shift + 1)) ^ 1)
            if shift:
                lo, hi = H >> shift, H >> (shift - 1)
                lead = OR(low[lo:hi]) if lo else A(low[0], half)
                use = A(active, lead)
                for bits, part in zip(exp, plus(e, -shift)):
                    bits.append(A(use, part))
            else:
                hi = H
                lead = 0
            choose = A(active, O(lead, A(eq(e, shift + 1), OR(low[:hi]))))
            for i in range(m):
                if i >= shift - 1:
                    part = (
                        half
                        if i == shift - 1
                        else OR(f for k, f in enumerate(low) if k >> (i - shift) & 1)
                    )
                    frac[i].append(A(choose, part))
    high = O(AND(ea), AND(eb))
    sat = OR(
        [
            A(high, up),
            AND([high, sub ^ 1, AND(normal)]),
            AND([eq(ea, (1 << E) - 2), same, sub ^ 1, AND(a[:m])]),
        ]
    )
    return (
        [O(nan, A(sat ^ 1, OR(frac[0])))]
        + [OR(bits + [nan, sat]) for bits in frac[1:] + exp]
        + [sign]
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bench", choices=["ex245", "ex240"])
    cli.add_argument("output", type=Path)
    cli.add_argument(
        "--style",
        choices=[
            a + t + "lane"
            for a in ("mask", "drop", "droppair")
            for t in ("", "direct", "pre", "directpre")
        ],
        default="droppairdirectlane",
    )
    args = cli.parse_args()
    graph = AIG(16)
    outputs = build(graph, 2 if args.bench == "ex245" else 3, args.style)
    print(graph.write(args.output, outputs))
