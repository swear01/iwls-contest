#!/usr/bin/env python3
"""Quick VBS score of seed points (brief formula), per bench.

    intarith_score.py [--points seeds/points.tsv] [--src-prefix intarith/] [--tsv gen-output.txt] [benches...]

--tsv reads generator output lines `bench name status ands lev` (unverified, for exploring).
"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fronts():
    fr = {}
    for line in open(ROOT / "data/vbs_fronts.tsv"):
        b, *rest = line.split("\t")
        if b == "bench":
            continue
        fr[b] = [tuple(map(int, p.split(":"))) for p in rest[0].split()]
    return fr


def score(points, front):
    s = []
    for L, va in front:
        best = min((a for d, a in points if d <= L), default=None)
        s.append(0 if best is None else min(100, 100 * va // best) if False else (0 if best is None else (100 * va) // best))
    return sum(s) / len(s)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--points", nargs="*", default=[])
    p.add_argument("--src-prefix", default="")
    p.add_argument("--tsv", nargs="*", default=[])
    p.add_argument("benches", nargs="*")
    a = p.parse_args()
    pts = defaultdict(list)
    best = defaultdict(dict)
    for f in a.points:
        for row in csv.reader(open(f), delimiter="\t"):
            if not row or row[0] == "bench" or not row[1].startswith(a.src_prefix):
                continue
            pts[row[0]].append((int(row[2]), int(row[3]), row[1]))
    for f in a.tsv:
        for line in open(f):
            r = line.split("\t")
            if len(r) < 5 or r[2] in ("SIMFAIL",) or r[2].startswith("dup"):
                continue
            pts[r[0]].append((int(r[4]), int(r[3]), r[1]))
    fr = fronts()
    tot = []
    for b in sorted(pts):
        if a.benches and b not in a.benches:
            continue
        P = pts[b]
        sc = score([(d, n) for d, n, _ in P], fr[b])
        tot.append(sc)
        # pareto
        par = []
        for d, n, s in sorted(P):
            if not par or n < par[-1][1]:
                par.append((d, n, s))
        vb = " ".join(f"{d}:{n}" for d, n in fr[b])
        print(f"{b}\tscore={sc:.1f}\tours: " + " ".join(f"{n}@{d}({s})" for d, n, s in par))
        print(f"\t\tvbs: {vb}")
    if tot:
        print(f"MEAN {sum(tot)/len(tot):.2f} over {len(tot)}")


if __name__ == "__main__":
    main()
