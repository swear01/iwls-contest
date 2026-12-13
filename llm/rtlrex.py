#!/usr/bin/env python3
"""Synthesize the published RTLREX Verilog and verify it against official truth."""

import argparse
import csv
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def run(command, timeout, log):
    with log.open("w") as stream:
        try:
            result = subprocess.run(
                command, stdout=stream, stderr=subprocess.STDOUT, timeout=timeout
            )
        except subprocess.TimeoutExpired:
            return "timeout"
    return "ok" if result.returncode == 0 else f"exit_{result.returncode}"


def measure(bench, args):
    started = time.monotonic()
    rtl = args.rtl / f"{bench}.v"
    truth = args.truth / f"{bench}.truth"
    aig = args.out / f"{bench}_rtlrex.aig"
    candidate = aig.with_suffix(".tmp.aig")
    aig.unlink(missing_ok=True)
    candidate.unlink(missing_ok=True)
    synthesis = (
        f"read_verilog {rtl}; hierarchy -auto-top; synth -flatten; "
        f"aigmap; opt_clean; write_aiger {candidate}"
    )
    # Bound glibc arena reservations so Yosys worker threads fit inside the AS cap.
    yosys_status = run(
        ["env", "MALLOC_ARENA_MAX=2", "prlimit", "--as=2147483648", "--",
         "yosys", "-Q", "-T", "-q", "-p", synthesis],
        args.synth_timeout, args.out / f"{bench}.yosys.log",
    )
    verification = "not_run"
    point = None
    if yosys_status == "ok" and candidate.is_file():
        abc_log = args.out / f"{bench}.abc.log"
        command = (
            f"read_aiger {candidate}; print_stats; read_truth -xf {truth}; "
            f"st; &get; &cec -t {candidate}"
        )
        verification = run(["abc", "-q", command], 120, abc_log)
        if verification == "ok":
            output = abc_log.read_text()
            depth = re.search(r"\blev\s*=\s*(\d+)", output)
            ands = re.search(r"\band\s*=\s*(\d+)", output)
            if "Networks are equivalent" in output and depth and ands:
                verification = "equivalent"
                candidate.replace(aig)
                point = (bench, "rtlrex", depth[1], ands[1], str(aig))
            elif "Networks are NOT equivalent" in output:
                verification = "mismatch"
            else:
                verification = "undecided_or_no_stats"
    elif yosys_status == "ok":
        yosys_status = "no_aig"
    candidate.unlink(missing_ok=True)
    seconds = f"{time.monotonic() - started:.3f}"
    print(bench, yosys_status, verification, seconds, flush=True)
    return (bench, yosys_status, verification, seconds), (*point, seconds) if point else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("benches", nargs="+")
    parser.add_argument("--rtl", type=Path, default=Path("data/rtlrex/experiments/tt100-final/rtl/with_skill"))
    parser.add_argument("--truth", type=Path, default=Path("data/official/benchmarks/truth"))
    parser.add_argument("--out", type=Path, default=Path("run/rtlrex"))
    parser.add_argument("--synth-timeout", type=int, default=420)
    args = parser.parse_args()
    if any(not re.fullmatch(r"ex2\d{2}", bench) for bench in args.benches):
        parser.error("benchmark names must be ex200 through ex299")
    args.out.mkdir(parents=True, exist_ok=True)

    with (
        (args.out / "attempts.tsv").open("w") as attempts,
        (args.out / "points.tsv").open("w") as points,
        ThreadPoolExecutor(max_workers=2) as executor,
    ):
        attempt_table = csv.writer(attempts, delimiter="\t", lineterminator="\n")
        point_table = csv.writer(points, delimiter="\t", lineterminator="\n")
        attempt_table.writerow(("bench", "yosys", "cec", "seconds"))
        point_table.writerow(("bench", "src", "depth", "ands", "file", "seconds"))
        for attempt, point in executor.map(lambda bench: measure(bench, args), args.benches):
            attempt_table.writerow(attempt)
            if point:
                point_table.writerow(point)
            attempts.flush()
            points.flush()


if __name__ == "__main__":
    main()
