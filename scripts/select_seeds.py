#!/usr/bin/env python3
"""Pick the GPU-stage seeds of one arm: per bench, the best raw frozen-score seed ("best")
and the smallest-AND seed ("small", if different).  Same rule for every arm, so budgets match.

    select_seeds.py ARM POINTS.tsv [POINTS.tsv ...] [--src-prefix P] > selected.tsv
"""
import argparse
import csv
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from frozen_score import frozen_fronts  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("arm")
    p.add_argument("points", nargs="+", type=Path)
    p.add_argument("--src-prefix", default="", help="only rows whose src starts with this")
    p.add_argument("--benches", nargs="*")
    p.add_argument("--pure", action="store_true", help="skip ABC post-pass variants (src containing '+')")
    a = p.parse_args()
    fronts = frozen_fronts(ROOT / "data/official/virtual_best_solver.tar.gz")
    per_delay = runpy.run_path(str(ROOT / "data/official/score_iwls2026.py"))["per_delay_scores"]
    pts = {}
    for path in a.points:
        for row in csv.DictReader(path.open(), delimiter="\t"):
            if not row["src"].startswith(a.src_prefix):
                continue
            if a.pure and "+" in row["src"]:
                continue
            if a.benches and row["bench"] not in a.benches:
                continue
            pts.setdefault(row["bench"], []).append((int(row["depth"]), int(row["ands"]), row["file"]))
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["arm", "bench", "tag", "file"])
    for bench in sorted(pts):
        cand = pts[bench]
        score = lambda q: sum(per_delay([q], fronts[bench]))
        best = min(cand, key=lambda q: (-score(q), q[1], q[0], q[2]))
        small = min(cand, key=lambda q: (q[1], q[0], q[2]))
        w.writerow([a.arm, bench, "best", best[2]])
        if small[2] != best[2]:
            w.writerow([a.arm, bench, "small", small[2]])


if __name__ == "__main__":
    main()
