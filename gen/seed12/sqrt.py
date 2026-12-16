#!/usr/bin/env python3
"""Speculative two-digit integer square root and Gray interval alternatives.

For a high prefix p, compute the comparison against (4p+2)^2 and both
side tests concurrently. Only the side selected by the center test needs
an exact sign. Its difference fits the bottom root_width + 2 input bits.
For example, ex277 out.aig --arch mix --cut 3 --schedule 2 --fast 9.
"""

import argparse
import sys
from collections import defaultdict
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from seed10.root import combine, fastge


def decode(g, x):
    if not x:
        return [1]
    if len(x) == 1:
        return [x[0] ^ 1, x[0]]
    j = len(x) // 2
    return [g.AND(a, b) for b in decode(g, x[j:]) for a in decode(g, x[:j])]


def cover(g, dec, rows):
    if len(rows) * 2 > len(dec):
        return combine(g, [d for i, d in enumerate(dec) if i not in rows]) ^ 1
    return combine(g, [dec[i] for i in rows])


def root(g, x, cut, polarity, gray, fast, head=0):
    m = len(x) // 2
    hi = x[cut:]
    lo = x[:cut]
    dec = decode(g, hi)
    width = 1 << cut

    def bit(j):
        band = bool(gray >> j & 1)
        groups = defaultdict(list)
        base = []
        for h in range(len(dec)):
            p = h * width
            r, s = isqrt(p), isqrt(p + width - 1)
            init = (r ^ (r >> 1 if band else 0)) >> j & 1
            change = [
                i * i - p
                for i in range(r + 1, s + 1)
                if i % (1 << j) == 0 and (not band or i >> j & 1)
            ]
            if polarity >> j & 1:
                if init:
                    base.append(h)
                init = 0
            boundaries = [0] + change + [width]
            f = combine(
                g,
                [
                    g.AND(fastge(g, lo, left, fast), fastge(g, lo, t, fast) ^ 1)
                    for left, t in zip(
                        boundaries[1 - init :: 2], boundaries[2 - init :: 2]
                    )
                ],
            )
            if f:
                groups[f].append(h)
        terms = [g.AND(y, cover(g, dec, h)) for y, h in groups.items()]
        return combine(g, terms), cover(g, dec, base)

    from seed11.sqrt import direct

    out = direct(g, x[2 * (m - head) :])
    for j in reversed(range(m - head)):
        low, base = bit(j)
        if gray >> j & 1 and out:
            base = g.XOR(base, out[0])
        out.insert(0, g.XOR(low, base))
    return out


def modular(g, x, p, style):
    # Endpoints A=2p^2+p and B=A(~p) modulo 2^(m-1) surround the
    # central trial 4p+2. Evaluate both unsigned carry paths in parallel.
    from seed10.root import select, sign

    mid = sign(g, x[2:], p, True)
    n = len(p) + 1
    pair = []
    for polarity in (0, 1):
        pins = [y ^ polarity for y in p]
        carry = g.OR_n(x[:3])
        for j in range(n):
            k = min(len(p), j + 1)
            vals = [(i * (2 * i + 1) >> j) & 1 for i in range(1 << k)]
            if polarity and j == len(p):
                vals = [
                    ((i - (1 << k)) * (2 * (i - (1 << k)) + 1) >> j) & 1
                    for i in range(1 << k)
                ]
            if style & 1:
                vals = [vals[int(f"{i:0{k}b}"[::-1], 2)] for i in range(1 << k)]
                t = select(g, pins[:k][::-1], vals)
            else:
                t = select(g, pins[:k], vals)
            h = x[j + 3]
            if j == n - 1:
                pair.append(g.XOR(g.XOR(h, t), carry))
            elif style & 2 and g.depth(carry) < g.depth(t):
                carry = g.MUX(t, g.AND(carry, h), g.OR(carry, h))
            else:
                carry = g.MAJ(h, t ^ 1, carry)
    return [g.MUX(mid, pair[1], pair[0]), mid] + p


def graypair(g, x, p, style):
    from seed10.root import graytriangle, select

    gray = [g.XOR(a, b) for a, b in zip(p, p[1:] + [0])]
    mid = graytriangle(g, p)
    c = g.OR_n(x[2:5])
    for j, t in enumerate(mid[:-1]):
        c = g.MAJ(x[5 + j], t ^ 1, c)
    y = g.XOR(x[len(p) + 4], mid[-1])
    if style & 1:
        digit = g.XOR(y, c)
        pick = g.XOR(digit, p[0])
    else:
        pick = g.XOR(g.XOR(y, p[0]), c)
        digit = g.XOR(pick, p[0])
    # Branch on the middle Gray digit. With pick = digit XOR p[0],
    # each side knows the bottom bit of the triangular coefficient.
    # Both side trials use Gray[0] in the second column.
    side = []
    for bit in (0, 1):
        u = [bit] + gray
        c = g.OR_n(x[:3])
        for j, z in enumerate(u):
            if j < 2:
                y = 0
            elif j == 2:
                y = g.AND(u[1], u[0] ^ 1)
            elif j == 3:
                y = g.AND(u[2], g.AND(u[0], u[1] ^ 1) ^ 1)
            elif j == 4:
                a, b, d = gray[:3]
                y = g.MUX(d, a, g.AND(b, a ^ 1)) if bit else g.AND(a ^ 1, g.XOR(b, d))
            else:
                table = [0] * (1 << (j - 1))
                for i in range(1 << j):
                    code = i ^ (i >> 1)
                    if code & 1 == bit:
                        table[code >> 1] = i * (i + 1) // 2 >> j & 1
                y = select(g, gray[: j - 1], table)
            h = x[j + 3]
            if j == len(p):
                pol = g.XOR(h, z)
                # Folding the binary digit into the sign emits Gray first.
                if style & 8:
                    pol = g.XOR(pol, p[0] ^ bit)
                side.append(g.XOR(g.XOR(pol, y), c))
            else:
                t = g.XOR(z, y)
                if style & 2 and g.depth(c) < g.depth(t):
                    c = g.MUX(t, g.AND(h, c), g.OR(h, c))
                else:
                    c = g.MAJ(h, t ^ 1, c)
    last = g.MUX(pick, side[1], side[0])
    return [g.XOR(last, digit) if style & 8 else last, digit] + p


def two(g, x, cut, mode, gray=False, schedule=0):
    from seed10.root import flash, sign
    from seed11.sqrt import prefix

    m = len(x) // 2
    v = x[2 * (m - cut) :]
    p = prefix(g, v)[0] if mode & 4 else flash(g, v)
    while len(p) < m:
        todo = m - len(p)
        single = (
            (todo % 2 == 1)
            if not schedule
            else todo == 1 or not (schedule >> (todo - 2) & 1)
        )
        if single:
            p = [sign(g, x[2 * (todo - 1) :], p, True)] + p
        else:
            p = (graypair if gray else modular)(g, x[2 * (todo - 2) :], p, mode)
    return p


def generate(bench, output, cut, polarity, gray, fast, arch="row"):
    m = int(bench[2:]) - 271
    g = AIG(2 * m)
    if arch == "mix":
        return g.write(output, two(g, g.inputs, cut, fast, True, polarity))
    if arch == "pair":
        return g.write(output, two(g, g.inputs, cut, fast, True))
    if arch == "two":
        return g.write(output, two(g, g.inputs, cut, fast))
    if arch == "head":
        y = root(g, g.inputs, cut, polarity & 3, gray, fast, m - (polarity >> 2))
    else:
        y = root(g, g.inputs, cut, polarity, gray, fast)
    return g.write(output, y)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(276, 280)])
    p.add_argument("output", type=Path)
    p.add_argument(
        "--cut",
        type=int,
        default=3,
        help="root prefix width, or low input width for row/head",
    )
    p.add_argument(
        "--polarity",
        "--schedule",
        type=int,
        default=2,
        help="mix bit i pairs digits when i+2 remain. For head use 4*row count + polarity mask",
    )
    p.add_argument("--gray", type=int, default=0, help="Gray output mask for row/head")
    p.add_argument(
        "--fast",
        type=int,
        default=9,
        help="pair/mix flags 1 binary center first, 2 carry mux, 4 Gray prefix, 8 Gray side result first",
    )
    p.add_argument(
        "--arch", choices=["row", "two", "pair", "mix", "head"], default="mix"
    )
    args = p.parse_args()
    m = int(args.bench[2:]) - 271
    if not 2 <= args.cut <= (2 * m if args.arch in ("row", "head") else m):
        p.error("cut out of range")
    if args.arch == "head" and not 0 < args.polarity >> 2 <= m:
        p.error(
            "head requires --polarity equal to four times the row count plus a two-bit mask"
        )
    print(generate(**vars(args)))
