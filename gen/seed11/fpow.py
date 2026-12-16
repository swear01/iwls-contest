#!/usr/bin/env python3
"""FP16 powers with split-square rounding and a rounded digit recurrence.

python3 gen/seed11/fpow.py ex232 --bits 5 --out sq.aig
python3 gen/seed11/fpow.py ex233 --bits 2 --out sqrt.aig
"""

import argparse
import importlib
import sys
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from intarith import Arith, BitHeap, add2
from seed8.logs import ge, rom
from seed8.root3 import decode, shared
from seed9.rp import ge as linear_ge
from seed9.rp import specials
from structured_lib import G


def square_front(g, m, e):
    # For 8 <= e < 23 the biased exponent is 2*(e-8)+1+s.
    s = linear_ge(g, m, 424)
    ov = g.AND(e[4], g.OR(e[3], g.AND_n(e[:3])))
    valid = g.AND(g.OR(e[3], e[4]), ov ^ 1)
    nan = g.AND(g.AND_n(e), g.OR_n(m))
    ex = [g.OR(ov, g.AND(valid, s ^ 1))]
    carry = s
    for x in e[:3] + [e[4]]:
        ex.append(g.OR(ov, g.AND(valid, g.XOR(x, carry))))
        carry = g.AND(x, carry)
    return valid, nan, ex + [0]


def square(g, m, b, adder, script, mode, norm):
    # H=2^(10-b)+m_hi. Discard b+1 low product bits after including
    # the rounding constant in L^2. Cross products then start at bit 0.
    s = ge(g, m, 424) if mode == "base" else linear_ge(g, m, 424)
    low, high = m[:b], m[b:]
    unit = 1 << (b + 1)
    w = 20 - b
    heap = BitHeap(Arith(g), w)
    hh = [(i + (1 << (10 - b))) ** 2 for i in range(1 << (10 - b))]
    for i, x in enumerate(rom(g, high, hh, w - b + 1, script)):
        heap.add(x, i + b - 1)
    # In the upper binade ties are possible only for m = 32 mod 64.
    # Their truncated significand is even, hence add 1023, not 1024.
    if mode == "base":
        words = [(i * i + r) // unit for r in (512, 1023) for i in range(1 << b)]
        addr = low + [s]
    else:
        # The lower binade never ties (512 has odd 2-adic valuation).
        # Thus both binades can round half-down. Move the constant
        # difference out of the low square and into a single heap column.
        words = [(i * i + 511) // unit for i in range(1 << b)]
        addr = low
        heap.add(s, 8 - b)
        if mode == "merge":
            words = [v + (i << (10 - b)) for i, v in enumerate(words)]
    for i, x in enumerate(rom(g, addr, words, max(words).bit_length(), script)):
        heap.add(x, i)
    print("tables", len(g.nodes), end=" ")
    for i, x in enumerate(low):
        for j, y in enumerate(high if mode == "merge" else high + [1]):
            heap.add(g.AND(x, y), i + j)
    heap.compress("tdm")
    z = heap.finish(adder)[9 - b :]
    if mode == "gate":
        # Factor normal-enable into the two shift controls.
        a, b = g.AND(norm, s ^ 1), g.AND(norm, s)
        return [g.OR(g.AND(a, x), g.AND(b, y)) for x, y in pairwise(z)]
    return [g.MUX(s, y, x) for x, y in pairwise(z)]


def root(g, m, e, b, adder, script, mode):
    # For a candidate k = q*2^j with q odd, accept if N >= k*(k-1)+1.
    # Signed residue r_j = floor((N+k-1)/4^j) - q^2.
    # Initial b decisions can be grouped into one small ROM.
    parity = e[0] ^ 1
    x = [0] + m + [1, 0]
    rad = [g.MUX(parity, x[i], x[i + 1]) for i in range(12)]
    if mode == "base":
        rad = add2(Arith(g), rad, [0] * 12, 1, adder)[0]
    else:
        rad = [g.XOR(v, g.AND_n(rad[:i])) for i, v in enumerate(rad)]
    j = 10 - b
    start = 2 * j - 10
    prefix = rad[start:]
    vals = []
    for v in range(1 << len(prefix)):
        q = 3
        for step in range(9, j, -1):
            a = (v >> (2 * (step - j))) >= q * q
            q = 2 * q + (1 if a else -1)
        r = v - q * q
        vals.append((r << b) | (q >> 1))
    init = rom(g, prefix, vals, 2 * b + 3, script)
    q = [1] + init[:b]
    r = init[b:]
    ar = Arith(g, "area" if adder == "ripple" and mode != "lean" else "depth")
    print("seed", len(g.nodes), end=" ")
    for j in range(10 - b, 0, -1):
        take = r[-1] ^ 1
        qnew = [1, take] + q[1:]
        # r_{j-1} = 4(r_j +/- q) + d - 1. Add the leading 1 of k
        # to N up front, since its carry may affect even the first trial.
        if j >= 6:
            pair = rad[2 * j - 12 : 2 * j - 10]
        elif j == 1:
            pair = [0, take]
        else:
            pair = qnew[j - 1 : j + 1]
        nz = g.OR_n(pair)
        pair = [pair[0] ^ 1, g.XNOR(*pair)]
        # Including the borrow from d-1 leaves the LSB independent of sign.
        y = [nz] + [g.XOR(x, take) for x in q[1:] + [0]]
        kind = adder
        if mode == "mix" and len(y) < 7:
            kind = "ripple"
        if mode == "late" and len(y) > 7:
            kind = "ripple"
        if mode == "carry":
            # Keep the area-efficient low adders and derive only the last
            # carry via a separate balanced generate/propagate tree.
            high = add2(ar, r[: len(y)], y, 0, "ripple")[0]

            def carry(i, j, r=r, y=y):
                if i + 1 == j:
                    return g.AND(r[i], y[i]), g.OR(r[i], y[i])
                mid = (i + j) // 2
                gh, ph = carry(mid, j)
                gl, pl = carry(i, mid)
                return g.OR(gh, g.AND(ph, gl)), g.AND(ph, pl)

            high[-1] = g.XOR(g.XOR(r[len(y) - 1], y[-1]), carry(0, len(y) - 1)[0])
        else:
            high = add2(ar, r[: len(y)], y, 0, kind)[0]
        r = pair + high
        q = qnew
    return [r[-1] ^ 1] + q[1:-1]


def fit_cells(row, b, q):
    """Fit independent binary weights by maximizing interval overlap."""
    unit = 1 << q
    scale = unit * (row[-1] - row[0]) / (len(row) - 1)
    weights = [round(scale * (1 << i)) for i in range(b)]

    def score():
        offsets = [
            v * unit - sum(w for i, w in enumerate(weights) if j >> i & 1)
            for j, v in enumerate(row)
        ]
        ordered = sorted(offsets)
        left = 0
        best = None
        for i, a in enumerate(ordered):
            while a - ordered[left] >= unit:
                left += 1
            key = (
                left - i,
                max(a - ordered[0], ordered[-1] - a + unit - 1),
                sum(v.bit_count() for v in weights),
            )
            if best is None or key < best[0]:
                best = key, a
        key, a = best
        return key, a, [((v - a + unit - 1) // unit) for v in offsets]

    for order in (range(b - 1, -1, -1), range(b)):
        for i in order:
            x = weights[i]
            opts = []
            for v in range(max(0, x - 2), x + 3):
                weights[i] = v
                opts.append((score()[0], v))
            weights[i] = min(opts)[1]
    _, a, err = score()
    return [a] + weights, err


def cells(g, bench, ref, m, e, b, adder, q):
    # Each cell has one intercept and one independently rounded weight
    # per input bit. Split the reciprocal-square discontinuity explicitly.
    x = m + ([e[0] ^ 1] if bench == "ex235" else [])
    hi, lo = decode(g, x[b:]), decode(g, x[:b])
    size = 1 << b
    rows = []
    for i, sel in enumerate(hi):
        start = i * size
        values = [~ref(15 * 1024 + start + j) for j in range(size)]
        cuts = [0, size]
        if bench == "ex234" and start < 424 < start + size:
            cuts.insert(1, 424 - start)
        for l, r in pairwise(cuts):
            mask = sel
            if l:
                mask = g.AND(sel, ge(g, m[:b], l))
            if r < size:
                mask = g.AND(sel, ge(g, m[:b], r) ^ 1)
            # Extend the local secant outside the selected subinterval.
            vals = values[l:r]
            delta = (vals[-1] - vals[0]) / (len(vals) - 1)
            expanded = [
                round(vals[0] + (j - l) * delta) if not l <= j < r else values[j]
                for j in range(size)
            ]
            coeff, err = fit_cells(expanded, b, q)
            rows.append((mask, coeff, err[l:r], l))
    widths = [10 + q] + [
        max(row[1][i + 1] for row in rows).bit_length() for i in range(b)
    ]

    def pack(vals):
        word = 0
        for w, v in reversed(list(zip(widths, vals))):
            word = (word << w) | (v & ((1 << w) - 1))
        return word

    sels = [row[0] for row in rows]
    lut = shared(g, [], sels, [pack(row[1]) for row in rows], sum(widths))
    heap = BitHeap(Arith(g), 10 + q)
    for i, w in enumerate(widths):
        for j, v in enumerate(lut[:w]):
            heap.add(v if not i else g.AND(x[i - 1], v), j)
        lut = lut[w:]
    errors = [
        (g.AND(mask, lo[l + j]), d)
        for mask, _, err, l in rows
        for j, d in enumerate(err)
        if d
    ]
    print("weights", len(g.nodes), "fix", len(errors), end=" ")
    for sign in (1, -1):
        for j in range(max([0] + [sign * d for _, d in errors]).bit_length()):
            hits = [hit for hit, d in errors if d * sign > 0 and abs(d) >> j & 1]
            heap.add(g.OR_t(hits), q + j, neg=sign < 0)
    heap.compress("tdm")
    return [v ^ 1 for v in heap.finish(adder)[q:]]


def build(bench, b, adder, script, mode="base", q=3):
    ref = importlib.import_module(bench).f
    g = G(16)
    m, e, s = g.inputs[:10], g.inputs[10:15], g.inputs[-1]
    if mode == "gate":
        norm, nan, tail = square_front(g, m, e)
    else:
        norm, nan, tail = specials(g, bench, ref, m, e, s)
    print("front", len(g.nodes), end=" ")
    if bench == "ex232":
        body = square(g, m, b, adder, script, mode, norm)
    elif bench == "ex233":
        body = root(g, m, e, b, adder, script, mode)
    else:
        body = cells(g, bench, ref, m, e, b, adder, q)
    assert len(body) == 10
    vals = g.simulate(body)
    errors = []
    for i in range(1024 if bench in ("ex232", "ex234") else 2048):
        x = (15 << 10) + i
        diff = (ref(x) & 1023) ^ sum(((v >> x) & 1) << j for j, v in enumerate(vals))
        if diff:
            errors.append((i, diff))
    assert not errors, (len(errors), errors[:8])
    out = body if mode == "gate" else [g.AND(norm, v) for v in body]
    out[-1] = g.OR(out[-1], nan)
    return g, out + tail


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex232", "ex233", "ex234", "ex235"])
    ap.add_argument(
        "--bits",
        type=int,
        required=True,
        help="low square/cell width, or number of leading root trials",
    )
    ap.add_argument("--q", type=int, default=3)
    ap.add_argument("--mode", default="base")
    ap.add_argument("--adder", default="ripple")
    ap.add_argument("--script", default="sop", choices=("sop", "fast", "mux"))
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    limits = {"ex232": (3, 7), "ex233": (1, 4), "ex234": (4, 6), "ex235": (4, 6)}
    modes = {
        "ex232": ("base", "bias", "merge", "gate"),
        "ex233": ("base", "mix", "late", "lean", "carry"),
    }
    lo, hi = limits[args.bench]
    if not lo <= args.bits <= hi or args.mode not in modes.get(args.bench, ("base",)):
        ap.error("invalid bit count or architecture for the selected benchmark")
    if not 1 <= args.q <= 8:
        ap.error("cell precision must be in 1..8")
    g, out = build(args.bench, args.bits, args.adder, args.script, args.mode, args.q)
    print(args.out, g.write(args.out, out))
