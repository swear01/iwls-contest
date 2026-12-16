"""Compressed bfloat16 cubes and bfloat16/binary16 cube roots.

Run power.py ex216 out.aig --mode lean --shift 315 inside the experiment directory.
The cube parameter encodes a decoder shuffle seed and a two-digit Gray mask.
For roots use five digits (block bits, slope precision, discarded product bits,
split penalty, curvature), e.g. ex239 out.aig --mode hybrid --shift 69432.
"""

import argparse
import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from seed8.root3 import product, shared, sum_bits, table


def ge(g, x, n, b=1):
    for j, v in enumerate(x):
        b = (g.AND if n >> j & 1 else g.OR)(v, b)
    return b


def add(g, x, y, carry=0):
    out = []
    for a, b in zip(x, y):
        t = g.AND(a, b)
        u = g.AND(g.OR(a, b), t ^ 1)
        s = g.AND(u, carry)
        out.append(g.AND(g.OR(u, carry), s ^ 1))
        carry = g.OR(t, s)
    return out, carry


def triple(g, x, d):
    """Compress x+2x+d before the final carry propagation."""
    carry = [0]
    ps = []
    for a, b, c in zip(x, [0] + x, d + [0] * len(x)):
        if c == 0:
            ps.append(a)
            carry.append(0)
        else:
            p, k = add(g, [a], [b], c)
            ps.extend(p)
            carry.append(k)
    # Leave shifted x in columns beyond the residual.
    extra = ([0] + x)[: len(x)]
    y = [0 if i < len(d) and d[i] else v for i, v in enumerate(extra)]
    # Boundary between compressed and two-row regions.
    for i in range(len(x)):
        if y[i]:
            if carry[i]:
                ps[i : i + 1], carry[i + 1] = add(g, [ps[i]], [y[i]], carry[i])
                carry[i] = 0
            else:
                carry[i] = y[i]
    return add(g, ps, carry)[0]


def cube(g, f, inv, mode, shift):
    m, e, s = g.inputs[:7], g.inputs[7:15], g.inputs[15]
    nz = g.OR_n(m)
    nan = g.AND(g.AND_n(e), nz)
    vals = [(f(127 * 128 + i) - 127 * 128) * (-1 if inv else 1) for i in range(128)]
    a, b = ge(g, m, 34), ge(g, m, 76)
    # In the reciprocal, zero mantissa is the extra normalization class.
    low = ge(g, e, 85) ^ 1
    high = ge(g, e, 170)
    edge84 = g.AND(low, ge(g, e, 84))
    edge169 = g.AND(high ^ 1, ge(g, e, 169))
    if inv:
        low = g.AND(low, g.AND(edge84, a) ^ 1)
        high = g.OR(high, g.AND(edge169, nz))
    else:
        high = g.OR(high, g.AND(edge169, b))
    live = g.OR(low, high) ^ 1
    sat = g.OR(low, nan) if inv else high
    if mode == "lean":
        low = ge(g, e, 84, a if inv else 0) ^ 1
        high = ge(g, e, 169, nz if inv else b)
        live = g.OR(low, high) ^ 1
        sat = g.OR(low, nan) if inv else high
    # Thermometer thresholds encode the offset for the first two exponent bits.
    offset = (
        [g.OR(nz ^ 1, g.AND(a, b ^ 1)), g.OR(nz ^ 1, b), nz]
        if inv
        else [g.AND(a, b ^ 1), b ^ 1, b]
    )
    first = triple(g, e[:2] + [0, 0], offset)
    rest = triple(g, e[2:], first[2:])
    eo = [g.OR(sat, g.AND(live, v ^ inv)) for v in first[:2] + rest]
    if mode == "lean":
        top = g.OR(e[-1], g.AND(g.AND_n(e[:7]), a))
        if inv:
            top = g.OR(e[-1], g.AND(g.AND_n(e[1:7]), g.OR(e[0], b)))
        eo[-1] = g.OR(nan, top ^ 1) if inv else top
    comp = int(inv)
    # The difference from 3*m is continuous across normalization boundaries.
    corrections = [v - 3 * i - comp for i, v in enumerate(vals)]
    if inv:
        corrections[0] = corrections[1]
        live = g.AND(live, nz)
    n = max(corrections).bit_length()
    cod = [v ^ ((v >> 1) & (shift % 100)) for v in corrections]
    order = list(range(7))
    if shift >= 100:
        import random

        random.Random(shift // 100).shuffle(order)
        cod = [
            cod[sum(((i >> j) & 1) << t for j, t in enumerate(order))]
            for i in range(128)
        ]
    coeff = table(g, [m[j] for j in order], cod, n)
    for i in range(n - 2, -1, -1):
        if ((shift % 100) >> i) & 1:
            coeff[i] = g.XOR(coeff[i], coeff[i + 1])
    y = triple(g, m, coeff)
    mo = [g.AND(live, v ^ inv) for v in y]
    mo[-1] = g.OR(mo[-1], nan)
    return mo + eo + [g.AND(nan ^ 1, s)]


def quotient(g, e, nz, all_m, inv, small):
    """Prefix ternary states drive quotient bits and final residue."""
    width = len(e)
    x = [v ^ inv for v in e]
    bias = (1 << (width - 1)) - 1
    inf, zero = g.AND_n(e), g.OR_n(e) ^ 1
    nan = g.AND(nz, inf)
    sat = g.OR(nan, zero) if inv else inf
    normal = g.OR(inf, zero) ^ 1
    rem = [0, 1, 0]
    q = [0] * width
    delta = (nz ^ 1) if inv else all_m
    for j in range(width - 1, -1, -1):
        v = x[j]
        a, b, c = rem
        if j >= 2:
            borrow = (
                g.OR_n(x[1 + int(inv) : j] + [g.AND(g.AND_n(x[: 1 + int(inv)]), delta)])
                ^ 1
            )
            q[j] = g.OR_n([c, g.AND_n([b, v, borrow ^ 1]), g.AND_n([a, v ^ 1, borrow])])
        if j >= 2 and small:
            q[j] = g.OR(c, g.MUX(borrow, g.AND(a, v ^ 1), g.AND(b, v)))
        if j == 1:
            # Carry/borrow at the two least significant quotient bits.
            u = x[0]
            t = g.OR(u, delta)
            p = g.AND(u, delta)
            geu = [1, g.OR(v, t), g.OR(v, p), g.AND(v, t), g.AND(v, p), 0]
            for k in range(2):
                terms = []
                for z, sel in enumerate(rem):
                    pat = (
                        [0]
                        + [
                            ((4 * z + l - (4 if inv else 2)) // 3 >> k) & 1
                            for l in range(5)
                        ]
                        + [0]
                    )
                    cuts = [i for i in range(6) if pat[i] != pat[i + 1]]
                    hit = g.OR_n(
                        g.AND(geu[l], geu[h] ^ 1) for l, h in zip(cuts[::2], cuts[1::2])
                    )
                    terms.append(g.AND(sel, hit))
                q[k] = g.OR_n(terms)
        # The third state is the complement of the other two.
        p = g.MUX(v, b, a)
        t = g.MUX(v, c, b)
        rem = [p, g.OR(p, t) ^ 1, t]
    eo = [g.OR(sat, g.AND(normal, v)) for v in q]
    if small:
        for i, v in enumerate(q):
            # Skip the clamp wherever both rounding choices already agree.
            lo = (1 << width) - (4 if inv else 2)
            hi = lo + (1 << width) - 1
            lozero = all(((lo + t) // 3 >> i & 1) == 0 for t in (0, 1))
            hione = all(((hi + t) // 3 >> i & 1) == 1 for t in (0, 1))
            if inv:
                t = v if ((lo + 1) // 3 >> i & 1) == 0 else g.AND(inf ^ 1, v)
                eo[i] = g.OR(nan if hione else sat, t)
            else:
                t = v if lozero else g.AND(v, zero ^ 1)
                eo[i] = t if hione else g.OR(inf, t)
    r = [
        rem[((1 << width) + ((bias + 1 - k) if inv else (bias + k))) % 3]
        for k in range(3)
    ]
    return eo, r, normal, nan


def fit(row, start, prec, drop, shape, lo):
    scale = 1 << (prec - drop)
    n = len(row)
    target = [v * scale - shape[i + start] for i, v in enumerate(row)]
    slope = row[-1] - row[0]
    best = None
    for a in range(
        max(0, ((slope - 2) << prec) // (n - 1)),
        min(1 << prec, ((slope + 2) << prec) // (n - 1) + 2),
    ):
        values = [v - product(a, i + start, drop) for i, v in enumerate(target)]
        tmp = sorted(values)
        left = 0
        for right, b in enumerate(tmp):
            while b - tmp[left] >= scale:
                left += 1
            rank = (
                max(1, (tmp[-1] - b + scale - 1) // scale, (b - tmp[0]) // scale),
                n - 1 - right + left,
                a.bit_count(),
                b.bit_count(),
            )
            if best is None or rank < best[0]:
                best = rank, a, b, values
    rank, a, b, values = best
    return rank[1], a, b, [(v - b + scale - 1) // scale for v in values], lo


def adaptive(g, m, r, vals, bits, prec, drop, cut, shape):
    """Split high-error blocks and reuse a common low multiplier across both halves."""
    from itertools import chain

    size = 1 << bits
    n = 1 << len(m)
    q = prec - drop
    width = len(m) + q
    curve = [
        round(shape * 4 * i * (size - 1 - i) / (size - 1) ** 2) for i in range(size)
    ]
    rows = []
    sels = []
    for lo in range(0, 3 * n, size):
        addr = g.AND_n([x ^ (1 - (lo >> j & 1)) for j, x in enumerate(m) if j >= bits])
        sel = g.AND(r[lo // n], addr)
        row = vals[lo : lo + size]
        v = fit(row, 0, prec, drop, curve, lo)
        if v[0] > cut:
            half = size // 2
            parts = [
                fit(row[i : i + half], i, prec, drop, curve, lo + i) for i in (0, half)
            ]
            if sum(t[0] for t in parts) + cut < v[0]:
                rows.extend(parts)
                sels.extend([g.AND(sel, m[bits - 1] ^ 1), g.AND(sel, m[bits - 1])])
                continue
        rows.append(v)
        sels.append(sel)
    err = list(chain.from_iterable(t[3] for t in rows))
    if max(map(abs, err)) > 1:
        raise ValueError(
            "fit needs multi-bit correction, choose smaller blocks or higher precision"
        )
    minus = -1 in err
    coeff = [
        (a << width) | ((b - (minus << q)) & ((1 << width) - 1))
        for _, a, b, _, _ in rows
    ]
    bp = shared(g, [], sels, coeff, width + prec)
    cols = [[v] for v in bp[:width]]
    for k in (1, -1):
        terms = []
        for (_, _, _, fix, lo), sel in zip(rows, sels):
            hits = []
            for i, v in enumerate(fix):
                if v == k:
                    hits.append(
                        g.AND_n(
                            [
                                x ^ (1 - ((lo + i) >> j & 1))
                                for j, x in enumerate(m[:bits])
                            ]
                        )
                    )
            if hits:
                terms.append(g.AND(sel, g.OR_n(hits)))
        if terms:
            cols[q].append(g.OR_n(terms) ^ (k < 0))
    if shape:
        y = table(g, m[:bits], curve, shape.bit_length())
        for col, v in zip(cols, y):
            col.append(v)
    for i, x in enumerate(m[:bits]):
        for j, a in enumerate(bp[width:]):
            if i + j >= drop:
                cols[i + j - drop].append(g.AND(x, a))
    print("rows", len(rows), "fix", sum(map(abs, err)), end=" ")
    return sum_bits(g, cols, True)[q:]


def root(g, f, inv, mode, shift, M):
    m, e, s = g.inputs[:M], g.inputs[M:15], g.inputs[15]
    eo, r, live, nan = quotient(g, e, g.OR_n(m), g.AND_n(m), inv, mode == "light")
    n = 1 << M
    bias = (1 << (14 - M)) - 1
    vals = [(f(bias * n + i) - bias * n) ^ (-1 if inv else 0) for i in range(3 * n)]
    bits, prec, drop, cut, shape = map(int, str(shift))
    y = adaptive(g, m, r, vals, bits, prec, drop, cut, shape)
    mo = [g.AND(live, v ^ inv) for v in y]
    mo[-1] = g.OR(mo[-1], nan)
    return mo + eo + [g.AND(nan ^ 1, s)]


def build(bench, mode, shift, output):
    f = importlib.import_module(bench).f
    g = AIG(16)
    inv = bench.endswith(("8", "9"))
    if bench.endswith(("7", "9")):
        y = root(g, f, inv, mode, shift, 7 if int(bench[2:]) < 230 else 10)
    else:
        y = cube(g, f, inv, mode, shift)
    n, d = g.write(output, y)
    print(bench, mode, shift, n, d, flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "bench", choices=["ex216", "ex217", "ex218", "ex219", "ex237", "ex239"]
    )
    ap.add_argument("output", type=Path)
    ap.add_argument(
        "--mode", choices=["gray", "lean", "hybrid", "light"], required=True
    )
    ap.add_argument("--shift", type=int, required=True)
    args = ap.parse_args()
    cube_case = args.bench in ("ex216", "ex218")
    if cube_case != (args.mode in ("lean", "gray")):
        ap.error("gray and lean are for cubes, hybrid and light are for roots")
    if not cube_case:
        if len(str(args.shift)) != 5 or args.shift < 0:
            ap.error("root parameters need five digits")
        bits, prec, drop, cut, shape = map(int, str(args.shift))
        if not (3 <= bits <= 7 and drop < prec and shape < 1 << (prec - drop)):
            ap.error("invalid block width, product precision or curvature")
    build(**vars(args))
