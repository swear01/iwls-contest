#!/usr/bin/env python3
"""Build shallow four-input function banks with shared high address decoding.

Split the address after four low fraction bits. Share low functions across
every binade and corresponding output, and balance the selector AND-ORs
by their actual arrival depths. Omit sign decoding on outputs independent of sign.
"""

import argparse
import heapq
import importlib
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG

FULL = 65535


def small(g):
    table = {0: 0, FULL: 1}
    for x, m in zip(g.inputs, (0xAAAA, 0xCCCC, 0xF0F0, 0xFF00)):
        table[m] = x
        table[m ^ FULL] = x ^ 1
    for _ in range(3):
        prev = list(table.items())
        for i, (a, x) in enumerate(prev):
            for b, y in prev[:i]:
                z = a & b
                if z in table:
                    continue
                t = g.AND(x, y)
                table[z] = t
                table[FULL ^ z] = t ^ 1
    return table


def join(g, vals, inv=0):
    queue = [(g.depth(x), x ^ inv) for x in set(vals) if x != inv]
    heapq.heapify(queue)
    while len(queue) > 1:
        x = g.OR(heapq.heappop(queue)[1], heapq.heappop(queue)[1])
        heapq.heappush(queue, (g.depth(x), x))
    return (queue[0][1] ^ inv) if queue else inv


def implicants(column, addr, g):
    """Merge equal cofactors along the address bit that eliminates most terms."""
    current = {(i, 0): value for i, value in enumerate(column)}
    dims = [1 << i for i in range(len(addr))]
    while dims:

        def savings(d, current=current):
            return sum(
                1
                for (i, mask), v in current.items()
                if not i & d and current.get((i | d, mask)) == v
            )

        bit = max(dims, key=savings)
        dims.remove(bit)
        reduced = {}
        for (i, mask), v in current.items():
            if current.get((i ^ bit, mask)) == v:
                if not i & bit:
                    reduced[i, mask | bit] = v
            else:
                reduced[i, mask] = v
        current = reduced
    for (i, mask), v in current.items():
        yield (
            v,
            g.AND_n(
                [
                    x ^ 1 ^ ((i >> k) & 1)
                    for k, x in enumerate(addr)
                    if not (mask >> k) & 1
                ]
            ),
        )


def build(bench, order, compact, cubes=False):
    n = int(bench[2:]) - 283 if int(bench[2:]) >= 295 else 16
    g = AIG(n)
    ref = importlib.import_module(bench).f
    values = [ref(i) for i in range(1 << n)]
    low = small(g)
    pool = low.copy()

    def fun(mask):
        if mask in pool:
            return pool[mask]
        f = mask if mask.bit_count() >= 8 else FULL ^ mask
        free = f ^ FULL
        j = free
        while j:
            if f | j in low and f | (free ^ j) in low:
                lit = g.AND(low[f | j], low[f | (free ^ j)])
                break
            j = (j - 1) & free
        else:
            terms = [low[1 << k] for k in range(16) if free >> k & 1]
            lit = join(g, terms) ^ 1
        pool[f] = lit
        pool[f ^ FULL] = lit ^ 1
        return pool[mask]

    high = g.inputs[4 : n - 1]
    if order == "reverse":
        high = list(reversed(high))

    def selector(i, sign):
        vals = [x ^ 1 ^ ((i >> (x // 2 - 5)) & 1) for x in high]
        if sign:
            vals.append(g.inputs[n - 1] ^ 1 ^ (i >> (n - 5)))
        return g.AND_n(vals)

    decode = [[selector(i, s) for i in range((1 << (n - 5)) << s)] for s in range(2)]
    roots = []
    for j in range(n):
        sign = any(
            ((values[x] ^ values[x + (1 << (n - 1))]) >> j) & 1
            for x in range(1 << (n - 1))
        )
        bank = defaultdict(list)
        bits = decode[int(sign)]
        column = []
        for i, sel in enumerate(bits):
            v = sum(((values[16 * i + k] >> j) & 1) << k for k in range(16))
            column.append(v)
        i = 0
        if cubes:
            for v, sel in implicants(column, g.inputs[4 : n if sign else n - 1], g):
                bank[fun(v)].append(sel)
        while not cubes and i < len(column):
            count = 1
            if compact:
                while (
                    i % (2 * count) == 0
                    and i + 2 * count <= len(column)
                    and all(v == column[i] for v in column[i + count : i + 2 * count])
                ):
                    count *= 2
            if count == 1:
                sel = bits[i]
            else:
                address = g.inputs[4 : n if sign else n - 1]
                sel = g.AND_n(
                    [
                        x ^ 1 ^ ((i >> k) & 1)
                        for k, x in enumerate(address)
                        if 1 << k >= count
                    ]
                )
            bank[fun(column[i])].append(sel)
            i += count

        def option(phase, bank=bank):
            terms = []
            for bit, rows in bank.items():
                x = bit ^ phase
                if not x:
                    continue
                if x == 1:
                    terms.extend(rows)
                    continue
                # Powers of two preserve the balanced OR tree's arrival bound.
                start = 0
                while start < len(rows):
                    count = 1 << ((len(rows) - start).bit_length() - 1)
                    term = g.AND(x, join(g, rows[start : start + count]))
                    terms.append(term)
                    start += count
            return join(g, terms) ^ phase, len(terms)

        roots.append(
            min([option(0), option(1)], key=lambda pair: (g.depth(pair[0]), pair[1]))[0]
        )
    return g, roots


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "bench",
        choices=[
            f"ex{i}"
            for i in (
                206,
                207,
                220,
                221,
                222,
                223,
                224,
                225,
                226,
                227,
                228,
                229,
                230,
                295,
                296,
                297,
                298,
                299,
            )
        ],
    )
    ap.add_argument("out", type=Path)
    ap.add_argument("--order", choices=["direct", "reverse"], default="direct")
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--compact", action="store_true")
    group.add_argument("--cubes", action="store_true")
    args = ap.parse_args()
    g, outputs = build(args.bench, args.order, args.compact, args.cubes)
    print(args.bench, g.write(args.out, outputs), [g.depth(x) for x in outputs])
