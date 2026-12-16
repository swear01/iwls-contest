"""Choose four fraction inputs for a shared bank in shallow bfloat16 circuits."""

import argparse
import importlib
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import reference_columns
from seed12.bf import exponent, tree
from seed13.shallowfp import bank, select
from structured_lib import G


@lru_cache(None)
def truth(b):
    f = importlib.import_module(b).f
    return reference_columns(f, 16, 16), [
        f(127 * 128 + (i % 128) - 128 * (i // 128)) % 128 for i in range(256)
    ]


def root(g):
    m, e, s = g.inputs[:7], g.inputs[7:15], g.inputs[15]
    anye = tree(g, e)
    full = g.AND_n(e)
    nan = g.OR(g.AND(s, anye), g.AND(full, tree(g, m)))
    sat = g.OR(g.AND(s, anye), full)
    normal = g.AND_n([s ^ 1, anye, full ^ 1])
    bits = [g.XOR(e[j + 1], tree(g, e[: j + 1]) ^ 1) ^ int(j == 6) for j in range(7)]
    bits.append(g.AND(e[7], tree(g, e[:7])))
    tail = [g.OR(sat, g.AND(anye, v)) for v in bits] + [g.AND(s, anye ^ 1)]
    return normal, nan, tail


def build(b, order, cap):
    ref, data = truth(b)
    g = G(16)
    live, nan, tail = root(g) if b == "ex213" else exponent(g, b)
    x = g.inputs[:7] + ([g.inputs[7] ^ 1] if b == "ex213" else [])
    perm = list(order) + [i for i in range(len(x)) if i not in order]
    addr = [x[i] for i in perm]
    columns = []
    vals = [
        data[sum((i >> j & 1) << k for j, k in enumerate(perm))]
        for i in range(1 << len(x))
    ]
    for j in range(7):
        col = defaultdict(list)
        for row in range(1 << (len(x) - 4)):
            col[
                sum(
                    (v >> j & 1) << u
                    for u, v in enumerate(vals[16 * row : 16 * row + 16])
                )
            ].append(row)
        columns.append(col)
    table = bank(g, addr[:4], set().union(*columns), cap, 1)
    out = []
    for j, col in enumerate(columns):
        inv = int(len(col.get(65535, [])) > len(col.get(0, [])))
        terms = [
            g.AND(select(g, addr[4:], hs, True), table[t] ^ inv)
            for t, hs in col.items()
        ]
        y = g.AND(live, g.OR_t(terms) ^ inv)
        out.append(y if j < 6 else g.OR(y, nan))
    out += tail
    if g.simulate(out) != ref:
        raise ValueError(b)
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=["ex213", "ex214", "ex216", "ex218"])
    p.add_argument("out", type=Path)
    p.add_argument("--low", default="0123")
    p.add_argument("--cap", type=int, default=5)
    a = p.parse_args()
    if len(a.low) != 4 or len(set(a.low)) != 4 or not set(a.low) <= set("0123456"):
        p.error("choose four distinct fraction bits")
    g, y = build(a.bench, tuple(map(int, a.low)), a.cap)
    print(g.write(a.out, y))
