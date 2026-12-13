#!/usr/bin/env python3
"""Verify seed AIGs against the original truth table and register equivalent ones.

    verify_seed.py BENCH FILE.aig [FILE.aig ...] --src FAMILY/VARIANT

For every file: ABC `read_truth -xf; st; &get; &cec -t FILE` must say equivalent,
and AND/level come from ABC `print_stats` (not the AIGER header).
Every attempt is appended to seeds/attempts.tsv; equivalent ones also to
seeds/points.tsv (bench src depth ands file seconds), the input of the GPU stage.
Inequivalent files are never registered.  Appends are flock-protected.
"""

import argparse
import fcntl
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRUTH = ROOT / "data/truth"
SEEDS = ROOT / "seeds"
STATS = re.compile(r"\band\s*=\s*(\d+).*?\blev\s*=\s*(\d+)", re.S)


def check(bench, file, timeout=600):
    truth = TRUTH / f"{bench}.truth"
    cmd = f'read_truth -xf "{truth}"; st; &get; &cec -t "{file}"; read_aiger "{file}"; print_stats'
    t = time.monotonic()
    try:
        r = subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "cec_timeout", "", "", time.monotonic() - t
    out = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout + r.stderr)
    m = STATS.search(out)
    if "Networks are equivalent" in out:
        status = "equivalent"
    elif "NOT equivalent" in out:
        status = "inequivalent"
    else:
        status = "error"
    if not m:
        return status if status != "equivalent" else "stats_missing", "", "", time.monotonic() - t
    return status, int(m[2]), int(m[1]), time.monotonic() - t


def append(path, header, row):
    new = not path.exists()
    with path.open("a") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        if new or path.stat().st_size == 0:
            fh.write("\t".join(header) + "\n")
        fh.write("\t".join(map(str, row)) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench")
    p.add_argument("files", nargs="+", type=Path)
    p.add_argument("--src", required=True, help="family/variant label, e.g. mul/booth")
    p.add_argument("--gen-seconds", default="", help="generation time to record")
    a = p.parse_args()
    if not re.fullmatch(r"ex2\d\d", a.bench):
        p.error("bad bench")
    ok = 0
    for f in a.files:
        f = f.resolve()
        status, depth, ands, sec = check(a.bench, f)
        append(SEEDS / "attempts.tsv", ("bench", "src", "depth", "ands", "file", "status", "cec_seconds", "gen_seconds"),
               (a.bench, a.src, depth, ands, f, status, f"{sec:.3f}", a.gen_seconds))
        if status == "equivalent":
            append(SEEDS / "points.tsv", ("bench", "src", "depth", "ands", "file", "seconds"),
                   (a.bench, a.src, depth, ands, f, a.gen_seconds))
            ok += 1
        print(f"{a.bench}\t{a.src}\t{status}\tand={ands}\tlev={depth}\t{f}")
    raise SystemExit(0 if ok == len(a.files) else 1)


if __name__ == "__main__":
    main()
