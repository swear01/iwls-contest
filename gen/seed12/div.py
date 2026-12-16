#!/usr/bin/env python3
"""Pruned unsigned division with selectively toggled remainder bits.

Run python gen/seed12/div.py 8 Glide/a5 out.aig. Glide shares borrow
products with the toggle mask. Fork tests both last-bit possibilities
in parallel. Triple uses a separate three-times-divisor threshold.
The digit counts tie-breaking passes after initial area pruning, using full truth
tables to substitute gates on their observable input assignments.
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


class Divider(AIG):
    def all(self, *vs):
        p = list(dict.fromkeys(v for v in vs if v != 1))
        while len(p) > 1:
            p.sort(key=self.depth)
            p.append(self.AND(p.pop(0), p.pop(0)))
        return p[0] if p else 1

    def any(self, *vs):
        return self.all(*(v ^ 1 for v in vs)) ^ 1

    def divide(self, n, mode):
        family, flags = mode.split("/")
        A, B = self.inputs[:n], self.inputs[n:]
        both, either = self.all, self.any
        Q = [0] * n
        high = [both(*(x ^ 1 for x in B[i:])) for i in range(n + 1)]
        # First two quotient digits and their remainder.
        a, b = A[-2:]
        e, f = B[:2]
        Q[-1] = both(high[1], either(b, e ^ 1))
        Q[-2] = both(high[2], either(a, e ^ 1), either(b, f ^ 1))
        r = [both(a, high[1] ^ 1, both(e, Q[-2]) ^ 1), both(b, Q[-1] ^ 1, Q[-2] ^ 1)]

        def lt(lhs, rhs):
            terms = []
            for i, (u, v) in enumerate(zip(lhs, rhs)):
                terms.append(
                    both(
                        u ^ 1,
                        v,
                        *(either(x ^ 1, y) for x, y in zip(lhs[i + 1 :], rhs[i + 1 :])),
                    )
                )
            return either(*terms)

        for w in range(3, n + 1):
            t = [A[-w]] + r
            flips = []
            diff = []
            borrow = 0
            G, P = [], []
            for i, (u, v) in enumerate(zip(t, B)):
                G.append(both(u ^ 1, v))
                P.append(either(u ^ 1, v))
                # The trial subtraction shares both carry products with XOR.
                if family != "Glide" and w < n and i < w - 1:
                    delta = either(G[-1], P[-1] ^ 1)
                    diff.append(self.XOR(delta, borrow))
                if family == "Glide" and w != n and i < w - 1:
                    # A difference bit toggles u exactly when v and borrow differ.
                    # The same two gates also generate the outgoing borrow.
                    generate = both(v, borrow)
                    propagate = either(v, borrow)
                    flips.append(both(propagate, generate ^ 1))
                    borrow = either(generate, both(u ^ 1, propagate))
                    continue
                if i == w - 1:
                    break
                borrow = either(G[-1], both(P[-1], borrow))
            # Combine the last two low-column borrow terms before
            # the final quotient comparator consumes the long ripple.
            if w == n and "j" in flags:
                borrow = G[0]
                for i in range(1, w - 3):
                    borrow = either(G[i], both(P[i], borrow))
                merge = either(G[-2], both(P[-2], G[-3]))
                borrow = either(merge, both(both(P[-2], P[-3]), borrow))
            if "p" in flags:
                borrow = either(
                    *(both(g, *P[i + 1 : -1]) for i, g in enumerate(G[:-1]))
                )
            q = either(both(high[w], P[-1] ^ 1), both(high[w], G[-1] ^ 1, borrow ^ 1))
            if "b" in flags:
                q = both(high[w], G[-1] ^ 1, either(P[-1] ^ 1, borrow ^ 1))
            if "f" in flags and w == 3:
                u, v, z = A[-3:]
                ge2 = either(both(v, f ^ 1), both(either(v, f ^ 1), either(u, e ^ 1)))
                three = either(both(z ^ 1, u, v), both(z, v ^ 1))
                q = either(
                    both(high[2], both(e, f) ^ 1, either(u, e ^ 1), either(v, f ^ 1)),
                    both(high[2], e, f, three),
                    both(high[3], B[2], z, ge2),
                )
            Q[-w] = q
            if w == n - 1 and family == "Fork":
                left = lt([A[0]] + t, B) ^ 1
                right = lt([A[0]] + diff, B[:-1]) ^ 1
                Q[0] = self.MUX(q, right, left)
                break
            if w == n - 1 and family == "Triple":
                mul = [e]
                carry = 0
                for u, v in zip(B[1:], B):
                    par = self.XOR(u, v)
                    mul.append(self.XOR(par, carry))
                    carry = either(both(u, v), both(par, carry))
                left = lt([A[0]] + t, B) ^ 1
                right = both(carry ^ 1, lt([A[0]] + t, mul) ^ 1)
                Q[0] = either(both(q ^ 1, left), both(q, right))
                break
            # An accepted remainder is below the divisor and below half
            # the stage range. A zero divisor makes later remainders irrelevant.
            r = [self.MUX(q, d, u) for d, u in zip(diff, t)] + [both(q ^ 1, t[-1])]
            if family == "Glide" and w < n:
                r = [self.XOR(u, both(q, v)) for u, v in zip(t, flips)] + [
                    both(q ^ 1, t[-1])
                ]
        return Q


def rebuild(g, out, index=-1, new=()):
    h = type(g)(g.n)
    table = [2 * i for i in range(g.n + 1)] + [None] * len(g.nodes)

    def get(x):
        i = x >> 1
        if table[i] is None:
            if i == index:
                a, b, p = new
                table[i] = h.AND(get(a), get(b)) ^ p
            else:
                a, b = g.nodes[i - g.n - 1]
                table[i] = h.AND(get(a), get(b))
        return table[i] ^ (x & 1)

    return h, [get(v) for v in out]


def opt(g, out, seed=0, limit=200):
    """Find single-gate replacements on each internal signal's exact care set.

    Flip the signal, propagate the change through its fanout, then mask off
    all assignments that left the output vector unchanged. Never use
    descendants as replacements. Recompute care after every change.
    """
    from random import Random

    rng = Random(seed)
    g, out = rebuild(g, out)
    mask = (1 << (1 << g.n)) - 1
    i = g.n + len(g.nodes)
    while i > g.n and limit:
        vals = g.simulate(range(2 * (g.n + 1 + len(g.nodes))))
        links = Counter(v >> 1 for pair in g.nodes for v in pair)
        links.update(v >> 1 for v in out)
        for j in range(i, g.n, -1):
            lit = 2 * j
            changed = vals.copy()
            changed[lit], changed[lit + 1] = changed[lit + 1], changed[lit]
            bad = {j}
            for k, (a, b) in enumerate(g.nodes[j - g.n :], j + 1):
                if a >> 1 in bad or b >> 1 in bad:
                    bad.add(k)
                    changed[2 * k] = changed[a] & changed[b]
                    changed[2 * k + 1] = mask ^ changed[2 * k]
            care = 0
            for v in out:
                care |= vals[v] ^ changed[v]
            pos = vals[lit] & care
            neg = care ^ pos
            if not pos or not neg:
                g, out = rebuild(g, out, j, (1, 1, int(not pos)))
                i = min(j - 1, g.n + len(g.nodes))
                limit -= 1
                break
            candidates = [[] for _ in range(2)]
            choices = []
            a, b = g.nodes[j - g.n - 1]
            binary = (
                seed > 0
                or links[a >> 1] == 1
                and a >> 1 > g.n
                or links[b >> 1] == 1
                and b >> 1 > g.n
            )
            # Filter with a small number of assignments before testing all bits.
            sample_pos = pos & -pos
            sample_neg = neg & -neg
            for x in range(2, len(vals)):
                if x >> 1 in bad:
                    continue
                v = vals[x]
                if v & sample_pos and v & pos == pos:
                    if not v & neg:
                        choices = [(x, 1, 0)]
                        break
                    if binary:
                        candidates[0].append(x)
                if v & sample_neg and v & neg == neg and binary:
                    candidates[1].append(x)
            if not choices and binary:
                for inv, subset in enumerate(candidates):
                    for l, x in enumerate(subset):
                        over = vals[x] & (pos if inv else neg)
                        for y in subset[:l]:
                            if not vals[y] & over:
                                choices.append((x, y, inv))
            if seed:
                rng.shuffle(choices)
            for sol in choices[:16]:
                if sol[2] == 0 and set(sol[:2]) == {a, b}:
                    continue
                h, r = rebuild(g, out, j, sol)
                if len(h.nodes) < len(g.nodes) or (
                    seed
                    and len(h.nodes) == len(g.nodes)
                    and h.depth(max(r, key=h.depth)) <= max(g.depth(u) for u in out)
                ):
                    g, out = h, r
                    i = min(j - 1, g.n + len(g.nodes))
                    limit -= 1
                    break
            else:
                continue
            break
        else:
            break
    return g, out


def build(width, mode):
    g = Divider(2 * width)
    out = g.divide(width, mode)
    if mode[-1].isdigit():
        for i in range(1 + int(mode[-1])):
            g, out = opt(g, out, seed=i)
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("width", type=int, choices=range(5, 9))
    p.add_argument(
        "mode",
        choices=[
            "Glide/a5",
            "Glide/j5",
            "Glide/a9",
            "Glide/a4",
            "Glide/b2",
            "Glide/b",
            "Fork/bpf",
            "Triple/bpf",
        ],
    )
    p.add_argument("output")
    args = p.parse_args()
    g, out = build(args.width, args.mode)
    print(g.write(args.output, out), [g.depth(v) for v in out])
