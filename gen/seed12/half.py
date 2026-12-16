#!/usr/bin/env python3
"""FP16 reciprocal and radical generators with shared rounding intervals.

Each row uses a truncated slope times the low bits plus an intercept.
A correction indexed by the low bits is shared among rows with overlapping
rounding intervals. Remaining signed exceptions enter the bit heap.
Example: python3 gen/seed12/half.py ex234 --bits 5 --q 3 --out ex234.aig
"""

import argparse
import importlib
import sys
from itertools import pairwise
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from intarith import Arith, BitHeap, add2
from seed8.root3 import decode, product, shared, sum_bits
from seed9.rp import ge, specials
from structured_lib import G


def overlap(intervals):
    """Return the minimum number of misses and a satisfying intercept."""
    events = []
    for l, h in intervals:
        events.extend(((l, 1), (h + 1, -1)))
    events.sort()
    best = count = 0
    for i, (v, d) in enumerate(events[:-1]):
        count += d
        if count > best and events[i + 1][0] > v:
            best, chosen = count, v
    return len(intervals) - best, chosen


def make_rows(values, b, q, drop, split):
    n = 1 << b
    rows = []
    for start in range(0, len(values), n):
        ends = [0, n]
        if split and start < 424 < start + n:
            ends.insert(1, 424 - start)
        for l, r in pairwise(ends):
            target = values[start + l : start + r]
            den = len(target) - 1
            d = target[-1] - target[0]
            opts = []
            for a in range(
                max(0, ((d - 2) << (q + drop)) // den),
                ((d + 2) << (q + drop)) // den + 2,
            ):
                offsets = [
                    (v << q) - product(a, i, drop) for i, v in enumerate(target, l)
                ]
                opts.append((a, offsets))
            rows.append((start // n, l, r, opts))
    return rows


def fit(rows, b, q, c, groups, passes):
    """Intersect correction ranges in each class, fitting hardest rows first."""
    size = 1 << b
    last = (1 << c) - 1
    width = (1 << q) - 1

    labels = [None] * len(rows)

    def choose(row, limits):
        _, l, r, opts = row
        best = None
        for a, offsets in opts:
            # Offset v needs v <= intercept + correction <= v + width.
            # Each class currently allows corrections in [u,h].
            spans = [(v - h, v + width - u) for v, (u, h) in zip(offsets, limits[l:r])]
            miss, t = overlap(spans)
            key = (miss, a.bit_count(), a)
            if best is None or key < best[0]:
                best = key, t, a, offsets
        return best

    zero = [(0, 0)] * size
    difficulty = [choose(row, zero)[0][0] for row in rows]
    order = sorted(range(len(rows)), key=lambda i: -difficulty[i])
    winner = None
    for _ in range(passes):
        limits = [[(0, last)] * size for _ in range(groups)]
        used = 0
        for i in order:
            _, l, r, _ = rows[i]
            best = None
            for k in range(min(groups, used + 1)):
                key, t, a, offsets = choose(rows[i], limits[k])
                rank = (key[0], k, key[1])
                if best is None or rank < best[0]:
                    best = rank, k, t, a, offsets
                if key[0] == 0:
                    break
            _, k, t, a, offsets = best
            used = max(used, k + 1)
            labels[i] = (k, t, a, offsets)
            for j, v in enumerate(offsets, l):
                lo, hi = limits[k][j]
                lo = max(lo, v - t)
                hi = min(hi, v - t + width)
                if lo <= hi:
                    limits[k][j] = (lo, hi)
        templates = [
            [0 if lo == 0 else hi if hi == last else lo for lo, hi in lim]
            for lim in limits[:used]
        ]
        counts = []
        for i, (_, l, r, _) in enumerate(rows):
            k, t, a, offsets = labels[i]
            counts.append(
                sum(
                    not v <= t + templates[k][j] <= v + width
                    for j, v in enumerate(offsets, l)
                )
            )
        order.sort(key=lambda i: -counts[i])
        if winner is None or sum(counts) < winner[0]:
            winner = sum(counts), labels.copy(), templates
    return winner[1:]


def bent(rows, b, q, drop, c, flex):
    """Use a shared triangular bend and per-row last product-column bits."""
    limit = 1 << q
    n = 1 << b
    choices = [
        [(min(j, n - 1 - j) * k + n // 4) // (n // 2) for j in range(n)]
        for k in range(c + 1)
    ]
    labels = []
    for _, l, r, opts in rows:
        best = None
        for a, offsets in opts:
            for idx, template in enumerate(choices):
                base = [z - template[j] for j, z in enumerate(offsets, l)]
                trial = 0

                def cost(seq):
                    sorted_z = sorted(seq)
                    left = 0
                    score = (len(seq) + 1, 0)
                    for pos, v in enumerate(sorted_z):
                        while sorted_z[left] + limit <= v:
                            left += 1
                        key = (
                            left - pos,
                            max(v - sorted_z[0] - limit + 1, sorted_z[-1] - v),
                            v,
                        )
                        score = min(score, key)
                    return score

                key = cost(base)
                for i in range(min(b, drop + 1)) if flex else ():
                    sign = 1 if a >> (drop - i) & 1 else -1
                    alt = [
                        z + (sign if j >> i & 1 else 0) for j, z in enumerate(base, l)
                    ]
                    option = cost(alt)
                    if option < key:
                        base = alt
                        key = option
                        trial |= 1 << i
                rank = key[:2] + (trial.bit_count(), idx, a.bit_count())
                if best is None or rank < best[0]:
                    out = [z + template[j] for j, z in enumerate(base, l)]
                    best = rank, idx, key[2], a, out, trial
        labels.append(best[1:])
    return labels, choices


def build(bench, b, q, drop, c, groups, passes, adder, mode="learn"):
    g = G(16)
    m, e, s = g.inputs[:10], g.inputs[10:15], g.inputs[15]
    f = importlib.import_module(bench).f
    norm, nan, tail = specials(g, bench, f, m, e, s)
    inv = bench != "ex233"
    x = m + ([e[0] ^ 1] if bench in ("ex233", "ex235") else [])
    values = [(f(15 * 1024 + i) - 15 * 1024) ^ -int(inv) for i in range(1 << len(x))]
    rows = make_rows(values, b, q, drop, bench == "ex234")
    if mode == "learn":
        labels, templates = fit(rows, b, q, c, groups, passes)
        labels = [(*z, 0) for z in labels]
    else:
        labels, templates = bent(rows, b, q, drop, c, mode == "bits")
    high, low = decode(g, x[b:]), decode(g, x[:b])
    width = q + 10
    errs = []
    sels = []
    words = []
    for (h, l, r, _), (k, t, a, offsets, trial) in zip(rows, labels):
        mask = high[h]
        if l:
            mask = g.AND(mask, ge(g, x[:b], l))
        if r < 1 << b:
            mask = g.AND(mask, ge(g, x[:b], r) ^ 1)
        sels.append(mask)
        for j, v in enumerate(offsets, l):
            diff = -((t + templates[k][j] - v) >> q)
            if diff:
                errs.append((mask, j, diff))
        words.append((t % (1 << width)) | (a << width))
    # Negative correction weights are inverted and their constant
    # offset is removed from the row intercept.
    minus = max([0] + [-d for _, _, d in errs]).bit_length()
    words = [
        (v & ~((1 << width) - 1)) | ((v - (((1 << minus) - 1) << q)) % (1 << width))
        for v in words
    ]
    w = max(max(words).bit_length(), width)
    if mode == "bits":
        # Program just the lowest kept column, preserving all other
        # partial products of the row's ordinary binary slope.
        words = [
            word
            | (
                (
                    sum(
                        (((a >> (drop - i)) ^ (trial >> i)) & 1) << i
                        for i in range(min(b, drop + 1))
                    )
                )
                << w
            )
            for word, (_, _, a, _, trial) in zip(words, labels)
        ]
    nbits = w + (min(b, drop + 1) if mode == "bits" else 0)
    fast = adder.startswith("fast")
    if fast:
        coeff = []
        for j in range(nbits):
            ones = [s for s, v in zip(sels, words) if v >> j & 1]
            zeros = [s for s, v in zip(sels, words) if not v >> j & 1]
            coeff.append(g.OR_t(ones) if len(ones) <= len(zeros) else g.OR_t(zeros) ^ 1)
    else:
        coeff = shared(g, [], sels, words, nbits)
    cols = [[v] for v in coeff[:width]]
    if mode != "learn":
        fold = decode(g, [g.XOR(pin, x[b - 1]) for pin in x[: b - 1]])
        templates = [v[: 1 << (b - 1)] for v in templates]
    else:
        fold = low
    print("coeff", len(g.nodes), end=" ")
    for j in range(max(map(max, templates)).bit_length()):
        terms = []
        for k, table in enumerate(templates):
            sel = g.OR_t(s for s, (idx, *_) in zip(sels, labels) if idx == k)
            ones = [y for y, v in zip(fold, table) if v >> j & 1]
            zeros = [y for y, v in zip(fold, table) if not v >> j & 1]
            hit = g.OR_n(ones) if len(ones) <= len(zeros) else g.OR_n(zeros) ^ 1
            terms.append(g.AND(sel, hit))
        cols[j].append(g.OR_t(terms))
    print("classes", len(templates), "curved", len(g.nodes), end=" ")
    for sign in (1, -1):
        for i in range(max([0] + [d * sign for _, _, d in errs]).bit_length()):
            hits = []
            for h in sels:
                active = [
                    low[j]
                    for y, j, d in errs
                    if y == h and d * sign > 0 and abs(d) >> i & 1
                ]
                if active:
                    hits.append(g.AND(h, g.OR_n(active)))
            cols[q + i].append(g.OR_t(hits) ^ int(sign < 0))
    print("miss", len(errs), len(g.nodes), end=" ")
    for i, pin in enumerate(x[:b]):
        for j, y in enumerate(coeff[width:w]):
            if 0 <= i + j - drop < width:
                v = coeff[w + i] if mode == "bits" and i + j == drop else y
                cols[i + j - drop].append(g.AND(pin, v))
    if adder == "compact":
        z = sum_bits(g, cols, True)
    else:
        heap = BitHeap(Arith(g, "depth"), width)
        heap.cols = cols
        heap.compress("tdm")
        if fast:
            a = [col[0] if col else 0 for col in heap.cols]
            bvec = [col[1] if len(col) > 1 else 0 for col in heap.cols]
            z = add2(heap.ar, a, bvec, 0, adder[4:])[0]
        else:
            z = heap.finish(adder)
    out = []
    for j, y in enumerate(z[q:], q):
        special = nan if j == width - 1 else 0
        normal = g.OR(special, g.AND(norm, y ^ inv))
        if fast:
            pbit = g.XOR(a[j], bvec[j]) ^ inv
            # A dedicated carry for this bit can arrive sooner than the
            # shared prefix. Move special-value gating before its last mux.
            carry = add2(heap.ar, a[:j], bvec[:j], 0, "arrc")[1]
            other = g.MUX(
                carry,
                g.OR(special, g.AND(norm, pbit ^ 1)),
                g.OR(special, g.AND(norm, pbit)),
            )
            normal = min([normal, other], key=g.depth)
        out.append(normal)
    sim = g.simulate(out)
    assert all(
        sum((v >> (15 * 1024 + i) & 1) << j for j, v in enumerate(sim))
        == (f(15 * 1024 + i) & 1023)
        for i in range(len(values))
    )
    return g, out + tail


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex231", "ex233", "ex234", "ex235"])
    ap.add_argument("--bits", type=int, default=5, dest="b")
    ap.add_argument("--q", type=int, default=3)
    ap.add_argument("--drop", type=int, default=3)
    ap.add_argument("--c", type=int, default=3)
    ap.add_argument("--groups", type=int, default=4)
    ap.add_argument("--passes", type=int, default=1)
    ap.add_argument("--mode", choices=["learn", "bits", "bend"], default="learn")
    ap.add_argument(
        "--adder", default="compact", choices=["compact", "fastarr", "arr", "sklansky"]
    )
    ap.add_argument("--out", type=Path, required=True)
    args = vars(ap.parse_args())
    if not 4 <= args["b"] <= 6 or not 1 <= args["q"] <= 5 or not 0 <= args["drop"] <= 6:
        ap.error("require 4..6 low bits, 1..5 fractional bits and 0..6 dropped columns")
    if min(args["groups"], args["passes"], args["c"]) < 1:
        ap.error("groups, passes and c must be positive")
    path = args.pop("out")
    graph, out = build(**args)
    print(path, graph.write(path, out))
