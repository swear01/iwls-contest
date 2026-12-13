#!/usr/bin/env python3
"""Quick raw-seed score of fp8bin points (and ABC generic seeds) vs the frozen VBS fronts."""
import csv, sys
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
vbs = {}
for line in open(ROOT / "data/vbs_fronts.tsv"):
    b, *pts = line.split()
    if b.startswith("ex"):
        vbs[b] = [tuple(map(int, p.split(":"))) for p in pts]
def load(path, filt):
    pts = defaultdict(list)
    for r in csv.DictReader(open(path), delimiter="\t"):
        if filt(r):
            pts[r["bench"]].append((int(r["depth"]), int(r["ands"]), r["src"]))
    return pts
def score(b, pts):
    s = []
    for L, A in vbs[b]:
        c = [a for d, a, _ in pts if d <= L]
        s.append(int(100 * A / min(c)) if c else 0)
    return sum(s) / len(s)
ours = load(ROOT / "seeds/points.tsv", lambda r: r["src"].startswith("fp8bin/"))
abc = load(ROOT / "run/abc/points.tsv", lambda r: True)
for b in sorted(vbs):
    if not ("ex240" <= b <= "ex249"):
        continue
    best = sorted(ours[b], key=lambda p: p[1])[:1]
    sh = sorted(ours[b])[:1]
    print(f"{b}  ours {score(b, ours[b]):5.1f}  abc {score(b, abc[b]):5.1f}  both {score(b, ours[b] + abc[b]):5.1f}  "
          f"small {best[0][1] if best else '-'}@{best[0][0] if best else '-'}  shallow {sh[0][1] if sh else '-'}@{sh[0][0] if sh else '-'}  vbs {vbs[b][0]} {vbs[b][-1]}")
