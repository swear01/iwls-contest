#!/usr/bin/env python3
"""Squarers with diagonal recoding up to distance three and grouped low-nibble polynomial tables."""

import argparse
import heapq
import sys
from collections import defaultdict
from functools import cache
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from aiglib import AIG, reference_columns
from cone_portfolio import choose, cone
from intarith import Arith, BitHeap
from seed9.shallow import small


def folded(g, mode, tree, adder):
    ar = Arith(g, "depth")
    h = BitHeap(ar, 2 * g.n)
    x = g.inputs
    for i, v in enumerate(x):
        prev = x[i - 1] if i else 0
        near = x[i - 2] if i >= 2 and mode >= 2 else 0
        following = x[i + 1] if i + 1 < g.n and mode >= 2 else 0
        # x_i + x_{i-1} x_i has carry x_{i-1} x_i. The next column
        # contributes x_{i-1} x_{i+1}, whose carry is disjoint from
        # x_{i+1} & !x_i in the following diagonal.
        pair_xor = g.XOR(v, following)
        even = g.AND(v, g.OR(prev ^ 1, near))
        odd = g.AND(prev, pair_xor)
        if mode == 3 and i >= 2 and i + 1 < g.n:
            # Distance-three product x[i-2] x[i+1] shares the even column.
            # Its carry forces x[i]=x[i+1]=1, disjoint from the odd bit.
            even = g.MUX(near, pair_xor, g.AND(v, prev ^ 1))
            odd = g.OR(odd, g.AND(near, g.AND(v, following)))
        h.add(even, 2 * i)
        h.add(odd, 2 * i + 1)
        for j in range(i + mode + 1, g.n):
            h.add(g.AND(v, x[j]), i + j + 1)
    h.compress(tree)
    return h.finish(adder)


def reduce_bits(g, vals, inv=0):
    heap = [(g.depth(x), x ^ inv) for x in vals if x != inv]
    if not heap:
        return inv
    heapq.heapify(heap)
    while len(heap) > 1:
        u = g.OR(heapq.heappop(heap)[1], heapq.heappop(heap)[1])
        heapq.heappush(heap, (g.depth(u), u))
    return heap[0][1] ^ inv


def decoder(g, first):
    """Group high parts h by the polynomial (h*16+l)^2 restricted to one bit."""
    quick = small(g)
    tiny = quick.copy()
    full = 65535

    def low(mask):
        if mask in tiny:
            return tiny[mask]
        f = mask if mask.bit_count() >= 8 else full ^ mask
        free = full ^ f
        s = free
        while s:
            a = f | s
            b = f | (free ^ s)
            if a in quick and b in quick:
                v = g.AND(quick[a], quick[b])
                break
            s = (s - 1) & free
        else:
            v = (
                reduce_bits(g, [quick[1 << i] for i in range(16) if (free >> i) & 1])
                ^ 1
            )
        tiny[f] = v
        tiny[f ^ full] = v ^ 1
        return tiny[mask]

    @cache
    def sel(width, h, drop):
        return g.AND_n(
            [
                x ^ 1 ^ ((h >> j) & 1)
                for j, x in enumerate(g.inputs[4:width])
                if j >= drop
            ]
        )

    outputs = {}
    for k in range(first, g.n * 2):
        # Adding 2^k to x never changes bit k of x^2 for k>=1.
        width = min(g.n, k)
        groups = defaultdict(list)
        m = 1 << (width - 4)
        i = 0
        while i < m:
            a = i * 16
            f = sum(((((a + j) ** 2) >> k) & 1) << j for j in range(16))
            drop = 0
            if f in (0, full):
                # Grow dyadic blocks until the next square threshold.
                while (
                    (1 << (drop + 1)) <= m
                    and not i % (1 << (drop + 1))
                    and (a * a >> k) == ((a + (32 << drop) - 1) ** 2 >> k)
                ):
                    drop += 1
            groups[low(f)].append(sel(width, i, drop))
            i += 1 << drop

        def option(phase, groups=groups):
            terms = []
            for lit, rows in groups.items():
                v = lit ^ phase
                if not v:
                    continue
                if v == 1:
                    terms.extend(rows)
                    continue
                count = len(rows)
                while count:
                    size = 1 << (count.bit_length() - 1)
                    terms.append(g.AND(v, reduce_bits(g, rows[count - size : count])))
                    count -= size
            return reduce_bits(g, terms) ^ phase

        outputs[k] = min((option(0), option(1)), key=g.depth)
    return outputs


def cut_decoder(g, k, plans):
    """Expand over Boolean subcubes, allowing a different free nibble per branch."""
    lib = AIG(4)
    fast = small(lib)
    full = 65535

    @cache
    def function(m):
        if m in fast:
            return fast[m]
        for phase in (0, full):
            f = m ^ phase
            free = f ^ full
            s = free
            while s:
                left = f | s
                right = f | (free ^ s)
                if left in fast and right in fast:
                    return lib.AND(fast[left], fast[right]) ^ int(bool(phase))
                s = (s - 1) & free
        return reduce_bits(lib, [fast[1 << j] for j in range(16) if m >> j & 1])

    @cache
    def emit(cut, lit):
        idx = lit >> 1
        if idx == 0:
            return lit
        if idx <= 4:
            return g.inputs[cut[idx - 1]] ^ (lit & 1)
        a, b = lib.nodes[idx - 5]
        return g.AND(emit(cut, a), emit(cut, b)) ^ (lit & 1)

    def stretch(indices):
        return [
            sum(((u >> i) & 1) << j for i, j in enumerate(indices))
            for u in range(1 << len(indices))
        ]

    groups = defaultdict(list)
    for mask, fixed, cut in plans:
        base = stretch(cut)
        rest = [i for i in range(g.n) if i not in cut]
        for x in stretch(rest):
            if x & mask != fixed:
                continue
            m = sum(((((x | u) ** 2) >> k) & 1) << j for j, u in enumerate(base))
            if not m:
                continue
            v = emit(cut, function(m))
            groups[v].append(g.AND_n([g.inputs[j] ^ 1 ^ ((x >> j) & 1) for j in rest]))
    terms = []
    for v, rows in groups.items():
        count = len(rows)
        while count:
            size = 1 << (count.bit_length() - 1)
            terms.append(g.AND(v, reduce_bits(g, rows[count - size : count])))
            count -= size
    return reduce_bits(g, terms)


def breakpoint_rows(g, k, span):
    """Within each block use exact square thresholds on the low span bits."""

    @cache
    def ge(width, t):
        if t == 0:
            return 1
        top = 1 << (width - 1)
        op = g.AND if t >= top else g.OR
        return op(g.inputs[width - 1], ge(width - 1, t % top))

    groups = defaultdict(list)
    for i in range(1 << (g.n - span)):
        base = i << span
        last = base + (1 << span) - 1
        lo = base * base >> k
        hi = last * last >> k
        edges = [
            ge(span, isqrt((t << k) - 1) + 1 - base) for t in range(lo + 1, hi + 1)
        ]
        terms = [
            g.AND(v, edges[j + 1] ^ 1 if j + 1 < len(edges) else 1)
            for j, v in enumerate(edges)
            if j % 2 == 0
        ]
        v = reduce_bits(g, terms) ^ (lo & 1)
        addr = g.AND_n([x ^ 1 ^ ((i >> j) & 1) for j, x in enumerate(g.inputs[span:])])
        groups[v].append(addr)

    def pick(phase):
        return (
            reduce_bits(
                g,
                [g.AND(v ^ phase, reduce_bits(g, addr)) for v, addr in groups.items()],
            )
            ^ phase
        )

    return min((pick(0), pick(1)), key=g.depth)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=[f"ex{i}" for i in range(270, 275)])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument(
        "--radius",
        type=int,
        choices=(1, 2, 3),
        default=2,
        help="Maximum diagonal distance to absorb",
    )
    ap.add_argument(
        "--breakpoints",
        action="store_true",
        help="Offer high-bit square threshold blocks",
    )
    args = ap.parse_args()
    n = 8 + 2 * (int(args.bench[2:]) - 270)
    g = AIG(n)
    ref = reference_columns(__import__(args.bench).f, n, 2 * n)
    args.out.mkdir(exist_ok=True, parents=True)

    def save(tag, roots):
        path = args.out / f"{args.bench}-{tag}.aig"
        cost = g.write(path, roots)
        print(path, *cost, [g.depth(v) for v in roots], flush=True)

    bank = [set() for _ in range(n * 2)]
    for mode in range(1, args.radius + 1):
        for tree in ["tdm", "dadda", "wallace"]:
            for adder in ["arr0", "arrc0", "sklansky"]:
                roots = folded(g, mode, tree, adder)
                if g.simulate(roots) != ref:
                    raise ValueError("folded simulation")
                save(f"near{mode}{tree}{adder}", roots)
                for col, v in zip(bank, roots):
                    col.add(v)
    lookup = decoder(g, 5)
    print("table depth", [g.depth(x) for x in lookup.values()], flush=True)
    if g.simulate(list(lookup.values())) != ref[5:]:
        raise ValueError("table simulation")
    for k, v in lookup.items():
        bank[k].add(v)
    if n == 8:
        # Each triple is a fixed-bit mask, value and the four free variables.
        # Splitting bit 9 by x7 lets the decoder meet an eight-level cap.
        for bit, plans in {
            8: [(1, 0, (2, 3, 5, 7)), (1, 1, (1, 3, 4, 6))],
            9: [(128, 0, (0, 1, 2, 5)), (128, 128, (0, 2, 3, 6))],
            10: [(0, 0, (0, 1, 4, 5))],
        }.items():
            v = cut_decoder(g, bit, plans)
            print("cut", bit, g.depth(v))
            if g.simulate([v])[0] != ref[bit]:
                raise ValueError("cut simulation")
            bank[bit].add(v)
    if args.breakpoints:
        extra = []
        for k in range(n + 4, 2 * n):
            for span in range(max(3, k - n - 1), min(n, k - n + 1) + 1):
                v = breakpoint_rows(g, k, span)
                bank[k].add(v)
                extra.append((k, v))
        if g.simulate([v for _, v in extra]) != [ref[k] for k, _ in extra]:
            raise ValueError("threshold simulation")
    opts = [[(v, cone(g, v)) for v in sorted(col)] for col in bank]
    best = 10**9
    for d in range(n, n + 10):
        feasible = [[(v, c) for v, c in col if g.depth(v) <= d] for col in opts]
        if not all(feasible):
            continue
        area, _, roots = choose(g, feasible, 6)
        if area < best:
            best = area
            save(f"poly{d}", roots)


if __name__ == "__main__":
    main()
