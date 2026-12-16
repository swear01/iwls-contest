#!/usr/bin/env python3
"""Optimise a verified front by exchanging internal implementations across AIGs.

Each TSV supplies bench, depth, ands and file. Optional older snapshots supply
donor logic only. The resulting trials need independent equivalence checks.
"""

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aiglib import AIG
from cone_portfolio import expand
from seed10.splice import truth_index


class Exchange:
    """One class per exact Boolean function up to complement, one live driver per class."""

    def __init__(self, paths):
        with paths[0].open("rb") as stream:
            self.n = int(stream.readline().split()[2])
        g = AIG(self.n)
        self.g = g
        self.physical = {p: expand(g, p) for p in paths}
        labels, groups = truth_index(g)
        self.labels = labels

        def tag(v):
            return labels[v >> 1] ^ (v & 1)

        roots = {tuple(map(tag, r)) for r in self.physical.values()}
        if len(roots) != 1:
            raise ValueError("Donors have incompatible outputs")
        self.roots = roots.pop()
        self.edges = [[] for _ in groups]
        self.raw = [None] * len(g.level)
        for i, (a, b) in enumerate(g.nodes, g.n + 1):
            u, v = sorted((tag(a), tag(b)))
            k = labels[i] >> 1
            if k <= g.n or k in (u >> 1, v >> 1):
                continue
            edge = (u, v, labels[i] & 1)
            self.raw[i] = edge
            if edge not in self.edges[k]:
                self.edges[k].append(edge)
        # Each first witness uses only earlier classes, giving a complete
        # acyclic fallback when adding previously inactive subgraphs.
        self.fallback = [es[0] if es else None for es in self.edges]

    def initial(self, p):
        """Use the earliest local implementation for repeated equivalent signals."""
        chosen = self.fallback.copy()
        seen = set()

        def visit(i):
            if i <= self.n or i in seen:
                return
            seen.add(i)
            a, b = self.g.nodes[i - self.n - 1]
            visit(a >> 1)
            visit(b >> 1)
            k = self.labels[i] >> 1
            if self.raw[i] and k not in active:
                chosen[k] = self.raw[i]
                active.add(k)

        active = set()
        for v in self.physical[p]:
            visit(v >> 1)
        return chosen

    def analyse(self, chosen):
        order = []
        arrivals = [0] * len(chosen)
        refs = [0] * len(chosen)

        def visit(k):
            refs[k] += 1
            if k <= self.n:
                return
            if refs[k] > 1:
                if not arrivals[k]:
                    raise ValueError("Cyclic live implementation")
                return
            x, y, _ = chosen[k]
            i, j = x >> 1, y >> 1
            visit(i)
            visit(j)
            arrivals[k] = 1 + max(arrivals[i], arrivals[j])
            order.append(k)

        for v in self.roots:
            visit(v >> 1)
        return order, arrivals, refs

    def sweep(self, chosen, policy, limit, forward):
        """Price complete replacements after removing the current exclusive cone.

        Active cut signals carry strictly decreasing level bounds, excluding
        feedback. Dormant classes may use a different seed at each level.
        """
        order, level, refs = self.analyse(chosen)
        critical = max(level[v >> 1] for v in self.roots)
        need = [critical] * len(chosen)
        for k in reversed(order):
            x, y, _ = chosen[k]
            for i in (x >> 1, y >> 1):
                need[i] = min(need[i], need[k] - 1)
        if policy == "slack":
            level = need

        def drop(i):
            refs[i] -= 1
            if refs[i] or i <= self.n:
                return 0
            a, b, _ = chosen[i]
            return 1 + drop(a >> 1) + drop(b >> 1)

        def add(i):
            refs[i] += 1
            if refs[i] > 1 or i <= self.n:
                return
            a, b, _ = chosen[i]
            add(a >> 1)
            add(b >> 1)

        def trial(edge, bound, budget):
            updates = {}

            def walk(i):
                if i <= self.n:
                    return 0
                if refs[i]:
                    return level[i]
                if i in updates:
                    return updates[i]
                if len(updates) >= budget:
                    raise OverflowError
                # Original fallback edges descend by class ID. Only live
                # boundaries can close a cycle, rejected by the level test.
                a, b, _ = self.fallback[i]
                x = walk(a >> 1)
                if x >= bound:
                    raise OverflowError
                y = walk(b >> 1)
                updates[i] = 1 + max(x, y)
                if len(updates) > budget:
                    raise OverflowError
                return updates[i]

            a, b, _ = edge
            return 1 + max(walk(a >> 1), walk(b >> 1)), updates

        changes = 0
        traversal = order if forward else reversed(order)
        for k in traversal:
            if not refs[k] or len(self.edges[k]) < 2:
                continue
            old = chosen[k]
            a, b, _ = old
            removed = drop(a >> 1) + drop(b >> 1)
            cap = level[k]
            olddepth = 1 + max(level[a >> 1], level[b >> 1])
            rush = policy == "fast" and need[k] == cap
            score = (int(rush and olddepth >= cap), removed, olddepth)
            best = None
            for edge in self.edges[k]:
                if edge == old:
                    continue
                budget = min(limit, removed + (8 if rush else 0))
                try:
                    d, updates = trial(edge, cap, budget)
                except OverflowError:
                    continue
                if d > cap:
                    continue
                cost = (int(rush and d >= cap), len(updates), d)
                if cost < score:
                    best = (edge, updates, d)
                    score = cost
            if best is not None:
                edge, updates, d = best
                for i, lev in updates.items():
                    chosen[i] = self.fallback[i]
                    level[i] = lev
                chosen[k] = edge
                level[k] = d
                changes += 1
            else:
                level[k] = olddepth
            a, b, _ = chosen[k]
            add(a >> 1)
            add(b >> 1)
        return changes

    def emit(self, chosen, path):
        g = AIG(self.n)
        wires = [0] * len(chosen)
        for i in range(1, g.n + 1):
            wires[i] = 2 * i

        def lit(v):
            return wires[v >> 1] ^ (v & 1)

        order, _, _ = self.analyse(chosen)
        for k in order:
            x, y, phase = chosen[k]
            wires[k] = g.AND(lit(x), lit(y)) ^ phase
        return g.write(path, [lit(v) for v in self.roots])


def generate(b, base, extra, args):
    paths = []
    total = 0
    for _, a, p in sorted(base) + extra:
        if p in paths or a > args.area or a + total > args.nodes:
            continue
        paths.append(p)
        total += a
    if not paths:
        return
    graph = Exchange(paths)
    found = set()
    for d, _, p in sorted(base):
        if p not in graph.physical:
            continue
        start = graph.initial(p)
        for policy in args.modes:
            selected = start.copy()
            changes = graph.sweep(selected, policy, args.cut, False)
            changes += graph.sweep(
                selected, "tight" if policy != "slack" else "slack", args.cut, True
            )
            if not changes:
                continue
            knob = f"{policy}{d}"
            out = args.out / f"{b}_{knob}.aig"
            a, lev = graph.emit(selected, out)
            if (lev, a) in found:
                out.unlink()
                continue
            found.add((lev, a))
            prev = min((aa for dd, aa, _ in base if dd <= lev), default=10**10)
            yield (
                b,
                "exchange/" + knob,
                out.resolve(),
                lev,
                a,
                prev,
                changes,
                len(paths),
            )


def read(paths):
    rows = defaultdict(list)
    for p in paths:
        with p.open() as f:
            for r in csv.DictReader(f, delimiter="\t"):
                rows[r["bench"]].append(
                    (
                        int(r["depth"]),
                        int(r["ands"]),
                        Path(r["file"]).expanduser().absolute(),
                    )
                )
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("--donors", nargs="+", type=Path, default=[])
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--bench", nargs="+")
    p.add_argument(
        "--area", type=int, default=8500, help="Maximum AND count per source circuit"
    )
    p.add_argument(
        "--nodes",
        type=int,
        default=90000,
        help="Per-benchmark sum of source AND counts before sharing",
    )
    p.add_argument(
        "--cut",
        type=int,
        default=50,
        help="Maximum number of inactive classes added per substitution",
    )
    p.add_argument(
        "--modes",
        nargs="+",
        choices=["tight", "slack", "fast"],
        default=["slack", "fast"],
        help="Use required levels (slack), critical path shortening (fast), or actual levels (tight)",
    )
    args = p.parse_args()
    if min(args.area, args.nodes, args.cut) < 1:
        p.error("all size limits must be positive")
    sources = read([args.front])
    extra = read(args.donors)
    benches = args.bench or sorted(sources)
    for b in benches:
        levels = [d for d, _, _ in sources[b]]
        if not levels or len(levels) != len(set(levels)):
            p.error(f"Expected a verified front with one circuit per depth for {b}")
    args.out.mkdir(parents=True)
    with (args.out / "trials.tsv").open("w", buffering=1) as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(
            ["bench", "knob", "file", "depth", "ands", "before", "moves", "pool"]
        )
        for b in benches:
            rows = list(generate(b, sources[b], extra[b], args))
            w.writerows(rows)
            print(b, len(rows), sum(r[4] < r[5] for r in rows), flush=True)


if __name__ == "__main__":
    main()
