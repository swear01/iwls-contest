#!/usr/bin/env python3
"""Run common-seed IWLS baselines or the audited DeepSeek explorer on a CUDA host."""

import argparse
import csv
import json
import os
import shutil
import signal
import socket
import subprocess
import sys
import time
from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path
from threading import Event

from baseline import METHODS, run_baseline
from contest_io import verify


ROOT = Path(__file__).resolve().parent
AIG_REPO = Path(os.environ.get("AIG_REPO", "../AIG"))
LOCK = "/tmp/aig-ge-gpu.lock"
CAPACITY_ERROR = "GPU follow-up exceeded its node capacity"
PILOT = ("ex210", "ex231", "ex253", "ex275", "ex293")
FAMILY_START = (200, 220, 240, 255, 280)


def seed_order(pilot):
    benches = defaultdict(list)
    with (ROOT / "vbs.tsv").open(newline="") as file:
        for row in csv.DictReader(file, delimiter="\t"):
            benches[row["benchmark"]].append(row)
    yield from (benches[bench][0] for bench in PILOT)
    if pilot:
        return
    ordered = sorted(benches, key=lambda bench: (bench not in PILOT, len(benches[bench]), bench))
    families = [[bench for bench in ordered if lo <= int(bench[2:]) < hi]
                for lo, hi in zip(FAMILY_START, FAMILY_START[1:] + (300,))]
    for batch in range(max(map(len, families))):
        for family in families:
            if batch < len(family):
                bench = family[batch]
                yield from benches[bench][int(bench in PILOT):]


def explore(args, graph, output, depth):
    started = time.monotonic()
    env = {**os.environ, "AIG_REPO": str(args.aig_repo), "PYTHONDONTWRITEBYTECODE": "1"}
    for key in ("CLAUDECODE", "ANTHROPIC_CUSTOM_HEADERS"):
        env.pop(key, None)
    endpoint = env.get("DEEPSEEK_ANTHROPIC_BASE_URL", "https://api.deepseek.com/anthropic").rstrip("/")
    if endpoint not in {"https://api.deepseek.com/anthropic", os.environ.get("DEEPSEEK_GATEWAY_URL", "").rstrip("/")} - {""}:
        raise ValueError("unrecognized DeepSeek endpoint")
    env["DEEPSEEK_ANTHROPIC_BASE_URL"] = endpoint
    command = ["timeout", "--kill-after=10s", "450s", sys.executable, str(ROOT / "explorer_iwls.py"),
               "--provider", "deepseek", "--binary", str(args.binary), "--graph", str(graph),
               "--out", str(output), "--depth", str(depth), "--target-depth", "cap", "--objective", "ands",
               "--engine-budget-ms", str(args.engine_ms), "--max-turns", str(args.turns),
               "--max-commands", "150", "--max-nudges", "1", "--llm-timeout-s", "350",
               "--lock", LOCK, "--no-cec", "--keep-aig", "--replay-attempts", "0",
               "--prompt-extra", "First use a strong area flow, then branch from checkpoints to compare perturbations. "
               "Batch several short passes per tool call. Keep the best AND count at the specified depth cap."]
    with (output / "runner.log").open("w") as log:
        exit_code = subprocess.run(command, env=env, stdout=log, stderr=subprocess.STDOUT).returncode
    run_dir = max(output.glob(f"{graph.stem}-*"), default=None)
    result = {"wall_s": round(time.monotonic() - started, 3), "runner_exit": exit_code}
    if run_dir is None:
        return dict(result, error="runner failed before creating its run directory")

    def records(name):
        path = run_dir / name
        return [json.loads(line) for line in path.read_text().splitlines()] if path.is_file() else []

    models = records("provider_responses.jsonl")
    llm = read_object(run_dir / "llm.json")
    progress = read_object(run_dir / "progress.json")
    best = read_object(run_dir / "best.json")
    operations = [row for row in records("trace.jsonl") if row["kind"] == "opt"]
    result.update(engine_ms=progress.get("engine_ms", 0.0), commands=progress.get("commands", 0),
                  provider_responses=len(models), models=sorted({x["model"] for x in models}),
                  turns=llm.get("num_turns"), llm_wall_s=llm.get("llm_wall_s"), terminal=llm.get("subtype"),
                  cost=llm.get("deepseek_cost"), overshot=progress.get("engine_ms", 0) > args.engine_ms,
                  gpu_capacity_errors=sum(CAPACITY_ERROR in (row.get("error") or "") for row in operations),
                  gpu_oom=any("out of memory" in (row.get("error") or "").lower() for row in operations))
    if not models or not all(row["reported_model"] for row in models):
        return dict(result, error="missing or unverified provider response model")
    if not operations or not any(row["ok"] for row in operations) or not result["cost"]:
        return dict(result, error="no successful optimization pass or no token usage")
    if llm.get("is_error") and llm.get("subtype") != "error_max_turns":
        return dict(result, error="provider run ended abnormally")
    best_flow = best.get("flow", [])
    best_times = [row["engine_ms_total"] for row in operations if row["ok"] and row["flow"] == best_flow
                  and row["ands"] == best.get("ands") and row["depth"] == best.get("depth")]
    if best_flow and (not best_times or min(best_times) > args.engine_ms):
        return dict(result, error="best checkpoint lacks an in-budget optimization trace")
    result["engine_ms_at_best"] = min(best_times, default=0.0)
    candidate = run_dir / "best_state.aig"
    if not best.get("flow") and not candidate.is_file():
        shutil.copyfile(graph, candidate)
    return dict(result, path=str(candidate), ands=best.get("ands"), depth=best.get("depth"))


def read_object(path):
    return json.loads(path.read_text()) if path.is_file() else {}


def run(args, seed, method):
    from aigdriver import AigCrash, AigError

    depth = int(seed["depth"])
    graph = ROOT / seed["graph"]
    output = args.out / graph.stem / method
    output.mkdir(parents=True, exist_ok=True)
    result = {"point": graph.stem, "method": method, "verified": False, "budget_ms": args.engine_ms,
              "engine_commit": args.engine_commit}
    try:
        measurement = (explore(args, graph, output, depth) if method == "deepseek"
                       else run_baseline(method, aig_repo=args.aig_repo, binary=args.binary, graph=graph,
                                         out=output, depth_limit=depth, engine_budget_ms=args.engine_ms, lock_path=LOCK))
        result.update(measurement)
        if method != "deepseek":
            result["gpu_capacity_errors"] = int(CAPACITY_ERROR in (result.get("error") or ""))
        if result.get("path"):
            candidate = Path(result["path"])
            verification = verify(ROOT / seed["truth"], candidate)
            result.update(engine_ands=result.get("ands"), engine_depth=result.get("depth"), **verification)
            if result["verified"] and result["depth"] > depth:
                result.update(verified=False, error="official ABC depth exceeds cap")
    except (AigCrash, AigError, OSError, RuntimeError, ValueError) as exc:
        key = os.environ.get("DEEPSEEK_API_KEY")
        error = str(exc).replace(key, "[redacted]") if key else str(exc)
        result.update(error=f"{type(exc).__name__}: {error}")
    partial = output / "result.json.tmp"
    partial.write_text(json.dumps(result, indent=2) + "\n")
    partial.replace(output / "result.json")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--aig-repo", type=Path, default=AIG_REPO)
    parser.add_argument("--methods", choices=[*METHODS, "deepseek"], nargs="+", required=True)
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--engine-ms", type=int, default=4000)
    parser.add_argument("--turns", type=int, default=12)
    parser.add_argument("--max-usd", type=float, default=12.0)
    parser.add_argument("--seconds", type=float, default=0, help="stop launching new runs after this wall time")
    parser.add_argument("--points-file", type=Path, help="restrict to these newline-separated VBS point IDs")
    args = parser.parse_args()
    args.aig_repo = args.aig_repo.resolve()
    args.engine_commit = subprocess.check_output(["git", "-C", str(args.aig_repo), "rev-parse", "HEAD"], text=True).strip()
    sys.path.insert(0, str(args.aig_repo / "tools" / "explore"))
    args.binary = Path(os.environ.get("AIG_BIN", args.aig_repo / "build/aig"))
    args.out = args.out.resolve()
    args.out.mkdir(parents=True, exist_ok=True, mode=0o700)
    if not args.binary.is_file() or min(args.jobs, args.engine_ms, args.turns) <= 0:
        parser.error("AIG binary and positive jobs, engine time and turns are required")
    results = args.out / "results.jsonl"
    previous = [json.loads(line) for line in results.read_text().splitlines()] if results.is_file() else []
    completed = {(row["point"], row["method"]) for row in previous}
    recovered = []
    for path in args.out.glob("ex*/*/result.json"):
        row = read_object(path)
        if (row["point"], row["method"]) not in completed:
            recovered.append(row)
            completed.add((row["point"], row["method"]))
    previous.extend(recovered)
    cost = sum((row.get("cost") or {}).get("usd", 0) for row in previous)
    points = set(args.points_file.read_text().split()) if args.points_file else None
    pending = iter((seed, method) for seed in seed_order(args.pilot) for method in args.methods
                   if (points is None or Path(seed["graph"]).stem in points)
                   and (Path(seed["graph"]).stem, method) not in completed)
    started = time.monotonic()
    count = 0
    running = set()
    drain = Event()
    signal.signal(signal.SIGINT, lambda *_: drain.set())
    signal.signal(signal.SIGTERM, lambda *_: drain.set())
    with ThreadPoolExecutor(max_workers=args.jobs) as pool, results.open("a", buffering=1) as log:
        for row in recovered:
            log.write(json.dumps(row) + "\n")
        if recovered:
            print(f"Recovered {len(recovered)} completed run records", flush=True)
        while True:
            while (len(running) < args.jobs and not drain.is_set()
                   and (not args.seconds or time.monotonic() - started < args.seconds)):
                item = next(pending, None)
                if item is None:
                    break
                seed, method = item
                if method == "deepseek" and (not os.environ.get("DEEPSEEK_API_KEY") or cost >= args.max_usd):
                    continue
                running.add(pool.submit(run, args, seed, method))
            if not running:
                break
            ready, running = wait(running, return_when=FIRST_COMPLETED)
            for future in ready:
                row = future.result()
                log.write(json.dumps(row) + "\n")
                count += 1
                cost += (row.get("cost") or {}).get("usd", 0)
                if args.pilot or count % 20 == 0 or not row["verified"]:
                    print(f"{count} {row['method']} {row['point']} verified={row['verified']} USD={cost:.4f}", flush=True)
    print(f"Wrote {count} results in {time.monotonic() - started:.1f}s, total official-price USD {cost:.4f}")


if __name__ == "__main__":
    main()
