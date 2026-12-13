#!/usr/bin/env python3
"""Depth-coverage control: score semx_raw + GPU points of each cap mode (run/depthcov-<mode>)
on the benches in run/sel-depthcov.tsv, plus GPU seconds and candidate counts per mode."""
import csv
import runpy
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from frozen_score import frozen_fronts  # noqa: E402

fronts = frozen_fronts(ROOT / "data/official/virtual_best_solver.tar.gz")
off = runpy.run_path(str(ROOT / "data/official/score_iwls2026.py"))
per_delay, pareto = off["per_delay_scores"], off["pareto_filter"]
benches = sorted({r["bench"] for r in csv.DictReader(open(ROOT / "run/sel-depthcov.tsv"), delimiter="\t")})
raw = defaultdict(list)
for r in csv.DictReader(open(ROOT / "seeds/points.tsv"), delimiter="\t"):
    raw[r["bench"]].append((int(r["depth"]), int(r["ands"]), r["file"]))
capped = lambda b, p: mean(min(100, s) for s in per_delay(pareto(sorted(p)), fronts[b]))
score = lambda b, p: mean(per_delay(pareto(sorted(p)), fronts[b]))
print("mode\tgpu_s\tcands\t" + "\t".join(benches) + "\tmean\tmean_capped100")
for mode in ("none", "plus", "vbs6", "vbs"):
    pts = defaultdict(list, {b: list(v) for b, v in raw.items()})
    gpu = cands = 0.0
    if mode != "none":
        d = ROOT / f"run/depthcov-{mode}"
        for arm in ("sem", "semabc"):
            f = d / arm / "points.tsv"
            for r in csv.DictReader(open(f), delimiter="\t"):
                pts[r["bench"]].append((int(r["depth"]), int(r["ands"]), r["file"]))
        for r in csv.DictReader(open(d / "jobs.tsv"), delimiter="\t"):
            gpu += float(r["gpu_seconds"] or 0)
            cands += int(r["verified"])
    s = [score(b, pts[b]) for b in benches]
    c = [capped(b, pts[b]) for b in benches]
    print(f"{mode}\t{gpu:.0f}\t{cands:.0f}\t" + "\t".join(f"{x:.1f}" for x in s) + f"\t{mean(s):.2f}\t{mean(c):.2f}")
