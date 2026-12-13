#!/usr/bin/env python3
"""Score every arm against the frozen VBS with the official scorer; per bench and per category.

Writes run/scores.tsv (per bench x arm) and run/scores-category.tsv, prints the category table.
Arms (all points are verified-equivalent rows):
  abc_raw     ABC generic seeds (collapse/strash, sop/fx, muxes)
  abc_gpu     abc_raw + GPU branches on its selected seeds
  sem_raw     semantic seeds, structure only (src without '+')
  sem_gpu     sem_raw + GPU branches on its selected seeds
  semx_raw    semantic seeds incl. ABC post-pass variants ('+...')
  semx_gpu    semx_raw + GPU branches on its selected seeds
  union_gpu   abc_gpu + semx_gpu
  ds_old      DeepSeek points + polish left by iwls-seed (old binary, 5 benches)
  ds_gpu      DeepSeek raw + GPU branches with this binary
"""
import csv
import glob
import runpy
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from frozen_score import frozen_fronts  # noqa: E402

CATS = [
    ("bf16 unary", 200, 219), ("fp16 unary", 220, 239), ("FP8 E4M3 bin", 240, 244),
    ("FP8 E5M2 bin", 245, 249), ("dot/FMA", 250, 254), ("umul", 255, 259), ("smul", 260, 264),
    ("udiv", 265, 269), ("square", 270, 274), ("isqrt", 275, 279), ("prefix-parity", 280, 284),
    ("butterfly", 285, 289), ("rot+chi", 290, 294), ("ring CA", 295, 299),
]


def load(paths, keep=lambda r: True):
    pts = defaultdict(list)
    for path in paths:
        if not Path(path).exists():
            continue
        for r in csv.DictReader(open(path), delimiter="\t"):
            if keep(r):
                pts[r["bench"]].append((int(r["depth"]), int(r["ands"]), r["file"]))
    return pts


def union(*ps):
    out = defaultdict(list)
    for p in ps:
        for b, v in p.items():
            out[b] += v
    return out


def main():
    # GPU frontiers: run/v6-* (default caps vbs6, final) or run/gpu-* (old D+{0,2,5,10,20} caps)
    prefix = sys.argv[1] if len(sys.argv) > 1 else "v6"
    suffix = "" if prefix == "v6" else "-plus"
    fronts = frozen_fronts(ROOT / "data/official/virtual_best_solver.tar.gz")
    off = runpy.run_path(str(ROOT / "data/official/score_iwls2026.py"))
    per_delay, pareto = off["per_delay_scores"], off["pareto_filter"]
    seeds = ROOT / "seeds/points.tsv"
    gpu = lambda arm: sorted(glob.glob(str(ROOT / f"run/{prefix}-*/{arm}/points.tsv")))
    arms = {}
    arms["abc_raw"] = load([ROOT / "run/abc/points.tsv"])
    arms["abc_gpu"] = union(arms["abc_raw"], load(gpu("abc")))
    arms["sem_raw"] = load([seeds], lambda r: "+" not in r["src"])
    arms["sem_gpu"] = union(arms["sem_raw"], load(gpu("sem")))
    arms["semx_raw"] = load([seeds])
    arms["semx_gpu"] = union(arms["semx_raw"], load(gpu("semabc")), load(gpu("sem")))
    arms["union_gpu"] = union(arms["abc_gpu"], arms["semx_gpu"])
    arms["ds_old"] = load([ROOT / "run/deepseek/deepseek.points.tsv", ROOT / "run/deepseek/deepseek-polish.tsv"])
    arms["ds_gpu"] = union(load([ROOT / "run/deepseek/deepseek.points.tsv"]), load(gpu("deepseek")))
    names = list(arms)
    benches = sorted(fronts)
    score = {}
    for b in benches:
        for a in names:
            p = arms[a].get(b, [])
            score[b, a] = mean(per_delay(pareto(sorted(p)), fronts[b])) if p else 0.0
    with open(ROOT / f"run/scores{suffix}.tsv", "w") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", *names])
        for b in benches:
            w.writerow([b, *(f"{score[b, a]:.2f}" for a in names)])
    rows = []
    for cat, lo, hi in CATS:
        bs = [f"ex{i}" for i in range(lo, hi + 1)]
        rows.append([cat, f"ex{lo}-{hi}", *(f"{mean(score[b, a] for b in bs):.2f}" for a in names)])
    rows.append(["ALL", "100", *(f"{mean(score[b, a] for b in benches):.2f}" for a in names)])
    ds = ["ex249", "ex255", "ex260", "ex269", "ex277"]
    rows.append(["DeepSeek-5", "5", *(f"{mean(score[b, a] for b in ds):.2f}" for a in names)])
    with open(ROOT / f"run/scores-category{suffix}.tsv", "w") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["category", "benches", *names])
        w.writerows(rows)
    print("\t".join(["category", "benches", *names]))
    for r in rows:
        print("\t".join(r))


if __name__ == "__main__":
    main()
