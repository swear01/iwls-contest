"""Cubic powers via alternating row calibration and shared displacement tables.

Example: python3 gen/seed12/cbrt.py ex236 out.aig --config 5622
"""

import argparse
import importlib
import sys
from functools import lru_cache
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from seed8.cube import decode
from seed8.root3 import merge, product, shared, sum_bits
from seed11.power import ge, quotient, triple


@lru_cache(None)
def products(a, size, drop):
    return [product(a, i, drop) for i in range(size)]


def overlap(v, scale, prefer=0):
    """Find the point covered by the most intervals [v_i, v_i + scale)."""
    v.sort()
    best = len(v) + 1
    offset = prefer
    left = 0
    for right, x in enumerate(v):
        while x - v[left] >= scale:
            left += 1
        errors = len(v) - 1 - right + left
        if errors <= best:
            b = min(v[left] + scale - 1, max(x, prefer))
            if errors < best or abs(b - prefer) < abs(offset - prefer):
                best, offset = errors, b
    return best, offset


def train(data, prec, drop, curves, passes, fold):
    """Each sample constrains the allowed row intercept or its shared column displacement."""
    scale = 1 << (prec - drop)
    size = len(curves[0])
    cand = []
    for l, row in data:
        n = len(row)
        delta = row[-1] - row[0]
        a0 = max(0, ((delta - 3) << prec) // (n - 1))
        a1 = 1 + ((delta + 3) << prec) // (n - 1)
        choices = []
        for a in range(a0, a1):
            p = products(a, size, drop)
            vals = [v * scale - p[l + i] for i, v in enumerate(row)]
            choices.append((a, vals))
        cand.append((l, choices))
    for it in range(passes + 1):
        groups = [[[] for _ in range(size)] for _ in curves]
        rows = []
        for l, choices in cand:
            best = None
            for k, t in enumerate(curves):
                for a, vals in choices:
                    v = [y - t[l + i] for i, y in enumerate(vals)]
                    count, b = overlap(v.copy(), scale)
                    rank = (
                        max(
                            1, (max(v) - b + scale - 1) // scale, (b - min(v)) // scale
                        ),
                        count,
                        a.bit_count(),
                        k,
                        b.bit_count(),
                    )
                    if best is None or rank < best[0]:
                        best = rank, k, a, b, vals
            _, k, a, b, vals = best
            fix = []
            for i, y in enumerate(vals, l):
                groups[k][min(i, size - 1 - i) if fold else i].append(y - b)
                fix.append((y - b - curves[k][i] + scale - 1) // scale)
            rows.append((k, a, b, fix))
        if it == passes:
            return rows, curves
        for k, t in enumerate(curves):
            for i, vals in enumerate(groups[k]):
                if vals:
                    _, v = overlap(vals, scale, t[i])
                    t[i] = v
                    if fold:
                        t[size - 1 - i] = v


def prepare(bench, bits, prec, drop, classes, passes, fold):
    f = importlib.import_module(bench).f
    root = bench.endswith(("7", "9"))
    inv = bench.endswith(("8", "9"))
    M = 10 if bench.startswith("ex23") else 7
    base = ((1 << (14 - M)) - 1) << M
    n = 1 << M
    size = 1 << bits
    vals = [f(base + i) - base for i in range(n * (3 if root else 1))]
    data = []
    layout = []
    for i in range(0, len(vals), size):
        cuts = [0, size]
        if not root:
            for c in (267, 602):
                if i < c < i + size:
                    cuts.insert(1, c - i)
        for l, h in pairwise(cuts):
            layout.append((i, l, h))
            data.append((l, [y ^ -int(inv) for y in vals[i + l : i + h]]))
    q = prec - drop
    amp = {
        "ex236": -0.58,
        "ex238": 1.18,
        "ex237": 0.052,
        "ex239": 0.121,
        "ex217": 0.032,
        "ex219": 0.065,
    }[bench]
    factor = (size / (64 if root and M == 10 else 16 if root else 32)) ** 2
    curves = []
    for j in range(classes):
        peak = amp * factor * (1 << q) * (1 + 1.45 * ((j + 0.5) / classes - 0.5))
        curves.append(
            [
                round(peak * 4 * i * (size - 1 - i) / (size - 1) ** 2)
                for i in range(size)
            ]
        )
    rows, tabs = train(data, prec, drop, curves, passes, fold)
    return layout, rows, tabs


def exp_cube(g, m, e, s, inv):
    """Saturate the shifted exponent and carry the normalization class into 3e."""
    nz = g.OR_n(m)
    nan = g.AND(g.AND_n(e), nz)
    a, b = ge(g, m, 267), ge(g, m, 602)
    if inv:
        start = ge(g, e, 9, b)
        stop = ge(g, e, 19, b)
        offset = [g.OR(nz ^ 1, g.AND(a, b ^ 1)), g.OR(nz ^ 1, b), nz]
        sat = g.OR(start ^ 1, nan)
    else:
        start = ge(g, e, 10, a)
        stop = ge(g, e, 20, a)
        offset = [g.AND(a, b ^ 1), b ^ 1, b]
        sat = stop
    live = g.AND(start, stop ^ 1)
    y = triple(g, e, offset)
    out = [g.OR(sat, g.AND(live, v ^ inv)) for v in y]
    if not inv:
        # Single boundary at the smallest normal number after FP16 rounding.
        out[0] = g.OR(
            out[0],
            g.AND(
                g.AND_n([x ^ (1 - (10 >> i & 1)) for i, x in enumerate(e)]),
                g.AND(ge(g, m, 266), a ^ 1),
            ),
        )
    return out + [g.AND(s, nan ^ 1)], live, nan


def fast_sum(g, cols, q, slack):
    """Compress early arrivals, then choose carry intervals by local arrival times."""
    from functools import cache

    ps, gs, sums = [], [], []
    for col, nxt in zip(cols, cols[1:] + [[]]):
        col = [v for v in col if v]
        while len(col) > 2:
            col.sort(key=g.depth, reverse=True)
            a, b = col.pop(), col.pop()
            c = col.pop() if g.depth(col[-1]) - g.depth(b) < slack else 0
            ab = g.AND(a, b)
            prop = g.OR(a, b)
            u = g.AND(prop, ab ^ 1)
            if g.depth(c) > g.depth(prop) or slack == 1:
                nxt.append(g.OR(ab, g.AND(prop, c)))
                col.append(g.XOR(u, c))
            else:
                pc = g.AND(u, c)
                nxt.append(g.OR(ab, pc))
                col.append(g.AND(g.OR(u, c), pc ^ 1))
        a, b = (col + [0, 0])[:2]
        gs.append(g.AND(a, b))
        ps.append(g.OR(a, b))
        sums.append(g.AND(gs[-1] ^ 1, ps[-1]))

    @cache
    def prop(l, h):
        return merge(g, [a ^ 1 for a in ps[l:h]]) ^ 1

    @cache
    def carry(l, h):
        if h == l:
            return 0
        if h == l + 1:
            return gs[l]
        choices = []
        for k in range(h - 1, l, -1):
            term = g.AND(prop(k, h), carry(l, k))
            choices.append(g.OR(carry(k, h), term))
        return min(choices, key=g.depth)

    return [(sums[j], carry(0, j)) for j in range(q, len(cols))]


def parallel_remainder(g, e):
    """Parallel three-way reduction using weighted exponent digits."""

    def mod3(addr):
        if len(addr) == 1:
            return [addr[0] ^ 1, addr[0], 0]
        k = len(addr) // 2
        a, b = mod3(addr[:k]), mod3(addr[k:])
        return [
            merge(g, [g.AND(x, a[(r - (i << k)) % 3]) for i, x in enumerate(b)])
            for r in range(3)
        ]

    t = mod3(e)
    return [t[((1 << (len(e) - 1)) - 1 + i) % 3] for i in range(3)]


def bank_lut(g, hi, r, coeff, width):
    """Form each residue bank before gating with late exponent signals."""
    bank = []
    for k, en in enumerate(r):
        subset = coeff[k * len(hi) : (k + 1) * len(hi)]
        bits = []
        for j in range(width):
            hit = [x for x, v in zip(hi, subset) if v >> j & 1]
            if len(hit) * 2 > len(hi):
                b = merge(g, [x for x in hi if x not in hit]) ^ 1
            else:
                b = merge(g, hit)
            bits.append(g.AND(b, en))
        bank.append(bits)
    return [merge(g, bs) for bs in zip(*bank)]


def short_lut(g, addr, r, coeff, width):
    """Predecode every 3-input mask once and combine it with upper selectors."""
    from seed8.root3 import tiny

    lib = tiny(g, addr[:3])
    upper = decode(g, addr[3:])
    count = 1 << len(addr)
    bank = []
    for k, en in enumerate(r):
        subset = coeff[k * count : (k + 1) * count]
        bits = []
        for j in range(width):
            parts = []
            for i, sel in enumerate(upper):
                mask = sum(
                    (y >> j & 1) << b for b, y in enumerate(subset[8 * i : 8 * i + 8])
                )
                parts.append(g.AND(sel, lib[mask]))
            bits.append(g.AND(en, merge(g, parts)))
        bank.append(bits)
    return [merge(g, bs) for bs in zip(*bank)]


def build(bench, output, config, passes=2, fold=True, speed=0):
    bits, prec, drop, classes = map(int, config)
    root = bench.endswith(("7", "9"))
    inv = bench.endswith(("8", "9"))
    M = 10 if bench.startswith("ex23") else 7
    n = 1 << M
    q = prec - drop
    width = M + q
    size = 1 << bits
    g = AIG(16)
    m, e, s = g.inputs[:M], g.inputs[M:15], g.inputs[15]
    layout, rows, curves = prepare(bench, bits, prec, drop, classes, passes, fold)
    if root:
        exp, r, live, nan = quotient(g, e, g.OR_n(m), g.AND_n(m), inv, True)
        if speed:
            r = parallel_remainder(g, e)
        tail = exp + [g.AND(s, nan ^ 1)]
    else:
        tail, live, nan = exp_cube(g, m, e, s, inv)
        r = [1]
    lo = m[:bits]
    hi = decode(g, m[bits:])
    sels = []
    for i, l, h in layout:
        sel = g.AND(hi[(i % n) >> bits], r[i // n])
        if l:
            sel = g.AND(sel, ge(g, lo, l))
        if h < size:
            sel = g.AND(sel, ge(g, lo, h) ^ 1)
        sels.append(sel)
    err = [v for _, _, _, fix in rows for v in fix]
    if max(map(abs, err)) > 1:
        raise ValueError(
            "multi-bit residual, choose smaller blocks or higher precision"
        )
    neg = int(-1 in err)
    off = [min(t) for t in curves]
    coeff = [
        (a << width) | ((b + off[k] - (neg << q)) & ((1 << width) - 1))
        for k, a, b, _ in rows
    ]
    if speed >= 20:
        bp = short_lut(g, m[bits:], r, coeff, max(coeff).bit_length())
    elif speed >= 10:
        bp = bank_lut(g, hi if root else sels, r, coeff, max(coeff).bit_length())
    else:
        bp = shared(g, [], sels, coeff, max(coeff).bit_length())
    cols = [[b] for b in bp[:width]]
    dec = decode(g, lo)
    for sign in (-1, 1):
        terms = []
        for sel, (_, l, h), (_, _, _, fix) in zip(sels, layout, rows):
            hits = [dec[i] for i, v in enumerate(fix, l) if v == sign]
            if hits:
                terms.append(g.AND(sel, merge(g, hits)))
        if terms:
            cols[q].append(merge(g, terms) ^ (sign < 0))
    mask = decode(g, [g.XOR(v, lo[-1]) for v in lo[:-1]]) if fold else dec
    bend = []
    for k, t in enumerate(curves):
        hit = [sel for sel, row in zip(sels, rows) if row[0] == k]
        en = (
            merge(g, hit)
            if len(hit) * 2 <= len(sels)
            else merge(g, [sel for sel in sels if sel not in hit]) ^ 1
        )
        for j in range((max(t) - min(t)).bit_length()):
            if j == len(bend):
                bend.append([])
            pat = merge(
                g, [lit for i, lit in enumerate(mask) if (t[i] - off[k]) >> j & 1]
            )
            bend[j].append(g.AND(en, pat))
    for col, terms in zip(cols, bend):
        col.append(merge(g, terms))
    for i, x in enumerate(lo):
        for j, y in enumerate(bp[width:]):
            if 0 <= i + j - drop < width:
                cols[i + j - drop].append(g.AND(x, y))
    z = fast_sum(g, cols, q, speed % 10) if speed else sum_bits(g, cols, True)[q:]
    if speed:
        mo = []
        for j, (a, b) in enumerate(z):
            d = a ^ inv
            special = nan if j == M - 1 else 0
            out = g.MUX(
                b, g.OR(special, g.AND(live, d ^ 1)), g.OR(special, g.AND(live, d))
            )
            ordinary = g.OR(special, g.AND(live, g.XOR(d, b)))
            mo.append(min((ordinary, out), key=g.depth))
    else:
        mo = [g.AND(live, v ^ inv) for v in z]
        mo[-1] = g.OR(mo[-1], nan)
    a, d = g.write(output, mo + tail)
    print(bench, config, passes, fold, a, d, sum(map(abs, err)), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "bench", choices=["ex217", "ex219", "ex236", "ex237", "ex238", "ex239"]
    )
    p.add_argument("output")
    p.add_argument(
        "--config",
        default="4511",
        help="Four digits: low address bits, slope precision, product bits dropped, number of displacement tables",
    )
    p.add_argument("--passes", type=int, default=2)
    p.add_argument("--unfold", action="store_false", dest="fold")
    p.add_argument(
        "--speed",
        type=int,
        default=0,
        help="0: compact. Otherwise units digit controls carry slack, tens selects shared (0), banked (1) or three-input (2) LUT.",
    )
    args = p.parse_args()
    if len(args.config) != 4 or not args.config.isdecimal() or args.passes < 0:
        p.error("expected four configuration digits and nonnegative passes")
    bits, prec, drop, classes = map(int, args.config)
    width = 10 if args.bench.startswith("ex23") else 7
    if not (3 <= bits <= min(width, 7) and drop < prec and classes > 0):
        p.error("invalid row width, dropped bits or displacement count")
    if args.speed not in (0, 2, 4, 12, 21, 22, 23, 25):
        p.error("unsupported speed code")
    if args.speed >= 20 and (args.bench in ("ex236", "ex238") or bits > width - 3):
        p.error(
            "three-input LUTs need a root operation with at least three upper address bits"
        )
    build(**vars(args))
