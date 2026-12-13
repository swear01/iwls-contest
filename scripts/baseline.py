#!/usr/bin/env python3
"""Generate ABC seeds and record only truth-table-equivalent AIGs as points."""

import argparse
import csv
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from time import monotonic


# The four recipes from round 5's scripts/gen_init.sh.
RECIPES = {
    "c": "collapse; strash",
    "t": "strash; &get; &ttopt; &put",
    "m": "collapse; muxes; strash",
    "f": "collapse; sop; fx; strash",
}
POINT_FIELDS = ("bench", "src", "depth", "ands", "file", "seconds")


def abc(script, timeout):
    try:
        result = subprocess.run(
            ["abc", "-q", script], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as error:
        return "timeout", (error.stdout or b"").decode(errors="replace")
    return ("ok" if result.returncode == 0 else "error"), result.stdout.decode(errors="replace")


def inspect(truth, output, timeout):
    """Return status, depth and area from the written AIG, with ABC diagnostics."""
    stats_status, stats_log = abc(f"read_aiger {output}; print_stats", timeout)
    stats_log = re.sub(r"\x1b\[[0-9;]*m", "", stats_log)
    depth = re.search(r"\blev\s*=\s*(\d+)", stats_log)
    ands = re.search(r"\band\s*=\s*(\d+)", stats_log)
    if stats_status != "ok" or not depth or not ands:
        return "stats_error", "", "", stats_log
    depth, ands = int(depth[1]), int(ands[1])
    with output.open("rb") as stream:
        header = stream.readline().split()
    if len(header) < 6 or header[0] != b"aig" or int(header[5]) != ands:
        return "header_mismatch", depth, ands, stats_log

    cec_status, cec_log = abc(f"read_truth -xf {truth}; st; &get; &cec -t {output}", timeout)
    if cec_status == "ok":
        if "Networks are equivalent" in cec_log:
            cec_status = "equivalent"
        elif "Networks are NOT equivalent" in cec_log:
            cec_status = "inequivalent"
        else:
            cec_status = "undecided"
    return cec_status, depth, ands, stats_log + cec_log


def generate(bench, tag, start_script, truth_dir, out_dir, timeout):
    truth = truth_dir / f"{bench}.truth"
    name = f"{bench}_{tag}"
    output = out_dir / f"{name}.aig"
    temporary = out_dir / f".{name}.aig"
    temporary.unlink(missing_ok=True)
    output.unlink(missing_ok=True)
    start = monotonic()
    script = f"{start_script}; write_aiger {temporary}"
    status, log = abc(script, timeout)
    generation_seconds = monotonic() - start

    depth = ands = ""
    if status == "ok" and temporary.is_file():
        status, depth, ands, verify_log = inspect(truth, temporary, timeout)
        log += verify_log
    elif status == "ok":
        status = "no_aig"
    if status == "equivalent":
        temporary.replace(output)
    else:
        temporary.unlink(missing_ok=True)
    log_path = out_dir / f"{name}.log"
    log_path.write_text(f"{script}\n{log}")
    return (
        bench, name, depth, ands, str(output) if status == "equivalent" else "",
        f"{generation_seconds:.3f}", status, f"{monotonic() - start:.3f}", str(log_path),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("truth_dir", type=Path)
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("benches", nargs="+")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=120, help="seconds per tool call")
    parser.add_argument("--deepsyn-from", type=Path,
                        help="separate ABC arm: run &deepsyn -T 5 on one selected seed per bench")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    selected = {}
    if args.deepsyn_from:
        with args.deepsyn_from.open(newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                if row["bench"] in selected:
                    parser.error(f"--deepsyn-from has duplicate selection for {row['bench']}")
                selected[row["bench"]] = Path(row["file"])
    jobs = []
    for bench in args.benches:
        truth = args.truth_dir / f"{bench}.truth"
        if not re.fullmatch(r"ex2\d\d", bench) or not truth.is_file():
            parser.error(f"missing or invalid truth table: {bench}")
        if args.deepsyn_from:
            seed = selected.get(bench)
            if seed is None or not seed.is_file():
                parser.error(f"missing seed for {bench}")
            jobs.append((bench, "deepsyn", f"read_aiger {seed}; &get; &deepsyn -T 5; &put"))
        else:
            jobs.extend((bench, tag, f"read_truth -xf {truth}; {recipe}")
                        for tag, recipe in RECIPES.items())
    if len(set(args.benches)) != len(args.benches):
        parser.error("select each benchmark once")

    with (
        ThreadPoolExecutor(max_workers=args.workers) as pool,
        (args.out_dir / "attempts.tsv").open("w", newline="") as attempt_stream,
        (args.out_dir / "points.tsv").open("w", newline="") as point_stream,
    ):
        attempts = csv.writer(attempt_stream, delimiter="\t", lineterminator="\n")
        points = csv.writer(point_stream, delimiter="\t", lineterminator="\n")
        attempts.writerow((*POINT_FIELDS, "status", "elapsed_seconds", "log"))
        points.writerow(POINT_FIELDS)
        futures = [
            pool.submit(generate, *job, args.truth_dir, args.out_dir, args.timeout)
            for job in jobs
        ]
        for future in as_completed(futures):
            row = future.result()
            attempts.writerow(row)
            attempt_stream.flush()
            if row[6] == "equivalent":
                points.writerow(row[:len(POINT_FIELDS)])
                point_stream.flush()
            print(f"{row[1]} {row[6]} {row[7]}s", flush=True)


if __name__ == "__main__":
    main()
