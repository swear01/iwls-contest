#!/usr/bin/env python3
"""Resynthesise shared nodes using full truth classes for up to 16 inputs.

Unlike output-level mixing, this collects alternative AND pairs for each
internal function, allowing a choice inside a cone. All inputs must already
be verified. Verify the exported candidates again before using them.
"""

import argparse
import csv
from collections import Counter
from pathlib import Path

from aiglib import AIG
from cone_portfolio import choose, cone, load_graph
from remap_outputs import read_inputs


def classes(g, outputs):
    n = g.n
    if n > 16:
        raise ValueError("full truth classes require at most 16 inputs")
    mask = (1 << (1 << n)) - 1
    vals = g.simulate([2 * i for i in range(n + 1 + len(g.nodes))])
    ids = {}
    links = []
    for t in vals:
        phase = t & 1
        key = (mask ^ t) if phase else t
        q = ids.setdefault(key, len(ids))
        links.append(2 * q + phase)

    def label(lit):
        return links[lit >> 1] ^ (lit & 1)

    targets = []
    for bank in outputs:
        same = {label(lit) for lit in bank}
        if len(same) != 1:
            raise ValueError("source functions disagree")
        targets.append(same.pop())
    edges = set()
    for j, (a, b) in enumerate(g.nodes, n + 1):
        dst = links[j]
        if dst >> 1 <= n:
            continue
        u, v = sorted([label(a), label(b)])
        if dst >> 1 in (u >> 1, v >> 1):
            continue
        edges.add((dst, u, v))
    return targets, sorted(edges), len(ids)


def build(g, targets, edges, nc):
    # Each class can keep a fast, shared and small realisation.
    out = AIG(g.n)
    opts = [set() for i in range(nc)]
    for i in range(g.n + 1):
        opts[i].add(i * 2)

    refs = Counter(k >> 1 for _, a, b in edges for k in [a, b])
    impl = [None] * nc
    for i in range(g.n + 1):
        impl[i] = i * 2
    area = [0.0] * (g.n + 1)
    for weight in (1.0, 0.5, 0.0):
        impl[g.n + 1 :] = [None] * (nc - g.n - 1)
        cost = [None] * nc
        # A class may be expressed using a deeper, equivalent cone.
        # Relax only realised fanins, so the exported AIG stays acyclic.
        for _ in range(60):
            changes = False
            for dst, a, b in edges:
                q = dst >> 1
                i = a >> 1
                j = b >> 1
                if impl[i] is None or impl[j] is None:
                    continue
                u = impl[i] ^ (a & 1)
                v = impl[j] ^ (b & 1)
                d = max(out.depth(u), out.depth(v)) + 1
                ar = 1 + area[u >> 1] / max(1, refs[i]) + area[v >> 1] / max(1, refs[j])
                rank = (weight * d + (1 - weight) * ar, d, ar)
                if cost[q] is not None and rank >= cost[q]:
                    continue
                lit = out.AND(u, v) ^ (dst & 1)
                if lit >> 1 == len(area):
                    area.append(ar)
                impl[q] = lit
                cost[q] = rank
                changes = True
            if not changes:
                break
        for t in targets:
            if impl[t >> 1] is None:
                raise ValueError("unresolved output")
            opts[t >> 1].add(impl[t >> 1])
    return out, [[lit ^ (t & 1) for lit in opts[t >> 1]] for t in targets]


def one(b, rows, limits, path):
    rows = sorted(rows)
    chosen = []
    nodes = 0
    for d, a, f in sorted(rows, key=lambda x: x[1]):
        if nodes + a > 100000:
            continue
        chosen.append(Path(f))
        nodes += a
    if len(chosen) < 2:
        return []
    g, banks = load_graph(chosen)
    targets, e, n = classes(g, banks)
    out, roots = build(g, targets, e, n)
    opts = [[(v, cone(out, v)) for v in row] for row in roots]
    best = 10**10
    result = []
    for cap in sorted(set(limits)):
        best = min(best, min([a for d, a, f in rows if d <= cap] or [10**10]))
        allowed = [[(u, m) for u, m in row if out.depth(u) <= cap] for row in opts]
        if not all(allowed):
            continue
        a, d, chosen_roots = choose(out, allowed, 10)
        if a >= best:
            continue
        f = (path / f"{b}_{cap}.aig").resolve()
        if out.write(f, chosen_roots) != (a, d):
            raise ValueError("inconsistent area or depth")
        best = a
        result.append((b, "choices/L" + str(cap), f, d, a))
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--targets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--bench", nargs="+")
    args = ap.parse_args()
    rows, caps = read_inputs(args.front, args.targets)
    args.out.mkdir(parents=True)
    with (args.out / "manifest.tsv").open("w") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for b in args.bench or sorted(rows):
            if not rows[b] or not caps[b]:
                ap.error("missing front or targets for " + b)
            w.writerows(one(b, rows[b], caps[b], args.out))


if __name__ == "__main__":
    main()
