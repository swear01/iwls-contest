"""Verify the synthesis round tables and final Pareto front from the candidate ledger.

This checks coordinates and scores. Repeating ABC equivalence checks requires
the original AIGs and truth tables.
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
from frozen_score import frozen_fronts


def records(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def group(rows, key):
    result = defaultdict(list)
    for row in rows:
        result[row[key]].append(row)
    return result


def coord(row):
    return int(row["depth"]), int(row["ands"])


def front(rows):
    points = []
    for d, a in sorted(map(coord, rows)):
        if not points or a < points[-1][1]:
            points.append((d, a))
    return points


def main(directory, *, full_front=False):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("before", type=Path)
    p.add_argument(
        "--archive",
        type=Path,
        default=ROOT / "data/official/virtual_best_solver.tar.gz",
    )
    p.add_argument("--after", type=Path, default=directory.parent / "FRONTS.tsv")
    args = p.parse_args()
    if not __debug__:
        p.error("Run with assertions enabled")
    vbs = frozen_fronts(args.archive)
    old = group(records(args.before), "bench")
    new = group(records(args.after), "bench")
    ledger = records(directory / "ledger.tsv")
    bybench = group(ledger, "bench")
    byfile = {r["file"]: r for r in ledger}
    assert len(byfile) == len(ledger)
    sources = records(directory / "outputs.tsv")
    tracked = {
        r["file"]
        for r in ledger
        if r["stage"] == "hybrid"
        and r["architecture"] in ("wide", "focus", "critical", "remap", "recover")
    }
    assert len(sources) == len(tracked) and {r["file"] for r in sources} == tracked
    for row in sources:
        candidate = byfile[row["file"]]
        assert (
            row["bench"] == candidate["bench"]
            and int(row["cap"]) >= coord(candidate)[0]
        )
        assert all(row["sources"].split(","))
    benches = records(directory / "benchmarks.tsv")
    assert len(benches) == len(vbs)
    assert {r["bench"] for r in benches} == vbs.keys() == old.keys() == new.keys()
    assert bybench.keys() <= vbs.keys()
    changes = []

    def areas(b, points):
        return [
            min((a for d, a in map(coord, points) if d <= cap), default=None)
            for cap, *_ in vbs[b]
        ]

    def score(b, extra):
        return mean(
            0 if a is None else min(100, 100 * v // a)
            for a, (_, v, *_) in zip(areas(b, old[b] + extra), vbs[b])
        )

    if (directory / "mappings.tsv").exists():
        runs = group(records(directory / "mappings.tsv"), "bench")
        for row in benches:
            assert len(runs[row["bench"]]) == int(row["remaps"])
    for r in benches:
        b = r["bench"]
        rows = bybench[b]
        semantic = [x for x in rows if x["group"] == "semantic"]
        assert len(rows) == int(r["candidates"])
        assert int(r["remaps"]) >= 0
        if directory.name == "seed7":
            assert int(r["remaps"]) > 0
        assert len({x["architecture"] for x in semantic}) == int(r["designs"])
        assert [coord(x) for x in new[b]] == front(
            old[b]
            + [x for x in rows if coord(x)[0] <= (999 if full_front else vbs[b][-1][0])]
        ), b
        stages = {
            "before": [],
            "seed_abc": [x for x in semantic if x["stage"] != "gpu"],
            "semantic": semantic,
            "rebuild": [x for x in rows if x["group"] == "rebuild"],
            "pre_gpu": [
                x
                for x in rows
                if x["stage"] != "gpu"
                and x["architecture"] != "focus"
                and x["group"] != "blend"
            ],
            "after": rows,
        }
        for k, items in stages.items():
            assert abs(float(r[k]) - score(b, items)) < 1e-6, (b, k)
        hits = []
        count = 0
        for (cap, v, *_), a, z in zip(vbs[b], areas(b, old[b]), areas(b, new[b])):
            if a == z:
                continue
            assert z and (a is None or z < a)
            winners = [x for x in rows if coord(x)[0] <= cap and coord(x)[1] == z]
            labels = [
                ",".join(sorted({x[k] for x in winners}))
                for k in ["architecture", "stage"]
            ]
            changes.append([b, str(cap), str(v), str(a or "-"), str(z), *labels])
            if a is None:
                hits.append(str(cap))
            count += 1
        assert count == int(r["improved_depths"]) and r["new_depths"] == (
            ",".join(hits) or "-"
        )
    assert changes == [list(r.values()) for r in records(directory / "depths.tsv")]
    jobs = records(directory / "gpu.tsv")
    outputs = defaultdict(list)
    for r in ledger:
        if r["stage"] == "gpu":
            outputs[str(Path(r["file"]).parent)].append(r)
    for job in jobs:
        b = job["bench"]
        seed = byfile[job["input"]]
        assert seed["bench"] == b and seed["architecture"] == job["architecture"]
        d, a = coord(seed)
        coords = list(map(coord, old[b]))
        dominated = any(x <= d and y <= a and (x, y) != (d, a) for x, y in coords)
        assert job["prior_relation"] == (
            "dominated" if dominated else "equal" if (d, a) in coords else "new"
        )
        rows = outputs.pop(job["output_dir"])
        assert len(rows) == int(job["verified"]) and all(
            x["bench"] == b and x["variant"].rsplit("/", 1)[0] == seed["variant"]
            for x in rows
        )
        assert abs(score(b, rows) - score(b, []) - float(job["capped_gain"])) < 1e-6
    assert not outputs
    print(
        f"OK, {len(benches)} benchmarks, {len(ledger)} verified records, {len(jobs)} GPU jobs, {len(changes)} improvements"
    )
    return old, new, vbs


def check_leaders(directory, prior, old, new, vbs):
    def index(path):
        rows = records(path)
        result = {r["bench"]: r for r in rows}
        assert len(result) == len(rows)
        return result

    def margin(r):
        return float(r["ours"]) - float(r["nup"])

    before = index(directory.parent / prior / "joined.tsv")
    after = index(directory / "joined.tsv")
    assert before.keys() == after.keys() == vbs.keys()
    leaders = index(directory / "leading.tsv")
    assert leaders.keys() == {b for b, r in before.items() if margin(r) > 0}
    for b, row in leaders.items():
        for stage, points, scores in [
            ("old", old[b], before[b]),
            ("new", new[b], after[b]),
        ]:
            assert int(row[stage + "_steps"]) == len(points)
            assert int(row[stage + "_min_depth"]) == min(coord(x)[0] for x in points)
            assert int(row[stage + "_min_area"]) == min(coord(x)[1] for x in points)
            for name in ["ours", "nup"]:
                key = "prior" if stage == "old" else "new"
                assert row[key + "_" + name] == scores[name]
        delta = margin(after[b]) - margin(before[b])
        assert abs(delta - float(row["gap_change"])) < 1e-7

        def area(points, cap):
            return min(
                (a for d, a in map(coord, points) if d <= cap), default=float("inf")
            )

        for key, caps in [
            ("fixed", [d for d, *_ in vbs[b]]),
            ("all", {coord(x)[0] for x in old[b] + new[b]}),
        ]:
            gains = sum(area(new[b], cap) < area(old[b], cap) for cap in caps)
            assert gains == int(row["improved_" + key]), (b, key)
    runs = records(directory / "mappings.tsv")
    assert {(r["bench"], r["depth"]) for r in runs if r["status"] != "ok"} == {
        (r["bench"], r["depth"])
        for r in runs
        if r["flow"] == "tiny" and r["status"] == "ok"
    }
    print(
        f"Verified {len(leaders)} prior leads, {sum(margin(after[b]) > 0 for b in leaders)} retained"
    )
