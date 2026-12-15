#!/usr/bin/env python3
"""Aligned exponentials with a shared threshold bank or fitted affine segments.

python3 gen/seed9/exps.py ex200 cuts --q 15 --out example.aig
"""

import argparse
import math
import subprocess
import sys
import tempfile
from bisect import bisect_right
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import ex200
import ex202
import ex221
from intarith import Arith, BitHeap, ConstCmp, add2, thermo_to_bin
from structured_lib import G, instantiate

CONFIG = {
    "ex200": (ex200.f, 7, math.log2(math.e)),
    "ex202": (ex202.f, 7, math.log2(10)),
    "ex221": (ex221.f, 10, 1),
}


def rom(g, inputs, words, width):
    with tempfile.TemporaryDirectory(dir=".") as d:
        p = Path(d)
        cols = ["".join(str(w >> j & 1) for w in reversed(words)) for j in range(width)]
        (p / "t.truth").write_text("\n".join(cols) + "\n")
        subprocess.run(
            [
                "abc",
                "-q",
                (
                    "read_truth -xf t.truth; collapse; sop; fx; strash; "
                    "dc2; &get -n; &b; &b; &put; write_aiger t.aig"
                ),
            ],
            cwd=p,
            check=True,
        )
        return instantiate(g, p / "t.aig", inputs)


def cuts(g, z, rows, m, split, fast):
    """Fit monotone transitions, sharing upper and lower half comparators."""
    q = len(z)
    cuts = []
    for y in range(1, (1 << m) + 1):
        left = max((x for x, v, _ in rows if v == y - 1), default=-1)
        right = min((x for x, v, _ in rows if v == y), default=1 << q)
        cut = (
            right
            if left >= right
            else next(
                right >> j << j for j in range(q, -1, -1) if right >> j << j > left
            )
        )
        cuts.append(cut)

    def ge(bits, k):
        if k <= 0:
            return 1
        if k >= 1 << len(bits):
            return 0
        if len(bits) == 1:
            return bits[0]
        if fast and len(bits) < q:
            return g.OR_t(
                g.AND_t(
                    [
                        b
                        for j, b in enumerate(bits)
                        if j == i or (j > i and (k - 1) >> j & 1)
                    ]
                )
                for i in range(len(bits))
                if not ((k - 1) >> i & 1)
            )
        n = split if len(bits) == q else len(bits) // 2
        h, l = divmod(k, 1 << n)
        hi = ge(bits[n:], h)
        if l == 0:
            return hi
        return g.OR(ge(bits[n:], h + 1), g.AND(hi, ge(bits[:n], l)))

    t = [1] + [ge(z, k) for k in cuts]
    return thermo_to_bin(g, t, 1 << m, m) + [t[-1]], lambda x: bisect_right(cuts, x)


def affine(g, z, rows, m, a):
    """Fit integer affine lines by maximizing covered rounding intervals."""
    q, h, p = len(z), a.index, a.prec
    w = q - h
    shift = q - m
    unit = 1 << p

    def product(x, s):
        if not a.drop:
            return x * s
        return x * s - sum(
            ((s << i) & ((1 << a.drop) - 1)) for i in range(a.drop) if x >> i & 1
        )

    bins = [[] for _ in range(1 << h)]
    for x, y, _ in rows:
        bins[x >> w].append((x % (1 << w), y))
    table = []
    for k, row in enumerate(bins):
        center = round(unit * math.log(2) * 2 ** ((k + 0.5) / (1 << h)))
        best = -1
        for s in range(center - a.window, center + a.window + 1):
            low = sorted((y << p) - (product(x, s) >> shift) for x, y in row)
            start = 0
            for end, b in enumerate(low):
                while b - low[start] >= unit:
                    start += 1
                if end - start > best:
                    best, slope, base = end - start, s, b
        table.append((slope, base) if row else (0, 0))

    def predict(f):
        s, b = table[f >> w]
        return ((product(f % (1 << w), s) >> shift) + b) >> p

    words = [(b << (p + 1)) | s for s, b in table]
    bits = rom(g, z[w:], words, m + 2 * p + 2)
    heap = BitHeap(Arith(g), q + p + 1)
    for j, b in enumerate(bits[p + 1 :]):
        heap.add(b, shift + j)
    for i, x in enumerate(z[:w]):
        for j, y in enumerate(bits[: p + 1]):
            if i + j >= a.drop:
                heap.add(g.AND(x, y), i + j)
    heap.compress("tdm")
    return heap.finish(a.adder)[shift + p :], predict


def build(a):
    ref, m, scale = CONFIG[a.bench]
    q = a.q
    mask = (1 << q) - 1
    bias = (1 << (14 - m)) - 1
    one, inf = bias << m, (2 * bias + 1) << m
    vals = [ref(i) for i in range(65536)]
    stops = vals.index(inf), vals.index(0, 32768) - 32768
    lo = min(i >> m for i in range(inf) if vals[i] != one or vals[i + 32768] != one)
    hi = (max(stops) - 1) >> m
    g = G(16)
    frac, exp, sign = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    products = [
        int((scale * u) * 2 ** (hi - bias - m + q)) for u in range(1 << m, 2 << m)
    ]
    if scale == 1:
        prod = [0] * (q + hi - bias - m) + frac + [1]
    elif a.part:
        # Only two small tables are required if each partial product is
        # quantized before addition. Fit the thresholds on these actual sums.
        part = a.part
        mul = scale * 2 ** (hi - bias - m + q)
        low = [round(i * mul) for i in range(1 << part)]
        high = [round(((1 << m) + (i << part)) * mul) for i in range(1 << (m - part))]
        products = [x + y for x in high for y in low]
        width = max(products).bit_length()
        prod, _ = add2(
            Arith(g),
            rom(g, frac[:part], low, width),
            rom(g, frac[part:], high, width),
            0,
            "sklansky",
        )
    else:
        prod = rom(g, frac, products, max(products).bit_length())
    print("product", len(g.nodes), max(map(g.depth, prod)))
    rows = []
    for s, stop in enumerate(stops):
        for mag in range(lo << m, stop):
            x = mag | (s << 15)
            v = products[mag % (1 << m)] >> (hi - (mag >> m)) ^ -s
            rows.append((v & mask, vals[x] - ((bias + (v >> q)) << m), x))
    # Factor the one-hot exponent decode into consecutive groups of shift digits.
    for start in range(0, (hi - lo).bit_length(), a.radix):
        n = min(a.radix, (hi - lo).bit_length() - start)
        enables = [
            g.OR_t(
                g.AND_t([b ^ 1 ^ ((e >> j) & 1) for j, b in enumerate(exp)])
                for e in range(lo, hi + 1)
                if (hi - e) >> start & ((1 << n) - 1) == k
            )
            for k in range(1 << n)
        ]
        prod = [
            g.OR_t(
                g.AND(s, prod[i + (k << start)])
                for k, s in enumerate(enables)
                if i + (k << start) < len(prod)
            )
            for i in range(len(prod))
        ]
    z = [g.XOR(b, sign) for b in (prod + [0] * 8)[: q + len(exp)]]
    print("aligned", len(g.nodes), max(map(g.depth, z)))
    if a.mode == "cuts":
        mant, predict = cuts(g, z[:q], rows, m, a.split or q - m, a.fast)
    else:
        mant, predict = affine(g, z[:q], rows, m, a)
    print("rounded", len(g.nodes), max(map(g.depth, mant)))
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
    for i in range(m, 15):
        out[i] = g.OR_t([out[i], nan, large, tiny if i < 14 else 0])
    wrong = [
        (cc.eq(0, 15, x), vals[x] ^ (vals[x] - y + predict(f)))
        for f, y, x in rows
        if y != predict(f)
    ]
    print("exceptions", len(wrong))
    out = [
        g.XOR(b, g.OR_t(h for h, v in wrong if v >> i & 1)) for i, b in enumerate(out)
    ]
    return g, out + [0]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=CONFIG)
    p.add_argument("mode", choices=["cuts", "affine"])
    p.add_argument("--q", type=int, default=15)
    p.add_argument("--split", type=int, default=0)
    p.add_argument("--radix", type=int, default=2)
    p.add_argument("--index", type=int, default=6)
    p.add_argument("--prec", type=int, default=8)
    p.add_argument("--window", type=int, default=9)
    p.add_argument("--drop", type=int, default=0)
    p.add_argument("--fast", action="store_true")
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--adder", choices=["ripple", "sklansky"], default="ripple")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    g, y = build(args)
    print(args.bench, g.write(args.out, y))
