#!/usr/bin/env python3
"""Alternative architectures for ex206/ex207/ex226/ex227 built on fptrig_fit.

  --rr mult      : ROM(e) then u*C multiplier (original)
  --rr chunkN,M  : range reduction as per-(exponent, frac-chunk) product tables
                   summed in one carry-save heap (no constant ROM -> multiply chain)
  --lzc serial   : original 4-stage binary-search normaliser
  --lzc onehot   : leading-one one-hot detect + AND-OR select (parallel normaliser)
Exact full-domain simulation is run before writing.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse

import fptrig_fit as F
from fpexp2_aig import Circuit
from fpfit import correct_bits, interpolate, rom, verify
from fptrig_aig import build_mult1
from intarith import BitHeap, add2


def safe_rom(g, addr, words, width):
    from fpexp2_aig import embed_table

    n = len(addr)
    full = (1 << (1 << n)) - 1
    cols = [sum(((w >> j) & 1) << i for i, w in enumerate(words)) for j in range(width)]
    live = [j for j, cc in enumerate(cols) if cc not in (0, full)]
    res = [1 if cols[j] == full else 0 for j in range(width)]
    if live:
        for j, lit in zip(live, embed_table(g, [cols[j] for j in live], n, addr)):
            res[j] = lit
    return res


def interp_fused(circuit, table, addr, lo, shift, prec, width, adder, extra):
    g, ar = circuit.g, circuit.ar
    sw = max(s for _, s in table).bit_length()
    words = [(b << sw) | s for b, s in table]
    coeff = safe_rom(g, addr, words, sw + width + prec)
    slope, base = coeff[:sw], coeff[sw:]
    heap = BitHeap(ar, width + prec + shift)
    for i, a in enumerate(lo):
        for j, b in enumerate(slope):
            heap.add(g.AND(a, b), i + j)
    for j, b in enumerate(base):
        heap.add(b, j + shift)
    for b, col in extra:
        if col + prec + shift < width + prec + shift:
            heap.add(b, col + prec + shift)
    heap.compress("tdm")
    return heap.finish(adder)[prec + shift :]


def rr_chunks(c, exp, frac, constants, nb, chunks, adder):
    g, ar = c.g, c.ar
    heap = BitHeap(ar, nb)
    pos = 0
    m = len(frac)
    for ci, w in enumerate(chunks):
        bits = frac[pos : pos + w]
        last = ci == len(chunks) - 1
        words = []
        for v in range(1 << w):
            add = (1 << m) if last else 0  # hidden one folded into last chunk
            words += [(C * ((v << pos) + add)) % (1 << nb) for C in constants]
        # address: exponent low bits first then chunk bits -> index = v*len(constants)+e
        # constants has length 2**len(exp)
        addr = list(exp) + list(bits)
        col = safe_rom(g, addr, words, nb)
        for j, b in enumerate(col):
            heap.add(b, j)
        pos += w
    assert pos == m
    heap.compress("tdm")
    return heap.finish(adder)


def normalise(g, mag, lzc):
    if lzc == "serial":
        count = []
        for step in (8, 4, 2, 1):
            empty = g.OR_n(mag[-step:]) ^ 1
            count.insert(0, empty)
            mag = [g.MUX(empty, a, b) for a, b in zip([0] * step + mag, mag)]
        return mag, count
    n = len(mag)
    # k = min(15, leading zeros); one-hot over k = 0..15
    top = list(reversed(mag))  # top[i] = mag[n-1-i]
    pre = [0]
    for i in range(15):
        pre.append(g.OR(pre[-1], top[i]) if i else top[0])
    # balanced prefix: rebuild with OR_n for depth
    pre = [0] + [g.OR_n(top[:i]) for i in range(1, 16)]
    hot = [g.AND(top[k], pre[k] ^ 1) for k in range(15)] + [pre[15] ^ 1]
    out = []
    for j in range(n):
        terms = [g.AND(hot[k], mag[j - k]) for k in range(16) if j - k >= 0]
        out.append(g.OR_n(terms))
    count = [g.OR_n([hot[k] for k in range(16) if (k >> b) & 1]) for b in range(4)]
    return out, count


def build(bench, index, gc, prec, tail, adder, rr, lzc, fuse=False):
    m, emin, constants, table, fixes = F.fit(bench, index, gc, prec, tail)
    ref, _, tangent = F.CONFIG[bench]
    c = Circuit()
    g, ar = c.g, c.ar
    x = g.inputs
    exp = x[m:15]
    nb = gc + (1 if tangent else 2)
    if rr == "mult":
        const = rom(g, exp, constants, nb)
        prod = build_mult1(g, ar, {"tree": "tdm", "adder": adder}, const, x[:m] + [1])
    else:
        chunks = [int(t) for t in rr[5:].split(",")]
        prod = rr_chunks(c, exp, x[:m], constants, nb, chunks, adder)
    neg = prod[gc if tangent else gc + 1]
    flip = prod[gc - 1]
    reverse = g.XOR(prod[gc], flip)
    mag = [g.XOR(b, flip) for b in prod[: gc - 1]]
    mag, count = normalise(g, mag, lzc)
    k = [g.OR(bit, count[3]) for bit in count[:3]]
    addr = mag[-index - 1 : -1] + k + [reverse]
    lo = [g.XOR(b, reverse) for b in mag[-index - tail - 1 : -index - 1]]
    shift = tail + index - m
    adj = [g.XOR(b, reverse ^ 1) for b in count[:3] + [0] * (len(exp) - 3)]
    correct = count[3] if tangent else g.AND(count[3], reverse ^ 1)
    if fuse:
        # exponent correction injected into the interpolation heap (no 2nd adder)
        extra = [(g.AND(correct, b), m + j) for j, b in enumerate(adj)] + [
            (g.AND(correct, reverse), m)
        ]
        val = interp_fused(c, table, addr, lo, shift, prec, 15, adder, extra)
    else:
        val = interpolate(c, table, addr, lo, shift, prec, 15, adder)
        adjusted, _ = add2(ar, val[m:], adj, reverse, "sklansky")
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
    verify(g, out, [ref(v) for v in range(65536)])
    return g, out, len(fixes)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=F.CONFIG)
    p.add_argument("--adder", default="sklansky")
    p.add_argument("--rr", default="mult")
    p.add_argument("--lzc", default="serial")
    p.add_argument("--fuse", action="store_true")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    g, outs, nf = build(a.bench, *F.DEFAULTS[a.bench], a.adder, a.rr, a.lzc, a.fuse)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    area, depth = g.write(a.out, outs)
    print(
        f"{a.bench} rr={a.rr} lzc={a.lzc} fuse={a.fuse} adder={a.adder}: {area} AND @ {depth}, {nf} fixes, exact"
    )
