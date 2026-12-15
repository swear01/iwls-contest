#!/usr/bin/env python3
"""Fit rounding thresholds or linear segments for exp(x) or 10**x.

    python3 gen/fpexp_fit.py ex200 --out seeds/fit/ex200.aig
    python3 gen/fpexp_fit.py ex222 --linear 7 --adder arrc0 --out seeds/fit/ex222.aig

The sign fold uses one's complement. Fit the table *after* truncating the
product, so the missing increment and any double rounding are included.
"""
import argparse
from pathlib import Path

from fpexp2_aig import Circuit, TAB_SCRIPTS, embed_table, sd_digits
from fpfit import correct_bits, interpolate, line, verify
from intarith import BitHeap, add2
import ex200
import ex202
import ex220
import ex222

# Reference, fraction bits, reduced argument bits, multiplier scale, integer multiplier.
CONFIG = {
    "ex200": (ex200.f, 7, 15, 17, 189097),
    "ex202": (ex202.f, 7, 16, 15, 108853),
    "ex220": (ex220.f, 10, 21, 21, 3025551),
    "ex222": (ex222.f, 10, 21, 21, 6966588),
}


def fit(samples, width, low_bits):
    """Each row contains (rounded fraction including carry, low bits of argument)."""
    mask = (1 << low_bits) - 1
    rows = []
    for bucket, row in enumerate(samples):
        if not row:
            rows.append(rows[-1] if rows else (0, mask))
            continue
        base = min((1 << width) - 1, min(row)[0])
        lower = max((x for y, x in row if y == base), default=0)
        upper = min((x for y, x in row if y > base), default=mask + 1)
        if base < 0 or max(row)[0] > base + 1 or lower >= upper:
            raise ValueError(f"bucket {bucket} cannot be separated at this precision")
        # Put the boundary on the coarsest binary grid allowed by the samples.
        cut = next(upper >> k << k for k in range(low_bits, -1, -1)
                   if (upper >> k << k) > lower)
        rows.append((base, cut - 1))
    return rows


def build(bench, tree="tdm", adder="sklansky", script="db", index=None, precision=8):
    ref, m, q, scale, const = CONFIG[bench]
    eb = 15 - m
    bias = (1 << (eb - 1)) - 1
    one, inf = bias << m, ((1 << eb) - 1) << m
    a = index if index is not None else m + 1
    if not 1 <= a < q or precision <= 0:
        raise ValueError("invalid table index width or coefficient precision")
    samples = []
    nb = q - a
    values = [ref(x) for x in range(65536)]
    # Outside this interval results are 1, 0, infinity or canonical NaN.
    overflow = values.index(inf)
    flush = values.index(0, 32768) - 32768
    elo = min(x >> m for x in range(inf)
              if values[x] != one or values[x + 32768] != one)
    ehi = (max(overflow, flush) - 1) >> m
    bins = [[] for _ in range(1 << a)]
    for sign, stop in enumerate((overflow, flush)):
        for mag in range(elo << m, stop):
            shift = scale + bias + m - q - (mag >> m)
            u = (1 << m) | (mag & ((1 << m) - 1))
            z = ((u * const) >> shift) ^ -sign
            y = values[(sign << 15) | mag] - ((bias + (z >> q)) << m)
            key, lo = (z >> nb) % (1 << a), z % (1 << nb)
            bins[key].append((y, lo))
            if index is not None:
                samples.append(((sign << 15) | mag, key, lo, y))
    c = Circuit()
    g, ar = c.g, c.ar
    frac, exp, sign = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    heap = BitHeap(ar, (((2 << m) - 1) * const).bit_length())
    heap.add_const(const << m)
    for shift, polarity in sd_digits(const):
        for i, bit in enumerate(frac):
            heap.add(bit, i + shift, neg=polarity < 0)
    heap.compress(tree)
    prod = heap.finish(adder)[scale + bias + m - q - ehi:]
    nw = (ehi - elo).bit_length()
    sel, _ = add2(ar, [(ehi >> i) & 1 for i in range(nw)],
                  [b ^ 1 for b in exp[:nw]], 1, "sklansky")
    y = c.barrel(prod, sel, q + eb, ehi - elo)
    z = [g.XOR(bit, sign) for bit in y]
    exponent, _ = add2(ar, z[q:], [(bias >> i) & 1 for i in range(eb)], 0, "ripple")
    if index is None:
        rows = fit(bins, m, nb)
        words = [base | (tau << m) for base, tau in rows]
        cols = [sum(((w >> j) & 1) << i for i, w in enumerate(words))
                for j in range(m + nb)]
        table = embed_table(g, cols, a, z[nb:q], TAB_SCRIPTS[script])
        inc = c.cmp_gt(z[:nb], table[m:])
        normal = c.inc(table[:m] + exponent, inc)
    else:
        # A much smaller table stores linear coefficients. Each exceptional
        # rounded fraction is corrected before its carry reaches the exponent.
        shift = q - m
        table = [line([(lo, y) for y, lo in row], shift, precision) if row else (0, 0)
                 for row in bins]
        fixes = {}
        for x, key, lo, y in samples:
            base, slope = table[key]
            pred = (base + ((slope * lo) >> shift)) >> precision
            if pred != y:
                fixes[x] = pred ^ y
        mant = interpolate(c, table, z[nb:q], z[:nb], shift, precision, m + 1, adder)
        mant = correct_bits(g, mant, g.inputs, fixes)
        normal = mant[:m] + c.inc(exponent, mant[m])

    # Determine saturation directly from magnitude, in parallel with the product.
    tiny = c.ge_const(exp, elo) ^ 1
    nan = g.AND(g.AND_n(exp), g.OR_n(frac))
    pos_inf = g.AND(sign ^ 1, c.ge_const(g.inputs[:15], overflow))
    zero = g.AND(sign, c.ge_const(g.inputs[:15], flush))
    live = g.OR_n([tiny, zero, pos_inf]) ^ 1
    out = [g.AND(live, bit) for bit in normal]
    out[m - 1] = g.OR(out[m - 1], nan)
    for j in range(m, 15):
        out[j] = g.OR_n([out[j], pos_inf, nan, tiny if (one >> j) & 1 else 0])
    out.append(0)
    verify(g, out, values)
    return g, out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=CONFIG)
    parser.add_argument("--tree", choices=["tdm", "dadda", "wallace", "array"], default="tdm")
    parser.add_argument("--adder", default="sklansky")
    parser.add_argument("--script", choices=TAB_SCRIPTS, default="db")
    parser.add_argument("--linear", type=int, metavar="INDEX_BITS",
                        help="use a piecewise linear table with this many address bits")
    parser.add_argument("--precision", type=int, default=8)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.linear is not None and args.script != "db":
        parser.error("--script only applies to threshold tables")
    g, outputs = build(args.bench, args.tree, args.adder, args.script, args.linear, args.precision)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    area, depth = g.write(args.out, outputs)
    print(f"{args.bench} {area} AND @ {depth}, exact on 65536 inputs")
