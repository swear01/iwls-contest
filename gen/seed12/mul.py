#!/usr/bin/env python3
"""Multiplier synthesis by routing correlated column counters with semantic hashing."""

import argparse
import sys
from functools import cache
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG, reference_columns


@cache
def inputs(n):
    g = AIG(n)
    return [0] + g.simulate(g.inputs)


class CounterGraph(AIG):
    """Share equivalent functions, including product collisions between columns."""

    def __init__(self, n):
        super().__init__(n)
        self.tt = inputs(n).copy()
        self.mask = (1 << (1 << n)) - 1
        self.ids = {t: 2 * i for i, t in enumerate(self.tt)}
        self.ids.update({t ^ self.mask: 2 * i + 1 for i, t in enumerate(self.tt)})

    def truth(self, x):
        return self.tt[x >> 1] ^ (self.mask if x & 1 else 0)

    def AND(self, x, y):
        t = self.truth(x) & self.truth(y)
        if t in self.ids:
            return self.ids[t]
        v = super().AND(x, y)
        self.tt.append(t)
        self.ids[t] = v
        self.ids[t ^ self.mask] = v ^ 1
        return v

    def half(self, a, b):
        c = self.AND(a, b)
        return self.AND(c ^ 1, self.OR(a, b)), c

    def full(self, a, b, c, fast):
        p, t = self.half(a, b)
        s, u = self.half(p, c)
        if fast:
            return s, self.OR(t, self.AND(self.OR(a, b), c))
        return s, self.OR(t, u)

    def snapshot(self):
        return len(self.nodes)

    def rollback(self, n):
        while len(self.nodes) > n:
            self.level.pop()
            del self.hash[self.nodes.pop()]
            t = self.tt.pop()
            del self.ids[t]
            del self.ids[t ^ self.mask]

    def packed(self, a, b, c, fast):
        """Map sum and carry together, including complementary carry covers."""
        save = self.snapshot()
        best = None

        def pair(x, y, z, inv):
            p, t = self.half(x ^ inv, y ^ inv)
            s, u = self.half(p, z ^ inv)
            carry = (
                self.OR(t, self.AND(self.OR(x ^ inv, y ^ inv), z ^ inv))
                if fast
                else self.OR(t, u)
            )
            return s ^ inv, carry ^ inv

        for x, y, z in [(a, b, c), (a, c, b), (b, c, a)]:
            for inv in (0, 1):
                s, co = pair(x, y, z, inv)
                key = (
                    len(self.nodes),
                    max(self.depth(s), self.depth(co)),
                    self.depth(co),
                    self.depth(s),
                )
                if best is None or key < best[0]:
                    best = (key, (x, y, z, inv))
                self.rollback(save)
        return pair(*best[1])


def tiles(g, a, b):
    x, y = a
    z, t = b
    lo, hi = g.AND(x, z), g.AND(y, t)
    cross = g.OR(g.AND(x, t), g.AND(y, z))
    upper = g.AND(lo, hi)
    return [lo, g.AND(cross, upper ^ 1), g.AND(hi, lo ^ 1), upper]


def block4(seed, fast):
    """Four 2x2 blocks with exact carry-out simplification in a selected upper part."""
    g = CounterGraph(8)
    a, b = g.inputs[:4], g.inputs[4:]
    lo = tiles(g, a[:2], b[:2])
    x = tiles(g, a[:2], b[2:])
    y = tiles(g, a[2:], b[:2])
    hi = tiles(g, a[2:], b[2:])
    rnd = Random(seed)

    def add(u, v, cin=0):
        out = []
        for p, q in zip(u, v):
            vals = [p, q, cin]
            rnd.shuffle(vals)
            vals.sort(key=g.depth)
            s, cin = g.packed(*vals, fast)
            out.append(s)
        return out + [cin]

    middle = add(x, y)
    s = add(lo[2:], middle[:2])
    upper = middle[2:] + [0]
    option = seed % 3
    if option == 0:
        rest = add(hi, upper, s[2])
    else:
        cut = option - 1
        start = add(hi[:cut], upper[:cut], s[2])
        off = add(hi[cut:], upper[cut:], 0)
        on = add(hi[cut:], upper[cut:], 1)
        rest = start[:-1] + [g.MUX(start[-1], p, q) for p, q in zip(on, off)]
    return g, lo[:2] + s[:2] + rest[:4]


def build(n, signed, seed, fast, order, arch):
    if arch == "block":
        return block4(seed, fast)
    rnd = Random(seed)
    g = CounterGraph(2 * n)
    cols = [[] for _ in range(2 * n + 1)]
    comp = 0
    for i, x in enumerate(g.inputs[:n]):
        for j, y in enumerate(g.inputs[n:]):
            neg = signed and ((i == n - 1) != (j == n - 1))
            cols[i + j].append(g.AND(x, y) ^ int(neg))
            if neg:
                comp -= 1 << (i + j)
    for i in range(2 * n):
        if comp >> i & 1:
            cols[i].append(1)
    outputs = []
    for i in range(2 * n):
        col = cols[i]
        while len(col) > 1:
            rnd.shuffle(col)
            if order == "timed" or (order == "mixed" and rnd.randrange(3)):
                col.sort(key=g.depth)
            a, b = col[:2]
            del col[:2]
            if not col or len(col) % 2 == 0 and rnd.randrange(3) == 0:
                s, c = g.half(a, b)
            else:
                adder = g.packed if arch == "pair" else g.full
                s, c = adder(a, b, col.pop(0), rnd.random() < fast)
            if c:
                cols[i + 1].append(c)
            if s:
                col.append(s)
        outputs.append(col[0] if col else 0)
    return g, outputs


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(255, 265)])
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--trials", type=int, default=500)
    p.add_argument("--arch", choices=("pair", "block", "path"), default="path")
    p.add_argument("--seed", type=int, help="Reproduce only the listed seed")
    args = p.parse_args()
    if args.arch == "block" and args.bench != "ex255":
        p.error("block supports only ex255")
    args.out.mkdir(exist_ok=True, parents=True)
    m = int(args.bench[2:])
    n = 4 + (m - 255) % 5
    ref = reference_columns(__import__(args.bench).f, 2 * n, 2 * n)
    best = {}
    for seed in [args.seed] if args.seed is not None else range(args.trials):
        g, r = build(
            n,
            m >= 260,
            seed,
            [0, 0, 0, 0.2, 1][seed % 5],
            ["timed", "mixed", "free"][seed % 3],
            args.arch,
        )
        d = max(map(g.depth, r))
        if len(g.nodes) - 5 > best.get(d, 10**9):
            continue
        if [g.truth(v) for v in r] != ref:
            raise ValueError(seed)
        path = args.out / f"{args.bench}-L{d}.aig"
        tmp = args.out / "trial.aig"
        a, d = g.write(tmp, r)
        if a < best.get(d, 10**9):
            best[d] = a
            tmp.replace(path)
            print(args.bench, d, a, seed, flush=True)
    (args.out / "trial.aig").unlink(missing_ok=True)
    print("best", sorted(best.items()))


if __name__ == "__main__":
    main()
