#!/usr/bin/env python3
"""'As if we had entered' score: rebuild each bench's VBS as the Pareto front of
(frozen VBS ∪ our arm), exactly as STEP 3 of the official scorer does when our files are one
more team, then score the arm against that new VBS with the official per-delay rule.
No score can exceed 100 here.  Prints the 100-bench mean per arm and per category."""
import runpy
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sa = runpy.run_path(str(ROOT / "scripts/score_all.py"), run_name="lib")
from frozen_score import frozen_fronts  # noqa: E402

off = runpy.run_path(str(ROOT / "data/official/score_iwls2026.py"))
per_delay, pareto = off["per_delay_scores"], off["pareto_filter"]
fronts = frozen_fronts(ROOT / "data/official/virtual_best_solver.tar.gz")
load, union, glob = sa["load"], sa["union"], sa["glob"]
g = lambda arm: sorted(glob.glob(str(ROOT / f"run/v6-*/{arm}/points.tsv")))
abc = union(load([ROOT / "run/abc/points.tsv"]), load(g("abc")))
semx = union(load([ROOT / "seeds/points.tsv"]), load(g("semabc")), load(g("sem")))
arms = {"abc_gpu": abc, "semx_gpu": semx, "union_gpu": union(abc, semx)}
res = {}
for name, pts in arms.items():
    for b in sorted(fronts):
        ours = pareto(sorted(pts.get(b, [])))
        vbs = pareto([(d, a, None, None) for d, a, *_ in fronts[b]] + [(d, a, None, None) for d, a, *_ in ours])
        res[name, b] = mean(per_delay(ours, vbs)) if ours else 0.0
        if name == "union_gpu":
            res["frozen_team_share", b] = None
for name in arms:
    print(name, "joined-VBS mean:", round(mean(res[name, b] for b in fronts), 2))
for cat, lo, hi in sa["CATS"]:
    bs = [f"ex{i}" for i in range(lo, hi + 1)]
    print(f"{cat:14s}", *(f"{mean(res[n, b] for b in bs):6.2f}" for n in arms))
