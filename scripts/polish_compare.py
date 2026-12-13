#!/usr/bin/env python3
"""Run the same six GPU search branches on each seed and verify against truth."""

import argparse
import csv
import fcntl
import os
import re
import signal
import socket
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path


GPU_LOCK = Path("/tmp/aig-ge-gpu.lock")
DEFAULT_AIG = Path(os.environ.get("AIG_BIN", "aig"))
DEFAULT_TRUTH = Path(__file__).resolve().parent.parent / "data/truth"
STATS = re.compile(r"ands=(\d+) depth=(\d+).*last_ms=([\d.]+)")
ABC_STATS = re.compile(r"\band\s*=\s*(\d+).*\blev\s*=\s*(\d+)")


class EngineCommandError(RuntimeError):
    pass


@contextmanager
def deadline(seconds):
    def expired(_signum, _frame):
        raise TimeoutError(f"timeout after {seconds}s")

    previous = signal.signal(signal.SIGALRM, expired)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def optimize(args, seed, out, log, candidates, vbs_depths=()):
    with GPU_LOCK.open("a") as lock:
        with deadline(args.lock_timeout):
            fcntl.flock(lock, fcntl.LOCK_EX)

        started = time.monotonic()
        with subprocess.Popen(
            [args.aig], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=log, text=True, bufsize=1,
        ) as engine:
            def send(command):
                print(f"> {command}", file=log, flush=True)
                engine.stdin.write(command + "\n")
                engine.stdin.flush()
                lines = []
                for line in engine.stdout:
                    line = line.rstrip()
                    print(line, file=log, flush=True)
                    if line == "ok":
                        return "\n".join(lines)
                    if line.startswith("error:"):
                        raise EngineCommandError(f"{command}: {line}")
                    lines.append(line)
                raise RuntimeError(f"GPU engine exited while running {command}")

            def stats():
                match = STATS.search(send("stats"))
                if not match:
                    raise RuntimeError("GPU stats missing")
                return int(match[1]), int(match[2]), float(match[3])

            failures = []

            def branch(name, cap, base="seed"):
                try:
                    send(f"restore {base}")
                    begin = time.monotonic()
                    if cap is None:
                        for command in ("balance", "rewrite -d --rounds 0", "balance"):
                            send(command)
                            _, cap, _ = stats()
                    for stage, command in (("sweep", "resyn2rs"), ("polish", "polish")):
                        send(f"{command} --max-depth {cap}")
                        ands, depth, _ = stats()
                        if depth > cap:
                            raise EngineCommandError(f"{command} exceeded cap {cap} with depth {depth}")
                        seconds = time.monotonic() - begin
                        file = out / f"{name}_{stage}.aig"
                        send(f'write "{file}"')
                        candidates.append((name, stage, cap, ands, depth, file, seconds))
                except EngineCommandError as error:
                    print(f"branch {name} failed: {error}", file=log, flush=True)
                    failures.append(name)

            try:
                with deadline(args.gpu_timeout):
                    send(f'read "{seed}"')
                    _, depth, _ = stats()
                    send("checkpoint seed")
                    if args.caps == "plus":
                        for extra in (0, 2, 5, 10, 20):
                            branch(f"plus{extra}", depth + extra)
                        branch("dmin", None)
                    else:
                        # depth-min skeleton first, then one branch per target depth
                        for command in ("balance", "rewrite -d --rounds 0", "balance"):
                            send(command)
                        _, dmin, _ = stats()
                        send("checkpoint dmin")
                        branch("dmin", None)
                        caps = sorted({L for L in vbs_depths if L > dmin})
                        if args.caps == "vbs6" and len(caps) > 5:
                            caps = sorted({caps[round(i * (len(caps) - 1) / 4)] for i in range(5)})
                        for cap in caps:
                            branch(f"d{cap}", cap, "dmin" if cap < depth else "seed")
                    engine.stdin.close()
                    status = engine.wait()
                    if status != 0 and (status != 1 or not failures):
                        raise RuntimeError(f"GPU engine exited with status {status}")
            finally:
                if engine.poll() is None:
                    engine.kill()
                    engine.wait()
        return time.monotonic() - started, failures


def verify(abc, truth, file, expected, log):
    command = f'read_truth -xf "{truth}"; st; &get; &cec -t "{file}"; read_aiger "{file}"; print_stats'
    try:
        result = subprocess.run(
            [abc, "-q", command], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, timeout=600,
        )
    except subprocess.TimeoutExpired:
        return "cec_timeout"
    print(f"> {command}\n{result.stdout}", file=log, flush=True)
    if result.returncode or "Networks are equivalent" not in result.stdout:
        return "cec_failed"
    match = ABC_STATS.search(result.stdout)
    if not match:
        return "abc_stats_missing"
    if (int(match[1]), int(match[2])) != expected:
        return "stats_mismatch"
    return "ok"


def writer(file, header):
    rows = csv.writer(file, delimiter="\t", lineterminator="\n")
    rows.writerow(header.split())
    file.flush()
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seeds", type=Path, help="TSV header: arm, bench, file")
    parser.add_argument("out", type=Path, help="new output directory")
    parser.add_argument("--aig", type=Path, default=DEFAULT_AIG)
    parser.add_argument("--abc", type=Path, default=Path("/usr/local/bin/abc"))
    parser.add_argument("--truth", type=Path, default=DEFAULT_TRUTH)
    parser.add_argument("--lock-timeout", type=int, default=7200)
    parser.add_argument("--gpu-timeout", type=int, default=1200)
    parser.add_argument("--caps", choices=("plus", "vbs", "vbs6"), default="vbs6",
                        help="plus: seed depth + {0,2,5,10,20} and dmin; vbs: dmin, then every "
                             "frozen-VBS depth above dmin; vbs6 (default): dmin + 5 VBS depths spread evenly")
    args = parser.parse_args()
    if args.lock_timeout <= 0 or args.gpu_timeout <= 0:
        parser.error("timeouts must be positive")

    with args.seeds.open(newline="") as source:
        seeds = list(csv.DictReader(source, delimiter="\t"))
    keys = [(row["arm"], row["bench"], row.get("tag", "")) for row in seeds]
    if not seeds or len(keys) != len(set(keys)):
        parser.error("provide one seed per arm and benchmark")
    for row in seeds:
        if not re.fullmatch(r"[\w-]+", row["arm"]) or not re.fullmatch(r"ex2\d\d", row["bench"]):
            parser.error(f"invalid arm or benchmark in {row}")
        if not Path(row["file"]).is_file():
            parser.error(f"seed is missing: {row['file']}")
        if not (args.truth / f"{row['bench']}.truth").is_file():
            parser.error(f"truth table is missing: {row['bench']}")

    fronts = {}
    if args.caps != "plus":
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from frozen_score import frozen_fronts
        archive = Path(__file__).resolve().parent.parent / "data/official/virtual_best_solver.tar.gz"
        fronts = {b: [p[0] for p in pts] for b, pts in frozen_fronts(archive).items()}
    args.out.mkdir(parents=True)
    with (args.out / "jobs.tsv").open("w") as jobs_file, (args.out / "checks.tsv").open("w") as checks_file:
        jobs = writer(jobs_file, "arm bench seed status candidates verified gpu_seconds verify_seconds failed_branches")
        checks = writer(checks_file, "arm bench branch stage cap ands depth file seconds status")
        for row in seeds:
            arm, bench, seed = row["arm"], row["bench"], Path(row["file"])
            tag = row.get("tag", "")
            out = args.out / arm / (f"{bench}-{tag}" if tag else bench)
            out.mkdir(parents=True)
            points_path = out.parent / "points.tsv"
            first = not points_path.exists()
            with points_path.open("a", buffering=1) as points_file, (out / "gpu.log").open("w") as gpu_log:
                points = csv.writer(points_file, delimiter="\t", lineterminator="\n")
                if first:
                    points.writerow("bench src depth ands file seconds".split())
                candidates = []
                gpu_status = "ok"
                failures = []
                try:
                    seconds, failures = optimize(args, seed, out, gpu_log, candidates, fronts.get(bench, ()))
                    gpu_seconds = f"{seconds:.6f}"
                    if failures:
                        gpu_status = "partial"
                except (OSError, RuntimeError) as error:
                    print(error, file=gpu_log)
                    gpu_status = "timeout" if isinstance(error, TimeoutError) else "gpu_error"
                    gpu_seconds = ""

                begin = time.monotonic()
                verified = 0
                with (out / "abc.log").open("w") as abc_log:
                    for name, stage, cap, ands, depth, file, seconds in candidates:
                        truth = args.truth / f"{bench}.truth"
                        status = verify(args.abc, truth, file, (ands, depth), abc_log)
                        checks.writerow((arm, bench, name, stage, cap, ands, depth, file, f"{seconds:.6f}", status))
                        if status == "ok":
                            points.writerow((bench, f"{tag + '/' if tag else ''}{name}_{stage}", depth, ands, file, f"{seconds:.6f}"))
                            verified += 1
                result = (arm, bench, seed, gpu_status, len(candidates), verified, gpu_seconds,
                          f"{time.monotonic() - begin:.6f}", ",".join(failures))
                jobs.writerow(result)
                jobs_file.flush()
                checks_file.flush()
                print(*result, sep="\t", flush=True)


if __name__ == "__main__":
    main()
