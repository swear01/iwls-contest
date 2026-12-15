#!/usr/bin/env python3
"""Generate self-controlled butterflies ex285..289.

Example: python3 gen/seed9/twist.py ex289 fused 0 2 raw.aig
The final two integers select the tie bit and XOR cofactor depth.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(n, mode, tie=0, push=0):
    g = AIG(n)
    x = g.inputs
    k = [g.XOR(x[i], x[i + n - 4]) for i in range(4)]
    pairs = [(g.AND(a, b), g.OR(a, b)) for a, b in zip(x[::2], x[1::2])]

    def choose(s, a, b):
        return tuple(g.MUX(s, v, u) for u, v in zip(a, b))

    def encode(ab):
        p, q = ab
        return (g.OR(p, g.AND(k[0], q)), g.OR(p, g.AND(k[0] ^ 1, q)))

    # The second pair matters only when the first pair is mixed. When
    # both are mixed the normalized pairs are identical, so one raw
    # bit from the second pair breaks all ties, even for a singleton.
    flips = []
    for i in range(0, n - 2, 4):
        sel = g.MAJ(x[i], x[i + 1], x[min(i + 2 + tie, n - 1)])
        flips.append(g.XNOR(sel, k[1]))

    # Alternatively, precompute four direction-independent thresholds
    # at each full quartet. Choose its lanes before bit orientation.
    data = [v for pair in pairs for v in encode(pair)]
    if n % 2:
        data.append(x[-1])
    limit = (n // 4) * 4 if mode == "pick" else 0
    for i in range(0, limit, 4):
        p, q = pairs[i // 2]
        r, s = pairs[i // 2 + 1]
        a = (g.OR(p, g.AND(q ^ 1, r)), g.OR(p, s))
        b = (g.AND(q, r), g.AND(q, g.OR(p ^ 1, s)))
        data[i : i + 4] = encode(choose(k[1], a, b)) + encode(choose(k[1], b, a))

    # Commute XOR through previous switches only on the control paths.
    deps = {}

    def route(s, a, b):
        y = g.MUX(s, b, a)
        deps[y] = (s, a, b)
        return y

    def pol(y, c, d):
        if d and y in deps:
            s, u, v = deps[y]
            return g.MUX(s, pol(v, c, d - 1), pol(u, c, d - 1))
        return g.XNOR(y, c)

    for stage, stride in enumerate((2, 4, 8), 1):
        prev = data[:]
        for i in range(n - stride):
            if i & stride or (stage == 1 and i < limit):
                continue
            j = i + stride
            if stage == 1:
                s = flips[i // 4]
            else:
                d = 0 if mode == "trim" and i >= 8 else push
                s = pol(prev[i ^ 1], k[stage], d)
            data[i], data[j] = route(s, prev[i], prev[j]), route(s, prev[j], prev[i])
    return g, data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(285, 290)])
    p.add_argument("mode", choices=["fused", "pick", "trim"])
    p.add_argument("tie", type=int, choices=[0, 1])
    p.add_argument("push", type=int, choices=[0, 1, 2])
    p.add_argument("out", type=Path)
    args = p.parse_args()
    g, bits = build(int(args.bench[2:]) - 273, args.mode, args.tie, args.push)
    print(g.write(args.out, bits))
