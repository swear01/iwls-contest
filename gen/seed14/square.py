"""Binary16 square with a shared fraction bank and carry folded into the low exponent."""

import argparse
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import reference_columns
from ex232 import f
from seed13.shallowfp import bank, select
from structured_lib import G


@lru_cache(None)
def truth():
    return reference_columns(f, 16, 16)


def build(order, cap, seed):
    g = G(16)
    live, nan, tail = square_front(g)
    permutation = list(order) + [i for i in range(10) if i not in order]
    inputs = [g.inputs[i] for i in permutation]
    values = [
        f(15 * 1024 + sum((x >> j & 1) << bit for j, bit in enumerate(permutation)))
        for x in range(1024)
    ]
    columns = []
    for j in range(10):
        groups = defaultdict(list)
        for i in range(64):
            mask = sum(
                (v >> j & 1) << k for k, v in enumerate(values[16 * i : 16 * i + 16])
            )
            groups[mask].append(i)
        columns.append(groups)
    wires = bank(g, inputs[:4], set().union(*columns), cap, seed)
    low = []
    for j, groups in enumerate(columns):
        phase = int(len(groups[65535]) > len(groups[0]))
        terms = [
            g.AND(wires[t] ^ phase, select(g, inputs[4:], rows, True))
            for t, rows in groups.items()
            if rows
        ]
        v = g.AND(live, g.OR_t(terms) ^ phase)
        low.append(g.OR(v, nan) if j == 9 else v)
    out = low + tail
    if g.simulate(out) != truth():
        raise ValueError("output mismatch")
    return g, out


def square_front(g):
    e = g.inputs[10:15]
    m = g.inputs[:10]
    # m=424 is the first product rounded up to the next exponent.
    # 424 = 256 + 128 + 32 + 8.
    carry = g.OR_t(
        [m[9], g.AND_t([m[8], m[7], g.OR_t([m[6], g.AND(m[5], g.OR(m[4], m[3]))])])]
    )
    big = g.AND(e[4], g.OR(e[3], g.AND_n(e[:3])))
    live = g.AND(big ^ 1, g.OR(e[4], e[3]))
    nan = g.AND(g.AND_n(e), g.OR_n(m))
    u = e[:3] + [e[3] ^ 1]
    bits = [carry ^ 1] + [g.XOR(v, g.AND_t([carry] + u[:i])) for i, v in enumerate(u)]
    return live, nan, [g.OR(big, g.AND(live, v)) for v in bits] + [0]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--bits", default="0123")
    p.add_argument("--cap", type=int, default=5)
    p.add_argument("--seed", type=int, default=0)
    a = p.parse_args()
    if len(a.bits) != 4 or not a.bits.isdigit() or len(set(a.bits)) != 4:
        p.error("four distinct indices")
    g, y = build(list(map(int, a.bits)), a.cap, a.seed)
    print(g.write(a.out, y))
