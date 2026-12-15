#!/usr/bin/env python3
"""Round-6 squarer seeds for ex270..ex274 (X^2, n = 8,10,12,14,16).

    OMP_NUM_THREADS=1 nice -n 15 python3 sq.py --out aig [--benches ex273 ex274]

Architectures (every one is a different decomposition of X^2, not a knob):
  fold     reference: single folded bit heap (x_i at 2i, x_i x_j at i+j+1)
  hilo     X = H 2^k + L: L^2 and H^2 (folded, finished) are disjoint -> one row,
           2HL (k x (n-k) product) finished separately, final 2-operand add
  hilocsa  same split, but 2HL left in carry-save (2 rows) and merged with the
           concatenated L^2|H^2 row in one 3-row heap (one extra CSA level, one adder)
  ssym     signed-symmetric: s = !x_{n-1}, Z = X[0..n-2] xor s (one's-complement
           magnitude around 2^{n-1});  X^2 = Z^2 + sum x_j 2^{n+j} + sum s!x_j 2^{j+1}
           + 2^{2n-2} + s - s 2^{2n-1}  -> heap of (n-1)^2/2 Z-products + 2(n-1) linear bits
Variants inside an architecture: tree (dadda|tdm) x final adder (arr0|sklansky).
All outputs are checked by exhaustive simulation against x*x before writing.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse

from aiglib import AIG, reference_columns
from intarith import Arith, BitHeap, add2


def fold_into(h, g, X, shift=0, sq=None):
    """Add folded partial products of (sum X_i 2^i)^2 << shift to heap h."""
    n = len(X)
    for i in range(n):
        h.add(X[i], 2 * i + shift)
        for j in range(i + 1, n):
            h.add(g.AND(X[i], X[j]), i + j + 1 + shift)


def sq_rows(ar, X, tree, adder, finish=True):
    g = ar.g
    W = 2 * len(X)
    h = BitHeap(ar, W)
    fold_into(h, g, X)
    h.compress(tree)
    if finish:
        return h.finish(adder)
    return [[c[i] if len(c) > i else 0 for c in h.cols] for i in range(2)]


def mul_rows(ar, A, B, tree, adder, finish=True):
    g = ar.g
    W = len(A) + len(B)
    h = BitHeap(ar, W)
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            h.add(g.AND(a, b), i + j)
    h.compress(tree)
    if finish:
        return h.finish(adder)
    return [[c[i] if len(c) > i else 0 for c in h.cols] for i in range(2)]


def build(arch, n, tree, adder):
    g = AIG(n)
    ar = Arith(g, "depth")
    X = g.inputs
    W = 2 * n
    if arch == "fold":
        h = BitHeap(ar, W)
        fold_into(h, g, X)
        h.compress(tree)
        return g, h.finish(adder)
    if arch in ("hilo", "hilocsa"):
        k = n // 2
        L, H = X[:k], X[k:]
        Ls = sq_rows(ar, L, tree, adder)  # 2k bits
        Hs = sq_rows(ar, H, tree, adder)  # 2(n-k) bits
        row = list(Ls) + list(Hs)  # disjoint: L^2 + H^2 2^{2k}
        if arch == "hilo":
            P = mul_rows(ar, L, H, tree, adder)  # n bits
            other = [0] * (k + 1) + list(P)
            other = (other + [0] * W)[:W]
            return g, add2(ar, row, other, 0, adder)[0]
        r0, r1 = mul_rows(ar, L, H, tree, adder, finish=False)
        h = BitHeap(ar, W)
        for i, b in enumerate(row):
            h.add(b, i)
        for r in (r0, r1):
            for i, b in enumerate(r):
                h.add(b, i + k + 1)
        h.compress(tree)
        return g, h.finish(adder)
    if arch == "ssym":
        m = n - 1
        s = X[m] ^ 1
        Z = [g.XOR(X[j], s) for j in range(m)]
        h = BitHeap(ar, W)
        for i in range(m):
            h.add(Z[i], 2 * i)
            for j in range(i + 1, m):
                # z_i z_j = s ? !x_i!x_j : x_i x_j  (mux form, shallower than AND of XORs)
                zz = g.OR(
                    g.AND(s ^ 1, g.AND(X[i], X[j])), g.AND(s, g.AND(X[i] ^ 1, X[j] ^ 1))
                )
                h.add(zz, i + j + 1)
        for j in range(m):
            h.add(X[j], m + 1 + j)
            h.add(g.AND(s, X[j] ^ 1), j + 1)
        h.add_const(1 << (2 * m))
        h.add(s, 0)
        h.add(s, 2 * m + 1, neg=True)
        h.compress(tree)
        return g, h.finish(adder)
    raise ValueError(arch)


ARCHS = ["fold", "hilo", "hilocsa", "ssym"]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=str(ROOT / "seeds/seed6/aig"))
    p.add_argument("--benches", nargs="*", default=[f"ex{i}" for i in range(270, 275)])
    a = p.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for b in a.benches:
        n = 8 + 2 * (int(b[2:]) - 270)
        ref = reference_columns(lambda x: x * x, n, 2 * n)
        for arch in ARCHS:
            for tree in ("dadda", "tdm"):
                for adder in ("arr0", "sklansky"):
                    g, outs = build(arch, n, tree, adder)
                    ok = g.simulate(outs) == ref
                    knob = f"{arch}-{tree}-{adder}"
                    if not ok:
                        print(b, knob, "SIMFAIL", sep="\t", flush=True)
                        continue
                    f = out / f"{b}_{knob}.aig"
                    ands, lev = g.write(str(f), outs)
                    print(b, knob, ands, lev, f, sep="\t", flush=True)


if __name__ == "__main__":
    main()
