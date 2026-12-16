"""Revisit shallow wing candidates without allowing an extra level."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.care import improve


def run(job):
    row, engine, dest, trial = job
    src = Path(row["file"]).resolve()
    bench = row["bench"]
    best = int(row["ands"])
    name = src.stem
    winner = None
    for step in range(5):
        target = dest / f"{name}_r{trial}s{step}.aig"
        size, depth = improve(src, target, engine, 15300 + 37 * trial + step)
        if size < best:
            winner = [bench, f"{row['knob']}/r{trial}s{step}", target, depth, size]
            best = size
        src = target
    return winner


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    args.out.mkdir()
    tasks = []
    for src in ["all.tsv", "manifest.tsv"]:
        with open(src) as f:
            for row in csv.DictReader(f, delimiter="\t"):
                if (
                    row["bench"] in ("ex286", "ex288", "ex289")
                    and int(row["depth"]) <= 11
                ):
                    tasks.extend(
                        (row, args.engine.resolve(), args.out.resolve(), i)
                        for i in range(4)
                    )
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w") as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        w.writerows(filter(None, pool.map(run, tasks)))
