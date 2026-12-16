#!/usr/bin/env python3
"""Exact tanh/sigmoid with jointly fitted curvature classes and a signed repair.

b counts low mantissa bits per segment, q is the number of fractional
bits. Each integer in --classes specifies a peak curvature in eighths
of a ULP. --fold changes scales across output exponent boundaries.
--sparse decodes nonzero repairs directly. For ex210, --logq instead
enables a separate tail keyed by the fractional part of x*log2(e).

python3 gen/seed11/tanh.py ex229 --b 6 --q 7 --classes 0,2 --fold --sparse --out trial.aig
"""

import argparse
import importlib
import math
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from intarith import Arith, BitHeap
from seed8.logs import eq, ge, rom
from structured_lib import G


def table(g, xs, vs, width, script):
    if script == "rev":
        vs = [vs[int(f"{i:0{len(xs)}b}"[::-1], 2)] for i in range(len(vs))]
        xs = xs[::-1]
        script = "mux"
    return rom(g, xs, vs, width, script)


@lru_cache(None)
def shapes(size, q, classes):
    return [
        [
            round((1 << q) * v * i * (size - 1 - i) / (2 * (size - 1) ** 2))
            for i in range(size)
        ]
        for v in classes
    ]


def fit(ys, q, classes):
    size = len(ys)
    unit = 1 << q
    if ys[0] == ys[-1]:
        return ys[0] * unit, 0, 0, [0] * size
    ideal = round((ys[-1] - ys[0]) * unit / (size - 1))
    best = None
    for code, curve in enumerate(shapes(size, q, classes)):
        points = [y * unit - c for y, c in zip(ys, curve)]
        for d in range(max(0, ideal - 2 - unit // size), ideal + 3 + unit // size):
            errors = sorted(v - i * d for i, v in enumerate(points))
            left = 0
            for j, x in enumerate(errors):
                while errors[left] + unit <= x:
                    left += 1
                key = (
                    left - j,
                    code,
                    d.bit_count(),
                    (x % unit).bit_count(),
                    abs(d - ideal),
                    x,
                    d,
                )
                if best is None or key < best:
                    best = key
        if best[0] == 1 - size:
            break
    _, code, _, _, _, a, d = best
    curve = shapes(size, q, classes)[code]
    return (
        a,
        d,
        code,
        [y - ((a + d * i + c) >> q) for i, (y, c) in enumerate(zip(ys, curve))],
    )


def unfold(ys, m, odd, q, classes):
    """Double one side of a binade transition to remove the change in slope."""
    top = (ys[-1] >> m) << m
    if not ys[0] < top or ys[-1] - ys[0] >= 1 << (m - 2):
        return (*fit(ys, q, classes), 0)
    zs = [2 * y - top if (y >= top) == odd else y for y in ys]
    a, d, t, fix = fit(zs, q, classes)
    # The right shift discards one bit, so the upper neighbor also works.
    for i, y in enumerate(ys):
        if (y >= top) == odd and fix[i] < 0:
            fix[i] += 1
    return a, d, t, fix, 1


def tail(g, f, e, ref, q, script, x0):
    """Use dyadic shifts of one modulo-log phase and fit only reached codes."""
    # The four exponent classes from x0 align to the same significand grid.
    m = len(f)
    size = 1 << m
    u = 1 << q
    phase = [
        round(math.log2(math.e) * (size + i) * (1 << x0) * u / size) % u
        for i in range(size)
    ]
    v = table(g, f, phase, q, script)
    idx = (127 + x0) % 4
    # Subtract the first tail exponent (130) modulo four.
    bits = [e[0], e[1] ^ 1]
    for j, c in enumerate(bits):
        v = [
            g.MUX(c, v[i - (1 << j)] if i >= 1 << j else 0, b) for i, b in enumerate(v)
        ]
    exp = [0] * (4 * size)
    buckets = [Counter() for _ in range(u)]
    care = []
    for j in range(4):
        for i in range(size):
            y = ref(32768 + ((127 + x0 + j) << m) + i)
            if not y:
                continue
            h = (j + idx) % 4 * size + i
            k = (phase[i] << j) % u
            buckets[k][y % size] += 1
            exp[h] = y >> m
            care.append((h, k, y % size))
    ma = [
        a.most_common(1)[0][0] if a else round(2 * size * 2 ** (-i / u)) % size
        for i, a in enumerate(buckets)
    ]
    correction = [0] * (4 * size)
    for h, k, y in care:
        correction[h] = y ^ ma[k]
    mant = table(g, v, ma, m, script)
    side = table(
        g, f + e[:2], [a + (b << m) for a, b in zip(correction, exp)], 15, script
    )
    print("tail", len(g.nodes), "miss", sum(bool(x) for x in correction), end=" ")
    return [g.XOR(x, y) for x, y in zip(mant, side)] + side[m:]


def build(bench, b, q, classes, script, adder, fold=False, logq=0, sparse=False):
    x0 = 3
    ref = importlib.import_module(bench).f
    m = 7 if bench in ("ex209", "ex210") else 10
    n = 1 << m
    odd = bench in ("ex209", "ex229")
    g = G(16)
    f, e, s = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    if logq:
        late = tail(g, f, e, ref, logq, script, x0)
    low = 3 if bench == "ex209" else 4
    addr = f + e[:low] + ([] if odd else [s])
    rows = [0] * (1 << len(addr))
    fe = [0] * (4 << len(e))
    inv = (1 << 15) - 1
    special = []
    valid = len(rows)
    for h in range(1 << (len(e) + 1)):
        base = h * n
        ys = [ref(base + i) for i in range(n)]
        if ys[0] == ys[-1] and ys[0] == ys[1]:
            a = c = ys[0]
        elif all(y == base + i for i, y in enumerate(ys)):
            a = c = 1 << 17
        elif len(set(ys[1:])) == 1:
            a, c = ys[:2]
        else:
            a = c = 1 << 16
            neg = bool(base >> 15)
            if not (neg and odd):
                start = (h % (1 << low)) * n + (neg << (low + m))
                if neg and not ys[-1]:
                    clip = ys.index(0)
                    special.append(g.AND(s, ge(g, g.inputs[:15], (base & inv) + clip)))
                    ys[clip:] = [ys[clip - 1]] * (n - clip)
                    valid = start + clip
                if logq and neg and (h % 256) >= 127 + x0:
                    a = c = 1 << 18
                    ys = [inv] * n
                rows[start : start + n] = [y ^ (inv if neg else 0) for y in ys]
        fe[h] = a
        fe[h + (2 << len(e))] = c
    if logq:
        main = table(g, addr, rows, 15, script)
        K = table(g, e + [s, g.OR_n(f)], fe, 19, "sop")
        K[18] = g.AND(K[18], g.OR_n(special) ^ 1)
        out = [
            g.OR_t([a, g.AND(K[16], g.XOR(s, c)), g.AND(K[18], t)])
            for a, c, t in zip(K, main, late)
        ] + [0]
        print("total", len(g.nodes))
        return g, out
    size = 1 << b
    w = q + 15
    bases, slopes, labels, fixes = [], [], [], []
    folds = []
    for p in range(0, len(rows), size):
        ys = rows[p : p + size]
        if fold and p < valid < p + size:
            j = valid - p
            ys[j:] = [
                ys[j - 1] + (i - j + 1) * (ys[j - 1] - ys[j - 2])
                for i in range(j, size)
            ]
        if fold:
            a, d, t, fix, flag = unfold(ys, m, odd, q, classes)
            folds.append(flag)
            if p < valid < p + size:
                fix[valid - p :] = [0] * (p + size - valid)
        else:
            a, d, t, fix = fit(ys, q, classes)
        bases.append(a % (1 << w))
        slopes.append(d)
        labels.append(t)
        fixes.extend(fix)
    cw = (len(classes) - 1).bit_length()
    dw = max(slopes).bit_length()
    data = [(a << (cw + dw)) + (d << cw) + c for a, d, c in zip(bases, slopes, labels)]
    lut = table(g, addr[b:], data, w + dw + cw, script)
    t1 = len(g.nodes)
    heap = BitHeap(Arith(g, "area" if adder == "ripple" else "depth"), w)
    for j, v in enumerate(lut[cw + dw :]):
        heap.add(v, j)
    for i, v in enumerate(f[:b]):
        for j, z in enumerate(lut[cw : cw + dw]):
            heap.add(g.AND(v, z), i + j)
    folded = [g.XOR(v, f[b - 1]) for v in f[: b - 1]]
    vals = [v for a in shapes(size, q, classes) for v in a[: size // 2]]
    curve = table(g, folded + lut[:cw], vals, max(vals).bit_length(), script)
    for j, v in enumerate(curve):
        heap.add(v, j)
    t2 = len(g.nodes)
    rw = max(abs(x) for x in fixes).bit_length() + 1
    if sparse:
        groups = {}
        for i, v in enumerate(fixes):
            if v:
                groups.setdefault(v, []).append(eq(g, addr, i))
        buckets = {v: g.OR_t(xs) for v, xs in groups.items()}
        fix = [g.OR_t(x for v, x in buckets.items() if v >> j & 1) for j in range(rw)]
    else:
        fix = table(g, addr, fixes, rw, script)
    for j, v in enumerate(fix):
        heap.add(v, j + q, j == rw - 1)
    t3 = len(g.nodes)
    heap.compress("tdm")
    core = heap.finish(adder)[q:]
    if fold:
        active = table(g, addr[b:], folds, 1, script)[0]
        shift = g.AND(active, core[m - 1] ^ int(odd))
        core[: m - 1] = [g.MUX(shift, core[j + 1], core[j]) for j in range(m - 1)]
    if not odd:
        core = [g.XOR(x, s) for x in core]
    K = table(g, e + [s, g.OR_n(f)], fe, 18, "sop")
    sel = g.AND(K[16], g.OR_n(special) ^ 1)
    out = [
        g.OR_t([a, g.AND(sel, c), g.AND(K[17], x)])
        for a, c, x in zip(K, core + [s if odd else 0], g.inputs)
    ]
    print(
        "coeff",
        t1,
        "curveprod",
        t2 - t1,
        "fix",
        t3 - t2,
        "miss",
        sum(bool(x) for x in fixes),
        "total",
        len(g.nodes),
        flush=True,
    )
    return g, out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex209", "ex210", "ex229", "ex230"])
    ap.add_argument("--b", type=int, default=6)
    ap.add_argument("--q", type=int, default=8)
    ap.add_argument("--classes", default="0,1,2,3,4,6,8,12")
    ap.add_argument("--script", default="rev", choices=("sop", "rev", "mux"))
    ap.add_argument("--adder", default="ripple", choices=("ripple", "sklansky"))
    ap.add_argument("--fold", action="store_true")
    ap.add_argument("--logq", type=int, default=0)
    ap.add_argument("--sparse", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    classes = tuple(map(int, a.classes.split(",")))
    if len(classes) & (len(classes) - 1) or classes[0] != 0 or min(classes) < 0:
        ap.error("use a power-of-two list of nonnegative classes starting with zero")
    if (
        not 2 <= a.b <= (7 if a.bench in ("ex209", "ex210") else 10)
        or not 1 <= a.q <= 12
    ):
        ap.error("require 2 <= b <= mantissa width and 1 <= q <= 12")
    if a.logq and (a.bench != "ex210" or not 3 <= a.logq <= 12 or a.fold or a.sparse):
        ap.error("--logq requires ex210, 3..12 bits and neither --fold nor --sparse")
    g, out = build(
        a.bench, a.b, a.q, classes, a.script, a.adder, a.fold, a.logq, a.sparse
    )
    sim = [v.to_bytes(8192, "little") for v in g.simulate(out)]
    ref = importlib.import_module(a.bench).f
    for x in range(65536):
        word = sum(((col[x >> 3] >> (x & 7)) & 1) << j for j, col in enumerate(sim))
        if word != ref(x):
            raise ValueError(f"simulation mismatch at {x:#06x}")
    print(g.write(a.out, out))
