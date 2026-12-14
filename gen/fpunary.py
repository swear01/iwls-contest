#!/usr/bin/env python3
"""Semantic seed generator for 16-bit unary float functions (ex200-ex239).

Architecture ("core + exponent/special table"):
    x = (s, e, m).  r = R(e) is a small residue/window index derived from the exponent.
    Core(m, r) -> (c_lo[M], c_hi[h]) : the output significand bits and a small exponent
                  offset (carry / normalisation), derived from the function on a
                  reference binade per residue class.
    Fe(s, e, c_hi, z, t) -> (s_out, e_out[E], selC, selN) : exponent arithmetic, range
                  saturation (inf/0), NaN/inf classes; z = (m != 0), t = optional
                  m-threshold features for boundary binades.
    m_out = selC & c_lo  (| selN on the NaN payload bit).
Both Core and Fe are *derived sub-domain tables* synthesized by ABC (recorded in the variant
name), or arithmetic (squarer) where noted.  Every circuit is checked bit-exact against
ref/exNNN.py on all 65536 inputs before registration.

    python3 gen/fpunary.py --out seeds/fpunary [--bench ex211 ...] [--quick]
"""
import argparse
import itertools
import math
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiglib import AIG  # noqa: E402
import fpunary_abc as fa  # noqa: E402
import fpunary_model as fm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
POWER_K = {"recip": 1, "sq": 1, "sqrt": 2, "rsq": 1, "rsqrt": 2, "cube": 1, "cbrt": 3, "rcube": 1, "rcbrt": 3}


# --------------------------------------------------------------------------- decomposition
class Decomp:
    """Derived tables for one bench.  Fields:
    E, M, bias, nanm, k : format and residue modulus
    rtab[e] -> r        : residue index (0..k-1)
    core[r][m] -> c     : integer, low M bits = significand field, high bits = c_hi
    h                   : number of c_hi bits
    thr                 : list of m thresholds (feature t_i = m >= thr_i)
    fe[key] -> (s_out, e_out, selC, selN) with key = (s, e, chi, z, t...)
    """


def power_decomp(bench):
    fmt, fn = fm.bench_info(bench)
    E, M, bias, nanm = fm.FMTS[fmt]
    k = POWER_K[fn]
    F = fm.ref_table(bench)
    mm, em = (1 << M) - 1, (1 << E) - 1
    d = Decomp()
    d.bench, d.fn, d.fmt, d.E, d.M, d.bias, d.nanm, d.k = bench, fn, fmt, E, M, bias, nanm, k
    d.rtab = [(e - bias) % k for e in range(1 << E)]
    d.core = []
    for rr in range(k):
        eref = bias + rr
        vals = [F[(eref << M) | m] & 0x7FFF for m in range(1 << M)]
        emin = min(v >> M for v in vals)
        d.core.append([v - (emin << M) for v in vals])
    d.h = max(c >> M for row in d.core for c in row).bit_length()
    d.thr = []
    while True:
        conf = fe_table(d, F)
        if isinstance(conf, dict):
            d.fe = conf
            return d
        # boundary binade: output changes inside one key -> add a threshold feature on m
        s, e, chi, z = conf[:4]
        ms = [m for m in range(1 << M) if (d.core[d.rtab[e]][m] >> M) == chi and (m != 0) == z]
        outs = [F[(s << 15) | (e << M) | m] for m in ms]
        cut = next(i for i in range(1, len(ms)) if outs[i] != outs[i - 1])
        assert all(o == outs[cut] for o in outs[cut:]), "non-threshold boundary"
        d.thr.append(ms[cut])


def fe_table(d, F):
    E, M, nanm = d.E, d.M, d.nanm
    mm, em = (1 << M) - 1, (1 << E) - 1
    keys = {}
    for x in range(1 << 16):
        s, e, m = x >> 15, (x >> M) & em, x & mm
        c = d.core[d.rtab[e]][m]
        y = F[x]
        key = (s, e, c >> M, int(m != 0)) + tuple(int(m >= t) for t in d.thr)
        cls = set()
        if (y & mm) == (c & mm):
            cls.add("C")
        if (y & mm) == 0:
            cls.add("Z")
        if (y & mm) == nanm:
            cls.add("N")
        val = (y >> 15, (y >> M) & em)
        if key in keys:
            v0, c0 = keys[key]
            if v0 != val or not (c0 & cls):
                return key
            keys[key] = (v0, c0 & cls)
        else:
            if not cls:
                raise RuntimeError(f"{d.bench}: output {y:#x} at x={x:#x} not representable")
            keys[key] = (val, cls)
    out = {}
    for key, ((so, eo), cls) in keys.items():
        sel = "C" if "C" in cls else ("Z" if "Z" in cls else "N")
        out[key] = (so, eo, int(sel == "C"), int(sel == "N"))
    return out


# --------------------------------------------------------------------------- window decomposition
def window_decomp(bench, odd=None):
    """Exponent-window decomposition for transcendental functions.
    Every (s, e) binade is classified as constant (K), identity (I), z-only (NaN/inf binade)
    or live (G).  Live binades must be distinct in the low b exponent bits, so the core is a
    table of (m, e[0:b], [s]) -> output word; odd functions share one core for both signs."""
    fmt, fn = fm.bench_info(bench)
    E, M, bias, nanm = fm.FMTS[fmt]
    F = fm.ref_table(bench)
    em = (1 << E) - 1
    if odd is None:
        odd = all(F[x | 0x8000] == F[x] ^ 0x8000 for x in range(1 << 15) if ((x >> M) & em) != em)
    d = Decomp()
    d.bench, d.fn, d.fmt, d.E, d.M, d.bias, d.nanm, d.odd = bench, fn, fmt, E, M, bias, nanm, odd
    d.cls = {}
    live = []
    for s in (0, 1):
        for e in range(1 << E):
            xs = [(s << 15) | (e << M) | m for m in range(1 << M)]
            ys = [F[x] for x in xs]
            if len(set(ys)) == 1:
                d.cls[(s, e)] = ("K", ys[0], ys[0])
            elif ys == xs:
                d.cls[(s, e)] = ("I",)
            elif len(set(ys[1:])) == 1:
                d.cls[(s, e)] = ("K", ys[0], ys[1])  # value for z=0, z=1
            else:
                d.cls[(s, e)] = ("G",)
                live.append((s, e))
    d.sdep = (not odd) and len(set(s for s, e in live)) > 1
    es = sorted(set(e for s, e in live))
    d.b = next(b for b in range(E + 1) if len(set(e % (1 << b) for e in es)) == len(es))
    d.live = live
    # core table over (m, e_low, [s]) -> 16-bit word (odd: bit 15 = sign flip relative to s)
    d.core = {}
    for s, e in live:
        if odd and s == 1:
            continue
        for m in range(1 << M):
            y = F[(s << 15) | (e << M) | m]
            d.core[(m, e % (1 << d.b), s if d.sdep else 0)] = y
    return d


def window_core_cols(d):
    M, b = d.M, d.b
    n = M + b + (1 if d.sdep else 0)
    keys = sorted(d.core)

    def fn(x):
        m = x & ((1 << M) - 1)
        el = (x >> M) & ((1 << b) - 1)
        s = (x >> (M + b)) & 1 if d.sdep else 0
        v = d.core.get((m, el, s))
        if v is None:  # don't care: reuse a neighbouring live binade
            for el2 in sorted(range(1 << b), key=lambda q: abs(q - el)):
                for s2 in (s, 1 - s):
                    v = d.core.get((m, el2, s2))
                    if v is not None:
                        return v
        return v

    return cols_from(fn, n, 16), n


def window_fe_cols(d):
    """Inputs e[E], s, z.  Outputs K[16], selC, selI."""
    E = d.E

    def fn(x):
        e = x & ((1 << E) - 1)
        s = (x >> E) & 1
        z = (x >> (E + 1)) & 1
        c = d.cls[(s, e)]
        if c[0] == "K":
            return c[1 + z]
        if c[0] == "I":
            return 1 << 17
        return 1 << 16

    return cols_from(fn, E + 2, 18), E + 2


def build_window(d, core_script, fe_script, mode="ser", T=60):
    E, M = d.E, d.M
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M:M + E], x[15]
    cc, n = window_core_cols(d)
    cin = list(m) + list(e[:d.b]) + ([s] if d.sdep else [])
    if core_script.startswith("bip"):  # bipXY: x0 = binade bits + X top mantissa bits, x1 = Y bits
        a0m, a1 = int(core_script[3]), int(core_script[4])
        sc = {"": "sop", "b": "bal", "m": "mux"}[core_script[5:]]
        vals = [sum(((cc[j] >> v) & 1) << j for j in range(16)) for v in range(1 << n)]
        core = (bipartite_core(g, vals, n, cin, n - M + a0m, a1, sc, T) + [0] * 16)[:16]
    else:
        core = fa.table(g, cc, n, cin, core_script, T)
    z = g.OR_n(m)
    fc, nf = window_fe_cols(d)
    fe = fa.table(g, fc, nf, list(e) + [s, z], fe_script, T)
    K, selc, seli = fe[:16], fe[16], fe[17]
    outs = []
    for j in range(16):
        cj = core[j]
        if j == 15 and d.odd:
            cj = g.XOR(s, core[15])
        outs.append(g.OR(g.OR(g.AND(selc, cj), g.AND(seli, x[j])), K[j]))
    return g, outs


# --------------------------------------------------------------------------- arithmetic primitives
def ripple_add(g, a, b, cin=0):
    """a, b: equal-length bit lists (LSB first).  Returns sum bits (same length), carry out."""
    out = []
    c = cin
    for x, y in zip(a, b):
        t = g.XOR(x, y)
        out.append(g.XOR(t, c))
        c = g.OR(g.AND(x, y), g.AND(t, c))
    return out, c


def prefix_add(g, a, b, cin=0):
    """Kogge-Stone style parallel-prefix adder (shallow)."""
    n = len(a)
    G = [g.AND(x, y) for x, y in zip(a, b)]
    P = [g.XOR(x, y) for x, y in zip(a, b)]
    # fold carry-in into bit 0 generate
    G0 = list(G)
    G0[0] = g.OR(G[0], g.AND(P[0], cin))
    Gs, Ps = list(G0), list(P)
    d = 1
    while d < n:
        nG, nP = list(Gs), list(Ps)
        for i in range(d, n):
            nG[i] = g.OR(Gs[i], g.AND(Ps[i], Gs[i - d]))
            nP[i] = g.AND(Ps[i], Ps[i - d])
        Gs, Ps = nG, nP
        d *= 2
    out = [g.XOR(P[0], cin)] + [g.XOR(P[i], Gs[i - 1]) for i in range(1, n)]
    return out, Gs[n - 1]


def const_bits(v, n):
    return [(v >> i) & 1 for i in range(n)]


def shl_var(g, bits, sh, width):
    """Barrel shift left of `bits` by unsigned sh (list of select bits), keep `width` bits."""
    cur = list(bits) + [0] * (width - len(bits))
    cur = cur[:width]
    for k, sb in enumerate(sh):
        amt = 1 << k
        cur = [g.MUX(sb, cur[i - amt] if i - amt >= 0 else 0, cur[i]) for i in range(width)]
    return cur


def eq_const(g, bits, v):
    return g.AND_n([b if (v >> i) & 1 else b ^ 1 for i, b in enumerate(bits)])


def full_add(g, a, b, c):
    t = g.XOR(a, b)
    return g.XOR(t, c), g.OR(g.AND(a, b), g.AND(t, c))


def add3(g, a, b, c, adder="prefix"):
    """a + b + c mod 2^W via one carry-save layer and a final adder."""
    W = len(a)
    sm, cy = [], [0]
    for i in range(W):
        s_, c_ = full_add(g, a[i], b[i], c[i])
        sm.append(s_)
        cy.append(c_)
    add = ripple_add if adder == "ripple" else prefix_add
    r, _ = add(g, sm, cy[:W])
    return r


def bipartite_core(g, vals, n, inputs, a0, a1, script="sop", T=60, adder="prefix"):
    """Table c(v) over n inputs (MSB part x0 = top a0 bits, x1 = next a1, x2 = rest) realised as
    T1(x0, x1) + T2(x0, x2) + corr(v)  (mod 2^W), with T2 the per-segment mean offset along x2 and
    corr >= 0 the small residual (exact by construction)."""
    a2 = n - a0 - a1
    W = max(vals).bit_length() + 1
    T1, T2 = {}, {}
    for x0 in range(1 << a0):
        for x2 in range(1 << a2):
            dv = [vals[(x0 << (a1 + a2)) | (x1 << a2) | x2] - vals[(x0 << (a1 + a2)) | (x1 << a2)] for x1 in range(1 << a1)]
            T2[(x0, x2)] = round(sum(dv) / len(dv))
        for x1 in range(1 << a1):
            T1[(x0, x1)] = min(vals[(x0 << (a1 + a2)) | (x1 << a2) | x2] - T2[(x0, x2)] for x2 in range(1 << a2))
    corr = [vals[v] - T1[(v >> (a1 + a2), (v >> a2) & ((1 << a1) - 1))] - T2[(v >> (a1 + a2), v & ((1 << a2) - 1))]
            for v in range(1 << n)]
    mask = (1 << W) - 1
    x2b, x1b, x0b = inputs[:a2], inputs[a2:a2 + a1], inputs[a2 + a1:n]
    t1 = fa.table(g, cols_from(lambda v: T1[(v >> a1, v & ((1 << a1) - 1))] & mask, a0 + a1, W), a0 + a1, x1b + x0b, script, T)
    t2 = fa.table(g, cols_from(lambda v: T2[(v >> a2, v & ((1 << a2) - 1))] & mask, a0 + a2, W), a0 + a2, x2b + x0b, script, T)
    nb = max(max(corr), 1).bit_length()
    cr = fa.table(g, cols_from(lambda v: corr[v], n, nb), n, inputs[:n], script, T)
    return add3(g, t1, t2, cr + [0] * (W - nb), adder)


def reduce_columns(g, cols, adder="prefix"):
    """Dadda-style reduction of a bit-matrix (cols[w] = bits of weight 2^w) to one sum."""
    cols = [list(c) for c in cols]
    W = len(cols)
    while max(len(c) for c in cols) > 2:
        new = [[] for _ in range(W + 1)]
        for w in range(W):
            c = cols[w]
            i = 0
            while len(c) - i >= 3:
                s_, cy = full_add(g, c[i], c[i + 1], c[i + 2])
                new[w].append(s_)
                new[w + 1].append(cy)
                i += 3
            if len(c) - i == 2 and len(c) > 2:
                t = g.XOR(c[i], c[i + 1])
                new[w].append(t)
                new[w + 1].append(g.AND(c[i], c[i + 1]))
                i += 2
            new[w].extend(c[i:])
        cols = new[:W]
    a = [c[0] if len(c) > 0 else 0 for c in cols]
    b = [c[1] if len(c) > 1 else 0 for c in cols]
    add = ripple_add if adder == "ripple" else prefix_add
    r, _ = add(g, a, b)
    return r


def square_core(g, d, m, adder="prefix"):
    """x^2 significand core: P = (2^M + m)^2, n = P >= 2^(2M+1), sig = RNE(P / 2^(M+n));
    returns bits of c = sig + (n - 1) * 2^M  (low M bits + c_hi), matching the derived table."""
    M = d.M
    S = list(m) + [1]
    n_ = M + 1
    W = 2 * n_
    cols = [[] for _ in range(W)]
    for i in range(n_):
        cols[2 * i].append(S[i])
        for j in range(i + 1, n_):
            cols[i + j + 1].append(g.AND(S[i], S[j]))
    P = reduce_columns(g, cols, adder)
    nrm = P[W - 1]
    # sticky below the round bit: P mod 2^k == 0  <=>  S mod 2^ceil(k/2) == 0
    def sticky(k):
        return g.OR_n(S[:(k + 1) // 2])
    res = []
    for nv in (0, 1):
        sh = M + nv
        top = P[sh:sh + M + 2]
        rb = P[sh - 1]
        st = sticky(sh - 1)
        inc = g.AND(rb, g.OR(st, top[0]))
        sig, _ = (ripple_add if adder == "ripple" else prefix_add)(g, top, [0] * len(top), inc)
        res.append(sig)
    sig = [g.MUX(nrm, a, b) for a, b in zip(res[1], res[0])]
    # c = sig + (n - 1) * 2^M : low M bits = sig[:M]; high = sig[M:] + n - 1
    hi = sig[M:]
    hb = d.h
    hiw = hi + [0] * max(0, hb + 1 - len(hi))
    adj = [nrm ^ 1] * len(hiw)  # n - 1 = 0 or -1 (all ones)
    hsum, _ = ripple_add(g, hiw, adj)
    return sig[:M] + hsum[:hb]


def smooth_table(g, vals, n, nout, inputs, script="sop", T=60):
    """Table of a smooth integer function: 'bipXY[b|d|m][r]' -> bipartite + correction, else ABC
    table.  The optional trailing 'r' selects a ripple final adder (smaller, deeper)."""
    if script.startswith("bip"):
        a0, a1 = int(script[3]), int(script[4])
        mod = script[5:].replace("r", "")
        sc = {"": "sop", "b": "bal", "d": "deep", "m": "mux"}[mod]
        adder = "ripple" if "r" in script[5:] else "prefix"
        return (bipartite_core(g, vals, n, inputs, a0, a1, sc, T, adder) + [0] * nout)[:nout]
    return fa.table(g, cols_from(lambda v: vals[v], n, nout), n, inputs, script, T)


# --------------------------------------------------------------------------- exp2 (semantic)
def build_exp2(bench, tab_script="sop", fe_script="sop", adder="ripple", T=60, k=0, btab="split"):
    """2^x.  For p = e - bias in [-k, PA]: X = |x| as fixed point with M+k fraction bits
    (barrel shifter), I = integer part, f = fraction; mantissa/carry = T(s ? -f : f) where
    T is the 2^frac table on M+k bits (derived from the reference); exponent =
    bias + I + c (s=0) or bias - I - [f != 0] + c (s=1); result 0 when that exponent <= 0.
    Binades p in [PB, -k-1] (tiny |x|) use per-binade m-tables ('split') or one joint
    (m, e_low, s) table ('joint').  Remaining binades are constants/NaN via Fe(e, s, z)."""
    fmt, fn = fm.bench_info(bench)
    E, M, bias, nanm = fm.FMTS[fmt]
    F = fm.ref_table(bench)
    em, mm = (1 << E) - 1, (1 << M) - 1
    PA = max(p for p in range(0, 10) if any(F[((bias + p) << M) | m] not in (0x7F80, 0x7C00) for m in range(1 << M)))
    live = [e_ for s_ in (0, 1) for e_ in range(em)
            if e_ < bias and len(set(F[(s_ << 15) | (e_ << M) | m] for m in range(1 << M))) > 1]
    PB = min(live) - bias
    FB = M + k
    # derive T on the fraction grid from every input in region A
    Tt = {}
    for s_ in (0, 1):
        for p in range(-k, PA + 1):
            for mv in range(1 << M):
                X = (((1 << M) | mv) << (p + k))  # fixed point, FB fraction bits
                I, fr = X >> FB, X & ((1 << FB) - 1)
                G = fr if s_ == 0 else (-fr) % (1 << FB)
                base = bias + I if s_ == 0 else bias - I - (1 if fr else 0)
                y = F[(s_ << 15) | ((bias + p) << M) | mv]
                if base <= 0:
                    assert y == 0, hex(y)
                    continue
                c = ((y >> M) & em) - base
                assert y >> 15 == 0 and c in (0, 1), (s_, p, mv, hex(y), base)
                v = (y & mm) | (c << M)
                assert Tt.setdefault(G, v) == v, ("T conflict", G)
    keys = sorted(Tt)

    def fT(G):
        if G in Tt:
            return Tt[G]
        # don't care: copy the nearest defined grid point
        import bisect
        i = bisect.bisect_left(keys, G)
        cand = [keys[j] for j in (i - 1, i) if 0 <= j < len(keys)]
        return Tt[min(cand, key=lambda q: abs(q - G))]

    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M:M + E], x[15]
    add = ripple_add if adder == "ripple" else prefix_add
    nb = (PA + k).bit_length()
    off = (-(bias - k)) % (1 << nb)
    tbits, _ = add(g, e[:nb], const_bits(off, nb)) if nb else ([], 0)
    S = shl_var(g, m + [1], tbits, M + 1 + PA + k)
    f, I = S[:FB], S[FB:]
    nz = g.OR_n(f)
    fx = [g.XOR(bb, s) for bb in f]
    gneg, _ = add(g, fx, [0] * FB, s)
    tout = smooth_table(g, [fT(v) for v in range(1 << FB)], FB, M + 1, gneg, tab_script, T)
    mantA, cT = tout[:M], tout[M]
    W = E + 2
    Ix = [g.XOR(bb, s) for bb in I] + [s] * (W - len(I))
    # bias + (s ? ~I : I) + (s & ~nz) + c  ->  two carry-ins: fold c via a second add
    e1, _ = add(g, Ix, const_bits(bias, W), g.AND(s, nz ^ 1))
    expA, _ = add(g, e1, [0] * W, cT)
    underA = g.OR(expA[W - 1], g.AND_n([bb ^ 1 for bb in expA[:W - 1]]))
    # tiny binades
    bsl = list(range(PB, -k))
    outB = [0] * (M + 1)
    if bsl:
        b = next(b for b in range(E + 1) if len(set((bias + p) % (1 << b) for p in bsl)) == len(bsl))
        tabB = {}
        for s_ in (0, 1):
            for p in bsl:
                for mv in range(1 << M):
                    y = F[(s_ << 15) | ((bias + p) << M) | mv]
                    eo = (y >> M) & em
                    assert y >> 15 == 0 and eo in (bias - 1, bias), (hex(y), p)
                    tabB[(mv, (bias + p) % (1 << b), s_)] = (y & mm) | ((eo - bias + 1) << M)
        if btab == "joint":
            def fB(v):
                mv, el, s_ = v & mm, (v >> M) & ((1 << b) - 1), v >> (M + b)
                r = tabB.get((mv, el, s_))
                return r if r is not None else tabB[(mv, (bias + bsl[0]) % (1 << b), s_)]
            nB = M + b + 1
            outB = fa.table(g, cols_from(fB, nB, M + 1), nB, m + e[:b] + [s], tab_script, T)
        else:
            for s_ in (0, 1):
                for p in bsl:
                    el = (bias + p) % (1 << b)
                    tb = fa.table(g, cols_from(lambda v: tabB[(v, el, s_)], M, M + 1), M, m,
                                  "sop" if tab_script.startswith("bip") else tab_script, T)
                    sel = g.AND(eq_const(g, e[:b], el), s if s_ else s ^ 1)
                    outB = [g.OR(o, g.AND(sel, t)) for o, t in zip(outB, tb)]
    mantB, ebB = outB[:M], outB[M]

    def fK(v):
        e_, s_, z = v & em, (v >> E) & 1, v >> (E + 1)
        p = e_ - bias
        if e_ != em and -k <= p <= PA:
            return 1 << 16
        if e_ != em and PB <= p < -k:
            return 1 << 17
        ys = [F[(s_ << 15) | (e_ << M) | mv] for mv in range(1 << M)]
        assert len(set(ys[1:])) == 1
        return ys[z]

    fe = fa.table(g, cols_from(fK, E + 2, 18), E + 2, e + [s, g.OR_n(m)], fe_script, T)
    K, selA, selB = fe[:16], fe[16], fe[17]
    selA = g.AND(selA, underA ^ 1)
    expBv = [g.MUX(ebB, (bias >> i) & 1, ((bias - 1) >> i) & 1) for i in range(E)]
    outs = []
    for j in range(15):
        a = mantA[j] if j < M else expA[j - M]
        bb = mantB[j] if j < M else expBv[j - M]
        outs.append(g.OR(g.OR(g.AND(selA, a), g.AND(selB, bb)), K[j]))
    outs.append(K[15])
    return g, outs


# --------------------------------------------------------------------------- log (semantic)
LOGK = {"ln": math.log(2), "log2": 1.0, "log10": math.log10(2)}
LOGF = {"ln": math.log, "log2": math.log2, "log10": math.log10}


def normalize(g, u, n_stage):
    """Leading-one normalisation of bit list u (LSB first): shift left until the MSB is 1,
    in n_stage binary stages (max shift 2^n_stage - 1).  Returns (shifted bits, shift bits LSB first)."""
    W = len(u)
    cur = list(u)
    sh = []
    for k in reversed(range(n_stage)):
        amt = 1 << k
        zero = g.AND_n([b ^ 1 for b in cur[W - amt:]])
        cur = [g.MUX(zero, cur[i - amt] if i - amt >= 0 else 0, cur[i]) for i in range(W)]
        sh.append(zero)
    return cur, sh[::-1]


def build_log(bench, tab_script="sop", fe_script="sop", adder="ripple", T=60, small="fx", guard=2, ptab="arith", qtrim=0):
    """log_b(x) = p*K + L(m), p = e - bias, L(m) = log_b(1.m).  V = floor-ish((p*K + L) 2^Q)
    in fixed point (log2: concatenation; ln/log10: p*Kq from a constant table/adder), |R| via
    one's complement for negative p, then leading-one normalisation + round-half-up on the
    floored value (exact: no ties for irrational results).  small='tab' uses per-binade
    m-tables for p in {0, -1}; 'fx' keeps them in the fixed-point path with more bits.
    qtrim shaves Q (fraction bits): the datapath width is the dominant area cost, and the
    default Q carries slack over the M+1-pmin bits that exact rounding actually needs."""
    fmt, fn = fm.bench_info(bench)
    E, M, bias, nanm = fm.FMTS[fmt]
    F = fm.ref_table(bench)
    em, mm = (1 << E) - 1, (1 << M) - 1
    K, LF = LOGK[fn], LOGF[fn]
    main_p = [p for p in range(1 - bias, em - bias) if small == "fx" or p not in (0, -1)]
    # leading-one positions of |R| over the main region
    pos = []
    for p in main_p:
        for mv in range(1 << M):
            v = abs(LF((1 + mv / (1 << M)) * 2.0 ** p))
            if v > 0:
                pos.append(math.floor(math.log2(v)))
    pmin, pmax = min(pos), max(pos)
    pabs = max(abs(p) for p in main_p)
    Q = M + 1 - pmin + guard + (0 if fn == "log2" else pabs.bit_length())
    if fn != "log2":
        Q = max(Q - qtrim, M + 1 - pmin + 1)
    Lq = [math.floor(LF(1 + mv / (1 << M)) * 2 ** Q) for mv in range(1 << M)]
    exactK = fn == "log2"
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M:M + E], x[15]
    add = ripple_add if adder == "ripple" else prefix_add
    Wi = pmax + 2  # integer bits incl. sign
    W = Wi + Q
    if exactK:
        pb, _ = add(g, e + [0], const_bits((-bias) % (1 << (E + 1)), E + 1))  # p, E+1 bits signed
        lt = smooth_table(g, Lq, M, Q, m, tab_script, T)
        V = lt + pb + [pb[-1]] * (W - Q - len(pb))
        V = V[:W]
    else:
        Kq = round(K * 2 ** Q)
        if ptab == "table":
            Pt = [((ev - bias) * Kq) % (1 << W) for ev in range(1 << E)]
            P = fa.table(g, cols_from(lambda v: Pt[v], E, W), E, e, "sop" if tab_script.startswith("bip") else tab_script, T)
        else:  # shift-add of the signed p by the constant (plain binary: a NAF signed-digit
            # expansion was measured worse, because each negative term needs W XORs)
            pb, _ = add(g, e + [0], const_bits((-bias) % (1 << (E + 1)), E + 1))
            pext = pb + [pb[-1]] * (W - len(pb))
            P = [0] * W
            for i in range(Q + 2):
                if (Kq >> i) & 1:
                    sh = [0] * i + pext[:W - i]
                    P, _ = add(g, P, sh)
        lt = smooth_table(g, Lq, M, Q, m, tab_script, T)
        V, _ = add(g, P, lt + [0] * (W - Q))
    neg = V[W - 1]
    U = [g.XOR(b, neg) for b in V[:W - 1]]
    # keep bits from (pmin - M - 1) .. pmax  (positions relative to the binary point)
    lo = Q + (pmin - M - 1)
    hi = Q + pmax
    u = U[lo:hi + 1]
    nst = (pmax - pmin).bit_length()
    nu, sh = normalize(g, u, nst)
    # nu[-1] is the leading one; mantissa = next M bits, round bit below
    mant = nu[-1 - M:-1]
    rb = nu[-2 - M]
    mr, cy = add(g, mant, [0] * M, rb)
    # exponent = bias + pmax - sh + cy
    WE = E + 1
    shx = [b ^ 1 for b in sh] + [1] * (WE - len(sh))
    e1, _ = add(g, const_bits(bias + pmax, WE), shx, 1)
    eo, _ = add(g, e1, [0] * WE, cy)
    outs_main = mr + eo[:E] + [neg]
    selT = []
    tabs = []
    if small == "tab":
        for p in (0, -1):
            ev = bias + p
            tb = [F[(ev << M) | mv] for mv in range(1 << M)]
            to = fa.table(g, cols_from(lambda v: tb[v], M, 16), M, m, tab_script, T)
            tabs.append((eq_const(g, e, ev), to))

    def fK(v):
        e_, s_, z = v & em, (v >> E) & 1, v >> (E + 1)
        if s_ == 0 and 0 < e_ < em and (e_ - bias in main_p) and not (e_ == bias and z == 0):
            return 1 << 16
        if s_ == 0 and small == "tab" and e_ - bias in (0, -1):
            return 0
        if s_ == 0 and e_ == bias and z == 0:
            return F[bias << M]
        ys = [F[(s_ << 15) | (e_ << M) | mv] for mv in range(1 << M)]
        assert len(set(ys[1:])) == 1, (e_, s_)
        return ys[z]

    fe = fa.table(g, cols_from(fK, E + 2, 17), E + 2, e + [s, g.OR_n(m)], fe_script, T)
    Kw, selm = fe[:16], fe[16]
    outs = []
    for j in range(16):
        o = g.OR(g.AND(selm, outs_main[j]), Kw[j])
        for sel, to in tabs:
            o = g.OR(o, g.AND(g.AND(sel, s ^ 1), to[j]))
        outs.append(o)
    return g, outs


def build_logfast(bench, tab_script="sop", fe_script="sop", adder="prefix", T=60, guard=2):
    """Shallower log_b: binades p not in {0,-1}: V = P(e) + Lq(m) with P(e) = round(p*K*2^Q) a
    table of the exponent (log2: plain concatenation), |R| by one's complement, then a
    normalisation shift sh0(e) predicted from the exponent alone (|R| in [|p|K, (|p|+1)K) so the
    leading one is known up to one position) + a 1-bit fix-up, round-half-up on the floored value.
    Binades p in {0,-1} (x in [0.5, 2)) are per-binade m-tables."""
    fmt, fn = fm.bench_info(bench)
    E, M, bias, nanm = fm.FMTS[fmt]
    F = fm.ref_table(bench)
    em, mm = (1 << E) - 1, (1 << M) - 1
    K, LF = LOGK[fn], LOGF[fn]
    main_p = [p for p in range(1 - bias, em - bias) if p not in (0, -1)]
    posr = {}
    for p in main_p:
        ps = []
        for mv in range(1 << M):
            v = abs(LF((1 + mv / (1 << M)) * 2.0 ** p))
            ps.append(math.floor(math.log2(v)))
        posr[p] = (min(ps), max(ps))
        assert max(ps) - min(ps) <= 1, (p, min(ps), max(ps))
    pmin = min(a for a, b in posr.values())
    pmax = max(b for a, b in posr.values())
    Q = M + 2 - pmin + guard
    Wi = pmax + 2
    W = Wi + Q
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M:M + E], x[15]
    add = ripple_add if adder == "ripple" else prefix_add
    Lq = [math.floor(LF(1 + mv / (1 << M)) * 2 ** Q) for mv in range(1 << M)]
    lt = fa.table(g, cols_from(lambda v: Lq[v], M, Q), M, m, tab_script, T)
    nsh = (pmax - pmin).bit_length()

    def fE(ev):
        p = ev - bias
        if p not in posr:
            return 0
        top = posr[p][1]
        sh0 = pmax - top
        return sh0 | ((bias + top) << nsh) | ((1 if p < 0 else 0) << (nsh + E))

    et = fa.table(g, cols_from(fE, E, nsh + E + 1), E, e, tab_script, T)
    sh0, E0, neg = et[:nsh], et[nsh:nsh + E], et[nsh + E]
    if fn == "log2":
        pb, _ = add(g, e + [0], const_bits((-bias) % (1 << (E + 1)), E + 1))
        V = (lt + pb + [pb[-1]] * W)[:W]
    else:
        Pt = [round((ev - bias) * K * 2 ** Q) % (1 << W) for ev in range(1 << E)]
        P = fa.table(g, cols_from(lambda v: Pt[v], E, W), E, e, "sop" if tab_script.startswith("bip") else tab_script, T)
        V, _ = add(g, P, lt + [0] * (W - Q))
    U = [g.XOR(b, neg) for b in V[:W - 1]]
    lo = Q + (pmin - M - 2)
    u = U[lo:Q + pmax + 1]
    u1 = shl_var(g, u, sh0, len(u))
    top = u1[-1]
    nu = [g.MUX(top, u1[i], u1[i - 1] if i else 0) for i in range(len(u1))]
    mant = nu[-1 - M:-1]
    rb = nu[-2 - M]
    mr, cy = add(g, mant, [0] * M, rb)
    eo, _ = add(g, E0, [top ^ 1] * E, cy)
    outs_main = mr + eo + [neg]
    tabs = []
    for p in (0, -1):
        ev = bias + p
        tb = [F[(ev << M) | mv] for mv in range(1 << M)]
        to = fa.table(g, cols_from(lambda v: tb[v], M, 16), M, m, tab_script, T)
        tabs.append((eq_const(g, e, ev), to))

    def fK(v):
        e_, s_, z = v & em, (v >> E) & 1, v >> (E + 1)
        if s_ == 0 and (e_ - bias) in posr:
            return 1 << 16
        if s_ == 0 and e_ - bias in (0, -1):
            return 0
        ys = [F[(s_ << 15) | (e_ << M) | mv] for mv in range(1 << M)]
        assert len(set(ys[1:])) == 1, (e_, s_)
        return ys[z]

    fe = fa.table(g, cols_from(fK, E + 2, 17), E + 2, e + [s, g.OR_n(m)], fe_script, T)
    Kw, selm = fe[:16], fe[16]
    outs = []
    for j in range(16):
        o = g.OR(g.AND(selm, outs_main[j]), Kw[j])
        for sel, to in tabs:
            o = g.OR(o, g.AND(g.AND(sel, s ^ 1), to[j]))
        outs.append(o)
    return g, outs


# --------------------------------------------------------------------------- exception patches
def patch_exceptions(bench, g, outs, maxexc=24):
    """Fix the few inputs where a fixed-point design disagrees with the reference (double
    rounding through binary32/binary64): out ^= [x == x_i] & diff_i.  Returns (outs, n)."""
    sim = g.simulate(outs)
    ref = ref_cols(bench)
    diff = 0
    for a, c in zip(sim, ref):
        diff |= a ^ c
    xs = [i for i in range(1 << 16) if (diff >> i) & 1]
    if not xs or len(xs) > maxexc:
        return outs, len(xs)
    x = g.inputs
    new = list(outs)
    for xi in xs:
        hit = g.AND_n([x[j] if (xi >> j) & 1 else x[j] ^ 1 for j in range(16)])
        for j in range(16):
            if ((sim[j] ^ ref[j]) >> xi) & 1:
                new[j] = g.XOR(new[j], hit)
    return new, len(xs)


# --------------------------------------------------------------------------- tables -> columns
def cols_from(fn, n, nout):
    cols = [0] * nout
    for x in range(1 << n):
        v = fn(x)
        for j in range(nout):
            if (v >> j) & 1:
                cols[j] |= 1 << x
    return cols


def core_cols(d, rbits):
    M = d.M

    def fn(x):
        m = x & ((1 << M) - 1)
        r = x >> M
        if r >= d.k:
            r = d.k - 1  # don't-care residue code
        return d.core[r][m]

    return cols_from(fn, M + rbits, M + d.h)


def fe_lookup(d, s, e, chi, z, ts):
    key = (s, e, chi, z) + ts
    v = d.fe.get(key)
    if v is not None:
        return v
    # don't care: borrow from a present key of the same binade (keeps Fe independent of chi/z)
    for chi2 in range(1 << d.h):
        for z2 in (z, 1 - z):
            for ts2 in itertools.product((0, 1), repeat=len(d.thr)):
                v = d.fe.get((s, e, chi2, z2) + ts2)
                if v is not None:
                    return v
    return (0, 0, 0, 0)


def fe_cols(d, chi_fixed=None):
    """Inputs: e[E], s, (chi[h] unless fixed), z, t[..].  Outputs: e_out[E], s_out, selC, selN."""
    E, h, nt = d.E, d.h, len(d.thr)

    def fn(x):
        e = x & ((1 << E) - 1)
        x >>= E
        s = x & 1
        x >>= 1
        if chi_fixed is None:
            chi = x & ((1 << h) - 1)
            x >>= h
        else:
            chi = chi_fixed
        z = x & 1
        x >>= 1
        ts = tuple((x >> i) & 1 for i in range(nt))
        so, eo, sc, sn = fe_lookup(d, s, e, chi, z, ts)
        return eo | (so << E) | (sc << (E + 1)) | (sn << (E + 2))

    n = E + 1 + (h if chi_fixed is None else 0) + 1 + nt
    return cols_from(fn, n, E + 3), n


# --------------------------------------------------------------------------- arithmetic helpers
def const_ge(g, bits, t):
    """bits (LSB first) as unsigned >= constant t."""
    n = len(bits)
    if t <= 0:
        return 1
    if t >= 1 << n:
        return 0
    # x >= t  <=>  not (x < t);  x < t computed MSB-first
    lt = 0  # x < t restricted to lower bits processed so far (from LSB)
    for i in range(n):
        tb = (t >> i) & 1
        xb = bits[i]
        if tb:
            lt = g.OR(xb ^ 1, g.AND(xb, lt))  # x_i=0 -> less; equal -> lower decides
        else:
            lt = g.AND(xb ^ 1, lt)
    return lt ^ 1


# --------------------------------------------------------------------------- build
def build_power(d, core_script, fe_script, mode="ser", T=30):
    E, M = d.E, d.M
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M:M + E], x[15]
    k = d.k
    rbits = (k - 1).bit_length()
    if k == 1:
        r = []
    elif k == 2:
        r = [e[0] ^ 1] if d.bias & 1 else [e[0]]  # (e - bias) mod 2
    else:
        rcols = cols_from(lambda v: d.rtab[v], E, rbits)
        r = fa.table(g, rcols, E, e, fe_script if fe_script in ("sop", "dch", "dchs", "deep") else "sop", T)
    ccols = core_cols(d, rbits)
    if core_script == "arith" and d.fn == "sq":
        core = square_core(g, d, m)
    elif core_script.startswith("bip"):  # bipXY[s][r]: bipartite split a0=X, a1=Y (+ table script)
        a0, a1 = int(core_script[3]), int(core_script[4])
        mod = core_script[5:].replace("r", "")
        sc = {"": "sop", "b": "bal", "d": "deep", "m": "mux"}[mod]
        adder = "ripple" if "r" in core_script[5:] else "prefix"
        n = M + rbits
        vals = [sum(((ccols[j] >> v) & 1) << j for j in range(len(ccols))) for v in range(1 << n)]
        core = bipartite_core(g, vals, n, list(m) + r, a0, a1, sc, T, adder)
    else:
        core = fa.table(g, ccols, M + rbits, list(m) + r, core_script, T)
    clo, chi = core[:M], core[M:M + d.h]
    z = g.OR_n(m)
    ts = [const_ge(g, m, t) for t in d.thr]
    if mode == "ser":
        cols, n = fe_cols(d)
        fe = fa.table(g, cols, n, list(e) + [s] + chi + [z] + ts, fe_script, T)
    else:  # parallel: one Fe per chi value, then select by chi
        fes = []
        for j in range(1 << d.h):
            cols, n = fe_cols(d, chi_fixed=j)
            fes.append(fa.table(g, cols, n, list(e) + [s] + [z] + ts, fe_script, T))
        fe = []
        for b in range(E + 3):
            cand = [f[b] for f in fes]
            # binary mux tree on chi
            lvl = cand
            for bit in chi:
                lvl = [g.MUX(bit, lvl[i + 1], lvl[i]) for i in range(0, len(lvl), 2)]
            fe.append(lvl[0])
    eo, so, selc, seln = fe[:E], fe[E], fe[E + 1], fe[E + 2]
    mo = [g.AND(selc, c) for c in clo]
    top = (d.nanm.bit_length() - 1)
    mo[top] = g.OR(mo[top], seln)
    outs = mo + eo + [so]
    return g, outs


def check(bench, g, outs):
    F = fm.ref_table(bench)
    sim = g.simulate(outs)
    for j in range(16):
        col = 0
        for xx in range(1 << 16):
            if (F[xx] >> j) & 1:
                col |= 1 << xx
        if col != sim[j]:
            return False
    return True


_REFCOLS = {}


def ref_cols(bench):
    if bench not in _REFCOLS:
        F = fm.ref_table(bench)
        cols = [0] * 16
        for xx, v in enumerate(F):
            for j in range(16):
                if (v >> j) & 1:
                    cols[j] |= 1 << xx
        _REFCOLS[bench] = cols
    return _REFCOLS[bench]


def check_fast(bench, g, outs):
    return g.simulate(outs) == ref_cols(bench)


def _registered():
    pts = ROOT / "seeds/points.tsv"
    if not pts.exists():
        return set()
    return {ln.split("\t")[4] for ln in pts.read_text().splitlines()[1:] if ln.count("\t") >= 4}


def write_new(g, outs, p):
    """Write AIG; returns (ands, lev, changed) - unchanged files are not re-registered."""
    tmp = Path(str(p) + ".new")
    ands, lev = g.write(tmp, outs)
    changed = not (Path(p).exists() and Path(p).read_bytes() == tmp.read_bytes())
    os.replace(tmp, p)
    return ands, lev, changed


def register(bench, path, src, secs, dry=False, changed=True):
    if dry:
        return
    if not changed and str(Path(path).resolve()) in _registered():
        return
    r = subprocess.run([sys.executable, str(ROOT / "scripts/verify_seed.py"), bench, str(path), "--src", src,
                        "--gen-seconds", f"{secs:.2f}"], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip(), flush=True)




POST = {
    "dch": "&dch; &if -K 6 -a; &mfs; &st; &dch; &if -K 6 -a; &mfs; &st; &dc2",
    "syn": "&synch2; &if -K 4 -a; &mfs; &st; &synch2; &if -K 4 -a; &mfs; &st; &dc2",
    "dg": "&st; &dch; &if -g; &st; &dch; &if -g; &st; &dch; &if -K 6 -a; &mfs; &st; &dch; &if -g; &st",
    "sg": "&st; &synch2; &if -g -K 6; &st; &b -d; &st; &dch; &if -g; &st; &dch; &if -g; &st",
}


def variants_for(bench):
    fmt, fn = fm.bench_info(bench)
    bf = fmt == "bf16"
    if fn in POWER_K:
        v = ["sop-sop-ser", "sopr-sopr-ser", "mux-sop-ser", "bal-bal-par"]
        v += ["deep-deep-ser", "deep-sop-par"] if bf else ["deep-sop-ser"]
        v += ["bip22-sop-ser", "bip23-sop-ser"] if bf else \
            ["bip33-sop-ser", "bip34-sop-ser", "bip44-sop-ser", "bip35-sop-ser", "bip34-sop-par", "bip44-sop-par"]
        if fn == "sq":
            v += ["arith-sop-ser", "arith-sop-par"]
        return ["pow/" + x for x in v]
    if fn == "exp2":
        v = [f"k{k}-{a}-{t}" for k in (2, 3) for a in ("ripple", "prefix") for t in ("sop", "bal")]
        if bf:
            v += ["k3-prefix-deep"]
        v += ["k3-prefix-bip44", "k3-prefix-bip33", "k3-prefix-bip43"]
        return ["exp2/" + x for x in v]
    if fn in LOGK:
        if fn == "log2":
            v = ["fx-ripple-arith-g0-sop", "fx-prefix-arith-g0-sop", "fx-prefix-arith-g0-bal", "tab-prefix-arith-g0-sop"]
        else:
            v = ["fx-prefix-table-g1-sop", "fx-prefix-arith-g1-sop", "tab-prefix-table-g3-sop", "tab-prefix-arith-g3-sop"]
        if not bf:
            v += ["fx-prefix-arith-g0-bip44", "fx-prefix-table-g1-bip44"]
        return ["log/" + x for x in v]
    if bf and fn in ("sin", "tan"):
        return ["win/sop-sop"]
    return ["win/sop-sop", "win/bal-sop", "win/mux-sop", "win/bip33-sop"] + ([] if bf else ["win/bip44-sop"])


def build_variant(bench, variant, T):
    fam, spec = variant.split("/")
    if fam == "pow":
        cs, fs, mode = spec.split("-")
        return build_power(power_decomp(bench), cs, fs, mode, T)
    if fam == "exp2":
        k, ad, ts = spec.split("-")
        return build_exp2(bench, ts, "sop", ad, T, k=int(k[1:]))
    if fam == "log":
        f = spec.split("-")
        if len(f) == 5:
            small, ad, pt, gd, ts = f
            qt = 0
        else:
            small, ad, pt, gd, ts, qq = f
            qt = int(qq[1:])
        return build_log(bench, ts, "sop", ad, T, small=small, guard=int(gd[1:]), ptab=pt, qtrim=qt)
    if fam == "logf":
        ad, gd, ts = spec.split("-")
        return build_logfast(bench, ts, "sop", ad, T, guard=int(gd[1:]))
    if fam == "win":
        cs, fs = spec.split("-")
        return build_window(window_decomp(bench), cs, fs, T=T)
    raise ValueError(variant)


def job(args):
    bench, variant, outdir, dry, T, posts = args
    t0 = time.time()
    try:
        g, outs = build_variant(bench, variant, T)
    except Exception as ex:  # report and continue with the other variants
        return f"{bench} {variant} BUILD FAILED: {type(ex).__name__}: {ex}"[:400]
    outs, nexc = patch_exceptions(bench, g, outs)
    if not check_fast(bench, g, outs):
        return f"{bench} {variant} SELF-CHECK FAILED ({nexc} mismatches)"
    name = variant.replace("/", "_")
    p = Path(outdir) / f"{bench}_{name}.aig"
    ands, lev, changed = write_new(g, outs, p)
    secs = time.time() - t0
    register(bench, p, f"fpunary/{variant}", secs, dry, changed)
    res = [f"{bench} {variant} and={ands} lev={lev} exc={nexc}"]
    for pn in posts:
        q = Path(outdir) / f"{bench}_{name}+{pn}.aig"
        old = q.read_bytes() if q.exists() else None
        if not fa.abc_post(p, q, POST[pn]):
            res.append(f"  +{pn} FAILED")
            continue
        a2, l2 = fa.stats(q)
        register(bench, q, f"fpunary/{variant}+{pn}", time.time() - t0, dry, old != q.read_bytes())
        res.append(f"  +{pn} and={a2} lev={l2}")
    return "\n".join(res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "seeds/fpunary"))
    ap.add_argument("--bench", nargs="*", help="default: ex200..ex239")
    ap.add_argument("--variants", nargs="*", help="default: per-family list (variants_for)")
    ap.add_argument("--posts", nargs="*", default=list(POST))
    ap.add_argument("--dry", action="store_true", help="do not register with verify_seed.py")
    ap.add_argument("-j", type=int, default=6)
    ap.add_argument("-T", type=int, default=60, help="&deepsyn seconds per table")
    a = ap.parse_args()
    benches = a.bench or [f"ex{i}" for i in range(200, 240)]
    Path(a.out).mkdir(parents=True, exist_ok=True)
    jobs = [(b, v, a.out, a.dry, a.T, a.posts) for b in benches for v in (a.variants or variants_for(b))]
    # big jobs first
    with ProcessPoolExecutor(a.j) as ex:
        for r in ex.map(job, jobs):
            print(r, flush=True)


if __name__ == "__main__":
    main()
