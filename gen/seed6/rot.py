#!/usr/bin/env python3
"""ex290-ex294 alternative architectures (seed6/rot).  Portable: uses gen/aiglib.py and ref/exNNN.py.
usage: python3 rot.py OUTDIR [bench ...]   -> writes OUTDIR/<bench>_<arch>.aig, prints bench arch ands depth
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import heapq
import importlib.util
import os

from aiglib import AIG

REF = Path(os.environ.get("IWLS_REF", ROOT / "ref"))
ROT = {
    "ex290": (12, 8, "pair"),
    "ex291": (13, 9, "pair"),
    "ex292": (14, 10, "pair"),
    "ex293": (15, 11, "rot"),
    "ex294": (16, 12, "rot"),
}


class G(AIG):
    def lv(self, l):
        return self.level[l >> 1]

    def AND_t(self, lits):
        h = []
        for i, l in enumerate(lits):
            if l == 0:
                return 0
            if l != 1:
                heapq.heappush(h, (self.lv(l), i, l))
        if not h:
            return 1
        k = len(lits)
        while len(h) > 1:
            _, _, a = heapq.heappop(h)
            _, _, b = heapq.heappop(h)
            r = self.AND(a, b)
            k += 1
            heapq.heappush(h, (self.lv(r), k, r))
        return h[0][2]

    def OR_t(self, lits):
        return self.AND_t([l ^ 1 for l in lits]) ^ 1

    def MUX(self, s, t, e):
        if t == e:
            return t
        if t == 0:
            return self.AND(s ^ 1, e)
        if e == 0:
            return self.AND(s, t)
        if t == 1:
            return self.OR(s, e)
        if e == 1:
            return self.OR(s ^ 1, t)
        if t == (e ^ 1):
            return self.XOR(s, e)
        return self.OR(self.AND(s, t), self.AND(s ^ 1, e))


def barrel(g, bases, sgn, W, sbits, order, canon=lambda p: p):
    """out[k] = W(bases[k] + sgn*s), s = sum sbits[b]<<b; binary mux stages in `order`."""
    memo = {}

    def H(p, k):
        if k == len(order):
            return W(p)
        key = (canon(p), k)
        if key not in memo:
            b = order[k]
            memo[key] = g.MUX(sbits[b], H(p + sgn * (1 << b), k + 1), H(p, k + 1))
        return memo[key]

    return [H(p, 0) for p in bases]


def predec(g, a, b):
    return [g.AND(a if v & 1 else a ^ 1, b if v & 2 else b ^ 1) for v in range(4)]


def radix4(g, bases, sgn, W, digits, order, canon=lambda p: p):
    """digits[d] = one-hot list of 4 (weight 4**d). One-hot AND-OR 4:1 per stage."""
    memo = {}

    def H(p, k):
        if k == len(order):
            return W(p)
        key = (canon(p), k)
        if key not in memo:
            d = order[k]
            terms = [
                g.AND(digits[d][v], H(p + sgn * v * (4**d), k + 1)) for v in range(4)
            ]
            memo[key] = g.OR_t(terms)
        return memo[key]

    return [H(p, 0) for p in bases]


def add(g, a, b, cin=0, width=None):
    """ripple a+b(+cin); returns len(a)+1 bits (carry out) unless width given."""
    s, c = [], cin
    for x, y in zip(a, b):
        s.append(g.XOR(g.XOR(x, y), c))
        c = g.OR(g.AND(x, y), g.AND(c, g.OR(x, y)))
    s.append(c)
    return s[:width] if width else s


def add_cla(g, a, b, cin=0, width=None):
    """carry-lookahead a+b(+cin): every carry is a flat timing-driven AND/OR of g/p terms."""
    G_ = [g.AND(x, y) for x, y in zip(a, b)]
    P_ = [g.XOR(x, y) for x, y in zip(a, b)]
    Pc = [g.OR(x, y) for x, y in zip(a, b)]
    c = [cin]
    for i in range(len(a)):
        terms = [g.AND_t([G_[j]] + Pc[j + 1 : i + 1]) for j in range(i + 1)]
        if cin:
            terms.append(g.AND_t([cin] + Pc[: i + 1]))
        c.append(g.OR_t(terms))
    s = [g.XOR(P_[i], c[i]) for i in range(len(a))] + [c[-1]]
    return s[:width] if width else s


def build(bench, arch):
    n, hl, mode = ROT[bench]
    g = G(n)
    x = g.inputs
    lo, hi = x[0:4], x[hl : hl + 4]
    lh = [g.XOR(lo[b], hi[b]) for b in range(4)]
    I = list(range(n))
    rot = mode == "rot"
    if rot:
        z = lambda t: x[t % n]
        cz = lambda p: p % n
    else:
        z = lambda t: x[t % n] if 0 <= t < 2 * n else 0
        cz = lambda p: p
    a, _, var = arch.partition("_")
    order = [0, 1, 2, 3] if var != "rev" else [3, 2, 1, 0]
    if a == "barrel":  # control: three independent binary barrels
        L = barrel(g, [i + n for i in I], -1, z, lo, order, cz)
        R = barrel(g, I, +1, z, hi, order, cz)
        C = barrel(g, [i + n for i in I], -1, z, lh, order, cz)
        LR = [g.XOR(L[i], R[i]) for i in I]
    elif (
        a == "pdec"
    ):  # shared 2-bit predecode; lh predecode built from lo/hi predecodes (no XOR)
        dlo = [predec(g, lo[0], lo[1]), predec(g, lo[2], lo[3])]
        dhi = [predec(g, hi[0], hi[1]), predec(g, hi[2], hi[3])]
        if var == "xd":  # lh decoded from XOR bits instead
            dlh = [predec(g, lh[0], lh[1]), predec(g, lh[2], lh[3])]
        else:
            dlh = [
                [
                    g.OR_t([g.AND(dlo[d][u], dhi[d][u ^ v]) for u in range(4)])
                    for v in range(4)
                ]
                for d in range(2)
            ]
        o2 = [0, 1] if var != "rev" else [1, 0]
        L = radix4(g, [i + n for i in I], -1, z, dlo, o2, cz)
        R = radix4(g, I, +1, z, dhi, o2, cz)
        C = radix4(g, [i + n for i in I], -1, z, dlh, o2, cz)
        LR = [g.XOR(L[i], R[i]) for i in I]
    elif (
        a == "xorfirst"
    ):  # L^R = Y(i+n-lo), Y(t) = z(t) ^ z(t-n+lo+hi): XOR before the lo-shift
        S = (add_cla if var in ("cla", "clarev") else add)(g, lo, hi)  # 5 bits, 0..30
        if rot and n == 16:
            S = S[:4]
        T = list(range(n - 15, 2 * n))
        sh = barrel(
            g,
            [t - n for t in T],
            +1,
            z,
            S,
            list(range(len(S)))
            if var not in ("rev", "clarev")
            else list(range(len(S)))[::-1],
            cz,
        )
        Ymap = {t: g.XOR(z(t), v) for t, v in zip(T, sh)}
        Y = lambda t: Ymap[t]
        LR = barrel(g, [i + n for i in I], -1, Y, lo, order, cz)
        C = barrel(g, [i + n for i in I], -1, z, lh, order, cz)
    elif (
        a == "mixed"
    ):  # binary barrels for L,R; shared-predecode radix-4 for C (lh decode from lo/hi one-hots)
        dlo = [predec(g, lo[0], lo[1]), predec(g, lo[2], lo[3])]
        dhi = [predec(g, hi[0], hi[1]), predec(g, hi[2], hi[3])]
        dlh = [
            [
                g.OR_t([g.AND(dlo[d][u], dhi[d][u ^ v]) for u in range(4)])
                for v in range(4)
            ]
            for d in range(2)
        ]
        L = radix4(g, [i + n for i in I], -1, z, dlo, [0, 1], cz)
        R = barrel(g, I, +1, z, hi, order, cz)
        C = barrel(g, [i + n for i in I], -1, z, lh, order, cz)
        LR = [g.XOR(L[i], R[i]) for i in I]
    elif a == "cdelta":  # rot only: C = rot(L, lh-lo); R independent
        assert rot
        L = barrel(g, [i + n for i in I], -1, z, lo, order, cz)
        R = barrel(g, I, +1, z, hi, order, cz)
        nlo = [l ^ 1 for l in lo]
        D = (
            add(g, lh, nlo, cin=1, width=4) if n == 16 else add(g, lh, nlo)
        )  # n=15: lh+15-lo in 0..30
        Lw = lambda p: L[p % n]
        C = barrel(g, [i + n for i in I], -1, Lw, D, list(range(len(D))), cz)
        LR = [g.XOR(L[i], R[i]) for i in I]
    elif a == "lroot":  # rot only: R and C both derived from L (one x-shifter)
        assert rot
        L = barrel(g, [i + n for i in I], -1, z, lo, order, cz)
        Lw = lambda p: L[p % n]
        S = add(g, lo, hi)
        if n == 16:
            S = S[:4]
        R = barrel(g, I, +1, Lw, S, list(range(len(S))), cz)
        nlo = [l ^ 1 for l in lo]
        D = add(g, lh, nlo, cin=1, width=4) if n == 16 else add(g, lh, nlo)
        C = barrel(g, [i + n for i in I], -1, Lw, D, list(range(len(D))), cz)
        LR = [g.XOR(L[i], R[i]) for i in I]
    else:
        raise ValueError(arch)
    q = [g.OR(LR[i], C[i]) for i in I]
    return g, [g.XOR(q[i], g.AND(q[(i + 1) % n] ^ 1, q[(i + 2) % n])) for i in I]


def check_sim(bench, g, outs):
    spec = importlib.util.spec_from_file_location(bench, REF / f"{bench}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    n = ROT[bench][0]
    sim = g.simulate(outs)
    for xv in range(1 << n):
        y = m.f(xv)
        for j in range(n):
            if ((sim[j] >> xv) & 1) != ((y >> j) & 1):
                raise AssertionError(f"{bench} mismatch x={xv} out={j}")


ARCHS = [
    "xorfirst_cla",
    "xorfirst_clarev",
    "mixed",
    "barrel",
    "barrel_rev",
    "pdec",
    "pdec_rev",
    "pdec_xd",
    "xorfirst",
    "xorfirst_rev",
    "cdelta",
    "lroot",
]

if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    archs = os.environ.get("ARCHS", ",".join(ARCHS)).split(",")
    for bench in sys.argv[2:] or list(ROT):
        for arch in archs:
            try:
                g, outs = build(bench, arch)
            except AssertionError:
                continue
            check_sim(bench, g, outs)
            p = out / f"{bench}_{arch}.aig"
            ands, depth = g.write(p, outs)
            print(bench, arch, ands, depth, flush=True)
