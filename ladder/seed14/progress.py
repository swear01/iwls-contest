"""Measure the fixed and recalculated scores at each saved checkpoint."""

import argparse
import csv
import runpy
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from frozen_score import frozen_fronts
from score_joined import BENCHES, ROOT, evaluate, measure, read_front, validate

STAGES = (
    "early",
    "stage2",
    "stage3",
    "stage4",
    "stage5",
    "broad",
    "start",
    "firstwave",
    "checknow",
    "lastpreview",
    "combined",
)


def measure_round(front, teams, frozen, scorer):
    points = read_front(front, set(BENCHES))
    fixed = []
    shallow = []
    minimum = []
    bigger = 0
    for b, targets in frozen.items():
        reward = scorer["per_delay_scores"](points[b], targets)
        capped = [min(x, 100) for x in reward]
        fixed.append(mean(capped))
        minimum.append(capped[0])
        for x, (l, v, *_) in zip(capped, targets):
            if l - targets[0][0] <= 2:
                shallow.append(x)
                bigger += min(a for d, a, _ in points[b] if d <= l) > v
    scores, totals, counts = evaluate({**teams, "ours": points}, scorer)
    wins = sum(scores["ours"][b] > scores["nup"][b] for b in BENCHES)
    return (
        sum(map(len, points.values())),
        f"{mean(minimum):.4f}",
        f"{mean(shallow):.4f}",
        bigger,
        f"{mean(fixed):.6f}",
        sum(counts.values()),
        f"{totals['ours']:.6f}",
        wins,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("before", type=Path)
    p.add_argument("--after", type=Path, default=HERE.parent / "FRONTS.tsv")
    p.add_argument("--official", type=Path, default=ROOT / "data/official")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    scorer = runpy.run_path(str(args.official / "score_iwls2026.py"))
    frozen = frozen_fronts(args.official / "virtual_best_solver.tar.gz")
    with ThreadPoolExecutor(6) as pool:
        teams = dict(
            pool.map(measure, sorted((args.official / "submissions").glob("*.tar.gz")))
        )
    validate(teams, scorer, args.official)
    paths = {
        "before": args.before,
        **{s: HERE / (s + ".tsv") for s in STAGES},
        "final": args.after,
    }
    rows = [
        (stage, *measure_round(front, teams, frozen, scorer))
        for stage, front in paths.items()
    ]
    with args.out.open("w") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(
            [
                "stage",
                "steps",
                "first",
                "shallow",
                "shallow_larger",
                "fixed",
                "joint_depths",
                "joined",
                "wins_vs_nup",
            ]
        )
        w.writerows(rows)


if __name__ == "__main__":
    main()
