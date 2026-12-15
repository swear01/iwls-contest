#!/usr/bin/env python3
"""Compare ladder/FRONTS.tsv snapshots with the same frozen IWLS 2026 reference."""
import argparse
import csv
import runpy
from collections import defaultdict
from pathlib import Path
from statistics import mean

from frozen_score import frozen_fronts

ROOT = Path(__file__).resolve().parents[1]


def read_front(path, benches):
    points = defaultdict(list)
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            d, a = int(row["depth"]), int(row["ands"])
            if d < 0 or a <= 0:
                raise ValueError(f"invalid ladder coordinates in {path}: {row}")
            points[row["bench"]].append((d, a, row["file"]))
    if points.keys() != benches:
        raise ValueError(f"benchmark mismatch in {path}: {points.keys() ^ benches}")
    return points


def evaluate(points, fronts, pareto, per_delay):
    areas, scores, capped, ratios, joined = {}, [], [], [], []
    for b, vbs in fronts.items():
        ours = pareto(sorted(points[b]))
        rewards = per_delay(ours, vbs)
        scores.append(mean(rewards))
        capped.append(mean(min(100, r) for r in rewards))
        local = []
        for d, a, *_ in vbs:
            best = min((area for level, area, _ in ours if level <= d), default=float("inf"))
            areas[b, d] = best
            local.append(min(2.0, a / best))
        ratios.append(mean(local))
        combined = pareto([(d, a, None, None) for d, a, *_ in vbs + ours])
        joined.append(mean(per_delay(ours, combined)))
    covered = sum(a < float("inf") for a in areas.values())
    print(f"covered {covered}/{len(areas)}  uncapped {mean(scores):.6f}  "
          f"capped {mean(capped):.6f}  ratio {mean(ratios):.6f}  joined {mean(joined):.6f}")
    return areas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshots", type=Path, nargs="*", default=[ROOT / "ladder/FRONTS.tsv"])
    parser.add_argument("--official", type=Path, default=ROOT / "data/official")
    args = parser.parse_args()
    fronts = frozen_fronts(args.official / "virtual_best_solver.tar.gz")
    scorer = runpy.run_path(str(args.official / "score_iwls2026.py"))
    prev = None
    for path in args.snapshots:
        print(path)
        current = evaluate(read_front(path, fronts.keys()), fronts,
                           scorer["pareto_filter"], scorer["per_delay_scores"])
        if prev is not None:
            wins = [key for key in current if current[key] < prev[key]]
            lost = sum(current[key] > prev[key] for key in current)
            print(f"{len(wins)} improved depths across {len({b for b, _ in wins})} benchmarks, "
                  f"{lost} regressed depths")
        prev = current


if __name__ == "__main__":
    main()
