#!/usr/bin/env python3
"""Recompute all IWLS 2026 ranks with one additional verified ladder at a time.

Only ABC print_stats is run on published submissions. We rely on the official
equivalence exclusions and on the input snapshot's verified coordinates.
"""

import argparse
import csv
import re
import runpy
import subprocess
import tarfile
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from score_ladder import ROOT, read_front

BENCHES = tuple(f"ex{i}" for i in range(200, 300))
AIG = re.compile(r"(ex2[0-9]{2})_([0-9]+)\.aig")
STATS = re.compile(r"\band\s*=\s*([0-9]+)[^\n]*?\blev\s*=\s*([0-9]+)")


def measure(archive):
    """Run one ABC process per team, preserving file order across the batch."""
    files = {}
    with tempfile.TemporaryDirectory(prefix="iwls-stats-") as tmp:
        root = Path(tmp)
        with tarfile.open(archive, "r:gz") as tar:
            for member in tar:
                path = Path(member.name)
                if not member.isfile() or "functionally_incorrect" in path.parts:
                    continue
                if path.suffix != ".aig":
                    continue
                match = AIG.fullmatch(path.name)
                if not match or path.name in files:
                    raise ValueError(f"{archive}: invalid or duplicate entry {path}")
                files[path.name] = match.groups()
                (root / path.name).write_bytes(tar.extractfile(member).read())
        (root / "stats.abc").write_text(
            "".join(f"read_aiger {name}; print_stats\n" for name in files)
        )
        result = subprocess.run(
            ["abc", "-f", "stats.abc"],
            cwd=root,
            capture_output=True,
            text=True,
            check=True,
        )
    stats = STATS.findall(result.stdout)
    if len(stats) != len(files):
        raise ValueError(
            f"{archive}: ABC returned {len(stats)} stats for {len(files)} files"
        )
    points = defaultdict(list)
    for (name, (bench, expected)), (area, depth) in zip(files.items(), stats):
        if int(depth) != int(expected):
            raise ValueError(f"{archive}: ABC measured depth {depth} for {name}")
        points[bench].append((int(depth), int(area), name))
    return archive.name.removesuffix(".tar.gz"), points


def evaluate(teams, scorer):
    """Repeat official steps 3 and 4, including the order of floating-point sums."""
    pareto = scorer["pareto_filter"]
    reward = scorer["per_delay_scores"]
    scores = {name: {} for name in teams}
    counts = {}
    for b in BENCHES:
        local = {name: pareto(points.get(b, [])) for name, points in teams.items()}
        vbs = pareto([(*p, name) for name, rows in local.items() for p in rows])
        counts[b] = len(vbs)
        for name, rows in local.items():
            scores[name][b] = sum(reward(rows, vbs)) / len(vbs) if vbs else 0.0
    totals = {name: sum(row.values()) / len(BENCHES) for name, row in scores.items()}
    return scores, totals, counts


def validate(teams, scorer, official):
    with (official / "results/scores.csv").open(newline="") as stream:
        reader = csv.DictReader(stream)
        if len(teams) != 12 or set(reader.fieldnames) != {"benchmark", *teams}:
            raise ValueError("Expected all 12 published teams")
        reference = list(reader)
    if [r["benchmark"] for r in reference] != [*BENCHES, "FINAL_AVG"]:
        raise ValueError("Expected all 100 benchmarks and FINAL_AVG")
    size = sum(len(rows) for points in teams.values() for rows in points.values())
    if size != 10537:
        raise ValueError(f"Expected 10537 eligible AIGs, found {size}")
    scores, totals, counts = evaluate(teams, scorer)
    for row in reference:
        b = row["benchmark"]
        for name in teams:
            value = totals[name] if b == "FINAL_AVG" else scores[name][b]
            if f"{value:.4f}" != row[name]:
                raise ValueError(
                    f"Official score mismatch {name} {b}: {value:.4f} vs {row[name]}"
                )
    print(f"ABC measured {size} AIGs, {sum(counts.values())} VBS depths")
    print("Matched all 1200 published scores and 12 final averages at four decimals")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "snapshots", nargs="*", type=Path, default=[ROOT / "ladder/FRONTS.tsv"]
    )
    ap.add_argument("--official", type=Path, default=ROOT / "data/official")
    ap.add_argument(
        "--tsv", type=Path, help="Write per-benchmark scores for every simulation"
    )
    args = ap.parse_args()
    scorer = runpy.run_path(str(args.official / "score_iwls2026.py"))
    archives = sorted((args.official / "submissions").glob("*.tar.gz"))
    with ThreadPoolExecutor(max_workers=6) as pool:
        teams = dict(pool.map(measure, archives))
    validate(teams, scorer, args.official)
    rows = []
    names = ["ours", *teams]
    for path in args.snapshots:
        ours = read_front(path, set(BENCHES))
        scores, totals, counts = evaluate({**teams, "ours": ours}, scorer)
        print(f"\nSimulation {path} ({sum(counts.values())} joined VBS depths)")
        for rank, name in enumerate(sorted(totals, key=totals.get, reverse=True), 1):
            print(f"{rank:2}  {name:10}  {totals[name]:.6f}")
        wins = sum(scores["ours"][b] > scores["nup"][b] for b in BENCHES)
        ties = sum(scores["ours"][b] == scores["nup"][b] for b in BENCHES)
        print(
            f"ours vs nup: {wins} wins, {ties} ties, {len(BENCHES) - wins - ties} losses"
        )
        if args.tsv:
            for b in BENCHES:
                rows.append(
                    [path, b, counts[b], *(f"{scores[n][b]:.9f}" for n in names)]
                )
    if args.tsv:
        with args.tsv.open("w", newline="") as stream:
            writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
            writer.writerow(["snapshot", "bench", "vbs_depths", *names])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
