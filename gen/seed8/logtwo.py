#!/usr/bin/env python3
"""Generate log2 circuits with split decoders or shared rounding.

The direct version synthesizes rounded columns using shared low-address
patterns. Round uses the run of matching digits in a fixed log table.
Adapt adds variable precision at the two endpoints. Mix uses that same
extension with one shared normalization window and a final increment.

python3 gen/seed8/logtwo.py ex204 --arch direct --split 3 --cube 2 --out x.aig
"""

import argparse
import importlib
import math
import sys
from collections import defaultdict
from heapq import heappop, heappush
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(bench, arch, split, cutoff, cube):
    m = 7 if bench == "ex204" else 10
    n = 1 << m
    bias = (1 << (14 - m)) - 1
    em = bias * 2 + 1
    g = AIG(16)
    f, e, s = g.inputs[:m], g.inputs[m:15], g.inputs[15]
    ref = importlib.import_module(bench).f
    levels = defaultdict(int)

    def union(terms):
        heap = []
        for term in set(terms) - {0}:
            heappush(heap, (g.depth(term), term))
        while len(heap) > 1:
            v = g.OR(heappop(heap)[1], heappop(heap)[1])
            heappush(heap, (g.depth(v), v))
        return heap[0][1] if heap else 0

    def code(addr, i):
        return g.AND_n(x ^ 1 ^ (i >> j & 1) for j, x in enumerate(addr))

    def interval(addr, l, r):
        terms = []
        while l < r:
            z = (r - l).bit_length() - 1
            if l:
                z = min(z, (l & -l).bit_length() - 1)
            terms.append(code(addr[z:], l >> z))
            l += 1 << z
        return union(terms)

    def cover(addr, indices):
        # Merge adjacent cubes before building the OR tree. Low bits first
        # helps smooth sequences and preserves sharing across bit slices.
        terms = {(i, (1 << len(addr)) - 1) for i in indices}
        for j in range(len(addr)):
            t = 1 << j
            terms = {
                (v & ~t, mask ^ t) if (v ^ t, mask) in terms else (v, mask)
                for v, mask in terms
            }
        return union(
            g.AND_n(
                lit ^ 1 ^ (v >> j & 1) for j, lit in enumerate(addr) if mask >> j & 1
            )
            for v, mask in sorted(terms)
        )

    def rom(values, width):
        def col(j):
            comb = defaultdict(list)
            for hi in range(n >> split):
                word = sum(
                    (values[(hi << split) + i] >> j & 1) << i for i in range(1 << split)
                )
                comb[word].append(hi)
            terms = []
            for word, indices in comb.items():
                if not word:
                    continue
                pol = int(word.bit_count() > 1 << (split - 1))
                mask = (
                    cover(
                        f[:split],
                        (i for i in range(1 << split) if (word >> i & 1) != pol),
                    )
                    ^ pol
                )
                sel = cover(f[split:], indices)
                terms.append(g.AND(sel, mask))
            return union(terms)

        return [col(j) for j in range(width)]

    x = [math.log2(1 + i / n) for i in range(n)]
    if arch != "direct":
        q = rom([int(v * n * 2) for v in x], m + 1)
    print("fraction", len(g.nodes))
    if arch in ("adapt", "mix"):
        # Any nonzero L has a nonterminating binary expansion. Hence 1-L
        # uses its complement. Extra digits are needed near either endpoint
        # only to the extent that normalisation shifts them into the window.
        def shift(v):
            return -math.floor(math.log2(v)) if 0 < v < 1 else 0

        ext = [max(shift(v), shift(1 - v)) for v in x]
        digits = [
            sum(((int(v * n * 2 * (2 << i)) & 1) << i) for i in range(d))
            for v, d in zip(x, ext)
        ]
        extra = rom(digits, max(ext))
        print("tail", len(g.nodes))
        near = []
        for neg in (0, 1):
            shifts = [shift(1 - v if neg else v) for v in x]
            groups = []
            for d in set(shifts) - {0}:
                l = shifts.index(d)
                groups.append((d, interval(f, l, l + shifts.count(d))))
            bits = []
            for j in range(m + 1):
                bits.append(
                    union(
                        g.AND(en, (q[j - d] if j >= d else extra[d - j - 1]) ^ neg)
                        for d, en in groups
                    )
                )
            if arch == "mix":
                near.append(
                    rom([ref((bias - neg) * n + i) >> m for i in range(n)], 15 - m)
                )
                continue
            mant = [g.XOR(bits[j + 1], g.AND_n(bits[: j + 1])) for j in range(m)]
            near.append(
                mant + rom([ref((bias - neg) * n + i) >> m for i in range(n)], 15 - m)
            )
    else:
        near = [
            rom([ref((bias - neg) * n + i) for i in range(n)], 15) for neg in (0, 1)
        ]
    print("near", len(g.nodes))
    out = [[] for _ in range(16)]
    nan = g.AND(code(e, 0) ^ 1, g.OR(s, g.AND(code(e, em), g.OR_n(f))))
    out[m - 1].append(nan)
    for j in range(m, 15):
        out[j].append(union([code(e, 0), code(e, em), s]))
    shiftsel = defaultdict(list)
    mix = arch == "mix"
    for neg in (0, 1):
        sel = g.AND(s ^ 1, code(e, bias - neg))
        if mix:
            shifts = [shift(1 - v if neg else v) for v in x]
            for d in set(shifts) - {0}:
                l = shifts.index(d)
                shiftsel[-d].append(g.AND(sel, interval(f, l, l + shifts.count(d))))
        for j, b in enumerate(near[neg], m if mix else 0):
            out[j].append(g.AND(sel, b))
    # Negative iff e < bias, including zero, with invalid signs masked.
    out[15] = [g.OR(code(e, 0), g.AND_n([s ^ 1, e[-1] ^ 1, code(e, bias) ^ 1]))]
    # For p=e-bias, the integer magnitudes before rounding are
    # p = e+1 (mod 2^k) and -p-1 = ~(e+1) (mod 2^k). A carry
    # selects e+2 or ~e, respectively.
    a = [g.XOR(b, g.AND_n(e[:i])) for i, b in enumerate(e)]
    b = [e[0]] + [g.XOR(e[i], g.AND_n(e[1:i])) for i in range(1, len(e))]
    for k in range(bias.bit_length()):
        w = m - k
        sels = []
        for neg in (0, 1):
            l, r = (
                (bias - (2 << k), bias - (1 << k))
                if neg
                else (bias + (1 << k), bias + (2 << k))
            )
            sel = g.AND(s ^ 1, interval(e, max(1, l), min(r, em)))
            if cube >= 2 and k >= 1 and l >= 1:
                mid = bias + 1 + (1 << k) if not neg else bias + 1 - (2 << k)
                lo = max(l, 1)
                gate = g.AND_n(
                    [s ^ 1, code(e[k:], mid >> k), interval(e[:k], r - mid, 1 << k) ^ 1]
                )
                sel = g.OR(gate, g.AND(s ^ 1, interval(e, lo, mid)))
            sels.append(sel)
            if mix:
                shiftsel[k].append(sel)
            vals = [round((1 - v if neg else v) * (1 << w)) for v in x]
            carry = (
                interval(f, 0, vals.count(1 << w))
                if neg
                else interval(f, n - vals.count(1 << w), n)
            )
            before = len(g.nodes)
            if mix:
                lo = []
            elif arch == "direct":
                lo = rom(vals, w)
            else:
                lo = []
                for j in range(w):
                    if j < cutoff:
                        bit = rom([v >> j for v in vals], 1)[0]
                    else:
                        bit = g.XOR(
                            q[k + 1 + j] ^ neg,
                            g.AND_n(lit ^ neg for lit in q[k : k + 1 + j]),
                        )
                    lo.append(bit)
            levels["low"] += len(g.nodes) - before
            for j, bit in enumerate(lo):
                if j == 0:
                    if neg:
                        out[j].append(g.AND(union(sels), bit))
                else:
                    out[j].append(g.AND(sel, bit))
            # Integer overflow into the exponent occurs only for the
            # largest integer in this sign/scale group.
            last = bias - (2 << k) if neg else bias + (2 << k) - 1
            hit = g.AND(carry, code(e, last)) if 0 < last < em else 0
            for i in range(15 - m):
                ex = g.MUX(hit, (bias + k + 1) >> i & 1, (bias + k) >> i & 1)
                out[m + i].append(g.AND(sel, ex))
            if mix:
                continue
            for cy in (0, 1):
                en = g.AND(sel, carry ^ (1 - cy))
                upper = (e if neg else b) if cy else a
                for i in range(k):
                    out[w + i].append(g.AND(en, upper[i] ^ neg))
    if mix:
        # Shift the unsigned log digits and e+1 together. Complement after
        # selecting the binade, then perform a single rounded increment.
        sel = {k: union(arr) for k, arr in shiftsel.items()}
        source = q + a
        neg = g.AND(out[15][0], union(sel.values()))
        win = []
        for j in range(m + 1):
            u = union(
                g.AND(en, source[j + k] if j + k >= 0 else extra[-j - k - 1])
                for k, en in sel.items()
            )
            win.append(g.XOR(u, neg))
        for j in range(m):
            out[j].append(g.XOR(win[j + 1], g.AND_n(win[: j + 1])))
    y = [union(row) for row in out]
    print(levels, [g.depth(b) for b in y])
    return g, y


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex204", "ex224"])
    ap.add_argument(
        "--arch", choices=["direct", "round", "adapt", "mix"], default="direct"
    )
    ap.add_argument("--split", type=int, default=3)
    ap.add_argument("--cutoff", type=int, default=0)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument(
        "--cube",
        type=int,
        choices=(1, 2),
        default=2,
        help="1 for interval decoding, 2 for factored exponent ranges",
    )
    opt = ap.parse_args()
    if not 1 <= opt.split <= (7 if opt.bench == "ex204" else 10):
        ap.error("split must fit the input fraction")
    opt.out.parent.mkdir(exist_ok=True, parents=True)
    graph, bits = build(opt.bench, opt.arch, opt.split, opt.cutoff, opt.cube)
    print(opt.out, graph.write(opt.out, bits))
