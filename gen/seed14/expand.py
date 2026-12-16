"""Alternate shared-cone rewrites, small timing changes and strict recovery."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.care import improve
from seed11.exchange import read


def run(job):
    b, d, a, source, front, args = job
    steps = (
        10
        if a < 240
        else 7
        if a < 390
        else 5
        if a < 600
        else 3
        if a < 950
        else 2
        if a < 1420
        else 1
    )
    max_level = min(
        [l - 1 for l, s, _ in front if l > d and s * 100 < 94 * a] + [d + 15, 999]
    )
    levels = list(range(d, max_level + 1))
    # Keep only undominated intermediate steps from this one source.
    winners = []
    with TemporaryDirectory() as tmp:
        cur = source
        depth = d
        for j in range(steps):
            if j % 4 == 0:
                cur = source
                depth = d
            budget = (
                levels[min(len(levels) - 1, (j % 4) * (1 + j // 4))]
                if j < 8
                else max_level
            )
            if steps == 1:
                budget = max_level
            dest = Path(tmp) / f"{j}.aig"
            engine = args.engine if j % 4 != 3 else args.strict
            area, depth = improve(
                cur, dest, engine, args.seed + 109 * j + d, budget - depth
            )
            if depth > budget:
                raise ValueError("invalid arrival time")
            cur = dest
            if any(l <= depth and s <= area for l, s, _ in front + winners):
                continue
            winners = [r for r in winners if r[0] < depth or r[1] < area]
            winners.append((depth, area, dest))
        result = []
        for level, area, dest in winners:
            name = f"d{d}p{dest.stem}"
            path = args.out / f"{b}_{name}.aig"
            path.write_bytes(dest.read_bytes())
            result.append((b, "expand/" + name, path, level, area))
        return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--engine", type=Path, required=True)
    p.add_argument("--strict", type=Path, required=True)
    p.add_argument("--bench", nargs="+")
    p.add_argument("--minimum", type=int, default=1)
    p.add_argument("--limit", type=int, default=1550)
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--seed", type=int, default=240137)
    args = p.parse_args()
    args.out = args.out.resolve()
    args.engine = args.engine.resolve()
    args.strict = args.strict.resolve()
    front = read([args.front])
    tasks = []
    for b in dict.fromkeys(args.bench or sorted(front)):
        rows = front[b]
        if not rows or len({r[0] for r in rows}) != len(rows):
            p.error("expected unique depths for " + b)
        tasks.extend(
            (b, d, a, f, rows, args)
            for d, a, f in rows
            if args.minimum <= a <= args.limit
        )
    args.out.mkdir(parents=True)
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w", buffering=1) as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for hits in pool.map(run, sorted(tasks, key=lambda r: r[2])):
            w.writerows(hits)
