#!/usr/bin/env python3
"""Sine and tangent via folded 2/pi range reduction and integer linear interpolation.

    python3 gen/fptrig_fit.py ex207 --out seeds/fit/ex207.aig

The coefficient address uses the high bits of the normalised angle, the
clipped leading-zero count and the direction of the local segment. Sparse
exceptions share decoders across both input signs by odd symmetry.
"""
import argparse
from pathlib import Path

from fptrig_aig import cval, build_mult1
from fpexp2_aig import Circuit
from fpfit import correct_bits, interpolate, line, rom, verify
from intarith import add2
import ex206
import ex207
import ex226
import ex227

# Reference, fraction width, tangent (rather than sine).
CONFIG = {
    "ex206": (ex206.f, 7, False),
    "ex207": (ex207.f, 7, True),
    "ex226": (ex226.f, 10, False),
    "ex227": (ex227.f, 10, True),
}


def fit(bench, index, gc, prec, tail):
    ref, m, tangent = CONFIG[bench]
    bias = (1 << (14 - m)) - 1
    emax = bias * 2 + 1
    emin = min(x >> m for x in range(1 << m, emax << m) if ref(x) != x)
    constants = [cval(e - bias, gc, m) % ((2 if tangent else 4) << gc) if emin <= e < emax else 0
                 for e in range(emax + 1)]
    # Fold into the first half-quadrant. Reverse the local coordinate on
    # descending segments so all slopes can use an unsigned multiplier.
    rows = [[] for _ in range(16 << index)]
    data = []
    for x in range(emin << m, emax << m):
        prod = constants[x >> m] * ((1 << m) | (x % (1 << m)))
        odd = (prod >> gc) & 1
        neg = odd if tangent else (prod >> (gc + 1)) & 1
        flip = (prod >> (gc - 1)) & 1
        reverse = odd ^ flip
        mag = (prod ^ -flip) % (1 << (gc - 1))
        k = min(15, gc - 1 - mag.bit_length())
        norm = (mag << k) >> (gc - 2 - index - tail)
        addr = (((reverse << 3) + min(k, 7)) << index) | ((norm >> tail) % (1 << index))
        lo = (norm ^ -reverse) % (1 << tail)
        offset = (int(tangent) if reverse else -1) * (max(0, k - 7) << m)
        y = ref(x)
        rows[addr].append((lo, (y & 32767) - offset))
        data.append((x, addr, lo, offset, neg, y))
    shift = tail + index - m
    table = []
    for row in rows:
        if row:
            table.append(line(row, shift, prec))
        else:
            table.append(table[-1] if table else (0, 0))
    fixes = {}
    for x, addr, lo, offset, neg, y in data:
        b, s = table[addr]
        pred = ((b + ((lo * s) >> shift)) >> prec) + offset
        err = y ^ ((neg << 15) | (pred & 32767))
        if err:
            fixes[x] = err
    return m, emin, constants, table, fixes


def build(bench, index, gc, prec, tail, adder):
    m, emin, constants, table, fixes = fit(bench, index, gc, prec, tail)
    ref, _, tangent = CONFIG[bench]
    c = Circuit()
    g, ar = c.g, c.ar
    x = g.inputs
    exp = x[m:15]
    cfg = dict(tree="tdm", adder=adder)
    const = rom(g, exp, constants, gc + (1 if tangent else 2))
    prod = build_mult1(g, ar, cfg, const, x[:m] + [1])
    neg = prod[gc if tangent else gc + 1]
    flip = prod[gc - 1]
    reverse = g.XOR(prod[gc], flip)
    mag = [g.XOR(b, flip) for b in prod[:gc - 1]]
    count = []
    for step in (8, 4, 2, 1):
        empty = g.OR_n(mag[-step:]) ^ 1
        count.insert(0, empty)
        mag = [g.MUX(empty, a, b) for a, b in zip([0] * step + mag, mag)]
    # The last table handles all smaller angles using the exponent correction.
    k = [g.OR(bit, count[3]) for bit in count[:3]]
    addr = mag[-index - 1:-1] + k + [reverse]
    lo = [g.XOR(b, reverse) for b in mag[-index - tail - 1:-index - 1]]
    shift = tail + index - m
    val = interpolate(c, table, addr, lo, shift, prec, 15, adder)
    # For k >= 8, adjust the exponent by +/-(1 + k[2:0]). A cosine
    # near zero angle stays near one and needs no exponent adjustment.
    adj = [g.XOR(b, reverse ^ 1) for b in count[:3] + [0] * (len(exp) - 3)]
    adjusted, _ = add2(ar, val[m:], adj, reverse, "sklansky")
    correct = count[3] if tangent else g.AND(count[3], reverse ^ 1)
    val[m:] = [g.MUX(correct, a, b) for a, b in zip(adjusted, val[m:])]
    val.append(g.XOR(x[15], neg))

    val = correct_bits(g, val, x[:15], fixes)
    special = g.AND_n(exp)
    active = g.AND(special ^ 1, c.ge_const(exp, emin))
    passthrough = g.AND(g.OR_n(exp), g.OR(special, active) ^ 1)
    nan = (1 << 15) - (1 << (m - 1))
    out = []
    for j, bit in enumerate(val):
        normal = g.AND(active, bit)
        keep = g.AND(x[j], passthrough if j < 15 else g.OR(active, special) ^ 1)
        out.append(g.OR_n([normal, keep, special if (nan >> j) & 1 else 0]))
    values = [ref(x) for x in range(65536)]
    verify(g, out, values)
    return g, out, len(fixes)


# Index, range reduction fractional bits, coefficient precision, residual bits.
DEFAULTS = {
    "ex206": (4, 26, 8, 11),
    "ex207": (5, 25, 6, 9),
    "ex226": (6, 30, 6, 10),
    "ex227": (6, 30, 6, 10),
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=CONFIG)
    parser.add_argument("--index", type=int)
    parser.add_argument("--gc", type=int)
    parser.add_argument("--precision", type=int)
    parser.add_argument("--tail", type=int)
    parser.add_argument("--adder", default="arrc0")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    index, gc, precision, tail = [
        default if chosen is None else chosen
        for chosen, default in zip((args.index, args.gc, args.precision, args.tail),
                                   DEFAULTS[args.bench])
    ]
    if (min(index, tail, precision) < 1 or gc < index + tail + 2
            or index + tail < CONFIG[args.bench][1]):
        parser.error("need positive widths and fraction bits <= index + tail <= gc - 2")
    g, outputs, fixes = build(args.bench, index, gc, precision, tail, args.adder)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    area, depth = g.write(args.out, outputs)
    print(f"{args.bench} {area} AND @ {depth}, {fixes} corrections, exact on 65536 inputs")
