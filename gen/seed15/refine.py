"""Run after split.py, in the same working directory."""

import csv
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

rewrite = "rewrite; refactor; rewrite -z; balance"
flows = [
    rewrite,
    "balance; rewrite; balance; rewrite -z; refactor -z; balance",
    "drw; drf; drw -z; balance",
    "dch; if -g -K 6",
    "dch; if -g -K 5",
    "dch; if -g -K 4",
    "&get; &dch; &if -g -K 6; &put",
]
flows += [rewrite + "; " + s for s in flows[3:]]


def optimize(args):
    b, m, i = args
    dest = f"{b}_{m}_f{i}.aig"
    cmd = f"read_aiger {b}_{m}.aig; {flows[i]}; print_stats; write_aiger {dest}"
    result = subprocess.check_output(["abc", "-c", cmd], text=True)
    match = re.search(r"and =\s*(\d+)\s+lev =\s*(\d+)", result)
    if match:
        a, d = map(int, match.groups())
        if d <= 11:
            return a, d, b, f"split/m{m}/f{i}", dest


with open("manifest.tsv", "w") as f, ThreadPoolExecutor(2) as pool:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["bench", "knob", "file", "depth", "ands"])
    for b in ("ex286", "ex288", "ex289"):
        jobs = ((b, m, i) for m in (2, 6, 7, 4) for i in range(len(flows)))
        best = min(filter(None, pool.map(optimize, jobs)))
        a, d, b, k, dest = best
        print(best, flush=True)
        w.writerow([b, k, dest, d, a])
