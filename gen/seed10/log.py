#!/usr/bin/env python3
"""Segmented log with interval-fitted slope, curvature and grouped normalization.

A segment has one integer intercept and slope and a small symmetric correction
indexed by the distance to its midpoint. Merge the linear partial products,
curvature and exponent contribution in one carry-save heap. Normalization
decodes the leading nonzero group, then the top bit within this group.
A sparse output correction covers rounding boundaries and double rounding.

    python3 gen/seed10/log.py ex225 --q 19 --b 4 --curve 2 --out x.aig
"""

import argparse
import importlib
import math
import sys
from collections import defaultdict
from itertools import groupby
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from intarith import Arith, BitHeap
from seed8.logs import eq, ge, rom
from structured_lib import G


def coefficients(bounds, nom, b, curve):
    """For each slope find an intercept inside the most rounding intervals."""
    n = len(bounds)
    size = 1 << b
    groups = 1 << max(curve, 0)
    curv = []
    for h in range(groups):
        mid = (h + 0.5) / groups
        c = nom[-1] / math.log(2 - 1 / n) / (2 * n * n * (1 + mid) ** 2)
        for i in range(size // 2):
            curv.append(round(c * i * (size - 1 - i)) if curve >= 0 else 0)
    a, d = [], []
    for base in range(0, n, size):
        h = (base * groups // n) * (size // 2)
        rows = [
            (
                i,
                lo - curv[h + min(i, size - 1 - i)],
                hi - curv[h + min(i, size - 1 - i)],
            )
            for i, (lo, hi) in enumerate(bounds[base : base + size])
        ]
        ideal = (nom[base + size - 1] - nom[base]) / (size - 1)
        choices = []
        for slope in range(round(ideal) - 4, round(ideal) + 5):
            if slope < 0:
                continue
            events = []
            for i, l, u in rows:
                events.extend([(l - i * slope, 1), (u - i * slope + 1, -1)])
            events.sort()
            count = 0
            for k, (l, delta) in enumerate(events[:-1]):
                count += delta
                u = events[k + 1][0] - 1
                if u < l:
                    continue
                x = min(max(round(nom[base]), l), u)
                choices.append(
                    (
                        -count,
                        abs(x - nom[base]) + abs(slope - ideal) * size / 2,
                        x,
                        slope,
                    )
                )
        _, _, x, slope = min(choices)
        a.append(x)
        d.append(slope)
    return a, d, curv


def normalize(g, raw, m, e, bias, q, radix, quick, lowest):
    """Select a window covering the significand, guard and one radix group."""

    def priority(data):
        return [g.AND(d, g.OR_n(data[i + 1 :]) ^ 1) for i, d in enumerate(data)]

    def pick(data, offs, sel, start, stop):
        return [
            g.OR_t(g.AND(s, data.get(i + o, 0)) for s, o in zip(sel, offs))
            for i in range(start, stop)
        ]

    def encode(sel, width):
        return [
            g.OR_t(s for i, s in enumerate(sel) if i >> j & 1) for j in range(width)
        ]

    r = radix.bit_length() - 1
    data = dict(enumerate(raw))
    first = max((bias - q) // radix, lowest // radix)
    bases = [
        q - bias + i * radix
        for i in range(first, (bias + len(raw) - q - 1) // radix + 1)
    ]
    grp = priority([g.OR_n(data.get(i + j, 0) for j in range(radix)) for i in bases])
    win = pick(data, bases, grp, -m - 1, radix)
    if quick:
        within = [priority([data.get(i + j, 0) for j in range(radix)]) for i in bases]
        pos = [
            g.OR_t(g.AND(within[i][j], grp[i]) for i in range(len(bases)))
            for j in range(radix)
        ]
    else:
        pos = priority(win[-radix:])
    sig = pick(dict(enumerate(win)), range(radix), pos, 0, m + 1)
    hi = [
        g.OR_t(s for i, s in enumerate(grp, first) if (i >> j) & 1)
        for j in range(e - r)
    ]
    packed = sig[1:] + encode(pos, r) + hi
    if quick:
        return [g.XOR(x, g.AND_t([sig[0]] + packed[:i])) for i, x in enumerate(packed)]
    ar = Arith(g)
    cy = sig[0]
    rounded = []
    for x in packed:
        s, cy = ar.ha(x, cy)
        rounded.append(s)
    return rounded


def predict(g, targets, m, bias, q, heap):
    """Predict the rounded exponent and fold signed half-ULPs into the heap."""
    n = 1 << m
    exp = g.inputs[m:15]
    f = g.inputs[:m]

    def threshold(x):
        ev, lo = divmod(x, n)
        if not lo:
            return ge(g, exp, ev)
        return g.OR(ge(g, exp, ev + 1), g.AND(eq(g, exp, ev), ge(g, f, lo)))

    i = n
    spans = defaultdict(list)
    for j, group in groupby(targets, key=lambda v: (v & 32767) >> m):
        end = i + len(list(group))
        if j:
            spans[j].append(g.AND(threshold(i), threshold(end) ^ 1))
        i = end
    sel = {j: g.OR_t(parts) for j, parts in spans.items()}
    neg = ge(g, exp, bias) ^ 1
    for i in range(heap.W):
        bit = g.OR_t(s for j, s in sel.items() if max(0, q + j - bias - m - 1) == i)
        heap.add(g.XOR(bit, neg), i)
    return sel


def preselect(g, v, sel, m, bias, q, r):
    def choose(data, control, length):
        return {
            i: g.OR_t(g.AND(s, data.get(i + off, 0)) for off, s in control.items())
            for i in range(length)
        }

    data = dict(enumerate(v))
    shift = {q + j - bias - m: s for j, s in sel.items()}
    if r > 1:
        hi, lo = defaultdict(list), defaultdict(list)
        for j, s in shift.items():
            hi[j - j % r].append(s)
            lo[j % r].append(s)
        data = choose(data, {k: g.OR_t(ls) for k, ls in hi.items()}, m + r - 1)
        shift = {k: g.OR_t(ls) for k, ls in lo.items()}
    raw = choose(data, shift, m)
    return list(raw.values()) + [
        g.OR_t(s for j, s in sel.items() if j >> i & 1) for i in range(15 - m)
    ]


def build(
    bench,
    q,
    b,
    curve,
    r,
    cut,
    adder,
    script,
    early=False,
    quick=False,
    phase=0,
    clip=False,
):
    m = 10 if bench in ("ex223", "ex225") else 7
    n, e = 1 << m, 15 - m
    bias, em = (1 << (e - 1)) - 1, (1 << e) - 1
    log = math.log10 if bench.endswith("5") else math.log
    scale = 1 << q
    k = log(2) * scale
    ref = importlib.import_module(bench).f
    g = G(16)
    f, exp, sign = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    nom = [log(1 + i / n) * scale for i in range(n)]
    width = math.ceil((em - bias) * k).bit_length()
    heap = BitHeap(Arith(g, "depth" if early or quick else "area"), width)

    def table(xs, vs, w):
        if len(xs) == 1:
            return [g.MUX(xs[0], (vs[1] >> j) & 1, (vs[0] >> j) & 1) for j in range(w)]
        return rom(g, xs, vs, w, script)

    def add(bits):
        for j, v in enumerate(bits):
            heap.add(v, j)

    lo = [round(i * k + phase / 16) for i in range(1 << cut)]
    hi = [
        round(((i << cut) - bias) * k - 0.5 - phase / 16) for i in range(1 << (e - cut))
    ]
    add(table(exp[:cut], lo, max(lo).bit_length()))
    add(table(exp[cut:], hi, width))
    print("P", len(g.nodes), end=" ")
    # Intersect all compatible integer intervals obtained by undoing
    # the rounding of a positive magnitude or its one's complement.
    bounds = [[-scale, scale] for _ in range(n)]
    targets = []
    for ev in range(1, em):
        pk = lo[ev % (1 << cut)] + hi[ev >> cut] - (early and ev < bias)
        for i in range(n):
            y = ref(ev * n + i)
            targets.append(y)
            sh = q + ((y >> m) & em) - bias - m
            if sh >= 1:
                mag = n + (y & (n - 1))
                lower = (mag << sh) - (1 << (sh - 1))
                if ev < bias:
                    lower = -lower - (1 << sh)
                l, u = bounds[i]
                l = max(l, lower - pk)
                u = min(u, lower - pk + (1 << sh) - 1)
                if l <= u:
                    bounds[i] = (l, u)
    # Choose one slope per segment. A low-bit reflection addresses the
    # shared quadratic residual for both halves of a segment.
    if b:
        a, d, c = coefficients(bounds, nom, b, curve)
        sw = max(d).bit_length()
        aw = width if min(a) < 0 else q
        words = [(v << sw) | w for v, w in zip(a, d)]
        bits = table(f[b:], words, sw + aw)
        add(bits[sw:])
        for j, x in enumerate(f[:b]):
            for i, y in enumerate(bits[:sw]):
                heap.add(g.AND(x, y), i + j)
        if max(c) > 0:
            abslo = [g.XOR(x, f[b - 1]) for x in f[: b - 1]]
            add(table(abslo + f[m - curve :], c, max(c).bit_length()))
    else:
        vals = [max(l, min(u, round(x))) for (l, u), x in zip(bounds, nom)]
        add(table(f, vals, q))
    print("L", len(g.nodes), end=" ")
    if early:
        sel = predict(g, targets, m, bias, q, heap)
    heap.compress("tdm")
    v = heap.finish(adder)
    neg = ge(g, exp, bias) ^ 1
    u = [g.XOR(x, neg) for x in v] if not early else v
    print("sum", len(g.nodes), end=" ")
    lowest = min((y & 32767) >> m for y in targets if y) if clip else bias - q
    result = (
        preselect(g, v, sel, m, bias, q, r)
        if early
        else normalize(g, u, m, e, bias, q, r, quick, lowest)
    )
    print("norm", len(g.nodes), end=" ")
    sim = g.simulate(result)
    errs = []
    for x, y in enumerate(targets, n):
        diff = (y & 32767) ^ sum((col >> x & 1) << j for j, col in enumerate(sim))
        if early and x < bias * n:
            diff ^= n - 1
        if diff:
            hit = g.AND(eq(g, exp, x >> m), eq(g, f, x & (n - 1)))
            errs.append((hit, diff))
    normal = g.AND_n([sign ^ 1, g.OR_n(exp), g.AND_n(exp) ^ 1])
    nan = g.AND(g.OR_n(exp), g.OR(sign, g.AND(g.AND_n(exp), g.OR_n(f))))
    out = []
    for j, x in enumerate(result):
        fix = g.OR_t(hit for hit, diff in errs if diff >> j & 1)
        if early and j < m:
            fix = g.XOR(fix, neg)
        special = 1 if j >= m else nan if j == m - 1 else 0
        out.append(g.MUX(normal, g.XOR(x, fix), special))
    out.append(g.OR(g.OR_n(exp) ^ 1, g.AND(normal, neg)))
    print("fix", len(errs), end=" ")
    return g, out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex203", "ex205", "ex223", "ex225"])
    ap.add_argument("--clip", action="store_true")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument(
        "--phase",
        type=int,
        default=0,
        help="transfer phase/16 LSB from high to low exponent table before quantization",
    )
    ap.add_argument(
        "--early",
        action="store_true",
        help="predict the exponent and add the rounding term in the heap",
    )
    ap.add_argument("--q", type=int, required=True)
    ap.add_argument(
        "--b",
        type=int,
        default=0,
        help="low multiplier bits, 0 uses a full mantissa table",
    )
    ap.add_argument(
        "--curve",
        type=int,
        default=-1,
        help="high address bits of curvature ROM, -1 disables it",
    )
    ap.add_argument("--r", type=int, choices=[1, 2, 4, 8], default=4)
    ap.add_argument("--cut", type=int, default=3)
    ap.add_argument("--adder", default="ripple")
    ap.add_argument("--script", default="sop", choices=["fast", "sop", "mux"])
    ap.add_argument("--out", type=Path, required=True)
    args = vars(ap.parse_args())
    m = 10 if args["bench"] in ("ex223", "ex225") else 7
    if not 0 < args["cut"] < 15 - m:
        ap.error("cut must split the exponent into nonempty fields")
    if not 0 <= args["b"] < m or not -1 <= args["curve"] <= m - args["b"]:
        ap.error("invalid mantissa partition")
    if args["q"] < m + 1 or not 0 <= args["phase"] < 16:
        ap.error("use at least m + 1 fractional bits and phase in 0..15")
    if args["early"] and (args["quick"] or args["clip"]):
        ap.error("quick and clip apply to grouped normalization only")
    path = args.pop("out")
    graph, bits = build(**args)
    print(path, graph.write(path, bits))
