"""Bfloat16 unary cores using affine predictors and row-dependent borrow correction."""

import argparse
import heapq
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def join(g, xs, inv=0):
    q = [(g.depth(x), x ^ inv) for x in xs if x != inv]
    if not q:
        return inv
    heapq.heapify(q)
    while len(q) > 1:
        y = g.OR(heapq.heappop(q)[1], heapq.heappop(q)[1])
        heapq.heappush(q, (g.depth(y), y))
    return q[0][1] ^ inv


class Table:
    def __init__(self, g):
        self.g = g
        self.used = set()
        self.lut = lru_cache(None)(self.lut)
        self.cone = lru_cache(None)(self.cone)

    def cone(self, v):
        if v >> 1 <= 16:
            return frozenset()
        a, b = self.g.nodes[(v >> 1) - 17]
        return self.cone(a) | self.cone(b) | {v >> 1}

    def best(self, items, delay):
        return min(
            items,
            key=lambda v: (
                len(self.cone(v) - self.used) + delay * self.g.depth(v),
                self.g.depth(v),
            ),
        )

    def lut(self, x):
        g = self.g
        mask = (1 << (1 << len(x))) - 1
        lib = {0: 0, mask: 1}
        for j, a in enumerate(x):
            t = sum(1 << i for i in range(1 << len(x)) if i >> j & 1)
            lib[t] = a
            lib[t ^ mask] = a ^ 1
        for _ in range(2 if len(x) >= 4 else 3):
            entries = list(lib.items())
            for i, (p, a) in enumerate(entries):
                for q, b in entries[:i]:
                    if p & q not in lib:
                        v = g.AND(a, b)
                        lib[p & q] = v
                        lib[(p & q) ^ mask] = v ^ 1

        @lru_cache(None)
        def get(t):
            if t in lib:
                return lib[t]
            alts = []
            for phase in (0, 1):
                tt = t ^ (mask if phase else 0)
                if tt.bit_count() > 10:
                    continue
                p = tt
                while p:
                    if p in lib and tt ^ p in lib:
                        alts.append(g.OR(lib[p], lib[tt ^ p]) ^ phase)
                    p = (p - 1) & tt
            if not alts:
                for j, y in enumerate(x):
                    lo = hi = 0
                    for i in range(8):
                        n = (i & ((1 << j) - 1)) + ((i >> j) << (j + 1))
                        lo |= ((t >> n) & 1) << i
                        hi |= ((t >> (n + (1 << j))) & 1) << i
                    child = self.lut(x[:j] + x[j + 1 :])
                    alts.append(g.MUX(y, child(hi), child(lo)))
            return self.best(alts, 1)

        return get

    def cover(self, x, vs, delay):
        # Boolean rank cover of the output over a low/high address bipartition.
        # Enumerate row intersections (formal concepts), plus reduced subrectangles.
        g = self.g
        w = 1 << min(4, len(x) // 2)
        k = w.bit_length() - 1
        n = 1 << (len(x) - k)
        a, b = self.lut(tuple(x[:k])), self.lut(tuple(x[k:]))
        full = (1 << (n * w)) - 1
        goal = sum(v << i for i, v in enumerate(vs))

        def rank(v):
            rows = [v >> (i * w) & ((1 << w) - 1) for i in range(n)]
            cols = [
                sum((r >> j & 1) << i for i, r in enumerate(rows)) for j in range(w)
            ]

            def concepts(rows):
                pool = set()
                for r in rows:
                    pool.update([m & r for m in pool])
                    pool.add(r)
                pool.discard(0)
                for p in sorted(pool):
                    h = sum(1 << i for i, r in enumerate(rows) if r & p == p)
                    yield p, h

            pairs = set()
            for p, h in concepts(rows):
                pairs.add((p, h))
                if h.bit_count() > 1:
                    for i in range(n):
                        if h >> i & 1 and rows[i] == p:
                            pairs.add((p, 1 << i))
            for j, h in enumerate(cols):
                if h:
                    pairs.add((1 << j, h))
            base = [
                (sum(p << (i * w) for i in range(n) if h >> i & 1), g.AND(a(p), b(h)))
                for p, h in sorted(pairs)
            ]

            def attempt(cost):
                need = v
                used = set(self.used)
                terms = []
                while need:
                    m, y = max(
                        base,
                        key=lambda item: (
                            (item[0] & need).bit_count()
                            / (
                                1
                                + len(self.cone(item[1]) - used)
                                + cost * (1 << max(0, g.depth(item[1]) - 2))
                            )
                        ),
                    )
                    need &= ~m
                    terms.append((m, y))
                    used.update(self.cone(y))
                covered = 0
                out = []
                for i in range(len(terms) - 1, -1, -1):
                    m, y = terms[i]
                    prev = covered
                    for t, _ in terms[:i]:
                        prev |= t
                    if m & ~prev:
                        covered |= m
                        out.append(y)
                return join(g, out)

            return [attempt(t) for t in (0, 0.25, 1)]

        return self.best(rank(goal) + [v ^ 1 for v in rank(goal ^ full)], delay)

    def column(self, x, vs, delay=1):
        g = self.g
        if len(x) <= 4:
            return self.lut(tuple(x))(sum(v << i for i, v in enumerate(vs)))

        def candidates():
            for k in range(max(1, len(x) - 4), min(4, len(x) - 1) + 1):
                w = 1 << k
                for swap in (False, True):
                    lo, hi = (x[:k], x[k:]) if not swap else (x[-k:], x[:-k])
                    a, b = self.lut(tuple(lo)), self.lut(tuple(hi))
                    masks = defaultdict(int)
                    for i in range(1 << len(hi)):
                        row = sum(
                            vs[(i * w + j) if not swap else (j << len(hi)) + i] << j
                            for j in range(w)
                        )
                        masks[row] |= 1 << i
                    for pol in (0, 1):
                        terms = [g.AND(a(r) ^ pol, b(t)) for r, t in masks.items()]
                        yield join(g, terms) ^ pol

        alts = list(candidates())
        if self.rect and len(x) > 6:
            alts.append(self.cover(x, vs, delay))
        y = self.best(alts, delay)
        self.used.update(self.cone(y))
        return y


def exponent(g, b):
    m, e, s = g.inputs[:7], g.inputs[7:15], g.inputs[15]
    nz = g.OR_n(m)
    anye = g.OR_n(e)
    full = g.AND_n(e)
    nan = g.AND(full, nz)
    if b in ("ex213", "ex215"):
        normal = g.AND_n([s ^ 1, anye, full ^ 1])
        nan = g.OR(g.AND(s, anye), nan)
        sign = g.AND(s, anye ^ 1)
        if b == "ex213":
            ov = g.OR(g.AND(s, anye), full)
            raw = [
                g.XOR(e[j + 1], g.OR_n(e[: j + 1]) ^ 1) ^ int(j == 6) for j in range(7)
            ]
            raw.append(g.AND(e[7], g.OR_n(e[:7])))
            exp = [g.OR(ov, g.AND(x, anye)) for x in raw]
        else:
            # 126 - floor((e-127)/2), increment for an exact power of two.
            ov = g.OR(nan, anye ^ 1)
            # 190 - ceil(e/2) + (odd & !nz) = ~((e>>1)+65+(e0&nz))
            u = g.AND(e[0], nz)
            raw = [g.XNOR(e[1], u ^ 1)]
            c = g.OR(u, e[1])
            for j in range(1, 7):
                raw.append(g.XNOR(e[j + 1], c) ^ (j == 6))
                if j != 6:
                    c = g.AND(g.OR(u, e[1]), g.AND_n(e[2 : j + 2]))
            raw.append(g.AND(e[7] ^ 1, c ^ 1))
            exp = [g.OR(ov, g.AND(x, full ^ 1)) for x in raw]
        return normal, nan, exp + [sign]
    if b == "ex214":
        a = g.OR(m[6], g.AND(g.AND(m[5], m[4]), g.OR(m[3], g.AND(m[2], m[1]))))
        # e = 63 and 190 straddle the two clamp boundaries.
        low = g.AND_n([e[7] ^ 1, e[6] ^ 1])
        mid = g.XOR(e[6], e[7])
        normal = g.OR(
            g.AND(mid, g.AND_n([e[7]] + e[1:6]) ^ 1), g.AND_n([low, nz, g.AND_n(e[:6])])
        )
        ov = g.OR(nan, g.AND(low, g.AND(nz, g.AND_n(e[:6])) ^ 1))
        edge = g.AND_n([e[7], e[6] ^ 1, g.AND_n(e[1:6]), e[0] ^ 1, nz ^ 1])
        out = [g.OR_n([ov, edge, g.AND(normal, g.OR(nz ^ 1, a))])]
        for j in range(7):
            carry = a ^ 1 if not j else g.AND(g.OR(a, e[0]), g.AND_n(e[1:j]))
            out.append(g.OR(ov, g.AND(normal, g.XOR(e[j], carry) ^ (j != 6))))
        return normal, nan, out + [0]
    if b == "ex212":
        t = g.OR(
            m[6], g.AND(g.AND(m[5], m[4]), g.OR(m[3], g.AND(m[2], g.OR(m[1], m[0]))))
        )
        ov = g.AND(e[7], g.OR(e[6], g.AND_n(e[:6])))
        normal = g.AND(g.XOR(e[6], e[7]), ov ^ 1)
        raw = [t ^ 1] + [
            g.XOR(e[j], g.AND(t, g.AND_n(e[:j]))) ^ (j == 6) for j in range(7)
        ]
        return normal, nan, [g.OR(ov, g.AND(normal, v)) for v in raw] + [0]
    if b == "ex211":
        normal = g.AND(anye, g.AND_n(e[1:]) ^ 1)
        normal = g.AND(normal, g.AND(g.AND_n(e[2:]), e[0]) ^ 1)
        ov = g.OR(nan, anye ^ 1)
        raw = [g.XOR(e[0], nz)]
        first = g.OR(e[0], nz)
        for j in range(1, 8):
            raw.append(g.XNOR(e[j], g.AND(first, g.AND_n(e[1:j]))))
        return (
            normal,
            nan,
            [g.OR(ov, g.AND(g.AND_n(e[1:]) ^ 1, v)) for v in raw] + [g.AND(s, nan ^ 1)],
        )
    raise ValueError(b)


def biased(g, tab, x, values, delay, reverse, fast):
    # In sqrt, 8 samples per row of d=(x>>1)-y span at most two
    # successive increments. Fold the rare second increment into the
    # 4-bit coefficient table and pass the other as the borrow input.
    square = len(x) == 7
    # In the square, y = 2*x + d (mod 128) with d in [0,22].
    # Apply the same subtractor to the complemented predicted output.
    shift = 2 if square else 3
    width = 1 << shift
    err = [(v - 2 * i) % 128 if square else (i >> 1) - v for i, v in enumerate(values)]
    rows = [err[i : i + width] for i in range(0, len(err), width)]
    base = [max(max(r) - 1, 0) if reverse else min(r) for r in rows]
    step = -1 if reverse else 1
    assert all(max(r) - min(r) <= 2 for r in rows)
    extra = [
        int((d < base[i >> shift]) if reverse else (d > base[i >> shift] + 1))
        for i, d in enumerate(err)
    ]
    fix = [int(d > base[i >> shift]) for i, d in enumerate(err)]
    cx = initial = tab.column(x, fix, delay)
    coeff = []
    for j in range(5 if square else 4):
        a = tab.column(x[shift:], [(d >> j) & 1 for d in base], delay)
        col = [
            int(extra[i] and ((base[i >> shift] ^ (base[i >> shift] + step)) >> j & 1))
            for i in range(len(err))
        ]
        if any(col):
            c = tab.column(x, col, delay)
            a = g.XOR(a, c)
        coeff.append(a)
    p = [1] + [a ^ 1 for a in x[:6]] if square else x[1:]
    q = coeff + [0] * (7 - len(coeff))
    out = []
    gen = [g.AND(a ^ 1, b) for a, b in zip(p, q)]
    prop = [g.OR(a ^ 1, b) for a, b in zip(p, q)]
    for j in range(7):
        if fast and j:
            cx = join(
                g,
                [join(g, [gen[i]] + prop[i + 1 : j], 1) for i in range(j)]
                + [join(g, [initial] + prop[:j], 1)],
            )
        out.append(g.XOR(g.XOR(p[j], q[j]), cx) ^ square)
        cx = g.OR(gen[j], g.AND(cx, prop[j]))
    return out


def core(g, x, values, k, delay, rect):
    tab = Table(g)
    tab.rect = rect

    def bits(vals, j):
        return [(v >> j) & 1 for v in vals]

    if k >= 8:
        return biased(g, tab, x, values, delay, k >= 10, k % 2)
    if not k:
        return [tab.column(x, bits(values, j), delay) for j in range(7)]
    # Round the input down to a power-of-two lattice. Represent the residual modulo 128.
    pred = [i >> 1 for i in range(len(values))]
    err = [p - v for p, v in zip(pred, values)]
    if max(err) > 15 or min(err) < 0:
        raise ValueError("predictor not applicable")
    out = []
    for j in range(k):
        out.append(tab.column(x, bits(values, j), delay))
    borrow = [
        int((p & ((1 << k) - 1)) < (d & ((1 << k) - 1))) for p, d in zip(pred, err)
    ]
    c = tab.column(x, borrow, delay) if k else 0
    for j in range(k, 7):
        v = tab.column(x, bits(err, j), delay)
        a = x[j + 1]
        out.append(g.XOR(g.XOR(a, v), c))
        c = g.MAJ(a ^ 1, v, c)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex211", "ex212", "ex213", "ex214", "ex215"])
    ap.add_argument("out")
    ap.add_argument(
        "--cut",
        type=int,
        choices=[0, 1, 2, 3, 8, 9, 10, 11],
        default=0,
        help="0 for direct, 1-3 for split sqrt, 8/9 for lower bias, 10/11 for upper bias. Odd bias modes use parallel borrow.",
    )
    ap.add_argument(
        "--rect",
        action="store_true",
        help="Also try overlapping Boolean rectangles at each output",
    )
    ap.add_argument(
        "--delay",
        type=int,
        default=1,
        help="Relative cost of an additional logic level",
    )
    a = ap.parse_args()
    if a.cut and not (a.bench == "ex213" or a.bench == "ex212" and a.cut >= 8):
        ap.error("use cut 1-3 with ex213 or 8-11 with ex212 and ex213")
    g = AIG(16)
    x = g.inputs[:7] + ([g.inputs[7] ^ 1] if a.bench in ("ex213", "ex215") else [])
    f = __import__(a.bench).f
    vals = [
        f(127 * 128 + (i % 128) - 128 * (i // 128)) % 128 for i in range(1 << len(x))
    ]
    normal, nan, tail = exponent(g, a.bench)
    m = core(g, x, vals, a.cut, a.delay, a.rect)
    mo = [g.AND(v, normal) for v in m]
    mo[-1] = g.OR(mo[-1], nan)
    print(a.out, g.write(a.out, mo + tail), [g.depth(y) for y in mo + tail])


if __name__ == "__main__":
    main()
