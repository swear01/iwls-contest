#!/usr/bin/env python3
"""Integer square root with selectable Gray transitions and interval banks.

Phase/quick choose whether to compute the Gray bit before or after the binary
output at each stage. Tail closes the last step with a signed remainder update.
Bank shares high-address cubes across compatible low predicates. Gray and
binary build a predictor from high addresses for each Gray or binary transition.
Only rows crossing one square constrain the low comparison. Rows containing
more crossings use direct local interval gates.
"""

import argparse
import heapq
import itertools
import sys
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def lut(g, x, values, reverse=False):
    if reverse:
        x = x[::-1]
        values = [values[int(f"{i:0{len(x)}b}"[::-1], 2)] for i in range(len(values))]

    def rec(q, data):
        fixed = {i for i in data if i is not None}
        if len(fixed) <= 1:
            return next(iter(fixed), 0)
        n = len(data) // 2
        a, b = data[:n], data[n:]
        if all(i == j or i is None or j is None for i, j in zip(a, b)):
            return rec(q[:-1], [i if j is None else j for i, j in zip(a, b)])
        if all(i is None or j is None or i ^ j == 1 for i, j in zip(a, b)):
            return g.XOR(
                q[-1], rec(q[:-1], [i if j is None else j ^ 1 for i, j in zip(a, b)])
            )
        return g.MUX(q[-1], rec(q[:-1], b), rec(q[:-1], a))

    return rec(x, values)


def ge(g, x, t):
    bit = 1
    for j, v in enumerate(x):
        bit = (g.AND if t >> j & 1 else g.OR)(bit, v)
    return bit


def direct(g, x):
    m = len(x) // 2
    th = [ge(g, x, i * i) for i in range(1 << m)] + [0]
    return [
        g.OR_n(
            g.AND(th[i], th[i + (1 << j)] ^ 1) for i in range(1 << j, 1 << m, 2 << j)
        )
        for j in range(m)
    ]


def upper(g, x, cut, gray, later, mode):
    lo, hi = x[:cut], x[cut:]
    size = 1 << cut
    start = []
    end = []
    pred = []
    other = []
    for h in range(1 << len(hi)):
        base = h * size
        a, b = isqrt(base), isqrt(base + size - 1)
        edges = [i * i - base for i in range(a + 1, b + 1) if not gray or i & 1]
        init = (a ^ (a >> 1 if gray else 0)) & 1
        stop = init ^ (len(edges) & 1)
        pred.append(edges[0] if len(edges) == 1 else None)
        if len(edges) <= 1:
            start.append(init)
            end.append(stop)
        else:
            start.append(0)
            end.append(0)
            terms = [1] + [ge(g, lo, t) for t in edges] + [0]
            value = g.OR_n(
                g.AND(u, v ^ 1)
                for j, (u, v) in enumerate(itertools.pairwise(terms))
                if init ^ (j & 1)
            )
            sel = g.AND_n(t ^ (1 - (h >> j & 1)) for j, t in enumerate(hi))
            other.append(g.AND(value, sel))
    carry = g.OR_n(lo[:3]) if gray else 1
    for j in range(3 if gray else 0, cut):
        addr = [None if v is None else (v >> j) & 1 for v in pred]
        t = lut(g, hi, addr, mode & 1)
        carry = g.MAJ(lo[j], t ^ 1, carry)
    y = g.MUX(carry, lut(g, hi, end, mode & 1), lut(g, hi, start, mode & 1))
    y = g.OR(y, g.OR_n(other))
    return g.XOR(y, later) if gray else y


def ors(g, items):
    queue = [(g.depth(v), v) for v in items if v]
    heapq.heapify(queue)
    while len(queue) > 1:
        y = g.OR(heapq.heappop(queue)[1], heapq.heappop(queue)[1])
        heapq.heappush(queue, (g.depth(y), y))
    return queue[0][1] if queue else 0


def cmp(g, lo, t):
    if t >= 1 << len(lo):
        return 0
    # Constant comparison as an OR of terms for the leading strict bit.
    v = ge(g, lo, t)
    if g.depth(v) <= 3:
        return v
    best = v
    for i in range(1, len(lo)):
        carry = ge(g, lo[:i], t % (1 << i))
        a = ge(g, lo[i:], t >> i)
        b = ge(g, lo[i:], (t >> i) + 1) if (t >> i) + 1 < 1 << (len(lo) - i) else 0
        y = g.OR(b, g.AND(a, carry))
        if g.depth(y) < g.depth(best):
            best = y
    return best


def bank(g, x, cut, count, mode):
    hi = x[cut:]
    lo = x[:cut]
    w = 1 << cut
    n = 1 << len(hi)
    high = (1 << n) - 1
    # Save all high-address cubes as bitsets with the levels they require.
    cubes = {high: 1}
    patterns = []
    for i, v in enumerate(hi):
        pat = sum(1 << h for h in range(n) if h >> i & 1)
        patterns.append(pat)
        for r in list(cubes):
            cubes[r & pat] = g.AND(cubes[r], v)
            cubes[r & ~pat] = g.AND(cubes[r], v ^ 1)
    byrow = [[] for _ in range(n)]
    for mask in cubes:
        if mask == high:
            continue
        lit = g.AND_n(
            v ^ (not mask & pat)
            for v, pat in zip(hi, patterns)
            if mask & pat in (0, mask)
        )
        cubes[mask] = lit
        for h in range(n):
            if mask >> h & 1:
                byrow[h].append(mask)
    used = set()

    def cover(on, care):
        result = []
        while on:
            h = (on & -on).bit_length() - 1
            m = min(
                (m for m in byrow[h] if not m & ~care),
                key=lambda m: (
                    -(m & on).bit_count(),
                    g.depth(cubes[m]) if mode & 1 else m not in used,
                    m not in used,
                    -m.bit_count(),
                    m,
                ),
            )
            used.add(m)
            result.append(cubes[m])
            on &= ~m
        return result

    def body(j, invert):
        patterns = []
        signals = {}
        for h in range(n):
            base = h * w
            a, b = isqrt(base), isqrt(base + w - 1)
            cur = a >> j & 1 ^ invert
            points = (
                [0]
                + [r * r - base for r in range(a + 1, b + 1) if not r % (1 << j)]
                + [w]
            )
            f = 0
            pairs = []
            for i in range(1 - cur, len(points) - 1, 2):
                left, right = points[i : i + 2]
                f |= (1 << right) - (1 << left)
                pairs.append((left, right))
            patterns.append(f)
            signals[f] = pairs
        groups = {}
        for h, mask in enumerate(patterns):
            if not mask:
                continue
            groups[mask] = groups.get(mask, 0) | (1 << h)
        terms = []
        for f, on in sorted(groups.items(), key=lambda t: t[1].bit_count()):
            care = sum(1 << h for h, r in enumerate(patterns) if not f & ~r)
            xs = cover(on, care)
            y = ors(
                g,
                [
                    g.AND(cmp(g, lo, lhs), cmp(g, lo, rhs) ^ 1)
                    for lhs, rhs in signals[f]
                ],
            )
            if y == 1:
                terms.extend(xs)
                continue
            while xs:
                chunk = len(xs) if mode & 2 else 1 << (len(xs).bit_length() - 1)
                terms.append(g.AND(y, ors(g, xs[:chunk])))
                del xs[:chunk]
        return ors(g, terms) ^ invert

    outputs = []
    for j in range(count):
        outputs.append(body(j, mode >> 2 & 1))
    return outputs + direct(g, x[2 * count :])


def prefix(g, x):
    size = len(x) // 2
    code = []
    for k in range(size, 0, -1):
        word = x[2 * (size - k) :]
        # floor(sqrt(x)) XOR (floor(sqrt(x))>>1) at an odd-square boundary.
        hits = []
        for i in range(1, 1 << k, 4):
            a = cmp(g, word, i * i)
            b = cmp(g, word, (i + 2) ** 2)
            hits.append(g.AND(a, b ^ 1))
        code.append(ors(g, hits))
    out = []
    for v in reversed(code):
        out.insert(0, g.XOR(v, out[0] if out else 0))
    return out, code


def lowcarry(g, v, a, b):
    # C2 after two comparisons for each value of the late Gray input.
    d, e = v[3:5]
    c = g.OR_n(v[:3])
    setbit = g.AND(e, b ^ 1)
    passbit = g.OR(e, b ^ 1)
    pos = g.OR(setbit, g.AND(passbit, g.AND(d, c)))
    neg = g.OR(setbit, g.AND(passbit, g.OR(d, c)))
    return g.MUX(a, pos, neg)


def phase(g, x, first, mask, mode, quick=False, tail=False):
    m = len(x) // 2
    if quick:
        bits, gray = prefix(g, x[2 * (m - first) :])
    else:
        bits = direct(g, x[2 * (m - first) :])
        gray = [g.XOR(a, b) for a, b in zip(bits, bits[1:] + [0])]
    for k in range(first + 1, m + 1 - tail):
        v = x[2 * (m - k) :]
        carry = g.OR_n(v[:3])
        for j, z in enumerate(gray):
            if mode & 8 and j < 2 and k >= 4:
                if j == 0:
                    carry = lowcarry(g, v, gray[0], gray[1])
                continue
            if j < 2:
                y = 0
            elif j == 2:
                a, b = gray[:2]
                y = g.AND(b, a ^ 1)
            elif j == 3:
                a, b, c = gray[:3]
                y = g.AND(c, g.AND(a, b ^ 1) ^ 1)
            elif j == 4 and mode & 2:
                a, b, c, d = gray[:4]
                y = g.MUX(
                    d,
                    g.OR(g.AND(a, b), g.AND_n([a ^ 1, b ^ 1, c ^ 1])),
                    g.AND(c, b ^ 1),
                )
            else:
                vals = [0] * (1 << j)
                for i in range(1 << j):
                    vals[i ^ (i >> 1)] = (i * (i + 1) // 2) >> j & 1
                y = lut(g, gray[:j], vals, mode & 4)
            h = v[j + 3]
            # For each prefix P, compare v against 8*T(P)+1 modulo 2^(k+2).
            # T_j = Gray_j XOR y. Fold the prior binary bit into the sign
            # before carry arrival if the next comparison needs Gray first.
            if j == len(gray) - 1:
                pol = g.XOR(h, z)
                if mask >> (m - k) & 1:
                    base = (
                        g.XOR(g.XOR(pol, y), bits[0])
                        if mode & 32
                        else g.XOR(g.XOR(pol, bits[0]), y)
                    )
                    gr = g.XOR(base, carry)
                    digit = g.XOR(bits[0], gr)
                else:
                    top = g.XOR(h, g.XOR(z, y)) if mode & 16 else g.XOR(pol, y)
                    digit = g.XOR(top, carry)
                    gr = g.XOR(bits[0], digit)
                gray.insert(0, gr)
                bits.insert(0, digit)
                break
            t = g.XOR(y, z)
            if mode & 1 and g.depth(t) > g.depth(carry):
                carry = g.MUX(t, g.AND(h, carry), g.OR(h, carry))
            else:
                carry = g.MAJ(h, t ^ 1, carry)
    if tail:
        # Use one signed residual update at the last step. The penultimate
        # triangular comparison already contains the needed carries.
        v = x[2:]
        d = [g.XOR(v[1], v[0] ^ 1), g.XOR(v[2], g.OR_n(v[:2]) ^ 1)]
        c = g.OR_n(v[:3])
        prev = gray[1:]
        for j, z in enumerate(prev[:-1]):
            vals = [0] * (1 << j)
            for i in range(1 << j):
                vals[i ^ (i >> 1)] = (i * (i + 1) // 2) >> j & 1
            if j < 2:
                y = 0
            elif j == 2:
                y = g.AND(prev[1], prev[0] ^ 1)
            elif j == 3:
                y = g.AND(prev[2], g.AND(prev[0], prev[1] ^ 1) ^ 1)
            else:
                y = lut(g, prev[:j], vals, mode & 4)
            h = v[j + 3]
            t = g.XOR(y, z)
            d.append(g.XOR(g.XOR(h, t ^ 1), c))
            c = g.MAJ(h, t ^ 1, c)
        c = g.AND(g.OR_n(x[:2]), x[2] ^ 1)
        for a, b in zip(d, bits[1:]):
            c = g.MAJ(a, g.XOR(bits[0], b), c)
        bits.insert(0, g.XOR(g.XOR(d[-1], bits[0]), c) ^ 1)
    return bits


def generate(bench, output, arch, cut, count, mode):
    n = int(bench[2:]) - 271
    g = AIG(n * 2)
    x = g.inputs
    if arch in ("phase", "quick", "tail"):
        return g.write(
            output, phase(g, x, count, cut, mode, arch == "quick", arch == "tail")
        )
    if arch == "bank":
        return g.write(output, bank(g, x, cut, count, mode))
    y = direct(g, x[2 * count :])
    for j in reversed(range(count)):
        k = max(3, cut - 2 * j)
        y.insert(0, upper(g, x[2 * j :], k, arch == "gray", y[0], mode))
    return g.write(output, y)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(275, 280)])
    p.add_argument("output", type=Path)
    p.add_argument(
        "--arch",
        choices=["gray", "binary", "bank", "phase", "quick", "tail"],
        default="phase",
    )
    p.add_argument(
        "--cut",
        type=int,
        default=2,
        help="Gray-first stage mask (phase, quick, tail) or number of low input bits",
    )
    p.add_argument(
        "--count",
        type=int,
        default=3,
        help="width of the initial root prefix, or number of low bank outputs",
    )
    p.add_argument("--mode", type=int, default=0)
    args = p.parse_args()
    m = int(args.bench[2:]) - 271
    if not 1 <= args.count <= m or args.cut < 0:
        p.error("require 1 <= count <= root width and cut >= 0")
    if args.arch in ("gray", "binary") and (
        args.count >= m or not 3 <= args.cut <= 2 * m
    ):
        p.error("predictors require 3 <= cut <= input width and count < root width")
    if args.arch == "bank" and not 1 <= 2 * m - args.cut <= 8:
        p.error("cube banks support 1..8 high address bits")
    if args.arch == "tail" and args.count >= m:
        p.error("tail needs at least one remaining digit")
    print(generate(**vars(args)))
