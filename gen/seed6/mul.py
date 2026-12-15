#!/usr/bin/env python3
"""New structure for umul/smul ex255-264: bit heap (intarith tdm/dadda/wallace) to two rows,
then a 'flat-carry' final adder: every carry c_k = OR_i (g_i & p_{i+1} & .. & p_{k-1}) built as
arrival-balanced (Huffman) AND trees and an arrival-balanced OR tree, no prefix sharing beyond strash.
Optional hybrid: break the carry expansion into windows.
usage: mul.py bench tree fa_mode pkind window out.aig     pkind: or|xor (propagate as a|b or a^b)"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import heapq

import intarith as I
from aiglib import AIG, reference_columns


def bal(g, lits, op):
    lits = [l for l in lits]
    if not lits:
        return 1 if op == "and" else 0
    h = [(g.level[l >> 1], i, l) for i, l in enumerate(lits)]
    heapq.heapify(h)
    c = len(h)
    while len(h) > 1:
        _d1, _, a = heapq.heappop(h)
        _d2, _, b = heapq.heappop(h)
        r = g.AND(a, b) if op == "and" else g.OR(a, b)
        c += 1
        heapq.heappush(h, (g.level[r >> 1], c, r))
    return h[0][2]


def build(bench, tree, fa_mode, pkind, window):
    spec = I.bench_spec(bench)
    n = spec["n"]
    signed = spec["kind"] == "smul"
    g = AIG(2 * n)
    ar = I.Arith(g, fa_mode)
    A, B = g.inputs[:n], g.inputs[n:]
    W = 2 * n
    h = I.BitHeap(ar, W)
    for i in range(n):
        for j in range(n):
            neg = signed and ((i == n - 1) != (j == n - 1))
            h.add(g.AND(A[i], B[j]), i + j, neg)
    h.compress(tree)
    a = [c[0] if len(c) > 0 else 0 for c in h.cols]
    b = [c[1] if len(c) > 1 else 0 for c in h.cols]
    gg = [g.AND(x, y) for x, y in zip(a, b)]
    pp = (
        [g.OR(x, y) for x, y in zip(a, b)]
        if pkind == "or"
        else [g.XOR(x, y) for x, y in zip(a, b)]
    )
    hs = [g.XOR(x, y) for x, y in zip(a, b)]
    outs = []
    # windowed: carries further than `window` bits come from a group carry (recursive, flat inside)
    memo = {}

    def carry(k):  # carry into bit k
        if k in memo:
            return memo[k]
        terms = []
        lo = max(0, k - window) if window else 0
        for i in range(lo, k):
            terms.append(bal(g, [gg[i]] + pp[i + 1 : k], "and"))
        if window and lo > 0:
            terms.append(bal(g, [carry(lo)] + pp[lo:k], "and"))
        memo[k] = bal(g, terms, "or")
        return memo[k]

    for k in range(W):
        outs.append(g.XOR(hs[k], carry(k)) if k else hs[0])
    return g, outs, spec


if __name__ == "__main__":
    bench, tree, fam, pk, win, out = sys.argv[1:7]
    g, outs, spec = build(bench, tree, fam, pk, int(win))
    # self-check by simulation
    sim = g.simulate(outs)
    n = spec["nin"]
    if sim != reference_columns(spec["f"], n, spec["nout"]):
        raise ValueError("multiply simulation failed")
    print(out, g.write(out, outs))
