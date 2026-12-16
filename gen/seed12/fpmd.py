"""E5M2 product with exponent corrections and independently rounded boundaries.

Example: python fpmd.py ex246 edge-rush-reuse-share-pack out.aig
inject and rails use binary corrections on the exponent. wide selects
three subnormal diagonals, edge folds their tests into the product classes.
rush computes sum boundaries from partial carries. reuse, merge, share
and pack factor common tests across exponent and fraction outputs.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


class Gates(AIG):
    def all(self, *xs):
        if 0 in xs:
            return 0
        q = list(dict.fromkeys(x for x in xs if x != 1))
        while len(q) > 1:
            q.sort(key=self.depth)
            q.append(self.AND(q.pop(0), q.pop(0)))
        return q[0] if q else 1

    def any(self, *xs):
        return self.all(*(x ^ 1 for x in xs)) ^ 1

    def match(self, xs, n):
        return self.all(*(x ^ 1 ^ ((n >> i) & 1) for i, x in enumerate(xs)))

    def add(self, a, b, c, prefix):
        p = [self.XOR(x, y) for x, y in zip(a, b)]
        g = [self.AND(x, y) for x, y in zip(a, b)]
        out = []
        for i, x in enumerate(p):
            if prefix:
                carry = self.any(
                    self.all(c, *p[:i]),
                    *(self.all(g[j], *p[j + 1 : i]) for j in range(i)),
                )
            else:
                carry = c
                c = self.OR(g[i], self.AND(x, c))
            out.append(self.XOR(x, carry))
        if prefix:
            c = self.any(
                self.all(c, *p), *(self.all(g[j], *p[j + 1 :]) for j in range(len(a)))
            )
        return out + [c]

    def inc(self, a, c):
        return [self.XOR(x, self.all(c, *a[:i])) for i, x in enumerate(a)] + [
            self.all(c, *a)
        ]


def build(bench, mode):
    arch, *flags = mode.split("-")
    if bench != "ex246":
        raise ValueError(bench)
    if arch in ("inject", "rails"):
        allowed = {"fast", "direct"}
    elif arch == "wide" or (arch == "edge" and "rush" not in flags):
        allowed = {"direct"}
    elif arch == "edge":
        allowed = {"rush", "merge", "reuse", "share", "pack"}
    else:
        raise ValueError(arch)
    if set(flags) - allowed:
        raise ValueError(mode)
    g = Gates(16)
    x = g.inputs
    a, b = x[:7], x[8:15]
    A, O = g.all, g.any
    nan = O(A(*a), A(*b))
    sign = A(nan ^ 1, g.XOR(x[7], x[15]))
    valid = A(g.match(a, 0) ^ 1, g.match(b, 0) ^ 1)

    # Subnormal fractions 1,2,3 normalize to 4,4,6. Only 1 needs
    # exponent -1. A zero operand is masked at the end.
    def decoded(z):
        e0 = g.match(z[2:], 0)
        sub1 = A(e0, z[0], z[1] ^ 1)
        f = [A(z[0], e0 ^ 1), A(z[1], O(z[0], e0 ^ 1))]
        full = [g.match(f, i) for i in range(4)]
        if "direct" in flags:
            full = [
                O(g.match(z[:2], 0), A(e0, A(z[0], z[1]) ^ 1)),
                A(z[0], z[1] ^ 1, e0 ^ 1),
                O(A(z[1], z[0], e0), A(z[1], z[0] ^ 1, e0 ^ 1)),
                A(z[0], z[1], e0 ^ 1),
            ]
        if "rush" in flags:
            full = [
                O(g.match(z[:2], 0), O(*z[2:], A(z[0], z[1])) ^ 1),
                A(z[0], z[1] ^ 1, e0 ^ 1),
                O(A(z[1], z[0], e0), A(z[1], z[0] ^ 1, e0 ^ 1)),
                A(z[0], z[1], e0 ^ 1),
            ]
        if "merge" in flags:
            full[2] = A(z[1], O(z[0], *z[2:]), full[3] ^ 1)
        return sub1, full

    ua, ma = decoded(a)
    ub, mb = decoded(b)
    tiny = O(ua, ub)

    def pair(i, j):
        t = A(ma[i - 4], mb[j - 4])
        if i == j:
            return t
        return O(t, A(ma[j - 4], mb[i - 4]))

    p16, p20, p24, p28, p25, p30, p35, p36, p42, p49 = [
        pair(i, j) for i in range(4, 8) for j in range(i, 8)
    ]
    # A product of 30 is a tie that rounds to the next exponent.
    hi = O(p30, p35, p36, p42, p49)
    f0 = O(p20, p28, p42)
    f1 = O(p24, p25, p28, p49)
    # At corrected exponent -2, -1 or 0, use the unrounded product.
    n2 = O(p16, p30) ^ 1
    n1 = O(p24, p25, p28, p49)
    n0 = O(p24, p25, p42, p49)
    u, v = a[2:], b[2:]
    fast = "fast" in flags
    if arch in ("wide", "edge"):
        ha, hb = [A(z[1], O(z[0], g.match(z[2:], 0) ^ 1)) for z in (a, b)]
        if "rush" in flags:
            ha, hb = [A(z[1], O(z[0], *z[2:])) for z in (a, b)]
        hi = O(A(ha, mb[0] ^ 1), A(hb, ma[0] ^ 1))
    if arch == "inject":
        q = g.inc(g.add(u, v, tiny ^ 1, fast), hi)
    elif arch in ("wide", "edge"):
        # Use U=ea+eb+1. Negative adjustment occurs only with a zero
        # exponent, hence ea+eb is then a bitwise OR.
        pro = [O(i, j) for i, j in zip(u, v)]
        gen = [A(i, j) for i, j in zip(u, v)]
        xor = [A(i, j ^ 1) for i, j in zip(pro, gen)]
        sums = []
        for i in range(5):
            cin = O(A(*pro[:i]), *(A(gen[k], *pro[k + 1 : i]) for k in range(1, i)))
            sums.append(g.XOR(xor[i], cin))
        top = O(gen[4], A(pro[4], cin))
        over = A(gen[4], cin)
        under = A(pro[4] ^ 1, cin ^ 1)
        mid = A(over ^ 1, under ^ 1)
        full = A(*sums[:4])
        nul = g.match(sums[:4], 0)
        sat = O(over, A(full, top, O(hi, f1)))
        high = O(nan, over, A(full, top, hi))

        low13 = A(under, g.match(sums[:4], 13))
        low14 = A(under, g.match(sums[:4], 14))
        low15 = A(under, full)
        low16 = A(mid, top ^ 1, nul)
        low17 = A(mid, top ^ 1, g.match(sums[:4], 1))
        if arch in ("wide", "edge"):
            low16 = A(pro[4] ^ 1, *xor[:4])
            low15 = A(
                pro[4] ^ 1,
                O(*(A(pro[j] ^ 1, *gen[:j], *xor[j + 1 : 4]) for j in range(4))),
            )
            low17 = O(
                A(xor[4], *(w ^ 1 for w in pro[:4])),
                *(
                    A(gen[j], pro[4] ^ 1, *(w ^ 1 for w in pro[:j]), *xor[j + 1 : 4])
                    for j in range(4)
                ),
            )
            at47 = A(full, top)
            high = O(nan, over, A(at47, hi))
            sat = O(over, A(at47, O(hi, f1)))
        if "rush" in flags:
            # Sum=2**n-2 has a first 00 with 11 below and XOR above.
            def near(k):
                return O(
                    *(A(pro[j] ^ 1, *gen[k:j], *xor[j + 1 : 4]) for j in range(k, 4))
                )

            low13 = A(pro[4] ^ 1, O(A(pro[0] ^ 1, near(1)), A(gen[0], xor[1], near(2))))
            low14 = A(pro[4] ^ 1, xor[0], near(1))
            low15 = A(pro[4] ^ 1, near(0))
            # Only selected with tiny, so one operand exponent is zero.
            low17 = A(pro[4], *(w ^ 1 for w in pro[:4]))
            at47 = O(A(gen[4], near(0)), A(xor[4], *gen[:4]))
            high = O(nan, over, A(at47, hi))
        if "reuse" in flags:
            at47 = A(full, top)
            high = O(nan, over, A(at47, hi))
            low13 = A(under, g.match(sums[:4], 13))
        if "share" in flags:
            f1 = O(A(ma[0], hb), A(mb[0], ha), p25, p49)
            f0 = O(A(ma[0], O(mb[1], mb[3])), A(mb[0], O(ma[1], ma[3])), p42)
        # Decode only the three subnormal diagonals.
        ordinary = O(tiny, hi) ^ 1
        diag0 = O(A(low15, hi), A(low16, ordinary), A(low17, tiny))
        diag1 = O(A(low14, hi), A(low15, ordinary), A(low16, tiny))
        diag2 = O(A(low13, hi), A(low14, ordinary), A(low15, tiny))
        normal = A(valid, mid, low16 ^ 1, A(low17, tiny) ^ 1)
        if "rush" in flags:
            normal = A(valid, under ^ 1, over ^ 1, low16 ^ 1, A(low17, tiny) ^ 1)
        keep = O(normal, A(valid, low16, hi))
        out = [
            O(
                nan,
                A(keep, f0, sat ^ 1),
                A(diag0, n0, valid),
                A(diag1, n1 ^ 1, valid),
                A(diag2, n2, valid),
            ),
            O(high, A(keep, f1), A(diag0, p28 ^ 1, valid), A(diag1, n1, valid)),
        ]
        if arch == "edge":
            # Directly combine normalized mantissa classes with the five
            # possible boundary exponents U=13..17.
            small = A(ha ^ 1, hb ^ 1, p25 ^ 1)
            one13 = A(hi, p30 ^ 1)
            one14 = A(tiny ^ 1, p16 ^ 1, p49 ^ 1)
            one15 = O(A(small, tiny ^ 1), A(tiny, p16 ^ 1), A(ma[3], hb), A(mb[3], ha))
            one16 = O(A(tiny, ha ^ 1, hb ^ 1), A(tiny ^ 1, p24), p25, p42)
            two15 = A(tiny ^ 1, small ^ 1)
            two16 = O(p24, p25, p49, A(small, tiny ^ 1), A(p28, tiny))
            f0ok = O(p20, A(at47 ^ 1, O(p28, p42)))
            if "rush" in flags:
                f0ok = O(p20, at47 ^ 1)
                one13 = O(p35, A(ha, hb))
            if "pack" in flags:
                one15 = O(A(small, tiny ^ 1), A(tiny, p16 ^ 1), p42, p49)
                one16 = O(A(tiny, ha ^ 1, hb ^ 1), A(tiny ^ 1, p24), p25, p42)
                two16 = O(A(f1, p28 ^ 1), A(small, tiny ^ 1), A(p28, tiny))
            out = [
                O(
                    nan,
                    A(normal, f0ok, f0 if "rush" in flags else 1),
                    A(valid, low13, one13),
                    A(valid, low14, one14),
                    A(valid, low15, one15),
                    A(valid, low16, one16),
                    A(low17, tiny, p24),
                ),
                O(
                    high,
                    A(normal, f1),
                    A(low14, p49),
                    A(valid, low15, two15),
                    A(valid, low16, two16),
                    A(low17, tiny, p28 ^ 1),
                ),
            ]
        for i in range(4):
            w = g.XOR(sums[i], A(hi, *sums[:i]))
            rise = (
                A(valid, p28, O(A(low16, tiny ^ 1), A(low17, tiny)))
                if arch == "edge"
                else A(diag0, p28, valid)
            )
            out.append(
                O(
                    high,
                    A(normal, tiny ^ 1, w),
                    A(tiny, valid, pro[4], pro[i]),
                    rise if i == 0 else 0,
                    A(low16, hi, valid) if i == 0 else 0,
                )
            )
        out.extend([O(nan, A(top, valid, tiny ^ 1), A(hi, full, mid, valid)), sign])
        return g, out
    elif arch == "rails":
        base = g.add(u, v, 1, fast)
        q = [
            g.XOR(t, O(A(hi, *base[:i]), A(tiny, *(s ^ 1 for s in base[:i]))))
            for i, t in enumerate(base)
        ] + [A(hi, *base)]
    else:
        raise ValueError(arch)
    # q = E + 16, from 0 through 64. The carry bit represents 64.
    normal = A(valid, g.XOR(q[4], q[5]))
    over = O(A(q[4], q[5]), q[6])
    high = O(nan, over)
    low = A(valid, q[4] ^ 1, q[5] ^ 1, q[1], q[2], q[3])
    below1 = A(low, q[0])
    below2 = A(low, q[0] ^ 1)
    at0 = A(normal, q[5] ^ 1, g.match(q[:4], 0))
    keep = A(normal, at0 ^ 1)
    sat = A(q[5], *q[:4], f1)
    out = [
        O(nan, A(keep, f0, sat ^ 1), A(at0, n0), A(below1, n1 ^ 1), A(below2, n2)),
        O(high, A(keep, f1), A(at0, p28 ^ 1), A(below1, n1)),
    ]
    out += [
        O(high, A(normal, t), A(at0, p28) if i == 0 else 0) for i, t in enumerate(q[:4])
    ]
    out += [O(nan, q[6], A(q[5], valid)), sign]
    return g, out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex246"])
    ap.add_argument("mode")
    ap.add_argument("output")
    p = ap.parse_args()
    g, out = build(p.bench, p.mode)
    print(g.write(p.output, out), [g.depth(y) for y in out])
