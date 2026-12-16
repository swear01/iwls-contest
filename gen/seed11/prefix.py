"""Clique and mirrored-prefix factorizations of ex280 through ex284.

For ex282 and ex283 rotate the selected word before using this indexing.
The majority and mux output specifications are equal since
MAJ(a,b,c) = MUX(c XOR a, b, a). For i before the midpoint, q_i
contains a clique on x[0:i+2] and an upper triangular cross-product.
After the midpoint, mirrored z terms have matching input differences.
Their folded pair contributes a product of this difference with a
complemented window parity. Expanding the inner pairs gives every edge
on the inner block exactly once plus linear terms on its upper half.
"""

import argparse
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from structured_lib import G, ref_columns


@cache
def clique(size, odd):
    """Minimize XOR leaf weight for the chosen even/odd target depth."""
    if size < 2:
        return 0, None
    if size == 4 and not odd:
        return 4, None

    def parity_depth(n):
        return 2 * (n - 1).bit_length()

    options = []
    for a in range(size // 3 + 1):
        for b in range(max(a, 1), (size - a) // 2 + 1):
            c = size - a - b
            d = (
                max(parity_depth(c) + 2, parity_depth(b) + 3)
                if a
                else parity_depth(c) + 1
            )
            parts = (a, b, c)
            options.append(
                (
                    (1 << ((d + 1 - odd) // 2)) + sum(clique(m, odd)[0] for m in parts),
                    parts,
                )
            )
    return min(options)


@cache
def triangle(size):
    if size < 2:
        return size, None
    return min(
        (
            triangle(a)[0]
            + triangle(size - a)[0]
            + (1 << (max(a, size - a) - 1).bit_length()),
            a,
        )
        for a in range(1, size)
    )


class Circuit(G):
    def XOR(self, a, b):
        # Give parity trees identical phases even with signed clique inputs.
        return super().XOR(a & ~1, b & ~1) ^ ((a ^ b) & 1)

    def pop2(self, v):
        """Second bit of popcount, flattened into XOR summands."""
        if len(v) < 2:
            return []
        if len(v) == 4 and not self.odd:
            # popcount in {2,3} iff at least two are set but not all four.
            a, b, c, d = v
            ab, cd = self.AND(a, b), self.AND(c, d)
            two = self.OR(self.OR(ab, cd), self.AND(self.OR(a, b), self.OR(c, d)))
            return [self.AND(two, self.AND(ab, cd) ^ 1)]
        a, b, _ = clique(len(v), self.odd)[1]
        groups = v[:a], v[a : a + b], v[a + b :]
        carry = self.MAJ(*(self.XOR_n(part) for part in groups))
        return [carry] + [term for part in groups for term in self.pop2(part)]

    def signed(self, lo, hi, first):
        """Clique on [lo,hi) plus linear terms for [first,hi)."""
        size = hi - lo
        residual = (size & 1) and ((hi - first) & 1)
        first += residual
        phase = (hi - first) & 1
        v = [self.inputs[j] ^ phase ^ (j >= first) for j in range(lo, hi)]
        flips = first - lo if phase else hi - first
        return (
            self.pop2(v)
            + [(flips >> 1) & 1]
            + ([self.inputs[first - 1]] if residual else [])
        )

    def stair(self, x, y):
        """XOR of x_i*y_j for i<=j by splitting off a rectangle."""
        if not x:
            return []
        if len(x) == 1:
            return [self.AND(x[0], y[0])]
        h = triangle(len(x))[1]
        return (
            [self.AND(self.XOR_n(x[:h]), self.XOR_n(y[h:]))]
            + self.stair(x[:h], y[:h])
            + self.stair(x[h:], y[h:])
        )

    def groups(self, k, z):
        # For short outer prefixes, use local one- or two-bit prefix muxes.
        # The parity entering a block contributes once via the difference sum.
        x = self.inputs
        terms = z[: min(2, k)]
        for i in range(2, k, 2):
            hi = min(k, i + 2)
            delta = []
            for j in range(i, hi):
                u, v = x[-1 - j], x[j + 1]
                terms.append(self.MUX(self.XOR_n(x[i : j + 1]), u, v))
                delta.extend([u, v])
            terms.append(self.AND(self.XOR_n(x[:i]), self.XOR_n(delta)))
        return terms

    def controls(self, z, style):
        """Merge mirrored z_j,z_(n-2-j). Their inner block is a signed clique."""
        n = self.n
        x = self.inputs
        result = []
        for i in range(n):
            k = max(0, min(i + 1, n - 2 - i))
            if style == "groups":
                terms = self.groups(k, z)
            elif style == "mux":
                terms = z[:k]
            else:
                terms = self.signed(0, k + 1, 1) + self.stair(x[:k], x[::-1][:k])
            if i >= k:
                terms += self.signed(k + 1, n - k, (n + 1) // 2)
            if i == n - 1:
                terms += [x[0]]
            result.append(self.XOR_t(terms))
        return result

    def choices(self, z, depth):
        """Candidate sets per output paired through q_i, with y_i as mux and y_(i+1) as majority."""
        n = self.n
        x = self.inputs
        controls = [set() for _ in z]
        for odd in (0, 1):
            self.odd = odd
            for style in ("tri", "mux", "groups"):
                c = self.controls(z, style)
                for j, t in enumerate(c):
                    controls[j].add(t)
        for i in range(n):
            controls[i].add(self.XOR_t(z[: i + 1]))
            k = max(0, min(i + 1, n - 2 - i))
            # Fold each reflected pair into one product of its difference
            # and the parity of the nested window. Preserve local muxes.
            outer = z[:k]
            if i < k:
                continue
            tail = []
            for j in range(k, (n - 1) // 2):
                window = self.XOR_n(x[j + 1 : n - 1 - j])
                tail.append(self.AND(window ^ 1, self.XOR(x[n - 1 - j], x[j + 1])))
            center = [x[n // 2]] if n % 2 == 0 else []
            last = [x[0]] if i == n - 1 else []
            controls[i].add(self.XOR_t(outer + tail + center + last))
            for j in range(k, (n - 1) // 2 + 1):
                for odd in (0, 1):
                    self.odd = odd
                    residual = self.signed(j + 1, n - j, (n + 1) // 2)
                    controls[i].add(self.XOR_t(outer + tail[: j - k] + residual + last))
            for odd in (0, 1):
                self.odd = odd
                inner = self.signed(k + 1, n - k, (n + 1) // 2)
                if i == n - 1:
                    inner.append(x[0])
                controls[i].add(self.XOR_t([self.XOR_t(outer), *inner]))
                controls[i].add(self.XOR_t([*outer, self.XOR_t(inner)]))
        expected = self.simulate(self.prefix_xor(z))
        checks = [(i, c) for i, cs in enumerate(controls) for c in sorted(cs)]
        assert self.simulate([c for _, c in checks]) == [expected[i] for i, _ in checks]
        choices = []
        for i, cs in enumerate(controls):
            a, b = z[i], z[(i + 2) % n]
            opts = [self.MUX(c, b, a) for c in sorted(cs)]
            opts.extend(
                self.MAJ(a, b, c) for c in (sorted(controls[i - 1]) if i else [0])
            )
            choices.append([t for t in dict.fromkeys(opts) if self.lev(t) <= depth])
        return choices

    def share(self, z, depth, width=128):
        options = self.choices(z, depth)
        if not all(options):
            return None
        cones = [0] * (self.n + 1)
        for a, b in self.nodes:
            cones.append(cones[a >> 1] | cones[b >> 1] | (1 << len(cones)))
        return min(
            (
                self.beam(options, cones, width),
                self.beam(options[::-1], cones, width)[::-1],
            ),
            key=lambda y: self.size(y, cones),
        )

    @staticmethod
    def size(y, cones):
        mask = 0
        for t in y:
            mask |= cones[t >> 1]
        return mask.bit_count()

    @staticmethod
    def beam(options, cones, width):
        states = {0: []}
        for row in options:
            nxt = {}
            for mask, selected in states.items():
                for t in row:
                    nxt.setdefault(mask | cones[t >> 1], selected + [t])
            states = {m: nxt[m] for m in sorted(nxt, key=int.bit_count)[:width]}
        return next(iter(states.values()))

    def build(self, depth):
        n = self.n
        x = self.inputs
        z = [
            self.MUX(p, x[n - 1 - i], x[(i + 1) % n])
            for i, p in enumerate(self.prefix_xor(x))
        ]
        return self.share(z, depth)


class CareCircuit(Circuit):
    """Width 14. Project q12 onto the two distinct final data-disagreement sets."""

    shared = False

    def groups(self, k, z):
        terms = super().groups(k, z)
        if k >= 4:
            # p1 (U xor V) = MUX(p1,V,U) xor U. Splitting the 4-input
            # parity this way reduces the even-depth XOR weight from 8 to 6.
            x = self.inputs
            u, v = self.XOR(x[3], x[4]), self.XOR(x[10], x[11])
            terms[4] = self.MUX(self.XOR(x[0], x[1]), v, u)
            terms.append(u)
        return terms

    def choices(self, z, depth):
        choices = super().choices(z, depth)
        self.odd = 0
        x = self.inputs

        def offer(i, y):
            if self.lev(y) <= depth:
                choices[i].append(y)

        # z6=x7 arrives early. Move the AND/OR in the majority before
        # the late select of z8, keeping both terms at depth 10.
        p8 = self.XOR_n(x[:9])

        def data(op):
            return self.MUX(p8, op(x[7], x[5]), op(x[7], x[9]))

        c5 = self.XOR_t(self.groups(6, z))
        offer(6, self.OR(data(self.AND), self.AND(c5, data(self.OR))))

        # q12 = second bit of popcount(x[1:14]) XOR parity(x[7:14]).
        # Put x1,x2,x12,x13 in one group to share the other two groups
        # and the majority of all three parities across both projections.
        if self.shared:
            a = [x[1], x[2], x[3], x[12], x[13]]
            carry = self.MAJ(self.XOR_n(x[4:8]), self.XOR_n(x[8:12]), self.XOR_n(a))
            common = [carry, *self.signed(4, 8, 7), *self.signed(8, 12, 8)]
            # Complementary x1,x13 leave x2,x3,x12. The linear x12 cancels.
            u = self.MAJ(x[2], x[3], x[12])
            v = self.XOR_n([x[2], x[3], x[13]])
            offer(12, self.MUX(self.XOR_t([*common, u, v]), z[0], z[12]))
            # Remove the equal pair. MAJ(t,x3,x13) XOR x13 is a product.
            shifted = self.XOR_n([x[1], x[2], x[12], x[13]])
            w = self.AND(shifted, self.XOR(x[3], x[13]))
            offer(13, self.MAJ(z[13], z[1], self.XOR_t([*common, w])))
            return choices
        # Partition into 5+4+4. Both cofactors share the middle group.
        b = x[5:9]
        middle = self.signed(5, 9, 7)

        def projected(a, c, local):
            carry = self.MAJ(self.XOR_n(b), self.XOR_n(c), self.XOR_n(a))
            high = self.pop2([v ^ 1 for v in c])
            return self.XOR_t([carry, *middle, *high, *local])

        # If z12 != z0, x1 and x13 are complementary. Their product
        # vanishes and the sum of their cross terms is parity(x[2:5]).
        a = [x[1], x[2], x[3], x[4], x[13]]
        local = [self.MAJ(*x[2:5]), self.XOR_n(x[2:5] + [x[13]])]
        q = projected(a, x[9:13], local)
        offer(12, self.MUX(q, z[0], z[12]))

        # If z1 != x0 then x12 equals x2 or x1. Removing the equal pair
        # changes popcount bit 1 by x12, cancelling its linear term.
        a = [x[1], x[2], x[3], x[4], x[12]]
        t = self.XOR_n([x[1], x[2], x[12]])
        q = projected(a, x[9:12] + [x[13]], [self.MAJ(x[3], x[4], t)])
        offer(13, self.MAJ(z[13], z[1], q))
        return choices


WIDTH = {f"ex{268 + n}": n for n in range(12, 17)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--bench", nargs="+", choices=WIDTH, default=list(WIDTH))
    parser.add_argument("--depth", nargs="+", type=int, default=[12, 13, 14])
    parser.add_argument(
        "--care", action="store_true", help="use width-14 output care sets on ex282"
    )
    parser.add_argument(
        "--shared-care",
        action="store_true",
        help="use one common partition for both width-14 projections",
    )
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(exist_ok=True, parents=True)
    for bench in args.bench:
        n = WIDTH[bench]
        ref = ref_columns(bench, n, n, out / "cache")
        for depth in args.depth:
            knob = f"PalClique/b{depth}"
            if (args.care or args.shared_care) and n == 14:
                knob = f"PalCare/b{depth}"
                g = CareCircuit(n)
                g.shared = args.shared_care
                if args.shared_care:
                    knob += "shared"
            else:
                g = Circuit(n)
            y = g.build(depth)
            if y is None:
                continue
            assert g.simulate(y) == ref
            path = out / (bench + "_" + knob.replace("/", "_") + ".aig")
            area, d = g.write(path, y)
            print(bench, knob, d, area, path, sep="\t", flush=True)


if __name__ == "__main__":
    main()
