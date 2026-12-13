#!/usr/bin/env python3
"""Score verified, same-seed runs against the frozen IWLS 2026 frontier."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

from contest.score_iwls2026 import pareto_filter as pareto
from contest.score_iwls2026 import per_delay_scores as official_scores


def per_delay_scores(reference, candidate):
    team = [(depth, area, None) for depth, area in candidate]
    vbs = [(depth, area, None, None) for depth, area in reference]
    return official_scores(team, vbs)


def load_vbs(path):
    seeds = {}
    with path.open(newline="") as file:
        for row in csv.DictReader(file, delimiter="\t"):
            point = Path(row["graph"]).stem
            if point in seeds:
                raise ValueError(f"Duplicate VBS seed: {point}")
            seeds[point] = (row["benchmark"], int(row["depth"]), int(row["ands"]))
    if not seeds:
        raise ValueError(f"No frozen VBS seeds in {path}")
    return seeds


def read_results(path, seeds, methods):
    observed = {name: {} for name in methods}
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        method, point = row["method"], row["point"]
        if method not in observed:
            continue
        _, cap, _ = seeds[point]
        if row.get("verified") is True:
            depth, area = row["depth"], row["ands"]
            if type(depth) is not int or type(area) is not int or not 0 <= depth <= cap or area < 0:
                raise ValueError(f"Invalid verified coordinates for {method} {point}")
        observed[method][point] = row
    return observed


def score(seeds, observed, complete_benchmarks=False):
    verified = {}
    for name, rows in observed.items():
        verified[name] = {point for point, row in rows.items() if row.get("verified") is True}
    paired = set.intersection(*verified.values())
    for point in paired:
        engines = {rows[point].get("engine_commit") for rows in observed.values()}
        if len(engines) > 1:
            raise ValueError(f"Methods used different AIG revisions for {point}")
    by_benchmark = defaultdict(dict)
    for point, (benchmark, depth, ands) in seeds.items():
        by_benchmark[benchmark][point] = (depth, ands)
    selected = {
        benchmark: sorted(paired.intersection(points))
        for benchmark, points in by_benchmark.items()
        if paired.intersection(points) and (not complete_benchmarks or paired.issuperset(points))
    }
    paired = {point for points in selected.values() for point in points}
    summary = {
        "total_vbs_benchmarks": len(by_benchmark),
        "total_vbs_points": len(seeds),
        "paired_benchmarks": len(selected),
        "fully_paired_benchmarks": sum(len(points) == len(by_benchmark[b]) for b, points in selected.items()),
        "paired_points": len(paired),
        "paired_seed_ids": sorted(paired),
        "vbs_points_on_paired_benchmarks": sum(len(by_benchmark[b]) for b in selected),
        "paired_initial_area": sum(seeds[point][2] for point in paired),
    }
    if {"all-methods", "fixed-pool"}.intersection(observed):
        raise ValueError("all-methods and fixed-pool are reserved for merged frontiers")
    baselines = [name for name in observed if name != "deepseek"]
    pools = {name: [name] for name in observed}
    if "deepseek" in observed and baselines:
        pools["fixed-pool"] = baselines
    pools["all-methods"] = list(observed)
    summaries = {}
    frontier_rows = []
    for name, methods in pools.items():
        rows = observed.get(name)
        per_benchmark = {}
        for benchmark, points in selected.items():
            frozen = pareto(by_benchmark[benchmark].values())
            candidate_seeds = defaultdict(set)
            for method in methods:
                for point in points:
                    row = observed[method][point]
                    candidate_seeds[(row["depth"], row["ands"])].add((method, point))
            candidates = pareto(candidate_seeds)
            merged = pareto(frozen + candidates)
            paired_delays = sorted(by_benchmark[benchmark][point] for point in points)
            per_benchmark[benchmark] = {
                "vbs_points": len(frozen),
                "paired_points": len(points),
                "frozen_plus_method_score": mean(per_delay_scores(frozen, merged)),
                "frozen_plus_method_paired_delays_score": mean(per_delay_scores(paired_delays, merged)),
                "method_only_frozen_score": mean(per_delay_scores(frozen, candidates)),
                "vbs_score_vs_merged": mean(per_delay_scores(merged, frozen)),
                "new_frontier_points": len(set(merged) - set(frozen)),
                "merged_frontier_points": len(merged),
            }
            for depth, ands in merged:
                point = (depth, ands)
                sources = ",".join(f"{m}/{p}" for m, p in sorted(candidate_seeds[point]))
                frontier_rows.append((name, benchmark, depth, ands, point in frozen, sources))
        entries = list(per_benchmark.values())
        metrics = {
            key: mean(item[key] for item in entries) if entries else None
            for key in ("frozen_plus_method_score", "frozen_plus_method_paired_delays_score",
                        "method_only_frozen_score", "vbs_score_vs_merged")
        }
        metrics["new_frontier_points"] = sum(item["new_frontier_points"] for item in entries)
        metrics["merged_frontier_points"] = sum(item["merged_frontier_points"] for item in entries)
        metrics["per_benchmark"] = per_benchmark
        if rows is not None:
            improvements = [seeds[point][2] - rows[point]["ands"] for point in sorted(paired)]
            total_area = summary["paired_initial_area"]
            metrics.update(
                attempted_points=len(rows),
                verified_points=len(verified[name]),
                paired_output_area=total_area - sum(improvements),
                paired_area_saved=sum(improvements),
                paired_area_saved_pct=100 * sum(improvements) / total_area if total_area else None,
                paired_area_improved=sum(delta > 0 for delta in improvements),
                paired_depth_improved=sum(rows[point]["depth"] < seeds[point][1] for point in paired),
                paired_output_depth_mean=mean(rows[point]["depth"] for point in paired) if paired else None,
                paired_engine_ms=sum(rows[point].get("engine_ms", 0) for point in paired),
            )
        summaries[name] = metrics
    summary["methods"] = summaries
    if paired and "deepseek" in observed and baselines:
        deltas = []
        for point in paired:
            fixed_best = min(observed[name][point]["ands"] for name in baselines)
            deltas.append(fixed_best - observed["deepseek"][point]["ands"])
        summary["deepseek_vs_best_fixed"] = {
            "ands_saved": sum(deltas),
            "wins": sum(delta > 0 for delta in deltas),
            "ties": sum(delta == 0 for delta in deltas),
            "losses": sum(delta < 0 for delta in deltas),
        }
    return summary, frontier_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vbs", type=Path, help="Frozen VBS TSV from contest_io.py")
    parser.add_argument("results", type=Path, help="JSONL with point (AIG stem), method, verified, depth, ands, engine_ms")
    parser.add_argument("--methods", nargs="+", required=True)
    parser.add_argument("--complete-benchmarks", action="store_true", help="keep only benchmarks with every seed paired")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    seeds = load_vbs(args.vbs)
    summary, rows = score(seeds, read_results(args.results, seeds, args.methods), args.complete_benchmarks)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "scores.json").write_text(json.dumps(summary, indent=2) + "\n")
    with (args.out / "pareto.tsv").open("w", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(("method", "benchmark", "depth", "ands", "frozen_point", "candidate_seed_ids"))
        writer.writerows(rows)


if __name__ == "__main__":
    main()
