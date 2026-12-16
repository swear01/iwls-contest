"""Check a candidate manifest without registration. Print only gains and failures."""

import argparse
import csv
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import mean

import verify_seed
from frozen_score import frozen_fronts
from score_ladder import ROOT, read_front


def measure(row, directory, benches):
    bench, knob, name = (row.get(k) or "" for k in ("bench", "knob", "file"))
    path = directory / Path(name).expanduser()
    status, depth, area = "bad_row", "", ""
    if bench in benches and knob and name:
        truth = verify_seed.TRUTH / f"{bench}.truth"
        if not path.is_file():
            status = "missing_aig"
        elif not truth.is_file():
            status = "missing_truth"
        elif any(c in str(p) for p in (path, truth) for c in '"\n\r;'):
            status = "invalid_path"
        else:
            status, depth, area, _ = verify_seed.check(bench, path)
            if status == "equivalent" and (area <= 0 or depth > 999):
                status = "invalid_stats"
    return bench, knob, str(path), depth, area, status


def changes(old, batch, targets):
    # At identical coordinates the old circuit wins, then the first manifest row.
    points = [(d, a, -1) for d, a, _ in old]
    points.extend((r[3], r[4], i) for i, r in enumerate(batch))
    best = float("inf")
    keep = []
    for depth, area, index in sorted(points):
        if area < best:
            best = area
            if index >= 0:
                keep.append(batch[index])

    def scores(rows):
        for limit, ref, *_ in targets:
            cost = min((a for d, a, _ in rows if d <= limit), default=None)
            yield min(100, 100 * ref // cost) if cost else 0

    after = old + [(r[3], r[4], r[2]) for r in keep]
    return keep, mean(scores(after)) - mean(scores(old))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest", type=Path, help="TSV with bench, knob and file")
    p.add_argument("--out", required=True, type=Path, help="new directory")
    p.add_argument("--before", type=Path, default=ROOT / "ladder/FRONTS.tsv")
    p.add_argument("--truth", type=Path, default=verify_seed.TRUTH)
    p.add_argument(
        "--archive",
        type=Path,
        default=ROOT / "data/official/virtual_best_solver.tar.gz",
    )
    p.add_argument("--jobs", type=int, default=2)
    args = p.parse_args()
    verify_seed.TRUTH = args.truth.resolve()
    targets = frozen_fronts(args.archive)
    base = read_front(args.before, set(targets))
    with args.manifest.open(newline="") as src:
        reader = csv.DictReader(src, delimiter="\t")
        rows = list(reader)
        if not rows or not {"bench", "knob", "file"}.issubset(reader.fieldnames or []):
            p.error("expected nonempty manifest with bench, knob and file")
    if args.jobs < 1 or args.out.exists():
        p.error("use a positive job count and a fresh output directory")
    args.out.mkdir(parents=True)
    valid = defaultdict(list)
    failed = 0
    head = ("bench", "knob", "file", "depth", "ands", "status")
    directory = args.manifest.absolute().parent
    with (
        (args.out / "checked.tsv").open("w", newline="") as log,
        ThreadPoolExecutor(args.jobs) as pool,
    ):
        writer = csv.writer(log, delimiter="\t", lineterminator="\n")
        writer.writerow(head)
        for row in pool.map(lambda r: measure(r, directory, targets), rows):
            writer.writerow(row)
            if row[-1] == "equivalent":
                valid[row[0]].append(row)
            else:
                failed += 1
                if failed <= 3:
                    print(row[0], row[1], row[-1], file=sys.stderr)

    with (args.out / "manifest.tsv").open("w", newline="") as dest:
        writer = csv.writer(dest, delimiter="\t", lineterminator="\n")
        writer.writerow(head)
        for b in sorted(valid):
            wins, delta = changes(base[b], valid[b], targets[b])
            writer.writerows(wins)
            if wins:
                print(f"{b} new_steps={len(wins)} fixed_bench_delta={delta:+.6f}")
    if failed:
        print(
            f"{failed}/{len(rows)} failed, see {args.out / 'checked.tsv'}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
