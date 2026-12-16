"""Selective one-hot decoding for the two upcoming switch directions."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aiglib import AIG


def build(n, mask, separate=False):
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
        offset = {0: 0, 2: 3, 3: 6}[stage] if separate else 0
        if (mask >> (j // 4 + offset)) & 1 or j >= 12:
            # P<=Q and R<=S encode the weights of two adjacent pairs.
            # With direction zero the two lanes have thresholds
            # (P+!Q R, P+S) and (Q R, Q(!P+S)). Fold t into these
            # expressions, so both oriented bits arrive at level four.

            p, q = g.AND(x[j], x[j + 1]), g.OR(x[j], x[j + 1])
            r, s = g.AND(x[j + 2], x[j + 3]), g.OR(x[j + 2], x[j + 3])
            t = k[0] ^ (i & 1)
            a = g.OR(g.OR(p, g.AND(q ^ 1, r)), g.AND(s, t))
            b = g.AND(g.AND(q, g.OR(p ^ 1, s)), g.OR(r, t))
            h = k[1] ^ ((i >> 1) & 1)
            if stage:
                return g.OR_n(
                    g.AND(g.AND(h ^ u, k[stage] ^ v), (a if u else b) ^ v)
                    for u in range(2)
                    for v in range(2)
                )
            return g.MUX(h, b, a)
        r = x[j + 2]
        f = g.XNOR(g.MAJ(x[j], x[j + 1], r), k[1])
        return g.MUX(f, pair(i ^ 2, stage), pair(i, stage))

    def half(i, stage):
        if (i ^ 4) >= n:
            return lane(i, stage)
        f = lane((i & ~4) ^ 1, 2)
        return g.MUX(f, lane(i ^ 4, stage), lane(i, stage))

    out = []
    for i in range(n):
        if (i ^ 8) >= n:
            out.append(half(i, 0))
        else:
            out.append(g.MUX(half((i & ~8) ^ 1, 3), half(i ^ 8, 0), half(i, 0)))
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("root", type=Path)
    p.add_argument("--separate", action="store_true")
    args = p.parse_args()
    root = args.root.resolve()
    with open("all.tsv", "w") as f:
        print("bench", "knob", "file", "depth", "ands", sep="\t", file=f)
        for n in [13, 15, 16] if args.separate else [13, 15, 14, 16, 12]:
            bench = f"ex{n + 273}"
            truth = [
                int(s, 2)
                for s in (root / "data/truth" / f"{bench}.truth").read_bytes().split()
            ]
            best = {}
            for m in range(512 if args.separate else 8):
                g, y = build(n, m, args.separate)
                if g.simulate(y) != truth:
                    raise ValueError((bench, m))
                if args.separate:
                    best.setdefault(tuple(g.nodes), m)
                else:
                    best[m] = m
            order = sorted(best, key=len)[:8] if args.separate else best
            for key in order:
                m = best[key]
                g, y = build(n, m, args.separate)
                path = f"{bench}_{m}.aig"
                a, d = g.write(path, y)
                prefix = "sep" if args.separate else "split"
                print(bench, f"{prefix}/m{m}", path, d, a, sep="\t", file=f)
