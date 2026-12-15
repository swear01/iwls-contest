#!/usr/bin/env python3
"""Map the same cone several ways, then share ANDs across the chosen outputs.

Inputs are a verified front and a TSV of bench/L targets. Outputs are only
candidates until ABC verifies each *complete* circuit against its truth table.
"""

import argparse
import csv
import subprocess
import tempfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from cone_portfolio import choose, cone, expand, load_graph

FLOWS = {f"k{k}": f"&if -g -K {k} -C 32; &st; &b -d" for k in (4, 5, 6, 7, 10)}
FLOWS["sop"] = "&dch -f; &sopb"
FLOWS["dch"] = "&dch -f; &if -g"


def sample(rows, limit):
    """Cover the first step, the minimum and the largest adjacent area drops."""
    ordered = sorted(rows)
    if len(ordered) <= limit:
        return ordered
    jumps = sorted(
        range(1, len(ordered)),
        key=lambda i: ordered[i - 1][1] / ordered[i][1],
        reverse=True,
    )
    return [ordered[i] for i in sorted({0, len(ordered) - 1, *jumps[: limit - 2]})]


def remap(inputs, folder, timeout):
    for depth, area, src in inputs:
        for tag, flow in FLOWS.items():
            if area > 12000 and tag not in ("k4", "k7", "sop"):
                continue
            dest = folder / f"d{depth}_{tag}.aig"
            cmd = f'&r "{src}"; {flow}; &w "{dest}"'
            try:
                result = subprocess.run(
                    ["abc", "-q", cmd],
                    capture_output=True,
                    cwd=folder,
                    timeout=timeout,
                    check=False,
                )
            except subprocess.TimeoutExpired:
                yield depth, tag, None, "timeout"
                continue
            if result.returncode or not dest.is_file() or not dest.stat().st_size:
                yield depth, tag, None, "error"
                continue
            yield depth, tag, dest, "ok"


def search(bench, rows, caps, dest, width, limit, timeout, selected=None):
    if selected is None:
        selected = sample(rows, limit)
    graph, banks = load_graph([p for _, _, p in rows])
    labels = [f"base{d}" for d, _, _ in rows]
    runs = []
    with tempfile.TemporaryDirectory(prefix=bench + "-") as td:
        for depth, tag, path, status in remap(selected, Path(td).resolve(), timeout):
            runs.append((bench, depth, tag, status))
            if path is None:
                continue
            outputs = expand(graph, path)
            if len(outputs) != len(banks):
                raise ValueError(f"output count changed on {bench}")
            idx = len(labels)
            labels.append(f"d{depth}-{tag}")
            for choices, output in zip(banks, outputs):
                choices.setdefault(output, idx)
    # Compute each shared cone only once. A bitmap union charges a shared node once.
    costs = {lit: cone(graph, lit) for bank in banks for lit in bank}
    ranked = [sorted(bank, key=lambda lit: costs[lit].bit_count()) for bank in banks]
    found = []
    bound = float("inf")
    for cap in sorted(set(caps)):
        bound = min(
            bound, min((a for d, a, _ in rows if d <= cap), default=float("inf"))
        )
        candidates = [
            [(u, costs[u]) for u in bank if graph.depth(u) <= cap] for bank in ranked
        ]
        if not all(candidates):
            continue
        if max(c[0][1].bit_count() for c in candidates) >= bound:
            continue
        a, d, roots = choose(graph, candidates, width)
        if a >= bound:
            continue
        f = dest / f"{bench}_l{cap}.aig"
        if graph.write(f, roots) != (a, d):
            raise RuntimeError(f"wrong output cost for {bench} at {cap}")
        sources = [labels[bank[u]] for bank, u in zip(banks, roots)]
        found.append((bench, f"remap/L{cap}", f, d, a, ",".join(sources)))
        bound = a
    return found, runs


def worker(job):
    return search(*job)


def read_inputs(front, targets):
    rows = defaultdict(list)
    caps = defaultdict(list)
    with front.open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rows[r["bench"]].append(
                (
                    int(r["depth"]),
                    int(r["ands"]),
                    Path(r["file"]).expanduser().resolve(),
                )
            )
    with targets.open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            caps[r["bench"]].append(int(r["L"]))
    return rows, caps


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--targets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--width", type=int, default=8)
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--timeout", type=int, default=60)
    args = ap.parse_args()
    if min(args.jobs, args.width, args.timeout) < 1 or args.limit < 2:
        ap.error("jobs, width and timeout must be positive, limit must be at least 2")
    rows, caps = read_inputs(args.front, args.targets)
    dest = args.out.resolve()
    benches = args.bench or sorted(rows)
    if any(not rows[b] or not caps[b] for b in benches):
        ap.error("missing front or targets")
    dest.mkdir(parents=True, exist_ok=False)
    jobs = [
        (b, rows[b], caps[b], dest, args.width, args.limit, args.timeout)
        for b in benches
    ]
    with (
        (dest / "manifest.tsv").open("w", buffering=1) as mf,
        (dest / "runs.tsv").open("w", buffering=1) as rf,
        ProcessPoolExecutor(args.jobs) as pool,
    ):
        w = csv.writer(mf, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "sources"])
        r = csv.writer(rf, delimiter="\t", lineterminator="\n")
        r.writerow(["bench", "depth", "flow", "status"])
        for b, (hits, runs) in zip(benches, pool.map(worker, jobs)):
            w.writerows(hits)
            r.writerows(runs)
            print(b, len(hits), len(runs), flush=True)


if __name__ == "__main__":
    main()
