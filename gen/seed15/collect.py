"""Compare paired local walks and selective butterfly decoding on the round-14 front."""

import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
SETS = {
    "control": ["passA", "nearby-2"],
    "skew": ["passB", "skew-2"],
    "wing": ["wing/all.tsv", "wing", "wing/narrow", "separate/all.tsv"],
}


def read(path):
    with open(path) as f:
        yield from csv.DictReader(f, delimiter="\t")


def write(file, columns, rows):
    with open(file, "w") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(columns.split())
        w.writerows(rows)


def candidates():
    for mode, sources in SETS.items():
        for name in sources:
            file = Path(name)
            if file.is_dir():
                file = file / "manifest.tsv"
            for r in read(file):
                path = (file.parent / r["file"]).resolve()
                yield (
                    r["bench"],
                    f"{mode}/{file.parent}/{r['knob']}",
                    path,
                    int(r["depth"]),
                    int(r["ands"]),
                )


def front(rows):
    best = float("inf")
    for row in sorted(rows, key=lambda r: (r[0], r[1])):
        if row[1] < best:
            best = row[1]
            yield row


def relative(path):
    try:
        return str(Path("~") / Path(path).relative_to(Path.home()))
    except ValueError:
        return path


def compare(finish=False):
    points = defaultdict(list)
    old = defaultdict(list)
    for r in read("before.tsv"):
        old[r["bench"]].append((int(r["depth"]), int(r["ands"]), r["src"], r["file"]))
    ledger = []
    for (b, k, path, d, a), r in zip(
        candidates(), read("batch/checked.tsv"), strict=True
    ):
        if (b, k, str(path), d, a, "equivalent") != (
            r["bench"],
            r["knob"],
            r["file"],
            int(r["depth"]),
            int(r["ands"]),
            r["status"],
        ):
            raise ValueError((path, r))
        points[b].append((d, a, "seed15/" + k, relative(path)))
        ledger.append((b, k, d, a, path.relative_to(Path.cwd())))
    if finish:
        for r, v in zip(
            read("follow/manifest.tsv"), read("follow-check/checked.tsv"), strict=True
        ):
            if v["status"] != "equivalent" or any(
                r[k] != v[k] for k in ("bench", "knob", "depth", "ands", "file")
            ):
                raise ValueError((r, v))
            path = Path(r["file"])
            b, k, d, a = (
                r["bench"],
                "extra/" + r["knob"],
                int(r["depth"]),
                int(r["ands"]),
            )
            points[b].append((d, a, "seed15/" + k, relative(path)))
            ledger.append((b, k, d, a, path.relative_to(Path.cwd())))
    write("ledger.tsv", "bench variant depth ands file", ledger)
    refs = defaultdict(list)
    for line in (ROOT / "ladder/report/point_ratio.dat").read_text().splitlines():
        v, a, _, b, d = line.split()
        refs[b].append((int(d), int(v), int(a)))
    snapshots = {}
    modes = ["before", *SETS, "paired", "trial"]
    if finish:
        modes.append("final")
    pools = {k: {k} for k in SETS}
    pools.update(
        before=set(),
        paired={"control", "skew"},
        trial=set(SETS),
        final={*SETS, "extra"},
    )
    for mode in modes:
        curves = {}
        for b, rows in sorted(old.items()):
            choices = [p for p in points[b] if p[2].split("/")[1] in pools[mode]]
            curves[b] = list(front(rows + choices))
        snapshots[mode] = curves
        if mode != "before":
            write(
                mode + ".tsv",
                "bench depth ands src file",
                ((b, *p) for b in curves for p in curves[b]),
            )
    changes = []
    scores = []
    for b in sorted(old):
        rewards = defaultdict(list)
        for limit, v, prior in sorted(refs[b]):
            costs = {}
            for mode, bench in snapshots.items():
                costs[mode] = min(a for d, a, _, _ in bench[b] if d <= limit)
                rewards[mode].append(min(100, 100 * v // costs[mode]))
            if prior != costs["before"] or costs["trial"] > prior:
                raise ValueError((b, limit))
            if costs[modes[-1]] < prior:
                changes.append((b, limit, v, *costs.values()))
        scores.append((b, *(f"{mean(rewards[k]):.9f}" for k in snapshots)))
    labels = " ".join(snapshots)
    write("changes.tsv", "bench L vbs " + labels, changes)
    write("scores.tsv", "bench " + labels, scores)
    write(
        "audit.tsv",
        "bench knob file depth ands",
        (
            (b, src, path, d, a)
            for b, rows in snapshots["trial"].items()
            for d, a, src, path in rows
        ),
    )
    print(
        len(ledger),
        "verified,",
        len(changes),
        "improved targets,",
        len({r[0] for r in changes}),
        "benches",
    )
    for k in snapshots:
        print(k, round(mean(float(r[k]) for r in read("scores.tsv")), 6))


def check():
    for r, v in zip(read("audit.tsv"), read("audit/checked.tsv"), strict=True):
        if (
            v["status"] != "equivalent"
            or any(r[k] != v[k] for k in ("bench", "knob", "depth", "ands"))
            or str(Path(r["file"]).expanduser()) != v["file"]
        ):
            raise ValueError((r, v))
    print("All trial coordinates and paths matched ABC.")


if __name__ == "__main__":
    if sys.argv[1:] == ["inputs"]:
        write("input.tsv", "bench knob file depth ands", candidates())
    elif sys.argv[1:] == ["compare"]:
        compare()
    elif sys.argv[1:] == ["finish"]:
        compare(True)
    elif sys.argv[1:] == ["check"]:
        check()
    else:
        raise SystemExit("expected inputs, compare, finish or check")
