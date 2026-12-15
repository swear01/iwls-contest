#!/usr/bin/env python3
"""Small multipliers with decoder rows, dual-polarity cube covers and tile products."""

import argparse
import sys
from functools import cache
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import intarith as I
from aiglib import AIG, reference_columns
from cone_portfolio import choose, cone, expand


def tree(g, op, items, zero):
    items = list(items)
    if not items:
        return zero
    while len(items) > 1:
        items.sort(key=g.depth)
        items[:2] = [op(*items[:2])]
    return items[0]


@cache
def cubes(n):
    mask = (1 << (1 << n)) - 1
    variables = [sum(1 << j for j in range(1 << n) if (j >> i) & 1) for i in range(n)]
    bits = {}
    for row in product((0, 1, 2), repeat=n):
        value = mask
        lits = []
        for i, u in enumerate(row):
            if u < 2:
                value &= variables[i] ^ (mask if u else 0)
                lits.append((i, u))
        bits[value] = tuple(lits)
    return bits


@cache
def cover(n, mask):
    """Greedy cover, biased toward cubes with few literals and essential terms."""
    pool = cubes(n)
    cand = [v for v in pool if not (v & ~mask)]
    primes = [v for v in cand if not any(v != w and (v & w) == v for w in cand)]
    chosen = []
    while mask:

        def key(v, mask=mask):
            return (-(v & mask).bit_count(), len(pool[v]), v)

        best = min(primes, key=key)
        chosen.append(pool[best])
        mask &= ~best
    return chosen


def decode(g, word, mask, form):
    full = (1 << (1 << len(word))) - 1

    def option(phase):
        terms = cover(len(word), mask ^ (full if phase else 0))
        return (
            tree(
                g,
                g.OR,
                [tree(g, g.AND, [word[i] ^ u for i, u in c], 1) for c in terms],
                0,
            )
            ^ phase
        )

    a, b = option(0), option(1)
    if form == "fast":
        return min([a, b], key=lambda l: (g.depth(l), cone(g, l).bit_count()))
    return min([a, b], key=lambda l: (cone(g, l).bit_count(), g.depth(l)))


def rows(g, f, a, b, k, phase, form):
    classes = {}
    n = len(a)
    for i in range(1 << n):
        mask = sum((((f((j << n) | i) >> k) ^ phase) & 1) << j for j in range(1 << n))
        if mask:
            classes[mask] = classes.get(mask, 0) | (1 << i)
    terms = [
        g.AND(decode(g, a, m, form), decode(g, b, t, form)) for t, m in classes.items()
    ]
    return tree(g, g.OR, terms, 0) ^ phase


def tiled(g, a, b, signed, off, kind, finish):
    n = len(a)
    ar = I.Arith(g, "depth")
    h = I.BitHeap(ar, 2 * n)
    step = n - int(signed)
    for i in range(n):
        for j in range(n):
            x, y = i - off[0], j - off[1]
            if x >= 0 and y >= 0 and i - x % 2 + 1 < step and j - y % 2 + 1 < step:
                if x % 2 or y % 2:
                    continue
                p = g.AND(a[i], b[j])
                q = g.AND(a[i + 1], b[j + 1])
                r = g.OR(g.AND(a[i], b[j + 1]), g.AND(a[i + 1], b[j]))
                c = g.AND(p, q)
                for t, v in enumerate([p, g.AND(r, c ^ 1), g.AND(q, p ^ 1), c]):
                    h.add(v, i + j + t)
            else:
                h.add(
                    g.AND(a[i], b[j]), i + j, signed and ((i == n - 1) != (j == n - 1))
                )
    h.compress(kind)
    return h.finish(finish)


def bands(g, a, b, signed, split, dual=False):
    """Select product bands with a shared bank of staircase comparisons."""
    n = len(a)
    maxval = 1 << (n - int(signed))
    limit = maxval if signed else maxval - 1
    negative = g.XOR(a[-1], b[-1]) if signed else 0
    sign = tree(g, g.AND, [negative, g.OR_n(a), g.OR_n(b)], 1)

    @cache
    def ge(word, t):
        if not t:
            return 1
        if t >= 1 << len(word):
            return 0
        if split and len(word) > split:
            hi, lo = word[split:], word[:split]
            top, rem = divmod(t, 1 << split)
            if not rem:
                return ge(hi, top)
            return g.OR(ge(hi, top + 1), g.AND(ge(hi, top), ge(lo, rem)))
        half = 1 << (len(word) - 1)
        if t >= half:
            return g.AND(word[-1], ge(word[:-1], t - half))
        return g.OR(word[-1], ge(word[:-1], t))

    @cache
    def magnitude(side, t):
        word = tuple(b if side else a)
        p = ge(word, t)
        if not signed:
            return p
        return g.AND(p, ge(word, (1 << n) - t + 1) ^ 1)

    @cache
    def threshold(v):
        terms, last = [], limit + 1
        if dual:
            for x in range(limit, -1, -1):
                y = min(limit, (v - 1) // x) if x else limit
                if not terms or y > last:
                    terms.append(g.OR(magnitude(0, x + 1), magnitude(1, y + 1)))
                    last = y
            return tree(g, g.AND, terms, 1)
        for x in range(1, limit + 1):
            y = (v + x - 1) // x
            if y < last:
                last = y
                terms.append(g.AND(magnitude(0, x), magnitude(1, y)))
        return tree(g, g.OR, terms, 0)

    # For negative products floor(-m / 2^k) = ~floor((m - 1) / 2^k).
    # A boundary equality matters only for exact multiples of 2^k.
    for k in range(2 * n - 4, 2 * n):
        terms = []
        for value in range(1 << k, limit * limit + 1, 2 << k):

            def boundary(t):
                if not signed:
                    return threshold(t)
                return g.MUX(negative, threshold(t + 1), threshold(t))

            terms.append(g.AND(boundary(value), boundary(value + (1 << k)) ^ 1))
        yield k, g.XOR(sign, tree(g, g.OR, terms, 0))


def build(bench, method):
    n = 4 + (int(bench[2:]) - 255) % 5
    signed = int(bench[2:]) >= 260
    f = __import__(bench).f
    g = AIG(2 * n)
    a, b = g.inputs[:n], g.inputs[n:]
    bank = [set() for _ in g.inputs]
    for off in product(range(3), repeat=2):
        for kind in ("tdm", "dadda", "wallace"):
            for finish in ("ks", "sklansky", "ripple"):
                roots = tiled(g, a, b, signed, off, kind, finish)
                for s, x in zip(bank, roots):
                    s.add(x)
    for k in range(n - 1, 2 * n):
        for phase in range(2):
            for form in ["fast", "small"]:
                bank[k].add(rows(g, f, a, b, k, phase, form))
    if method == "bands":
        for split, dual in product(range(n), range(2)):
            for k, lit in bands(g, a, b, signed, split, dual):
                bank[k].add(lit)
    ref = reference_columns(f, g.n, g.n)
    for j, group in enumerate(bank):
        assert all(x == ref[j] for x in g.simulate(group)), j
    return g, bank


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=("ex255", "ex256", "ex260", "ex261", "ex262"))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--method", choices=("rows", "bands"), default="rows")
    ap.add_argument(
        "--mapped-dir", type=Path, help="Optional ABC variants of tiled products"
    )
    args = ap.parse_args()
    g, bank = build(args.bench, args.method)
    if args.mapped_dir:
        for path in sorted(args.mapped_dir.glob("[0-9]*.aig")):
            for group, x in zip(bank, expand(g, path)):
                group.add(x)
    ref = reference_columns(__import__(args.bench).f, g.n, g.n)
    opts = [[(x, cone(g, x)) for x in sorted(s)] for s in bank]
    for i, s in enumerate(opts):
        print(i, sorted({(g.depth(x), c.bit_count()) for x, c in s})[:6])
    best = 100000
    args.out.mkdir(parents=True, exist_ok=True)
    for d in range(2, 25):
        choices = [[(x, c) for x, c in s if g.depth(x) <= d] for s in opts]
        if not all(choices):
            continue
        size, depth, roots = choose(g, choices, 10)
        if size >= best:
            continue
        best = size
        path = args.out / f"{args.bench}-{args.method}-{d}.aig"
        if g.simulate(roots) != ref or g.write(path, roots) != (size, depth):
            raise ValueError("product mismatch or incorrect cost")
        print(path, size, [g.depth(x) for x in roots])


if __name__ == "__main__":
    main()
