"""Simultaneous two-root AND resubstitution with exact output relations."""

import argparse
import random
import sys
from itertools import combinations, islice
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from structured_lib import G, instantiate, read_aiger


def indices(bits):
    while bits:
        t = bits & -bits
        yield t.bit_length() - 1
        bits -= t


class Search:
    def __init__(self, g, out, limit, rng):
        self.g = g
        self.out = out
        self.rng = rng
        self.limit = limit
        self.first = g.n + 1
        self.end = len(g.level)
        self.mask = (1 << (1 << g.n)) - 1
        self.signal = g.simulate(range(self.end * 2))
        self.fanin = [None] * self.first + list(g.nodes)
        self.cone = [0] * self.first
        self.extend()
        self.fanout = [1 << i for i in range(self.end)]
        self.req = [limit] * self.end
        self.refs = [0] * self.end
        for x in out:
            self.refs[x >> 1] += 1
        for i in reversed(range(self.first, self.end)):
            for x in self.fanin[i]:
                j = x >> 1
                self.fanout[j] |= self.fanout[i]
                self.req[j] = min(self.req[j], self.req[i] - 1)
                self.refs[j] += 1

    def extend(self):
        for j in range(len(self.cone), len(self.g.level)):
            a, b = self.g.nodes[j - self.first]
            self.cone.append(self.cone[a >> 1] | self.cone[b >> 1] | (1 << j))

    def pairs(self):
        # Reconverging branches at distances 1-2 from a common join.
        pairs = set()
        for i in range(self.first, self.end):
            a, b = self.fanin[i]

            def ancestors(x):
                j = x >> 1
                if j < self.first:
                    return []
                return [j] + [t >> 1 for t in self.fanin[j] if t >> 1 >= self.first]

            for u in ancestors(a):
                for v in ancestors(b):
                    if u != v:
                        pairs.add((min(u, v), max(u, v)))
            # Include adjacent roots with a shared input used elsewhere.
            for t in (a >> 1, b >> 1):
                if t >= self.first and self.refs[t] > 1:
                    pairs.add((t, i))
        pairs = sorted(pairs)
        self.rng.shuffle(pairs)
        return pairs

    def relation(self, u, v, dirty):
        good = []
        s = self.signal[:]
        for p in range(4):
            s[2 * u] = self.mask if p & 2 else 0
            s[2 * u + 1] = self.mask ^ s[2 * u]
            s[2 * v] = self.mask if p & 1 else 0
            s[2 * v + 1] = self.mask ^ s[2 * v]
            for j in dirty:
                a, b = self.fanin[j]
                s[2 * j] = s[a] & s[b]
                s[2 * j + 1] = s[2 * j] ^ self.mask
            ok = self.mask
            for t in self.out:
                ok &= ~(s[t] ^ self.signal[t])
            good.append(ok)
        return good

    def candidates(self, one, zero, divs, req):
        # Only factors covering all mandatory ones can form an AND.
        # Complementing the two requirements gives the NAND case.
        s = self.signal
        lev = self.g.level
        for c in [0, 1]:
            if not (one if not c else zero):
                yield (c, 1, 0), s[c]
        for phase, (must, avoid) in enumerate(((one, zero), (zero, one))):
            factors = []
            for j in divs:
                if lev[j] > req:
                    continue
                a = j * 2
                if must & ~s[a]:
                    if must & s[a]:
                        continue
                    a += 1
                if not phase and not (avoid & s[a]):
                    yield (a, 1, 0), s[a]
                if lev[j] < req:
                    factors.append(a)
                if not must:
                    if not phase and not (avoid & s[a + 1]):
                        yield (a + 1, 1, 0), s[a + 1]
                    if lev[j] < req:
                        factors.append(a + 1)
            for a, b in combinations(factors, 2):
                val = s[a] & s[b]
                if not (avoid & val):
                    yield (a, b, phase), val ^ (self.mask if phase else 0)

    def shared_costs(self, u, v, dirty, m, divs, fan):
        # Choose two outer factors, then solve exactly for the one shared
        # inner product t using the allowed PO-preserving states at t=0,1.
        req = min(self.req[u], self.req[v]) - 1
        if req < 1:
            return
        s = self.signal
        local = set()
        for i in (u, v):
            for t in self.fanin[i]:
                local.add(t >> 1)
                if t >> 1 >= self.first:
                    local.update(x >> 1 for x in self.fanin[t >> 1])

        def outer(root, need):
            opts = []
            for j in divs:
                if j not in local or self.g.level[j] >= self.req[root]:
                    continue
                for phase in (0, 1):
                    a = 2 * j + phase
                    if not (need & ~s[a]):
                        opts.append(a)
            return opts

        def valid(a, b):
            return ((m[0] & ~b | m[1] & b) & ~a) | ((m[2] & ~b | m[3] & b) & a)

        choices = []
        for p in (0, 1):
            xs = outer(u, self.mask ^ (m[2 * p] | m[2 * p + 1]))
            for q in (0, 1):
                ys = outer(v, self.mask ^ (m[q] | m[q + 2]))
                for a in xs:
                    for b in ys:
                        for inv in (0, 1):
                            choices.append((p, q, a, b, inv))
        self.rng.shuffle(choices)
        count = 0
        for p, q, a, b, inv in choices:
            m0 = valid(s[p], s[b ^ q] if inv else s[q])
            m1 = valid(s[a ^ p], s[q] if inv else s[b ^ q])
            if m0 | m1 != self.mask or m0 == self.mask or m1 == self.mask:
                continue
            count += 1
            if count > fan:
                break
            for (c, d, r), t in islice(
                self.candidates(self.mask ^ m0, self.mask ^ m1, divs, req), 3
            ):
                if ((t & s[a]) ^ s[p]) == s[2 * u]:
                    continue
                if (((t ^ s[inv]) & s[b]) ^ s[q]) == s[2 * v]:
                    continue
                tmp = self.g.AND(c, d) ^ r
                yield self.cost(u, v, dirty, (tmp, a, p), (tmp ^ inv, b, q))

    def cost(self, u, v, dirty, du, dv):
        g = self.g

        def make(d):
            a, b, p = d
            return g.AND(a, b) ^ p

        remap = {u: make(du), v: make(dv)}

        def lit(x):
            return remap.get(x >> 1, x & ~1) ^ (x & 1)

        for i in dirty:
            a, b = self.fanin[i]
            remap[i] = g.AND(lit(a), lit(b))
        out = tuple(lit(t) for t in self.out)
        self.extend()
        used = 0
        for x in out:
            used |= self.cone[x >> 1]
        return used.bit_count(), max(map(g.lev, out)), out

    def moves(self, budget, fan, shared, cascade):
        for u, v in self.pairs()[:budget]:
            blocked = self.fanout[u] | self.fanout[v]
            dirty = list(indices(blocked ^ (1 << u) ^ (1 << v)))
            m00, m01, m10, m11 = self.relation(u, v, dirty)
            # Nonrectangular state sets require a simultaneous check.
            coupled = (m00 & m11) ^ (m01 & m10)
            if not (coupled or shared):
                continue
            divs = [j for j in range(1, self.end) if not (blocked >> j) & 1]
            self.rng.shuffle(divs)
            if shared:
                yield from self.shared_costs(
                    u, v, dirty, (m00, m01, m10, m11), divs, fan
                )
            if not coupled:
                continue
            for left, right, m0, m1, m2, m3 in [
                (u, v, m00, m01, m10, m11),
                (v, u, m00, m10, m01, m11),
            ]:
                one = self.mask ^ (m0 | m1)
                zero = self.mask ^ (m2 | m3)
                us = self.candidates(one, zero, divs, self.req[left])
                for du, val in islice(us, fan):
                    if val == self.signal[2 * left]:
                        continue
                    ones = self.mask ^ ((m0 & ~val) | (m2 & val))
                    zeros = self.mask ^ ((m1 & ~val) | (m3 & val))
                    vs = self.candidates(ones, zeros, divs, self.req[right])
                    for dv, w in islice(vs, 4):
                        if w == self.signal[2 * right]:
                            continue
                        yield self.cost(left, right, dirty, du, dv)
                    if cascade:
                        # The newly synthesized first root can itself become
                        # a divisor of the second, so V = U | (X & Y) up to
                        # independent input and output phases.
                        a, b, p = du
                        t = self.g.AND(a, b) ^ p
                        req = self.req[right] - 1
                        if self.g.lev(t) > req:
                            continue
                        for phase, (on, off) in enumerate(
                            ((ones, zeros), (zeros, ones))
                        ):
                            for inv in (0, 1):
                                term = val ^ self.signal[inv]
                                if term & off:
                                    continue
                                residual = on & ~term
                                ds = self.candidates(residual, off, divs, req)
                                for (c, d, q), f in islice(ds, 4):
                                    if ((term | f) ^ self.signal[phase]) == self.signal[
                                        2 * right
                                    ]:
                                        continue
                                    y = self.g.AND(c, d) ^ q
                                    dv = (t ^ inv ^ 1, y ^ 1, phase ^ 1)
                                    yield self.cost(left, right, dirty, du, dv)

    def search(self, budget, fan, neutral, shared, cascade):
        size = self.end - self.first
        best = None
        seen = {tuple(self.out)}
        for area, depth, out in self.moves(budget, fan, shared, cascade):
            if out in seen:
                continue
            seen.add(out)
            if depth > self.limit or area > size or (area == size and not neutral):
                continue
            score = (area, depth, self.rng.random())
            if best is None or score < best[0]:
                best = (score, out)
            if area <= size - 2:
                return out
        return best[1] if best else None


def trim(g, outputs):
    new = G(g.n)
    wires = [0] + new.inputs

    def lit(t):
        return wires[t >> 1] ^ (t & 1)

    used = set()
    stack = [t >> 1 for t in outputs]
    while stack:
        i = stack.pop()
        if i > g.n and i not in used:
            used.add(i)
            stack.extend(t >> 1 for t in g.nodes[i - g.n - 1])
    for i, (a, b) in enumerate(g.nodes, g.n + 1):
        wires.append(new.AND(lit(a), lit(b)) if i in used else 0)
    return new, [lit(t) for t in outputs]


def improve(
    source,
    dest,
    steps=5,
    budget=128,
    fan=5,
    seed=0,
    limit=None,
    shared=False,
    cascade=False,
):
    parsed = read_aiger(source)
    if not 1 <= parsed[0] <= 16:
        raise ValueError("expected 1 to 16 inputs")
    g = G(parsed[0])
    g, out = trim(g, instantiate(g, parsed, g.inputs))
    ref = g.simulate(out)
    if limit is None:
        limit = max(map(g.lev, out))
    rng = random.Random(seed)
    for _ in range(steps):
        candidate = Search(g, out, limit, rng).search(
            budget, fan, seed != 0, shared, cascade
        )
        if candidate is None:
            break
        g, out = trim(g, candidate)
    if g.simulate(out) != ref:
        raise ValueError("output mismatch")
    if max(map(g.lev, out)) > limit:
        raise ValueError("no circuit at requested depth")
    return g.write(dest, out)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("--steps", type=int, default=5)
    p.add_argument("--budget", type=int, default=128)
    p.add_argument("--fan", type=int, default=5)
    p.add_argument("--seed", type=int, default=0, help="nonzero permits neutral moves")
    p.add_argument("--limit", type=int)
    p.add_argument(
        "--shared", action="store_true", help="try a shared product at both roots"
    )
    p.add_argument(
        "--cascade",
        action="store_true",
        help="allow the second replacement to use the first as a factor",
    )
    print(improve(**vars(p.parse_args())))


if __name__ == "__main__":
    main()
