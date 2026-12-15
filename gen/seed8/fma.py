#!/usr/bin/env python3
"""Generate ex254 by relative exponent alignment on exact normalized FP4 products.

    python3 gen/seed8/fma.py out.aig --mode sum --fast --late

Every nonzero product is 8, 9 or 12 times a power of two. For each
exponent gap the result depends only on this coefficient, C's low
three bits and the relative sign. Shift the exponent independently.
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from ex254 import magnitude


def relative(d, mp, cm, sub, anchor):
    """Compute (fraction, exponent source, offset, sign source) exactly."""
    # At |d| >= 6 even subtraction at a power of two cannot change
    # the rounded result. Use +/-6 as representatives of the two tails.
    p = mp << max(0, -d)
    c = (cm + 8) << max(0, d)
    z = p - c if sub else p + c
    if z == 0:
        return 0, None, 0, None
    shift = abs(z).bit_length() - 4
    if shift < 0:
        # Exact cancellation residue. The smallest nonzero one is still normal.
        return (abs(z) << -shift) % 8, int(d > 0), shift - abs(d), int(z < 0)
    q, r = divmod(abs(z), 1 << shift)
    q += 2 * r > 1 << shift or (2 * r == 1 << shift and q & 1)
    base = int(d > 0)
    if abs(d) <= anchor:
        base = 0
    return (
        q % 8,
        base,
        shift + q // 8 - 1 - (max(0, d) if base else max(0, -d)),
        int(z < 0),
    )


def build(mode="split", anchor=0, early=False, fast=False, late=False, saturate=False):
    g = AIG(16)
    x = g.inputs
    mul = g.AND

    def union(seq):
        q = sorted(set(seq) - {0}, key=lambda a: (g.depth(a), a))
        while len(q) > 1:
            v = g.OR(q[0], q[1])
            q = q[2:] + [v]
            q.sort(key=g.depth)
        return q[0] if q else 0

    def dec(bits):
        return [
            g.AND_n([b ^ 1 ^ ((i >> k) & 1) for k, b in enumerate(bits)])
            for i in range(1 << len(bits))
        ]

    a, b = dec(x[:3]), dec(x[4:7])
    ce = dec(x[11:15])
    cm = dec(x[8:11])
    sp, sc = g.XOR(x[3], x[7]), x[15]
    sub = g.XOR(sp, sc)
    # 'joint' decodes exact products, 'split' shares their exponents.
    pairs = defaultdict(list)
    for i in range(1, 8):
        for j in range(1, 8):
            p = magnitude(i, 1) * magnitude(j, 1)
            e = p.bit_length() + 4
            pairs[e, (p * 128) >> (e - 1)].append(mul(a[i], b[j]))
    pe = {
        e: union(t for (u, m), ts in pairs.items() if u == e for t in ts)
        for e in range(5, 13)
    }
    pzero = g.OR(a[0], b[0])
    # A fraction bit contributes a factor 1.5 only for normal FP4.
    af = mul(x[0], g.OR(x[1], x[2]))
    bf = mul(x[4], g.OR(x[5], x[6]))
    pm = {8: mul(af ^ 1, bf ^ 1), 9: mul(af, bf), 12: g.XOR(af, bf)}
    # 'sum' decodes EC - (5+EA+EB) before the 1.5*1.5 carry,
    # 'carry' adjusts the product exponent before gap selection.
    se = defaultdict(list)
    for i, u in enumerate(dec(x[1:3])):
        for j, v in enumerate(dec(x[5:7])):
            # Absorb a zero multiplicand in the one-hot product decode.
            if saturate:
                u, v = (u if i else a[1]), (v if j else b[1])
            se[5 + i + j].append(mul(u, v))
    se = {e: union(ts) for e, ts in se.items()}
    if mode in ("sum", "carry"):
        pe = {e: g.MUX(pm[9], se.get(e - 1, 0), se.get(e, 0)) for e in pe}
    special = mul(ce[15], mul(x[9], x[10]))
    nan = mul(special, x[8])
    skip = g.OR(pzero, mul(special, g.OR(sub ^ 1, x[8])))
    alive = skip ^ 1
    if early or (mode in ("sum", "carry") and not fast):
        ce = [mul(t, alive if early else pzero ^ 1) for t in ce]
    selectors = {}
    parts = {}
    for d in range(-6, 7):

        def cexp(e, d=d):
            if d == -6:
                return union(ce[: max(0, e - 5)])
            if d == 6:
                return union(ce[e + 6 :])
            return ce[e + d] if 0 <= e + d < 16 else 0

        gap = union(mul(pe[e], cexp(e)) for e in pe)
        for m, coefficient in pm.items():
            if mode in ("split", "carry"):
                sel = mul(gap, coefficient)
            elif mode == "sum":
                off = int(m == 9)
                gap = union(mul(se[e], cexp(e + off)) for e in se)
                sel = mul(gap, coefficient)
            else:
                sel = union(
                    mul(union(ts), cexp(e)) for (e, v), ts in pairs.items() if v == m
                )
            if sel:
                selectors[d, m] = sel
                parts[sel] = gap, coefficient

    # For PE=5, C subnormal is in the d=-5 bucket. C>4 rounds
    # 128-C down to 120, and C<=4 stays at 128 (including the tie).
    groups = defaultdict(lambda: defaultdict(list))
    for (d, m), sel in selectors.items():
        for s in range(2):
            for c in range(8):
                frac, src, delta, neg = relative(d, m, c, s, anchor)

                flags = [j for j in range(3) if frac >> j & 1]
                if src is not None:
                    flags += [(src, delta), ("sign", neg)]
                for f in flags:
                    groups[f][sel, d == -5 and m == 8].append(c + 8 * s)

    def masks(vs):
        return g.MUX(
            sub,
            union(cm[i - 8] for i in vs if i >= 8),
            union(cm[i] for i in vs if i < 8),
        )

    flags = {}
    for f, rules in groups.items():
        bymask = defaultdict(list)
        late_terms = defaultdict(list)
        for (sel, is_sub), vs in rules.items():
            mask = masks(vs)
            if is_sub:
                mask = g.MUX(
                    ce[0],
                    masks([i for i in range(16) if (8 if 8 <= i <= 12 else i) in vs]),
                    mask,
                )
            if late:
                gap, coeff = parts[sel]
                late_terms[gap].append(mul(coeff, mask))
            else:
                bymask[mask].append(sel)
        if late:
            # Combine the coefficient with the rounding mask while gap
            # decoding is underway, then merge equal cofactors.
            for gap, terms in late_terms.items():
                bymask[union(terms)].append(gap)
        flags[f] = union(mul(mask, union(sels)) for mask, sels in bymask.items())
    out = [flags[i] for i in range(3)]
    for i in range(4):
        bits = []
        for (src, delta), hit in [
            (k, v) for k, v in flags.items() if isinstance(k, tuple) and k[0] != "sign"
        ]:
            es = enumerate(ce) if src else pe.items()
            bits.append(mul(hit, union(u for e, u in es if (e + delta) >> i & 1)))
        out.append(union(bits))
    if saturate:
        # Saturation and NaN force bits 1..6, so only bit 0 requires
        # the ordinary output multiplexer.
        out = [
            g.MUX(alive, y, x[8]) if i == 0 else g.OR(y, mul(skip, x[8 + i]))
            for i, y in enumerate(out)
        ]
    elif early:
        out = [g.OR(y, mul(skip, x[8 + i])) for i, y in enumerate(out)]
    else:
        out = [g.MUX(alive, y, x[8 + i]) for i, y in enumerate(out)]
    sign = g.OR(mul(sp, flags["sign", 0]), mul(sc, flags["sign", 1]))
    bypass_sign = mul(sc, g.OR(g.AND(dec(x[11:15])[0], cm[0]) ^ 1, sp))
    if early:
        out.append(g.OR(mul(mul(skip, nan ^ 1), bypass_sign), sign))
    else:
        out.append(mul(nan ^ 1, g.MUX(skip, bypass_sign, sign)))
    if fast:
        by_gap = {
            d: union(sel for (e, m), sel in selectors.items() if e == d)
            for d in range(-6, 7)
        }
        sign0 = union(
            mul(
                sel,
                union(
                    mul(u, sp if m > 8 + c else sc if m < 8 + c else mul(sp, sc))
                    for c, u in enumerate(cm)
                ),
            )
            for (d, m), sel in selectors.items()
            if d == 0
        )
        sign = union(
            [sign0] + [mul(hit, sc if d > 0 else sp) for d, hit in by_gap.items() if d]
        )
        out[-1] = g.OR(mul(nan ^ 1, mul(skip, bypass_sign)), mul(alive, sign))
    return g, out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out")
    parser.add_argument(
        "--mode", choices=["split", "joint", "sum", "carry"], default="split"
    )
    parser.add_argument(
        "--anchor",
        type=int,
        choices=range(3),
        default=0,
        help="prefer product exponent for small positive gaps",
    )
    parser.add_argument(
        "--early", action="store_true", help="disable gap decode for bypasses"
    )
    parser.add_argument(
        "--fast", action="store_true", help="separate magnitude comparison for sign"
    )
    parser.add_argument(
        "--late", action="store_true", help="factor the gap signal out of masks"
    )
    parser.add_argument(
        "--saturate",
        action="store_true",
        help="absorb zero into exponent decode and preselect saturated bits",
    )
    args = parser.parse_args()
    if args.saturate and args.mode not in ("sum", "carry"):
        parser.error("--saturate needs sum or carry mode")
    if args.late and args.mode == "joint":
        parser.error("--late needs independent magnitude and exponent")
    g, out = build(
        args.mode, args.anchor, args.early, args.fast, args.late, args.saturate
    )
    print(g.write(args.out, out), [g.depth(y) for y in out])
