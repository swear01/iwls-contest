#!/usr/bin/env python3
"""Shallow log2 seeds: group input exponents by the output scale.

For x = 2^p (1+m), positive p gives p + log2(1+m). For p < -1,
the magnitude is (-p-1) + (1-log2(1+m)). The integer term v fixes
the scale k = floor(log2(v)) except for a possible rounding carry.
Precompute both possible high fields in parallel with the low fraction.
"""

import argparse
import importlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from fpexp2_aig import embed_table
from fpfit import verify


def rom(g, address, values, width):
    """Omit constant columns before invoking ABC's multi-output truth reader."""
    cols = [
        sum(((v >> j) & 1) << i for i, v in enumerate(values)) for j in range(width)
    ]
    const = {0: 0, (1 << len(values)) - 1: 1}
    variable = list(dict.fromkeys(c for c in cols if c not in const))
    if variable:
        bits = embed_table(g, variable, len(address), address)
        const.update(zip(variable, bits))
    return [const[c] for c in cols]


def build(bench):
    m = 7 if bench == "ex204" else 10
    bias = (1 << (14 - m)) - 1
    em = 2 * bias + 1
    unit = 1 << m
    ref = importlib.import_module(bench).f
    g = AIG(16)
    frac, exp, sign = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    groups = {}
    high = [0] * (em + 1)
    raised = high.copy()
    for e in range(1, em):
        p = e - bias
        if p in (0, -1):
            continue
        value = p if p > 0 else -p - 1
        k = value.bit_length() - 1
        groups.setdefault((p < 0, k), []).append(e)
        high[e] = ((p < 0) << 15) | ((bias + k - 1) * unit + (value << (m - k)))
        raised[e] = high[e] + (1 << (m - k))

    def decode(e):
        return g.AND_n(bit ^ 1 ^ ((e >> j) & 1) for j, bit in enumerate(exp))

    base = rom(g, exp, high, 16)
    upper = rom(g, exp, raised, 16)
    corrections = []
    low = [[] for _ in range(16)]
    logs = [math.log2(1 + f / unit) for f in range(unit)]
    for (neg, k), exponents in groups.items():
        enable = g.OR_n(decode(e) for e in exponents)
        width = m - k
        values = [round((1 - y if neg else y) * (1 << width)) for y in logs]
        word = rom(g, frac, values, width + 1)
        corrections.append(g.AND(enable, word[-1]))
        for j, bit in enumerate(word[:-1]):
            low[j].append(g.AND(enable, bit))
    carry = g.OR_n(corrections)
    # Inputs near one have no fixed leading bit.
    for e in (bias - 1, bias):
        bank = rom(g, frac, [ref(e * unit + f) for f in range(unit)], 16)
        for j, bit in enumerate(bank):
            low[j].append(g.AND(decode(e), bit))
    normal = g.AND_n([sign ^ 1, decode(0) ^ 1, decode(em) ^ 1])
    nan = g.AND(decode(0) ^ 1, g.OR(sign, g.AND(decode(em), g.OR_n(frac))))
    out = []
    for j in range(16):
        bit = g.OR_n(low[j] + [g.MUX(carry, upper[j], base[j])])
        special = (
            decode(0) if j == 15 else normal ^ 1 if j >= m else nan if j == m - 1 else 0
        )
        out.append(g.OR(special, g.AND(normal, bit)))
    verify(g, out, [ref(x) for x in range(65536)])
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=("ex204", "ex224"))
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    g, bits = build(args.bench)
    args.out.parent.mkdir(exist_ok=True, parents=True)
    print(args.bench, g.write(args.out, bits))
