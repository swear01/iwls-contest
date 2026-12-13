#!/usr/bin/env python3
"""Summarise fpunary seeds vs VBS and ABC generic seeds (raw seed score, before GPU stage).
score(bench) = mean over VBS depths L of floor(100 * VBS(L) / min{ands : depth <= L})."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_points(path, pred=lambda r: True):
    pts = {}
    if not Path(path).exists():
        return pts
    with open(path) as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if pred(r):
                pts.setdefault(r["bench"], []).append((int(r["depth"]), int(r["ands"]), r["src"]))
    return pts


def vbs():
    out = {}
    for ln in (ROOT / "data/vbs_fronts.tsv").read_text().splitlines()[1:]:
        b, pts = ln.split("\t")
        out[b] = [tuple(map(int, p.split(":"))) for p in pts.split()]
    return out


def score(front, pts):
    if not pts:
        return 0
    tot = 0
    for L, a in front:
        best = min((n for d, n, _ in pts if d <= L), default=None)
        tot += 0 if best is None else min(100, 100 * a // best) if False else (100 * a // best if best else 0)
    return tot / len(front)


def main():
    V = vbs()
    ours = load_points(ROOT / "seeds/points.tsv", lambda r: r["src"].startswith("fpunary/"))
    gen = load_points(ROOT / "run/abc/points.tsv")
    benches = sys.argv[1:] or [f"ex{i}" for i in range(200, 240)]
    print("bench\tvbs_min\tabc_score\tours_score\tboth\tbest_small(ours)\tbest_shallow(ours)\tbest_src")
    for b in benches:
        o = ours.get(b, [])
        gn = gen.get(b, [])
        small = min(o, key=lambda t: (t[1], t[0])) if o else None
        shal = min(o, key=lambda t: (t[0], t[1])) if o else None
        print(f"{b}\t{min(a for _, a in V[b])}@{max(d for d, _ in V[b])}\t{score(V[b], gn):.1f}\t{score(V[b], o):.1f}\t"
              f"{score(V[b], o + gn):.1f}\t{small[1]}@{small[0]}\t{shal[1]}@{shal[0]}\t{small[2]}" if o else
              f"{b}\t-\t{score(V[b], gn):.1f}\t0\t-\t-\t-\t-")


if __name__ == "__main__":
    main()
