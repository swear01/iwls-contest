"""Replay round 14 sharing or neighbor searches from the working front TSVs."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from seed11.care import improve
from seed12.share import generate
from seed13.divisors import Divisors

# Donor order affects which circuits fit into the shared graph.
COMMON = ("stage5", "stage2", "early", "before")
SHARING = {
    "closing": (8500, 145000, ("start", "broad", *COMMON)),
    "fusion": (8900, 160000, (*COMMON, "../seed13/stage5")),
}
FLAGS = [
    "--bounded",
    "--products",
    "--recover",
    "--xor",
    "--explore",
    "--neighbors",
    "--passes",
]


def read(run, names, benches):
    rows = defaultdict(list)
    for name in names:
        table = run / f"{name}.tsv"
        with table.open() as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["bench"] not in benches:
                    continue
                path = (table.parent / Path(r["file"]).expanduser()).resolve()
                rows[r["bench"]].append((int(r["depth"]), int(r["ands"]), path))
    return rows


def sharing(mode, bench, rows, donors, out):
    area, nodes, _ = SHARING[mode]
    dest = out / bench
    dest.mkdir()
    opts = SimpleNamespace(
        area=area,
        nodes=nodes,
        cut=95,
        modes=("area", "depth"),
        method="joint",
        out=dest,
    )
    points = generate(bench, rows, donors, opts, Divisors)
    for _, knob, path, depth, size, *_ in sorted(points, key=lambda p: p[3:5]):
        if any(d <= depth and a <= size for d, a, _ in rows):
            continue
        rows.append((depth, size, path))
        yield bench, knob.replace("share/", mode + "/"), path, depth, size


def neighbor(bench, rows, out, engine):
    for d, a, src in sorted(rows, key=lambda r: r[1]):
        if a > 1190:
            break
        cap = min([e - 1 for e, c, _ in rows if e > d and 100 * c < 98 * a] + [d + 9])
        trials, passes = (4, 6) if a <= 400 else (2, 3) if a < 750 else (1, 1)
        # Each trial restarts from src. Compare winners within this source only.
        saved = []
        with TemporaryDirectory(dir=out) as tmp:
            for i in range(trials):
                path = Path(tmp) / f"d{d}i{i}.aig"
                size, depth = improve(
                    src,
                    path,
                    engine,
                    17771 + 713 * i,
                    cap - d if i else 0,
                    engine_flags=(*FLAGS, str(passes)),
                )
                if any(e <= depth and c <= size for e, c, _ in rows + saved):
                    continue
                saved = [r for r in saved if r[0] < depth or r[1] < size]
                saved.append((depth, size, path))
            for depth, size, path in saved:
                dest = path.rename(out / (bench + path.name))
                yield bench, "neighbor/" + path.stem, dest, depth, size


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=(*SHARING, "neighbor"))
    p.add_argument("--run-dir", type=Path, required=True)
    p.add_argument("--bench", nargs="+", required=True)
    p.add_argument("--out", type=Path, required=True, help="fresh output directory")
    p.add_argument(
        "--engine", type=Path, help="compiled gen/seed12/resynth.cpp for neighbor"
    )
    args = p.parse_args()
    run = args.run_dir.expanduser().resolve()
    out = args.out.expanduser().resolve()
    benches = dict.fromkeys(args.bench)
    front = read(run, ["checknow" if args.mode == "closing" else "broad"], benches)
    if args.mode == "neighbor":
        if not args.engine:
            p.error("neighbor requires --engine")
        engine = args.engine.expanduser().resolve(strict=True)
    else:
        donors = read(run, SHARING[args.mode][2], benches)
    for bench in benches:
        depths = [r[0] for r in front[bench]]
        if not depths or len(set(depths)) != len(depths):
            p.error(f"expected a front with unique depths for {bench}")
    out.mkdir(parents=True)
    with (out / "manifest.tsv").open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["bench", "knob", "file", "depth", "ands"])
        for bench in benches:
            if args.mode == "neighbor":
                writer.writerows(neighbor(bench, front[bench], out, engine))
            else:
                writer.writerows(
                    sharing(args.mode, bench, front[bench], donors[bench], out)
                )


if __name__ == "__main__":
    main()
