#!/usr/bin/env python3
"""Generate E4M3 remainders and E5M2 quotients for the ninth seed round.

Example: python gen/seed9/hyp.py arc/pair-short-8 result.aig

ex243 uses orbit for exact residues, bands for magnitude classes, ridge for
both, matrix for direct expansion, or arc to expand only late phases. Choose
pair for signed two-bit differences, short for mod-4 and parity shortcuts,
mod to combine mod-3/6 phase terms. Arc takes a final depth threshold.
ex247 takes hinge/base or pivot/base for digit carries and span/base or
slice/base for separately rounded boundary diagonals.
"""

import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


class Gates(AIG):
    def all(self, *vs):
        if 0 in vs:
            return 0
        q = list(dict.fromkeys(v for v in vs if v != 1))
        while len(q) > 1:
            q.sort(key=self.depth)
            q.append(self.AND(q.pop(0), q.pop(0)))
        return q[0] if q else 1

    def any(self, *vs):
        return self.all(*(v ^ 1 for v in vs)) ^ 1

    def eq(self, vs, k):
        return self.all(*(v ^ 1 ^ ((k >> j) & 1) for j, v in enumerate(vs)))

    def decode(self, vs):
        return [self.eq(vs, k) for k in range(1 << len(vs))]


def remainder(family, flags):
    g = Gates(16)
    both, either = g.all, g.any
    x = g.inputs
    a, b = x[:7], x[8:15]
    ea, eb = a[3:], b[3:]
    fa, fb = g.decode(a[:3]), g.decode(b[:3])
    A, B = g.decode(ea), g.decode(eb)
    nan = either(both(*a), both(*b), both(B[0], fb[0]))
    smaller = either(
        *(
            both(
                p ^ 1, q, *(either(u ^ 1, v) for u, v in zip(ea[i + 1 :], eb[i + 1 :]))
            )
            for i, (p, q) in enumerate(zip(ea, eb))
        )
    )
    outs = [[nan, both(smaller, v)] for v in a]

    def subset(mask):
        # Use the smaller cover for three-bit selections.
        if len(mask) > 4:
            return subset([i for i in range(8) if i not in mask]) ^ 1
        for i, v in enumerate(a[:3]):
            if mask == [t for t in range(8) if t >> i & 1]:
                return v
        return either(*(fa[k] for k in mask))

    # Subnormal divisors have the same unit scale and never need normalization.
    for m in range(2, 8):
        rows = defaultdict(list)
        for e, sel in enumerate(A):
            rows[
                tuple((((8 + k) << (e - 1)) if e else k) % m for k in range(8))
            ].append(sel)
        for rs, mask in rows.items():
            for j in range(3):
                f = subset([k for k, r in enumerate(rs) if r >> j & 1])
                outs[j].append(both(B[0], fb[m], either(*mask), f))

    # Build the non-negative differences with the validity condition folded in.
    D = [either(*(both(A[t + d], B[t]) for t in range(1, 16 - d))) for d in range(15)]
    if "pair" in flags:

        def diff(u, v):
            return {
                d: either(
                    *(
                        both(p, q)
                        for i, p in enumerate(g.decode(u))
                        for j, q in enumerate(g.decode(v))
                        if i - j == d
                    )
                )
                for d in range(-3, 4)
            }

        lo, hi = diff(ea[:2], eb[:2]), diff(ea[2:], eb[2:])
        D = [
            either(
                *(
                    both(p, q)
                    for i, p in lo.items()
                    for j, q in hi.items()
                    if i + 4 * j == d
                )
            )
            for d in range(15)
        ]
    # A valid difference modulo 4 uses only the low two bits.
    q4 = [
        either(
            *(
                both(p, q)
                for i, p in enumerate(g.decode(ea[:2]))
                for j, q in enumerate(g.decode(eb[:2]))
                if (i - j) % 4 == d
            )
        )
        for d in range(4)
    ]
    # Convert residues to output codes by scale. Each exponent selects at most
    # four exponent corrections and three subnormal boundaries.
    codes = []
    for r in range(15):
        vals = [0]
        for t in range(1, 16):
            v = r << (t - 1)
            shift = max(v.bit_length() - 4, 0)
            vals.append((shift << 3) + (v >> shift))
        codes.append(
            [
                either(*(B[t] for t, v in enumerate(vals) if v >> j & 1))
                for j in range(7)
            ]
        )

    def column(rs, col):
        terms = defaultdict(list)
        for k, r in enumerate(rs):
            terms[codes[r][col]].append(k)
        return either(*(both(subset(ids), lit) for lit, ids in terms.items() if lit))

    parts = defaultdict(list)
    for m in range(8, 16):
        rows = defaultdict(list)
        for d, sel in enumerate(D):
            rows[tuple(((8 + k) << d) % m for k in range(8))].append(sel)
        for rs, mask in rows.items():
            phase = either(*mask)
            if "short" in flags and (m == 15 or (m in (10, 12) and D[0] not in mask)):
                if m == 15:
                    phase = both(q4[D.index(mask[0])], smaller ^ 1)
                elif m == 10:
                    phase = both(q4[D.index(mask[0]) % 4], smaller ^ 1, D[0] ^ 1)
                elif m == 12 and D.index(mask[0]) >= 2:
                    phase = both(
                        g.XOR(ea[0], eb[0]) ^ (D.index(mask[0]) % 2 ^ 1),
                        smaller ^ 1,
                        D[0] ^ 1,
                        D[1] ^ 1,
                    )
            if "mod" in flags and m in (9, 14):
                period = 6 if m == 9 else 3
                d = D.index(mask[0])
                if m == 9 or d:
                    phase = either(
                        *(
                            both(p, q)
                            for i, p in lo.items()
                            for j, q in hi.items()
                            if (i + 4 * j - d) % period == 0
                            and i + 4 * j >= int(m == 14)
                        )
                    )
            if family == "ridge":
                for k, r in enumerate(rs):
                    if r:
                        parts[r].append(both(fa[k], fb[m - 8], phase))
                for c in (1, 2, 4, 8):
                    match = subset([k for k, r in enumerate(rs) if c <= r < 2 * c])
                    parts[16 + c].append(both(phase, fb[m - 8], match))
            elif family == "orbit":
                for k, r in enumerate(rs):
                    if r:
                        parts[r].append(both(fa[k], fb[m - 8], phase))
            elif family in ("bands", "matrix", "arc"):
                for j in range(7 if family == "matrix" else 3):
                    expr = column(rs, j)
                    outs[j].append(both(phase, fb[m - 8], expr))
                if family == "arc" and g.depth(phase) >= int(flags[-1]):
                    for j in range(3, 7):
                        outs[j].append(both(phase, fb[m - 8], column(rs, j)))
                elif family in ("arc", "bands"):
                    for c in (1, 2, 4, 8):
                        match = subset([k for k, r in enumerate(rs) if c <= r < 2 * c])
                        parts[c].append(both(phase, fb[m - 8], match))
            else:
                raise ValueError(family)
    if family in ("ridge", "orbit"):
        for r, lst in parts.items():
            if r >= 16:
                continue
            for j in range(3):
                outs[j].append(both(either(*lst), codes[r][j]))
    for c in (1, 2, 4, 8):
        scale = either(*(v for r in range(c, 2 * c) for v in parts[r]))
        if family == "ridge":
            scale = either(*parts[16 + c])
        for j in range(3, 7):
            outs[j].append(both(scale, codes[c][j]))
    return g, [either(*row) for row in outs] + [both(x[7], nan ^ 1)]


def quotient(family, flags):
    g = Gates(16)
    both, either = g.all, g.any
    x = g.inputs
    a, b = x[:7], x[8:15]
    ea, eb = a[2:], b[2:]

    def decode(v):
        z = g.eq(v[2:], 0)
        q = g.decode(v[:2])
        return (
            both(z, q[0]),
            both(z, q[1]),
            [
                either(q[0], both(z, v[1] ^ 1), both(z, q[2])),
                both(q[1], z ^ 1),
                either(both(z, q[3]), both(q[2], z ^ 1)),
                both(q[3], z ^ 1),
            ],
        )

    za, ua, ma = decode(a)
    zb, ub, mb = decode(b)
    nan = either(both(*a), both(*b), both(za, zb))
    sign = both(g.XOR(x[7], x[15]), nan ^ 1)
    # k = 1 + (mantissa A < mantissa B) + (A=1) - (B=1)
    less = either(*(both(v, either(*mb[i + 1 :])) for i, v in enumerate(ma[:-1])))
    k = [
        both(ub, ua ^ 1),
        either(both(less ^ 1, ua ^ 1, ub ^ 1), both(ua, ub)),
        either(both(less, ua ^ 1), both(ua, ub ^ 1, mb[0])),
        both(ua, mb[0] ^ 1),
    ]

    # Bidirectional differences of low and high digits.
    def diffs(u, v):
        out = defaultdict(list)
        for i, p in enumerate(g.decode(u)):
            for j, q in enumerate(g.decode(v)):
                out[i - j].append(both(p, q))
        return {d: either(*terms) for d, terms in out.items()}

    lo, hi = diffs(ea[:2], eb[:2]), diffs(ea[2:], eb[2:])
    if family in ("span", "slice"):
        # A raw subnormal mantissa m at e=0 acts like 2m at e=0.
        # Thus the exponent offset is constant on each 7x7 pair. Fold
        # underflow and saturation into the few exceptional diagonals.
        def raw(z):
            fs = g.decode(z[:2])
            small = g.eq(z[2:], 0)
            return [both(v, small ^ (i >= 4)) for i, v in enumerate(fs + fs)]

        aa, bb = raw(a), raw(b)

        def pair(fn):
            def value(i, j):
                u, v = i << (i < 4), j << (j < 4)
                return fn(u, v)

            return either(
                *(
                    both(aa[i], either(*(bb[j] for j in range(1, 8) if value(i, j))))
                    for i in range(1, 8)
                )
            )

        def delta(fn):
            groups = defaultdict(list)
            for i, p in lo.items():
                groups[tuple(j for j in hi if fn(i + 4 * j))].append(p)
            return either(
                *(
                    both(either(*s), either(*(hi[t] for t in row)))
                    for row, s in groups.items()
                    if row
                )
            )

        def shift(u, v):
            return 0 if u >= 2 * v else 1 if u >= v else 2 if 2 * u >= v else 3

        def val(u, v, d):
            t = shift(u, v)
            e = 16 + d - t
            return min(
                126,
                4 * max(e, 0)
                + (
                    round(u * 2 ** (t + 1 + min(e - 1, 0)) / v) & 3
                    if e > 0
                    else round(u * 2 ** (t + e) / v)
                ),
            )

        def fraction(d, j):
            return pair(lambda u, v: val(u, v, d) >> j & 1)

        k = [pair(lambda u, v, t=t: shift(u, v) == t) for t in range(4)]
        result = [[nan] if j == 0 else [nan, zb] for j in range(7)]
        for j in range(2, 7):
            for t, s in enumerate(k):
                result[j].append(
                    both(
                        s,
                        delta(
                            lambda d, t=t, j=j: (
                                max(0, min(31, 16 + d - t)) >> (j - 2) & 1
                            )
                        ),
                    )
                )
        for d in range(-17, -12):
            r = delta(lambda q, d=d: q == d)
            for j in range(2):
                result[j].append(both(r, fraction(d, j)))
            result[2].append(
                both(
                    r,
                    pair(
                        lambda u, v, d=d: (
                            val(u, v, d) == 4 and 16 + d - shift(u, v) == 0
                        )
                    ),
                )
            )
        for j in range(2):
            if family == "span":
                for d in (15, 16, 17):
                    result[j].append(
                        both(
                            delta(lambda q, d=d: q == d),
                            fraction(d, j),
                        )
                    )
                result[j].append(
                    both(
                        delta(lambda q: -12 <= q <= 14),
                        fraction(0, j),
                    )
                )
            else:
                for t, s in enumerate(k):
                    result[j].append(
                        both(
                            s,
                            delta(lambda q, t=t: -12 <= q <= 14 + t),
                            fraction(0, j),
                        )
                    )
                    result[j].append(
                        both(
                            s,
                            delta(lambda q, t=t: q == 15 + t),
                            fraction(15 + t, j),
                        )
                    )
                    if j:
                        result[j].append(both(s, delta(lambda q, t=t: q >= 16 + t)))
        if family == "span":
            result[1].append(delta(lambda q: q > 17))
        return g, [either(*v) for v in result] + [sign]

    def low(fn):
        return either(
            *(
                both(s, either(*(q for d, q in lo.items() if fn(d - i))))
                for i, s in enumerate(k)
            )
        )

    lsb = [low(lambda d, j=j: d >> j & 1) for j in (0, 1)]
    carry = [low(lambda d, j=j: d // 4 == -j) for j in (0, 1, 2)]

    def high(fn):
        return either(
            *(
                both(s, either(*(q for d, q in hi.items() if fn(d - i))))
                for i, s in enumerate(carry)
            )
        )

    sat = either(nan, zb, both(za ^ 1, high(lambda h: h >= 4)))
    exp = [high(lambda h, j=j: -4 <= h < 4 and (h + 4) >> j & 1) for j in range(3)]
    normal = high(lambda h: -4 <= h < 4)
    edge = high(lambda h: h == -4)
    if family == "hinge":
        valid = both(normal, za ^ 1)
        exp = [both(valid, v) for v in lsb] + [both(za ^ 1, v) for v in exp]

        def at(d):
            return either(
                *(
                    both(
                        c,
                        either(
                            *(
                                both(u, v)
                                for i, u in lo.items()
                                for j, v in hi.items()
                                if i + 4 * j - t == d
                            )
                        ),
                    )
                    for t, c in enumerate(k)
                )
            )

        tiny = [at(i) for i in (-18, -17, -16)]
    else:
        valid = both(normal, za ^ 1)
        exp = [both(valid, v) for v in lsb] + [both(za ^ 1, v) for v in exp]
        tiny = [
            both(high(lambda h: h == -5), lsb[1], lsb[0] ^ 1),
            both(high(lambda h: h == -5), *lsb),
            both(edge, lsb[1] ^ 1, lsb[0] ^ 1),
        ]

    # The three lowest exponent bins use round-to-nearest-even on an integer.
    def bit(i, t, e, j):
        v = round((4 + i) * 2 ** (1 + e + (i < t)) / (4 + t))
        return v >> j & 1

    frac = [[], [], []]
    for e in (-2, -1, 0, 1):
        mask = both(za ^ 1, tiny[e + 2]) if e < 1 else both(valid, tiny[2] ^ 1)
        for j in range(3 if e == 0 else 2):
            sel = either(
                *(
                    both(p, either(*(q for t, q in enumerate(mb) if bit(i, t, e, j))))
                    for i, p in enumerate(ma)
                )
            )
            frac[j].append(both(mask, sel))
    exp[0] = either(exp[0], *frac[2])
    rest = [either(sat, v) for v in [either(*frac[1])] + exp]
    return g, [either(nan, both(either(*frac[0]), sat ^ 1, both(*rest) ^ 1))] + rest + [
        sign
    ]


def build(knob):
    family, params = knob.split("/")
    if "mod" in params and "pair" not in params:
        raise ValueError("mod requires pair")
    if family in ("hinge", "pivot", "span", "slice"):
        return quotient(family, params.split("-"))
    return remainder(family, params.split("-"))


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("knob")
    ap.add_argument("output")
    args = ap.parse_args()
    graph, outputs = build(args.knob)
    print(graph.write(args.output, outputs), [graph.depth(v) for v in outputs])
