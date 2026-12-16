#!/usr/bin/env python3
"""Interval-constrained products and partially specified exponent rounding.

python3 gen/seed11/exp.py ex200 --q 16 --out exp.aig
"""

import argparse
import math
import sys
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import ex200
import ex201
import ex202
import ex220
import ex222
from intarith import Arith, ConstCmp, add2
from seed9.exps import rom as raw_rom
from structured_lib import G

CONFIG = {
    "ex200": (ex200.f, 7, math.log2(math.e)),
    "ex201": (ex201.f, 7, 1),
    "ex202": (ex202.f, 7, math.log2(10)),
    "ex220": (ex220.f, 10, math.log2(math.e)),
    "ex222": (ex222.f, 10, math.log2(10)),
}


def rom(g, bits, words, width):
    start = min((x & -x).bit_length() - 1 for x in words if x)
    return [0] * start + raw_rom(g, bits, [v >> start for v in words], width - start)


def constrain(samples, products, m, q):
    """Intersect shifted inverse rounding intervals for each table entry."""
    groups = [[] for _ in range((1 << m) + 1)]
    for _, i, d, s, k, y in samples:
        groups[y].append(((products[i] >> d) ^ -s) - (k << q))
    cuts = [0]
    for a, b in pairwise(groups):
        l, r = max(a), min(b)
        drop = max(0, (l ^ r).bit_length() - 1) if l < r else 0
        cuts.append((r >> drop) << drop)
    cuts.append(1 << q)
    lower = [0] * len(products)
    upper = [1 << 31] * len(products)
    for _, i, d, s, k, y in samples:
        l, r = (k << q) + cuts[y], (k << q) + cuts[y + 1]
        if s:
            l, r = -r, -l
        l, r = l << d, (r << d) - 1
        if l <= products[i] <= r:
            lower[i] = max(lower[i], l)
            upper[i] = min(upper[i], r)
    return lower, upper


def compact(lo, hi):
    shift = max(0, (hi ^ lo).bit_length() - 1)
    return hi >> shift << shift


def align(g, bits, sign, exp, lo, hi, radix, early):
    """Factor an exponent into independent shift digits, folding the sign early if requested."""
    n = (hi - lo).bit_length()
    for start in range(0, n, radix):
        size = min(n - start, radix)
        dec = []
        for v in range(1 << size):
            allowed = [
                e
                for e in range(lo, hi + 1)
                if ((hi - e) >> start) & ((1 << size) - 1) == v
            ]
            dec.append(
                g.OR_t(
                    g.AND_n(
                        [
                            b ^ 1 ^ (e >> j & 1)
                            for j, b in enumerate(
                                exp[:n] if early and radix >= n else exp
                            )
                        ]
                    )
                    for e in allowed
                )
            )
        if start == 0 and early:
            if radix >= n and bits.count(0) >= 6:
                shifted = []
                for i in range(len(bits)):
                    live = [(sel, b) for sel, b in zip(dec, bits[i:]) if b]
                    masked = [g.AND(sel, g.XOR(sign, b)) for sel, b in live]
                    fallback = g.AND(sign, g.OR_t(sel for sel, b in live) ^ 1)
                    shifted.append(g.OR_t(masked + [fallback]))
                return shifted
            bits = [g.XOR(sign, b) for b in bits]
        bits = [
            g.OR_t(
                g.AND(
                    enable,
                    bits[i + (k << start)]
                    if i + (k << start) < len(bits)
                    else sign
                    if early
                    else 0,
                )
                for k, enable in enumerate(dec)
            )
            for i in range(len(bits))
        ]
    return bits if early else [g.XOR(sign, b) for b in bits]


def rounder(g, z, bins, m, split):
    """Synthesize a threshold only on distinguishing bits of adjacent cells."""

    def ge(bits, k):
        if k <= 0:
            return 1
        if k >= 1 << len(bits):
            return 0
        if len(bits) == 1:
            return bits[0]
        a = len(bits) // 2
        h, r = divmod(k, 1 << a)
        hi = ge(bits[a:], h)
        if not r:
            return hi
        return g.OR(ge(bits[a:], h + 1), g.AND(hi, ge(bits[:a], r)))

    ts = [1]
    for left, right in pairwise(bins):
        l, r = max(left), min(right)
        k = compact(l + 1, r) if l < r else r
        h, t = divmod(k, 1 << split)
        bit = ge(z[split:], h)
        if t:
            # On a boundary cell use any single residual literal separating both sides.
            lo = [x for x in left if x >> split == h]
            hi = [x for x in right if x >> split == h]
            low = None
            for j in reversed(range(split)):
                if all(not (x >> j & 1) for x in lo) and all(x >> j & 1 for x in hi):
                    low = z[j]
                    break
            if low is None:
                low = ge(z[:split], t)
            bit = g.OR(ge(z[split:], h + 1), g.AND(bit, low))
        ts.append(bit)
    ts.append(0)
    out = []
    for j in range(m):
        step = 1 << j
        out.append(
            g.OR_t(
                g.AND(ts[i], ts[i + step] ^ 1) for i in range(step, 1 << m, step * 2)
            )
        )
    return out + [ts[-2]]


def cubes(g, z, bins, m, block):
    """Cover the reachable aligned fractions by dropping unnecessary cube literals."""
    points = {x: y for y, rows in enumerate(bins) for x in rows}
    q = len(z)
    xs = sorted(points)
    full = (1 << len(xs)) - 1
    ones = [sum(1 << i for i, x in enumerate(xs) if x >> j & 1) for j in range(q)]

    def term(c):
        if not block:
            return g.AND_t([z[i] ^ 1 ^ v for i, v in c])
        return g.AND_t(
            [
                g.AND_n([z[i] ^ 1 ^ v for i, v in c if lo <= i < lo + block])
                for lo in range(q - block, -block, -block)
            ]
        )

    expressions = []
    for j in range(m + 1):
        on = sum(1 << i for i, x in enumerate(xs) if points[x] >> j & 1)
        candidates = []
        for target in (on, full ^ on):
            cubes = []
            uncovered = target
            while uncovered:
                x = xs[(uncovered & -uncovered).bit_length() - 1]
                cols = [b if x >> i & 1 else full ^ b for i, b in enumerate(ones)]
                upper = [full]
                for b in reversed(cols):
                    upper.append(upper[-1] & b)
                sel = []
                hit = full
                for i, b in enumerate(cols):
                    if hit & upper[q - i - 1] & ~target:
                        sel.append((i, x >> i & 1))
                        hit &= b
                cubes.append(sel)
                uncovered &= ~hit
            candidates.append((sum(1 + len(c) for c in cubes), target != on, cubes))
        _, inv, terms = min(candidates)
        expressions.append((terms, inv))
    return [g.OR_t(term(c) for c in terms) ^ inv for terms, inv in expressions]


def build(a):
    ref, m, c = CONFIG[a.bench]
    q = a.q
    size = 1 << m
    bias = (1 << (14 - m)) - 1
    inf = (2 * bias + 1) << m
    vals = [ref(x) for x in range(65536)]
    stops = vals.index(inf), vals.index(0, 32768) - 32768
    lo = min(
        i >> m
        for i in range(inf)
        if vals[i] != bias * size or vals[i + 32768] != bias * size
    )
    hi = (max(stops) - 1) >> m
    g = G(16)
    frac, exp, sign = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    scale = c * 2 ** (hi - bias - m + q)
    products = [int(u * scale) for u in range(size, 2 * size)]
    samples = []
    for s, stop in enumerate(stops):
        for mag in range(lo << m, stop):
            x = mag | (s << 15)
            i = mag % size
            d = hi - (mag >> m)
            k = ((products[i] >> d) ^ -s) >> q
            samples.append((x, i, d, s, k, vals[x] - (bias + k) * size))
    lower, upper = constrain(samples, products, m, q)
    if c == 1:
        prod = [0] * (q + hi - bias - m) + frac + [1]
    elif a.part:
        n = 1 << a.part
        low = [round(i * scale) for i in range(n)]
        high = []
        for j in range(0, size, n):
            l = max(lower[j + i] - v for i, v in enumerate(low))
            r = min(upper[j + i] - v for i, v in enumerate(low))
            high.append(compact(l, r) if l <= r else products[j])
        products = [x + y for x in high for y in low]
        w = max(products).bit_length()
        prod, _ = add2(
            Arith(g),
            rom(g, frac[: a.part], low, w),
            rom(g, frac[a.part :], high, w),
            0,
            "arr0",
        )
    else:
        products = [compact(l, r) for l, r in zip(lower, upper)]
        prod = rom(g, frac, products, max(products).bit_length())
    print("product", len(g.nodes), max(map(g.depth, prod)))
    bits = align(g, prod, sign, exp, lo, hi, a.radix, a.early)
    z = (bits + [sign] * 8)[: q + len(exp)]
    print("aligned", len(g.nodes), max(map(g.depth, z)))
    bins = [[] for _ in range(size + 1)]
    for x, i, d, s, k, y in samples:
        bins[y].append(((products[i] >> d) ^ -s) % (1 << q))
    if a.cube:
        mant = cubes(g, z[:q], bins, m, a.split)
        if a.mix:
            thresholds = rounder(g, z[:q], bins, m, q - m)
            print(
                "cubes depths",
                list(map(g.depth, mant)),
                "threshold depths",
                list(map(g.depth, thresholds)),
            )
            mant = mant[: a.mix] + thresholds[a.mix :]
    else:
        mant = rounder(g, z[:q], bins, m, a.split or q - m)
    print("rounder", len(g.nodes), max(map(g.depth, mant)))
    integer = z[q:]
    integer[-1] ^= 1
    field = [
        g.XOR(b, g.AND_t([t ^ 1 for t in integer[:i]])) for i, b in enumerate(integer)
    ]
    expout = [g.MUX(mant[m], b, d) for b, d in zip(integer, field)]
    cc = ConstCmp(g, g.inputs)
    tiny = cc.ge(m, 14, lo) ^ 1
    large = g.AND(sign ^ 1, cc.ge(0, 14, stops[0]))
    flush = g.AND(sign, cc.ge(0, 14, stops[1]))
    nan = cc.ge(0, 14, inf + 1)
    live = g.OR_t([tiny, large, flush]) ^ 1
    out = [g.AND(live, b) for b in mant[:m] + expout]
    out[m - 1] = g.OR(out[m - 1], nan)
    for j in range(m, 15):
        out[j] = g.OR_t([out[j], nan, large, tiny if j < 14 else 0])
    sim = g.simulate(out)
    errors = []
    for x, _, _, _, _, _ in samples:
        predicted = sum(((b >> x) & 1) << j for j, b in enumerate(sim))
        if predicted != vals[x]:
            errors.append((cc.eq(0, 15, x), predicted ^ vals[x]))
    print("errors", len(errors))
    return g, [
        g.XOR(b, g.OR_t(t for t, v in errors if v >> i & 1)) for i, b in enumerate(out)
    ] + [0]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=CONFIG)
    p.add_argument("--q", type=int, default=16)
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--radix", type=int, default=2)
    p.add_argument("--split", type=int, default=0)
    p.add_argument("--early", action="store_true")
    p.add_argument("--cube", action="store_true")
    p.add_argument("--mix", type=int, default=0)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    m = CONFIG[args.bench][1]
    if not m < args.q <= 22 or not 1 <= args.radix <= 5:
        p.error("use m < q <= 22 and 1 <= radix <= 5")
    if not (args.part == 0 or 2 <= args.part <= m - 2):
        p.error("split product needs at least two input bits per part")
    if (
        not 0 <= args.split < args.q
        or not 0 <= args.mix <= m
        or (args.mix and not args.cube)
    ):
        p.error("use 0 <= split < q and 0 <= mix <= m with --cube")
    g, y = build(args)
    print(args.bench, g.write(args.out, y))
