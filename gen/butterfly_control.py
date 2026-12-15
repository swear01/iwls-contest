#!/usr/bin/env python3
"""Butterflies with pair-weight logic or bit switches and control cofactors.

Example: python3 gen/butterfly_control.py ex285 --out seeds/butterfly6
The mask chooses which XOR control bits to predecode in a one-hot output bank.
"""

import argparse
import csv
import heapq
import importlib
import sys
from pathlib import Path

from aiglib import AIG, reference_columns

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ref"))
SIZES = {f"ex{i}": i - 273 for i in range(285, 290)}


def select(g, values, selectors):
    """Balance the final OR using actual signal arrival times."""
    if len(set(values)) == 1:
        return values[0]
    heap = []
    for j, bit in enumerate(values):
        enabled = g.AND_n([b ^ 1 ^ ((j >> i) & 1) for i, b in enumerate(selectors)])
        term = g.AND(enabled, bit)
        heapq.heappush(heap, (g.depth(term), term))
    while len(heap) > 1:
        term = g.OR(heapq.heappop(heap)[1], heapq.heappop(heap)[1])
        heapq.heappush(heap, (g.depth(term), term))
    return heap[0][1]


def weight_network(g, key, factored):
    """Encode weights 0,1,2 as (00,01,11), i.e. (both, either)."""

    def switch(a, b, ctrl):
        p, q = a
        r, s = b
        if factored:
            # The two identities p => q and r => s simplify each output.
            left = (g.OR(p, g.AND(q ^ 1, r)), g.OR(p, s))
            right = (g.AND(q, r), g.AND(q, g.OR(p ^ 1, s)))
        else:
            swap = g.XOR(ctrl, g.OR(p, g.AND(q, r)) ^ 1)
            ctrl, left, right = swap, a, b
        return tuple(
            tuple(g.MUX(ctrl, t, f) for t, f in zip(u, v))
            for u, v in [(right, left), (left, right)]
        )

    x = g.inputs
    lanes = [(g.AND(u, v), g.OR(u, v)) for u, v in zip(x[::2], x[1::2])]
    if len(x) == 12:
        for i in (0, 2, 4):
            lanes[i], lanes[i + 1] = switch(lanes[i], lanes[i + 1], 0)
        for i in (0, 1):
            lanes[i + 2], rest = switch(lanes[i], lanes[i + 2], key[2] ^ 1)
            lanes[i], lanes[i + 4] = switch(rest, lanes[i + 4], key[3])
        for i in (0, 2, 4):
            a, b = lanes[i : i + 2]
            lanes[i : i + 2] = [
                tuple(g.MUX(key[1], t, f) for t, f in zip(u, v))
                for u, v in [(b, a), (a, b)]
            ]
    else:
        for stage, stride in enumerate((1, 2, 4), 1):
            for i in range(7):
                j = i ^ stride
                if i < j < 7:
                    lanes[i], lanes[j] = switch(lanes[i], lanes[j], key[stage])
    return [g.MUX(key[0], v, u) for a in lanes for u, v in (a, a[::-1])]


def wire_network(g, key, factored):
    """Absorb ex289's final permutation into the switch on each dimension."""
    word = g.inputs[:]
    for stage, stride in enumerate((1, 2, 4, 8)):
        prev = word[:]
        for i in range(len(word) - stride):
            if i & stride:
                continue
            j = i + stride
            a, b = prev[i], prev[j]
            if stride == 1:
                word[i] = g.MAJ(a, b, key[0])
                word[j] = g.MAJ(a, b, key[0] ^ 1)
            elif factored:
                # Compute the two routes before the global direction arrives.
                first = g.MUX(prev[i ^ 1], a, b)
                other = g.MUX(prev[i ^ 1], b, a)
                word[i] = g.MUX(key[stage], other, first)
                word[j] = g.MUX(key[stage], first, other)
            else:
                swap = g.XOR(prev[i ^ 1], key[stage] ^ 1)
                word[i] = g.MUX(swap, b, a)
                word[j] = g.MUX(swap, a, b)
    return word


def build(bench, mask, factored):
    n = SIZES[bench]
    g = AIG(n)
    key = [g.XOR(g.inputs[i], g.inputs[i + n - 4]) for i in range(4)]
    split = [i for i in range(4) if mask >> i & 1]
    network = weight_network if n in (12, 14) else wire_network
    banks = []
    for j in range(1 << len(split)):
        ctrl = key[:]
        for pos, i in enumerate(split):
            ctrl[i] = (j >> pos) & 1
        banks.append(network(g, ctrl, factored))
    selectors = [key[i] for i in split]
    return g, [select(g, column, selectors) for column in zip(*banks)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", nargs="+", choices=SIZES)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--mask", nargs="+", type=int, choices=range(16), default=range(16)
    )
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "raw.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["bench", "knob", "file", "depth", "ands"])
        for bench in args.bench:
            n = SIZES[bench]
            ref = reference_columns(importlib.import_module(bench).f, n, n)
            for family in ("switch", "factored"):
                for mask in args.mask:
                    g, outputs = build(bench, mask, family == "factored")
                    if g.simulate(outputs) != ref:
                        raise ValueError((bench, family, mask))
                    path = args.out / f"{bench}_{family}_{mask}.aig"
                    a, d = g.write(path, outputs)
                    writer.writerow(
                        [bench, f"{family}/mask{mask}", path.resolve(), d, a]
                    )


if __name__ == "__main__":
    main()
