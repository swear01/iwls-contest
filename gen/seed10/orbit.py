#!/usr/bin/env python3
"""Factor even-length CA truth tables by cyclic pair rotations.

Use the even or odd lane alone to choose the rotation. Its necklace
class selects a bank and the other lane supplies the within-bank address.
Break ties deterministically, and undo the same rotation on both outputs.
"""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG
from seed9.shallow import join
from unified_ca import f


def rotate(x, n, k):
    return ((x >> k) | (x << (n - k))) & ((1 << n) - 1)


def spread(x):
    return sum((x >> i & 1) << (i * 2) for i in range(x.bit_length()))


def orientation(z, m, low, parity, mode):
    """Choose a common phase that maximizes constant output cofactors."""
    if mode == "first":
        return 0
    if mode == "high":
        return low
    n = 2 * m
    words = [
        f((spread(z) << parity) | (spread(v) << (1 - parity)), n) for v in range(1 << m)
    ]

    def cost(k):
        patterns = [set() for j in range(n)]
        links = 0
        blocks = set()
        for h in range(1 << (m - low)):
            block = [words[rotate(h << low | i, m, -k % m)] for i in range(1 << low)]
            if mode == "fold":
                code = tuple(block)
                if code in blocks:
                    continue
                blocks.add(code)
            vec = [
                sum((v >> j & 1) << i for i, v in enumerate(block)) for j in range(n)
            ]
            full = (1 << (1 << low)) - 1
            links += sum(x != 0 for x in vec) + len(set(vec) - {0, full})
            for x, row in zip(vec, patterns):
                if x not in (0, full):
                    row.add(x)
        return links + sum(map(len, patterns))

    return min(range(m), key=cost)


def build(n, parity, low, fast, mode, transpose, stabilize, cluster):
    m = n // 2
    g = AIG(n)
    key = g.inputs[parity::2]
    data = g.inputs[1 - parity :: 2]

    def decode(signals):
        return [
            g.AND_n([t ^ 1 ^ ((i >> j) & 1) for j, t in enumerate(signals)])
            for i in range(1 << len(signals))
        ]

    orbit = defaultdict(list)
    positions = [[] for _ in range(m)]
    offsets = {}
    rules = defaultdict(list)
    periods = {}
    for x, term in enumerate(decode(key)):
        z, k = min((rotate(x, m, k), k) for k in range(m))
        if z not in offsets:
            offsets[z] = orientation(z, m, low, parity, mode)
        offset = offsets[z]
        k = (k + offset) % m
        z = rotate(z, m, offset)
        orbit[z].append(term)
        p = next(i for i in range(1, m + 1) if rotate(z, m, i) == z) if stabilize else m
        periods[z] = p
        if p == m:
            positions[k].append(term)
        else:
            rules[p, k % p].append(term)
    if rules:
        # For periodic keys, break ties by minimizing the other lane under
        # the subgroup of rotations that preserves the chosen key.
        by_word = decode(data)
        for (p, residue), terms in rules.items():
            valid = defaultdict(list)
            for word, bit in enumerate(by_word):
                _, pos = min((rotate(word, m, i), i) for i in range(residue, m, p))
                valid[pos].append(bit)
            for pos, flags in valid.items():
                positions[pos].append(g.AND(join(g, terms), join(g, flags)))
    sel = [join(g, p) for p in positions]

    def rotate_lits(items, stride):
        return [
            join(
                g,
                [
                    g.AND(s, items[(j + stride * k) % len(items)])
                    for k, s in enumerate(sel)
                ],
            )
            for j in range(len(items))
        ]

    aligned = rotate_lits(data, 1)

    def part(start, stop):
        if not fast:
            return decode(aligned[start:stop])
        lanes = [
            decode([data[(j + k) % m] for j in range(start, stop)]) for k in range(m)
        ]
        return [join(g, [g.AND(s, b) for s, b in zip(sel, col)]) for col in zip(*lanes)]

    basis = part(0, low)
    bank = part(low, m)
    masks = {0: 0, (1 << len(basis)) - 1: 1}

    def lut(v):
        if v not in masks:
            pieces = [basis[j] for j in range(len(basis)) if (v >> j) & 1]
            masks[v] = g.OR_n(pieces)
            masks[v ^ ((1 << len(basis)) - 1)] = masks[v] ^ 1
        return masks[v]

    rows = [defaultdict(list) for _ in range(n)]
    grouped = defaultdict(list)
    for z, terms in orbit.items():
        tag = join(g, terms)
        left = spread(z) << parity
        for h, enable in enumerate(bank):
            period = periods[z]
            if period != m:
                start = h << low
                # Only aligned canonical words are reachable. Prefer merging
                # a partial cofactor with an already-built truth mask.
                care = sum(
                    1 << i
                    for i in range(len(basis))
                    if all(
                        (start | i) <= rotate(start | i, m, j)
                        for j in range(period, m, period)
                    )
                )
                if not care:
                    continue
            else:
                care = (1 << len(basis)) - 1
            addr = g.AND(tag, enable)
            values = [
                f(left | (spread(h << low | i) << (1 - parity)), n)
                for i in range(len(basis))
            ]
            group_id = 0 if cluster else addr
            grouped[group_id, care, tuple(values)].append(addr)
    for (_, care, values), addresses in grouped.items():
        addr = join(g, addresses)
        for j, row in enumerate(rows):
            v = sum(((y >> j) & 1) << i for i, y in enumerate(values))
            if care != (1 << len(basis)) - 1:
                v &= care
                if v == care:
                    v = (1 << len(basis)) - 1
                elif v:
                    v = next(
                        (w for w, x in masks.items() if w & care == v and x in row), v
                    )
            row[lut(v)].append(addr)
    if transpose:
        outputs = [
            join(g, [g.AND(x, t) for x, addrs in row.items() for t in addrs])
            for row in rows
        ]
    else:
        outputs = [
            join(g, [g.AND(x, join(g, addrs)) for x, addrs in row.items()])
            for row in rows
        ]
    return g, rotate_lits(outputs, -2)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=["ex295", "ex297", "ex299"])
    p.add_argument("out", type=Path)
    p.add_argument("--parity", type=int, choices=(0, 1), default=0)
    p.add_argument("--low", type=int, choices=(3, 4), default=4)
    p.add_argument("--fast", action="store_true")
    p.add_argument(
        "--orient", choices=("first", "high", "best", "fold"), default="first"
    )
    p.add_argument("--transpose", action="store_true")
    p.add_argument(
        "--stabilize",
        action="store_true",
        help="Reduce periodic keys using the data lane",
    )
    p.add_argument(
        "--cluster",
        action="store_true",
        help="Factor rows with identical output words before bit decoding",
    )
    a = p.parse_args()
    graph, y = build(
        int(a.bench[2:]) - 283,
        a.parity,
        a.low,
        a.fast,
        a.orient,
        a.transpose,
        a.stabilize,
        a.cluster,
    )
    print(a.bench, graph.write(a.out, y))
