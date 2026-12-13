#!/usr/bin/env python3
"""Semantic seed generators for integer arithmetic benches ex255..ex279.

    python3 gen/intarith.py --out seeds/intarith [--benches ex255 ...] [--no-verify] [--jobs 8]

Families
  ex255-259  unsigned n x n multiply (n = 4..8)
  ex260-264  signed (two's complement) n x n multiply, low 2n bits
  ex265-269  unsigned floor(A/B), n bits, all-ones on B == 0
  ex270-274  square of an n-bit input (n = 8,10,..,16)
  ex275-279  floor(sqrt(X)) of an n-bit input (n = 8,10,..,16)

Core: a signed bit heap (negative-weight bits become complemented bits plus a
constant), compressed by a choice of trees (timing-driven three-greedy, Dadda,
Wallace, carry-save array) and finished by a choice of two-operand adders
(ripple, Sklansky, Kogge-Stone, Brent-Kung, ripple-low/prefix-high hybrid).
Partial products: plain AND (unsigned / Baugh-Wooley via the negative-weight
rule) or radix-4 Booth.  Square uses the folded i<=j partial products.
Division: restoring array with the quotient-bit pruning q_i = (B >> (n-i) == 0)
and (A >> i >= B) on only n-i bits; B == 0 makes every q_i = 1, i.e. the
required all-ones result.  isqrt: digit-by-digit restoring with bound-based
remainder pruning (R <= 2Q), plus a threshold (X >= k^2) variant for small n.
"""

import argparse
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from aiglib import AIG, reference_columns  # noqa: E402


# ---------------------------------------------------------------------------
# arithmetic primitives
# ---------------------------------------------------------------------------
class Arith:
    def __init__(self, g, fa_mode="area"):
        self.g = g
        self.fa_mode = fa_mode

    def d(self, lit):
        return self.g.depth(lit)

    def ha(self, a, b):
        g = self.g
        c = g.AND(a, b)
        n = g.AND(a ^ 1, b ^ 1)
        s = g.AND(c ^ 1, n ^ 1)
        return s, c

    def fa(self, a, b, c):
        """Full adder; inputs reordered so the latest arrival takes the short path."""
        g = self.g
        a, b, c = sorted((a, b, c), key=self.d)
        consts = [x for x in (a, b, c) if x <= 1]
        if consts:
            ones = sum(consts)
            rest = [x for x in (a, b, c) if x > 1]
            if len(rest) == 2:
                if ones:
                    s, cy = self.ha(rest[0], rest[1])
                    return s ^ 1, g.OR(rest[0], rest[1])
                return self.ha(rest[0], rest[1])
            if len(rest) == 1:
                x = rest[0]
                return [(x, 0), (x ^ 1, x), (x, 1)][ones]
            return (ones & 1, ones >> 1)
        s1, c1 = self.ha(a, b)
        s, c2 = self.ha(s1, c)
        if self.fa_mode == "depth":
            # MAJ = ab | c(a|b); a|b = !(!a&!b) shared with the half adder.
            n1 = g.AND(a ^ 1, b ^ 1)
            co = g.OR(c1, g.AND(c, n1 ^ 1))
        else:
            co = g.OR(c1, c2)
        return s, co


# ---------------------------------------------------------------------------
# bit heap
# ---------------------------------------------------------------------------
class BitHeap:
    def __init__(self, ar, width):
        self.ar = ar
        self.g = ar.g
        self.W = width
        self.cols = [[] for _ in range(width)]
        self.const = 0

    def add(self, lit, k, neg=False):
        if k >= self.W:
            return
        if neg:
            # -b 2^k = (!b) 2^k - 2^k
            lit ^= 1
            self.const -= 1 << k
        if lit == 0:
            return
        if lit == 1:
            self.const += 1 << k
            return
        self.cols[k].append(lit)

    def add_const(self, v):
        self.const += v

    def _fold_const(self):
        c = self.const % (1 << self.W)
        for k in range(self.W):
            if (c >> k) & 1:
                self.cols[k].append(1)
        self.const = 0

    # -- compression ------------------------------------------------------
    def compress(self, tree="tdm"):
        self._fold_const()
        getattr(self, "_c_" + tree)()

    def _c_tdm(self):
        """Three-greedy, but finish an over-full column of 3 with a half adder
        on the two earliest bits when that lowers the column's latest arrival."""
        ar, d = self.ar, self.ar.d
        for k in range(self.W):
            col = self.cols[k]
            while len(col) > 2:
                col.sort(key=d)
                if len(col) == 3 and 1 not in col:
                    s, co = ar.ha(col[0], col[1])
                    del col[:2]
                    col.append(s)
                    if k + 1 < self.W:
                        self.cols[k + 1].append(co)
                    # still 2 bits; the extra carry goes to k+1
                    break
                a, b, c = col[:3]
                del col[:3]
                s, co = ar.fa(a, b, c)
                col.append(s)
                if k + 1 < self.W:
                    self.cols[k + 1].append(co)

    def _c_array(self):
        ar = self.ar
        for k in range(self.W):
            col = self.cols[k]
            while len(col) > 2:
                a, b, c = col[:3]
                del col[:3]
                s, co = ar.fa(a, b, c)
                col.insert(0, s)
                if k + 1 < self.W:
                    self.cols[k + 1].append(co)

    def _stagewise(self, dadda):
        ar = self.ar
        while max(len(c) for c in self.cols) > 2:
            hmax = max(len(c) for c in self.cols)
            if dadda:
                seq = [2]
                while seq[-1] < hmax:
                    seq.append(seq[-1] * 3 // 2)
                target = seq[-2]
            new = [[] for _ in range(self.W)]
            carry_in = 0
            for k in range(self.W):
                col = sorted(self.cols[k], key=ar.d)
                out = new[k]
                if dadda:
                    while len(col) + len(out) > target:
                        excess = len(col) + len(out) - target
                        if excess >= 2 and len(col) >= 3:
                            s, co = ar.fa(col[0], col[1], col[2])
                            del col[:3]
                        elif len(col) >= 2:
                            s, co = ar.ha(col[0], col[1])
                            del col[:2]
                        else:
                            break
                        out.append(s)
                        if k + 1 < self.W:
                            new[k + 1].append(co)
                    out.extend(col)
                else:
                    while len(col) >= 3:
                        s, co = ar.fa(col[0], col[1], col[2])
                        del col[:3]
                        out.append(s)
                        if k + 1 < self.W:
                            new[k + 1].append(co)
                    if len(col) == 2 and hmax > 2:
                        s, co = ar.ha(col[0], col[1])
                        col = [s]
                        if k + 1 < self.W:
                            new[k + 1].append(co)
                    out.extend(col)
            self.cols = new

    def _c_dadda(self):
        self._stagewise(True)

    def _c_wallace(self):
        self._stagewise(False)

    # -- final adder -------------------------------------------------------
    def finish(self, adder="sklansky"):
        rows_a = [c[0] if len(c) > 0 else 0 for c in self.cols]
        rows_b = [c[1] if len(c) > 1 else 0 for c in self.cols]
        return add2(self.ar, rows_a, rows_b, 0, adder)[0]


# ---------------------------------------------------------------------------
# two-operand adders
# ---------------------------------------------------------------------------
def _prefix_pairs(n, kind):
    """Return a list of levels; each level a list of (i, j): node i absorbs node j (j < i)
    in the standard inclusive-prefix formulation over positions 0..n-1."""
    levels = []
    if kind == "ks":
        s = 1
        while s < n:
            levels.append([(i, i - s) for i in range(s, n)])
            s *= 2
    elif kind == "sklansky":
        s = 1
        while s < n:
            lv = []
            for i in range(n):
                if (i // s) % 2 == 1:
                    lv.append((i, (i // s) * s - 1))
            levels.append(lv)
            s *= 2
    elif kind == "bk":
        s = 1
        while s < n:  # up-sweep
            lv = [(i, i - s) for i in range(2 * s - 1, n, 2 * s)]
            if lv:
                levels.append(lv)
            s *= 2
        s //= 2
        while s >= 1:  # down-sweep
            lv = [(i, i - s) for i in range(3 * s - 1, n, 2 * s)]
            if lv:
                levels.append(lv)
            s //= 2
    else:
        raise ValueError(kind)
    return levels


def add2(ar, a, b, cin, adder):
    """a + b + cin over len(a) columns; returns (sum bits, carry out)."""
    g = ar.g
    n = len(a)
    if adder == "ripple":
        out = []
        c = cin
        for i in range(n):
            s, c = ar.fa(a[i], b[i], c)
            out.append(s)
        return out, c
    if adder.startswith("arrc"):
        return add2_arrival(ar, a, b, cin, int(adder[4:] or 0), True)
    if adder.startswith("arr"):
        return add2_arrival(ar, a, b, cin, int(adder[3:] or 0))
    k_rip = 0
    kind = adder
    if adder.startswith("hyb"):  # e.g. hyb4-sklansky: ripple low 4 columns
        head, kind = adder.split("-", 1)
        k_rip = int(head[3:])
    out = []
    c = cin
    for i in range(min(k_rip, n)):
        s, c = ar.fa(a[i], b[i], c)
        out.append(s)
    if k_rip >= n:
        return out, c
    a, b = a[k_rip:], b[k_rip:]
    m = len(a)
    gs, ts, ps = [], [], []
    for i in range(m):
        p, gg = ar.ha(a[i], b[i])
        gs.append(gg)
        ps.append(p)
        ts.append(g.OR(a[i], b[i]))
    # fold carry-in into position 0
    if c != 0:
        gs[0] = g.OR(gs[0], g.AND(ts[0], c))
    G, T = list(gs), list(ts)
    for lv in _prefix_pairs(m, kind):
        nG, nT = list(G), list(T)
        for i, j in lv:
            nG[i] = g.OR(G[i], g.AND(T[i], G[j]))
            nT[i] = g.AND(T[i], T[j])
        G, T = nG, nT
    carries = [c] + G[:-1]
    for i in range(m):
        out.append(g.XOR(ps[i], carries[i]))
    return out, G[-1]


def add2_arrival(ar, a, b, cin, slack, cout_crit=False):
    """Prefix adder built for the actual arrival times of the input bits.

    Non-prefix groups [l..r] are built depth-optimally (DP over the split point);
    each prefix carry C[i] = G[0..i] picks the cheapest split C[m] o grp[m+1..i]
    whose depth stays within (min achievable output depth + slack)."""
    g = ar.g
    D = g.depth
    m = len(a)
    gs, ts, ps = [], [], []
    for i in range(m):
        p, gg = ar.ha(a[i], b[i])
        gs.append(gg)
        ps.append(p)
        ts.append(g.OR(a[i], b[i]))
    if cin != 0:
        gs[0] = g.OR(gs[0], g.AND(ts[0], cin))
    plan = {}

    def dp(l, r):
        if (l, r) in plan:
            return plan[(l, r)]
        if l == r:
            res = (D(gs[l]), D(ts[l]), None, 0)
        else:
            best = None
            for k in range(l, r):
                gh, th, _, ch = dp(k + 1, r)
                gl, tl, _, cl = dp(l, k)
                gd = max(gh + 1, th + 2, gl + 2)
                td = max(th, tl) + 1
                key = (gd, td, ch + cl)
                if best is None or key < best[0]:
                    best = (key, k)
            (gd, td, c), k = best
            res = (gd, td, k, c + 3)
        plan[(l, r)] = res
        return res

    built = {}

    def build(l, r):
        if (l, r) in built:
            return built[(l, r)]
        if l == r:
            res = (gs[l], ts[l])
        else:
            k = dp(l, r)[2]
            Gh, Th = build(k + 1, r)
            Gl, Tl = build(l, k)
            res = (g.OR(Gh, g.AND(Th, Gl)), g.AND(Th, Tl))
        built[(l, r)] = res
        return res

    def est(l, r):
        """ANDs still needed to build grp(l..r) per plan (ignoring sharing inside)."""
        if l == r or (l, r) in built:
            return 0
        k = dp(l, r)[2]
        return 3 + est(k + 1, r) + est(l, k)

    # minimal achievable carry depths (ripple from exact prefixes)
    cmin = []
    for i in range(m):
        best = dp(0, i)[0]
        for k in range(i):
            gh, th, _, _ = dp(k + 1, i)
            best = min(best, max(gh + 1, th + 2, cmin[k] + 2))
        cmin.append(best)
    outd = [max(D(ps[i]), cmin[i - 1] if i else D(cin)) + 2 for i in range(m)]
    target = max(max(outd), cmin[-1]) + slack
    if cout_crit:
        target = cmin[-1] + slack
    C = []
    Cd = []
    for i in range(m):
        bound = target - 2 if i < m - 1 else target
        if cout_crit and i == m - 1:
            bound = cmin[-1]
        opts = []
        for k in range(-1, i):
            if k < 0:
                d = dp(0, i)[0]
                cost = est(0, i)
            else:
                gh, th, _, _ = dp(k + 1, i)
                d = max(gh + 1, th + 2, Cd[k] + 2)
                cost = 2 + est(k + 1, i)
            opts.append((d > bound, cost if d <= bound else d, d, -k, k))
        _, _, _, _, k = min(opts)
        if k < 0:
            Gc = build(0, i)[0]
        else:
            Gh, Th = build(k + 1, i)
            Gc = g.OR(Gh, g.AND(Th, C[k]))
        C.append(Gc)
        Cd.append(D(Gc))
    carries = [cin] + C[:-1]
    out = [g.XOR(ps[i], carries[i]) for i in range(m)]
    return out, C[-1]


ADDERS = ["ripple", "sklansky", "ks", "bk", "hyb4-sklansky", "hyb6-bk", "arr0", "arr1", "arr2", "arr4", "arr8"]
TREES = ["tdm", "dadda", "wallace", "array"]


# ---------------------------------------------------------------------------
# multipliers
# ---------------------------------------------------------------------------
def build_mult(n, signed, pp="and", tree="tdm", adder="sklansky", fa_mode="area"):
    g = AIG(2 * n)
    ar = Arith(g, fa_mode)
    A = g.inputs[:n]
    B = g.inputs[n:]
    W = 2 * n
    h = BitHeap(ar, W)
    if pp == "and":
        for i in range(n):
            for j in range(n):
                neg = signed and ((i == n - 1) != (j == n - 1))
                h.add(g.AND(A[i], B[j]), i + j, neg)
    elif pp == "booth":
        # multiplier B recoded radix-4; A extended to signed w bits
        if signed:
            Aext = A + [A[-1]]                      # n+1 bits, sign-extended
            Bext = lambda k: 0 if k < 0 else (B[k] if k < n else B[-1])
            ngroups = (n + 1) // 2
        else:
            Aext = A + [0, 0]                       # n+2 bits (2A needs n+1, plus sign)
            Bext = lambda k: B[k] if 0 <= k < n else 0
            ngroups = n // 2 + 1
        w = len(Aext)
        for gi in range(ngroups):
            b2, b1, b0 = Bext(2 * gi + 1), Bext(2 * gi), Bext(2 * gi - 1)
            if b2 == 0 and b1 == 0 and b0 == 0:
                continue
            one = g.XOR(b1, b0)
            two = g.OR(g.AND(b2, g.AND(b1 ^ 1, b0 ^ 1)), g.AND(b2 ^ 1, g.AND(b1, b0)))
            neg = b2
            for j in range(w):
                aj = Aext[j]
                aj1 = Aext[j - 1] if j > 0 else 0
                sel = g.OR(g.AND(one, aj), g.AND(two, aj1))
                bit = g.XOR(sel, neg)
                h.add(bit, 2 * gi + j, neg=(j == w - 1))
            h.add(neg, 2 * gi)
    else:
        raise ValueError(pp)
    h.compress(tree)
    return g, h.finish(adder)


def build_square(n, tree="tdm", adder="sklansky", fa_mode="area", fold=True):
    g = AIG(n)
    ar = Arith(g, fa_mode)
    X = g.inputs
    W = 2 * n
    h = BitHeap(ar, W)
    if fold:
        for i in range(n):
            h.add(X[i], 2 * i)
            for j in range(i + 1, n):
                h.add(g.AND(X[i], X[j]), i + j + 1)
    else:
        for i in range(n):
            for j in range(n):
                h.add(g.AND(X[i], X[j]), i + j)
    h.compress(tree)
    return g, h.finish(adder)


# ---------------------------------------------------------------------------
# division
# ---------------------------------------------------------------------------
def build_div(n, adder="ripple", fa_mode="area"):
    g = AIG(2 * n)
    ar = Arith(g, fa_mode)
    A = g.inputs[:n]
    B = g.inputs[n:]
    Q = [0] * n
    R = []  # current partial remainder bits (LSB first)
    for i in range(n - 1, -1, -1):
        Rp = [A[i]] + R            # (R << 1) | a_i ; value < 2^{n-i}
        w = n - i
        Rp = (Rp + [0] * w)[:w]
        hi = B[w:]                 # B bits that must be zero for q_i = 1
        nb = [b ^ 1 for b in B[:w]]
        diff, cout = add2(ar, Rp, nb, 1, adder)
        q = cout
        if hi:
            q = g.AND(q, g.AND_n([b ^ 1 for b in hi]))
        Q[i] = q
        if i > 0:
            # new remainder < B and < 2^w ; keep w bits
            R = [g.MUX(q, diff[k], Rp[k]) for k in range(w)]
    return g, Q


def build_div_nz(n, adder="ripple", fa_mode="area"):
    """Restoring division where 'B high bits zero' masks are prefix-shared OR chains."""
    g = AIG(2 * n)
    ar = Arith(g, fa_mode)
    A = g.inputs[:n]
    B = g.inputs[n:]
    # zhi[w] = AND of !B[k] for k >= w
    zhi = [1] * (n + 1)
    for w in range(n - 1, -1, -1):
        zhi[w] = g.AND(zhi[w + 1], B[w] ^ 1)
    Q = [0] * n
    R = []
    for i in range(n - 1, -1, -1):
        w = n - i
        Rp = ([A[i]] + R + [0] * w)[:w]
        nb = [b ^ 1 for b in B[:w]]
        diff, cout = add2(ar, Rp, nb, 1, adder)
        q = g.AND(cout, zhi[w]) if w < n else cout
        Q[i] = q
        if i > 0:
            R = [g.MUX(q, diff[k], Rp[k]) for k in range(w)]
    return g, Q


# ---------------------------------------------------------------------------
# integer square root
# ---------------------------------------------------------------------------
def build_isqrt(n, adder="ripple", fa_mode="area"):
    assert n % 2 == 0
    m = n // 2
    g = AIG(n)
    ar = Arith(g, fa_mode)
    X = g.inputs
    Q = []          # MSB-first collected; we keep LSB-first list q_lsb
    qbits = []      # LSB first
    R = []
    Rmax = 0
    for i in range(m - 1, -1, -1):
        Rp = [X[2 * i], X[2 * i + 1]] + R
        Rpmax = 4 * Rmax + 3
        S = [1, 0] + qbits           # 4Q + 1
        w = max(Rpmax.bit_length(), len(S))
        Rp = (Rp + [0] * w)[:w]
        S = (S + [0] * w)[:w]
        diff, cout = add2(ar, Rp, [s ^ 1 for s in S], 1, adder)
        q = cout
        qbits = [q] + qbits
        k = m - i
        Rmax = min(Rpmax, 2 * ((1 << k) - 1))
        if i > 0:
            wr = Rmax.bit_length()
            R = [g.MUX(q, diff[t], Rp[t]) for t in range(wr)]
    return g, qbits


def build_isqrt_thermo(n):
    """q = #{k >= 1 : X >= k^2}; binary bits from the thermometer code."""
    g = AIG(n)
    X = g.inputs
    m = n // 2
    K = (1 << m) - 1
    memo = {}

    def ge(c, top):
        """X[0..top] >= c (c < 2^{top+1}) as a literal, recursive on MSB."""
        key = (c & ((1 << (top + 1)) - 1), top)
        if key in memo:
            return memo[key]
        c = key[0]
        if c == 0:
            r = 1
        elif top < 0:
            r = 0
        else:
            bit = (c >> top) & 1
            rest = ge(c & ((1 << top) - 1), top - 1)
            if bit:
                r = g.AND(X[top], rest)
            else:
                r = g.OR(X[top], rest)
        memo[key] = r
        return r

    t = [1] + [ge(k * k, n - 1) for k in range(1, K + 1)] + [0]
    out = []
    for j in range(m):
        terms = []
        for k in range(1, K + 1):
            if (k >> j) & 1 and not ((k - 1) >> j) & 1:
                # start of a run of k with bit j set: run is [k, k + 2^j - 1]
                end = k + (1 << j)
                terms.append(g.AND(t[k], t[end] ^ 1) if end <= K else t[k])
        out.append(g.OR_n(terms))
    return g, out


# ---------------------------------------------------------------------------
# higher-radix digit recurrences (all digit candidates in parallel)
# ---------------------------------------------------------------------------
def thermo_to_bin(g, t, K, nbits):
    """t[k] = [value >= k] for k=0..K+1 (t[0]=1, t[K+1]=0); binary of the value."""
    out = []
    for j in range(nbits):
        terms = []
        for k in range(1, K + 1):
            if (k >> j) & 1 and not ((k - 1) >> j) & 1:
                end = k + (1 << j)
                terms.append(g.AND(t[k], t[end] ^ 1) if end <= K else t[k])
        out.append(g.OR_n(terms))
    return out


def onehot_select(g, t, K, cands, width):
    """cands[j] valid when value == j; t thermometer as above."""
    out = []
    sels = [g.AND(t[j], t[j + 1] ^ 1) if j < K else t[j] for j in range(K + 1)]
    for b in range(width):
        out.append(g.OR_n([g.AND(sels[j], cands[j][b]) for j in range(K + 1)]))
    return out


def build_div_radix(n, k, adder="arrc0", madder="arr0", fa_mode="area", sel="onehot",
                    first=None, mode="pre", tree="dadda"):
    """Restoring division, radix 2^k: each digit compares R' against all j*B (j < 2^k)
    in parallel.  mode='pre': multiples j*B precomputed once (balanced bit heaps) and a
    2-row subtract per candidate; mode='heap': every candidate R' - j*B is its own bit heap
    on B truncated to the live width (B >= 2^w kills all candidates of that digit).
    first: size of the leading digit group (default n % k or k)."""
    g = AIG(2 * n)
    ar = Arith(g, fa_mode)
    A = g.inputs[:n]
    B = g.inputs[n:]
    zhi = [1] * (n + 1)                   # zhi[w] = (B >> w) == 0
    for w in range(n - 1, -1, -1):
        zhi[w] = g.AND(zhi[w + 1], B[w] ^ 1)
    kmax = max(k, first or 0)
    WM = n + kmax
    M = {}
    if mode == "pre":
        for j in range(1, (1 << k)):
            h = BitHeap(ar, WM)
            for e in range(k):
                if (j >> e) & 1:
                    for t, lit in enumerate(B):
                        h.add(lit, t + e)
            h.compress(tree)
            M[j] = h.finish(madder) if j & (j - 1) else ([0] * (j.bit_length() - 1) + B + [0] * WM)[:WM]
    Q = [0] * n
    R = []
    i = n
    f0 = first or (n % k or k)
    while i > 0:
        kk = min(f0, i) if i == n else min(k, i)
        lo = i - kk
        Kk = (1 << kk) - 1
        w = n - lo
        Rp = (A[lo:i] + R + [0] * w)[:w]
        t = [1]
        D = [Rp]
        for j in range(1, Kk + 1):
            if mode == "pre" and j in M and i != n:
                Wc = max(w, WM)
                ra = (Rp + [0] * Wc)[:Wc]
                nb = [x ^ 1 for x in (M[j] + [0] * Wc)[:Wc]]
                diff, cout = add2(ar, ra, nb, 1, adder)
                ge = cout
            else:
                W = w + kk + 1
                h = BitHeap(ar, W)
                for tt, lit in enumerate(Rp):
                    h.add(lit, tt)
                for e in range(kk):
                    if (j >> e) & 1:
                        for tt in range(w):
                            h.add(B[tt], tt + e, neg=True)
                h.compress(tree)
                diff = h.finish(adder)
                ge = g.AND(diff[W - 1] ^ 1, zhi[w]) if w < n else diff[W - 1] ^ 1
            t.append(ge)
            D.append(diff[:w])
        t.append(0)
        qd = thermo_to_bin(g, t, Kk, kk)
        for bb in range(kk):
            Q[lo + bb] = qd[bb]
        if lo > 0:
            R = onehot_select(g, t, Kk, D, w)
        i = lo
    return g, Q


def build_isqrt_radix(n, k, adder="arrc0", tree="dadda", fa_mode="area", first=None):
    """Digit-by-digit isqrt, radix 2^k: candidate d needs R' >= d*(Q*2^(k+1) + d);
    each candidate is a small bit heap (R' minus shifted copies of Q minus d^2)."""
    g = AIG(n)
    ar = Arith(g, fa_mode)
    X = g.inputs
    m = n // 2
    qbits = []           # LSB first, current Q
    R = []
    Rmax = 0
    pos = m              # digits remaining (in result bits)
    first = first or (m % k or k)
    while pos > 0:
        kk = min(first, pos) if pos == m else min(k, pos)
        lo = pos - kk
        Kk = (1 << kk) - 1
        Rp = X[2 * lo:2 * pos] + R
        Rpmax = Rmax * (4 ** kk) + 4 ** kk - 1
        qprev = (1 << len(qbits)) - 1
        Smax = Kk * (qprev * (1 << (kk + 1)) + Kk)
        W = max(Rpmax.bit_length(), Smax.bit_length()) + 1
        nb = len(qbits) + kk
        newQmax = (1 << nb) - 1
        Rmax_new = min(Rpmax, 2 * newQmax)
        wr = Rmax_new.bit_length()
        t = [1]
        D = [(Rp + [0] * wr)[:wr]]
        for d in range(1, Kk + 1):
            h = BitHeap(ar, W)
            for b, lit in enumerate(Rp):
                h.add(lit, b)
            for e in range(kk):
                if (d >> e) & 1:
                    for b, lit in enumerate(qbits):
                        h.add(lit, b + e + kk + 1, neg=True)
            h.add_const(-d * d)
            h.compress(tree)
            res = h.finish(adder)
            t.append(res[W - 1] ^ 1)
            D.append(res[:wr])
        t.append(0)
        qd = thermo_to_bin(g, t, Kk, kk)
        qbits = qd + qbits
        if lo > 0:
            R = onehot_select(g, t, Kk, D, wr)
        Rmax = Rmax_new
        pos = lo
    return g, qbits


class ConstCmp:
    """Balanced comparators of the input word against constants, shared by memo."""

    def __init__(self, g, X):
        self.g, self.X = g, X
        self.m = {}

    def eq(self, lo, hi, c):
        key = ("eq", lo, hi, c)
        if key not in self.m:
            g = self.g
            if lo == hi:
                r = self.X[lo] if c & 1 else self.X[lo] ^ 1
            else:
                mid = (lo + hi) // 2
                r = g.AND(self.eq(mid + 1, hi, c >> (mid + 1 - lo)), self.eq(lo, mid, c & ((1 << (mid + 1 - lo)) - 1)))
            self.m[key] = r
        return self.m[key]

    def ge(self, lo, hi, c):
        nb = hi - lo + 1
        if c <= 0:
            return 1
        if c >= (1 << nb):
            return 0
        key = ("ge", lo, hi, c)
        if key not in self.m:
            g = self.g
            if lo == hi:
                r = self.X[lo]
            else:
                mid = (lo + hi) // 2
                sh = mid + 1 - lo
                cH, cL = c >> sh, c & ((1 << sh) - 1)
                r = g.OR(self.ge(mid + 1, hi, cH + 1), g.AND(self.eq(mid + 1, hi, cH), self.ge(lo, mid, cL)))
            self.m[key] = r
        return self.m[key]


def build_isqrt_thermo_bal(n):
    g = AIG(n)
    cc = ConstCmp(g, g.inputs)
    m = n // 2
    K = (1 << m) - 1
    t = [1] + [cc.ge(0, n - 1, k * k) for k in range(1, K + 1)] + [0]
    return g, thermo_to_bin(g, t, K, m)


def build_isqrt_mux(n):
    """q_j = [X >= (2*Qhi+1)^2 4^j] selected by a mux tree on the already-known high bits;
    the comparators are balanced constant comparators (shared)."""
    g = AIG(n)
    cc = ConstCmp(g, g.inputs)
    m = n // 2
    q = []   # MSB first
    for j in range(m - 1, -1, -1):
        nh = len(q)
        leaves = []
        for hv in range(1 << nh):
            leaves.append(cc.ge(0, n - 1, ((2 * hv + 1) ** 2) << (2 * j)))
        # mux tree: select leaves[Qhi] with Qhi bits q (MSB first)
        level = leaves
        for bit in reversed(q):  # LSB of Qhi first
            level = [g.MUX(bit, level[2 * i + 1], level[2 * i]) for i in range(len(level) // 2)]
        q.append(level[0])
    return g, list(reversed(q))



# ---------------------------------------------------------------------------
# benches and variants
# ---------------------------------------------------------------------------
def bench_spec(b):
    i = int(b[2:])
    if 255 <= i <= 259:
        n = i - 251
        return dict(kind="umul", n=n, nin=2 * n, nout=2 * n, f=lambda x, n=n: (x & ((1 << n) - 1)) * (x >> n))
    if 260 <= i <= 264:
        n = i - 256
        def f(x, n=n):
            m = (1 << n) - 1
            a, b = x & m, (x >> n) & m
            a -= (a >> (n - 1)) << n
            b -= (b >> (n - 1)) << n
            return (a * b) & ((1 << 2 * n) - 1)
        return dict(kind="smul", n=n, nin=2 * n, nout=2 * n, f=f)
    if 265 <= i <= 269:
        n = i - 261
        def f(x, n=n):
            m = (1 << n) - 1
            a, b = x & m, x >> n
            return a // b if b else m
        return dict(kind="div", n=n, nin=2 * n, nout=n, f=f)
    if 270 <= i <= 274:
        n = 8 + 2 * (i - 270)
        return dict(kind="sq", n=n, nin=n, nout=2 * n, f=lambda x: x * x)
    if 275 <= i <= 279:
        n = 8 + 2 * (i - 275)
        return dict(kind="isqrt", n=n, nin=n, nout=n // 2, f=isqrt)
    raise ValueError(b)


def variants(spec):
    k, n = spec["kind"], spec["n"]
    vs = []
    if k in ("umul", "smul"):
        signed = k == "smul"
        for pp in ("and", "booth"):
            for tree in TREES:
                for adder in ADDERS:
                    for fm in ("area", "depth"):
                        if fm == "depth" and tree not in ("tdm", "dadda"):
                            continue
                        name = f"{pp}-{tree}-{adder}-{fm}"
                        vs.append((name, lambda pp=pp, tree=tree, adder=adder, fm=fm:
                                   build_mult(n, signed, pp, tree, adder, fm)))
    elif k == "sq":
        for tree in TREES:
            for adder in ADDERS:
                for fm in ("area", "depth"):
                    if fm == "depth" and tree not in ("tdm", "dadda"):
                        continue
                    vs.append((f"sqfold-{tree}-{adder}-{fm}",
                               lambda tree=tree, adder=adder, fm=fm: build_square(n, tree, adder, fm)))
    elif k == "div":
        for rk in (1, 2, 3, 4):
            if rk > n:
                continue
            for adder in ("arrc0", "arrc2", "arr0", "ripple", "sklansky"):
                for mode in ("pre", "heap"):
                    for first in [None] + sorted({min(n, rk + 1), min(n, rk + 2), n // 2}):
                        if first is not None and first <= rk:
                            continue
                        fs = f"-f{first}" if first else ""
                        vs.append((f"radix{1 << rk}{fs}-{mode}-{adder}",
                                   lambda rk=rk, adder=adder, mode=mode, first=first:
                                   build_div_radix(n, rk, adder, mode=mode, first=first)))
        for adder in ADDERS:
            for fm in ("area", "depth"):
                vs.append((f"restore-{adder}-{fm}", lambda adder=adder, fm=fm: build_div(n, adder, fm)))
                vs.append((f"restorez-{adder}-{fm}", lambda adder=adder, fm=fm: build_div_nz(n, adder, fm)))
    elif k == "isqrt":
        for adder in ADDERS:
            for fm in ("area", "depth"):
                vs.append((f"digit-{adder}-{fm}", lambda adder=adder, fm=fm: build_isqrt(n, adder, fm)))
        if n <= 14:
            vs.append(("thermo", lambda: build_isqrt_thermo(n)))
        vs.append(("thermobal", lambda: build_isqrt_thermo_bal(n)))
        vs.append(("cmpmux", lambda: build_isqrt_mux(n)))
        m = n // 2
        for rk in (1, 2, 3):
            for adder in ("arrc0", "arrc2", "arr0", "ripple"):
                for tree in ("dadda", "tdm"):
                    for first in [None] + sorted({min(m, rk + 1), min(m, rk + 2), m // 2, m // 2 + 1}):
                        if first is not None and first <= rk:
                            continue
                        fs = f"-f{first}" if first else ""
                        vs.append((f"radix{1 << rk}{fs}-{tree}-{adder}",
                                   lambda rk=rk, adder=adder, tree=tree, first=first:
                                   build_isqrt_radix(n, rk, adder, tree, first=first)))
    return vs


_REF = {}


def check(bench, spec, g, outs):
    if bench not in _REF:
        _REF[bench] = reference_columns(spec["f"], spec["nin"], spec["nout"])
    return g.simulate(outs) == _REF[bench]


def ref_from_py(bench, spec):
    """Cross-check the local spec against ref/exNNN.py (sampled)."""
    import runpy
    f = runpy.run_path(str(ROOT / "ref" / f"{bench}.py"))["f"]
    step = max(1, (1 << spec["nin"]) // 4096)
    for x in range(0, 1 << spec["nin"], step):
        assert f(x) == spec["f"](x), (bench, x)
    for x in range(min(1 << spec["nin"], 4096)):
        assert f(x) == spec["f"](x), (bench, x)


def gen_bench(args):
    bench, out, verify, only, pareto, polish = args
    cands = []
    spec = bench_spec(bench)
    ref_from_py(bench, spec)
    outdir = Path(out)
    outdir.mkdir(parents=True, exist_ok=True)
    res = []
    seen = {}
    for name, fn in variants(spec):
        if only and not any(o in name for o in only):
            continue
        t0 = time.time()
        g, outs = fn()
        if not check(bench, spec, g, outs):
            res.append((bench, name, "SIMFAIL", 0, 0))
            continue
        path = outdir / f"{bench}_{name}.aig"
        ands, lev = g.write(str(path), outs)
        sec = time.time() - t0
        key = (ands, lev)
        if key in seen:   # structurally same size/depth as an earlier variant: skip dup
            path.unlink()
            res.append((bench, name, "dup:" + seen[key], ands, lev))
            continue
        seen[key] = name
        cands.append((name, path, ands, lev, sec))
    # keep only the (depth, ands) Pareto front; the rest is deleted, not registered
    front, best = [], None
    for c in sorted(cands, key=lambda c: (c[3], c[2])):
        if best is None or c[2] < best:
            front.append(c)
            best = c[2]
    keep = {c[0] for c in front} if pareto else {c[0] for c in cands}
    if polish:
        from intarith_polish import polish_front
        extra = polish_front(front, outdir, bench)
        cands += extra
        keep |= {c[0] for c in extra}
    # seeds deeper than the deepest VBS depth can never score (the GPU stage only relaxes
    # depth upward); drop them unless nothing shallower exists
    from intarith_polish import vbs_max_depth
    dmax = vbs_max_depth(bench)
    kept = [c for c in cands if c[0] in keep]
    always = set()
    for group in (kept, [c for c in kept if "+" not in c[0]]):
        if group:
            always.add(min(group, key=lambda c: (c[3], c[2]))[0])
    keep = {c[0] for c in kept if c[3] <= dmax or c[0] in always}
    for name, path, ands, lev, sec in cands:
        if name not in keep:
            path.unlink()
            res.append((bench, name, "dominated", ands, lev))
            continue
        status = "gen"
        if verify:
            r = subprocess.run([sys.executable, str(ROOT / "scripts/verify_seed.py"), bench, str(path),
                                "--src", f"intarith/{name}", "--gen-seconds", f"{sec:.3f}"],
                               capture_output=True, text=True)
            status = r.stdout.strip().split("\t")[2] if r.stdout else "verify-error"
        res.append((bench, name, status, ands, lev))
    return res


ALL = [f"ex{i}" for i in range(255, 280)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", default=str(ROOT / "seeds/intarith"))
    p.add_argument("--benches", nargs="*", default=ALL)
    p.add_argument("--only", nargs="*", default=None, help="substring filter on variant names")
    p.add_argument("--no-verify", action="store_true")
    p.add_argument("--no-polish", action="store_true", help="skip the ABC post-pass variants")
    p.add_argument("--all", action="store_true", help="keep/register all variants, not only the Pareto front")
    p.add_argument("--jobs", type=int, default=8)
    a = p.parse_args()
    os.nice(10) if os.nice(0) < 10 else None
    jobs = [(b, a.out, not a.no_verify, a.only, not a.all, not a.no_polish) for b in a.benches]
    with ProcessPoolExecutor(min(a.jobs, 8)) as ex:
        for res in ex.map(gen_bench, jobs):
            for r in res:
                print("\t".join(map(str, r)), flush=True)


if __name__ == "__main__":
    main()
