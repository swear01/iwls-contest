#!/usr/bin/env python3
"""Generate butterfly networks with polarity predicates in both phases.
python3 gen/seed11/fly.py ex289 wing 12 out.aig

Wing absorbs the orientation bit into two asymmetric threshold expressions
before exchanging the lanes. Pola instead computes both polarities of
the upcoming switch controls through the preceding exchanges.

"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(n, arch, depth):
    g = AIG(n)
    x = g.inputs
    k = [g.XOR(x[j], x[n - 4 + j]) for j in range(4)]

    def pair(i, stage):
        # Oriented bit of a pair and its XNOR with a later direction.
        j = i & ~1
        if j + 1 == n:
            return g.XNOR(x[j], k[stage]) if stage else x[j]
        p, q = g.AND(x[j], x[j + 1]), g.OR(x[j], x[j + 1])
        t = k[0] ^ (i & 1)
        c = k[stage]
        if j == 0 or j == ((n - 4) & ~1):
            a, b = (0, n - 4) if j == 0 else (n - 4, 0)
            d = g.MUX(x[b] ^ (i & 1), x[a ^ 1], x[a])
        else:
            d = g.OR(p, g.AND(q, t))
        if not stage:
            return d
        if g.depth(d) <= 3:
            return g.XNOR(d, c)
        # XNOR(d,c) where d=P+Qt=Q(P+t), in five levels.
        hi = g.AND(g.AND(p ^ 1, c), g.AND(q, t) ^ 1)
        lo = g.AND(g.AND(q, c ^ 1), g.AND(p ^ 1, t ^ 1) ^ 1)
        return g.AND(hi ^ 1, lo ^ 1)

    def lane(i, stage):
        j = i & ~3
        if (i ^ 2) >= n:
            return pair(i, stage)
        if j == 12 and n == 15:
            # A three-wire tail sorts into a single normalised bit and a raw bit.
            p, q = g.AND(x[j], x[j + 1]), g.OR(x[j], x[j + 1])
            a = g.OR(p, g.AND(x[j + 2], g.OR(q ^ 1, k[0])))
            b = g.AND(q, g.OR(x[j + 2], g.AND(p ^ 1, k[0])))
            return g.MUX(k[1] ^ ((i >> 1) & 1), b, a)
        if arch == "wing" or j >= 12:
            # P<=Q and R<=S encode the weights of two adjacent pairs.
            # With direction zero the two lanes have thresholds
            # (P+!Q R, P+S) and (Q R, Q(!P+S)). Fold t into these
            # expressions, so both oriented bits arrive at level four.
            if stage:
                return g.XNOR(lane(i, 0), k[stage])
            p, q = g.AND(x[j], x[j + 1]), g.OR(x[j], x[j + 1])
            r, s = g.AND(x[j + 2], x[j + 3]), g.OR(x[j + 2], x[j + 3])
            t = k[0] ^ (i & 1)
            a = g.OR(g.OR(p, g.AND(q ^ 1, r)), g.AND(s, t))
            b = g.AND(g.AND(q, g.OR(p ^ 1, s)), g.OR(r, t))
            return g.MUX(k[1] ^ ((i >> 1) & 1), b, a)
        r = x[j + 2]
        f = g.XNOR(g.MAJ(x[j], x[j + 1], r), k[1])
        return g.MUX(f, pair(i ^ 2, stage), pair(i, stage))

    def half(i, stage):
        if (i ^ 4) >= n:
            return lane(i, stage)
        f = lane((i & ~4) ^ 1, 2)
        if stage and depth == 14:
            return g.XNOR(half(i, 0), k[stage])
        return g.MUX(f, lane(i ^ 4, stage), lane(i, stage))

    out = []
    for i in range(n):
        if (i ^ 8) >= n:
            out.append(half(i, 0))
        else:
            out.append(g.MUX(half((i & ~8) ^ 1, 3), half(i ^ 8, 0), half(i, 0)))
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(285, 290)])
    p.add_argument("arch", choices=["wing", "pola"])
    p.add_argument(
        "depth", type=int, choices=[11, 12, 14], help="Target AIG depth before ABC"
    )
    p.add_argument("out", type=Path)
    a = p.parse_args()
    if (a.arch == "pola") != (a.depth == 11):
        p.error("pola accepts depth 11, wing accepts 12 or 14")
    g, y = build(int(a.bench[2:]) - 273, a.arch, a.depth)
    print(g.write(a.out, y))
