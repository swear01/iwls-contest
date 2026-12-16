#!/usr/bin/env python3
"""Pick a minimum-area shared, acyclic AIG over a restricted set of exact classes."""

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

from ortools.sat.python import cp_model

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seed11.exchange import read
from seed12.share import Share


def solve(graph, seed, depth, size, radius, seconds):
    # Distance counts the number of consecutive off-seed classes that have
    # to be activated. Leaves of the existing circuit have zero distance.
    driver = graph.initial(seed)
    live, arrivals, _ = graph.analyse(driver)
    active = set(live)
    pool = set(live)
    fringe = pool.copy()
    for _ in range(radius):
        fringe = {
            x // 2
            for v in fringe
            for edge in graph.edges[v]
            for x in edge[:2]
            if x // 2 > graph.n
        } - pool
        pool.update(fringe)
    # Compute a lower bound and prune edges violating any path to an output.
    bound = {i: 0 for i in range(graph.n + 1)}
    options = {
        v: [
            e
            for e in graph.edges[v]
            if all(x // 2 in pool or x // 2 <= graph.n for x in e[:2])
        ]
        for v in pool
    }
    changed = True
    while changed:
        changed = False
        for i, es in options.items():
            for a, b, _ in es:
                d = 1 + max(bound.get(a // 2, depth + 1), bound.get(b // 2, depth + 1))
                if d < bound.get(i, depth + 1):
                    bound[i] = d
                    changed = True
    roots = {lit // 2 for lit in graph.roots if lit // 2 > graph.n}
    limits = {}

    def visit(i, cap):
        if i <= graph.n or limits.get(i, -1) >= cap or bound.get(i, depth + 1) > cap:
            return
        limits[i] = cap
        for a, b, _ in options[i]:
            if max(bound.get(a // 2, depth + 1), bound.get(b // 2, depth + 1)) < cap:
                visit(a // 2, cap - 1)
                visit(b // 2, cap - 1)

    for r in roots:
        visit(r, depth)
    if not roots.issubset(limits):
        return
    m = cp_model.CpModel()
    chosen = {i: m.new_bool_var("") for i in limits}
    level = {i: m.new_int_var(bound[i], hi, "") for i, hi in limits.items()}
    uses = defaultdict(list)
    edges = {}
    for i, hi in limits.items():
        local = []
        for edge in options[i]:
            a, b, _ = edge
            if max(bound.get(a // 2, depth + 1), bound.get(b // 2, depth + 1)) >= hi:
                continue
            var = m.new_bool_var("")
            local.append(var)
            edges[i, edge] = var
            for child in (a // 2, b // 2):
                if child <= graph.n:
                    continue
                m.add_implication(var, chosen[child])
                m.add(level[i] > level[child]).only_enforce_if(var)
                uses[child].append(var)
            m.add_hint(var, int(i in active and edge == driver[i]))
        m.add(sum(local) == chosen[i])
        m.add_hint(chosen[i], int(i in active))
        if i in active and bound[i] <= arrivals[i] <= hi:
            m.add_hint(level[i], arrivals[i])
    for i in limits:
        if i in roots:
            m.add(chosen[i] == 1)
        else:
            m.add_bool_or([~chosen[i], *uses[i]])
    area = sum(chosen.values())
    m.add(area <= size - 1)
    m.minimize(area)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.random_seed = 1
    status = solver.solve(m)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return
    for (i, e), v in edges.items():
        if solver.value(v):
            driver[i] = e
    return driver, solver.status_name(status)


def optimize(b, base, donors, args, graph_class=Share):
    paths = []
    total = 0
    for _, a, p in sorted(base) + donors:
        if a > args.limit * 2 or total + a > args.nodes or p in paths:
            continue
        paths.append(p)
        total += a
    if not paths:
        return
    g = graph_class(paths)
    g.saturate([p for _, _, p in base if p in paths])
    for d, a, p in base:
        if p not in paths or a > args.limit:
            continue
        result = solve(g, p, d, a, args.radius, args.seconds)
        if result is None:
            continue
        driver, status = result
        out = args.out / f"{b}-{d}.aig"
        area, depth = g.emit(driver, out)
        if depth > d or area >= a:
            raise ValueError((b, d, a, depth, area))
        yield b, f"extract/d{d}r{args.radius}", out, depth, area, status


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("--donors", type=Path, nargs="+", default=[])
    p.add_argument("--bench", nargs="+")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--seconds", type=float, default=0.5)
    p.add_argument("--radius", type=int, default=2)
    p.add_argument("--nodes", type=int, default=22000)
    p.add_argument("--limit", type=int, default=500)
    args = p.parse_args()
    args.out = args.out.resolve()
    args.out.mkdir(parents=True)
    inputs, donors = read([args.front]), read(args.donors)
    with open(args.out / "manifest.tsv", "w", buffering=1) as fp:
        writer = csv.writer(fp, delimiter="\t", lineterminator="\n")
        writer.writerow(["bench", "knob", "file", "depth", "ands", "status"])
        for b in args.bench or sorted(inputs):
            rows = list(optimize(b, inputs[b], donors[b], args))
            writer.writerows(rows)
            print(b, len(rows), flush=True)
