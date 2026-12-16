"""Explore a bounded interval of spare levels on each verified front step."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.care import improve
from seed11.exchange import read


def search(task):
    bench, origin, area, source, cap, rows, args = task
    if args.repeat:
        rounds = 13 if area < 280 else 6 if area < 600 else 3
        seed, step, tag = 22301, 73, "repeat"
    elif args.extend:
        rounds, seed, step, tag = 1, 19312, 61, "extend"
    else:
        rounds = 6 if area < 350 else 3 if area < 750 else 1
        seed, step, tag = 1789, 61, "relax"
    best = [(d, a) for d, a, _ in rows]
    result = []
    depth = origin
    with TemporaryDirectory() as tmp:
        for j in range(rounds):
            path = Path(tmp) / f"{j}.aig"
            area, depth = improve(
                source, path, args.engine, seed + step * j, cap - depth
            )
            if depth > cap:
                raise ValueError((bench, origin, cap, depth))
            if area < min(a for d, a in best if d <= depth):
                knob = f"d{origin}c{cap}r{j}"
                dest = args.out / f"{bench}_{knob}.aig"
                dest.write_bytes(path.read_bytes())
                result.append((bench, f"{tag}/{knob}", dest, depth, area))
                best.append((depth, area))
            source = path
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("--bench", nargs="+")
    p.add_argument("--engine", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--jobs", type=int, default=1)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument(
        "--extend", action="store_true", help="one pass for 1701–3699 ANDs"
    )
    mode.add_argument(
        "--repeat",
        action="store_true",
        help="also search tight steps with additional passes",
    )
    args = p.parse_args()
    front = read([args.front])
    args.engine = args.engine.resolve()
    args.out = args.out.resolve()
    benches = args.bench or sorted(front)
    if len(set(benches)) != len(benches) or not set(benches) <= front.keys():
        p.error("missing or repeated benchmark")
    limit, span, floor = (1180, 8, 985) if args.repeat else (1700, 5, 974)
    if args.extend:
        limit, span, floor = 3699, 5, 980
    tasks = []
    for b in benches:
        rows = front[b]
        if len({d for d, a, f in rows}) != len(rows):
            p.error(f"duplicate depth for {b}")
        for depth, area, source in rows:
            if area > limit or (args.extend and area <= 1700):
                continue
            # Never cross a large existing area drop just to gain slack.
            cap = max(
                k
                for k in range(depth, min(999, depth + span) + 1)
                if min(a for d, a, _ in rows if d <= k) * 1000 >= area * floor
            )
            if args.repeat or cap > depth:
                tasks.append((b, depth, area, source, cap, rows, args))
    args.out.mkdir(parents=True)
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w", buffering=1) as dest,
    ):
        w = csv.writer(dest, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for outputs in pool.map(search, tasks):
            w.writerows(outputs)


if __name__ == "__main__":
    main()
