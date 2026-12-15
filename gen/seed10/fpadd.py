#!/usr/bin/env python3
"""FP8 add with three rounding positions and a bounded alignment window.

Use --style effcarry for effective exponent matching and carry selection.
The tiny prefix omits the hidden bits from the significand adder.
"""

import argparse
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(g, m, style):
    compact = style.startswith("tiny")
    if compact:
        style = style[4:]
    ewidth = 7 - m
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    allof, anyof = g.AND_n, g.OR_n

    def eq(bits, n):
        return allof(bit ^ 1 ^ (n >> i & 1) for i, bit in enumerate(bits))

    def gt(a, b):
        if len(a) == 1:
            return A(a[0], b[0] ^ 1)
        k = len(a) // 2
        same = allof(g.XNOR(x, y) for x, y in zip(a[k:], b[k:]))
        return O(gt(a[k:], b[k:]), A(same, gt(a[:k], b[:k])))

    def pick(flag, x, y):
        return [M(flag, u, v) for u, v in zip(x, y)]

    def add(x, y, carry=0):
        out = []
        for a, b in zip(x, y):
            p = X(a, b)
            out.append(X(p, carry))
            carry = O(A(a, b), A(p, carry))
        return out

    a, b = g.inputs[:8], g.inputs[8:]
    nan = O(allof(a[:7]), allof(b[:7]))
    sub = X(a[7], b[7])
    flip = gt(b[:7], a[:7])
    same = allof(g.XNOR(x, y) for x, y in zip(a[:7], b[:7]))
    zero = A(sub, same)
    sign = allof([M(flip, b[7], a[7]), zero ^ 1, nan ^ 1])
    ea, eb = a[m:7], b[m:7]
    e = pick(flip, eb, ea)
    early = style.startswith(("rec", "eff"))
    x = pick(flip, b[:m], a[:m]) + [O(anyof(ea), anyof(eb)) if early else anyof(e)]
    y = pick(flip, a[:m], b[:m]) + [A(anyof(ea), anyof(eb))]
    e[0] = O(e[0], x[-1] ^ 1)

    def effective(bits):
        return [O(bits[0], anyof(bits[1:]) ^ 1)] + bits[1:]

    if early:
        if style.startswith("eff"):
            u, v = effective(ea), effective(eb)
        else:
            u, v = ea, eb
            denorm = A(x[-1], y[-1] ^ 1)
            y = pick(denorm, [0] + y[:-1], y)

        # Strip one exponent bit at a time. An odd difference has
        # two feasible predecessor differences, an even one has one.
        @cache
        def match(k, d):
            if k == ewidth:
                return int(d == 0)
            if d % 2 == 0:
                return A(g.XNOR(u[k], v[k]), match(k + 1, d // 2))
            return O(
                A(A(u[k], v[k] ^ 1), match(k + 1, (d - 1) // 2)),
                A(A(u[k] ^ 1, v[k]), match(k + 1, (d + 1) // 2)),
            )

        gaps = [O(match(0, k), match(0, -k)) for k in range(m + 3)]
    elif style.startswith("pair"):
        # When the smaller operand alone has a zero exponent, double
        # its fraction to keep the alignment on raw exponents.
        denorm = A(x[-1], y[-1] ^ 1)
        y = pick(denorm, [0] + y[:-1], y)

        def differences(bits_a, bits_b):
            size = 1 << len(bits_a)
            table = {}
            for diff in range(1 - size, size):
                table[diff] = anyof(
                    A(eq(bits_a, k), eq(bits_b, k - diff))
                    for k in range(size)
                    if 0 <= k - diff < size
                )
            return table

        highdiff = differences(ea[2:], eb[2:])
        lowdiff = differences(ea[:2], eb[:2])
        gaps = [
            anyof(
                A(h, l)
                for j, h in highdiff.items()
                for i, l in lowdiff.items()
                if abs(4 * j + i) == k
            )
            for k in range(m + 3)
        ]
    else:
        u, v = effective(ea), effective(eb)
        d = pick(flip, add(v, [q ^ 1 for q in u], 1), add(u, [q ^ 1 for q in v], 1))
        gaps = [eq(d, k) for k in range(m + 3)]

    # Only the first M+2 places can affect a rounded result.
    def aligned(i):
        return anyof(A(f, y[k + i]) for k, f in enumerate(gaps) if 0 <= k + i <= m)

    small = [aligned(i) for i in range(m + 1)]
    guard, quarter = aligned(-1), aligned(-2)
    sticky = anyof(A(f, anyof(y[: k - 2])) for k, f in enumerate(gaps) if k > 2)
    tail = O(quarter, sticky)
    # Normal, left-shifted and right-shifted rounding inject a carry
    # at the same position in the significand adder.
    cn = X(sub, A(guard, O(tail, X(x[0], small[0]))))
    halfup = A(quarter, O(sticky, guard))
    cl = O(guard, A(quarter, sticky)) ^ 1 if early else A(X(guard, sub), X(halfup, sub))
    half = X(halfup, guard)
    p0 = X(x[0], small[0])
    ch = O(A(x[0], small[0]), A(p0, anyof([guard, tail, X(x[1], small[1])])))
    ycomp = [X(q, sub) for q in small] + [sub]
    base = x + [0]
    if compact:
        ycomp = ycomp[:m] + [0]
        base = x[:m] + [0]
    if style.endswith(("fold", "bypass")):
        # The magnitude lies between z and z+1, even on subtraction
        # because the subtrahend is complemented. The high branch only
        # needs a carry when the discarded z bit is one.
        z = add(base, ycomp, 0)
        w = add(base, ycomp, 1)
        cl = O(guard, A(quarter, sticky)) ^ 1
        ch = anyof([guard, tail, z[1]])
        if style.endswith("fold"):
            sel = M(A(sub, z[m] ^ 1), cl, M(A(sub ^ 1, z[m + 1]), ch, cn))
            normal = pick(sel, w, z)
            lower = [half] + normal
            upper = normal[1:]
        else:
            normal = pick(cn, w, z)
            lower = [half] + pick(cl, w, z)
            upper = pick(ch, w[1:], z[1:])
    elif style.endswith("split"):
        normal = add(base, ycomp, cn)
        lower = [half] + add(base, ycomp, cl)
        upper = add(base[1:], ycomp[1:], ch)
    else:
        p = X(base[0], ycomp[0])
        gen = A(base[0], ycomp[0])
        low = add(base[1:], ycomp[1:], 0)
        high = add(base[1:], ycomp[1:], 1)

        def form(c):
            return [X(p, c)] + pick(O(gen, A(p, c)), high, low)

        normal = form(cn)
        lower = [half] + form(cl)
        upper = pick(ch, high, low)

    if compact:
        # No add or subtraction of hidden bits is needed. A common leading
        # one forces a change of bin, otherwise the fraction carry decides.
        up = allof([sub ^ 1, x[m], O(normal[m], small[m])])
        down = A(sub, anyof([x[m] ^ 1, small[m], lower[m + 1] ^ 1]))
        upper[-1] = X(small[m] ^ 1, upper[-1])
        lower[-1] = down ^ 1
    else:
        up = A(normal[m + 1], sub ^ 1)
        down = A(sub, lower[m + 1] ^ 1)
    stay = O(up, down) ^ 1
    frac = [[A(up, upper[i]), A(stay, normal[i])] for i in range(m)]
    exp = [[A(up, X(e[i], allof(e[:i]))), A(stay, e[i])] for i in range(ewidth)]
    # At the first exponent bin, stop shifting even if the leading one
    # has not reached the hidden position.
    tiny = eq(e, 1)
    for i in range(m):
        frac[i].append(allof([down, tiny, lower[i + 1]]))
    for shift in range(1, m + 2):
        active = allof(
            [
                sub,
                anyof(lower[m + 2 - shift : m + 2]) ^ 1,
                anyof(eq(e, j) for j in range(1, shift + 1)) ^ 1,
            ]
        )
        lead = lower[m + 1 - shift]
        stop = O(lead, eq(e, shift + 1))
        take = A(active, stop)
        expbits = add(e, [(-shift >> i) & 1 for i in range(ewidth)])
        for i in range(ewidth):
            exp[i].append(allof([active, lead, expbits[i]]))
        for i in range(m):
            if i >= shift - 1:
                frac[i].append(A(take, lower[i + 1 - shift]))
    # Both operands may have a zero exponent. Their integer sum
    # or absolute difference then fits directly into M+1 bits.
    tinyadd = allof([sub ^ 1, x[-1] ^ 1, normal[m] ^ 1])
    exp[0] = [A(anyof(exp[0]), tinyadd ^ 1)]
    frac = [anyof(bits) for bits in frac]
    exp = [anyof(bits) for bits in exp]
    high = O(allof(ea), allof(eb))
    penult = eq(ea, (1 << ewidth) - 2)
    overflow = anyof(
        [
            A(high, up),
            allof([high, sub ^ 1, allof(normal[:m])]),
            allof([penult, same, sub ^ 1, allof(a[:m])]),
        ]
    )
    return (
        [O(nan, A(frac[0], overflow ^ 1))]
        + [O(O(overflow, nan), q) for q in frac[1:] + exp]
        + [sign]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=["ex240", "ex245"])
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--style",
        choices=[
            prefix + mode
            for prefix in ("pair", "tree", "rec", "eff")
            for mode in ("split", "carry", "fold", "bypass")
        ]
        + [
            "tiny" + prefix + mode
            for prefix in ("rec", "eff", "pair", "tree")
            for mode in ("split", "carry", "bypass")
        ],
        default="effcarry",
    )
    args = parser.parse_args()
    g = AIG(16)
    out = build(g, 2 if args.bench == "ex245" else 3, args.style)
    print(g.write(args.output, out))
