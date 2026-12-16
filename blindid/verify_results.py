"""Replay both the blind first pass and the final references from this checkout."""

import argparse
import csv
import hashlib
import runpy
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def load(table, key):
    with (HERE / "eval" / table).open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    by_id = {r[key]: r for r in rows}
    if len(rows) != 100 or set(by_id) != {f"f{i:03}" for i in range(1, 101)}:
        raise ValueError(f"Invalid or duplicate IDs in {table}")
    return by_id


def compare(path, expected, n):
    f = runpy.run_path(str(path))["f"]
    mismatch = 0
    for x, y in enumerate(expected):
        v = f(x)
        if not 0 <= v < 1 << n:
            raise ValueError(f"{path.name} output out of range at {x}")
        mismatch += (v ^ y).bit_count()
    return mismatch


def replay(job):
    truth, mapping, row = job
    b = mapping["original"]
    raw = (truth / f"{b}.truth").read_bytes()
    if b != row["original"] or hashlib.sha256(raw).hexdigest() != mapping["sha256"]:
        raise ValueError(f"{b} mapping or input digest mismatch")
    lines = raw.split()
    n = int(row["n_out"])
    if len(lines) != n or any(len(s) != 1 << int(row["n_in"]) for s in lines):
        raise ValueError(f"{b} inconsistent dimensions")
    # Each row is one output bit, with x=0 at the right edge.
    expected = [
        sum((bit - 48) << j for j, bit in enumerate(col)) for col in zip(*lines)
    ][::-1]
    final = ROOT / "ref" / f"{b}.py"
    first = HERE / "first_pass" / f"{b}.py"
    errors = compare(final, expected, n)
    original = compare(first, expected, n) if first.exists() else errors
    if (
        errors
        or original != int(row["mismatch_bits"])
        or str(not original) != row["indep_verified"]
    ):
        raise ValueError(f"{b} mismatch bits, first pass {original}, final {errors}")
    return original == 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--truth", type=Path, default=ROOT / "data/truth")
    p.add_argument("--jobs", type=int, default=2)
    args = p.parse_args()
    mapping = load("mapping.tsv", "blind_id")
    results = load("results.tsv", "id")
    if {r["original"] for r in mapping.values()} != {f"ex{i}" for i in range(200, 300)}:
        p.error("Expected all 100 original benchmarks")
    jobs = [(args.truth, m, results[k]) for k, m in mapping.items()]
    with ProcessPoolExecutor(args.jobs) as pool:
        count = sum(pool.map(replay, jobs))
    print(
        f"Reproduced 100 input digests and bit error counts. First pass {count}/100 exact. Final 100/100 exact."
    )


if __name__ == "__main__":
    main()
