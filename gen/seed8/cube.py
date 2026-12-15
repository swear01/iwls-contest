#!/usr/bin/env python3
"""Cube and inverse cube. Build shallow cofactor banks or interpolated cores."""

import argparse
import heapq
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def tree(g, xs):
    q = [(g.depth(x), x) for x in xs if x]
    if not q:
        return 0
    heapq.heapify(q)
    while len(q) > 1:
        a, b = heapq.heappop(q)[1], heapq.heappop(q)[1]
        y = g.OR(a, b)
        heapq.heappush(q, (g.depth(y), y))
    return q[0][1]


def decode(g, x):
    if not x:
        return [1]
    if len(x) == 1:
        return [x[0] ^ 1, x[0]]
    k = len(x) // 2
    lo = decode(g, x[:k])
    return [g.AND(a, b) for a in decode(g, x[k:]) for b in lo]


def tiny(g, x):
    """Minimum-depth truth DAG on up to three consecutive inputs."""
    n = 1 << len(x)
    allbits = (1 << n) - 1
    lib = {0: 0, allbits: 1}
    for j, v in enumerate(x):
        p = sum(((i >> j) & 1) << i for i in range(n))
        lib[p], lib[p ^ allbits] = v, v ^ 1
    while len(lib) <= allbits:
        pairs = list(lib.items())
        for a, v in pairs:
            for b, w in pairs:
                if a & b not in lib:
                    y = g.AND(v, w)
                    lib[a & b], lib[(a & b) ^ allbits] = y, y ^ 1
    return lib


def table(g, x, vals, width, k, shallow=False):
    bits = min(k, len(x))
    q = 1 << bits
    lib = tiny(g, x[: min(bits, 3)])
    sel = decode(g, x[bits:])

    def low(v):
        if v in lib and bits <= 3:
            return lib[v]
        if v >> 15:
            return low(v ^ 65535) ^ 1
        if v & 128:
            return g.AND(g.OR(x[3], lib[v & 255]), g.OR(x[3] ^ 1, lib[v >> 8]))
        return g.MUX(x[3], lib[v >> 8], lib[v & 255])

    out = []
    for j in range(width):
        groups = defaultdict(list)
        for i, s in enumerate(sel):
            v = sum((vals[q * i + t] >> j & 1) << t for t in range(q))
            if v:
                groups[v].append(i)
        if not shallow:
            out.append(
                tree(
                    g,
                    [
                        g.AND(tree(g, [sel[i] for i in row]), low(v))
                        for v, row in groups.items()
                    ],
                )
            )
            continue

        def cover(row):
            row = set(row)
            work = []
            while row:
                i = min(row)
                row.remove(i)
                for b in range(len(x) - bits):
                    if i ^ (1 << b) in row:
                        row.remove(i ^ (1 << b))
                        work.append(
                            g.AND_n(
                                [
                                    y ^ (1 - (i >> j & 1))
                                    for j, y in enumerate(x[bits:])
                                    if j != b
                                ]
                            )
                        )
                        break
                else:
                    work.append(sel[i])
            return work

        def result(complement, j=j):
            groups = defaultdict(list)
            for i, s in enumerate(sel):
                v = sum(
                    ((vals[q * i + t] >> j & 1) ^ complement) << t for t in range(q)
                )
                if v:
                    groups[v].append(i)
            terms = []
            for v, row in groups.items():
                y = low(v)
                work = cover(row)
                while work:
                    n = 1 << (len(work).bit_length() - 1)
                    if (len(work) - n) * 2 >= n and g.depth(y) > g.depth(
                        work[0]
                    ) + n.bit_length() - 1:
                        n = len(work)
                    terms.append(g.AND(tree(g, work[:n]), y))
                    del work[:n]
            return (sum(1 << g.depth(t) for t in terms), tree(g, terms) ^ complement)

        out.append(min(result(0), result(1))[1])
    return out


def exponent(g, m, e, s, vals, inv):
    M, E = len(m), len(e)
    D = 1 << M
    H = (1 << E) - 1
    B = H // 2
    sign = 1 - 2 * inv
    ts = [(v // D) * sign for v in vals]
    nz = tree(g, m)
    nan = g.AND(g.AND_n(e), nz)

    def ge(t):
        terms = []
        for j, y in enumerate(m):
            hi = [w for z, w in enumerate(m) if z > j and t >> z & 1]
            if t >> j & 1 == 0:
                terms.append(g.AND_n([y] + hi))
        terms.append(g.AND_n([w for z, w in enumerate(m) if t >> z & 1]))
        return tree(g, terms)

    a, b = [ge(ts.index(i + inv)) for i in (1, 2)]
    groups = [a ^ 1, g.AND(a, b ^ 1), b]
    if inv:
        groups[:1] = [nz ^ 1, g.AND(a ^ 1, nz)]

    def live(lo, hi):
        low, high = 1, 1
        for j, y in enumerate(e):
            low = (g.AND if lo >> j & 1 else g.OR)(low, y)
            high = (g.OR if hi >> j & 1 else g.AND)(high, y ^ 1)
        return g.AND(low, high)

    if M == 10:
        if inv:
            normal = tree(
                g, [live(10, 18), g.AND(live(9, 9), b), g.AND(live(19, 19), b ^ 1)]
            )
        else:
            normal = tree(
                g, [live(11, 19), g.AND(live(10, 10), a), g.AND(live(20, 20), a ^ 1)]
            )
    if M == 7:
        # 3*e + 2 + t modulo 256, or complement of 3*e + 3 + t.
        # Threshold signals for the carry from the low half and the clamp
        # events use exactly the same low-nibble conditions.
        lo = [[] for _ in range(4)]
        for i, t in enumerate(groups):
            cols = table(g, e[:4], [3 * y + 2 + inv + i for y in range(16)], 4, 3)
            for term, y in zip(lo, cols):
                term.append(g.AND(y, t))
        lo = [tree(g, v) for v in lo]
        high = decode(g, e[4:])
        low = decode(g, e[:4])
        normal = tree(
            g,
            [
                tree(g, high[6:10]),
                g.AND(high[5], tree(g, low[5:])),
                g.AND(high[10], tree(g, low[:9])),
                g.AND(g.AND(high[10], low[9]), (nz if inv else b) ^ 1),
                g.AND(g.AND(high[5], low[4]), a) if inv else 0,
            ],
        )
        overflow = tree(
            g,
            (
                [
                    tree(g, high[:5]),
                    g.AND(high[5], tree(g, low[:4])),
                    g.AND(g.AND(high[5], low[4]), a ^ 1),
                    nan,
                ]
                if inv
                else [
                    tree(g, high[11:]),
                    g.AND(high[10], tree(g, low[10:])),
                    g.AND(g.AND(high[10], low[9]), b),
                ]
            ),
        )
        # Select the high table by projecting each low nibble onto all
        # feasible carry values. Reuse equal carry classes before OR.
        hi = [[] for _ in range(4)]
        for c in range(4):
            by_t = defaultdict(list)
            for y, d in enumerate(low):
                ts = tuple(
                    j for j in range(len(groups)) if (3 * y + 2 + inv + j) // 16 == c
                )
                if ts:
                    by_t[ts].append(d)
            select = tree(
                g,
                [
                    g.AND(
                        tree(g, row),
                        1
                        if len(ts) == len(groups)
                        else tree(g, [groups[j] for j in ts]),
                    )
                    for ts, row in by_t.items()
                ],
            )
            for j in range(4):
                v = tree(g, [high[i] for i in range(5, 11) if (3 * i + c) >> j & 1])
                hi[j].append(g.AND(select, v))
        eo = [
            g.OR(overflow, g.AND(normal, v ^ inv))
            for v in lo + [tree(g, w) for w in hi]
        ]
        return eo + [g.AND(s, nan ^ 1)], normal, nan
    dec = decode(g, e)
    eo = [[] for _ in e]
    sat = live(0, 8) if inv else live(21, H)
    for t, c in enumerate(groups):
        rows = [B + sign * (3 * (i - B) + t) for i in range(H + 1)]

        for j in range(E):
            col = [
                d
                for r, d in zip(rows, dec)
                if 0 < r and r < H + 3 and min(H, r) >> j & 1
            ]
            eo[j].append(g.AND(c, tree(g, col)))
    if M == 10 and not inv:
        eo[0].append(g.AND(dec[10], g.AND(ge(266), a ^ 1)))
    eo = [tree(g, col + [sat] + ([nan] if inv else [])) for col in eo]
    return eo + [g.AND(s, nan ^ 1)], normal, nan


def fit(data):
    # F[i,j] = A[i] + B[j] + C[i,j], with binary correction.
    # A[i]-A[h] >= max_j(F[i,j]-F[h,j])-1.
    base = [row[0] - 1 for row in data]
    while True:
        edge = [min(v - a for v, a in zip(col, base)) for col in zip(*data)]
        nxt = [max(v - d for v, d in zip(row, edge)) - 1 for row in data]
        nxt = [max(a, b) for a, b in zip(base, nxt)]
        if nxt == base:
            return base, edge
        if any(a > row[0] for a, row in zip(nxt, data)):
            return None
        base = nxt


def clusters(rows, mode):
    seq = list(range(len(rows)))
    if mode:
        seq.sort(key=lambda i: rows[i][-1] - rows[i][0])
    buckets = []
    for i in seq:
        for group in buckets if mode else buckets[-1:]:
            if fit([rows[t] for t in group + [i]]):
                group.append(i)
                break
        else:
            buckets.append([i])
    return buckets


def grouped(g, x, vals, block, mode, fast):
    q = 1 << block
    rows = [vals[i : i + q] for i in range(0, len(vals), q)]
    cs = clusters(rows, mode)
    # Reflect negative slopes into positive displacements.
    base = [0] * len(rows)
    fixes = [0] * len(vals)
    sel = decode(g, x[block:])
    terms = []
    for group in cs:
        offsets, delta = fit([rows[i] for i in group])
        low = min(delta)
        delta = [d - low for d in delta]
        for i, a in zip(group, offsets):
            base[i] = a + low
            for j, d in enumerate(delta):
                c = rows[i][j] - base[i] - d
                assert c in (0, 1)
                fixes[i * q + j] = c
        terms.append(
            (
                tree(g, [sel[i] for i in group]),
                table(g, x[:block], delta, max(delta).bit_length(), 3),
            )
        )
    D = [
        tree(g, [g.AND(w, t[j]) for w, t in terms if j < len(t)]) for j in range(len(x))
    ]
    A = table(g, x[block:], base, len(x), 3)
    C = table(g, x, fixes, 1, block)[0]
    print(
        "clusters",
        len(cs),
        "base/displacement/fix depths",
        max(map(g.depth, A)),
        max(map(g.depth, D)),
        g.depth(C),
    )
    if fast:
        return prefix(g, A, D, C)
    out = []
    for a, d in zip(A, D):
        p = g.XOR(a, d)
        out.append(g.XOR(p, C))
        C = g.OR(g.AND(a, d), g.AND(p, C))
    return out


def prefix(g, a, b, c):
    p = [g.XOR(v, w) for v, w in zip(a, b)]
    gen = [g.AND(v, w) for v, w in zip(a, b)]
    prop = [g.OR(v, w) for v, w in zip(a, b)]

    def carry(i, j):
        if i == j:
            return gen[i]
        k = (i + j) // 2
        return g.OR(carry(k + 1, j), g.AND(g.AND_n(prop[k + 1 : j + 1]), carry(i, k)))

    return [
        g.XOR(v, c if j == 0 else g.OR(carry(0, j - 1), g.AND(g.AND_n(prop[:j]), c)))
        for j, v in enumerate(p)
    ]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex216", "ex218", "ex236", "ex238"])
    ap.add_argument("out", type=Path)
    ap.add_argument(
        "--k",
        type=int,
        choices=[2, 3, 4],
        default=3,
        help="Low fraction bits per block",
    )
    ap.add_argument(
        "--shallow",
        action="store_true",
        help="Try both row polarities or use a prefix adder for clusters",
    )
    ap.add_argument(
        "--cluster",
        type=int,
        choices=[0, 1],
        help="Share displacements across adjacent (0) or slope-sorted (1) blocks",
    )
    ap.add_argument("--order", help="Cofactor bit order, LSB first")
    args = ap.parse_args()
    g = AIG(16)
    M = 10 if "23" in args.bench else 7
    inv = int(args.bench.endswith("8"))
    m, e, s = g.inputs[:M], g.inputs[M:15], g.inputs[15]
    bias = ((1 << (14 - M)) - 1) << M
    ref = __import__(args.bench).f
    vals = [ref(bias + i) - bias for i in range(1 << M)]
    if args.cluster is None:
        order = list(map(int, args.order)) if args.order else list(range(M))
        if sorted(order) != list(range(M)):
            ap.error("--order must permute all fraction bits")
        perm = [
            vals[sum(((i >> j) & 1) << b for j, b in enumerate(order))]
            for i in range(1 << M)
        ]
        mant = table(g, [m[b] for b in order], perm, M, args.k, args.shallow)
    else:
        mant = grouped(g, m, vals, args.k, args.cluster, args.shallow)
    print("fraction depths", [g.depth(v) for v in mant])
    tail, normal, nan = exponent(g, m, e, s, vals, inv)
    mo = [g.AND(x, normal) for x in mant]
    mo[-1] = g.OR(mo[-1], nan)
    print("special", g.depth(normal), [g.depth(v) for v in tail])
    print(args.out, g.write(args.out, mo + tail))


if __name__ == "__main__":
    main()
