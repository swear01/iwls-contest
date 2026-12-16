"""Generate ex250 with a shared add/compare carry chain in quarter units.

The twos and split modes compute P +/- Q and correct the low bits
when the result is negative. Ones and end use a strict comparator
from the carry of P + ~Q. End fuses both complement selections.

    python3 gen/seed12/dot.py twos out.aig --fold --fast
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


class Dot(AIG):
    def prod(self, i):
        def operand(j):
            f, x, y, s = self.inputs[j : j + 4]
            return f, self.OR(x, y), [y ^ 1, self.AND(y, x ^ 1), self.AND(y, x)], s

        a, x, p, u = operand(i)
        b, y, q, v = operand(i + 8)
        base = self.AND(x, y)
        lo = self.AND(a, b)
        hi = self.AND(base, lo)
        mix = self.AND(self.OR(self.AND(a, y), self.AND(b, x)), hi ^ 1)
        coeff = [lo, mix, self.AND(base, lo ^ 1), hi]
        shift = [
            self.OR_n(
                self.AND(f, g)
                for j, f in enumerate(p)
                for k, g in enumerate(q)
                if j + k == s
            )
            for s in range(5)
        ]
        bits = [
            self.OR_n(
                self.AND(t, g)
                for j, t in enumerate(coeff)
                for k, g in enumerate(shift)
                if j + k == s
            )
            for s in range(8)
        ]
        return bits, self.XOR(u, v)

    def fa(self, a, b, c):
        x = self.AND(a, b)
        t = self.AND(self.OR(a, b), x ^ 1)
        y = self.AND(t, c)
        return self.AND(self.OR(t, c), y ^ 1), self.OR(x, y)

    def magnitude(self, mode, fast, block):
        p, sp = self.prod(0)
        q, sq = self.prod(4)
        sub = self.XOR(sp, sq)
        c = 0 if mode in ("ones", "end") else sub
        bits = []
        group = []
        for j, (a, b) in enumerate(zip(p, q)):
            v = self.XOR(b, sub)
            if not group:
                start = c
            y, c = self.fa(a, v, c)
            bits.append(y)
            group.append((self.AND(a, v), self.OR(a, v)))
            if block and ((j + 1) % block == 0 or j == 7):
                g, r = group[0]
                for gt, pr in group[1:]:
                    g = self.OR(gt, self.AND(g, pr))
                    r = self.AND(pr, r)
                c = self.OR(g, self.AND(r, start))
                group = []
        high = self.AND(c, sub ^ 1)
        if mode == "end":
            # For subtract the one's-complement low prefix is all ones
            # exactly where the uncomplemented low prefix is zero.
            equal = 1
            mag = []
            for t in bits:
                flip = self.AND(sub, self.OR(c ^ 1, equal))
                mag.append(self.XOR(t, flip))
                equal = self.AND(equal, t)
            sign = self.OR(self.AND(sp, sq), self.AND(equal ^ 1, self.MUX(c, sp, sq)))
            return mag + [high], sign
        if mode == "split":
            # Precompute both choices using operand inequality prefixes.
            # Only subtraction ever selects the negated result.
            inv = self.AND(c ^ 1, sub)
            neq = 0
            out = []
            for a, b, t in zip(p, q, bits):
                out.append(self.XOR(t, self.AND(neq, inv)))
                neq = self.OR(neq, self.XOR(a, b))
            sign = self.OR(self.AND(sp, sq), self.AND(neq, self.MUX(c, sp, sq)))
            return out + [high], sign
        if mode == "twos":
            inv = self.AND(c ^ 1, sub)
        else:
            inv = self.AND(c, sub)
            bits = [self.XOR(y, sub) for y in bits]
        # In ones mode carry-out is the strict comparison P>Q. On
        # subtraction the temporary word after complement is Q-P mod 256.
        nz = 0
        mag = []
        for i, t in enumerate(bits):
            mag.append(self.XOR(t, self.AND(inv, nz)))
            nz = self.OR_n(bits[: i + 1]) if fast else self.OR(nz, t)
        sign = self.OR(self.AND(sp, sq), self.AND(nz, self.MUX(c, sp, sq)))
        return mag + [high], sign

    def round(self, mag, fast):
        # Magnitudes are in quarter units. Any nonzero result is normal.
        high = 0
        lead = [0] * 9
        nz = [0] * 10
        for i in reversed(range(9)):
            lead[i] = self.AND(mag[i], high ^ 1)
            high = self.OR_n(mag[i:]) if fast else self.OR(mag[i], high)
            nz[i] = high
        guard, a, b, c = [
            self.OR_n(self.AND(lead[i], mag[i - k]) for i in range(k, 9))
            for k in (4, 3, 2, 1)
        ]
        sticky = self.OR_n(self.AND(mag[i], nz[i + 5]) for i in range(4))
        inc = self.AND(a, guard)
        low = self.MUX(guard, self.AND(a ^ 1, sticky), a)
        mid = self.XOR(b, inc)
        inc = self.AND(b, inc)
        top = self.XOR(c, inc)
        inc = self.AND(c, inc)
        out = [low, mid, top]
        for j in range(4):
            e = self.OR_n(t for i, t in enumerate(lead) if (i + 5) >> j & 1)
            out.append(self.XOR(e, inc))
            inc = self.AND(e, inc)
        return out

    def limits(self, mag, fast):
        # A carry out of bit 7 is possible only for 144+144. The low
        # byte is then 32, whose fraction differs only in the low bit.
        v = mag[:8]
        hi = mag[8]
        nz = [0] * 9
        lead = [0] * 8
        for i in reversed(range(8)):
            nz[i] = self.OR_n(v[i:]) if fast else self.OR(nz[i + 1], v[i])
            lead[i] = self.AND(v[i], nz[i + 1] ^ 1)
        guard, a, b, c = [
            self.OR_n(self.AND(lead[i], v[i - j]) for i in range(j, 8))
            for j in (4, 3, 2, 1)
        ]
        sticky = self.OR_n(self.AND(v[i], nz[i + 5]) for i in range(3))
        inc = self.AND(a, guard)
        low = self.OR(hi, self.MUX(guard, self.AND(a ^ 1, sticky), a))
        mid = self.XOR(b, inc)
        top = self.XOR(c, self.AND(b, inc))
        # RNE switches exponent at 31, 62 and 124 quarter units.
        h5, h6, h7 = [self.OR(nz[k], self.AND_n(v[k - 5 : k])) for k in (5, 6, 7)]
        h7 = self.OR(h7, hi)
        e0 = self.OR_n(
            [lead[0], lead[2], self.AND(nz[4], h5 ^ 1), self.AND(h6, h7 ^ 1), hi]
        )
        e1 = self.OR(self.AND(nz[1], nz[3] ^ 1), self.AND(h5, h7 ^ 1))
        e2 = self.OR(self.AND(nz[0], nz[3] ^ 1), h7)
        return [low, mid, top, e0, e1, e2, nz[3]]

    def fold(self, mag, fast):
        # Fold 288 onto the 144 code. The sole correction is exponent
        # bit zero, which is 0 for 144 and 1 for 288.
        hi = mag[8]
        v = mag[:8]
        v[7] = self.OR(v[7], hi)
        v[5] = self.AND(v[5], hi ^ 1)
        v[4] = self.OR(v[4], hi)
        nz = [0] * 9
        lead = [0] * 8
        for i in reversed(range(8)):
            nz[i] = self.OR_n(v[i:]) if fast else self.OR(nz[i + 1], v[i])
            lead[i] = self.AND(v[i], nz[i + 1] ^ 1)
        guard, a, b, c = [
            self.OR_n(self.AND(lead[i], v[i - j]) for i in range(j, 8))
            for j in (4, 3, 2, 1)
        ]
        sticky = self.OR_n(self.AND(v[i], nz[i + 5]) for i in range(3))
        inc = self.AND(a, guard)
        low = self.MUX(guard, self.AND(a ^ 1, sticky), a)
        mid = self.XOR(b, inc)
        inc = self.AND(b, inc)
        top = self.XOR(c, inc)
        inc = self.AND(c, inc)
        e = self.OR_n(lead[::2])
        e0 = self.OR(hi, self.XOR(e, inc))
        e1 = self.XOR(
            self.OR(self.AND(nz[1], nz[3] ^ 1), self.AND(nz[5], nz[7] ^ 1)),
            self.AND(e, inc),
        )
        e2 = self.OR_n([self.AND(nz[0], nz[3] ^ 1), nz[7], self.AND(lead[6], inc)])
        return [low, mid, top, e0, e1, e2, nz[3]]

    def table(self, mag, order):
        """Only reachable absolute sums constrain each normalization decision."""
        unsigned = (0, 1, 2, 3, 4, 6, 8, 12)
        products = {a * b for a in unsigned for b in unsigned}
        values = {abs(p + s * q) for p in products for q in products for s in (1, -1)}

        def encode(x):
            if not x:
                return 0
            top = x.bit_length() - 1
            return ((top + 4) << 3) + round(8 * x / (1 << top))

        def bit(ones, zeros, order):
            if not ones:
                return 0
            if not zeros:
                return 1
            for i in order:
                if all(x >> i & 1 for x in ones) and all(
                    not (x >> i & 1) for x in zeros
                ):
                    return mag[i]
                if all(x >> i & 1 for x in zeros) and all(
                    not (x >> i & 1) for x in ones
                ):
                    return mag[i] ^ 1
            i = order[0]
            proj = lambda xs: {x & ~(1 << i) for x in xs}
            a, b = proj(ones), proj(zeros)
            if a.isdisjoint(b):
                return bit(a, b, order[1:])

            def child(k):
                return bit(
                    {x for x in ones if (x >> i & 1) == k},
                    {x for x in zeros if (x >> i & 1) == k},
                    order[1:],
                )

            return self.MUX(mag[i], child(1), child(0))

        outs = []
        for k in range(7):
            ones = {x for x in values if encode(x) >> k & 1}
            outs.append(bit(ones, values - ones, order))
        return outs

    def build(self, mode, fast, block, limits, order, fold):

        mag, sign = self.magnitude(mode, fast, block)
        if fold:
            return self.fold(mag, fast) + [sign]
        if order:
            return self.table(mag, list(map(int, order))) + [sign]
        return (self.limits if limits else self.round)(mag, fast) + [sign]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["ones", "twos", "split", "end"])
    parser.add_argument("out")
    parser.add_argument(
        "--fast",
        action="store_true",
        help="Balance the leading or trailing nonzero prefixes",
    )
    parser.add_argument(
        "--block",
        type=int,
        choices=range(9),
        default=0,
        help="Carry lookahead group width, zero for ripple",
    )
    encode = parser.add_mutually_exclusive_group()
    encode.add_argument(
        "--limits", action="store_true", help="Use rounded exponent thresholds"
    )
    encode.add_argument(
        "--order", help="Use reachable-value BDD with this magnitude bit permutation"
    )
    encode.add_argument(
        "--fold",
        action="store_true",
        help="Fold the sole overflow case into the eight-bit path",
    )
    args = parser.parse_args()
    if args.order is not None and sorted(args.order) != list("012345678"):
        parser.error("order must permute 012345678")
    g = Dot(16)
    y = g.build(args.mode, args.fast, args.block, args.limits, args.order, args.fold)
    print(g.write(args.out, y), list(map(g.depth, y)))
