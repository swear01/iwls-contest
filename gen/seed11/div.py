#!/usr/bin/env python3
"""Generate unsigned quotient A/B (all ones at B=0) as rectangle covers.

Usage: python gen/seed11/div.py 5 Cage/base output.aig

Cage/base uses negative columns at widths 4 and 5. Plate/quarter uses
positive columns and two comparisons plus a triangular correction for
large denominators. Tile/quarter expands the same columns by row before
combining them. The rows variant synthesizes individual high-row masks.
"""

import argparse
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


class Div(AIG):
    def both(self, *vs):
        q = list(dict.fromkeys(v for v in vs if v != 1))
        if 0 in q:
            return 0
        while len(q) > 1:
            q.sort(key=self.depth)
            q.append(self.AND(q.pop(0), q.pop(0)))
        return q[0] if q else 1

    def any(self, *vs):
        return self.both(*(v ^ 1 for v in vs)) ^ 1

    def eq(self, x, v):
        return self.both(*(p ^ 1 ^ (v >> i & 1) for i, p in enumerate(x)))

    def lt(self, a, b):
        return self.any(
            *(
                self.both(
                    p ^ 1,
                    q,
                    *(self.OR(u ^ 1, v) for u, v in zip(a[i + 1 :], b[i + 1 :])),
                )
                for i, (p, q) in enumerate(zip(a, b))
            )
        )

    def lib(self, a):
        f = (1 << (1 << len(a))) - 1
        x = {
            sum((i >> j & 1) << i for i in range(1 << len(a))): (p, 0)
            for j, p in enumerate(a)
        }
        x.update({f ^ k: (p ^ 1, 0) for k, (p, _) in x.items()})
        x[0] = (0, 0)
        x[f] = (1, 0)
        for _ in range(3):
            items = list(x.items())
            for i, (p, c) in items:
                for j, (q, d) in items:
                    if j >= i:
                        continue
                    if i & j not in x:
                        v = self.AND(p, q)
                        x[i & j] = (v, c + d + 1)
                        x[f ^ (i & j)] = (v ^ 1, c + d + 1)
        return x

    def exceptional(self, pins):
        """Five-bit negative columns. A<B has already been covered.

        A depth-three truth library gives each column one to three
        implicants. The three for divisor 3 are separately gated.
        """
        a, b, c, d, e = pins
        x, y = self.both, self.any
        parity = self.XOR(c, e)
        return {
            3: [
                x(b, x(a, d) ^ 1, parity),
                x(x(a, c ^ 1, e ^ 1) ^ 1, x(b ^ 1, d), x(c, e) ^ 1),
                x(y(a ^ 1, d), y(b ^ 1, d), y(b, d ^ 1), x(c, e)),
            ],
            5: [
                x(y(x(c, e ^ 1) ^ 1, x(a ^ 1, d)), y(b, d ^ 1), y(c, e ^ 1)),
                x(y(a ^ 1, c), x(b ^ 1, d), parity),
            ],
            6: [y(x(y(b ^ 1, d), c ^ 1, e), x(c, d, y(b ^ 1, e ^ 1)))],
            7: [x(y(x(c, d ^ 1) ^ 1, x(a ^ 1, b ^ 1)), y(c, d ^ 1), y(b, e))],
            9: [x(b, d ^ 1), x(e, x(a, b) ^ 1, self.XOR(c, d))],
            10: [y(x(c, d ^ 1), x(y(b ^ 1, c ^ 1), d, e))],
        }

    def generate(self, n, arch):
        A, B = self.inputs[:n], self.inputs[n:]
        outputs = []

        @lru_cache(None)
        def lib(a):
            return self.lib(a)

        @lru_cache(None)
        def fit(a, on, off):
            if not on:
                return 0
            if not off:
                return 1
            for j, pin in enumerate(a):
                val = sum((i >> j & 1) << i for i in range(1 << len(a)))
                if not (on & ~val or off & val):
                    return pin
                if not (off & ~val or on & val):
                    return pin ^ 1
            if len(a) <= 4:
                db = lib(a)

                for k, (v, _) in db.items():
                    if k & on == on and k & off == 0:
                        return v
                for k, (v, _) in db.items():
                    if not k & off and (on & ~k) in db:
                        return self.OR(v, db[on & ~k][0])
                    if not k & on and (off & ~k) in db:
                        return self.OR(v, db[off & ~k][0]) ^ 1
            mask = (1 << (1 << (len(a) - 1))) - 1
            lo = fit(a[:-1], on & mask, off & mask)
            hi = fit(a[:-1], on >> (1 << (len(a) - 1)), off >> (1 << (len(a) - 1)))
            return self.MUX(a[-1], hi, lo)

        for j in range(n):
            a = A[j:]
            m = len(a)
            b = B[:m]
            upper = self.any(*B[m:])
            if m <= 2:
                outputs.append(
                    self.both(upper ^ 1, *(self.OR(u, v ^ 1) for u, v in zip(a, b)))
                )
                continue
            if m == 3:
                small = self.both(*(self.OR(u, v ^ 1) for u, v in zip(a[:2], b[:2])))
                three = self.any(
                    self.both(a[2] ^ 1, a[1], a[0]), self.both(a[2], a[1] ^ 1)
                )
                low = self.both(upper ^ 1, b[2] ^ 1, self.AND(*b[:2]) ^ 1, small)
                mid = self.both(upper ^ 1, b[2] ^ 1, *b[:2], three)
                high = self.both(upper ^ 1, b[2], a[2], self.lt(a[:2], b[:2]) ^ 1)
                outputs.append(self.any(high, low, mid))
                continue
            if m >= 6 or arch != "Cage/base":
                ins = [self.eq(B, 0)]
                cut = 1 << (m - 2)
                above = self.lt(a, b) ^ 1
                below = self.lt(a[1:], b[:-1])
                third = []
                for offset in range(((1 << m) - 1) // 3 - cut + 1):
                    three = [(3 * offset >> k) & 1 for k in range(m - 2)]
                    third.append(
                        self.both(self.eq(b[:-2], offset), self.lt(a[:-2], three) ^ 1)
                    )
                ins.append(
                    self.both(
                        upper ^ 1, self.OR(b[-1], b[-2]), above, self.OR(b[-1], below)
                    )
                )
                ins.append(
                    self.both(
                        upper ^ 1, b[-1] ^ 1, b[-2], a[-1], a[-2], self.any(*third)
                    )
                )
                for d in range(1, cut):
                    drop = (d & -d).bit_length() - 1
                    pins = tuple(a[drop:])
                    odd = d >> drop
                    h = min(4, len(pins))
                    rects = {}
                    for base in range(1 << (len(pins) - h)):
                        on = sum(
                            (((i + (base << h)) // odd) & 1) << i for i in range(1 << h)
                        )
                        if not on:
                            continue
                        v = fit(pins[:h], on, ((1 << (1 << h)) - 1) ^ on)
                        rects.setdefault(v, []).append(base)
                    for col, bases in rects.items():
                        high = pins[h:]
                        if arch.endswith("rows"):
                            truth = sum(1 << x for x in bases)
                            rects[col] = [
                                fit(high, truth, ((1 << (1 << len(high))) - 1) ^ truth)
                            ]
                        else:
                            rects[col] = [self.eq(high, x) for x in bases]
                    sel = self.eq(B, d)
                    if arch.startswith("Tile"):
                        ins.extend(
                            self.both(sel, v, self.any(*mask))
                            for v, mask in rects.items()
                        )
                    else:
                        ins.append(
                            self.both(
                                sel,
                                self.any(
                                    *(
                                        self.both(v, self.any(*mask))
                                        for v, mask in rects.items()
                                    )
                                ),
                            )
                        )
                outputs.append(self.any(*ins))
                continue
            neg = [upper] + [
                self.both(
                    p ^ 1,
                    q,
                    *(self.OR(u ^ 1, v) for u, v in zip(a[i + 1 :], b[i + 1 :])),
                )
                for i, (p, q) in enumerate(zip(a, b))
            ]
            if m == 5:
                neg = [
                    upper,
                    self.lt(a[2:], b[2:]),
                    self.both(
                        self.lt(a[:2], b[:2]),
                        *(self.OR(u ^ 1, v) for u, v in zip(a[2:], b[2:])),
                    ),
                ]
            cutoff = (1 << m) // 3 + 1
            if m >= 3:
                bound = [(cutoff >> i) & 1 for i in range(m - 2)]
                neg.append(
                    self.both(
                        b[-1] ^ 1,
                        b[-2],
                        a[-1],
                        self.lt(a[1:-1], b[:-2]) ^ 1,
                        self.lt(b[:-2], bound) ^ 1,
                    )
                )
            for d in range(1, cutoff):
                on = sum((not (i // d & 1)) << i for i in range(d, 1 << m))
                off = sum((i // d & 1) << i for i in range(d, 1 << m))
                if m == 5 and d not in (1, 2, 4, 8):
                    terms = self.exceptional(a)[d]
                    if d == 3:
                        neg.extend(self.both(self.eq(b, d), term) for term in terms)
                        continue
                    v = self.any(*terms)
                else:
                    v = fit(tuple(a), on, off)
                neg.append(
                    self.both(v, *(p ^ 1 ^ (d >> i & 1) for i, p in enumerate(b)))
                )

            outputs.append(self.any(*neg) ^ 1)
        return outputs


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("n", type=int, choices=range(4, 9))
    ap.add_argument(
        "arch",
        choices=(
            "Cage/base",
            "Plate/quarter",
            "Plate/rows",
            "Tile/quarter",
            "Tile/rows",
        ),
    )
    ap.add_argument("output")
    args = ap.parse_args()
    g = Div(2 * args.n)
    out = g.generate(args.n, args.arch)
    print(g.write(args.output, out), [g.depth(v) for v in out])
