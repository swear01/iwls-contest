"""Three exponent lanes sharing four-input mantissa functions for binary16 roots."""

import argparse
import importlib
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import reference_columns
from seed11.power import quotient
from seed13.shallowfp import bank
from structured_lib import G


@lru_cache(None)
def values(b):
    f = importlib.import_module(b).f
    return [
        f((15 + r) * 1024 + i) for r in range(3) for i in range(1024)
    ], reference_columns(f, 16, 16)


def dec(g, x):
    if len(x) == 1:
        return [x[0] ^ 1, x[0]]
    cut = len(x) // 2
    low, high = dec(g, x[:cut]), dec(g, x[cut:])
    return [g.AND(a, b) for b in high for a in low]


def build(b, seed, perm, cap=4):
    inv = b == "ex239"
    g = G(16)
    m, e, s = g.inputs[:10], g.inputs[10:15], g.inputs[15]
    tail, _, _, nan = quotient(g, e, g.OR_n(m), g.AND_n(m), inv, True)
    tail.append(g.AND(s, nan ^ 1))
    exp = dec(g, e)
    r = [g.OR_t([exp[i] for i in range(1, 31) if i % 3 == j]) for j in range(3)]
    vals, ref = values(b)
    order = list(perm) + [i for i in range(10) if i not in perm]
    addr = [m[i] for i in order]
    hi = dec(g, addr[4:])
    key = [sum(((x >> j) & 1) << i for j, i in enumerate(order)) for x in range(1024)]
    masks = set()
    cols = []
    for j in range(10):
        lanes = []
        for z in range(3):
            groups = defaultdict(list)
            for h, literal in enumerate(hi):
                a = sum(
                    (vals[1024 * z + key[16 * h + t]] >> j & 1) << t for t in range(16)
                )
                groups[a].append(literal)
                masks.add(a)
            lanes.append(groups)
        cols.append(lanes)
    functions = bank(g, addr[:4], masks, cap, seed)
    outputs = []
    for j, lanes in enumerate(cols):
        parts = [nan] if j == 9 else []
        for z, groups in enumerate(lanes):
            flip = int(len(groups.get(65535, [])) > len(groups.get(0, [])))
            terms = [
                g.AND(g.OR_t(hs), functions[mask] ^ flip) for mask, hs in groups.items()
            ]
            parts.append(g.AND(r[z], g.OR_t(terms) ^ flip))
        outputs.append(g.OR_t(parts))
    out = outputs + tail
    if g.simulate(out) != ref:
        raise ValueError("incorrect outputs")
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=["ex237", "ex239"])
    p.add_argument("output", type=Path)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--low", default="0123")
    p.add_argument("--cap", type=int, default=4)
    a = p.parse_args()
    if len(set(a.low)) != 4 or len(a.low) != 4 or not a.low.isdigit():
        p.error("four distinct bit indices required")
    g, out = build(a.bench, a.seed, list(map(int, a.low)), a.cap)
    print(g.write(a.output, out))
