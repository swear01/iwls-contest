#!/usr/bin/env python3
"""isqrt AIG generators (ex275..ex279: n=8..16 inputs, m=n/2 outputs, LSB first).

Architectures:
  thermo   : shared constant-threshold comparators T_t = [X >= t^2]; r_k = OR of runs (T_a & ~T_b).
  range    : each root-interval [a^2, b^2-1] encoded directly by a prefix-split range test
             (compressed: common prefix of a^2 and b^2-1 tested once, two one-sided tails).
  msbcorr  : adaptive top-bit partition of X (split cube on next MSB until the root spread
             over the cube <= S); per leaf a constant estimate + (S-1) low-bit correction
             comparators; output bits are flat sel & f(corr).  variant u<h> = uniform h-bit cut.
  hilo     : high j root bits = isqrt(X>>2(m-j)) via thermo on top 2j input bits only (cheap);
             low m-j bits from decoded high root one-hot x per-segment thresholds.
Usage: python3 sqrt.py n arch variant out.aig
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from math import isqrt

from aiglib import AIG


class Gen:
    def __init__(self, n):
        self.n, self.m = n, n // 2
        self.g = AIG(n)
        self.x = self.g.inputs
        self.memo = {}

    # comparators on bit slice [lo,hi) of X against constant c (slice value)
    def cmp(self, kind, lo, hi, c):
        key = (kind, lo, hi, c)
        if key in self.memo:
            return self.memo[key]
        g, w = self.g, hi - lo
        if kind == "ge":
            if c <= 0:
                r = 1
            elif c >= (1 << w):
                r = 0
            elif w == 1:
                r = self.x[lo]
            else:
                mid = lo + w // 2
                ch, cl = c >> (mid - lo), c & ((1 << (mid - lo)) - 1)
                r = g.OR(
                    self.cmp("gt", mid, hi, ch),
                    g.AND(self.cmp("eq", mid, hi, ch), self.cmp("ge", lo, mid, cl)),
                )
        elif kind == "gt":
            r = self.cmp("ge", lo, hi, c + 1)
        elif kind == "le":
            r = self.cmp("ge", lo, hi, c + 1) ^ 1
        else:  # eq
            if c < 0 or c >= (1 << w):
                r = 0
            else:
                r = g.AND_n(
                    [self.x[lo + i] ^ (0 if (c >> i) & 1 else 1) for i in range(w)]
                )
        self.memo[key] = r
        return r

    def ge(self, C, lo=0):
        return self.cmp("ge", lo, self.n, C >> lo) if C >= 0 else 1

    def inrange(self, A, B):
        """A <= X <= B, compressed via common prefix."""
        n, g = self.n, self.g
        if A > B:
            return 0
        if B >= (1 << n) - 1:
            return self.ge(A)
        d = (A ^ B).bit_length()  # bits [d,n) common
        pre = self.cmp("eq", d, n, A >> d) if d < n else 1
        if d == 0:
            return pre
        msk = (1 << (d - 1)) - 1
        top = d - 1  # A has 0 here, B has 1
        lowA = self.cmp("ge", 0, top, A & msk) if top > 0 else 1
        lowB = self.cmp("le", 0, top, B & msk) if top > 0 else 1
        mid = g.OR(g.AND(self.x[top] ^ 1, lowA), g.AND(self.x[top], lowB))
        return g.AND(pre, mid)

    # ---------------- architectures ----------------
    def thermo(self, nin=None, m=None):
        n = self.n if nin is None else nin
        m = self.m if m is None else m
        sh = self.n - n
        T = {t: self.ge((t * t) << sh) for t in range(1, 1 << m)}
        T[1 << m] = 0
        T[0] = 1
        out = []
        for k in range(m):
            terms = []
            for a in range(1 << k, 1 << m, 1 << (k + 1)):
                terms.append(self.g.AND(T[a], T[a + (1 << k)] ^ 1))
            out.append(self.g.OR_n(terms))
        return out

    def rng(self):
        m = self.m
        out = []
        for k in range(m):
            terms = []
            for a in range(1 << k, 1 << m, 1 << (k + 1)):
                b = a + (1 << k)
                terms.append(self.inrange(a * a, b * b - 1))
            out.append(self.g.OR_n(terms))
        return out

    def leaves_adaptive(self, S):
        n = self.n
        res = []

        def rec(pfx, plen):
            lo = pfx << (n - plen)
            hi = lo + (1 << (n - plen)) - 1
            rl, rh = isqrt(lo), isqrt(hi)
            if rh - rl <= S - 1 or plen == n:
                res.append((pfx, plen, rl, rh))
            else:
                rec(pfx * 2, plen + 1)
                rec(pfx * 2 + 1, plen + 1)

        rec(0, 0)
        return res

    def leaves_uniform(self, h):
        n = self.n
        res = []
        for p in range(1 << h):
            lo = p << (n - h)
            hi = lo + (1 << (n - h)) - 1
            res.append((p, h, isqrt(lo), isqrt(hi)))
        return res

    def msbcorr(self, leaves):
        n, m, g = self.n, self.m, self.g
        terms = [[] for _ in range(m)]
        for pfx, plen, rl, rh in leaves:
            sel = self.cmp("eq", n - plen, n, pfx) if plen else 1
            # corrections c_i = [X >= (rl+i)^2], i=1..rh-rl ; only low bits matter
            base = pfx << (n - plen)
            cs = [
                self.cmp("ge", 0, n - plen, (rl + i) ** 2 - base) if n - plen else 1
                for i in range(1, rh - rl + 1)
            ]
            th = [1] + cs + [0]
            for k in range(m):
                # bit k of rl + count
                fk = []
                for j in range(len(th) - 1):
                    if ((rl + j) >> k) & 1:
                        fk.append(g.AND(th[j], th[j + 1] ^ 1))
                f = g.OR_n(fk)
                if f:
                    terms[k].append(g.AND(sel, f))
        return [g.OR_n(t) for t in terms]

    def hilo(self, j):
        _n, m, g = self.n, self.m, self.g
        s = m - j
        # high root bits: isqrt(X >> 2s), only top 2j inputs
        Th = {t: self.ge((t * t) << (2 * s)) for t in range(1, 1 << j)}
        Th[0], Th[1 << j] = 1, 0
        hi = []
        for k in range(j):
            terms = [
                g.AND(Th[a], Th[a + (1 << k)] ^ 1)
                for a in range(1 << k, 1 << j, 1 << (k + 1))
            ]
            hi.append(g.OR_n(terms))
        lo_terms = [[] for _ in range(s)]
        for v in range(1 << j):
            sel = g.AND(Th[v], Th[v + 1] ^ 1) if v else (Th[1] ^ 1)
            base = v << s
            th = [1] + [self.ge((base + t) ** 2) for t in range(1, 1 << s)] + [0]
            for k in range(s):
                fk = [
                    g.AND(th[t], th[t + 1] ^ 1) for t in range(1 << s) if (t >> k) & 1
                ]
                f = g.OR_n(fk)
                if f:
                    lo_terms[k].append(g.AND(sel, f))
        return [g.OR_n(t) for t in lo_terms] + hi


def build(n, arch, var):
    G = Gen(n)
    if arch == "thermo":
        outs = G.thermo()
    elif arch == "range":
        outs = G.rng()
    elif arch == "msbcorr":
        if var.startswith("u"):
            outs = G.msbcorr(G.leaves_uniform(int(var[1:])))
        else:
            outs = G.msbcorr(G.leaves_adaptive(int(var[1:])))
    elif arch == "hilo":
        outs = G.hilo(int(var[1:]))
    else:
        raise SystemExit("bad arch")
    return G, outs


def selftest(G, outs):
    n = G.n
    sim = G.g.simulate(outs)
    for X in range(1 << n):
        r = isqrt(X)
        for k, v in enumerate(sim):
            if ((v >> X) & 1) != ((r >> k) & 1):
                return False
    return True


if __name__ == "__main__":
    n, arch, var, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    G, outs = build(n, arch, var)
    if not selftest(G, outs):
        raise SystemExit("selftest FAIL")
    a, d = G.g.write(out, outs)
    print(a, d)
