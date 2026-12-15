#!/usr/bin/env python3
"""FP16 powers via curvature-class displacement and split-binade affine rows.

Run rp.py ex234 out.aig --bits 5 --prec 6 --drop 3 --curve 5.
"""

import argparse
import importlib
import sys
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from seed8.cube import decode
from seed8.root3 import merge, product, shared, sum_bits, table


def ge(g, x, t):
    a = 1
    for i, b in enumerate(x):
        a = (g.AND if t >> i & 1 else g.OR)(a, b)
    return a


def specials(g, bench, f, m, e, s):
    root = bench in ("ex233", "ex235")
    ie = g.AND_n(e)
    ze = g.OR_n(e) ^ 1
    nz = g.OR_n(m)
    nan = g.AND(ie, nz)
    if root:
        nan = g.OR(nan, g.AND(s, ze ^ 1))
    signed = root or bench == "ex231"
    sign = g.AND(s, nan ^ 1) if signed else 0
    if bench == "ex232":
        normal = g.AND(ge(g, e, 8), ge(g, e, 23) ^ 1)
        t = ge(g, m, 424)
        k = 424
    elif bench == "ex234":
        normal = g.AND(ge(g, e, 7), ge(g, e, 22) ^ 1)
        t = ge(g, m, 425)
        k = 425
    elif bench == "ex231":
        normal = g.AND(ze ^ 1, ge(g, e, 29) ^ 1)
        k, t = 1, nz
    else:
        normal = g.OR_n([ze, ie, s]) ^ 1
        k, t = 1, nz
    # m=0 always has zero fractional result except for roots.
    if bench == "ex234":
        # At e=22, m=0 yields 1 and all other inputs yield zero.
        k0 = g.AND_n([nz ^ 1, ge(g, e, 7), ge(g, e, 23) ^ 1])
        ex = table(
            g,
            e + [t],
            [
                f(i * 1024 + (j if i < 31 else 0)) >> 10
                for j in (1, k)
                for i in range(32)
            ],
            5,
        )
        ex[0] = g.OR(ex[0], k0)
    else:
        ex = table(
            g, e + [t], [f(i * 1024 + j) >> 10 for j in (0, k) for i in range(32)], 5
        )
    ex = [g.OR(nan, x) for x in ex]
    return normal, nan, ex + [sign]


def displacement(c, t, size, step):
    if step:
        return c if step <= t < size - step else 0
    return round(c * 4 * t * (size - 1 - t) / (size - 1) ** 2)


def fit(data, prec, drop, curve, step):
    start, vals, size = data
    scale = 1 << (prec - drop)
    # One shared, symmetric displacement function per curvature class.
    n = len(vals)
    tweak = [displacement(curve, start + j, size, step) for j in range(n)]
    delta = vals[-1] - vals[0]
    result = []
    for a in range(
        max(0, ((delta - 2) << prec) // (n - 1)), ((delta + 2) << prec) // (n - 1) + 2
    ):
        offsets = [
            v * scale - product(a, j + start, drop) + t
            for j, (v, t) in enumerate(zip(vals, tweak))
        ]
        ordered = sorted(offsets)
        left = 0
        for i, b in enumerate(ordered):
            while b - ordered[left] >= scale:
                left += 1
            key = (
                max(
                    (ordered[-1] - b + scale - 1) // scale, (b - ordered[0]) // scale, 1
                ),
                n - i + left - 1,
                a.bit_count(),
            )
            if not result or key < result[0]:
                err = [(v - b + scale - 1) // scale for v in offsets]
                result = key, a, b, err
    return result


def generate(bench, output, bits, prec, drop, curve, step=0):
    f = importlib.import_module(bench).f
    g = AIG(16)
    m, e, s = g.inputs[:10], g.inputs[10:15], g.inputs[15]
    normal, nan, tail = specials(g, bench, f, m, e, s)
    root = bench in ("ex233", "ex235")
    inv = bench in ("ex231", "ex234", "ex235")
    x = m + ([e[0] ^ 1] if root else [])
    values = [(f(15 * 1024 + i) - 15 * 1024) ^ -int(inv) for i in range(1 << len(x))]
    size = 1 << bits
    scale = 1 << (prec - drop)
    q = prec - drop
    width = 10 + q
    lo = x[:bits]
    hi = decode(g, x[bits:])
    sels, coeff, errors, bends = [], [], {}, []
    for i, h in enumerate(hi):
        row = values[i * size : (i + 1) * size]
        cuts = [0, size]
        if bench in ("ex232", "ex234") and i * size < 424 < (i + 1) * size:
            cuts.insert(1, 424 - i * size)
        for l, r in pairwise(cuts):
            sel = h
            if l:
                sel = g.AND(sel, ge(g, lo, l))
            if r < size:
                sel = g.AND(sel, ge(g, lo, r) ^ 1)
            candidates = (
                [abs(curve)]
                if curve < 0
                else ([0] if len(cuts) > 2 else range(curve + 1))
            )
            _, a, b, err, c = min(
                (
                    *fit(
                        (l, row[l:r], size),
                        prec,
                        drop,
                        c if bench == "ex232" else -c,
                        step,
                    ),
                    c,
                )
                for c in candidates
            )
            sels.append(sel)
            bends.append(c)
            coeff.append((a, b))
            for j, d in enumerate(err, l):
                if d:
                    errors[i * size + j] = d
    print(
        bench,
        bits,
        prec,
        drop,
        curve,
        "errs",
        len(errors),
        max(map(abs, errors.values()), default=0),
        flush=True,
    )
    # Every negative correction is expressed as the complement of a positive bit.
    low = min([0] + list(errors.values()))
    offset = (1 << (-low).bit_length()) - 1
    curve = abs(curve)
    bias = offset * scale + (curve if bench == "ex232" else 0)
    words = [(a << width) | ((b - bias) % (1 << width)) for a, b in coeff]
    ns = max(words).bit_length()

    def group(sel):
        if len(sel) * 2 > len(sels):
            return merge(g, [y for y in sels if y not in sel]) ^ 1
        return merge(g, sel)

    lut = shared(g, [], sels, words, ns)
    cols = [[v] for v in lut[:width]]
    stages = [len(g.nodes)]
    dec = decode(g, lo)
    for sign in (1, -1):
        for j in range(max([0] + [sign * v for v in errors.values()]).bit_length()):
            terms = []
            for i, h in enumerate(hi):
                active = [
                    d
                    for t, d in enumerate(dec)
                    if max(0, sign * errors.get(i * size + t, 0)) >> j & 1
                ]
                if active:
                    terms.append(g.AND(h, merge(g, active)))
            cols[q + j].append(merge(g, terms) ^ (sign < 0))
    stages.append(len(g.nodes))
    if curve:
        masks = {}
        fold = decode(g, [g.XOR(v, lo[-1]) for v in lo[:-1]])
        for c in sorted(set(bends)):
            y = group([y for y, v in zip(sels, bends) if v == c])
            for j in range(curve.bit_length()):
                mask = tuple(
                    d
                    for t, d in enumerate(fold)
                    if (
                        (curve if bench == "ex232" else 0)
                        + (1 if bench != "ex232" else -1)
                        * displacement(c, t, size, step)
                    )
                    >> j
                    & 1
                )
                masks.setdefault(j, []).append(g.AND(y, merge(g, mask)))
        for j, lits in masks.items():
            cols[j].append(merge(g, lits))
    stages.append(len(g.nodes))
    for i, b in enumerate(lo):
        for j, y in enumerate(lut[width:]):
            k = i + j - drop
            if 0 <= k < width:
                cols[k].append(g.AND(b, y))
    z = sum_bits(g, cols, True)[q:]
    out = [g.AND(normal, v ^ inv) for v in z]
    out[-1] = g.OR(out[-1], nan)
    print(output, stages, g.write(output, out + tail), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex23{i}" for i in range(1, 6)])
    p.add_argument("output", type=Path)
    p.add_argument("--bits", type=int, default=5)
    p.add_argument("--prec", type=int, default=6)
    p.add_argument("--drop", type=int, default=3)
    p.add_argument(
        "--curve",
        type=int,
        default=0,
        help="maximum curvature class, negative for one fixed class",
    )
    p.add_argument(
        "--step", type=int, default=0, help="use a plateau between step and n-step"
    )
    args = p.parse_args()
    if not 4 <= args.bits <= 7 or not 0 <= args.drop < args.prec:
        p.error("require 4..7 low bits and 0 <= drop < prec")
    generate(**vars(args))
