"""Bfloat16 powers via bounded-depth Boolean rectangle covers and exponent carry sets."""

import argparse
import heapq
import itertools
import sys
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


def bank(g, x, depth=3):
    n = 1 << len(x)
    mask = (1 << n) - 1
    lib = {0: 0, mask: 1}
    for j, b in enumerate(x):
        t = sum(1 << i for i in range(n) if i >> j & 1)
        lib[t], lib[t ^ mask] = b, b ^ 1
    for _ in range(depth):
        pairs = list(lib.items())
        for i, (p, a) in enumerate(pairs):
            for r, b in pairs[:i]:
                y = p & r
                if y not in lib:
                    lit = g.AND(a, b)
                    lib[y], lib[mask ^ y] = lit, lit ^ 1

    @lru_cache(None)
    def get(t):
        if t in lib:
            return lib[t]
        inv = t.bit_count() > n // 2
        r = t ^ (mask if inv else 0)
        p = r
        while p:
            if p in lib and p ^ r in lib:
                return g.OR(lib[p], lib[p ^ r]) ^ inv
            p = (p - 1) & r
        return join(g, [lib[1 << i] for i in range(n) if r >> i & 1]) ^ inv

    return get, lib


def partial(g, x, vals, order):
    rows = [sum(((i >> j) & 1) << b for j, b in enumerate(order)) for i in range(128)]
    a, _ = bank(g, [x[i] for i in order[:3]])
    b, bl = bank(g, [x[i] for i in order[3:]], 2)

    @lru_cache(None)
    def pieces(t):
        return [r for r in bl if r and r & t == r]

    @lru_cache(None)
    def scatter(t):
        return sum(1 << rows[i] for i in range(128) if t >> i & 1)

    def cover(v):
        terms = {}
        for p in range(1, 256):
            t = sum(1 << j for j in range(16) if v >> (8 * j) & p == p)
            if t == 0:
                continue
            for r in pieces(t) + [t]:
                mask = sum(p << (8 * j) for j in range(16) if r >> j & 1)
                lit = g.AND(a(p), b(r))
                terms[scatter(mask)] = lit
        return terms

    for j in range(7):
        v = sum((vals[r] >> j & 1) << i for i, r in enumerate(rows))
        yield cover(v), cover(v ^ ((1 << 128) - 1))


def mantissa(g, x, vals, num, compact):
    orders = [
        bits + tuple(i for i in range(7) if i not in bits)
        for bits in itertools.combinations(range(7), 3)
    ]
    orders.sort(key=lambda v: sum((1 << i) for i in v[:3]) % 17)
    orders.insert(0, orders.pop(orders.index(tuple(range(7)))))
    tools = [partial(g, x, vals, order) for order in orders[:num]]
    used = set()

    def cone(v):
        v >>= 1
        if v <= 16 or v in used:
            return set()
        p, q = g.nodes[v - 17]
        return {v} | cone(p) | cone(q)

    def cover(v, banks, cost):
        terms = {}
        for d in banks:
            for m, h in d.items():
                if m not in terms or g.depth(terms[m]) > g.depth(h):
                    terms[m] = h
        cand = [(m, h, 1 << g.depth(h), len(cone(h)) + 1) for m, h in terms.items()]
        need = v
        ans = []
        while need:
            m, h, _w, _ = max(
                cand, key=lambda a: (a[0] & need).bit_count() / (a[2] + cost * a[3])
            )
            need &= ~m
            ans.append(h)
        return join(g, ans)

    out = []
    for j, options in enumerate(zip(*tools)):
        v = sum((z >> j & 1) << i for i, z in enumerate(vals))
        choices = []
        for cost in (compact, 0.0, 1.0, 3.0, -0.18):
            choices.extend(
                [
                    cover(v, [a for a, b in options], cost),
                    cover(((1 << 128) - 1) ^ v, [b for a, b in options], cost) ^ 1,
                ]
            )
            if min(map(g.depth, choices)) <= (6 if j == 6 else 7):
                break
        best = min(choices, key=lambda y: (g.depth(y), len(cone(y))))
        used.update(cone(best))
        out.append(best)
    return out


def split(g, left, right, matrix, extra=None):
    # Minimize total Kraft weight of a disjunctive cover of the 16 x k matrix.
    n = len(matrix[0])
    full = (1 << n) - 1

    def cover(inv):
        vals = [sum((bit ^ inv) << j for j, bit in enumerate(row)) for row in matrix]
        targ = sum(v << (n * i) for i, v in enumerate(vals))
        terms = []
        for mask in range(1, full + 1):
            rows = [i for i, v in enumerate(vals) if v & mask == mask]
            if not rows:
                continue
            t = g.AND(left(sum(1 << i for i in rows)), right(mask))
            terms.append((sum(mask << (n * i) for i in rows), t, 1 << g.depth(t)))

        @lru_cache(None)
        def rec(r):
            if not r:
                return (0, ())
            x = r & -r
            return min(
                (w + sub[0], (h,) + sub[1])
                for m, h, w in terms
                if m & x
                for sub in [rec(r & ~m)]
            )

        weight, ts = rec(targ)
        return weight, len(ts), join(g, ts) ^ inv, ts

    if extra:
        ov, under = extra
        return min(
            [
                g.AND(under ^ 1, join(g, [*cover(0)[3], ov])),
                g.OR(ov, join(g, [*cover(1)[3], under]) ^ 1),
            ],
            key=g.depth,
        )
    return min(cover(0), cover(1))[2]


def exponent(g, bench):
    m, e = g.inputs[:7], g.inputs[7:15]
    nz = join(g, m)
    nan = g.AND(nz, g.AND_n(e))
    inv = bench != "ex216"
    square = bench == "ex214"

    def ge(t):
        terms = []
        for j, y in enumerate(m):
            if not t >> j & 1:
                terms.append(
                    g.AND_n([y] + [w for z, w in enumerate(m) if z > j and t >> z & 1])
                )
        terms.append(g.AND_n([w for z, w in enumerate(m) if t >> z & 1]))
        return join(g, terms)

    a = ge(34)
    b = g.AND(m[6], g.OR(g.OR(m[4], m[5]), g.AND(m[3], m[2])))
    inner = g.OR(
        g.AND(g.AND(m[6] ^ 1, m[5]), join(g, m[1:5])),
        g.AND(m[6], g.AND(g.OR(m[4], m[5]) ^ 1, g.AND(m[2], m[3]) ^ 1)),
    )
    first = g.OR(
        g.AND(g.AND(m[6] ^ 1, m[5] ^ 1), join(g, m[:5])),
        g.AND(g.AND(m[6] ^ 1, m[5]), join(g, m[1:5]) ^ 1),
    )

    if square:
        gates = [
            1,
            nz,
            g.OR(m[6], g.AND(g.AND(m[5], m[4]), g.OR(m[3], g.AND(m[2], m[1])))),
            0,
        ]
    else:
        gates = [1] + ([nz] if inv else []) + [a, b, 0]
    count = len(gates) - 1

    def cls(t):
        if t == (1 << count) - 1:
            return 1
        if not square:
            if t == (2 << inv):
                return inner
            if t == ((1 << count) - 1) ^ (2 << inv):
                return inner ^ 1
            if inv and t == 2:
                return first
            if inv and t == 13:
                return first ^ 1
        terms = []
        for k, group in itertools.groupby(range(count), key=lambda i: t >> i & 1):
            if k:
                r = list(group)
                terms.append(g.AND(gates[r[0]], gates[r[-1] + 1] ^ 1))
        return join(g, terms)

    low, _ = bank(g, e[:4])
    high, _ = bank(g, e[4:])

    def le(k):
        h = k // 16
        return g.OR(
            high((1 << h) - 1), g.AND(high(1 << h), low((1 << (1 + k % 16)) - 1))
        )

    def eq(k):
        return g.AND(high(1 << (k >> 4)), low(1 << (k % 16)))

    if square:
        # F=381-2e-t, complement equals 2e -126 + t
        normal = join(
            g, [g.AND(le(63) ^ 1, le(189)), g.AND(eq(63), nz), g.AND(eq(190), nz ^ 1)]
        )
        ov = join(g, [le(62), g.AND(eq(63), nz ^ 1), nan])
        offset = 130
        scale = 2
    elif inv:
        # m=0 vanishes on the entire fraction path, including binade 169.
        end = join(
            g,
            [
                g.AND(e[7], e[6]),
                g.AND_n([e[7], e[5], e[4]]),
                g.AND(g.AND_n([e[7], e[5], e[3]]), join(g, e[:3])),
            ],
        )
        start = join(
            g, [e[7], g.AND(e[6], e[5]), g.AND(g.AND(e[6], e[4]), g.OR(e[3], e[2]))]
        )
        normal = join(g, [start ^ 1, end, g.AND(eq(84), a ^ 1)]) ^ 1
        ov = join(g, [le(83), g.AND(eq(84), a ^ 1), nan])
        offset = 3
        scale = 3
    else:
        normal = join(g, [le(84), le(169) ^ 1, g.AND(eq(169), b)]) ^ 1
        ov = le(169) ^ 1
        offset = 2
        scale = 3

    def mat(fn):
        return [
            [int(fn(scale * i + (offset % 16) + j)) for j in range(count)]
            for i in range(16)
        ]

    def carry(mask):
        return split(g, low, cls, mat(lambda v: mask >> (v // 16) & 1))

    carry = lru_cache(None)(carry)
    out = []
    if square:
        masked = g.AND(g.XOR(e[7], e[6]), g.AND_n([e[7]] + e[1:6]) ^ 1)
        out = [
            join(
                g,
                [
                    ov,
                    g.AND(masked, g.XNOR(nz, gates[2])),
                    g.AND(eq(190), nz ^ 1),
                    g.AND(eq(63), gates[2]),
                ],
            )
        ]
        for j in range(7):
            borrow = (
                gates[2] ^ 1
                if j == 0
                else g.AND(
                    g.OR(
                        g.OR(e[0], m[6]),
                        g.AND(g.AND(m[5], m[4]), g.OR(m[3], g.AND(m[2], m[1]))),
                    ),
                    g.AND_n(e[1:j]),
                )
            )
            z = e[j] ^ int(j != 6)
            out.append(
                join(
                    g,
                    [
                        ov,
                        g.AND(eq(63), gates[2] ^ 1) if j == 0 else eq(63),
                        g.AND(g.AND(z, masked), borrow ^ 1),
                        g.AND(g.AND(z ^ 1, masked), borrow),
                    ],
                )
            )
        return normal, nan, out + [0]
    for j in range(4):
        v = split(g, low, cls, mat(lambda v, j=j: (v >> j & 1) ^ inv))
        under = le(84) if not inv else g.OR(le(169) ^ 1, g.AND(eq(169), nz))
        choices = [g.OR(ov, g.AND(under ^ 1, v)), g.AND(under ^ 1, g.OR(ov, v))]
        for pol in range(2):
            terms = []
            for i in range(count):
                mask = sum(
                    1 << k
                    for k in range(16)
                    if ((3 * k + offset + i) >> j & 1) ^ inv ^ pol
                )
                terms.append(
                    g.AND(g.AND(cls(1 << i), ov ^ 1 if pol else under ^ 1), low(mask))
                )
            choices.append(join(g, terms + ([under] if pol else [ov])) ^ pol)
        if inv:
            terms = [start ^ 1, nan, g.AND(eq(84), nz ^ 1)]
            if not j:
                terms.append(g.AND(eq(169), nz ^ 1))
            for i in range(count):
                mask = sum(
                    1 << k for k in range(16) if ((3 * k + offset + i) >> j & 1) ^ inv
                )
                terms.append(join(g, [cls(1 << i), end ^ 1, low(mask)], 1))
            if j == 3:
                for i in (0, 3):
                    mask = sum(
                        1 << k for k in range(16) if (3 * k + offset + i) & 8 == 0
                    )
                    terms[3 + i] = join(
                        g,
                        [
                            low(mask),
                            cls(1 << i),
                            g.AND(e[7], e[6]) ^ 1,
                            g.AND(g.AND(e[7], e[5]), g.OR(e[4], e[3])) ^ 1,
                        ],
                        1,
                    )
            choices.append(join(g, terms))
        out.append(min(choices, key=g.depth))

    def direct(j, pol):
        terms = []

        def pattern(y):
            return sum(
                (
                    (
                        (
                            (
                                min(
                                    255,
                                    max(
                                        0,
                                        (508 - 3 * y - i) if inv else (3 * y - 254 + i),
                                    ),
                                )
                                >> j
                            )
                            & 1
                        )
                        ^ pol
                    )
                    << i
                )
                for i in range(count)
            )

        mapping = {}
        for l in range(16):
            rows = {}
            for h in range(16):
                q = pattern(16 * h + l)
                if q:
                    rows[q] = rows.get(q, 0) | (1 << h)
            for t, r in rows.items():
                mapping[t, r] = mapping.get((t, r), 0) | (1 << l)
        for (t, r), l in mapping.items():
            if inv and not pol and j == 4 and r == 0x1F and t == 15:
                terms.append(high(r))
                continue
            hsig = high(r)
            if inv and not pol and t != 15:
                free = sum(
                    1 << h
                    for h in range(16)
                    if not r >> h & 1
                    and all(
                        pattern(16 * h + i) & t == t for i in range(16) if l >> i & 1
                    )
                )
                opts = []
                u = free
                while u:
                    opts.append(high(r | u))
                    u = (u - 1) & free
                hsig = min([hsig] + opts, key=g.depth)
            if inv and j == 4 and not pol and t == 14 and r == 0x280:
                terms.append(
                    join(
                        g,
                        [low(l), e[4], g.OR(e[7] ^ 1, g.AND(e[6] ^ 1, e[5] ^ 1)), nz],
                        1,
                    )
                )
                continue
            if inv and j == 4 and not pol and t == 8 and r == 0x2A0:
                terms.append(
                    join(
                        g,
                        [
                            low(l),
                            e[4],
                            g.OR(e[7] ^ 1, g.AND(e[6] ^ 1, e[5] ^ 1)),
                            m[6],
                            g.OR(g.OR(m[5], m[4]), g.AND(m[3], m[2])),
                        ],
                        1,
                    )
                )
            else:
                terms.append(join(g, [low(l), hsig, cls(t)], 1))
        if inv and not pol:
            terms.append(nan)
        z = join(g, terms) ^ pol
        if inv and pol:
            z = g.OR(z, nan)
        return z

    for j in range(4):
        matrix = [
            [
                (min(15, max(0, scale * i + c - 16)) >> j & 1) ^ inv
                for c in range(scale + 1)
            ]
            for i in range(16)
        ]
        v = split(g, high, carry, matrix)
        alt = split(g, high, carry, matrix, (nan, 0)) if inv else v
        out.append(
            min(
                [g.OR(nan, v) if inv else v, direct(j + 4, 0), direct(j + 4, 1), alt],
                key=g.depth,
            )
        )
    return normal, nan, out + [0 if square else g.AND(g.inputs[-1], nan ^ 1)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex214", "ex216", "ex218"])
    ap.add_argument("out")
    ap.add_argument("--layouts", type=int, default=10)
    ap.add_argument("--area", type=float, default=0.3)
    args = ap.parse_args()
    g = AIG(16)
    normal, nan, tail = exponent(g, args.bench)
    print("exp", g.depth(normal), [g.depth(v) for v in tail], flush=True)
    ref = __import__(args.bench).f
    m = mantissa(
        g, g.inputs[:7], [ref(16256 + i) for i in range(128)], args.layouts, args.area
    )
    out = [g.AND(normal, t) for t in m]
    out[-1] = g.OR(nan, out[-1])
    print("frac", [g.depth(v) for v in out], g.write(args.out, out + tail))


if __name__ == "__main__":
    main()
