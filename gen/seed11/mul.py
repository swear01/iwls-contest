#!/usr/bin/env python3
"""Tiny integer products using independently chosen cofactor trees and a 3x3 carry core."""

import argparse
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from aiglib import AIG, reference_columns
from cone_portfolio import choose, cone
from intarith import Arith, BitHeap
from seed9.shallow import small
from seed9.shortmul import tiled, tree


class Cells:
    def __init__(self, g):
        self.g = g
        self.lib = AIG(4)
        self.cells = small(self.lib)
        self.cell = cache(self.cell)
        self.emit = cache(self.emit)

    def cell(self, m):
        if m in self.cells:
            return self.cells[m]
        for phase in (0, 65535):
            f = m ^ phase
            rem = 65535 ^ f
            i = rem
            while i:
                a, b = f | i, f | (rem ^ i)
                if a in self.cells and b in self.cells:
                    return self.lib.AND(self.cells[a], self.cells[b]) ^ int(bool(phase))
                i = (i - 1) & rem
        return tree(
            self.lib,
            self.lib.OR,
            [self.cells[1 << j] for j in range(16) if m >> j & 1],
            0,
        )

    def emit(self, mask, lit):
        idx = lit >> 1
        if idx == 0:
            return lit
        if idx <= 4:
            return self.g.inputs[positions(mask)[idx - 1]] ^ (lit & 1)
        a, b = self.lib.nodes[idx - 5]
        return self.g.AND(self.emit(mask, a), self.emit(mask, b)) ^ (lit & 1)


@cache
def positions(mask):
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


@cache
def addresses(mask):
    if not mask:
        return (0,)
    bit = mask & -mask
    return tuple(x + v for x in addresses(mask ^ bit) for v in (0, bit))


def cuts(g, cells, values, k, phase, penalty):
    """Minimize Kraft weight over disjoint cubes with any four remaining inputs."""
    full = (1 << g.n) - 1
    table = [(x >> k & 1) ^ phase for x in values]
    choice = {}

    @cache
    def plan(mask, fix):
        d = (g.n - mask.bit_count() - 1).bit_length()
        if mask.bit_count() == 4:
            m = sum(table[fix | v] << j for j, v in enumerate(addresses(mask)))
            lit = cells.cell(m)
            choice[mask, fix] = (0, lit)
            if lit == 0:
                return 0
            if lit == 1:
                return (1 << d) + penalty
            lev = cells.lib.depth(lit)
            return (2 << max(lev, d)) + penalty * (2 + lev)
        cost, bit = min(
            (plan(mask ^ t, fix) + plan(mask ^ t, fix | t), t)
            for t in (1 << i for i in positions(mask))
        )
        choice[mask, fix] = (bit, 0)
        return cost

    terms = []

    def emit(mask, fix):
        test, lit = choice[mask, fix]
        if test:
            emit(mask ^ test, fix)
            emit(mask ^ test, fix | test)
        elif lit:
            addr = g.AND_n(
                [g.inputs[j] ^ 1 ^ ((fix >> j) & 1) for j in positions(mask ^ full)]
            )
            terms.append(g.AND(addr, cells.emit(mask, lit)))

    plan(full, 0)
    emit(full, 0)
    plan.cache_clear()
    return tree(g, g.OR, terms, 0) ^ phase


def core(g, signed, kind, adder, mode):
    """Encode the lower 3x3 product with an explicit collision on its low diagonal."""
    n = g.n // 2
    a, b = g.inputs[:n], g.inputs[n:]
    ar = Arith(g, "depth")
    h = BitHeap(ar, 2 * n)
    p = [[g.AND(x, y) for y in b] for x in a]
    t = g.AND(p[0][0], p[1][1])
    mid = g.AND(p[1][1], p[0][0] ^ 1)
    s2, c2 = ar.fa(p[0][2], p[2][0], mid)
    x, y, z = p[1][2], p[2][1], p[2][2]
    h.add(p[0][0], 0)
    h.add(g.AND(g.OR(p[1][0], p[0][1]), t ^ 1), 1)
    h.add(s2, 2)
    h.add(c2, 3)
    if mode == 0:
        h.add(t, 3)
        h.add(x, 3)
        h.add(y, 3)
        h.add(z, 4)
    elif mode == 1:
        h.add(t, 3)
        h.add(g.XOR(x, y), 3)
        h.add(g.AND(z, p[1][1] ^ 1), 4)
        h.add(g.AND(z, p[1][1]), 5)
    else:
        # The carry of x+y+t factors through p11.
        delta = g.AND(p[0][0], g.OR(a[2], b[2]))
        c = g.AND(p[1][1], g.OR(z, delta))
        h.add(g.XOR(t, g.XOR(x, y)), 3)
        h.add(c, 4)
        h.add(z, 4)
    for i in range(n):
        for j in range(n):
            if i >= 3 or j >= 3:
                h.add(p[i][j], i + j, signed and ((i == n - 1) != (j == n - 1)))
    h.compress(kind)
    return h.finish(adder)


def lower(g, signed):
    """Factor 3x3 center carries before adding the four outer products in column four."""
    n = g.n // 2
    a, b = g.inputs[:n], g.inputs[n:]
    p = [[g.AND(x, y) for y in b] for x in a]
    t = g.AND(p[0][0], p[1][1])
    mid = g.AND(p[1][1], p[0][0] ^ 1)
    s2, c2 = Arith(g, "depth").fa(p[0][2], p[2][0], mid)
    s1 = g.AND(g.OR(p[1][0], p[0][1]), t ^ 1)
    x, y, z = p[1][2], p[2][1], p[2][2]
    # 3x3 carry c2 transfers to bit four only when the inner diagonal
    # x+y+t is odd. The other carry cancels z whenever p11 is asserted.
    odd = g.XOR(t, g.XOR(x, y))
    alpha = g.OR(g.AND(z, p[1][1] ^ 1), g.AND(t, g.XOR(a[2], b[2])))
    outer = g.XOR(p[3][0], p[0][3])
    s3 = g.XOR(odd, g.XOR(c2, outer))
    # Column three also includes the two corner terms, so the extra
    # column-four carry is parity on a three-input majority and their AND.
    extra = [g.MAJ(c2, outer, odd), g.AND(p[3][0], p[0][3])]
    diagonal = [p[i][4 - i] for i in range(n) if 4 - i < n and i != 2]
    if signed and n == 4:
        diagonal.append(outer)
    s4 = tree(g, g.XOR, [alpha] + diagonal + extra, 0)
    if n == 4:
        return [p[0][0], s1, s2, s3, s4]
    # R contains the six early terms of column four. Its second bit
    # is the parity of two triple carries and the product of triple sums.
    # The remaining (late) carry cB increments R only when R is odd.
    block = diagonal + [extra[1], alpha]
    ar = Arith(g, "depth")
    left, carry1 = ar.fa(*block[:3])
    right, carry2 = ar.fa(*block[3:])
    interaction = g.AND(left, right)
    increment = g.AND(g.XOR(left, right), extra[0])
    diag5 = [p[i][5 - i] for i in range(1, 5)]
    if signed:
        diag5.extend([p[0][4], p[4][0]])
    parts = diag5 + [g.AND(z, p[1][1]), carry1, carry2, interaction, increment]
    s5 = tree(g, g.XOR, parts, 0)
    return [p[0][0], s1, s2, s3, s4, s5]


def upper(g, signed):
    """Exploit the sign bit and near-saturation boundary of tiny signed products."""
    if not signed:
        return {}
    n = g.n // 2
    a, b = g.inputs[:n], g.inputs[n:]
    sign = g.AND(g.XOR(a[-1], b[-1]), g.AND(g.OR_n(a), g.OR_n(b)))
    top = g.AND(g.AND(a[-1], b[-1]), g.OR_n(a[:-1] + b[:-1]) ^ 1)
    half = 1 << (n - 1)
    target = half * half // 2

    def ge(bits, t):
        if t <= 0:
            return 1
        if t >= 1 << len(bits):
            return 0
        m = 1 << (len(bits) - 1)
        return (g.AND if t >= m else g.OR)(bits[-1], ge(bits[:-1], t % m))

    def mag(bits, t):
        # The negative extreme has one extra code. Only one tie occurs
        # at half the maximum magnitude, when the other input is -half.
        lo = bits[:-2]
        high = bits[-2]
        s = bits[-1]
        pos = g.AND(g.AND(s ^ 1, high), ge(lo, max(t - half // 2, 1)))
        neg = g.AND(g.AND(s, high ^ 1), ge(lo, half - t + 1) ^ 1)
        if t == half // 2:
            return g.AND(g.AND(s, high), g.OR_n(lo) ^ 1)
        return g.OR(pos, neg)

    terms = []
    last = half + 1
    for x in range(half // 2, half + 1):
        y = (target + x - 1) // x
        if y < last:
            last = y
            terms.append(g.AND(mag(a, x), mag(b, y)))
    most = g.OR(sign, top)
    return {
        2 * n - 1: sign,
        2 * n - 2: most,
        2 * n - 3: g.XOR(most, tree(g, g.OR, terms, 0)),
    }


def grouped(g, cells, values, k):
    """Choose a common nibble across the operand pair to maximize identical cofactors."""
    n = g.n
    full = (1 << n) - 1
    candidates = []
    for mask in range(full + 1):
        if mask.bit_count() != 4:
            continue
        groups = {}
        for fix in addresses(full ^ mask):
            m = sum(
                ((values[fix | v] >> k) & 1) << j for j, v in enumerate(addresses(mask))
            )
            if m:
                groups.setdefault(m, []).append(fix)
        weight = 0
        for m, rows in groups.items():
            if m == 65535:
                weight += len(rows) << (n - 5).bit_length()
                continue
            lev = cells.lib.depth(cells.cell(m))
            count = len(rows)
            while count:
                d = count.bit_length() - 1
                weight += 2 << max(lev, (n - 5).bit_length() + d)
                count -= 1 << d
        score = sum(map(len, groups.values())) + sum(
            2 + cells.lib.depth(cells.cell(m)) for m in groups
        )
        candidates.append((weight, score, mask, groups))
    for cap in (n, n + 1):
        viable = [row for row in candidates if row[0] <= 1 << cap]
        for _, _, mask, groups in sorted(viable, key=lambda z: z[1])[:4]:
            terms = []
            for m, rows in groups.items():
                lit = cells.emit(mask, cells.cell(m))
                addrs = [
                    g.AND_n(
                        [
                            g.inputs[j] ^ 1 ^ ((fix >> j) & 1)
                            for j in positions(mask ^ full)
                        ]
                    )
                    for fix in rows
                ]
                count = len(rows)
                while count:
                    size = 1 << (count.bit_length() - 1)
                    terms.append(
                        g.AND(lit, tree(g, g.OR, addrs[count - size : count], 0))
                    )
                    count -= size
            yield tree(g, g.OR, terms, 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex255", "ex256", "ex260", "ex261"])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--penalties", type=int, nargs="+", default=[0, 4])
    ap.add_argument(
        "--corner",
        action="store_true",
        help="Map alternative carry and outer tile roots",
    )
    args = ap.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    n = 4 if args.bench in ("ex255", "ex260") else 5
    g = AIG(n * 2)
    f = __import__(args.bench).f
    ref = reference_columns(f, 2 * n, 2 * n)
    values = [f(x) for x in range(1 << g.n)]
    bank = [set() for _ in g.inputs]

    def save(tag, roots):
        if g.simulate(roots) != ref:
            raise ValueError(tag)
        path = args.out / f"{args.bench}-{tag}.aig"
        print(path, *g.write(path, roots), [g.depth(x) for x in roots], flush=True)

    if args.corner:
        # Boundary tiles leave the center available for the recoded carry logic.
        prefix = lower(g, args.bench >= "ex260")
        for i in range(3):
            for j in range(3):
                for kind in ("tdm", "dadda"):
                    roots = tiled(
                        g,
                        g.inputs[:n],
                        g.inputs[n:],
                        args.bench >= "ex260",
                        (i, j),
                        kind,
                        "ks",
                    )
                    save(f"corner{i}{j}{kind}", roots)
                    if i == j:
                        save(f"carry{i}{kind}", prefix + roots[len(prefix) :])
        return
    for mode in range(3):
        for loop in ("tdm", "dadda"):
            for add in ("arr0", "arrc0", "sklansky"):
                roots = core(g, args.bench >= "ex260", loop, add, mode)
                save(f"core{mode}{loop}{add}", roots)
                for col, x in zip(bank, roots):
                    col.add(x)
    for j, x in enumerate(lower(g, args.bench >= "ex260")):
        bank[j].add(x)
    for j, x in upper(g, args.bench >= "ex260").items():
        bank[j].add(x)
    cells = Cells(g)
    for i in range(n - 1, g.n):
        bank[i].update(grouped(g, cells, values, i))
        for phase in (0, 1):
            for penalty in args.penalties:
                bank[i].add(cuts(g, cells, values, i, phase, penalty))
    opts = [[(x, cone(g, x)) for x in sorted(col)] for col in bank]
    for j, items in enumerate(opts):
        print(j, sorted({(g.depth(x), m.bit_count()) for x, m in items})[:5])
    best = 10**6
    for d in range(6, 21):
        allowed = [[(x, m) for x, m in items if g.depth(x) <= d] for items in opts]
        if not all(allowed):
            continue
        area, _, roots = choose(g, allowed, 20)
        if area < best:
            save(f"cuts{d}", roots)
            best = area


if __name__ == "__main__":
    main()
