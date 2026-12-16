#!/usr/bin/env python3
"""Alternate exact function exchange and observability-based rewrites on a front.

Only inspect final emitted candidates after independent equivalence checks.
"""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.care import improve
from seed11.exchange import generate, read


def pareto(rows):
    area = float("inf")
    result = []
    for d, a, f in sorted(rows):
        if a < area:
            result.append((d, a, f))
            area = a
    return result


def refine(job):
    b, initial, donors, args = job
    original = pareto(initial)
    front = original
    labels = {}
    for cycle in range(args.passes):
        dest = args.out / b / str(cycle)
        dest.mkdir(parents=True)
        settings = SimpleNamespace(
            area=args.area,
            nodes=args.nodes,
            cut=args.cut,
            modes=["fast", "slack"],
            out=dest,
        )
        trial = []
        for _, label, path, d, a, *_ in generate(b, front, donors, settings):
            trial.append((d, a, path))
            labels[path] = f"refine/p{cycle}" + label.split("/")[-1]
        chosen = pareto(front + trial)
        for i, (d, a, path) in enumerate(chosen):
            if a > args.care_area:
                continue
            result = dest / f"{b}_care{i}.aig"
            area, depth = improve(path, result, args.engine, -(201 + cycle))
            if area < a or depth < d:
                trial.append((depth, area, result))
                labels[result] = f"refine/p{cycle}c{i}"
        next_front = pareto(front + trial)
        if [(d, a) for d, a, _ in front] == [(d, a) for d, a, _ in next_front]:
            break
        donors = front + donors
        front = next_front
    return [
        (b, labels[path], path, d, a)
        for d, a, path in front
        if a < min((s for l, s, f in original if l <= d), default=float("inf"))
    ]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--donors", nargs="+", default=[], type=Path)
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--engine", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--area", type=int, default=4400)
    ap.add_argument("--nodes", type=int, default=65000)
    ap.add_argument("--cut", type=int, default=85)
    ap.add_argument("--care-area", type=int, default=1150)
    ap.add_argument("--passes", type=int, default=2)
    opt = ap.parse_args()
    opt.engine = opt.engine.resolve()
    opt.out = opt.out.resolve()
    opt.out.mkdir(parents=True)
    base = read([opt.front])
    extras = read(opt.donors)
    benches = opt.bench or sorted(
        base, key=lambda b: sum(a for d, a, f in base[b] if a <= opt.area)
    )
    if min(opt.jobs, opt.area, opt.nodes, opt.cut, opt.passes) < 1 or opt.care_area < 0:
        ap.error("invalid search budget")
    if not set(benches) <= base.keys() or len(set(benches)) != len(benches):
        ap.error("missing or duplicate bench")
    with (
        ProcessPoolExecutor(opt.jobs) as pool,
        (opt.out / "manifest.tsv").open("w", buffering=1) as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for b, rows in zip(
            benches, pool.map(refine, [(b, base[b], extras[b], opt) for b in benches])
        ):
            w.writerows(rows)
            print(b, len(rows), flush=True)
