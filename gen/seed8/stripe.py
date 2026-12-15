#!/usr/bin/env python3
"""Mixed-radix shallow banks for exp, log and hyperbolic functions.

For each signed binade and each group of upper fraction bits, compute the
row function of the low bits. Equal row functions across binades share one
decoder. Complementing a complete output column can shorten the OR tree.
"""

import argparse
import heapq
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import fpunary as fp
import fpunary_abc as fa
from aiglib import AIG


def build(bench, k, method):
    g = AIG(16)
    d = fp.window_decomp(bench)
    m, e, s = g.inputs[: d.M], g.inputs[d.M : 15], g.inputs[15]

    def tree(bits, op=0):
        pool = [(g.depth(y), y ^ op) for y in set(bits) if y != op]
        heapq.heapify(pool)
        while len(pool) > 1:
            v = g.OR(heapq.heappop(pool)[1], heapq.heappop(pool)[1])
            heapq.heappush(pool, (g.depth(v), v))
        return (pool[0][1] ^ op) if pool else op

    def equal(bits, num):
        return tree([v ^ 1 ^ ((num >> i) & 1) for i, v in enumerate(bits)], 1)

    columns = [defaultdict(list) for _ in range(16)]
    rows = []
    for sign, exp in d.live:
        if sign and d.odd:
            continue
        for i in range(1 << (d.M - k)):
            nums = [
                d.core[(i << k) + j, exp % (1 << d.b), sign if d.sdep else 0]
                for j in range(1 << k)
            ]
            key = m[k:] + e + ([s] if not d.odd else [])
            sel = equal(key, i | (exp << (d.M - k)) | (sign << (15 - k)))
            rows.append((sel, nums))
    masks = [
        sum(((word >> j) & 1) << u for u, word in enumerate(nums))
        for _, nums in rows
        for j in range(16)
    ]
    full = (1 << (1 << k)) - 1
    canonical = sorted({min(v, full ^ v) for v in masks} - {0})
    funcs = fa.table(g, canonical, k, m[:k], method)
    lookup = {0: 0, full: 1}
    for v, bit in zip(canonical, funcs):
        lookup[v] = bit
        lookup[full ^ v] = bit ^ 1
    for i, (sel, _) in enumerate(rows):
        for j in range(16):
            columns[j][lookup[masks[16 * i + j]]].append(sel)
    fc, n = fp.window_fe_cols(d)
    side = fa.table(g, fc, n, list(e) + [s, tree(m)], "sop")
    result = []
    for j, bank in enumerate(columns):
        extra = [side[j], g.AND(side[17], g.inputs[j])]

        def option(inv, bank=bank, j=j, extra=extra):
            terms = [
                g.AND(tree(group), u ^ inv) for u, group in bank.items() if u != inv
            ]
            if j == 15 and d.odd:
                return tree(extra + [g.AND(side[16], g.XOR(s, tree(terms) ^ inv))])
            if inv:
                return tree(extra + [g.AND(side[16], tree(terms) ^ 1)])
            return tree(extra + terms)

        result.append(min([option(0), option(1)], key=g.depth))
    return g, result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "bench",
        choices=[
            f"ex{i}"
            for i in (
                *range(200, 206),
                *range(208, 211),
                *range(220, 226),
                *range(228, 231),
            )
        ],
    )
    ap.add_argument("k", type=int)
    ap.add_argument("out", type=Path)
    ap.add_argument("--method", choices=["sop", "bal", "mux", "dchs"], default="sop")
    args = ap.parse_args()
    if not 3 <= args.k <= (7 if int(args.bench[2:]) < 220 else 10):
        ap.error("k must fit fraction")
    g, roots = build(args.bench, args.k, args.method)
    print(g.write(args.out, roots))
