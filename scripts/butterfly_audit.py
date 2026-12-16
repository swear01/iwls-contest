"""Check the five butterfly truth tables, including two deliberately wrong rules."""

import argparse
import csv
import itertools
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def butterfly(x, n, *, serial=False, padded=False):
    key = (x ^ (x >> (n - 4))) & 15
    word = x
    for bit in range(4):
        step = 1 << bit
        snapshot = word
        for j in range((16 if padded else n) - step):
            if j & step:
                continue
            source = word if serial else snapshot
            if ((source >> (j ^ 1)) ^ (key >> bit)) & 1:
                continue
            if ((snapshot >> j) ^ (snapshot >> (j + step))) & 1:
                word ^= (1 << j) | (1 << (j + step))
    return word & ((1 << n) - 1)


def symmetries(y, n):
    # Test every transposition with fixed outputs, not only adjacent pairs.
    for i, j in itertools.combinations(range(n), 2):
        a, b = 1 << i, 1 << j
        if all(y[x] == y[x ^ a ^ b] for x in range(len(y)) if x & a and not x & b):
            yield i, j


def audit(truth, n):
    name = f"ex{n + 273}"
    raw = (truth / f"{name}.truth").read_bytes().split()
    if len(raw) != n or any(
        len(line) != 1 << n or set(line) - {48, 49} for line in raw
    ):
        raise ValueError(f"Invalid truth table for {name}")
    outputs = [sum((v - 48) << j for j, v in enumerate(col)) for col in zip(*raw)][::-1]
    ref = runpy.run_path(str(ROOT / "ref" / (name + ".py")))["f"]
    serial = padded = 0
    for x, y in enumerate(outputs):
        if y != ref(x) or y != butterfly(x, n) or x.bit_count() != y.bit_count():
            raise ValueError(f"{name} failed on input {x}")
        serial += y != butterfly(x, n, serial=True)
        padded += y != butterfly(x, n, padded=True)
    pairs = list(symmetries(outputs, n))
    if pairs != [(i, i + 1) for i in range(4, n - 5, 2)]:
        raise ValueError(f"{name} unexpected symmetries {pairs}")
    return [
        name,
        n,
        len(outputs),
        len(set(outputs)),
        outputs[16],
        outputs[32],
        serial,
        padded,
        ",".join(f"{a}/{b}" for a, b in pairs),
    ]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--truth", type=Path, default=ROOT / "data/truth")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    rows = [audit(args.truth, n) for n in range(12, 17)]
    with args.out.open("w") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(
            ["bench", "width", "inputs", "distinct_outputs", "y16", "y32", "serial_mismatches", "padded_mismatches", "invariant_input_swaps"]
        )
        w.writerows(rows)
    print(
        f"{sum(r[2] for r in rows):,} inputs matched reference, butterfly and Hamming weight"
    )
