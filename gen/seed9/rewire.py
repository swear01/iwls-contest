#!/usr/bin/env python3
"""Stochastic resubstitution on the exact observability care set of an AIG node.

For small input spaces, flipping one node and re-simulating computes the
assignments on which its value can affect any output. Match gated alternatives
only on those assignments. Recompute this set after every accepted move.
"""

import argparse
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aiglib import AIG
from cone_portfolio import load_graph


def signals(g, roots):
    size = g.n + 1 + len(g.nodes)
    vals = g.simulate([2 * i for i in range(size)])
    mask = (1 << (1 << g.n)) - 1
    return [v for n in vals for v in (n, n ^ mask)]


def care_set(g, roots, sig, node):
    changed = {node}
    values = sig.copy()
    j = 2 * node
    values[j], values[j + 1] = values[j + 1], values[j]
    for i in range(node + 1, len(sig) // 2):
        a, b = g.nodes[i - g.n - 1]
        if a // 2 in changed or b // 2 in changed:
            changed.add(i)
            value = values[a] & values[b]
            values[2 * i] = value
            values[2 * i + 1] = sig[1] ^ value
    care = 0
    for y in roots:
        care |= values[y] ^ sig[y]
    return care, changed


def rebuild(g, roots, target, terms, phase):
    dest = AIG(g.n)
    mapped = {i: 2 * i for i in range(g.n + 1)}

    def copy(lit):
        i = lit >> 1
        if i not in mapped:
            if i == target:
                expr = copy(terms[0])
                for u in terms[1:]:
                    expr = dest.AND(expr, copy(u))
                mapped[i] = expr ^ phase
            else:
                a, b = g.nodes[i - g.n - 1]
                mapped[i] = dest.AND(copy(a), copy(b))
        return mapped[i] ^ (lit & 1)

    return dest, [copy(r) for r in roots]


def moves(g, sig, care, changed, node, rng):
    if not care:
        yield (0,), 0
        return
    bank = [i for i in range(2, len(sig)) if i // 2 not in changed]
    rng.shuffle(bank)
    for phase in (0, 1):
        goal = sig[2 * node + phase] & care
        if not goal:
            yield (0,), phase
            return
        usable = [i for i in bank if (sig[i] & goal) == goal]
        extra = care ^ goal
        for i in usable:
            if not sig[i] & extra:
                yield (i,), phase
        for k, i in enumerate(usable):
            left = extra & sig[i]
            if not left:
                continue
            for j in usable[:k]:
                if not left & sig[j] and (
                    phase or (min(i, j), max(i, j)) != g.nodes[node - g.n - 1]
                ):
                    yield (i, j), phase
        if len(usable) >= 3:
            for _ in range(min(12, len(usable))):
                i, j = rng.sample(usable, 2)
                left = extra & sig[i] & sig[j]
                if not left:
                    continue
                for u in usable:
                    if (
                        not left & sig[u]
                        and extra & sig[i] & sig[u]
                        and extra & sig[j] & sig[u]
                    ):
                        yield (i, j, u), phase
                        break


def cost(g, roots):
    return len(g.nodes), max(g.depth(r) for r in roots)


def search(path, cap, steps, seed):
    graph, cols = load_graph([path])
    if graph.n > 12:
        raise ValueError("only for circuits of at most 12 inputs")
    outs = [next(iter(col)) for col in cols]
    reference = graph.simulate(outs)
    rng = random.Random(seed)
    best = (graph, outs)
    if cost(*best)[1] > cap:
        raise ValueError("seed exceeds requested cap")
    for _ in range(steps):
        sig = signals(graph, outs)
        nodes = list(range(graph.n + 1, len(sig) // 2))
        rng.shuffle(nodes)
        old = cost(graph, outs)
        accepted = False
        for node in nodes:
            care, changed = care_set(graph, outs, sig, node)
            for terms, phase in moves(graph, sig, care, changed, node, rng):
                g, roots = rebuild(graph, outs, node, terms, phase)
                a, d = cost(g, roots)
                if a > cost(*best)[0] + 2 or d > cap:
                    continue
                if a > old[0] and rng.random() > 0.06:
                    continue
                if a == old[0] and rng.random() > 0.2:
                    continue
                if g.nodes == graph.nodes and roots == outs:
                    continue
                graph, outs = g, roots
                if (a, d) < cost(*best):
                    best = g, roots
                accepted = True
                break
            if accepted:
                break
        if not accepted or rng.random() < 0.025:
            graph, outs = best
    g, roots = best
    if g.simulate(roots) != reference:
        raise ValueError("resubstitution changed function")
    return best


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--cap", type=int, required=True)
    p.add_argument("--steps", type=int, default=500)
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()
    graph, outs = search(args.source, args.cap, args.steps, args.seed)
    print(graph.write(args.out, outs))
