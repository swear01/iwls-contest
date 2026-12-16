"""Symmetry and distance decomposition for the E2M1 dot product ex250.

    python3 gen/seed11/fp4.py orient out.aig --tail --parallel --merge --trim

Every nonzero product equals m * 2**(e-2) quarter units for m in
{4, 6, 9}. Two occupied exponent bins determine one unsigned gap.
Pair mode computes the output of each gap before combining rows.
Orient mode moves coefficient orientation after shared row decoding.
Cover and rect group cells by different greedy rectangle costs.
Mux swaps coefficients directly and cross swaps coefficient masks.
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def correction(i, j, d, sub):
    """Rounded fraction and exponent change from the larger raw exponent."""
    z = abs((i << d) + (-j if sub else j))
    if z == 0:
        return 0, None
    k = z.bit_length() - 1
    q, r = divmod(z << 3, 1 << k)
    q += 2 * r > (1 << k) or (2 * r == (1 << k) and q & 1)
    return q % 8, k - 2 - d + (q == 16)


class Dot(AIG):
    def U(self, ts):
        q = sorted(set(ts) - {0}, key=lambda v: (self.depth(v), v))
        while len(q) > 1:
            q = q[2:] + [self.OR(q[0], q[1])]
            q.sort(key=self.depth)
        return q[0] if q else 0

    def I(self, ts):
        return self.U(t ^ 1 for t in ts) ^ 1

    def product(self, j):
        def decode(i):
            f, x, y, s = self.inputs[i : i + 4]
            z = self.OR(x, y) ^ 1
            return (
                [
                    self.AND(z, f),
                    self.AND(x, y ^ 1),
                    self.AND(x ^ 1, y),
                    self.AND(x, y),
                ],
                self.AND(z ^ 1, f),
                self.AND(z, f ^ 1),
                s,
            )

        a, f, z, s = decode(j)
        b, g, w, t = decode(j + 8)
        empty = self.OR(z, w)
        m = {4: self.AND(f ^ 1, g ^ 1), 9: self.AND(f, g)}
        m[6] = self.OR(m[4], m[9]) ^ 1
        e = [
            self.U(
                self.AND(x, y)
                for i, x in enumerate(a)
                for h, y in enumerate(b)
                if i + h == k
            )
            for k in range(7)
        ]
        return e, m, empty, self.XOR(s, t)

    def cover(self, by_gap, dist, pairs, order, sub, flip):
        """Greedy rectangle cover over gap, coefficient pair, and order/sign."""
        cols = list(pairs)
        rows = list(dist)
        wanted = 0
        table = []
        for r, d in enumerate(rows):
            maskrow = []
            for c, (i, j) in enumerate(cols):
                ts = by_gap.get(d, set())
                states = sum(
                    1 << k
                    for k in range(4)
                    if ((j, i, k % 2) if k >= 2 else (i, j, k % 2)) in ts
                )
                maskrow.append(states)
                wanted |= states << (4 * (r * len(cols) + c))
            table.append(maskrow)
        primes = {}
        for st in range(1, 16):
            allowed = [
                sum(1 << c for c, t in enumerate(row) if (t & st) == st)
                for row in table
            ]
            # Enumerate closed intersections of rows.
            masks = {(1 << len(cols)) - 1}
            for v in allowed:
                masks.update([v & t for t in masks if v & t])
            for cs in masks:
                rs = sum(1 << r for r, t in enumerate(allowed) if t & cs == cs)
                if not rs:
                    continue
                cells = sum(
                    st << (4 * (r * len(cols) + c))
                    for r in range(len(rows))
                    for c in range(len(cols))
                    if rs >> r & 1 and cs >> c & 1
                )
                primes[cells] = (rs, cs, st)

        def sel(ts, bits, complete=True):
            if complete and bits.bit_count() * 2 > len(ts):
                return self.U(t for i, t in enumerate(ts) if not (bits >> i & 1)) ^ 1
            return self.U(t for i, t in enumerate(ts) if bits >> i & 1)

        def switch(k):
            return [0, sub ^ 1, sub, 1][k]

        vals = []
        while wanted:

            def score(x, wanted=wanted):
                r, c, s = primes[x]
                area = sum(
                    min(k.bit_count(), n - k.bit_count())
                    for k, n in [(r, len(rows)), (c, len(cols))]
                )
                weight = 1 + (s >> 2 != s % 4) if flip else 1
                return (
                    (wanted & x).bit_count() / (weight + area / 4),
                    x.bit_count(),
                    -area,
                )

            cells = max(primes, key=score)
            wanted &= ~cells
            r, c, s = primes[cells]
            # Zero plus zero has no active distance row. Only coefficient
            # columns may use the complement of the unselected terms.
            ri = sel([dist[d] for d in rows], r, False)
            ci = sel([pairs[p] for p in cols], c)
            states = self.MUX(order, switch(s >> 2), switch(s % 4))
            vals.append(self.I([ri, ci, states]))
        return self.U(vals)

    def build(self, mode, tail, fast, parallel, merge, trim):
        u, a, pz, sp = self.product(0)
        v, b, qz, sq = self.product(4)
        sub = self.XOR(sp, sq)
        # The distance-five and distance-six cells coincide for every
        # reachable coefficient pair. At distance six the lower product is 1.
        if merge:
            # At d>=5, coefficient nine cannot occur on the low side.
            # Assign four to missing operands so d=5 also covers zero.
            for m, z in ((a, pz), (b, qz)):
                m[4] = self.OR(m[4], z)
                m[6] = self.OR(m[4], m[9]) ^ 1
        occupied = [self.OR(p, q) for p, q in zip(u, v)]
        gaps = defaultdict(list)
        for i, p in enumerate(u):
            for j, q in enumerate(v):
                if parallel and i < j:
                    continue
                if parallel and i > j:
                    # Each nonzero term occupies one exponent. A pair
                    # of distinct occupied bins has only one possible gap.
                    gaps[min(5, i - j)].append(self.AND(occupied[i], occupied[j]))
                else:
                    gaps[min(5, abs(i - j))].append(self.AND(p, q))
        gaps[5 if merge else 7].append(self.XOR(pz, qz))
        dist = {d: self.U(ts) for d, ts in gaps.items()}
        high = [
            self.AND(t, self.U(occupied[i + 1 :]) ^ 1) for i, t in enumerate(occupied)
        ]
        swap = self.U([pz] + [self.AND(t, self.U(u[:i])) for i, t in enumerate(v)])
        # Decode unordered coefficient pairs and one bit for orientation.
        pairs = {}
        w = {i: self.OR(a[i], b[i]) for i in a}
        for i, x in a.items():
            for j, y in b.items():
                if i < j:
                    pairs[i, j] = (
                        self.AND(w[i], w[j])
                        if parallel
                        else self.OR(self.AND(x, y), self.AND(a[j], b[i]))
                    )
                elif i == j:
                    pairs[i, j] = self.AND(x, y)
        larger = self.OR(self.AND(a[9], b[9] ^ 1), self.AND(a[6], b[4]))
        order = self.XOR(larger, swap)
        terms = {
            (i, j, s): self.AND(self.AND(x, y), sub ^ (s ^ 1))
            for i, x in a.items()
            for j, y in b.items()
            for s in [0, 1]
        }
        unflipped = (a, b)
        if mode == "mux":
            a, b = (
                {i: self.MUX(swap, y[i], x[i]) for i in x} for x, y in [(a, b), (b, a)]
            )

        def mask(ts):
            if len(ts) > 9:
                return mask(terms.keys() - ts) ^ 1
            if mode == "pair":
                same = []
                both = [[], []]
                for (i, j), lit in pairs.items():
                    for s in (0, 1):
                        f = (i, j, s) in ts
                        g = (j, i, s) in ts
                        val = self.AND(lit, sub ^ (1 - s))
                        if f and g:
                            same.append(val)
                        elif f or g:
                            both[int(g)].append(val)
                return self.OR(
                    self.U(same), self.MUX(order, self.U(both[1]), self.U(both[0]))
                )
            if mode == "cross":

                def raw(flip):
                    return self.U(
                        terms[j, i, s] if flip else terms[i, j, s]
                        for i, j, s in sorted(ts)
                    )

                return self.MUX(swap, raw(True), raw(False))

            def matrix(rows):
                if len(rows) > 4:
                    return matrix(pairs_all - rows) ^ 1
                vals = []
                for i, x in a.items():
                    ids = {j for j in b if (i, j) in rows}
                    if len(ids) == 3:
                        vals.append(x)
                    elif len(ids) == 2:
                        vals.append(self.AND(x, b[next(iter(b.keys() - ids))] ^ 1))
                    elif ids:
                        vals.append(self.AND(x, b[next(iter(ids))]))
                return self.U(vals)

            pairs_all = {(i, j) for i in a for j in b}
            return self.MUX(
                sub,
                matrix({(i, j) for i, j, s in ts if s}),
                matrix({(i, j) for i, j, s in ts if not s}),
            )

        columns = defaultdict(lambda: defaultdict(set))
        for d in dist:
            for i, j, s in terms:
                frac, shift = correction(
                    i, 6 if merge and d == 5 and j == 9 else j, d, s
                )
                for bit in range(3):
                    if frac >> bit & 1:
                        columns[bit][d].add((i, j, s))
                if shift is not None and (shift or not tail):
                    columns[shift + 10][d].add((i, j, s))
        flags = {}

        def oriented(by_gap):
            # Keep the orientation selector off the critical path through
            # the matrix. Only asymmetric pair masks depend on its value.
            clauses = defaultdict(list)
            for d, ts in by_gap.items():
                terms_by_sel = [[], [], []]
                for (i, j), v in pairs.items():
                    for s in (0, 1):
                        f, g = (i, j, s) in ts, (j, i, s) in ts
                        if f or g:
                            terms_by_sel[2 if f and g else int(g)].append(
                                self.AND(v, sub ^ (1 - s))
                            )
                for group, ts in enumerate(terms_by_sel):
                    clauses[group, self.U(ts)].append(dist[d])
            vals = [
                self.U(
                    self.AND(mask, self.U(ds))
                    for (group, mask), ds in clauses.items()
                    if group == g
                )
                for g in range(3)
            ]
            return self.OR(vals[2], self.MUX(order, vals[1], vals[0]))

        for k, by_gap in columns.items():
            if mode == "orient":
                flags[k] = oriented(by_gap)
                continue
            if mode in ("cover", "rect"):
                flags[k] = self.cover(by_gap, dist, pairs, order, sub, mode == "rect")
                continue
            same = defaultdict(list)
            for d, ts in by_gap.items():
                same[mask(ts)].append(dist[d])
            flags[k] = self.U(self.AND(m, self.U(ds)) for m, ds in same.items())
        out = [flags[k] for k in range(3)]
        eq = self.AND(dist[0], self.U(x for (i, j), x in pairs.items() if i == j))
        if tail:
            flags[10] = (
                self.U(
                    [self.AND(pz, qz), self.AND(eq, sub)]
                    + [t for k, t in flags.items() if k > 3]
                )
                ^ 1
            )

        def expmask(key, k):
            cutoff = {7: 3, 8: 2, 9: 1, 12: 2}.get(key, 0) if trim else 0
            want = [
                t for e, t in enumerate(high) if e >= cutoff and (e + key - 5) >> k & 1
            ]
            if trim and len(want) * 2 > len(high) - cutoff:
                return self.U(t for t in high[cutoff:] if t not in want) ^ 1
            return self.U(want)

        for k in range(4):
            out.append(
                self.U(
                    self.AND(hit, expmask(key, k))
                    for key, hit in flags.items()
                    if key > 3
                )
            )
        if fast:
            a, b = unflipped
            sign = []
            for s, vs, us in [(sp, u, v), (sq, v, u)]:
                f, g = (a, b) if s == sp else (b, a)
                gt = self.OR(self.AND(f[9], g[9] ^ 1), self.AND(f[6], g[4]))
                far = self.U(
                    self.AND(t, self.U(us[: i - 1])) for i, t in enumerate(vs) if i > 1
                )
                near = self.U(self.AND(t, us[i - 1]) for i, t in enumerate(vs) if i)
                rev = self.U(self.AND(t, us[i + 1]) for i, t in enumerate(vs) if i < 6)
                sign.append(
                    self.AND(
                        s,
                        self.U(
                            [
                                far,
                                self.AND(near, self.AND(f[4], g[9]) ^ 1),
                                self.I([rev, f[9], g[4]]),
                                self.AND(dist[0], gt),
                                self.AND(pz ^ 1, qz)
                                if s == sp
                                else self.AND(qz ^ 1, pz),
                            ]
                        ),
                    )
                )
            out.append(self.U([self.AND(sp, sq)] + sign))
        elif trim:
            # At equal exponents, and when 9 competes against 4
            # one exponent away, the larger coefficient always wins.
            near = self.OR(dist[0], self.AND(dist[1], pairs[4, 9]))
            first = self.MUX(near, larger, swap ^ 1)
            sign = self.MUX(first, sp, sq)
            out.append(
                self.OR(self.AND(sp, sq), self.I([sign, eq ^ 1, self.AND(pz, qz) ^ 1]))
            )
        else:
            reverse = self.I([dist[1], pairs[4, 9], order ^ 1])
            negative = self.XOR(self.XOR(sp, swap), reverse)
            sign0 = self.MUX(larger, sp, sq)
            sign = self.MUX(dist[0], sign0, negative)
            out.append(
                self.OR(
                    self.AND(sp, sq), self.I([sub, sign, eq ^ 1, self.AND(pz, qz) ^ 1])
                )
            )
        return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["pair", "cross", "mux", "cover", "rect", "orient"])
    p.add_argument("out")
    p.add_argument(
        "--tail",
        action="store_true",
        help="Infer zero exponent change by excluding the other shifts",
    )
    p.add_argument(
        "--fast",
        action="store_true",
        help="Compare both product magnitudes independently for the sign",
    )
    p.add_argument(
        "--parallel",
        action="store_true",
        help="Decode distances from occupied exponent bins",
    )
    p.add_argument(
        "--merge", action="store_true", help="Assign missing operands to the far gap"
    )
    p.add_argument(
        "--trim", action="store_true", help="Use unreachable exponents as don't cares"
    )
    args = p.parse_args()
    g = Dot(16)
    outputs = g.build(
        args.mode, args.tail, args.fast, args.parallel, args.merge, args.trim
    )
    print(g.write(args.out, outputs), list(map(g.depth, outputs)))
