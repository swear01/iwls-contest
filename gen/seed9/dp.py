#!/usr/bin/env python3
"""Generate ex250 (gap/window) and ex252 (heap) rounded E4M3 dot products.

The gap path factors each nonzero FP4 product into 4, 6 or 9 times
a power of two, then computes fraction, sign and exponent corrections
from the relative exponents. The window path works in quarter units.

    python3 gen/seed9/dp.py gap out.aig --compact --fold --late
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


class Dot(AIG):
    def any(self, ts):
        vals = sorted(set(ts) - {0}, key=lambda x: (self.depth(x), x))
        while len(vals) > 1:
            v = self.OR(vals[0], vals[1])
            vals = vals[2:] + [v]
            vals.sort(key=self.depth)
        return vals[0] if vals else 0

    def all(self, ts):
        return self.any(t ^ 1 for t in ts) ^ 1

    def dec(self, bits):
        return [
            self.all(b ^ 1 ^ (i >> k & 1) for k, b in enumerate(bits))
            for i in range(1 << len(bits))
        ]

    def product(self, i, norm):
        """Nonzero magnitudes are 4, 6 or 9 times 2**(e-2)."""
        x = self.inputs
        a, b = x[i : i + 4], x[i + 8 : i + 12]
        u, v = self.dec(a[1:3]), self.dec(b[1:3])
        f, h = self.AND(u[0] ^ 1, a[0]), self.AND(v[0] ^ 1, b[0])
        m = {4: self.AND(f ^ 1, h ^ 1), 6: self.XOR(f, h), 9: self.AND(f, h)}
        zero = self.OR(self.AND(u[0], a[0] ^ 1), self.AND(v[0], b[0] ^ 1))
        u[0] = self.AND(u[0], a[0])
        v[0] = self.AND(v[0], b[0])
        terms = defaultdict(list)
        for idx, t in enumerate(u):
            for j, w in enumerate(v):
                terms[idx + j].append(self.AND(t, w))
        e = [self.any(terms[j]) for j in range(7)]
        if norm:
            e = [self.MUX(m[9], p, q) for p, q in zip([0] + e, e + [0])]
        return e, m, self.XOR(a[3], b[3]), zero

    def gap(self, norm=False, fold=False, late=False, compact=False):
        u, a, sp, pz = self.product(0, norm)
        v, b, sq, qz = self.product(4, norm)
        x = self.XOR(sp, sq)
        gaps = defaultdict(list)
        high = defaultdict(list)
        for i, p in enumerate(u):
            for j, q in enumerate(v):
                t = self.AND(p, q)
                gaps[i - j].append(t)
                high[max(i, j)].append(t)
        # Zero operand takes the far-gap path, preserving the nonzero
        # operand exactly. Two zeros suppress every gap and exponent.
        for i in range(len(u)):
            for z, t, d in [(qz, u[i], 8), (pz, v[i], -8)]:
                h = self.AND(z, t)
                high[i].append(h)
                gaps[d].append(h)
        high = {e: self.any(ts) for e, ts in high.items()}
        if compact:
            # Prefixes give the larger decoded exponent independently.
            # +/-8 denotes an absent operand.
            occupied = [self.OR(y, z) for y, z in zip(u, v)]
            high = {
                i: self.AND(t, self.any(occupied[i + 1 :]) ^ 1)
                for i, t in enumerate(occupied)
            }
            gaps[8] = [self.AND(qz, pz ^ 1)]
            gaps[-8] = [self.AND(pz, qz ^ 1)]
        if fold:
            swap = self.any(t for d, ts in gaps.items() if d < 0 for t in ts)
            a, b = (
                {i: self.MUX(swap, y[i], x0[i]) for i in a}
                for x0, y in [(a, b), (b, a)]
            )
            sp, sq = self.MUX(swap, sq, sp), self.MUX(swap, sp, sq)
            for d in list(gaps):
                if d < 0:
                    gaps[-d].extend(gaps.pop(d))
        gaps = {d: self.any(ts) for d, ts in gaps.items()}
        masks = defaultdict(lambda: defaultdict(set))
        terms = {}
        for i, f in a.items():
            for j, h in b.items():
                for s in range(2):
                    term = i, j, s
                    terms[term] = self.AND(self.AND(f, h), x ^ (1 - s))
                    for d in gaps:
                        p = (i << (norm and i != 9)) << max(d, 0)
                        q = (j << (norm and j != 9)) << max(-d, 0)
                        z = p - q if s else p + q
                        if z:
                            frac, delta = rounded(abs(z))
                            delta -= 2 + int(norm) + abs(d)
                            for k in range(3):
                                if frac >> k & 1:
                                    masks[k][d].add(term)
                            masks["exp", delta][d].add(term)
                            masks["sign", int(z < 0)][d].add(term)

        def combine(ts):
            if len(ts) > 9:
                return combine(terms.keys() - ts) ^ 1
            if compact and not late:
                # Merge adjacent cases with the same sign-independent mask.
                both = {(i, j) for i, j, s in ts if (i, j, 1 - s) in ts}
                return self.any(
                    [self.AND(a[i], b[j]) for i, j in sorted(both)]
                    + [terms[t] for t in sorted(ts) if t[:2] not in both]
                )
            if not late:
                return self.any(terms[t] for t in sorted(ts))
            # Group by sign after factoring full rows and columns.
            rows = []
            for s in range(2):
                pairs = {(i, j) for i, j, k in ts if k == s}
                if len(pairs) > 4:
                    pairs = {(i, j) for i in a for j in b} - pairs
                    inv = 1
                else:
                    inv = 0
                vals = []
                for i in a:
                    if all((i, j) in pairs for j in b):
                        vals.append(a[i])
                        pairs -= {(i, j) for j in b}
                for j in b:
                    if all((i, j) in pairs for i in a):
                        vals.append(b[j])
                        pairs -= {(i, j) for i in a}
                rows.append(
                    self.any(vals + [self.AND(a[i], b[j]) for i, j in sorted(pairs)])
                    ^ inv
                )
            return self.MUX(x, rows[1], rows[0])

        flags = {}
        for flag, by_d in masks.items():
            same = defaultdict(list)
            for d, ts in by_d.items():
                same[combine(ts)].append(gaps[d])
            flags[flag] = self.any(
                self.AND(self.any(ts), mask) for mask, ts in same.items()
            )

        out = [flags[k] for k in range(3)]
        for k in range(4):
            expr = []
            for key, hit in flags.items():
                if isinstance(key, tuple) and key[0] == "exp":
                    mask = self.any(
                        t for e, t in high.items() if (5 + e + key[1]) >> k & 1
                    )
                    expr.append(self.AND(mask, hit))
            out.append(self.any(expr))
        if compact:
            # Opposite signs need only a strict magnitude comparison.
            winners = []
            for d, t in gaps.items():
                for f, g, sign, k in [(a, b, sp, d), (b, a, sq, -d)]:
                    if k < -1:
                        continue
                    if k >= 2:
                        cmp = 1
                    elif k == 1:
                        cmp = 1 if norm else self.AND(f[4], g[9]) ^ 1
                    elif k == -1:
                        cmp = 0 if norm else self.AND(f[9], g[4])
                    else:
                        order = (4, 9, 6) if norm else (4, 6, 9)
                        cmp = self.OR(
                            self.AND(f[order[-1]], g[order[-1]] ^ 1),
                            self.AND(f[order[1]], g[order[0]]),
                        )
                    winners.append(self.all([sign, t, cmp]))
            out.append(self.any([self.AND(sp, sq)] + winners))
        else:
            out.append(
                self.any(
                    [
                        self.AND(sp, sq),
                        self.AND(sp, flags["sign", 0]),
                        self.AND(sq, flags["sign", 1]),
                    ]
                )
            )
        return out

    def heap(self, fast, compact):
        """Accumulate all 16 ANDs and round using threshold 31 as carry."""
        x = self.inputs
        cols = [[] for _ in range(7)]
        for i in range(0, 8, 2):
            for j in range(2):
                for k in range(2):
                    cols[j + k].append(self.AND(x[i + j], x[i + 8 + k]))
        bits = []
        for i, col in enumerate(cols[:6]):
            while len(col) > 1:
                col.sort(key=self.depth)
                a, b = col[:2]
                del col[:2]
                c = col.pop(0) if col and (not fast or len(col) != 1) else 0
                p = self.AND(a, b)
                q = self.AND(p ^ 1, self.OR(a, b))
                r = self.AND(c, q)
                col.append(self.AND(r ^ 1, self.OR(c, q)))
                cols[i + 1].append(self.OR(p, r))
            bits.append(col[0] if col else 0)
        # 31 rounds up to 32. In [32,36] only the lowest fraction
        # bit can be set, and only at 35 and 36.
        a, b, c, d, e, f = bits
        high = self.OR(f, self.all(bits[:5]))
        if compact:
            # A sixth bit excludes d, e, and values above 36. Low terms
            # producing bit1 or bit2 automatically vanish in this range.
            lo = self.OR(d, e) ^ 1
            small = self.AND(lo, f ^ 1)
            carry = self.AND(a, b)
            nxt = self.AND(c, carry)
            mid = self.AND(e, high ^ 1)
            tiny = self.AND(small, self.OR(c, b))
            one = self.all([small, b ^ 1, a])
            y0 = self.any(
                [
                    self.all([d, e ^ 1, a]),
                    self.all([e, b, a ^ 1]),
                    self.AND(f, self.OR(c, carry)),
                ]
            )
            y1 = self.any(
                [
                    self.all([lo, c, a]),
                    self.all([d, e ^ 1, b]),
                    self.AND(e, self.XOR(c, carry)),
                ]
            )
            y2 = self.any(
                [
                    self.all([lo, b, self.OR(c, a)]),
                    self.all([d, e ^ 1, c]),
                    self.AND(mid, self.OR(d, nxt)),
                ]
            )
            return [
                y0,
                y1,
                y2,
                self.any([one, self.AND(small, c), mid]),
                self.OR(tiny, high),
                self.OR(tiny, one),
                small ^ 1,
                0,
            ]
        mid = self.AND(e, high ^ 1)
        small = self.any([d, e, f]) ^ 1
        one = self.all([small, c ^ 1, b ^ 1, a])
        tiny = self.AND(small, self.OR(c, b))
        normal = self.AND(d, self.OR(e, f) ^ 1)
        carry = self.AND(a, b)
        lsb = self.any(
            [
                self.AND(normal, a),
                self.all([mid, b, a ^ 1]),
                self.AND(f, self.OR(c, carry)),
            ]
        )
        bit1 = self.any(
            [
                self.all([small, c, a]),
                self.AND(normal, b),
                self.AND(mid, self.XOR(c, carry)),
            ]
        )
        bit2 = self.any(
            [
                self.all([small, b, self.OR(c, a)]),
                self.AND(normal, c),
                self.AND(mid, self.OR(d, self.AND(c, carry))),
            ]
        )
        return [
            lsb,
            bit1,
            bit2,
            self.any([one, self.AND(small, c), mid]),
            self.OR(tiny, high),
            self.OR(tiny, one),
            small ^ 1,
            0,
        ]

    def window(self, fast, compact):
        """Shared carry/borrow propagation with speculative rounding windows."""

        def prod(base):
            e, m, s, _ = self.product(base, False)

            def at(i):
                return e[i] if 0 <= i < len(e) else 0

            # 4 and 6 share the leading one. 9 has two set bits three apart.
            return [
                self.any(
                    [
                        self.AND(at(i), m[9] ^ 1),
                        self.AND(at(i + 1), m[6]),
                        self.AND(self.OR(at(i - 1), at(i + 2)), m[9]),
                    ]
                )
                for i in range(8)
            ], s

        p, sp = prod(0)
        q, sq = prod(4)
        sub = self.XOR(sp, sq)
        neq = [self.XOR(a, b) for a, b in zip(p, q)]
        lt = gt = 0
        for a, b, t in zip(p, q, neq):
            lt = self.MUX(t, b, lt)
            gt = self.MUX(t, a, gt)
        sign = self.any([self.AND(sp, sq), self.AND(sp, gt), self.AND(sq, lt)])
        flip = self.AND(sub, lt ^ 1)
        mag = []
        add = lhs = rhs = 0
        for a, b, t in zip(p, q, neq):
            if fast:
                carry = self.MUX(sub, self.MUX(lt, rhs, lhs), add)
                lhs = self.MUX(t, b, lhs)
                rhs = self.MUX(t, a, rhs)
                add = self.MUX(t, add, a)
            else:
                carry = add
                add = self.MUX(self.XOR(t, sub), add, self.XOR(a, flip))
            mag.append(self.XOR(t, carry))
        mag.append(self.AND(add, sub ^ 1))
        if compact:
            # In each window precompute the carry into the exponent.
            # Only the chosen window needs the three rounding XORs.
            hot = [self.AND(y, self.any(mag[i + 1 :]) ^ 1) for i, y in enumerate(mag)]
            slot = [
                self.any(self.AND(hot[i], mag[i - j]) for i in range(j, 9))
                for j in (3, 2, 1)
            ]
            rnd = self.any(
                self.all(
                    [hot[i], mag[i - 4], self.OR(mag[i - 3], self.any(mag[: i - 4]))]
                )
                for i in range(4, 9)
            )
            bits = []
            for v in slot:
                bits.append(self.XOR(v, rnd))
                rnd = self.AND(v, rnd)
            for j in range(4):
                shifted = []
                for i, t in enumerate(hot):
                    same = (i + 5) >> j & 1
                    up = (i + 6) >> j & 1
                    ov = self.all(mag[i - 4 : i]) if i >= 4 else 0
                    shifted.append(self.AND(t, self.MUX(ov, up, same)))
                bits.append(self.any(shifted))
            return bits + [sign]
        out = [[] for _ in range(7)]
        for i, y in enumerate(mag):
            top = self.AND(y, self.any(mag[i + 1 :]) ^ 1)
            carry = (
                self.AND(mag[i - 4], self.OR(mag[i - 3], self.any(mag[: i - 4])))
                if i >= 4
                else 0
            )
            for j in range(3):
                q = mag[i - 3 + j] if i + j >= 3 else 0
                out[j].append(self.AND(top, self.XOR(q, carry)))
                carry = self.AND(q, carry)
            for j in range(4):
                same = ((i + 5) >> j) & 1
                up = ((i + 6) >> j) & 1
                out[j + 3].append(self.AND(top, self.MUX(carry, up, same)))
        return [self.any(ts) for ts in out] + [sign]


def rounded(z):
    top = z.bit_length() - 1
    q, r = divmod(z << 3, 1 << top)
    q += r * 2 > 1 << top or (r * 2 == 1 << top and q & 1)
    return q & 7, top + (q == 16)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=["gap", "heap", "window"])
    ap.add_argument("out")
    ap.add_argument(
        "--norm", action="store_true", help="gap: normalize 9 with one exponent carry"
    )
    ap.add_argument(
        "--late",
        action="store_true",
        help="gap: select by sign after coefficient masks",
    )
    ap.add_argument(
        "--fold",
        action="store_true",
        help="gap: swap products before coefficient decode",
    )
    ap.add_argument(
        "--fast",
        action="store_true",
        help="window: parallel carries, heap: extra half adders",
    )
    ap.add_argument(
        "--compact",
        action="store_true",
        help="use factored sign, exponent or fraction logic",
    )
    args = ap.parse_args()
    if (args.mode == "gap" and args.fast) or (
        args.mode != "gap" and (args.fold or args.late or args.norm)
    ):
        ap.error("option does not apply to this architecture")
    g = Dot(16)
    y = (
        g.gap(args.norm, args.fold, args.late, args.compact)
        if args.mode == "gap"
        else getattr(g, args.mode)(args.fast, args.compact)
    )
    print(g.write(args.out, y), [g.depth(i) for i in y])
