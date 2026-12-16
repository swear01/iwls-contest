#!/usr/bin/env python3
"""Fold saturation into the argument, or fit a centered low-cost interpolator.

python3 gen/seed12/exp.py ex200 fold --out exp.aig
"""

import argparse
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import ex221
from intarith import Arith, BitHeap, ConstCmp, add2
from seed11.exp import CONFIG as BASE
from seed11.exp import align, compact, constrain, cubes, rom, rounder
from structured_lib import G

CONFIG = {**BASE, "ex221": (ex221.f, 10, 1)}


def fold(g, prod, q, m, lo, hi, stops, early):
    """Force the signed fractional argument to all zeros or ones outside the live range."""
    sign = g.inputs[15]
    e = g.inputs[m:15]
    cc = ConstCmp(g, g.inputs)
    en = []
    for exp in range(hi, lo - 1, -1):
        sel = g.AND_n([b ^ 1 ^ (exp >> j & 1) for j, b in enumerate(e)])
        if exp == hi:
            ok = [cc.ge(0, m - 1, stop - (hi << m)) ^ 1 for stop in stops]
            sel = g.AND(sel, g.MUX(sign, ok[1], ok[0]))
        en.append(sel)
    bits = []
    for i in range(q + len(e)):
        terms = [(a, b) for a, b in zip(en, prod[i:]) if b]
        if early:
            values = [g.AND(a, g.XOR(sign, b)) for a, b in terms]
            values.append(g.AND(sign, g.OR_t(a for a, b in terms) ^ 1))
            bits.append(g.OR_t(values))
        else:
            bits.append(g.XOR(sign, g.OR_t(g.AND(a, b) for a, b in terms)))
    return bits


def off(g, z, bins, block, live, mix):
    """Cover each low output’s off-set and absorb the inactive region into its OR tree."""
    points = {x: y for y, rows in enumerate(bins) for x in rows}
    q = len(z)
    xs = sorted(points)
    full = (1 << len(xs)) - 1
    ones = [sum(1 << i for i, x in enumerate(xs) if x >> j & 1) for j in range(q)]

    def term(c, idx):
        if not block or idx == 0:
            return g.AND_t([z[i] ^ 1 ^ v for i, v in c])
        return g.AND_t(
            [
                g.AND_n([z[i] ^ 1 ^ v for i, v in c if lo <= i < lo + block])
                for lo in range(q - block, -block, -block)
            ]
        )

    expressions = []
    for j in range(mix):
        on = sum(1 << i for i, x in enumerate(xs) if points[x] >> j & 1)
        target = full ^ on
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
        expressions.append(cubes)
    return [
        g.OR_t([term(c, j) for c in terms] + [live ^ 1]) ^ 1
        for j, terms in enumerate(expressions)
    ]


def fit(g, z, bins, m, a):
    """A shared curvature table plus per-row affine fit accounting for omitted partial products."""
    q = len(z)
    h, p = a.index, a.prec
    unit = 1 << p
    w = q - h
    shift = q - m
    lowmask = (1 << w) - 1
    # The quadratic term varies smoothly across the address domain.
    # Use only the top address bit to select between two curvature scales.
    c = a.curve
    if c:
        table = [
            round(
                2 ** ((j + 0.5) / 2)
                * math.log(2) ** 2
                * 2 ** (p + m - 2 * h - 1)
                * ((u + 0.5) / (1 << c) - 0.5) ** 2
            )
            for j in range(2)
            for u in range(1 << c)
        ]
    else:
        table = [0, 0]
    rows = [[] for _ in range(1 << h)]
    for y, xs in enumerate(bins):
        for x in xs:
            k = x >> w
            extra = table[((x >> (w - c)) % (1 << c)) | ((x >> (q - 1)) << c)]
            rows[k].append((x & lowmask, (y << p) - extra))
    coeff = []
    for k, row in enumerate(rows):
        center = round(unit * math.log(2) * 2 ** ((k + 0.5) / (1 << h)))
        best = (-1, 0)
        for s in range(center - 5, center + 6):
            omitted = [(s << i) & ((1 << a.drop) - 1) for i in range(a.drop)]
            scores = sorted(
                y
                - (
                    (x * s - sum(t for i, t in enumerate(omitted) if x >> i & 1))
                    >> shift
                )
                for x, y in row
            )
            begin = 0
            for i, b in enumerate(scores):
                while b - scores[begin] >= unit:
                    begin += 1
                key = (i - begin + 1, -abs(s - center))
                if key > best:
                    best = key
                    base, slope = b, s
        coeff.append((base << (p + 1)) | slope)
    abc = rom(g, z[w:], coeff, m + 2 * p + 2)
    heap = BitHeap(Arith(g, "depth" if a.adder == "arr0" else "area"), q + p + 1)
    for j, b in enumerate(abc[p + 1 :]):
        heap.add(b, j + shift)
    for i, b in enumerate(z[:w]):
        for j, s in enumerate(abc[: p + 1]):
            if i + j >= a.drop:
                heap.add(g.AND(b, s), i + j)
    if max(table):
        extra = rom(g, z[w - c : w] + [z[-1]], table, max(table).bit_length())
        for i, b in enumerate(extra):
            heap.add(b, i + shift)
    print("coeff", len(g.nodes), max(map(g.depth, abc)))
    heap.compress("tdm")
    return heap.finish(a.adder)[shift + p :]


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
    if a.mode == "fold":
        z = fold(g, prod, q, m, lo, hi, stops, a.early)
    else:
        bits = align(g, prod, sign, exp, lo, hi, a.radix, a.early)
        z = (bits + [sign] * 8)[: q + len(exp)]
    print("align", len(g.nodes), max(map(g.depth, z)))
    bins = [[] for _ in range(size + 1)]
    for x, i, d, s, k, y in samples:
        bins[y].append(((products[i] >> d) ^ -s) % (1 << q))
    if a.mode == "fold":
        bins[0].append(0)
        bins[-1].append((1 << q) - 1)
        masks = cubes(g, z[:q], bins, m, a.block)
        thresholds = rounder(g, z[:q], bins, m, q - m)
        mant = masks[: a.mix] + thresholds[a.mix :]
    elif a.mode == "off":
        cc = ConstCmp(g, g.inputs)
        live = g.AND(
            cc.ge(m, 14, lo),
            g.MUX(sign, cc.ge(0, 14, stops[1]), cc.ge(0, 14, stops[0])) ^ 1,
        )
        mant = (
            off(g, z[:q], bins, a.block, live, a.mix)
            + rounder(g, z[:q], bins, m, q - m)[a.mix :]
        )
    else:
        mant = fit(g, z[:q], bins, m, a)
        # Detect exponent carry independently, before the interpolation sum.
        boundary = min(bins[-1])
        mant[m] = ConstCmp(g, z).ge(0, q - 1, boundary)
    print("rounded", len(g.nodes), list(map(g.depth, mant)))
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
    if a.mode == "fold":
        out[:m] = mant[:m]
    if a.mode == "off":
        out[: a.mix] = mant[: a.mix]
    out[m - 1] = g.OR(out[m - 1], nan)
    for j in range(m, 15):
        out[j] = g.OR_t([out[j], nan, large, tiny if j < 14 else 0])
    sim = g.simulate(out)
    sim = [b.to_bytes(8192, "little") for b in sim]
    errors = []
    corrections = []
    for x in range(65536):
        predicted = sum(((b[x // 8] >> (x % 8)) & 1) << j for j, b in enumerate(sim))
        if predicted != vals[x]:
            errors.append((cc.eq(0, 15, x), predicted ^ vals[x]))
            corrections.append(vals[x])
    print("errors", len(errors))
    if a.mode == "fit":
        # Treat sparse exceptions as set/reset controls shared with saturation.
        for j, b in enumerate(mant[:m]):
            zeroes = [
                t
                for (t, d), y in zip(errors, corrections)
                if ((d >> j) & 1 and not (y >> j) & 1)
            ]
            ones = [t for (t, d), y in zip(errors, corrections) if ((d & y) >> j) & 1]
            enabled = g.AND(live, g.OR_t(zeroes) ^ 1)
            if j == m - 1:
                ones.append(nan)
            out[j] = g.OR(g.AND(enabled, b), g.OR_t(ones))
        errors = [(t, d >> m << m) for t, d in errors]
    return g, [
        g.XOR(b, g.OR_t(t for t, v in errors if v >> i & 1)) for i, b in enumerate(out)
    ] + [0]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=CONFIG)
    p.add_argument("mode", choices=["fold", "fit", "off"])
    p.add_argument("--q", type=int, default=16)
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--early", action="store_true")
    p.add_argument("--mix", type=int, default=3)
    p.add_argument("--block", type=int, default=0)
    p.add_argument("--radix", type=int, default=2)
    p.add_argument("--index", type=int, default=6)
    p.add_argument("--drop", type=int, default=6)
    p.add_argument("--prec", type=int, default=8)
    p.add_argument("--curve", type=int, default=4)
    p.add_argument("--adder", choices=("arr0", "ripple"), default="arr0")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    m = CONFIG[a.bench][1]
    if not m < a.q <= 22 or not 1 <= a.radix <= 5:
        p.error("expected m < q <= 22 and radix in 1..5")
    if a.part and not 2 <= a.part <= m - 2:
        p.error("each table must have at least two input bits")
    if not 0 <= a.mix <= m or a.block < 0:
        p.error("invalid output count or block size")
    if a.mode == "fit" and not (
        2 <= a.index <= m
        and 0 <= a.curve <= a.q - a.index
        and 4 <= a.prec <= 12
        and 0 <= a.drop <= a.q
    ):
        p.error("invalid row, curvature, precision or truncation width")
    g, y = build(a)
    print(a.bench, g.write(a.out, y))
