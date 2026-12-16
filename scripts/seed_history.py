"""Summarize one benchmark's recorded improvements without loading any AIGs."""

import argparse
import csv
from pathlib import Path

LADDER = Path(__file__).resolve().parents[1] / "ladder"


def records(path, bench):
    with path.open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["bench"] == bench:
                yield row


def rounds():
    return sorted(
        (
            p
            for p in LADDER.glob("seed*")
            if p.name[4:].isdigit() and (p / "depths.tsv").is_file()
        ),
        key=lambda p: int(p.name[4:]),
    )


def report(bench, depth=None, details=False):
    points = list(records(LADDER / "FRONTS.tsv", bench))
    if not points:
        raise ValueError("expected a scored benchmark ex200 through ex299")
    feasible = [r for r in points if depth is None or int(r["depth"]) <= depth]
    cap = "any depth" if depth is None else f"L{depth}"
    best = min(feasible, key=lambda r: int(r["ands"]), default=None)
    current = (
        f"{best['ands']}@{best['depth']} {best['src']}"
        if best
        else "no eligible circuit"
    )
    print(f"{bench}  {cap}  current {current}")
    if depth is None:
        print(
            "round  fixed score      improved targets   largest AND reduction or first coverage"
        )
    else:
        print("round  target area      matching architecture and stage")
    last = None
    for folder in rounds():
        changes = list(records(folder / "depths.tsv", bench))
        if depth is not None:
            changes = [r for r in changes if int(r["L"]) == depth]
            if not changes:
                continue
            if len(changes) != 1 or (last is not None and changes[0]["before"] != last):
                raise ValueError(f"broken change history in {folder}")
            last = changes[0]["after"]
        label = f"{folder.name:7}"
        if depth is None:
            b = next(records(folder / "benchmarks.tsv", bench))
            label += f"{float(b['before']):6.2f} → {float(b['after']):6.2f}    {len(changes):3d}   "
        if not changes:
            print(label.rstrip())
            continue

        def reduction(r):
            return int(r["before"]) - int(r["after"]) if r["before"].isdigit() else -1

        r = max(changes, key=reduction)
        print(
            f"{label} L{r['L']} {r['before']} → {r['after']}   {r['architecture']} ({r['stage']})"
        )
        if details:
            for trial in records(folder / "ledger.tsv", bench):
                if int(trial["depth"]) <= int(r["L"]) and trial["ands"] == r["after"]:
                    print(
                        f"  {trial['ands']}@{trial['depth']} {trial['variant']}  {trial['file']}"
                    )
    if depth is not None:
        if last is None:
            print(
                "No recorded change at this exact depth. History covers improved frozen targets only."
            )
        elif best is None or last != best["ands"]:
            raise ValueError("the recorded history does not reach the current front")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench")
    p.add_argument(
        "--depth", type=int, help="show all changes at one frozen depth limit"
    )
    p.add_argument(
        "--details",
        action="store_true",
        help="show matching ledger variants for the displayed improvements",
    )
    args = p.parse_args()
    if args.depth is not None and args.depth < 0:
        p.error("negative depth")
    try:
        report(args.bench, args.depth, args.details)
    except ValueError as e:
        p.error(str(e))
