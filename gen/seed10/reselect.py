#!/usr/bin/env python3
"""Revisit depth targets with the largest potential savings from a nearby step."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from remap_outputs import FLOWS, read_inputs, worker


def select(rows, caps, limit):
    rows = sorted(rows)

    def priority(i):
        depth, area, _ = rows[i]
        if area > 8000:
            return -1
        benefit = 0
        for l in caps:
            if l < depth - 5 or l > depth + 3:
                continue
            old = min((s for d, s, _ in rows if d <= l), default=area * 6)
            benefit += (max(0, 1 - area / old) + 0.06) / (1 + abs(depth - l))
        return benefit

    order = sorted(range(len(rows)), key=priority, reverse=True)
    return [rows[i] for i in order if priority(i) >= 0][:limit]


def trial(job):
    FLOWS.clear()
    FLOWS.update(
        {
            "two": "&if -g -K 5 -C 16; &st; &b -d; &if -g -K 7 -C 24; &st; &sopb",
            "use": "&dch -f; &if -g -K 4 -C 32; &st; &b -d; &sopb",
            "d4": "&sopb; &st; &if -g -K 4 -C 16; &st; &dch -f; &if -g -K 5 -C 16; &st; &b -d",
            "bal": "&b -d; &dc2; &b -d; &dch -f; &if -g -K 5 -C 16; &st; &b -d",
        }
    )
    return worker(job)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("targets", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--bench", nargs="+")
    ap.add_argument("--limit", type=int, default=4)
    a = ap.parse_args()
    front, caps = read_inputs(a.front, a.targets)
    dest = a.out.resolve()
    dest.mkdir(parents=True)
    tasks = []
    for b in a.bench or sorted(front):
        chosen = select(front[b], caps[b], a.limit)
        if chosen:
            tasks.append((b, front[b], caps[b], dest, 12, a.limit, 24, chosen))
    with (
        ProcessPoolExecutor(a.jobs) as pool,
        (dest / "manifest.tsv").open("w", buffering=1) as fp,
        (dest / "runs.tsv").open("w", buffering=1) as log,
    ):
        w = csv.writer(fp, delimiter="\t", lineterminator="\n")
        v = csv.writer(log, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "sources"])
        v.writerow(["bench", "depth", "flow", "status"])
        for hits, runs in pool.map(trial, tasks):
            w.writerows(hits)
            v.writerows(runs)
