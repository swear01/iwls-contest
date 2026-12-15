#!/usr/bin/env python3
"""Splice equivalent internal cones into an existing verified AIG.

Input TSVs carry bench, depth, ands and file columns. The first TSV is the
baseline, others are optional donors. All circuits must have matching I/O
order. Verify every exported circuit independently before registration.
"""

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aiglib import AIG
from cone_portfolio import expand
from fpexp2_aig import _read_aiger


def truth_index(g):
    """Canonicalise each exact truth function up to complementation."""
    if g.n > 16:
        raise ValueError("Exact splicing is limited to 16 inputs")
    mask = (1 << (1 << g.n)) - 1
    count = len(g.level)
    values = g.simulate(range(0, 2 * count, 2))
    ids = {}
    labels = []
    donors = defaultdict(list)
    for i, t in enumerate(values):
        sign = t & 1
        key = t ^ mask if sign else t
        group = ids.setdefault(key, len(ids))
        labels.append(2 * group + sign)
        donors[group].append(i)
    return labels, donors


def order(g, roots):
    """Fanouts and required times for the current target circuit only."""
    refs = Counter(v >> 1 for v in roots)
    target = max(map(g.depth, roots))
    required = {v >> 1: target for v in roots}
    for i in range(max(refs), g.n, -1):
        if i not in refs:
            continue
        for x in g.nodes[i - g.n - 1]:
            j = x >> 1
            refs[j] += 1
            required[j] = min(required.get(j, 10**6), required[i] - 1)
    return sorted(i for i in refs if i > g.n), refs, required


def splice(g, roots, labels, donors, mode, limit):
    """Replace one gate at a time while preserving the target's live fanouts.

    At each step the references represent wires from the rebuilt prefix into
    the unprocessed suffix. Dropping two pins frees their exclusive ANDs.
    Trial insertion measures exactly how many nodes would become live again.
    """
    sequence, uses, required = order(g, roots)
    refs = Counter()
    live = defaultdict(set)
    mapped = {i: 2 * i for i in range(g.n + 1)}
    for i in mapped:
        live[labels[i] >> 1].add(i)

    def change(i, delta):
        if i <= g.n:
            return 0
        old = refs[i]
        refs[i] += delta
        if old and refs[i]:
            return 0
        bucket = live[labels[i] >> 1]
        if delta > 0:
            bucket.add(i)
        else:
            bucket.remove(i)
        a, b = g.nodes[i - g.n - 1]
        return (
            1
            + change(a >> 1, 1 if delta > 0 else -1)
            + change(b >> 1, 1 if delta > 0 else -1)
        )

    def combine(x, y, tag):
        out = g.AND(x, y)
        if out >> 1 == len(labels):
            labels.append(tag ^ (out & 1))
        if labels[out >> 1] ^ (out & 1) != tag:
            raise ValueError("inconsistent truth group")
        return out

    def wire(p):
        return mapped[p >> 1] ^ (p & 1)

    def graft(v, budget):
        # Graft a donor cone only down to the current active cut.
        cache = {}

        def rebuild(i):
            if i in cache:
                return cache[i]
            group = labels[i] >> 1
            if live[group]:
                k = min(live[group], key=lambda z: (g.level[z], z))
                return (k << 1) ^ (labels[i] & 1) ^ (labels[k] & 1)
            if i <= g.n or refs[i]:
                return 2 * i
            if len(cache) >= budget:
                raise OverflowError
            cache[i] = None
            a, b = g.nodes[i - g.n - 1]
            x = rebuild(a >> 1) ^ (a & 1)
            y = rebuild(b >> 1) ^ (b & 1)
            cache[i] = combine(x, y, labels[i])
            return cache[i]

        return rebuild(v)

    moves = 0
    for i in sequence:
        a, b = g.nodes[i - g.n - 1]
        x, y = wire(a), wire(b)
        orig = combine(x, y, labels[i])
        group = labels[i] >> 1
        # If a fresh AND has no alternatives, transfer the two existing
        # references to it without dropping and reinserting its fanin cones.
        if len(donors[group]) == 1 and not live[group] and orig >> 1 > g.n:
            refs[orig >> 1] = uses[i]
            live[group].add(orig >> 1)
            mapped[i] = orig
            continue
        change(x >> 1, -1)
        change(y >> 1, -1)
        best = orig
        if len(donors[group]) > 1 or live[group]:
            cap = g.level[i] if mode == "tight" else required[i] - (mode == "fast")

            def rank(lit, cap=cap):
                cost = change(lit >> 1, 1)
                change(lit >> 1, -1)
                return max(0, g.depth(lit) - cap), cost, g.depth(lit)

            value = rank(orig)
            for k in sorted(live[group]):
                alt = (k << 1) ^ ((labels[k] ^ labels[i]) & 1)
                r = rank(alt)
                if r < value:
                    best, value = alt, r
            if not live[group] and value[:2] != (0, 0):
                for v in donors[group]:
                    if v == i:
                        continue
                    try:
                        alt = graft(v, limit) ^ ((labels[v] ^ labels[i]) & 1)
                    except OverflowError:
                        continue
                    if alt == orig:
                        continue
                    r = rank(alt)
                    if r < value:
                        best, value = alt, r
        change(best >> 1, uses[i])
        mapped[i] = best
        moves += int(best != orig)
    return [wire(p) for p in roots], moves


def generate(b, base, extra, args):
    sources = []
    total = 0
    for d, a, path in sorted(base) + sorted(extra, key=lambda row: row[1]):
        if a > args.area or total + a > args.nodes or path in sources:
            continue
        sources.append(path)
        total += a
    if not sources:
        return
    n, _, _ = _read_aiger(sources[0].read_bytes())
    g = AIG(n)
    roots = {f: expand(g, f) for f in sources}
    labels, donors = truth_index(g)

    def signature(outs):
        return [labels[v >> 1] ^ (v & 1) for v in outs]

    if any(signature(o) != signature(roots[sources[0]]) for o in roots.values()):
        raise ValueError(f"{b}: input circuits disagree")
    memo = set()
    for d, a, f in sorted(base):
        if f not in roots:
            continue
        for mode in args.modes:
            trial, moves = splice(g, roots[f], labels, donors, mode, args.cut)
            if tuple(trial) in memo or not moves:
                continue
            memo.add(tuple(trial))
            knob = f"{mode}{d}"
            out = args.out / f"{b}_{knob}.aig"
            area, depth = g.write(out, trial)
            prev = min((na for nd, na, _ in base if nd <= depth), default=10**10)
            yield (b, "splice/" + knob, out.resolve(), depth, area, prev, moves)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("--donors", type=Path, nargs="+", default=[])
    p.add_argument("--bench", nargs="+")
    p.add_argument(
        "--area",
        type=int,
        default=4000,
        help="Skip individual AIGs above this AND count",
    )
    p.add_argument(
        "--nodes",
        type=int,
        default=48000,
        help="Per-benchmark input AND budget before structural sharing",
    )
    p.add_argument(
        "--cut", type=int, default=40, help="Maximum donor gates visited per graft"
    )
    p.add_argument(
        "--modes",
        nargs="+",
        choices=["tight", "slack", "fast"],
        default=["tight", "slack", "fast"],
        help="Use original node levels, output deadline slack, or target one level less",
    )
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()

    def read(paths):
        points = defaultdict(list)
        for path in paths:
            with path.open() as stream:
                for r in csv.DictReader(stream, delimiter="\t"):
                    points[r["bench"]].append(
                        (
                            int(r["depth"]),
                            int(r["ands"]),
                            Path(r["file"]).expanduser().resolve(),
                        )
                    )
        return points

    base = read([args.front])
    extra = read(args.donors)
    if min(args.area, args.nodes, args.cut) < 1:
        p.error("Area, nodes and cut limits must be positive")
    args.out.mkdir(parents=True)
    with (args.out / "trials.tsv").open("w", buffering=1) as stream:
        w = csv.writer(stream, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands", "before", "moves"])
        for b in args.bench or sorted(base):
            if not base[b]:
                p.error(f"Missing {b}")
            rows = list(generate(b, base[b], extra[b], args))
            w.writerows(rows)
            print(b, len(rows), sum(r[4] < r[5] for r in rows), flush=True)


if __name__ == "__main__":
    main()
