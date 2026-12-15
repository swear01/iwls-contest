"""Exact product decoders with shared rounded-output masks for signed dot products.

    python3 gen/seed10/dot.py direct fp4.aig --late --invert
    python3 gen/seed10/dot.py radix int.aig --project --width 4 --early

ex250 uses direct, delta, ordered, ternary or fprank.
ex251 uses radix or rank. The widths are radix values, not bit counts.
"""

import argparse
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def rounded(z):
    if not z:
        return 0
    top = abs(z).bit_length() - 1
    q, r = divmod(abs(z) << 3, 1 << top)
    q += r * 2 > 1 << top or (r * 2 == 1 << top and q & 1)
    return (top + 4) * 8 + q


class Dot(AIG):
    def union(self, ts):
        q = sorted(set(ts) - {0}, key=lambda t: (self.depth(t), t))
        while len(q) > 1:
            q = q[2:] + [self.OR(q[0], q[1])]
            q.sort(key=self.depth)
        return q[0] if q else 0

    def both(self, ts):
        return self.union(t ^ 1 for t in ts) ^ 1

    def dec(self, x):
        return [
            self.both(t ^ 1 ^ (i >> k & 1) for k, t in enumerate(x))
            for i in range(1 << len(x))
        ]

    def share(self, masks, budget=1):
        """Factor repeated pairs but limit arrival-time imbalance."""
        rows = {frozenset(ts): set(ts) for ts in masks}
        while True:
            candidates = Counter()
            for row in rows.values():
                for a, b in combinations(sorted(row), 2):
                    if abs(self.depth(a) - self.depth(b)) <= budget:
                        candidates[a, b] += 1
            if not candidates:
                break
            best = min(
                candidates,
                key=lambda ab: (-candidates[ab], max(map(self.depth, ab)), ab),
            )
            if candidates[best] < 2:
                break
            a, b = best
            for row in rows.values():
                if a in row and b in row:
                    row.difference_update(best)
                    row.add(self.OR(a, b))
        return {key: self.union(val) for key, val in rows.items()}

    def exact(self, i, fp):
        x = self.inputs
        a, b = self.dec(x[i : i + 3]), self.dec(x[i + 8 : i + 11])
        v = [0, 1, 2, 3, 4, 6, 8, 12] if fp else list(range(8))
        rows = defaultdict(list)
        for j in range(1, 8):
            for k in range(1, 8):
                rows[v[j] * v[k]].append(self.AND(a[j], b[k]))
        rows[0] = [self.OR(a[0], b[0])]
        return {k: self.union(vs) for k, vs in sorted(rows.items())}, self.XOR(
            x[i + 3], x[i + 11]
        )

    def rank(self, fp, budget, late, invert, early):
        p, sp = self.exact(0, fp)
        q, sq = self.exact(4, fp)
        sub = self.XOR(sp, sq)
        rows = {}
        for a, pa in p.items():
            for s in (0, 1):
                for k in range(8):
                    vs = frozenset(
                        qb
                        for b, qb in q.items()
                        if (
                            a < b
                            if k == 7
                            else (rounded(a + (-b if s else b)) >> k) & 1
                        )
                    )
                    inv = invert and len(vs) > len(q) // 2
                    rows[a, s, k] = (
                        frozenset(q.values()) - vs if inv else vs,
                        int(inv),
                    )
        decoded = self.share([ts for ts, inv in rows.values()], budget)
        out = []
        for k in range(8):
            if early and k == 7:
                votes = [self.AND(sp, sq)]
                for u, v, sign in [(p, q, sp), (q, p, sq)]:
                    for i, w in u.items():
                        votes.append(
                            self.AND(
                                self.AND(w, sign),
                                self.union(h for j, h in v.items() if j < i),
                            )
                        )
                out.append(self.union(votes))
                continue
            parts = defaultdict(list)
            for a, pa in p.items():
                sel = []
                for s in (0, 1):
                    ts, inv = rows[a, s, k]
                    m = decoded[ts] ^ inv
                    sel.append(m)
                    if not late and k != 7:
                        parts[m].append(self.AND(pa, sub ^ (1 - s)))
                if late or k == 7:
                    parts[self.MUX(sub, sel[1], sel[0])].append(pa)
            val = self.union(self.AND(self.union(ts), m) for m, ts in parts.items())
            if k == 7:
                eq = self.union(self.AND(pa, q[a]) for a, pa in p.items())
                val = self.OR(self.AND(sp, sq), self.AND(eq ^ 1, self.MUX(val, sq, sp)))
            out.append(val)
        return out

    def split(self, base):
        x = self.inputs
        l, r = x[base : base + 4], x[base + 8 : base + 12]
        a, b = self.dec(l[1:3]), self.dec(r[1:3])
        p, q = self.AND(l[0], a[0] ^ 1), self.AND(r[0], b[0] ^ 1)
        m = {4: self.AND(p ^ 1, q ^ 1), 9: self.AND(p, q)}
        m[6] = self.OR(m[4], m[9]) ^ 1
        z = self.OR(self.AND(l[0] ^ 1, a[0]), self.AND(r[0] ^ 1, b[0]))
        a[0] = self.AND(a[0], l[0])
        b[0] = self.AND(b[0], r[0])
        e = [
            self.union(
                self.AND(u, v)
                for i, u in enumerate(a)
                for j, v in enumerate(b)
                if i + j == k
            )
            for k in range(7)
        ]
        return m, e, self.XOR(l[3], r[3]), z

    def direct(self, kind, late, invert, budget):
        """Decode exponent bit cofactors directly at each signed gap."""
        a, p, sp, pz = self.split(0)
        b, q, sq, qz = self.split(4)
        sub = self.XOR(sp, sq)
        joint = defaultdict(dict)
        for i, u in enumerate(p):
            for j, v in enumerate(q):
                joint[i - j][max(i, j)] = self.AND(u, v)
            joint[8][i] = self.AND(u, qz)
            joint[-8][i] = self.AND(q[i], pz)
        gaps = {d: self.union(xs.values()) for d, xs in joint.items()}
        gaps[8] = self.AND(pz ^ 1, qz)
        gaps[-8] = self.AND(qz ^ 1, pz)
        original = (a, b, gaps)
        if kind == "ordered":
            # Compare exponent vectors while forming unsigned gaps.
            # Equal coefficients bypass the swap completely.
            swap = self.OR(
                gaps[-8],
                self.union(self.AND(t, self.union(p[:i])) for i, t in enumerate(q)),
            )
            gaps = {k: self.OR(gaps[k], gaps[-k]) for k in gaps if k >= 0}
        # A 4/6/9 product at exponent e has magnitude m*2**(e-2).
        # Round the relative integer before accounting for the common shift.
        coef = {
            (i, j, s): self.AND(self.AND(f, h), sub ^ (1 - s))
            for i, f in a.items()
            for j, h in b.items()
            for s in (0, 1)
        }
        if kind == "ordered":
            coef = {
                (i, j, s): self.MUX(swap, coef[j, i, s], t)
                for (i, j, s), t in coef.items()
            }
        rows = defaultdict(lambda: defaultdict(set))
        for d in gaps:
            for term in coef:
                i, j, s = term
                z = (i << max(d, 0)) + ((-j if s else j) << max(-d, 0))
                if not z:
                    continue
                y = rounded(z)
                delta = (y >> 3) - 7 - abs(d)
                for k in range(3):
                    if y >> k & 1:
                        rows[k][d].add(term)
                if kind == "direct":
                    for e in joint[d]:
                        for k in range(4):
                            if (e + 5 + delta) >> k & 1:
                                rows[k + 3][d, e].add(term)
                else:
                    rows[delta + 12][d].add(term)

        # Canonicalize polarity of coefficient masks, then share repeated
        # OR operations across all bits before combining exponent selectors.
        masks = {}
        for k, part in rows.items():
            for slot, ts in part.items():
                inv = invert and len(ts) > len(coef) // 2
                vs = frozenset(coef.keys() - ts if inv else ts)
                masks[k, slot] = vs, int(inv)
        if late:
            # A 3x3 matrix row is a constant, one column or its complement.
            def matrix(ts):
                if len(ts) > 4:
                    return matrix({(i, j) for i in a for j in b} - ts) ^ 1
                vals = []
                for i, u in a.items():
                    cols = {j for j in b if (i, j) in ts}
                    if len(cols) == 3:
                        vals.append(u)
                    elif len(cols) == 2:
                        vals.append(self.AND(u, b[next(iter(b.keys() - cols))] ^ 1))
                    elif cols:
                        vals.append(self.AND(u, b[next(iter(cols))]))
                return self.union(vals)

            def select(ts):
                lo, hi = [matrix({(i, j) for i, j, s in ts if s == z}) for z in (0, 1)]
                val = self.MUX(sub, hi, lo)
                if kind == "ordered":
                    lo, hi = [
                        matrix({(j, i) for i, j, s in ts if s == z}) for z in (0, 1)
                    ]
                    return self.MUX(swap, self.MUX(sub, hi, lo), val)
                return val
        else:
            shared = self.share(
                [frozenset(coef[t] for t in ts) for ts, _ in masks.values()], budget
            )

            def select(ts):
                return shared[frozenset(coef[t] for t in ts)]

        by_mask = defaultdict(lambda: defaultdict(set))
        for (k, slot), (ts, inv) in masks.items():
            bit = select(ts) ^ inv
            if isinstance(slot, tuple):
                d, e = slot
                by_mask[k][bit].add(joint[d][e])
            else:
                by_mask[k][bit].add(gaps[slot])
        groups = self.share(
            [vs for col in by_mask.values() for vs in col.values()], budget
        )
        flags = {
            k: self.union(
                self.AND(bit, groups[frozenset(ts)]) for bit, ts in col.items()
            )
            for k, col in by_mask.items()
        }
        out = [flags[k] for k in range(3)]
        if kind == "direct":
            out.extend(flags[k] for k in range(3, 7))
        else:
            occupied = [self.OR(u, v) for u, v in zip(p, q)]
            high = [
                self.AND(u, self.union(occupied[i + 1 :]) ^ 1)
                for i, u in enumerate(occupied)
            ]
            for k in range(4):
                out.append(
                    self.union(
                        self.AND(
                            hit,
                            self.union(
                                t
                                for e, t in enumerate(high)
                                if (e + 5 + y - 12) >> k & 1
                            ),
                        )
                        for y, hit in flags.items()
                        if y > 3
                    )
                )
        a, b, gaps = original
        signs = [self.AND(sp, sq)]
        for f, h, s, orient in [(a, b, sp, 1), (b, a, sq, -1)]:
            far = self.union(t for d, t in gaps.items() if d * orient >= 2)
            gt = self.OR(self.AND(f[9], h[9] ^ 1), self.AND(f[6], h[4]))
            signs.append(
                self.AND(
                    s,
                    self.union(
                        [
                            far,
                            self.AND(gt, gaps[0]),
                            self.AND(gaps[orient], self.AND(f[4], h[9]) ^ 1),
                            self.both([gaps[-orient], f[9], h[4]]),
                        ]
                    ),
                )
            )
        out.append(self.union(signs))
        return out

    def odd(self, base):
        x = self.inputs

        def scalar(i):
            u = self.dec(x[i : i + 3])
            m = self.AND(x[i], self.OR(x[i + 1], x[i + 2]))
            shift = [self.OR(u[j], u[k]) for j, k in [(1, 3), (2, 5), (4, 7)]] + [u[6]]
            return shift, m, u[0]

        a, fa, za = scalar(base)
        b, fb, zb = scalar(base + 8)
        m = {1: self.AND(fa ^ 1, fb ^ 1), 9: self.AND(fa, fb), 3: self.XOR(fa, fb)}
        exp = [
            self.union(
                self.AND(u, v)
                for i, u in enumerate(a)
                for j, v in enumerate(b)
                if i + j == k
            )
            for k in range(7)
        ]
        return m, exp, self.XOR(x[base + 3], x[base + 11]), self.OR(za, zb)

    def ternary(self, budget, late, invert):
        """Odd coefficient products and one-hot exponent convolution."""
        a, p, sp, pz = self.odd(0)
        b, q, sq, qz = self.odd(4)
        sub = self.XOR(sp, sq)
        gaps = {
            d: self.union(
                self.AND(t, h)
                for i, t in enumerate(p)
                for j, h in enumerate(q)
                if i - j == d
            )
            for d in range(-6, 7)
        }
        coef = {
            (i, j, s): self.AND(self.AND(f, h), sub ^ (1 - s))
            for i, f in a.items()
            for j, h in b.items()
            for s in (0, 1)
        }
        groups = defaultdict(lambda: defaultdict(set))
        for d, t in gaps.items():
            for term, c in coef.items():
                i, j, s = term
                m = i << max(0, d)
                n = j << max(0, -d)
                y = rounded(m - n if s else m + n)
                keys = [k for k in range(3) if y >> k & 1]
                if y:
                    keys.append((y >> 3) - max(0, -d) + 10)
                if m > n:
                    keys.append(3)
                elif m < n:
                    keys.append(4)
                for k in keys:
                    key, val = (t, c) if invert else (c, t)
                    groups[k][key].add(val)
        shared = self.share(
            [ts for row in groups.values() for ts in row.values()], budget
        )
        flags = {
            k: self.union(self.AND(t, shared[frozenset(ts)]) for t, ts in row.items())
            for k, row in groups.items()
        }
        sl = defaultdict(list)
        for k, t in flags.items():
            if k < 10:
                continue
            for i, h in enumerate(q):
                if 5 <= k - 10 + i <= 13:
                    sl[k - 10 + i].append(self.AND(h, t))
        out = [[flags[i]] for i in range(3)]
        for j in range(4):
            if late:
                out.append(
                    [
                        self.AND(
                            t,
                            self.union(
                                h for i, h in enumerate(q) if (k - 10 + i) >> j & 1
                            ),
                        )
                        for k, t in flags.items()
                        if k >= 10
                    ]
                )
            else:
                out.append([self.union(ts) for e, ts in sl.items() if e >> j & 1])
        for m, e, z in [(a, p, qz), (b, q, pz)]:
            out[0].append(self.both([z, m[9], self.union(e)]))
            out[2].append(self.both([z, m[3], self.union(e)]))
            for i, t in enumerate(e):
                for k, v in m.items():
                    y = rounded(k << i)
                    for j in range(4):
                        if y >> (3 + j) & 1:
                            out[j + 3].append(self.both([z, t, v]))
        out.append(
            [
                self.AND(sp, sq),
                self.AND(sp, flags[3]),
                self.AND(sq, flags[4]),
                self.both([qz, pz ^ 1, sp]),
                self.both([pz, qz ^ 1, sq]),
            ]
        )
        return [self.union(ts) for ts in out]

    def radix(self, width, budget, late, invert, project, offset, early):
        """Round (h1 +/- h2)*radix + (l1 +/- l2) without low carry propagation."""
        p, sp = self.exact(0, False)
        q, sq = self.exact(4, False)
        radix = width
        sub = self.XOR(sp, sq)

        def digit(x, hi):
            terms = defaultdict(list)

            def code(k):
                return (k + offset) // radix if hi else (k + offset) % radix - offset

            if not project:
                for k, t in x.items():
                    terms[code(k)].append(t)
            else:
                base = 0 if x is p else 4
                if early and not hi and radix == 4:
                    a, b = self.inputs[base : base + 2]
                    c, d = self.inputs[base + 8 : base + 10]
                    odd = self.AND(a, c)
                    diff = self.XOR(b, d)
                    even2 = self.OR(self.both([a, c ^ 1, d]), self.both([c, a ^ 1, b]))
                    return {
                        code(0): self.OR(odd, even2) ^ 1,
                        code(1): self.AND(odd, diff ^ 1),
                        code(2): even2,
                        code(3): self.AND(odd, diff),
                    }
                a, b = [self.dec(self.inputs[i : i + 3]) for i in (base, base + 8)]
                for i, t in enumerate(a):
                    by_code = defaultdict(list)
                    for j, v in enumerate(b):
                        by_code[code(i * j)].append(v)
                    for k, vs in by_code.items():
                        sel = (
                            self.union(set(b) - set(vs)) ^ 1
                            if len(vs) > 4
                            else self.union(vs)
                        )
                        terms[k].append(self.AND(t, sel))
            return {k: self.union(ts) for k, ts in terms.items()}

        def pair(hi, s):
            vals = defaultdict(list)
            for i, u in digit(p, hi).items():
                for j, v in digit(q, hi).items():
                    vals[i + j * s].append(self.AND(u, v))
            return {k: self.union(ts) for k, ts in vals.items()}

        parts = defaultdict(lambda: defaultdict(set))
        for sign in (-1, 1):
            lo = pair(False, sign)
            hi = pair(True, sign)
            if invert:
                lo, hi = hi, lo
            for h, t in hi.items():
                for l, v in lo.items():
                    z = l * radix + h if invert else h * radix + l
                    y = rounded(z)
                    for k in range(7):
                        if y >> k & 1:
                            parts[k, sign][t].add(v)
                    if sign == -1 and z:
                        parts[7 + int(z < 0), sign][t].add(v)
        masks = self.share(
            [ts for col in parts.values() for ts in col.values()], budget
        )
        rows = defaultdict(lambda: defaultdict(set))
        for (k, s), col in parts.items():
            for t, ts in col.items():
                mask = masks[frozenset(ts)]
                enable = (
                    (sp if k == 7 else sq) if k >= 7 else (sub if s == -1 else sub ^ 1)
                )
                if early:
                    mask = self.AND(mask, enable)
                elif not late:
                    t = self.AND(t, enable)
                rows[k, s][mask].add(t)
        merged = self.share(
            [ts for col in rows.values() for ts in col.values()], budget
        )
        out = [[] for _ in range(8)]
        for (k, s), col in rows.items():
            hit = self.union(
                self.AND(m, merged[frozenset(ts)]) for m, ts in col.items()
            )
            enable = (sp if k == 7 else sq) if k >= 7 else (sub if s == -1 else sub ^ 1)
            out[min(7, k)].append(self.AND(hit, enable) if late else hit)
        out[7].append(self.AND(sp, sq))
        return [self.union(ts) for ts in out]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "mode",
        choices=["rank", "fprank", "direct", "delta", "ordered", "ternary", "radix"],
    )
    ap.add_argument("out")
    ap.add_argument(
        "--budget",
        type=int,
        default=1,
        help="Maximum depth difference when sharing pairs",
    )
    ap.add_argument("--late", action="store_true")
    ap.add_argument("--invert", action="store_true")
    ap.add_argument(
        "--width", type=int, default=8, help="Radix of product decomposition"
    )
    ap.add_argument(
        "--project",
        action="store_true",
        help="Compute radix digits directly from factors",
    )
    ap.add_argument(
        "--offset",
        type=int,
        default=0,
        help="Subtract from low digit to allow negative residues",
    )
    ap.add_argument("--early", action="store_true")
    args = ap.parse_args()
    if args.width < 2 or args.budget < 0:
        ap.error("width must be at least two and budget nonnegative")
    g = Dot(16)
    if args.mode == "radix":
        y = g.radix(
            args.width,
            args.budget,
            args.late,
            args.invert,
            args.project,
            args.offset,
            args.early,
        )
    elif args.mode == "ternary":
        y = g.ternary(args.budget, args.late, args.invert)
    else:
        y = (
            g.direct(args.mode, args.late, args.invert, args.budget)
            if args.mode in ("direct", "delta", "ordered")
            else g.rank(
                args.mode == "fprank", args.budget, args.late, args.invert, args.early
            )
        )
    print(g.write(args.out, y), list(map(g.depth, y)))
