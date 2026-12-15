#!/usr/bin/env python3
"""Recover depth from near-feasible steps by mapping their slow outputs separately.

Pick a source by the area saved if it could reach earlier target levels. Map
the whole circuit, only the outputs that miss a target, and their neighbours.
Keep a shared bank of all feasible roots. The manifest needs independent CEC.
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
from remap_outputs import read_inputs

MAPPING = {
    "pair": "&dch -f; &if -g; &st; &dch -f; &if -g; &st; &if -g; &st; &b -d",
    "cut": "&dch -f; &if -g -K 6 -C 64; &st; &sopb; &b -d",
    "sop": "&dch -f; &sopb; &st; &dch -f; &sopb",
    "direct": "&if -g -K 8 -C 32; &st; &b -d",
    "area": "&dc2; &dch -f; &if -g -K 5 -C 16; &st; &b -d",
}


def targets(rows, caps, limit):
    options = []
    for d, a, path in rows:
        if a > 16000:
            continue
        promising = []
        for level in caps:
            gap = d - level
            if not 1 <= gap <= 6:
                continue
            incumbent = min(
                (size for depth, size, _ in rows if depth <= level),
                default=float("inf"),
            )
            if a >= incumbent:
                continue
            promising.append(((1 - a / incumbent) / (1 + gap / 2), level))
        if promising:
            _, cap = max(promising)
            options.append((sum(v for v, _ in promising), cap, d, a, path))
    return sorted(options, reverse=True)[:limit]


def slices(graph, roots, cap):
    slow = [i for i, u in enumerate(roots) if graph.depth(u) > cap]
    nearby = [i for i, u in enumerate(roots) if graph.depth(u) >= cap - 1]
    groups = [tuple(range(len(roots))), tuple(slow), tuple(nearby)]
    if len(slow) > 3:
        groups.extend(tuple(slow[i : i + 3]) for i in range(0, len(slow), 3))
    elif len(slow) > 1:
        groups.extend((i,) for i in slow)
    return list(dict.fromkeys(x for x in groups if x))


def map_step(job):
    b, rows, caps, dest, limit, width = job
    plan = targets(rows, caps, limit)
    if not plan:
        return [], []
    graph, banks = load_graph([p for _, _, p in rows])
    labels = [f"base{d}" for d, _, _ in rows]
    log = []
    with tempfile.TemporaryDirectory(prefix=b + "-") as folder:
        work = Path(folder)
        for _, cap, d, a, source in plan:
            src, cols = load_graph([source])
            roots = [next(iter(c)) for c in cols]
            for j, ids in enumerate(slices(src, roots, cap)):
                size, level = src.write(work / "in.aig", [roots[i] for i in ids])
                for tag, flow in MAPPING.items():
                    if j > 0 and tag in ("area", "direct"):
                        continue
                    if size > 5400 and tag not in ("cut", "sop"):
                        continue
                    if size > 2800 and j > 2:
                        continue
                    out = work / "mapped.aig"
                    out.unlink(missing_ok=True)
                    try:
                        proc = subprocess.run(
                            ["abc", "-q", f"&r in.aig; {flow}; &w mapped.aig"],
                            cwd=work,
                            capture_output=True,
                            timeout=35,
                            check=False,
                        )
                        status = (
                            "ok" if not proc.returncode and out.is_file() else "error"
                        )
                    except subprocess.TimeoutExpired:
                        status = "timeout"
                    log.append(
                        (
                            b,
                            d,
                            cap,
                            j,
                            ",".join(map(str, ids)),
                            size,
                            level,
                            tag,
                            status,
                        )
                    )
                    if status != "ok":
                        continue
                    new = expand(graph, out)
                    if len(new) != len(ids):
                        raise ValueError("wrong output count")
                    labels.append(f"d{d}-g{j}-{tag}")
                    for i, u in zip(ids, new):
                        if graph.depth(u) < d:
                            banks[i].setdefault(u, len(labels) - 1)
    costs = {u: cone(graph, u) for bank in banks for u in bank}
    opts = [sorted(bank, key=lambda u: costs[u].bit_count()) for bank in banks]
    found = []
    bound = float("inf")
    for cap in sorted(set(caps)):
        bound = min(
            bound, min((a for d, a, _ in rows if d <= cap), default=float("inf"))
        )
        if not any(d - 6 <= cap < d for _, _, d, _, _ in plan):
            continue
        picks = [[(u, costs[u]) for u in col if graph.depth(u) <= cap] for col in opts]
        if not all(picks):
            continue
        a, d, roots = choose(graph, picks, width)
        if a >= bound:
            continue
        bound = a
        path = dest / f"{b}_l{cap}.aig"
        if graph.write(path, roots) != (a, d):
            raise ValueError("area mismatch")
        found.append(
            (
                b,
                f"critical/L{cap}",
                path,
                d,
                a,
                ",".join(labels[bank[u]] for bank, u in zip(banks, roots)),
            )
        )
    return found, log


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--targets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--limit", type=int, default=4)
    ap.add_argument("--width", type=int, default=20)
    ap.add_argument("--jobs", type=int, default=1)
    a = ap.parse_args()
    rows, caps = read_inputs(a.front, a.targets)
    dest = a.out.resolve()
    benches = a.bench or sorted(rows)
    if min(a.limit, a.width, a.jobs) < 1 or any(
        not rows[b] or not caps[b] for b in benches
    ):
        ap.error("check parameters and benchmark inputs")
    dest.mkdir(parents=True)
    jobs = [(b, rows[b], caps[b], dest, a.limit, a.width) for b in benches]
    with (
        (dest / "manifest.tsv").open("w", buffering=1) as f,
        (dest / "runs.tsv").open("w", buffering=1) as g,
        ProcessPoolExecutor(a.jobs) as pool,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        v = csv.writer(g, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "sources"])
        v.writerow(
            [
                "bench",
                "depth",
                "cap",
                "group",
                "bits",
                "nodes",
                "levels",
                "mapping",
                "status",
            ]
        )
        for b, (hits, log) in zip(benches, pool.map(map_step, jobs)):
            w.writerows(hits)
            v.writerows(log)
            print(b, len(hits), len(log), flush=True)


if __name__ == "__main__":
    main()
