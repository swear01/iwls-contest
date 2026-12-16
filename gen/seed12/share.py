#!/usr/bin/env python3
"""Saturate AND cuts and share a new divisor between several sinks at once.

Provide one verified front TSV and optional older TSVs for logic donors. Each
requires bench, depth, ands, and file. Check emitted AIGs before registration.
"""

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.exchange import Exchange, read


class Share(Exchange):
    def saturate(self, inputs):
        """Add reassociated three-input ANDs and factored two-product ORs.

        New intermediates are syntactically hashed. Reuse any pre-existing
        function that has a matching pair of signed input classes.
        """
        product = {}
        for k, edges in enumerate(self.edges):
            for a, b, s in edges:
                product[(a, b)] = 2 * k + s
        requests = defaultdict(set)
        seen = set()

        def request(a, b, c, k, phase, inv=0):
            if a >> 1 == b >> 1 or min(a, b) < 2:
                return
            requests[min(a, b), max(a, b)].add((c, k, phase, inv))

        def visit(i):
            if i <= self.n or i in seen:
                return
            seen.add(i)
            u, v = self.g.nodes[i - self.n - 1]
            visit(u >> 1)
            visit(v >> 1)
            if not self.raw[i]:
                return
            k = self.labels[i] >> 1
            phase = self.labels[i] & 1
            complement = []
            for p, q in ((u, v), (v, u)):
                t = p >> 1
                edge = self.raw[t]
                if not edge:
                    continue
                x, y, _ = edge
                z = self.labels[q >> 1] ^ (q & 1)
                # The literal is from the physical source AND.
                if p & 1:
                    complement.append((x, y))
                else:
                    request(x, z, y, k, phase)
                    request(y, z, x, k, phase)
            if len(complement) == 2:
                left, right = complement
                for common in set(left).intersection(right):
                    # ~(x & a) & ~(x & b) = ~(x & ~(~a & ~b)).
                    a = left[0] ^ left[1] ^ common
                    b = right[0] ^ right[1] ^ common
                    request(a ^ 1, b ^ 1, common, k, phase ^ 1, 1)

        for path in inputs:
            for v in self.physical[path]:
                visit(v >> 1)
        self.original = len(self.edges)
        for pair, uses in requests.items():
            z = product.get(pair)
            if z is None:
                if len(uses) < 2 and not any(u[-1] for u in uses):
                    continue
                z = 2 * len(self.edges)
                edge = (*pair, 0)
                self.edges.append([edge])
                self.fallback.append(edge)
            for other, k, s, inv in sorted(uses):
                a, b = sorted((other, z ^ inv))
                if a >> 1 == b >> 1 or k in (a >> 1, b >> 1):
                    continue
                edge = (a, b, s)
                if edge not in self.edges[k]:
                    self.edges[k].append(edge)

    def cluster(self, chosen, slack):
        """Pay for a dormant common signal once, then count exact released ANDs."""
        order, level, refs = self.analyse(chosen)
        if slack:
            top = max(level[v >> 1] for v in self.roots)
            # A reverse deadline traversal includes both primary and internal outputs.
            need = [top] * len(chosen)
            for k in reversed(order):
                a, b, _ = chosen[k]
                for child in (a >> 1, b >> 1):
                    need[child] = min(need[child], need[k] - 1)
            level = need
        for i in range(self.n + 1):
            level[i] = 0
            refs[i] += 1
        offers = defaultdict(list)
        for k in order:
            if len(self.edges[k]) < 2:
                continue
            for e in self.edges[k]:
                if e == chosen[k]:
                    continue
                a, b, _ = e
                i, j = a >> 1, b >> 1
                if refs[i]:
                    i, j = j, i
                if refs[i] or not refs[j] or level[j] >= level[k]:
                    continue
                offers[i].append((k, e, j))

        def drop(i):
            refs[i] -= 1
            if refs[i] or i <= self.n:
                return 0
            x, y, _ = chosen[i]
            return 1 + drop(x >> 1) + drop(y >> 1)

        def add(i):
            refs[i] += 1
            if refs[i] > 1 or i <= self.n:
                return
            x, y, _ = chosen[i]
            add(x >> 1)
            add(y >> 1)

        groups = moves = created = gain = 0
        for pivot in sorted(offers, key=lambda t: -len(offers[t])):
            if refs[pivot] or len(offers[pivot]) < 2:
                continue
            best = None
            for e in self.edges[pivot]:
                a, b, _ = e
                i, j = a >> 1, b >> 1
                if refs[i] and refs[j]:
                    d = 1 + max(level[i], level[j])
                    if best is None or d < best[0]:
                        best = d, e
            if best is None:
                continue
            depth, edge = best
            # Multiple uses may select the same root. Keep one viable offer per root.
            swaps = {}
            for k, e, j in offers[pivot]:
                if refs[k] and refs[j] and max(depth, level[j]) < level[k]:
                    swaps.setdefault(k, (e, j))
            if len(swaps) < 2:
                continue
            # Pin roots until all new edges are present. This also handles
            # a consumer which itself belongs to the modified group.
            chosen[pivot] = edge
            level[pivot] = depth
            for k, (_, j) in swaps.items():
                add(k)
                add(j)
                add(pivot)
            released = 0
            for k in swaps:
                x, y, _ = chosen[k]
                released += drop(x >> 1) + drop(y >> 1)
            if released > 1:
                for k, (e, _) in swaps.items():
                    chosen[k] = e
                groups += 1
                moves += len(swaps)
                created += int(pivot >= self.original)
                gain += released - 1
            else:
                for k in swaps:
                    x, y, _ = chosen[k]
                    add(x >> 1)
                    add(y >> 1)
                for _, j in swaps.values():
                    drop(j)
                    drop(pivot)
            for k in swaps:
                drop(k)
        return groups, moves, created, gain


def generate(b, base, extra, args, graph_class=Share):
    sources = []
    total = 0
    for _, a, path in sorted(base) + extra:
        if path in sources or a > args.area or a + total > args.nodes:
            continue
        sources.append(path)
        total += a
    if not sources:
        return
    graph = graph_class(sources)
    graph.saturate(
        []
        if args.method == "control"
        else [p for _, _, p in base if p in graph.physical]
    )
    joint = args.method == "joint"
    seen = set()
    for d, _, p in sorted(base):
        if p not in graph.physical:
            continue
        start = graph.initial(p)
        for mode in args.modes:
            driver = start.copy()
            stats = graph.cluster(driver, mode == "area") if joint else (0, 0, 0, 0)
            count = graph.sweep(
                driver, "slack" if mode == "area" else "fast", args.cut, False
            )
            last = graph.cluster(driver, True) if joint else (0, 0, 0, 0)
            count += graph.sweep(driver, "slack", args.cut, True)
            groups, moves, created, gain = [x + y for x, y in zip(stats, last)]
            if joint and not count and not groups:
                continue
            knob = ("" if joint else args.method) + mode + str(d)
            out = args.out / f"{b}_{knob}.aig"
            area, depth = graph.emit(driver, out)
            if (depth, area) in seen:
                out.unlink()
                continue
            seen.add((depth, area))
            prev = min((aa for dd, aa, _ in base if dd <= depth), default=10**10)
            yield (
                b,
                "share/" + knob,
                out.absolute(),
                depth,
                area,
                prev,
                count + moves,
                len(sources),
                groups,
                created,
                gain,
                len(graph.edges) - graph.original,
            )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--bench", nargs="+")
    p.add_argument("--donors", nargs="+", type=Path, default=[])
    p.add_argument(
        "--nodes",
        type=int,
        default=80000,
        help="Sum of source AND counts before hashing, per benchmark",
    )
    p.add_argument(
        "--area", type=int, default=8500, help="Maximum AND count per source circuit"
    )
    p.add_argument(
        "--cut",
        type=int,
        default=36,
        help="Inactive node budget for each single-root recovery step",
    )
    p.add_argument(
        "--modes",
        nargs="+",
        choices=["area", "depth"],
        default=["area", "depth"],
        help="First pass optimises area under slack or shortens critical paths",
    )
    p.add_argument(
        "--method",
        choices=["control", "cuts", "joint"],
        default="joint",
        help="Use single-root recovery alone, add new cuts, or also apply simultaneous sharing",
    )
    args = p.parse_args()
    sources = read([args.front])
    extras = read(args.donors)
    if min(args.area, args.cut, args.nodes) < 1:
        p.error("size limits must be positive")
    benches = args.bench or sorted(sources)
    for b in benches:
        levels = [d for d, _, _ in sources[b]]
        if not levels or len(set(levels)) != len(levels):
            p.error(f"{b} requires a verified front with one circuit per depth")
    if len(set(args.modes)) != len(args.modes) or len(set(benches)) != len(benches):
        p.error("duplicate benchmark or mode")
    args.out.mkdir(parents=True)
    with (args.out / "trials.tsv").open("w", buffering=1) as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(
            [
                "bench",
                "knob",
                "file",
                "depth",
                "ands",
                "before",
                "moves",
                "pool",
                "groups",
                "created",
                "gain",
                "added",
            ]
        )
        for b in benches:
            rows = list(generate(b, sources[b], extras[b], args))
            w.writerows(rows)
            print(b, len(rows), sum(r[4] < r[5] for r in rows), flush=True)


if __name__ == "__main__":
    main()
