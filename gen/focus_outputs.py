#!/usr/bin/env python3
"""Remap critical arithmetic outputs jointly and individually at a depth cliff."""

import argparse
import csv
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run

from cone_portfolio import choose, cone, expand, load_graph

# Target level and the difficult slice of product bits, indexed from the LSB.
cases = {
    "ex258": (17, [9, 10, 11]),
    "ex263": (17, [10]),
    "ex273": (19, [18, 19, 20, 21]),
    "ex274": (20, list(range(19, 27))),
}
flows = {k: "&if -g -K " + str(k) + " -C 32; &st; &b -d" for k in range(4, 11)}
flows.update(
    {
        11: "&dch -f; &sopb",
        12: "&dch -f; &if -g",
        13: "&syn2; &if -g",
        14: "&dch -f; &if -g -K 9 -C 32; &st; &if -g; &st; &b -d",
    }
)
flows[15] = "&dch -f; &if -g; &st; &dch -f; &if -g; &st; &if -g; &b -d"
flows[16] = "&dch -f; &if -g -K 8 -C 64; &st; &b -d"
flows[17] = "&if -g -K 6 -C 64; &st; &dch -f; &sopb; &b -d"
flows[18] = "&dch -f; &if -g -K 5 -C 64; &st; &b -d"


def probe(x):
    src, k = x
    out = src.with_name(src.stem + f"_{k}.aig")
    run(
        ["abc", "-q", f'&r "{src}"; {flows[k]}; &w "{out}"'],
        capture_output=True,
        check=True,
        timeout=45,
        cwd=src.parent,
    )
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path, nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--bench", nargs="+", choices=sorted(cases), default=list(cases))
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument(
        "--initial",
        action="store_true",
        help="First pass using overlapping output slices from the next four steps",
    )
    args = ap.parse_args()
    dest = args.out.resolve()
    dest.mkdir(parents=True)
    pts = {b: [] for b in args.bench}
    for path in args.front:
        with path.open() as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r["bench"] in pts:
                    pts[r["bench"]].append(
                        (
                            int(r["depth"]),
                            int(r["ands"]),
                            Path(r["file"]).expanduser().resolve(),
                        )
                    )
    with (
        open(dest / "manifest.tsv", "w", buffering=1) as mf,
        ThreadPoolExecutor(args.jobs) as pool,
        tempfile.TemporaryDirectory() as td,
    ):
        w = csv.writer(mf, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "sources"])
        for b in args.bench:
            L, indices = cases[b]
            rows = sorted(pts[b])
            if not rows:
                ap.error("missing bench " + b)
            if args.initial:
                sources = [p for d, a, p in rows if d >= L - 1][:8]
                selected = [row for row in rows if row[0] > L][:4]
            else:
                sources = [p for d, a, p in rows if L - 2 <= d <= L + 6]
                selected = rows
            if not sources:
                ap.error("missing source near target for " + b)
            g, banks = load_graph(sources)
            jobs = []
            seen = set()
            for d, a, p in selected:
                if not args.initial and (d < L or a > 1900 or d > L + 4 or d in seen):
                    continue
                seen.add(d)
                graph, outputs = load_graph([Path(p)])
                roots = [next(iter(v)) for v in outputs]
                critical = [j for j, o in enumerate(roots) if graph.depth(o) >= L - 1]
                groups = [range(len(roots)), critical, indices] + [
                    [i] for i in critical if i >= min(indices) - 2
                ]
                if args.initial:
                    low = min(indices)
                    groups = [
                        range(len(roots)),
                        range(low, len(roots)),
                        range(max(0, low - 2), len(roots)),
                        range(low, max(indices) + 1),
                    ]
                print(b, d, a, critical, flush=True)
                for idx, ids in enumerate(groups):
                    if not ids:
                        continue
                    f = Path(td) / f"{b}_{d}_{idx}.aig"
                    graph.write(f, [roots[j] for j in ids])
                    scripts = (
                        [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
                        if idx < 3
                        else [5, 7, 11, 12, 14, 15, 16, 17, 18]
                    )
                    if args.initial:
                        scripts = [4, 5, 6, 7, 10, 11, 12, 14]
                    for k in scripts:
                        jobs.append((f, k, ids))
            for out, (_, _, ids) in zip(
                pool.map(probe, [job[:2] for job in jobs]), jobs
            ):
                if not out.exists():
                    continue
                lits = expand(g, out)
                if len(ids) != len(lits):
                    raise ValueError("incorrect number of remapped bits")
                for j, u in zip(ids, lits):
                    if g.depth(u) <= L:
                        banks[j].setdefault(u, out.stem)
            for limit in range(L - (1 if args.initial else 2), L + 1):
                allowed = [
                    [(u, cone(g, u)) for u in opts if g.depth(u) <= limit]
                    for opts in banks
                ]
                if not all(allowed):
                    continue
                ar, dep, roots = choose(g, allowed, 30 if args.initial else 40)
                old = min([a for d, a, p in rows if d <= limit] or [10**9])
                print(b, limit, ar, old, flush=True)
                if ar >= old:
                    continue
                out = dest / f"{b}-{limit}.aig"
                if g.write(out, roots) != (ar, dep):
                    raise ValueError("output cost mismatch")
                w.writerow(
                    [
                        b,
                        f"sub/L{limit}" if args.initial else f"focus/L{limit}",
                        out,
                        dep,
                        ar,
                        ",".join(str(bank[u]) for bank, u in zip(banks, roots)),
                    ]
                )


if __name__ == "__main__":
    main()
