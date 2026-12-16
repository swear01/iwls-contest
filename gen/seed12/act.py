#!/usr/bin/env python3
"""Exact floating activations using a shared increment vector and a carry bit.

b counts low bits in a segment. Mode p estimates shared offsets using
h high mantissa bits. Modes d, l, a, x fit a slope with h fractional bits.
Mode d precomputes odd multiples. Mode l factors the product into a small
lookup. Mode a fits a fractional intercept. Mode x uses a compact slope
dictionary and exact sparse repairs. Mode v masks h low bits with a
piecewise dyadic ramp.

python3 gen/seed12/act.py ex228 --mode l --b 3 --h 2 --out try.aig
"""

import argparse
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from seed8.logs import eq
from seed11.tanh import table
from structured_lib import G


def center(ys):
    a = sorted(ys)
    return a[(len(a) - 1) // 2]


def decomp(rows, b, h, m):
    """Median polish the two overlapping tables around half a carry."""
    size = 1 << b
    step = 1 << (m - h)
    high = []
    low = []
    carry = []
    patch = []
    for j in range(0, len(rows), step):
        block = [rows[i : i + size] for i in range(j, j + step, size)]
        base = [r[0] for r in block]
        for _ in range(3):
            inc = [center([r[i] - v for r, v in zip(block, base)]) for i in range(size)]
            base = [center([x - d for x, d in zip(r, inc)]) for r in block]
        low.extend(inc)
        for a, r in zip(base, block):
            dif = [v - d - a for v, d in zip(r, inc)]
            bias = -1 if dif.count(-1) > dif.count(1) else 0
            high.append(a + bias)
            for y, d in zip(r, inc):
                z = a + bias + d
                c = int(y > z)
                carry.append(c)
                patch.append(y ^ (z + c))
    return high, low, carry, patch


def add(g, a, b, c):
    pair = [g.XOR(x, y) for x, y in zip(a, b)]
    gen = [c] + [g.AND(x, y) for x, y in zip(a, b)]
    pro = [0] + [g.OR(x, y) for x, y in zip(a, b)]
    step = 1
    while step < len(pair):
        for i in range(step, len(pair)):
            if i & step:
                j = (i // step) * step - 1
                gen[i] = g.OR(gen[i], g.AND(pro[i], gen[j]))
                pro[i] = g.AND(pro[i], pro[j])
        step *= 2
    return [g.XOR(t, v) for t, v in zip(pair, gen)]


def affine(rows, b, q, phase=False):
    """Search dyadic slopes and biases such that only a 1-bit carry remains."""
    n = 1 << b
    u = 1 << q
    hi = []
    slopes = []
    carry = []
    patch = []
    for j in range(0, len(rows), n):
        ys = rows[j : j + n]
        ideal = round((ys[-1] - ys[0]) * u / (n - 1))
        best = None
        for d in range(max(0, ideal - 2), ideal + 3):
            if phase:
                errors = sorted(y * u - i * d for i, y in enumerate(ys))
                for v in errors:
                    cost = (
                        sum(z > v or z <= v - 2 * u for z in errors),
                        sum(z <= v - u for z in errors),
                        d.bit_count(),
                        v % u,
                        v,
                        d,
                    )
                    if best is None or cost < best:
                        best = cost
                continue
            err = [y - (d * i // u) for i, y in enumerate(ys)]
            for a in sorted(set(err)):
                cost = (
                    sum(z < a or z > a + 1 for z in err),
                    d.bit_count(),
                    abs(d - ideal),
                    a,
                    d,
                )
                if best is None or cost < best:
                    best = cost
        if phase:
            a, d = best[-2:]
            hi.append(a // u)
            slopes.append(d * u + (a % u))
            for i, y in enumerate(ys):
                z = (a + i * d) // u
                c = int(y < z)
                carry.append(1 - c)
                patch.append(y ^ (z - c))
            hi[-1] -= 1
            continue
        _, _, _, a, d = best
        hi.append(a)
        slopes.append(d)
        for i, y in enumerate(ys):
            z = a + (d * i // u)
            c = int(y > z)
            carry.append(c)
            patch.append(y ^ (z + c))
    return hi, slopes, carry, patch


def build(bench, b, h, script, mode="p"):

    ref = importlib.import_module(bench).f
    m = 10 if bench in ("ex228", "ex229", "ex230") else 7
    odd = bench not in ("ex210", "ex230")
    n = 1 << m
    g = G(16)
    f, e, s = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    eb = 3 if bench == "ex209" else 4
    addr = f + e[:eb] + ([] if odd else [s])
    rows = [0] * (1 << len(addr))
    fe = [0] * (4 << len(e))
    for t in range(2 << len(e)):
        v = t * n
        ys = [ref(v + i) for i in range(n)]
        if len(set(ys[1:])) == 1:
            a, c = ys[:2]
        elif all(x == v + i for i, x in enumerate(ys)):
            a = c = 1 << 17
        else:
            a = c = 1 << 16
            neg = (v >> 15) & 1
            if not (neg and odd):
                p = (t % (1 << eb)) * n + (neg << (eb + m))
                rows[p : p + n] = [y ^ (32767 if neg else 0) for y in ys]
        fe[t] = a
        fe[t + (2 << len(e))] = c
    if mode == "v":
        # Store selected output planes as periodic residuals. A shared
        # dyadic input ramp removes the high-frequency part of each plane.
        size = 1 << b
        controls = []
        vals = []
        for j in range(0, len(rows), size):
            ys = rows[j : j + size]
            slope = (ys[-1] - ys[0]) / (size - 1)
            d = min((0, 1, 2, 4, 8, 16, 32, 64), key=lambda x: abs(x - slope))
            controls.append(d)
            for i, y in enumerate(ys):
                mask = d * i
                vals.append(y ^ (mask & ((1 << h) - 1)))
        ctrl = table(g, addr[b:], controls, 7, "sop")
        inp = f[:b]
        ramp = [
            g.OR_t(
                g.AND(c, inp[j - i])
                for i, c in enumerate(ctrl)
                if 0 <= j - i < len(inp)
            )
            if j < h
            else 0
            for j in range(15)
        ]
        n1 = len(g.nodes)
        a = table(g, addr, vals, 15, script)
        core = [g.XOR(a0, r0) for a0, r0 in zip(a, ramp)]
        K = table(g, e + [s, g.OR_n(f)], fe, 18, "sop")
        if not odd:
            core = [g.XOR(s, v) for v in core]
        out = [
            g.OR_t([z, g.AND(K[16], x), g.AND(K[17], v)])
            for z, x, v in zip(K, core + [s if odd else 0], g.inputs)
        ]
        print("ramp", n1, "rom", len(g.nodes) - n1, end=" ")
        return g, out
    if mode == "p":
        hi, lo, carry, patch = decomp(rows, b, h, m)
        a = table(g, addr[b:], hi, 15, script)
        n1 = len(g.nodes)
        d = table(g, addr[:b] + addr[m - h :], lo, 15, script)
    elif mode in ("a", "l", "x"):
        hi, slopes, carry, patch = affine(rows, b, h, mode == "a")
        sw = max(slopes).bit_length()
        a = table(g, addr[b:], hi, 15, script)
        factor = 1 << h if mode == "a" else 1
        if mode == "x" or sw > 11:
            # Renumber only slopes that actually occur. This avoids
            # allocating a full product table for a single saturation jump.
            dictionary = sorted(set(slopes))
            sw = max(1, (len(dictionary) - 1).bit_length())
            rank = {v: i for i, v in enumerate(dictionary)}
            slopes = [rank[v] for v in slopes]
            dictionary.extend([0] * ((1 << sw) - len(dictionary)))
        else:
            dictionary = range(1 << sw)
        code = table(g, addr[b:], slopes, sw, script)
        n1 = len(g.nodes)
        vals = [
            ((x // factor) * i + (x % factor)) >> h
            for x in dictionary
            for i in range(1 << b)
        ]
        d = table(g, addr[:b] + code, vals, 15, script)
    else:
        hi, slopes, carry, patch = affine(rows, b, h)
        vals = hi[:]
        width = max(slopes).bit_length()
        for digit in range(1, 1 << b, 2):
            vals = [
                v + ((digit * z) << (15 + (digit // 2) * (width + b)))
                for v, z in zip(vals, slopes)
            ]
        lut = table(g, addr[b:], vals, 15 + (width + b) * (1 << (b - 1)), script)
        a = lut[:15]
        n1 = len(g.nodes)
        terms = [[] for _ in range(15)]
        for i in range(1, 1 << b):
            sel = eq(g, addr[:b], i)
            shift = (i & -i).bit_length() - 1
            base = 15 + ((i >> shift) // 2) * (width + b)
            for j, v in enumerate(lut[base : base + width + b]):
                if 0 <= j + shift - h < 15:
                    terms[j + shift - h].append(g.AND(sel, v))
        d = [g.OR_t(ls) for ls in terms]
    n2 = len(g.nodes)
    c = table(g, addr, carry, 1, script)[0]
    n3 = len(g.nodes)
    if mode == "x":
        groups = {}
        for i, r in enumerate(patch):
            if r:
                groups.setdefault(r, []).append(eq(g, addr, i))
        masks = {r: g.OR_t(xs) for r, xs in groups.items()}
        fixes = [g.OR_t(x for r, x in masks.items() if (r >> j) & 1) for j in range(15)]
    else:
        fixes = table(g, addr, patch, 15, script)
    n4 = len(g.nodes)
    core = add(g, a, d, c)
    core = [g.XOR(p, v) for p, v in zip(fixes, core)]
    if not odd:
        core = [g.XOR(x, s) for x in core]
    K = table(g, e + [s, g.OR_n(f)], fe, 18, "sop")
    out = [
        g.OR_t([a, g.AND(K[16], x), g.AND(K[17], v)])
        for a, x, v in zip(K, core + [s if odd else 0], g.inputs)
    ]
    print(
        "hi",
        n1,
        "lo",
        n2 - n1,
        "carry",
        n3 - n2,
        "patch",
        n4 - n3,
        "miss",
        sum(bool(v) for v in patch),
        "depths",
        max(map(g.lev, a)),
        max(map(g.lev, d)),
        g.lev(c),
        max(map(g.lev, fixes)),
        flush=True,
    )
    return g, out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "bench", choices=["ex208", "ex209", "ex210", "ex228", "ex229", "ex230"]
    )
    ap.add_argument("--b", type=int, default=3)
    ap.add_argument("--h", type=int, default=2)
    ap.add_argument("--script", choices=["rev", "mux", "sop"], default="rev")
    ap.add_argument("--mode", choices=list("pdalxv"), default="l")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    m = 7 if a.bench in ("ex208", "ex209", "ex210") else 10
    if not 1 <= a.b <= m or not 0 <= a.h <= m:
        ap.error("segment or precision exceeds mantissa width")
    if a.mode == "p" and a.b + a.h > m:
        ap.error("low and high fields overlap")
    g, out = build(a.bench, a.b, a.h, a.script, a.mode)
    columns = [v.to_bytes(8192, "little") for v in g.simulate(out)]
    ref = importlib.import_module(a.bench).f
    for x in range(65536):
        word = sum(((col[x >> 3] >> (x & 7)) & 1) << j for j, col in enumerate(columns))
        if word != ref(x):
            raise ValueError(f"simulation mismatch at {x:#06x}")
    print(g.write(a.out, out))
