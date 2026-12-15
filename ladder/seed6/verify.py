"""Recompute the round-six score tables from the verified candidate ledger.

Check coordinates and aggregation. Repeating circuit equivalence checks
requires the original truth tables and AIGs from the experiment directory.
"""

import argparse
import collections
import csv
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from frozen_score import frozen_fronts

wd = ROOT / "ladder"
d = wd / "seed6"


def records(path):
    return list(csv.DictReader(path.open(), delimiter="\t"))


def group(rows, key):
    data = collections.defaultdict(list)
    for r in rows:
        data[r[key]].append(r)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument(
        "--archive",
        type=Path,
        default=ROOT / "data/official/virtual_best_solver.tar.gz",
    )
    parser.add_argument("--after", type=Path, default=wd / "FRONTS.tsv")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without Python optimisation so assertions are enabled.")
    old = group(records(args.before), "bench")
    allp = group(records(d / "ledger.tsv"), "bench")
    new = group(records(args.after), "bench")
    vbs = frozen_fronts(args.archive)
    depths = {(r["bench"], int(r["L"])): r for r in records(d / "depths.tsv")}
    arch = {
        (r["bench"], r["architecture"]): r for r in records(d / "architectures.tsv")
    }
    benches = {r["bench"]: r for r in records(d / "benchmarks.tsv")}
    assert new.keys() == old.keys() == allp.keys() == vbs.keys() == benches.keys()

    def bests(b, points):
        return [
            min([int(r["ands"]) for r in points if int(r["depth"]) <= l], default=None)
            for l, *_ in vbs[b]
        ]

    def score(b, p):
        return statistics.mean(
            0 if a is None else min(100, 100 * v // a)
            for a, (_, v, *_) in zip(bests(b, p), vbs[b])
        )

    def eq(r, k, x):
        assert abs(float(r[k]) - x) < 1e-6, (r, k, x)

    def verify(b, points, r, field):
        eq(r, field, score(b, old[b] + points))

    def pre(rows):
        return [
            r
            for r in rows
            if r["stage"] != "gpu" and not r["file"].startswith("blend/")
        ]

    seen = set()
    for b, r in benches.items():
        a = old[b]
        p = allp[b]
        assert bests(b, a + p) == bests(b, new[b])
        verify(b, [], r, "before")
        verify(b, pre(p), r, "pre_gpu")
        verify(b, p, r, "after")
        local = group(p, "architecture")
        assert len(local.keys() - {"output-beam"}) == int(r["designs"]) >= 2
        gs = {x["architecture"] for x in p if x["stage"] == "gpu"} - {"output-beam"}
        assert len(gs) == int(r["gpu_designs"]) >= 2
        for name, rows in local.items():
            ar = arch[b, name]
            verify(b, rows, ar, "all_plus_before")
            if pre(rows):
                verify(b, pre(rows), ar, "pre_gpu_plus_before")
            if ar["seed_plus_before"] != "-":
                verify(
                    b, [x for x in rows if x["stage"] == "seed"], ar, "seed_plus_before"
                )
        eq(
            r,
            "best_single_plus_before",
            max(score(b, a + rows) for rows in local.values()),
        )
        for (l, va, *_), av, nv in zip(vbs[b], bests(b, a), bests(b, new[b])):
            if av == nv:
                continue
            assert nv and (av is None or nv < av)
            assert (
                str(nv) == depths[b, l]["after"]
                and str(av or "-") == depths[b, l]["before"]
            )
            seen.add((b, l))
    assert seen == depths.keys()
    gpu = records(d / "gpu.tsv")
    roots = {r["file"]: r for rr in allp.values() for r in rr}
    bydir = collections.defaultdict(list)
    for rr in roots.values():
        if rr["stage"] == "gpu":
            bydir[str(Path(rr["file"]).parent)].append(rr)
    for job in gpu:
        b = job["bench"]
        inp = roots[job["input"]]
        sub = bydir[job["output_dir"]]
        assert len(sub) == int(job["verified"])
        assert (job["prior_relation"] == "dominated") == any(
            int(r["depth"]) <= int(inp["depth"])
            and int(r["ands"]) <= int(inp["ands"])
            and (r["depth"], r["ands"]) != (inp["depth"], inp["ands"])
            for r in old[b]
        )
        eq(job, "capped_gain", score(b, old[b] + sub) - score(b, old[b]))
    assert (
        len(roots) == 5192
        and sum(map(len, bydir.values())) == 2900
        and len(arch) == 372
    )
    print(
        "OK: 100 benches, 372 design rows including hybrids, 380 improvements, 5192 candidate records, 277 GPU jobs"
    )


if __name__ == "__main__":
    main()
