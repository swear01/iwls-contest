"""Minimize shared area with alternative exact divisors and depth constraints."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.exchange import read
from seed12.extract import optimize
from seed13.divisors import Divisors


def task(job):
    b, front, donors, args = job
    return list(optimize(b, front, donors, args, Divisors))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--donors", type=Path, nargs="+", default=[])
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--seconds", type=float, default=0.6)
    ap.add_argument("--limit", type=int, default=680)
    ap.add_argument("--nodes", type=int, default=28000)
    ap.add_argument("--radius", type=int, default=3)
    args = ap.parse_args()
    a = read([args.front])
    b = read(args.donors)
    benches = args.bench or sorted(a)
    if len(set(benches)) != len(benches) or not set(benches) <= a.keys():
        ap.error("unknown or repeated benchmark")
    args.out = args.out.resolve()
    args.out.mkdir(parents=True)
    jobs = [
        (bench, a[bench], b[bench], args)
        for bench in benches
        if min(t[1] for t in a[bench]) <= args.limit
    ]
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w", buffering=1) as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "status"])
        for rows in pool.map(task, jobs):
            w.writerows(rows)


if __name__ == "__main__":
    main()
