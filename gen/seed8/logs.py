#!/usr/bin/env python3
"""Exact ln/log10 using output-exponent thresholds and interval-fitted ROMs.

All positive normal inputs including the two binades straddling unity use the same
fixed-point sum. Its exponent-dependent half ULP is folded into the offset.
For each fraction, intersect the compatible rounding constraints across
input exponents. A small ROM or segmented sum is fitted
to these intervals. Sparse XORs handle cases below the fixed-point precision.

    python3 gen/seed8/logs.py ex225 --q 19 --b 3 --high 5 --mask --out ex225.aig
    python3 gen/seed8/logs.py ex203 --q 14 --split --mask --out ex203.aig
"""

import argparse
import importlib
import math
import subprocess
import sys
import tempfile
from collections import defaultdict
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from intarith import Arith, BitHeap
from structured_lib import G, instantiate


def rom(g, xs, values, width, script):
    cols = [
        sum(((v >> j) & 1) << i for i, v in enumerate(values)) for j in range(width)
    ]
    lookup = {0: 0, (1 << len(values)) - 1: 1}
    active = list(dict.fromkeys(c for c in cols if c not in lookup))
    if active:
        with tempfile.TemporaryDirectory(dir=".") as tmp:
            path = Path(tmp)
            (path / "t.truth").write_text(
                "".join(format(c, f"0{len(values)}b") + "\n" for c in active)
            )
            cmd = {
                "sop": "sop; fx; strash; dc2; balance",
                "mux": "reorder; muxes; strash; dc2; balance",
                "fast": "sop; fx; strash; dc2; &get -n; &b; &put",
            }[script]
            subprocess.run(
                [
                    "abc",
                    "-q",
                    "read_truth -xf t.truth; collapse; " + cmd + "; write_aiger t.aig",
                ],
                cwd=path,
                check=True,
            )
            lookup.update(zip(active, instantiate(g, path / "t.aig", xs)))
    return [lookup[c] for c in cols]


def eq(g, xs, val):
    return g.AND_n(b ^ 1 ^ (val >> j & 1) for j, b in enumerate(xs))


def ge(g, xs, n):
    if not n:
        return 1
    if n >= 1 << len(xs):
        return 0
    k = len(xs) // 2
    if k == 0:
        return xs[0]
    hi, lo = divmod(n, 1 << k)
    return g.OR(ge(g, xs[k:], hi + 1), g.AND(eq(g, xs[k:], hi), ge(g, xs[:k], lo)))


def fit(bounds, nominal, b, h):
    """Fit two overlapping ROMs using alternating interval projections."""
    n, size = len(nominal), 1 << b
    a = [round(sum(nominal[i : i + size]) / size) for i in range(0, n, size)]
    mid = n.bit_length() - 1 - h - b
    idx = [(i >> (mid + b) << b) | (i % size) for i in range(n)]
    groups = [[] for _ in range(1 << (h + b))]
    for i, j in enumerate(idx):
        groups[j].append(i)

    def center(indices, offset):
        ends = []
        for i in indices:
            off = offset(i)
            ends.extend(x - off for x in bounds[i])
        ends.sort()
        return (ends[len(indices) - 1] + ends[len(indices)]) // 2

    for _ in range(4):
        c = [center(ids, lambda i, a=a: a[i >> b]) for ids in groups]
        a = [
            center(range(j, j + size), lambda i, c=c: c[idx[i]])
            for j in range(0, n, size)
        ]
    base = min(c)
    return [v + base for v in a], [v - base for v in c], idx


def build(bench, q, b, high, script, adder, repair, split=False, radix=0, mask=False):
    m = 10 if bench in ("ex223", "ex225") else 7
    n, e = 1 << m, 15 - m
    bias, em = (1 << (e - 1)) - 1, (1 << e) - 1
    ref = importlib.import_module(bench).f
    log = math.log10 if bench.endswith("5") else math.log
    scale = 1 << q
    nominal = [log(1 + i / n) * scale for i in range(n)]
    bounds = [[-scale, scale] for _ in range(n)]
    g = G(16)
    f, exp, sign = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    rows, shifts = [], defaultdict(list)
    targets = []
    kq = log(2) * scale
    exp_parts = [
        [round(i * kq) for i in range(16)],
        [round((i * 16 - bias) * kq) for i in range(1 << (e - 4))],
    ]
    # At fixed p, log(2**p * (1 + f)) is monotone. Its rounded
    # exponent changes only at the boundaries of contiguous ranges.
    intervals = defaultdict(list)
    for ev in range(1, em):
        p = ev - bias
        neg = p < 0
        enable = eq(g, exp, ev) if not split else None
        ys = [ref(ev * n + i) for i in range(n)]
        targets.extend(ys)
        pos = 0
        for k, group in groupby(ys, key=lambda y: ((y >> m) & em) - bias):
            end = pos + len(list(group))
            if k != -bias:
                if split:
                    if intervals[k] and intervals[k][-1][1] == ev * n + pos:
                        intervals[k][-1][1] = ev * n + end
                    else:
                        intervals[k].append([ev * n + pos, ev * n + end])
                else:
                    sel = g.AND(enable, g.AND(ge(g, f, pos), ge(g, f, end) ^ 1))
                    shifts[k].append(sel)
                shift = q + k - m
                half = 1 << max(shift - 1, 0)
                if split:
                    pk = exp_parts[0][ev % 16] + exp_parts[1][ev // 16]
                else:
                    pk = round(p * kq)
                # Negative results are complemented after the shift.
                # ~half subtracts the same rounding bias plus one LSB.
                off = pk + (~half if neg else half)
                if not split:
                    rows.append((sel, off))
                if shift > 0:
                    for i in range(pos, end):
                        mag = n + (ys[i] & (n - 1))
                        lo = ((~mag if neg else mag) << shift) - off
                        hi = lo + (1 << shift) - 1
                        l, u = bounds[i]
                        if max(l, lo) <= min(u, hi):
                            bounds[i] = [max(l, lo), min(u, hi)]
            pos = end
    for k, spans in intervals.items():
        for l, u in spans:
            left = g.OR(
                ge(g, exp, l // n + 1), g.AND(eq(g, exp, l // n), ge(g, f, l % n))
            )
            right = g.OR(
                ge(g, exp, u // n + 1), g.AND(eq(g, exp, u // n), ge(g, f, u % n))
            )
            shifts[k].append(g.AND(left, right ^ 1))
    sels = {k: g.OR_t(ls) for k, ls in shifts.items()}
    width = q + max(sels)
    heap = BitHeap(Arith(g, "depth"), width)
    neg = ge(g, exp, bias) ^ 1
    if split:
        for xs, words in zip((exp[:4], exp[4:]), exp_parts):
            for j in range(width):
                heap.add(
                    g.OR_t(eq(g, xs, i) for i, w in enumerate(words) if (w >> j) & 1), j
                )
        for j in range(width):
            h = g.OR_t(s for k, s in sels.items() if max(0, q + k - m - 1) == j)
            heap.add(g.XOR(neg, h), j)
    else:
        for j in range(width):
            heap.add(g.OR_t(s for s, v in rows if (v >> j) & 1), j)
    print("controls+offset", len(g.nodes), end=" ")

    def add_table(xs, values, w):
        prev = len(g.nodes)
        bits = rom(g, xs, values, w, script)
        print("rom", len(g.nodes) - prev, max(map(g.depth, bits), default=0), end=" ")
        for j, bit in enumerate(bits):
            heap.add(bit, j)

    if b:
        a, c, idx = fit(bounds, nominal, b, high)
        d = [a[i >> b] + c[idx[i]] for i in range(n)]
        residual = [min(max(v, l), u) - v for v, (l, u) in zip(d, bounds)]
        if repair:
            # Dense low-order error is cheap if restricted to a few columns.
            limit = (1 << repair) - 1
            offset = min(
                range(-limit, 1),
                key=lambda z: sum(not z <= x <= z + limit for x in residual),
            )
            residual = [max(0, min(x - offset, limit)) for x in residual]
            a = [v + offset for v in a]
            add_table(f, residual, repair)
        add_table(f[b:], a, width if min(a) < 0 else q)
        add_table(f[:b] + f[m - high :], c, max(c).bit_length())
    else:
        # Prefer trailing zeroes in the lower table columns.
        words = []
        for l, u in bounds:
            k = (l ^ u).bit_length() - 1
            words.append(u if k < 0 else (u >> k) << k)
        add_table(f, words, q)
    heap.compress("tdm")
    v = heap.finish(adder)
    main = g.AND_t([sign ^ 1, g.OR_n(exp), g.AND_n(exp) ^ 1])
    nan = g.AND(g.OR_n(exp), g.OR(sign, g.AND(g.AND_n(exp), g.OR_n(f))))
    data = dict(enumerate(v))

    def select(data, control, indices):
        return {
            i: g.OR_t(g.AND(s, data.get(i + off, 0)) for off, s in control.items())
            for i in indices
        }

    control = {q + k - m: s for k, s in sels.items()}
    if radix:
        hi, lo = defaultdict(list), defaultdict(list)
        for off, sel in control.items():
            lo[off % radix].append(sel)
            hi[off - off % radix].append(sel)
        data = select(
            data, {k: g.OR_t(ls) for k, ls in hi.items()}, range(m + radix - 1)
        )
        control = {k: g.OR_t(ls) for k, ls in lo.items()}
    if mask:
        control = {k: g.AND(s, main) for k, s in control.items()}
    raw = select(data, control, range(m))
    mant = [g.AND(main, g.XOR(raw[j], neg)) for j in range(m)]
    mant[-1] = g.OR(mant[-1], nan)
    expo = [
        g.OR(main ^ 1, g.OR_t(s for k, s in sels.items() if ((k + bias) >> j) & 1))
        for j in range(e)
    ]
    out = mant + expo + [g.OR(g.OR_n(exp) ^ 1, g.AND(main, neg))]
    sim = g.simulate(mant)
    errs = []
    for x, y in enumerate(targets, n):
        diff = (y & (n - 1)) ^ sum((bits >> x & 1) << j for j, bits in enumerate(sim))
        if diff:
            hit = g.AND(eq(g, exp, x >> m), eq(g, f, x & (n - 1)))
            errs.append((hit, diff))
    for j in range(m):
        err = g.OR_t(hit for hit, d in errs if d >> j & 1)
        if mask:
            # Fold the sign, NaN and sparse fixes into one parallel XOR mask.
            inv = g.AND(main, g.XOR(neg, err))
            if j == m - 1:
                inv = g.OR(inv, nan)
            out[j] = g.XOR(raw[j], inv)
        else:
            out[j] = g.XOR(out[j], g.AND(err, sign ^ 1))
    print("fixes", len(errs), end=" ")
    return g, out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=("ex203", "ex205", "ex223", "ex225"))
    ap.add_argument("--q", type=int, default=20)
    ap.add_argument(
        "--b",
        type=int,
        default=0,
        help="low input bits for the slope ROM, zero for one ROM",
    )
    ap.add_argument("--high", type=int, default=4)
    ap.add_argument("--script", choices=("sop", "mux", "fast"), default="fast")
    ap.add_argument("--adder", default="arr")
    ap.add_argument("--repair", type=int, default=0)
    ap.add_argument(
        "--split",
        action="store_true",
        help="split p*K and add the rounding term separately",
    )
    ap.add_argument("--radix", type=int, default=0)
    ap.add_argument(
        "--mask", action="store_true", help="merge corrections into the sign XOR"
    )
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    m = 10 if args.bench in ("ex223", "ex225") else 7
    if args.q < m or args.radix < 0:
        ap.error("q must cover the mantissa and radix must be nonnegative")
    if not 0 <= args.b < m or (args.b and not 1 <= args.high <= m - args.b):
        ap.error("invalid mantissa partition")
    if args.repair and (not args.b or not 1 <= args.repair <= 8):
        ap.error("repair needs a segmented table and 1 to 8 bits")
    graph, outputs = build(
        args.bench,
        args.q,
        args.b,
        args.high,
        args.script,
        args.adder,
        args.repair,
        args.split,
        args.radix,
        args.mask,
    )
    print(args.out, graph.write(args.out, outputs))
