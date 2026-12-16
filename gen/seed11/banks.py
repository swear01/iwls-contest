#!/usr/bin/env python3
"""Shallow truth tables with a per-block choice of the fifth address bit.

For each output and 32-entry block choose a split into two four-variable
cofactors that both fit in four AND levels. The two gates selecting the
cofactors include the split bit in the high decoder, preserving its depth.
"""

import argparse
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from seed9.shallow import FULL, join, small
from unified_ca import f


def build(n, order):
    g = AIG(n)
    library = AIG(4)
    low = small(library)

    @cache
    def combine(v):
        if v in low:
            return low[v]
        for flip in (int(v.bit_count() < 8), int(v.bit_count() >= 8)):
            x = v ^ (FULL if flip else 0)
            extra = x ^ FULL
            terms = []
            a = extra
            while a:
                first = low.get(x | a)
                if first is not None:
                    second = low.get(x | (a ^ extra))
                    if second is not None:
                        return library.AND(first, second) ^ flip
                    terms.append((a, first))
                a = (a - 1) & extra
            for i, (a, left) in enumerate(terms):
                for b, right in terms[:i]:
                    if not a & b:
                        return library.AND(left, right) ^ flip
        return None

    @cache
    def instantiate(lit, split):
        if lit <= 1:
            return lit
        if lit & 1:
            return instantiate(lit ^ 1, split) ^ 1
        j = (lit >> 1) - 1
        if j < 4:
            return g.inputs[order[j + int(j >= split)]]
        a, b = library.nodes[j - 4]
        return g.AND(instantiate(a, split), instantiate(b, split))

    @cache
    def decoder(h, split, phase):
        bits = [g.inputs[order[split]] ^ phase ^ 1] + [
            g.inputs[j] ^ 1 ^ (h >> i & 1) for i, j in enumerate(order[5:])
        ]
        # Keep the large shared half of the high decoder independent of the split.
        return g.AND_n(bits[::-1])

    @cache
    def indices(split):
        return [
            [i for i in range(32) if (i >> split) & 1 == phase] for phase in range(2)
        ]

    def select(h, word):
        for split in (4, 3, 2, 1, 0):
            pair = [
                combine(sum(((word >> k) & 1) << j for j, k in enumerate(inds)))
                for inds in indices(split)
            ]
            if None not in pair:
                return [
                    g.AND(decoder(h, split, t), instantiate(w, split))
                    for t, w in enumerate(pair)
                ]
        raise ValueError("No four-level split; try a different permutation")

    cols = [[] for _ in range(n)]
    for h in range(1 << (n - 5)):
        data = [
            f(sum(((h << 5 | i) >> j & 1) << k for j, k in enumerate(order)), n)
            for i in range(32)
        ]
        for j, col in enumerate(cols):
            word = sum((v >> j & 1) << i for i, v in enumerate(data))
            col.extend(select(h, word))
    outputs = [join(g, col) for col in cols]
    if max(map(g.depth, outputs)) > n + 1:
        raise ValueError("delay")
    return g, outputs


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=["ex295", "ex297", "ex299"])
    p.add_argument("out", type=Path)
    p.add_argument("--address", default="0,1,2,3,4")
    a = p.parse_args()
    n = int(a.bench[2:]) - 283
    order = [int(x) for x in a.address.split(",")]
    if len(set(order)) != 5 or len(order) != 5 or not all(0 <= x < n for x in order):
        p.error("need 5 distinct input indices")
    order += [j for j in range(n) if j not in order]
    graph, roots = build(n, order)
    print(a.bench, graph.write(a.out, roots))
