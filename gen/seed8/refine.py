#!/usr/bin/env python3
"""Select new Pareto steps that could recover area at nearby depth limits."""

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from remap_outputs import read_inputs, search


def plan(base, extra, limits, limit):
    steps = []
    for row in sorted(base + extra):
        if not steps or row[1] < steps[-1][1]:
            steps.append(row)
    priority = []
    for d, a, f in steps:
        if (d, a, f) in base or a > 8200:
            continue
        savings = 0.0
        for cap in limits:
            if d - 7 <= cap < d:
                old = min(
                    (area for depth, area, _ in steps if depth <= cap), default=1000000
                )
                savings += 1 - a / old
        priority.append((savings, d, a, f))
    return steps, [row[1:] for row in sorted(priority, reverse=True)[:limit]]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("baseline", type=Path)
    ap.add_argument("inputs", type=Path, nargs="+")
    ap.add_argument("--targets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--limit", type=int, default=4)
    args = ap.parse_args()
    if args.limit < 1:
        ap.error("limit must be positive")
    base, caps = read_inputs(args.baseline, args.targets)
    added = {}
    for path in args.inputs:
        rows, _ = read_inputs(path, args.targets)
        for b, points in rows.items():
            added.setdefault(b, []).extend(points)
    dest = args.out.resolve()
    dest.mkdir(parents=True)
    with (dest / "manifest.tsv").open("w") as f, (dest / "runs.tsv").open("w") as g:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        r = csv.writer(g, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "sources"])
        r.writerow(["bench", "depth", "flow", "status"])
        for b in args.bench or sorted(added):
            if not base[b] or not caps[b] or b not in added:
                ap.error("missing input for " + b)
            steps, selected = plan(base[b], added[b], caps[b], args.limit)
            hits, runs = search(
                b, steps, caps[b], dest, 24, args.limit, 45, selected=selected
            )
            w.writerows(hits)
            r.writerows(runs)


if __name__ == "__main__":
    main()
