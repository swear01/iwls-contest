"""Search for additional Pareto steps by perturbing timing and restarting from small graphs."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.care import improve
from seed11.exchange import read


def walk(task):
    bench, origin, size, start, cap, rows, args = task
    rounds = (
        30
        if size < 260
        else 14
        if size < 420
        else 7
        if size < 690
        else 3
        if size < 1200
        else 1
    )
    live = []
    scores = [(d, a) for d, a, _ in rows]
    with TemporaryDirectory() as temp:
        depth = origin
        path = start
        best = (size, origin, start)
        for j in range(rounds):
            # Restart to leave a region where neutral rewrites no longer help.
            if j % 9 == 0:
                depth, path = origin, start
            elif j % 9 == 6:
                _, depth, path = best
            max_depth = origin if j < 3 and depth <= origin else cap
            trial = Path(temp) / f"{j}.aig"
            a, d = improve(
                path,
                trial,
                args.engine,
                args.seed + j * 163 + origin,
                max_depth - depth,
            )
            if d > cap:
                raise ValueError((bench, d, cap))
            if a < min(area for level, area in scores if level <= d):
                scores.append((d, a))
                live = [r for r in live if r[0] < d or r[1] < a]
                live.append((d, a, j, trial))
            if (a, d) < best[:2]:
                best = (a, d, trial)
            depth, path = d, trial
        result = []
        for d, a, j, p in live:
            name = f"d{origin}c{cap}p{j}"
            dest = args.out / f"{bench}_{name}.aig"
            dest.write_bytes(p.read_bytes())
            result.append((bench, f"walk/{name}", dest, d, a))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("front", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--bench", nargs="+")
    parser.add_argument("--limit", type=int, default=1400)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--seed", type=int, default=72163)
    parser.add_argument("--span", type=int, default=12)
    args = parser.parse_args()
    args.out = args.out.resolve()
    args.engine = args.engine.resolve()
    points = read([args.front])
    tasks = []
    if not 0 <= args.span <= 999:
        parser.error("invalid depth range")
    for b in dict.fromkeys(args.bench or sorted(points)):
        rows = points[b]
        if not rows or len({d for d, a, p in rows}) != len(rows):
            parser.error(f"missing benchmark or duplicate depth in {b}")
        for d, a, p in rows:
            if a > args.limit:
                continue
            cap = min(
                [l - 1 for l, s, _ in rows if l > d and 100 * s < 97 * a]
                + [d + args.span, 999]
            )
            tasks.append((b, d, a, p, cap, rows, args))
    args.out.mkdir(parents=True)
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w", buffering=1) as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for results in pool.map(walk, sorted(tasks, key=lambda t: t[2])):
            w.writerows(results)
