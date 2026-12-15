#!/usr/bin/env python3
"""Resynthesize competing steps from both ends of the area-delay curve.

For every benchmark take the shallowest, the smallest, and steps following
the biggest relative area reductions. Try several optimizations at each step.
Export full circuits selected by union cost of their output cones. Every
exported graph needs CEC and independent measurement.
"""

import argparse
import csv
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cone_portfolio import choose, cone, expand, load_graph
from remap_outputs import read_inputs, sample

FLOWS = {
    "strash": "&dc2; &sopb; &st; &if -g -K 6 -C 64; &st; &b -d",
    "choices": "&synch2 -R 0; &if -g -K 6 -C 64; &st; &dch -f; &sopb",
    "cascade": "&dch -f; &if -g -K 9 -C 32; &st; &dch -f; &if -g -K 5 -C 64; &st; &b -d",
    "factored": "&dch -f; &if -K 6 -a; &mfs; &st; &dc2; &dch -f; &if -g; &st; &sopb",
    "mixed": "&sopb; &st; &dch -f; &if -g -K 7 -C 64; &st; &sopb",
    "cut4": "&if -g -K 4 -C 64; &st; &b -d; &dch -f; &if -g -K 6 -C 64",
    "fast": "&dch -f; &if -g; &st; &sopb; &b -d",
}


def work(task):
    b, rows, caps, dest, limit, width, retry = task
    if retry is None:
        chosen = sample([r for r in rows if r[1] <= 16000], limit)
        flows = FLOWS
    else:
        chosen = [r for r in rows if r[0] in retry]
        flows = {"tiny": "&if -g -K 4 -C 8; &st; &b -d"}
    graph, banks = load_graph([p for _, _, p in rows])
    tags = [f"base{d}" for d, _, _ in rows]
    runs = []
    with tempfile.TemporaryDirectory(prefix=b) as tmp:
        src = Path(tmp) / "in.aig"
        out = Path(tmp) / "out.aig"
        for d, a, p in chosen:
            src.write_bytes(p.read_bytes())
            for tag, cmd in flows.items():
                if a > 4200 and tag not in ("strash", "mixed", "fast", "tiny"):
                    continue
                out.unlink(missing_ok=True)
                try:
                    proc = subprocess.run(
                        ["abc", "-q", "&r in.aig; " + cmd + "; &w out.aig"],
                        cwd=tmp,
                        capture_output=True,
                        timeout=28,
                        check=False,
                    )
                    status = "ok" if not proc.returncode and out.exists() else "error"
                except subprocess.TimeoutExpired:
                    status = "timeout"
                runs.append((b, d, a, tag, status))
                if status != "ok":
                    continue
                outs = expand(graph, out)
                if len(outs) != len(banks):
                    raise ValueError(b)
                tags.append(f"d{d}-{tag}")
                for u, bank in zip(outs, banks):
                    bank.setdefault(u, len(tags) - 1)
    costs = {u: cone(graph, u) for bank in banks for u in bank}
    opts = [sorted(bank, key=lambda u: costs[u].bit_count()) for bank in banks]
    best = float("inf")
    found = []
    for cap in sorted(set(caps)):
        best = min(best, min((a for d, a, _ in rows if d <= cap), default=float("inf")))
        choices = [
            [(u, costs[u]) for u in col if graph.depth(u) <= cap] for col in opts
        ]
        if not all(choices):
            continue
        if max(row[0][1].bit_count() for row in choices) >= best:
            continue
        area, depth, roots = choose(graph, choices, width)
        if area >= best:
            continue
        best = area
        file = dest / f"{b}_L{cap}.aig"
        if graph.write(file, roots) != (area, depth):
            raise ValueError("cost mismatch")
        found.append(
            (
                b,
                f"recover/L{cap}",
                file,
                depth,
                area,
                ",".join(tags[bank[u]] for bank, u in zip(banks, roots)),
            )
        )
    return found, runs


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--targets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--width", type=int, default=16)
    ap.add_argument(
        "--fallback-from",
        type=Path,
        nargs="+",
        help="Retry unsuccessful source depths from runs.tsv with a smaller cut search",
    )
    args = ap.parse_args()
    if min(args.jobs, args.width) < 1 or args.limit < 2:
        ap.error("jobs and width must be positive, limit must be at least 2")
    rows, caps = read_inputs(args.front, args.targets)
    retry = {}
    for path in args.fallback_from or []:
        with path.open() as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                if row["status"] != "ok":
                    retry.setdefault(row["bench"], set()).add(int(row["depth"]))
    benches = args.bench or sorted(retry if args.fallback_from else rows)
    if args.fallback_from:
        benches = [b for b in benches if b in retry]
    if any(not rows[b] or not caps[b] for b in benches):
        ap.error("missing inputs or limits")
    dest = args.out.resolve()
    dest.mkdir(parents=True)
    jobs = [
        (b, rows[b], caps[b], dest, args.limit, args.width, retry.get(b))
        for b in benches
    ]
    with (
        (dest / "manifest.tsv").open("w", buffering=1) as f,
        (dest / "runs.tsv").open("w", buffering=1) as g,
        ProcessPoolExecutor(args.jobs) as pool,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        v = csv.writer(g, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "sources"])
        v.writerow(["bench", "depth", "ands", "flow", "status"])
        for b, (hits, runs) in zip(benches, pool.map(work, jobs)):
            w.writerows(hits)
            v.writerows(runs)
            print(b, len(hits), len(runs), flush=True)


if __name__ == "__main__":
    main()
