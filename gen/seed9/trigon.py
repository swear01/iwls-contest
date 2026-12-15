#!/usr/bin/env python3
"""Sine/tangent with shared windows of 2/pi and clipped-scale interpolation.

For half precision multiply the significand by a single signed-digit
constant before selecting a binary point. For bfloat, first select a
window shared across adjacent exponents. Residual errors use odd symmetry.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from fpexp2_aig import Circuit, sd_digits
from fpfit import correct_bits, line
from fptrig_fit import CONFIG
from fptrig_proto import PREC, TWO_OVER_PI
from intarith import BitHeap
from seed6.trig import normalise, safe_rom


def reduce_angle(c, m, bias, emin, nb, gc, block, adder, align):
    g = c.g
    exp = g.inputs[m:15]
    u = g.inputs[:m] + [1]
    if m == 10:
        # ~e = 31-e. Retain extra low bits in the product until after shifting.
        high = 31 - bias - m + gc
        const = (TWO_OVER_PI + (1 << (PREC - high - 1))) >> (PREC - high)
        heap = BitHeap(c.ar, nb + 16)
        for i, sign in sd_digits(const):
            for j, b in enumerate(u):
                heap.add(b, i + j, neg=sign < 0)
        heap.compress("dadda" if align else "tdm")
        prod = heap.finish(adder)
        shifted = c.barrel(prod, [a ^ 1 for a in exp], nb, 31)
        return shifted, lambda e, v: const * v >> (31 - e)
    # High exponent bits select a shared bit string, low bits slide within it.
    span = (1 << block) - 1

    def word(e):
        return TWO_OVER_PI >> (PREC + bias + m - gc - e)

    words = [word(e + span) if e + span >= emin else 0 for e in range(0, 256, span + 1)]
    constants = safe_rom(g, exp[block:], words, nb + span)
    coeff = c.barrel(constants, [a ^ 1 for a in exp[:block]], nb, span)
    heap = BitHeap(c.ar, nb)
    for i, a in enumerate(u):
        for j, b in enumerate(coeff[: nb - i]):
            heap.add(g.AND(a, b), i + j)
    heap.compress("dadda" if align else "tdm")
    return heap.finish(adder), lambda e, v: word(e) * v


def truncated(x, slope, drop):
    val = x * slope
    for i in range(drop):
        if (x >> i) & 1:
            val -= (slope % (1 << (drop - i))) << i
    return val


def local_fit(row, shift, prec, drop, align):
    """Maximise inliers for nearby slopes, accounting for omitted columns."""
    base, target = line(row, shift, prec)
    if not drop and not align:
        return base, target
    best = (-1, 0)
    for s in sorted(
        range(max(0, target - 5), min(1 << (prec + 2), target + 5) + 1),
        key=lambda k: (abs(k - target), k.bit_count()),
    ):
        low = sorted((y << prec) - (truncated(x, s, drop) >> shift) for x, y in row)
        start = 0
        for end, b in enumerate(low):
            while b - low[start] >= 1 << prec:
                start += 1
            if end - start < best[0]:
                continue
            if align:
                # Any intercept in [b, upper] covers this window. Select one
                # ending in as many zero bits as possible to simplify the ROM.
                upper = low[start] + (1 << prec) - 1
                n = max(0, (b ^ upper).bit_length() - 1)
                b = (upper >> n) << n
                rank = ((b | 1024) & -(b | 1024)).bit_length()
                rank += ((s | 1024) & -(s | 1024)).bit_length()
            else:
                rank = 0
            if (end - start, rank) > best:
                best = end - start, rank
                result = b, s
        if best[0] == len(row) - 1 and not align:
            break
    return result


def fit(ref, m, tan, emin, prod, gc, index, tail, prec, cap, drop, align):
    rows = [[] for _ in range(16 << index)]
    data = []
    shift = index + tail - m
    for x in range(emin << m, 32768 - (1 << m)):
        p = prod(x >> m, (1 << m) + (x % (1 << m)))
        neg = (p >> (gc + int(not tan))) & 1
        flip = (p >> (gc - 1)) & 1
        rev = (p >> gc ^ flip) & 1
        mag = (p ^ -flip) % (1 << (gc - 1))
        k = min(15, gc - 1 - mag.bit_length())
        t = (mag << k) >> (gc - 2 - index - tail)
        addr = ((rev * 8 + min(k, cap)) << index) | ((t >> tail) % (1 << index))
        lo = (t ^ -rev) % (1 << tail)
        offset = (int(tan) if rev else -1) * (max(0, k - cap) << m)
        y = ref(x)
        rows[addr].append((lo, (y & 32767) - offset))
        data.append((x, addr, lo, offset, neg, y))
    table = []
    for i, row in enumerate(rows):
        if row:
            table.append(local_fit(row, shift, prec, drop, align))
        elif (i >> index & 7) > cap:
            table.append(table[i - (1 << index)])
        else:
            table.append(table[-1] if table else (0, 0))
    fixes = {}
    for x, addr, lo, offset, neg, y in data:
        b, s = table[addr]
        pred = ((b + (truncated(lo, s, drop) >> shift)) >> prec) + offset
        err = y ^ ((neg << 15) | (pred & 32767))
        if err:
            fixes[x] = err
    return table, fixes


def build(bench, index, gc, prec, tail, cap, block, adder, lzc, drop, align):
    ref, m, tan = CONFIG[bench]
    bias = (1 << (14 - m)) - 1
    emin = min(x >> m for x in range(1 << m, 32768) if ref(x) != x)
    c = Circuit()
    g = c.g
    x = g.inputs
    exp = x[m:15]
    nb = gc + (1 if tan else 2)
    prod, model = reduce_angle(c, m, bias, emin, nb, gc, block, adder, align)
    stages = [len(g.nodes)]
    table, fixes = fit(
        ref, m, tan, emin, model, gc, index, tail, prec, cap, drop, align
    )
    neg = prod[-1]
    flip = prod[gc - 1]
    rev = g.XOR(prod[gc], flip)
    mag, count = normalise(g, [g.XOR(b, flip) for b in prod[: gc - 1]], lzc)
    k = safe_rom(g, count, [min(i, cap) for i in range(16)], 3)
    addr = mag[-index - 1 : -1] + k + [rev]
    lo = [g.XOR(b, rev) for b in mag[-index - tail - 1 : -index - 1]]
    stages.append(len(g.nodes))
    sw = max(s for _, s in table).bit_length()
    coeff = safe_rom(g, addr, [(b << sw) | s for b, s in table], sw + 15 + prec)
    stages.append(len(g.nodes))
    shift = index + tail - m
    heap = BitHeap(c.ar, 15 + prec + shift)
    for i, a in enumerate(lo):
        for j, b in enumerate(coeff[:sw]):
            if i + j >= drop:
                heap.add(g.AND(a, b), i + j)
    for j, b in enumerate(coeff[sw:]):
        heap.add(b, j + shift)
    adj = safe_rom(
        g,
        count + [rev],
        [(int(tan) if i >= 16 else -1) * max(0, (i & 15) - cap) for i in range(32)],
        len(exp),
    )
    for j, b in enumerate(adj):
        heap.add(b, m + j + prec + shift)
    heap.compress("dadda" if align else "tdm")
    val = heap.finish(adder)[prec + shift :] + [g.XOR(x[15], neg)]
    stages.append(len(g.nodes))
    val = correct_bits(g, val, x[:15], fixes)
    special = g.AND_n(exp)
    active = g.AND(special ^ 1, c.ge_const(exp, emin))
    keep = g.AND(g.OR_n(exp), g.OR(special, active) ^ 1)
    nan = (1 << 15) - (1 << (m - 1))
    out = [
        g.OR_n(
            [
                g.AND(active, b),
                g.AND(x[j], keep if j < 15 else g.OR(special, active) ^ 1),
                special if (nan >> j) & 1 else 0,
            ]
        )
        for j, b in enumerate(val)
    ]
    stages.append(len(g.nodes))
    print(
        bench,
        "reduce/norm/table/mac/fix+out",
        [a - b for a, b in zip(stages, [0] + stages)],
        len(fixes),
        "fixes",
    )
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=CONFIG)
    p.add_argument("--index", type=int)
    p.add_argument("--gc", type=int)
    p.add_argument(
        "--align",
        action="store_true",
        help="favour trailing-zero coefficients and use Dadda trees",
    )
    p.add_argument("--drop", type=int, default=0)
    p.add_argument("--prec", type=int)
    p.add_argument("--tail", type=int)
    p.add_argument("--cap", type=int, choices=range(3, 8), default=7)
    p.add_argument("--block", type=int, choices=range(1, 6), default=3)
    p.add_argument("--adder", default="arrc0")
    p.add_argument("--lzc", choices=["serial", "onehot"], default="serial")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    defaults = {
        "ex206": (4, 26, 8, 11),
        "ex207": (5, 25, 6, 9),
        "ex226": (6, 22, 6, 10),
        "ex227": (6, 22, 6, 10),
    }
    params = [
        v or d for v, d in zip((a.index, a.gc, a.prec, a.tail), defaults[a.bench])
    ]
    index, gc, prec, tail = params
    if min(index, prec, tail) < 1 or not index + tail + 2 <= gc <= 60:
        p.error("Expected positive widths and index + tail + 2 <= gc <= 60")
    if index + tail < CONFIG[a.bench][1] or a.drop < 0:
        p.error("Too few angular bits or negative column threshold")
    a.out.parent.mkdir(parents=True, exist_ok=True)
    g, out = build(a.bench, *params, a.cap, a.block, a.adder, a.lzc, a.drop, a.align)
    print(g.write(a.out, out))
