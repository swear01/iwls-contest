#!/usr/bin/env python3
"""Score verified TSV points against the published VBS without rebuilding it."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path
import re
import runpy
from statistics import mean
import sys
import tarfile


def frozen_fronts(archive):
    fronts = defaultdict(list)
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar:
            match = re.fullmatch(r"(ex2\d\d)_(\d+)\.aig", Path(member.name).name)
            if not member.isfile() or not match:
                continue
            with tar.extractfile(member) as stream:
                header = stream.readline().split()
            if len(header) < 6 or header[0] != b"aig":
                raise ValueError(f"invalid VBS AIG header: {member.name}")
            bench, depth = match.groups()
            fronts[bench].append((int(depth), int(header[5]), None, None))
    for bench, points in fronts.items():
        points.sort()
        # The archive includes one equal-area pair for ex216. Keep the published delays fixed.
        if any(d1 >= d2 or a1 < a2 for (d1, a1, *_), (d2, a2, *_) in zip(points, points[1:])):
            raise ValueError(f"invalid published VBS front order: {bench}")
    if len(fronts) != 100:
        raise ValueError(f"expected 100 published VBS benchmarks, got {len(fronts)}")
    return fronts


def portfolio(paths):
    points = defaultdict(list)
    for path in paths:
        with path.open(newline="") as stream:
            for row in csv.reader(stream, delimiter="\t"):
                if not row or row[0] == "bench":
                    continue
                bench, _, depth, ands, file = row[:5]
                points[bench].append((int(depth), int(ands), file))
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scorer", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--benches", nargs="+", required=True)
    parser.add_argument("--points", type=Path, nargs="+", action="append", default=[],
                        help="verified point TSVs constituting one portfolio; repeat for more arms")
    display = parser.add_mutually_exclusive_group()
    display.add_argument("--select", metavar="ARM",
                         help="select one best scoring seed per benchmark from one portfolio")
    display.add_argument("--frontier", action="store_true",
                         help="output the official Pareto pruning of each portfolio")
    args = parser.parse_args()
    fronts = frozen_fronts(args.archive)
    benches = args.benches
    if len(set(benches)) != len(benches) or any(b not in fronts for b in benches):
        parser.error("each benchmark must appear once and exist in the frozen VBS")

    official = runpy.run_path(str(args.scorer))
    per_delay_scores = official["per_delay_scores"]
    pareto_filter = official["pareto_filter"]
    teams = [portfolio(paths) for paths in args.points]
    labels = ["+".join(map(str, paths)) for paths in args.points]
    # VBS self-score tests zero-area handling and the tuple layout expected by the official scorer.
    for bench in benches:
        vbs = fronts[bench]
        assert set(per_delay_scores([(d, a, None) for d, a, *_ in vbs], vbs)) == {100}
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    if args.select:
        if len(teams) != 1:
            parser.error("--select needs exactly one --points group")
        writer.writerow(["arm", "bench", "file"])
        for bench in benches:
            if teams[0][bench]:
                point = min(teams[0][bench], key=lambda p: (
                    -sum(per_delay_scores([p], fronts[bench])), p[1], p[0], p[2]
                ))
                writer.writerow([args.select, bench, point[2]])
        return

    if args.frontier:
        writer.writerow(["portfolio", "bench", "depth", "ands", "file"])
        for label, team in zip(labels, teams):
            for bench in benches:
                for point in pareto_filter(sorted(team[bench])):
                    writer.writerow([label, bench, *point])
        return

    scores = [
        [mean(per_delay_scores(pareto_filter(team[bench]), fronts[bench])) for team in teams]
        for bench in benches
    ]
    writer.writerow(["bench", *labels])
    for bench, row in zip(benches, scores):
        writer.writerow([bench, *(f"{score:.4f}" for score in row)])
    writer.writerow([f"SUBSET_MEAN_{len(benches)}", *(f"{mean(col):.4f}" for col in zip(*scores))])


if __name__ == "__main__":
    main()
