#!/usr/bin/env python3
"""Semantic seed generator for the FP8 two-operand family (ex240-ex249).

    python3 gen/fp8bin.py --out seeds/fp8bin [--bench ex240 ...] [--no-verify] [--no-post]

a = x[7:0], b = x[15:8], y[7:0].  Magnitude codes are 7 bits, 0x7f = NaN.
ex240-244 E4M3FN (bias 7), ex245-249 finite-only E5M2 (bias 15); every
overflow saturates to 0x7e.  Each op is built from a shared word-level
toolkit (fp8bin_lib) with several structure options, simulated exhaustively
against ref/exNNN.py, written, then registered with scripts/verify_seed.py.
"""

import argparse
import importlib.util
import itertools
import pickle
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiglib import AIG  # noqa: E402
from fp8bin_lib import (  # noqa: E402
    ROOT, TMP, add, and_v, const, decoder, eq_const, ge_u, inv, is_zero, mul_array,
    mul_dadda, mux, normalize, shr_sticky, ssub, sadd, sub_u, table, tt_cols, zext, abc_stats,
)

BENCH = {
    "ex240": ("add", 4, 3), "ex241": ("mul", 4, 3), "ex242": ("div", 4, 3),
    "ex243": ("fmod", 4, 3), "ex244": ("hypot", 4, 3),
    "ex245": ("add", 5, 2), "ex246": ("mul", 5, 2), "ex247": ("div", 5, 2),
    "ex248": ("fmod", 5, 2), "ex249": ("hypot", 5, 2),
}


def bias(E):
    return (1 << (E - 1)) - 1


# ------------------------------------------------------------------ common

def decode(g, c, E, M):
    """c: 7-bit magnitude code -> (e_eff (E bits, max(e,1)), mant (M+1 bits), hidden)"""
    f, e = c[:M], c[M:7]
    h = g.OR_n(e)
    ep = [g.OR(e[0], h ^ 1)] + e[1:]
    return ep, f + [h], h


def all_ones(g, c):
    return g.AND_n(c)


def finish(g, nan, sign, code7):
    """nan -> 0x7f, else sign|code7"""
    out = [g.OR(nan, c) for c in code7]
    out.append(g.AND(nan ^ 1, sign))
    return out


def saturate(g, code):
    """code (>=8 bits unsigned) -> 7 bits, anything >= 127 -> 126"""
    sat = g.OR(g.OR_n(code[7:]), g.AND_n(code[:7]))
    return [g.AND(sat ^ 1, code[0])] + [g.OR(sat, c) for c in code[1:7]]


def round_pack(g, Eun, S, sticky, M, kind):
    """Eun: signed biased exponent (value = 1.S * 2^(Eun-bias)), S normalized (MSB=1).
    Handles gradual underflow (right shift), RNE, saturation.  Returns 7-bit code."""
    we = len(Eun) + 1
    em1 = ssub(g, Eun, const(1, 2), kind, w=we)       # Eun - 1
    neg = em1[-1]
    t = ssub(g, const(1, 2), Eun, kind, w=we)         # 1 - Eun  (>0 when neg)
    kb = (M + 2).bit_length()
    amt = [g.AND(neg, b) for b in t[:kb]]
    big = g.AND(neg, g.OR_n(t[kb:-1]))
    Sx, st = shr_sticky(g, S, amt, big)
    st = g.OR(st, sticky)
    w = len(Sx)
    sig = Sx[w - 1 - M:]
    G = Sx[w - 2 - M]
    rest = g.OR(g.OR_n(Sx[:w - 2 - M]), st)
    rup = g.AND(G, g.OR(rest, sig[0]))
    sigr = add(g, sig, [rup], kind=kind, w=M + 2)
    Eb = [g.AND(neg ^ 1, v) for v in em1[:-1]]        # Eeff - 1 >= 0
    code = add(g, [0] * M + Eb, sigr, kind=kind, w=M + len(Eb) + 1)
    return saturate(g, code)


# ------------------------------------------------------------------ add

def build_add(g, x, E, M, kind="ripple", gb=3, opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR(all_ones(g, ma), all_ones(g, mb))
    swap = ge_u(g, ma, mb, kind) ^ 1                     # |b| > |a|
    A = mux(g, swap, b, a)
    B = mux(g, swap, a, b)
    eA, mA, hA = decode(g, A[:7], E, M)
    eB, mB, hB = decode(g, B[:7], E, M)
    d, _ = sub_u(g, eA, eB, kind)
    sub = g.XOR(A[7], B[7])
    W = M + 1 + gb + 1
    Y = [0] * gb + mA + [0]
    X = [0] * gb + mB + [0]
    Xs, st = shr_sticky(g, X, d)
    Xs[0] = g.OR(Xs[0], st)
    R = add(g, Y, [g.XOR(v, sub) for v in Xs], cin=sub, kind=kind, w=W)
    # limit normalization shift to eA (mask bit at W-1-eA)
    mask = [0] * W
    for v in range(1, W):
        mask[W - 1 - v] = eq_const(g, eA, v)
    Rn, lz = normalize(g, R, mask)
    sig = Rn[W - 1 - M:]
    G = Rn[W - 2 - M]
    rest = g.OR_n(Rn[:W - 2 - M])
    rup = g.AND(G, g.OR(rest, sig[0]))
    sigr = add(g, sig, [rup], kind=kind, w=M + 2)
    ex, _ = sub_u(g, zext(eA, max(E, len(lz))), lz, kind)
    code = add(g, [0] * M + ex, sigr, kind=kind, w=M + len(ex) + 1)
    zr = g.AND(sub, eq_vec(g, ma, mb))
    code = [g.AND(zr ^ 1, c) for c in code]
    code7 = saturate(g, zext(code, 8))
    sign = g.MUX(zr, g.AND(a[7], b[7]), A[7])
    return finish(g, nan, sign, code7)


def eq_vec(g, a, b):
    return g.AND_n([g.XNOR(x, y) for x, y in zip(a, b)])


# ------------------------------------------------------------------ mul

def prenorm(g, e, m, kind):
    """normalize mantissa m (M+1 bits); returns (mn, en signed) with en = e - lz"""
    mn, lz = normalize(g, m)
    en = ssub(g, zext(e, len(e) + 1), zext(lz, len(lz) + 1), kind, w=len(e) + 2)
    return mn, en


def mant_mul(g, fa, fb, M, how, kind):
    """(2^M+fa)*(2^M+fb), 2M+2 bits"""
    if how == "array":
        return mul_array(g, fa + [1], fb + [1], kind)
    if how == "dadda":
        return mul_dadda(g, fa + [1], fb + [1], kind)
    cols = tt_cols(lambda v: ((1 << M) + (v & ((1 << M) - 1))) * ((1 << M) + (v >> M)), 2 * M, 2 * M + 2)
    return table(g, cols, fa + fb, how)


def build_mul(g, x, E, M, kind="ripple", how="array", opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR(all_ones(g, ma), all_ones(g, mb))
    sign = g.XOR(a[7], b[7])
    eA, mA, _ = decode(g, ma, E, M)
    eB, mB, _ = decode(g, mb, E, M)
    zero = g.OR(is_zero(g, ma), is_zero(g, mb))
    mAn, eAn = prenorm(g, eA, mA, kind)
    mBn, eBn = prenorm(g, eB, mB, kind)
    P = mant_mul(g, mAn[:M], mBn[:M], M, how, kind)
    c = P[2 * M + 1]
    S = mux(g, c, P, [0] + P[:-1])
    es = sadd(g, eAn, eBn, kind, w=E + 3)
    Eun = sadd(g, es, const((-bias(E)) & ((1 << (E + 3)) - 1), E + 3), kind, w=E + 3)
    Eun = sadd(g, Eun, [c, 0], kind, w=E + 3)
    code7 = round_pack(g, Eun, S, 0, M, kind)
    code7 = [g.AND(zero ^ 1, v) for v in code7]
    return finish(g, nan, sign, code7)


# ------------------------------------------------------------------ div

def build_div(g, x, E, M, kind="ripple", how="bdd", opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    sign = g.XOR(a[7], b[7])
    za, zb = is_zero(g, ma), is_zero(g, mb)
    nan = g.OR_n([all_ones(g, ma), all_ones(g, mb), g.AND(za, zb)])
    eA, mA, _ = decode(g, ma, E, M)
    eB, mB, _ = decode(g, mb, E, M)
    mAn, eAn = prenorm(g, eA, mA, kind)
    mBn, eBn = prenorm(g, eB, mB, kind)
    K = M + 3
    one = 1 << M
    mk = (1 << M) - 1

    def qf(v):
        n = (one + (v & mk)) << K
        dd = one + (v >> M)
        q, r = divmod(n, dd)
        return q | ((r != 0) << (K + 1))

    if how == "restoring":
        Q, st = restoring_div(g, mAn, mBn, K, kind)
    else:
        cols = tt_cols(qf, 2 * M, K + 2)
        out = table(g, cols, mAn[:M] + mBn[:M], how)
        Q, st = out[:K + 1], out[K + 1]
    c = Q[K]
    S = mux(g, c, Q, [0] + Q[:-1])
    we = E + 3
    Eun = ssub(g, eAn, eBn, kind, w=we)
    Eun = sadd(g, Eun, const((bias(E) - 1) & ((1 << we) - 1), we), kind, w=we)
    Eun = sadd(g, Eun, [c, 0], kind, w=we)
    code7 = round_pack(g, Eun, S, st, M, kind)
    code7 = [g.OR(zb, g.AND(za ^ 1, v)) for v in code7]   # b==0 -> 0x7e (bit0 below)
    code7[0] = g.AND(zb ^ 1, code7[0])
    return finish(g, nan, sign, code7)


def restoring_div(g, a, b, K, kind):
    """floor(a*2^K/b) for normalized a,b (same width), plus sticky."""
    w = len(a)
    r = zext(a, w + 1)
    q = []
    bb = zext(b, w + 1)
    for i in range(K + 1):
        diff, ge = sub_u(g, r, bb, kind)
        q.append(ge)
        r = mux(g, ge, diff, r)
        if i < K:
            r = [0] + r[:-1]
    st = g.OR_n(r)
    return list(reversed(q)), st


# ------------------------------------------------------------------ fmod

def build_fmod(g, x, E, M, kind="ripple", how="chain", opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR_n([all_ones(g, ma), all_ones(g, mb), is_zero(g, mb)])
    lt = ge_u(g, ma, mb, kind) ^ 1
    eA, mA, hA = decode(g, ma, E, M)
    eB, mB, hB = decode(g, mb, E, M)
    mBn, lzB = normalize(g, mB)
    # d = eA - eB + lzB  (>=0 whenever A >= B)
    dw = (((1 << E) - 1) + M).bit_length()
    d1, _ = sub_u(g, zext(eA, dw), zext(eB, dw), kind)
    d = add(g, d1, lzB, kind=kind, w=dw)
    diff, ge = sub_u(g, zext(mA, M + 1), mBn, kind)
    r = mux(g, ge, diff, mA)
    dmax = (1 << E) - 2 + M
    if how == "chain":
        # thermometer t_i = d > i
        for i in range(dmax):
            t = ge_u(g, d, const(i + 1, dw), kind)
            r2 = [0] + r
            df, ok = sub_u(g, r2, zext(mBn, M + 2), kind)
            nr = mux(g, ok, df[:M + 1], r2[:M + 1])
            r = mux(g, t, nr, r)
    elif opt and opt.get("group", 1) > 1:
        one = 1 << M
        gsz = opt["group"]
        for j0 in range(0, dw, gsz):
            if (1 << j0) > dmax:
                break
            bits = [j for j in range(j0, min(j0 + gsz, dw)) if (1 << j) <= dmax]
            nb = len(bits)

            def fn(v, bits=bits, nb=nb):
                rr = v & ((1 << (M + 1)) - 1)
                fbv = (v >> (M + 1)) & ((1 << M) - 1)
                sel = v >> (2 * M + 1)
                k = sum(1 << bits[i] for i in range(nb) if (sel >> i) & 1)
                return (rr << k) % (one + fbv)
            cols = tt_cols(fn, 2 * M + 1 + nb, M + 1)
            r = table(g, cols, r + mBn[:M] + [d[j] for j in bits], how)
    else:
        one = 1 << M
        for j in range(dw):
            k = 1 << j
            if k > dmax:
                break
            cols = tt_cols(lambda v, k=k: ((v & ((1 << (M + 1)) - 1)) << k) % (one + (v >> (M + 1))),
                           2 * M + 1, M + 1)
            nr = table(g, cols, r + mBn[:M], how)
            r = mux(g, d[j], nr, r)
    # encode r * 2^(eB-1) / 2^lzB  (exact)
    rr, _ = shr_sticky(g, r, lzB)
    W = M + 1
    mask = [0] * W
    for v in range(0, W):
        mask[W - 1 - v] = eq_const(g, eB, v + 1)   # limit shift to eB-1
    rn, sh = normalize(g, rr, mask)
    em1, _ = sub_u(g, eB, const(1, E), kind)
    ex, _ = sub_u(g, zext(em1, max(E, len(sh))), sh, kind)
    code = add(g, [0] * M + ex, rn, kind=kind, w=7)
    rz = is_zero(g, r)
    code = [g.AND(rz ^ 1, c) for c in code]
    code7 = mux(g, lt, ma, code)
    return finish(g, nan, a[7], code7)


# ------------------------------------------------------------------ hypot

def hypot_table(fn, E, M, dmax_bits=2):
    """delta(hA, fa, fb, hB, d) = code(hypot) - code(A), derived from the ref model.
    Returns (cols over inputs [fa.., hA, fb.., hB, d0, d1], nout, dlimit) after checking
    independence from the exponent and zero delta for d >= 2^dmax_bits."""
    nin = 2 * M + 2 + dmax_bits
    D = 1 << dmax_bits
    emax = (1 << E) - 1
    vals = {}
    for fa, hA, fb, hB, d in itertools.product(range(1 << M), (0, 1), range(1 << M), (0, 1), range(D)):
        deltas = set()
        for s in range(0, emax):
            if hA == 0:
                if d != 0 or hB == 1 or s:
                    continue
                eA, eB = 0, 0
            else:
                eA = d + 1 + s
                eB = (eA - d) if hB else 0
                if not hB and eA - d != 1:
                    continue
            if eA > emax - 1 or eB > emax:
                continue
            ca, cb = (eA << M) | fa, (eB << M) | fb
            if cb > ca or ca == 0x7f:
                continue
            r = fn(ca | (cb << 8))
            if r >= 0x7e:
                continue          # saturation handled outside
            deltas.add(r - ca)
        if len(deltas) > 1:
            raise AssertionError(("hypot delta not exponent-free", fa, hA, fb, hB, d, deltas))
        v = deltas.pop() if deltas else None
        key = fa | (hA << M) | (fb << (M + 1)) | (hB << (2 * M + 1)) | (d << (2 * M + 2))
        vals[key] = v
    # d >= D must give delta 0
    for ca in range(0x7f):
        for cb in range(ca + 1):
            ea, eb = max(ca >> M, 1), max(cb >> M, 1)
            if ea - eb >= D:
                r = fn(ca | (cb << 8))
                assert r == min(ca, 0x7e) or r == 0x7e, ("big d delta", ca, cb, r)
    nout = max(v for v in vals.values() if v is not None).bit_length()
    dc = sum(v is None for v in vals.values())
    fill = {k: (v if v is not None else 0) for k, v in vals.items()}
    return fill, nin, nout, dc


def build_hypot(g, x, E, M, kind="ripple", how="bdd", opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR(all_ones(g, ma), all_ones(g, mb))
    swap = ge_u(g, ma, mb, kind) ^ 1
    A = mux(g, swap, mb, ma)
    B = mux(g, swap, ma, mb)
    eA, mA, hA = decode(g, A, E, M)
    eB, mB, hB = decode(g, B, E, M)
    d, _ = sub_u(g, eA, eB, kind)
    db = opt.get("dbits", 2) if opt else 2
    fill, nin, nout, _ = TABLES[("hyp", E, M, db)]
    cols = [0] * nout
    for k, v in fill.items():
        for j in range(nout):
            if (v >> j) & 1:
                cols[j] |= 1 << k
    delta = table(g, cols, mA[:M] + [hA] + mB[:M] + [hB] + d[:db], how)
    big = g.OR_n(d[db:])
    delta = [g.AND(big ^ 1, v) for v in delta]
    code = add(g, A, delta, kind=kind, w=8)
    code7 = saturate(g, code)
    return finish(g, nan, 0, code7)


TABLES = {}

def build_add2(g, x, E, M, kind="prefix", gb=3, opt=None):
    """add with parallel exponent difference and candidate-select exponent/rounding."""
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR(all_ones(g, ma), all_ones(g, mb))
    swap = ge_u(g, ma, mb, kind) ^ 1
    ea_, m_a, _ = decode(g, ma, E, M)
    eb_, m_b, _ = decode(g, mb, E, M)
    Dab, _ = sub_u(g, ea_, eb_, kind)
    Dba, _ = sub_u(g, eb_, ea_, kind)
    d = mux(g, swap, Dba, Dab)
    A = mux(g, swap, b, a)
    B = mux(g, swap, a, b)
    eA = mux(g, swap, eb_, ea_)
    mA = mux(g, swap, m_b, m_a)
    mB = mux(g, swap, m_a, m_b)
    sub = g.XOR(a[7], b[7])
    W = M + 1 + gb + 1
    Y = [0] * gb + mA + [0]
    X = [0] * gb + mB + [0]
    Xs, st = shr_sticky(g, X, d)
    Xs[0] = g.OR(Xs[0], st)
    R = add(g, Y, [g.XOR(v, sub) for v in Xs], cin=sub, kind=kind, w=W)
    mask = [0] * W
    for v in range(1, W):
        mask[W - 1 - v] = eq_const(g, eA, v)
    Rn, lz = normalize(g, R, mask)
    sig = Rn[W - 1 - M:]
    G = Rn[W - 2 - M]
    rest = g.OR_n(Rn[:W - 2 - M])
    rup = g.AND(G, g.OR(rest, sig[0]))
    sigr = add(g, sig, [rup], kind=kind, w=M + 2)
    carry = sigr[M + 1]
    low = sigr[:M]
    # exponent field = eA - lz + (sigr >> M) = eA - lz + 1 + carry  (sigr>=2^M when normal)
    # handle subnormal result (sigr < 2^M) via the hidden bit: field = eA - lz + sigr[M] + 2*carry - 1 + ...
    # use the plain formula code = ((eA - lz) << M) + sigr with candidates on lz
    J = len(lz)
    cands = []
    for s_ in range(W):
        exs, _ = sub_u(g, zext(eA, E + 1), const(s_, E + 1), kind)
        cands.append(exs)
    lzoh = [eq_const(g, lz, s_) for s_ in range(W)]
    ex = [g.OR_n([g.AND(lzoh[s_], cands[s_][i]) for s_ in range(W)]) for i in range(E + 1)]
    code = add(g, [0] * M + ex, sigr, kind=kind, w=M + E + 2)
    zr = g.AND(sub, eq_vec(g, ma, mb))
    code = [g.AND(zr ^ 1, c) for c in code]
    code7 = saturate(g, zext(code, 8))
    sign = g.MUX(zr, g.AND(a[7], b[7]), A[7])
    return finish(g, nan, sign, code7)


# ------------------------------------------------------------------ add via code delta

def add_delta_table(fn, E, M, db=3):
    """delta(fa,hA,fb,hB,d,sub) = code(A+-B) - code(A) for the far cases (not close-path)."""
    emax = (1 << E) - 1
    D = 1 << db
    vals = {}
    for fa, hA, fb, hB, d, sub in itertools.product(range(1 << M), (0, 1), range(1 << M), (0, 1), range(D), (0, 1)):
        key = fa | (hA << M) | (fb << (M + 1)) | (hB << (2 * M + 1)) | (d << (2 * M + 2)) | (sub << (2 * M + 2 + db))
        deltas = set()
        mA, mB = fa + (hA << M), fb + (hB << M)
        for eAp in range(1, emax + 1):
            if not hA and eAp != 1:
                continue
            eBp = eAp - d
            if eBp < 1 or (not hB and eBp != 1):
                continue
            ca = ((eAp if hA else 0) << M) | fa
            cb = ((eBp if hB else 0) << M) | fb
            if cb > ca or ca >= 0x7f:
                continue
            if sub and (d == 0 or (d == 1 and 2 * mA - mB < (1 << (M + 1)))):
                continue
            r = fn(ca | ((cb | (0x80 if sub else 0)) << 8))
            if r & 0x7f >= 0x7e:
                continue
            assert not (r & 0x80), (ca, cb, sub, r)
            deltas.add(r - ca)
        assert len(deltas) <= 1, ("add delta not exponent-free", key, deltas)
        vals[key] = deltas.pop() if deltas else None
    # beyond D: delta must be 0
    for ca in range(0x7f):
        for cb in range(ca + 1):
            ea, eb = max(ca >> M, 1), max(cb >> M, 1)
            if ea - eb >= D:
                for sub in (0, 1):
                    r = fn(ca | ((cb | (0x80 if sub else 0)) << 8))
                    assert r == ca, ("big d", ca, cb, sub, r)
    return vals


def encode_limited(g, R, e, M, E, kind):
    """code of R * 2^(e-1), R < 2^(M+1) (exact), e >= 1 (E bits)."""
    W = M + 1
    mask = [0] * W
    for v in range(0, W):
        mask[W - 1 - v] = eq_const(g, e, v + 1)
    rn, sh = normalize(g, R, mask)
    em1, _ = sub_u(g, e, const(1, E), kind)
    ex, _ = sub_u(g, zext(em1, max(E, len(sh))), sh, kind)
    code = add(g, [0] * M + ex, rn, kind=kind, w=7)
    return [g.AND(g.OR_n(R), c) for c in code]


def build_add_delta(g, x, E, M, kind="prefix", how="dch", opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR(all_ones(g, ma), all_ones(g, mb))
    swap = ge_u(g, ma, mb, kind) ^ 1
    A = mux(g, swap, b, a)
    B = mux(g, swap, a, b)
    eA, mA, hA = decode(g, A[:7], E, M)
    eB, mB, hB = decode(g, B[:7], E, M)
    d, _ = sub_u(g, eA, eB, kind)
    sub = g.XOR(A[7], B[7])
    db = 3
    key = ("addd", E, M)
    if key not in TABLES:
        TABLES[key] = add_delta_table(load_ref(BENCH_OF[(E, M)]), E, M, db)
    vals = TABLES[key]
    dmin = min(v for v in vals.values() if v is not None)
    dmax = max(v for v in vals.values() if v is not None)
    wd = max(dmin.bit_length(), (-dmin).bit_length(), dmax.bit_length()) + 1
    tab = {k: (v & ((1 << wd) - 1)) if v is not None else None for k, v in vals.items()}
    nin = 2 * M + 2 + db + 1
    delta = table(g, dict_cols(tab, nin, wd), mA[:M] + [hA] + mB[:M] + [hB] + d[:db] + [sub], how)
    big = g.OR_n(d[db:])
    delta = [g.AND(big ^ 1, v) for v in delta]
    far = add(g, zext(A[:7], 8), [delta[i] if i < wd else delta[-1] for i in range(8)], kind=kind, w=8)
    far7 = saturate(g, far)
    # close path
    d0 = is_zero(g, d)
    d1 = eq_const(g, d, 1)
    R0, _ = sub_u(g, mA + [0], mB + [0], kind)
    R1, _ = sub_u(g, [0] + mA, mB + [0], kind)          # 2mA - mB, M+2 bits
    r1small = R1[M + 1] ^ 1
    close = g.AND(sub, g.OR(d0, g.AND(d1, r1small)))
    Rc = mux(g, d0, R0[:M + 1], R1[:M + 1])
    eAm1, _ = sub_u(g, eA, const(1, E), kind)
    ec = mux(g, d0, eA, eAm1)
    codec = encode_limited(g, Rc, ec, M, E, kind)
    code7 = mux(g, close, codec, far7)
    zr = g.AND(sub, eq_vec(g, ma, mb))
    sign = g.MUX(zr, g.AND(a[7], b[7]), A[7])
    return finish(g, nan, sign, code7)


BENCH_OF = {(4, 3): "ex240", (5, 2): "ex245"}


# ------------------------------------------------------------------ parallel round/pack

def msum(g, vecs, cst, w, kind):
    """sum of signed (already sign/zero-extended to w) vectors + constant, mod 2^w, CSA tree."""
    rows = [zext(v, w) for v in vecs]
    if cst & ((1 << w) - 1):
        rows.append(const(cst & ((1 << w) - 1), w))
    while len(rows) > 2:
        a, b, c = rows[0], rows[1], rows[2]
        s_, cy = [], [0]
        for i in range(w):
            p = g.XOR(a[i], b[i])
            s_.append(g.XOR(p, c[i]))
            cy.append(g.OR(g.AND(a[i], b[i]), g.AND(p, c[i])))
        rows = rows[3:] + [s_, cy[:w]]
    if len(rows) == 1:
        return rows[0]
    return add(g, rows[0], rows[1], kind=kind, w=w)


def round_pack2(g, base, c, S, sticky, M, E, kind="prefix"):
    """Eun = base + c.  Normal and gradual-underflow paths computed in parallel."""
    w = len(S)
    we = len(base)
    sig = S[w - 1 - M:]
    G = S[w - 2 - M]
    rest = g.OR(g.OR_n(S[:w - 2 - M]), sticky)
    rup = g.AND(G, g.OR(rest, sig[0]))
    sigr = add(g, sig, [rup], kind=kind, w=M + 2)
    carry, low = sigr[M + 1], sigr[:M]
    F = [base] + [add(g, base, const(k, 2), kind=kind, w=we) for k in (1, 2)]
    # field = base + c + carry
    i0 = g.AND(c ^ 1, carry ^ 1)
    i2 = g.AND(c, carry)
    i1 = g.AND(i0 ^ 1, i2 ^ 1)
    sel = [i0, i1, i2]
    lowones = g.AND_n(low)

    def satf(Fj):
        big = g.AND(Fj[-1] ^ 1, g.OR_n(Fj[E:-1]))
        top = g.AND(Fj[-1] ^ 1, g.AND(is_zero(g, Fj[E:-1]), g.AND_n(Fj[:E])))
        return big, top

    sats = []
    for j in range(3):
        big, top = satf(F[j])
        sats.append(g.OR(big, g.AND(top, lowones)))
    sat = g.OR_n([g.AND(sel[j], sats[j]) for j in range(3)])
    field = [g.OR_n([g.AND(sel[j], F[j][i]) for j in range(3)]) for i in range(E)]
    # neg: base + c <= 0
    bz = is_zero(g, base)
    bm1 = g.AND_n(base)                       # base == -1
    neg = g.MUX(c, base[-1], g.OR(base[-1], bz))
    # subnormal: k = 1 - (base + c) in 1..M+2
    terms = []
    for k in range(1, M + 3):
        Sk = ([0] * 0 + S[k:]) + [0] * k
        st = g.OR(g.OR_n(S[:k]), sticky)
        sg = Sk[w - 1 - M:]
        Gk = Sk[w - 2 - M]
        rk = g.OR(g.OR_n(Sk[:w - 2 - M]), st)
        ru = g.AND(Gk, g.OR(rk, sg[0]))
        Uk = add(g, sg, [ru], kind=kind, w=M + 1)
        ek = g.MUX(c, eq_const(g, base, (-k) & ((1 << we) - 1)), eq_const(g, base, (1 - k) & ((1 << we) - 1)))
        terms.append((ek, Uk))
    cu = [g.OR_n([g.AND(e, U[i]) for e, U in terms]) for i in range(M + 1)]
    normal = low + field
    code7 = [g.MUX(neg, cu[i] if i < M + 1 else 0, normal[i]) for i in range(7)]
    return [g.AND(sat ^ 1, code7[0])] + [g.OR(sat, v) for v in code7[1:]]


def build_md2(g, x, E, M, kind="prefix", how="dch", op="mul", mult=None, opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    sign = g.XOR(a[7], b[7])
    za, zb = is_zero(g, ma), is_zero(g, mb)
    nA, nB = all_ones(g, ma), all_ones(g, mb)
    eA, mA, _ = decode(g, ma, E, M)
    eB, mB, _ = decode(g, mb, E, M)
    mAn, lzA = normalize(g, mA)
    mBn, lzB = normalize(g, mB)
    we = E + 3
    sx = lambda v: zext(v, we)
    if op == "mul":
        if mult in ("array", "dadda"):
            P = mant_mul(g, mAn[:M], mBn[:M], M, mult, kind)
        else:
            P = mant_mul(g, mAn[:M], mBn[:M], M, how, kind)
        c = P[2 * M + 1]
        S = mux(g, c, P, [0] + P[:-1])
        st = 0
        # base = eA + eB - lzA - lzB - bias
        base = msum(g, [sx(eA), sx(eB), inv(sx(lzA)), inv(sx(lzB))], 2 - bias(E), we, kind)
    else:
        K = M + 3
        one, mk = 1 << M, (1 << M) - 1

        def qf(v):
            n = (one + (v & mk)) << K
            dd = one + (v >> M)
            q, r = divmod(n, dd)
            return q | ((r != 0) << (K + 1))
        out = table(g, tt_cols(qf, 2 * M, K + 2), mAn[:M] + mBn[:M], how)
        Q, st = out[:K + 1], out[K + 1]
        c = Q[K]
        S = mux(g, c, Q, [0] + Q[:-1])
        # base = eA - lzA - eB + lzB + bias - 1
        base = msum(g, [sx(eA), inv(sx(lzA)), inv(sx(eB)), sx(lzB)], 2 + bias(E) - 1, we, kind)
    code7 = round_pack2(g, base, c, S, st, M, E, kind)
    if op == "mul":
        nan = g.OR(nA, nB)
        code7 = [g.AND(g.OR(za, zb) ^ 1, v) for v in code7]
    else:
        nan = g.OR_n([nA, nB, g.AND(za, zb)])
        code7 = [g.OR(zb, g.AND(za ^ 1, v)) for v in code7]
        code7[0] = g.AND(zb ^ 1, code7[0])
    return finish(g, nan, sign, code7)


def build_fmod_q(g, x, E, M, kind="prefix", how="dch", opt=None):
    """E5M2 fmod: d = 4q + d4; r1 = mA*2^d4 mod m; r = r1*16^q mod m (q mod 3, q>0)."""
    assert M == 2
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR_n([all_ones(g, ma), all_ones(g, mb), is_zero(g, mb)])
    lt = ge_u(g, ma, mb, kind) ^ 1
    eA, mA, hA = decode(g, ma, E, M)
    eB, mB, hB = decode(g, mb, E, M)
    mBn, lzB = normalize(g, mB)
    lzB = lzB[:2]
    dw = (((1 << E) - 1) + M).bit_length()
    d1, _ = sub_u(g, zext(eA, dw), zext(eB, dw), kind)
    d = add(g, d1, lzB, kind=kind, w=dw)
    fb = mBn[:M]
    q = d[2:]
    qnz = g.OR_n(q)
    q3 = table(g, tt_cols(lambda v: v % 3, len(q), 2), q, how)
    S1 = {}
    for mA_, d4, f in itertools.product(range(8), range(4), range(4)):
        S1[mA_ | (d4 << 3) | (f << 5)] = (mA_ << d4) % (4 + f)
    r1 = table(g, dict_cols(S1, 7, 3), mA + d[:2] + fb, how)
    S2 = {}
    for r_, f, nz, k in itertools.product(range(8), range(4), (0, 1), range(3)):
        m = 4 + f
        if not nz and k:
            continue
        qq = k if nz and k else (3 if nz else 0)
        S2[r_ | (f << 3) | (nz << 5) | (k << 6)] = (r_ * pow(16, qq, m)) % m
    r = table(g, dict_cols(S2, 8, 3), r1 + fb + [qnz] + q3, how)
    # encode r * 2^(eB-1) / 2^lzB exactly (mask-limited normalize)
    rr, _ = shr_sticky(g, r, lzB)
    W = M + 1
    mask = [0] * W
    for v in range(0, W):
        mask[W - 1 - v] = eq_const(g, eB, v + 1)
    rn, sh = normalize(g, rr, mask)
    em1, _ = sub_u(g, eB, const(1, E), kind)
    ex, _ = sub_u(g, zext(em1, max(E, len(sh))), sh, kind)
    code = add(g, [0] * M + ex, rn, kind=kind, w=7)
    rz = is_zero(g, r)
    code = [g.AND(rz ^ 1, c) for c in code]
    code7 = mux(g, lt, ma, code)
    return finish(g, nan, a[7], code7)


# ------------------------------------------------------------------ fmod via residues (E5M2)

def fmod_res_tables(M):
    """t = 2^d mod mBn from features (z0, z1, d mod 4, d mod 3); r = (mA*t) mod mBn.
    Valid for M=2 (mBn in 4..7)."""
    assert M == 2
    T, R, H = {}, {}, {}
    for fb in range(4):
        m = 4 + fb
        for z0, z1, d4, d3 in itertools.product((0, 1), (0, 1), range(4), range(3)):
            if z0 and z1:
                continue
            if z0:
                d = 0
            elif z1:
                d = 1
            else:
                d = next(v for v in range(2, 14) if v % 4 == d4 and v % 3 == d3)
            if (z0 or z1) and (d % 4 != d4 or d % 3 != d3):
                continue
            feat = z0 | (z1 << 1) | (d4 << 2) | (d3 << 4)
            t = pow(2, d, m)
            T[fb | (feat << 2)] = t
            for mA in range(8):
                H[mA | (fb << 3) | (feat << 5)] = (mA << d) % m
    for mA, t, fb in itertools.product(range(8), range(8), range(4)):
        R[mA | (t << 3) | (fb << 6)] = (mA * t) % (4 + fb)
    return T, R, H


def encode_exact_small(g, r, eB, lzB, hB, M, kind):
    """code of r * 2^(eB-1) / 2^lzB (exact); r < mBn (M+1 bits)."""
    E = len(eB)
    terms = []
    # B subnormal: code = r >> lzB
    for z in range(1, M + 1):
        sel = g.AND(hB ^ 1, eq_const(g, lzB, z))
        terms.append((sel, r[z:]))
    nb = hB
    # lz of r
    lzr = [g.AND(g.AND_n([v ^ 1 for v in r[M + 1 - s:]]), r[M - s]) for s in range(M + 1)]   # lz == s
    for s in range(M + 1):
        # normal: eB - 1 >= s  -> code = ((eB - s) << M) | (r << s)[0:M]
        big = ge_u(g, eB, const(s + 1, E), kind)
        ex, _ = sub_u(g, eB, const(s, E), kind)
        low = ([0] * s + r)[:M]
        terms.append((g.AND_n([nb, lzr[s], big]), low + ex))
    # limited: eB - 1 = s' < lz_r  -> code = r << s'
    for sp in range(0, M + 1):
        lzgt = g.OR_n([lzr[s] for s in range(sp + 1, M + 1)])
        sel = g.AND_n([nb, eq_const(g, eB, sp + 1), lzgt])
        terms.append((sel, ([0] * sp + r)[:7]))
    return [g.OR_n([g.AND(sl, v[i]) for sl, v in terms if i < len(v)]) for i in range(7)]


def mod_table(g, bits, mod, how):
    cols = tt_cols(lambda v: v % mod, len(bits), 2)
    return table(g, cols, bits, how)


def build_fmod_res(g, x, E, M, kind="prefix", how="dch", split=True, opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR_n([all_ones(g, ma), all_ones(g, mb), is_zero(g, mb)])
    lt = ge_u(g, ma, mb, kind) ^ 1
    eA, mA, hA = decode(g, ma, E, M)
    eB, mB, hB = decode(g, mb, E, M)
    mBn, lzB = normalize(g, mB)
    lzB = lzB[:2]
    # features of d = eA - eB + lzB
    rA, rB = mod_table(g, eA, 3, how), mod_table(g, eB, 3, how)
    d3 = table(g, tt_cols(lambda v: ((v & 3) - ((v >> 2) & 3) + (v >> 4)) % 3, 6, 2), rA + rB + lzB, how)
    d4 = table(g, tt_cols(lambda v: ((v & 3) - ((v >> 2) & 3) + (v >> 4)) % 4, 6, 2), eA[:2] + eB[:2] + lzB, how)
    eqAB = eq_vec(g, eA, eB)
    eB1 = add(g, eB, [1], kind=kind, w=E)
    eqA1 = eq_vec(g, eA, eB1)
    lz0 = is_zero(g, lzB)
    z0 = g.AND(lz0, eqAB)
    z1 = g.OR(g.AND(lz0, eqA1), g.AND_n([eq_const(g, lzB, 1), eq_const(g, eA, 1)]))
    feat = [z0, z1] + d4 + d3
    T, R, H = fmod_res_tables(M)
    fb = mBn[:M]
    if split:
        t = table(g, dict_cols(T, 2 + 6, 3), fb + feat, how)
        r = table(g, dict_cols(R, 8, 3), mA + t + fb, how)
    else:
        r = table(g, dict_cols(H, 3 + 2 + 6, 3), mA + fb + feat, how)
    code = encode_exact_small(g, r, eB, lzB, hB, M, kind)
    code7 = mux(g, lt, ma, code)
    return finish(g, nan, a[7], code7)


# ------------------------------------------------------------------ code-domain mul/div
from fractions import Fraction


def enc_exact(V, M):
    """RNE encode of a positive rational V (units of the least subnormal), no saturation."""
    if V < (1 << M):
        q, r = divmod(V.numerator, V.denominator)
        rem = Fraction(r, V.denominator)
        if rem > Fraction(1, 2) or (rem == Fraction(1, 2) and q & 1):
            q += 1
        return q
    e = 0
    while V >= (1 << (M + 1 + e)):
        e += 1
    W = V / (1 << e)
    q, r = divmod(W.numerator, W.denominator)
    rem = Fraction(r, W.denominator)
    if rem > Fraction(1, 2) or (rem == Fraction(1, 2) and q & 1):
        q += 1
    return (e << M) + q


def cd_value(op, E, M, mA, hA, mB, hB, t):
    bs = bias(E)
    if op == "mul":
        k = t + (2 - hA - hB) - 1 - bs - M
        return Fraction(mA * mB) * (Fraction(2) ** k)
    k = t + (1 - hA) - (1 - hB) - 1 + bs + M
    return Fraction(mA, mB) * (Fraction(2) ** k)


def cd_tables(op, E, M):
    """T(mant) = c<<M | lo  and  U(mant, i) for the underflow window."""
    key = ("cd", op, E, M)
    if key in TABLES:
        return TABLES[key]
    b = (M + 1).bit_length()          # j = -X in [0, M+1]
    T, U = {}, {}
    for fa, hA, fb, hB in itertools.product(range(1 << M), (0, 1), range(1 << M), (0, 1)):
        mk = fa | (hA << M) | (fb << (M + 1)) | (hB << (2 * M + 1))
        mA, mB = fa + (hA << M), fb + (hB << M)
        if mA == 0 or mB == 0:
            T[mk] = None
            continue
        vals = set()
        for t0 in (60, 61, 80):
            vals.add(enc_exact(cd_value(op, E, M, mA, hA, mB, hB, t0), M) - (t0 << M))
        assert len(vals) == 1, vals
        Tm = vals.pop()
        T[mk] = Tm
        c = Tm >> M
        for i in range(1 << b):
            X = i - (1 << b) if i else 0          # X = 0, -(2^b-1) .. -1 by low bits
            t = X - c
            if X == 0 or -X <= M + 1:
                U[mk | (i << (2 * M + 2))] = enc_exact(cd_value(op, E, M, mA, hA, mB, hB, t), M)
            else:
                U[mk | (i << (2 * M + 2))] = 0
            assert U[mk | (i << (2 * M + 2))] <= (1 << M)
    cs = [v >> M for v in T.values() if v is not None]
    TABLES[key] = (T, U, b, min(cs), max(cs))
    return TABLES[key]


def dict_cols(d, nin, nout, dc=0):
    cols = [0] * nout
    for k in range(1 << nin):
        v = d.get(k)
        if v is None:
            v = dc
        for j in range(nout):
            if (v >> j) & 1:
                cols[j] |= 1 << k
    return cols


def add3(g, a, b, c, w, kind):
    """a+b+c mod 2^w (all already width-extended) via carry-save + adder."""
    a, b, c = zext(a, w), zext(b, w), zext(c, w)
    s, cy = [], [0]
    for i in range(w):
        x, y, z = a[i], b[i], c[i]
        p = g.XOR(x, y)
        s.append(g.XOR(p, z))
        cy.append(g.OR(g.AND(x, y), g.AND(p, z)))
    return add(g, s, cy[:w], kind=kind, w=w)


def build_cd(g, x, E, M, kind="ripple", how="dch", uhow=None, op="mul", opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    sign = g.XOR(a[7], b[7])
    za, zb = is_zero(g, ma), is_zero(g, mb)
    nA, nB = all_ones(g, ma), all_ones(g, mb)
    fa, ea = ma[:M], ma[M:7]
    fb, eb = mb[:M], mb[M:7]
    hA, hB = g.OR_n(ea), g.OR_n(eb)
    T, U, bU, cmin, cmax = cd_tables(op, E, M)
    w = E + 3
    sgn = lambda v: v & ((1 << w) - 1)
    # table outputs: lo (M bits) and c' (w bits, two's complement, +1 folded for div)
    cadj = 0 if op == "mul" else 1
    tab = {k: ((sgn((v >> M) + cadj) << M) | (v & ((1 << M) - 1))) if v is not None else None
           for k, v in T.items()}
    # trim constant high bits: compute which output bits vary
    nout = M + w
    cols = dict_cols(tab, 2 * M + 2, nout)
    mant = fa + [hA] + fb + [hB]
    out = table(g, cols, mant, how)
    lo, cc = out[:M], out[M:]
    if op == "mul":
        X = add3(g, zext(ea, w), zext(eb, w), cc, w, kind)
    else:
        X = add3(g, zext(ea, w), inv(zext(eb, w)), cc, w, kind)
    ucols = dict_cols(U, 2 * M + 2 + bU, M + 1)
    cu = table(g, ucols, mant + X[:bU], uhow or how)
    Xz = is_zero(g, X)
    valid = g.OR(Xz, g.AND(g.AND_n(X[bU:]), g.OR_n(X[:bU])))
    cu = [g.AND(valid, v) for v in cu]
    neg = g.OR(X[-1], Xz)                           # X <= 0
    sat = g.AND(X[-1] ^ 1, g.OR(g.OR_n(X[E:w - 1]), g.AND(g.AND_n(X[:E]), g.AND_n(lo))))
    normal = [v for v in lo + X[:E]]
    code7 = [g.MUX(neg, cu[i] if i < len(cu) else 0, normal[i]) for i in range(7)]
    code7 = [g.AND(sat ^ 1, code7[0])] + [g.OR(sat, v) for v in code7[1:]]
    if op == "mul":
        nan = g.OR(nA, nB)
        code7 = [g.AND(g.OR(za, zb) ^ 1, v) for v in code7]
    else:
        nan = g.OR_n([nA, nB, g.AND(za, zb)])
        code7 = [g.OR(zb, g.AND(za ^ 1, v)) for v in code7]
        code7[0] = g.AND(zb ^ 1, code7[0])
    return finish(g, nan, sign, code7)


def hyp_cols(E, M, onehot, natural=True):
    fill, nin, nout, _ = TABLES[("hyp", E, M, 2)]
    if natural:
        fill = dict(fill)
        kmax = max(fill.values())
        for k, v in NATFILL[(E, M)].items():
            fill[k] = min(v, kmax)
    K = max(fill.values())
    if onehot:
        nout = K
        f = lambda key: (1 << (fill[key] - 1)) if fill[key] else 0
    else:
        nout = K.bit_length()
        f = lambda key: fill[key]
    cols = [0] * nout
    for k in fill:
        v = f(k)
        for j in range(nout):
            if (v >> j) & 1:
                cols[j] |= 1 << k
    return cols, K


def natural_fill(fn, E, M):
    """value of code(hypot)-codeA for unordered (B>A) entries with d=0 where computable"""
    out = {}
    for fa, hA, fb, hB in itertools.product(range(1 << M), (0, 1), range(1 << M), (0, 1)):
        eA = 1 if hA else 0
        eB = 1 if hB else 0
        ca, cb = (eA << M) | fa, (eB << M) | fb
        if cb <= ca or hA != hB:
            continue
        key = fa | (hA << M) | (fb << (M + 1)) | (hB << (2 * M + 1))
        r = fn(ca | (cb << 8)) - ca
        out[key] = max(0, r)
    return out


NATFILL = {}


def build_hypot_sel(g, x, E, M, kind="prefix", how="bal", onehot=True, opt=None):
    a, b = x[0:8], x[8:16]
    ma, mb = a[:7], b[:7]
    nan = g.OR(all_ones(g, ma), all_ones(g, mb))
    ge = ge_u(g, ma, mb, kind)
    eA, mA, hA = decode(g, ma, E, M)
    eB, mB, hB = decode(g, mb, E, M)
    D = ssub(g, eA + [0], eB + [0], kind, w=E + 1)
    ddA = D[:2]
    ddB = [D[0], g.XOR(D[1], D[0])]
    smallA = g.OR_n(D[2:]) ^ 1
    smallB = g.OR(g.AND(g.AND_n(D[2:]), g.OR(D[0], D[1])), is_zero(g, D))
    cols, K = hyp_cols(E, M, onehot)
    tA = table(g, cols, mA[:M] + [hA] + mB[:M] + [hB] + ddA, how)
    tB = table(g, cols, mB[:M] + [hB] + mA[:M] + [hA] + ddB, how)
    if not onehot:
        tA = [eq_const(g, tA, k) for k in range(1, K + 1)]
        tB = [eq_const(g, tB, k) for k in range(1, K + 1)]
    terms = []
    for side, m, t, small, s in ((0, ma, tA, smallA, ge), (1, mb, tB, smallB, ge ^ 1)):
        nz = g.AND(small, g.OR_n(t))
        terms.append((g.AND(s, nz ^ 1), m))
        for k in range(1, K + 1):
            cand = saturate(g, add(g, m, const(k, 3), kind=kind, w=8))
            terms.append((g.AND_n([s, small, t[k - 1]]), cand))
    code7 = [g.OR_n([g.AND(sl, v[i]) for sl, v in terms]) for i in range(7)]
    return finish(g, nan, 0, code7)


# ------------------------------------------------------------------ driver

BUILDERS = {"add2": build_add2, "add_delta": build_add_delta, "md2": build_md2, "fmod_q": build_fmod_q, "fmod_res": build_fmod_res, "cd": build_cd, "hypot_sel": build_hypot_sel, "add": build_add, "mul": build_mul, "div": build_div, "fmod": build_fmod, "hypot": build_hypot}

VARIANTS = {
    "add": [("add2_p", dict(builder="add2")), ("add2_r", dict(builder="add2", kind="ripple")),
            ("delta_p", dict(builder="add_delta")), ("delta_r", dict(builder="add_delta", kind="ripple")),
            ("delta_bdd", dict(builder="add_delta", how="bdd")),
            ("r", dict(kind="ripple")), ("p", dict(kind="prefix")),
],
    "mul": [("md2_p", dict(builder="md2", op="mul")), ("md2_r", dict(builder="md2", op="mul", kind="ripple")),
            ("md2arr_r", dict(builder="md2", op="mul", kind="ripple", mult="array")),
            ("md2bdd_p", dict(builder="md2", op="mul", how="bdd")),
            ("cd_r", dict(builder="cd", op="mul", kind="ripple")), ("cd_p", dict(builder="cd", op="mul", kind="prefix")),
            ("cdb_r", dict(builder="cd", op="mul", kind="ripple", how="bdd")),
            ("arr_r", dict(kind="ripple", how="array")), ("dadda_p", dict(kind="prefix", how="dadda")),
            ("tab_r", dict(kind="ripple", how="bdd")), ("tab_p", dict(kind="prefix", how="bdd")),
            ("abctab_r", dict(kind="ripple", how="dch")), ("abctab_p", dict(kind="prefix", how="dch"))],
    "div": [("md2_p", dict(builder="md2", op="div")), ("md2_r", dict(builder="md2", op="div", kind="ripple")),
            ("md2bdd_p", dict(builder="md2", op="div", how="bdd")),
            ("cd_r", dict(builder="cd", op="div", kind="ripple")), ("cd_p", dict(builder="cd", op="div", kind="prefix")),
            ("cdb_r", dict(builder="cd", op="div", kind="ripple", how="bdd")),
            ("tab_r", dict(kind="ripple", how="bdd")), ("tab_p", dict(kind="prefix", how="bdd")),
            ("abctab_r", dict(kind="ripple", how="dch")), ("abctab_p", dict(kind="prefix", how="dch")),
            ("rest_r", dict(kind="ripple", how="restoring"))],
    "fmod": [("q_p", dict(builder="fmod_q", onlyM=2)), ("q_r", dict(builder="fmod_q", kind="ripple", onlyM=2)),
             ("q_bdd", dict(builder="fmod_q", how="bdd", onlyM=2)),
             ("res_split", dict(builder="fmod_res", how="dch", onlyM=2)),
             ("log2g_dch", dict(kind="prefix", how="dch", opt={"group": 2})),
             ("log3g_dch", dict(kind="prefix", how="dch", opt={"group": 3})),
             ("log2g_r", dict(kind="ripple", how="dch", opt={"group": 2})),
             ("res_one", dict(builder="fmod_res", how="dch", split=False, onlyM=2)),
             ("res_split_bdd", dict(builder="fmod_res", how="bdd", onlyM=2)),
             ("chain_r", dict(kind="ripple", how="chain")), ("chain_p", dict(kind="prefix", how="chain")),
             ("log_r", dict(kind="ripple", how="bdd")), ("log_p", dict(kind="prefix", how="bdd")),
             ("abclog_r", dict(kind="ripple", how="dch")), ("abclog_p", dict(kind="prefix", how="dch"))],
    "hypot": [("sel_bal", dict(builder="hypot_sel", how="bal")), ("sel_dch", dict(builder="hypot_sel", how="dch")),
              ("selbin_bal", dict(builder="hypot_sel", how="bal", onehot=False)),
              ("selbin_bdd", dict(builder="hypot_sel", how="bdd", onehot=False)),
              ("tab_r", dict(kind="ripple", how="bdd")), ("tab_p", dict(kind="prefix", how="bdd")),
              ("abctab_r", dict(kind="ripple", how="dch")), ("abctab_p", dict(kind="prefix", how="dch"))],
}

R2 = "balance; rewrite; refactor; balance; rewrite; rewrite -z; balance; refactor -z; rewrite -z; balance"
DCH = "&dch; &if -K 6 -a; &mfs; &st"
# stage-1 polish of the semantic seed
POST = {
    "dc2": "strash; dc2; dc2; " + R2 + "; dc2",
    "dch": "&get -n; &st; " + "; ".join([DCH] * 3) + "; &put; dc2",
}
# stage-2 depth-oriented recipes, applied to the raw seed and to its +dch result
POST2 = {
    "g8": "&get -n; &st; &dch; &if -K 6 -g; &st; &dch; &if -K 8 -g; &st; &dch; &if -K 8 -g; &st; &put",
    "syn8": "&get -n; &st; &synch2; &if -K 8 -g; &st; &synch2; &if -K 8 -g; &st; &synch2; &if -K 8 -g; &st; &put",
    "k10": "&get -n; &st; &if -K 10 -g; &st; &dch; &if -K 10 -g; &st; &put",
    "dchg": "&get -n; &st; &dch; &if -g; &st; &dch; &if -g; &st; &put",
}


def pareto(items):
    """items: (depth, ands, ...) -> non-dominated subset"""
    out, best = [], None
    for it in sorted(items, key=lambda t: (t[0], t[1])):
        if best is None or it[1] < best:
            out.append(it)
            best = it[1]
    return out


def load_ref(bench):
    spec = importlib.util.spec_from_file_location(bench, ROOT / "ref" / f"{bench}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.f


def ref_cols(bench):
    p = TMP / f"{bench}.refcols.pkl"
    if p.exists():
        return pickle.loads(p.read_bytes())
    f = load_ref(bench)
    cols = [0] * 8
    for x in range(1 << 16):
        v = f(x)
        for j in range(8):
            if (v >> j) & 1:
                cols[j] |= 1 << x
    p.write_bytes(pickle.dumps(cols))
    return cols


def prepare_tables(bench):
    op, E, M = BENCH[bench]
    if op == "hypot":
        f = load_ref(bench)
        for db in (2,):
            TABLES[("hyp", E, M, db)] = hypot_table(f, E, M, db)
        NATFILL[(E, M)] = natural_fill(f, E, M)


def build_one(bench, vname, opts, out):
    op, E, M = BENCH[bench]
    prepare_tables(bench)
    t0 = time.time()
    g = AIG(16)
    opts = dict(opts)
    if opts.pop("onlyM", M) != M:
        return (bench, vname, None, "skip")
    builder = BUILDERS[opts.pop("builder", op)]
    y = builder(g, g.inputs, E, M, **opts)
    sim = g.simulate(y)
    ref = ref_cols(bench)
    bad = [j for j in range(8) if sim[j] != ref[j]]
    path = Path(out) / f"{bench}_{vname}.aig"
    if bad:
        # report first failing minterm
        diff = sim[bad[0]] ^ ref[bad[0]]
        xm = (diff & -diff).bit_length() - 1
        f = load_ref(bench)
        got = sum(((sim[j] >> xm) & 1) << j for j in range(8))
        return (bench, vname, None, f"MISMATCH outs={bad} x={xm:#06x} a={xm & 255:#04x} b={xm >> 8:#04x} got={got:#04x} ref={f(xm):#04x}")
    n, dep = g.write(str(path), y)
    return (bench, vname, str(path), f"{n}@{dep}", time.time() - t0)


def post_one(src, dst, script, table=None):
    t0 = time.time()
    cmd = f'read_aiger "{src}"; {(table or POST)[script]}; write_aiger "{dst}"'
    subprocess.run(["nice", "-n", "10", "abc", "-q", cmd], capture_output=True, text=True, timeout=3600)
    return dst, time.time() - t0


def verify(bench, path, src, secs):
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(ROOT / "scripts/verify_seed.py"), bench, str(path),
                        "--src", src, "--gen-seconds", f"{secs:.2f}"], capture_output=True, text=True)
    return (r.stdout + r.stderr).strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="seeds/fp8bin")
    p.add_argument("--bench", nargs="*", default=sorted(BENCH))
    p.add_argument("--variant", nargs="*")
    p.add_argument("--no-verify", action="store_true")
    p.add_argument("--no-post", action="store_true")
    p.add_argument("-j", type=int, default=8)
    a = p.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    jobs = []
    for bn in a.bench:
        op = BENCH[bn][0]
        for vn, opts in VARIANTS[op]:
            if a.variant and vn not in a.variant:
                continue
            jobs.append((bn, vn, opts))
    built = []
    with ProcessPoolExecutor(min(a.j, 8)) as ex:
        futs = [ex.submit(build_one, bn, vn, opts, out) for bn, vn, opts in jobs]
        for fu in futs:
            r = fu.result()
            print("\t".join(map(str, r[:4])), flush=True)
            if r[2]:
                built.append(r)
        cands = {}      # bench -> list of (depth, ands, path, src, secs)
        semantic = []
        for bn, vn, path, _, secs in built:
            n, d = abc_stats(path)
            semantic.append((bn, path, f"fp8bin/{vn}", secs))
            cands.setdefault(bn, []).append((d, n, path, f"fp8bin/{vn}", secs))
        if not a.no_post:
            stage1 = []
            for bn, vn, path, _, secs in built:
                for s in POST:
                    dst = out / f"{bn}_{vn}+{s}.aig"
                    stage1.append((bn, f"{vn}+{s}", secs, ex.submit(post_one, path, str(dst), s, POST)))
                for s in POST2:
                    dst = out / f"{bn}_{vn}+{s}.aig"
                    stage1.append((bn, f"{vn}+{s}", secs, ex.submit(post_one, path, str(dst), s, POST2)))
            stage2 = []
            for bn, name, secs, fu in stage1:
                dst, ps = fu.result()
                if not Path(dst).exists():
                    continue
                n, d = abc_stats(dst)
                cands[bn].append((d, n, dst, f"fp8bin/{name}", secs + ps))
                if name.endswith("+dch"):
                    for s in POST2:
                        d2 = out / f"{Path(dst).stem}+{s}.aig"
                        stage2.append((bn, f"{name}+{s}", secs + ps, ex.submit(post_one, dst, str(d2), s, POST2)))
            for bn, name, secs, fu in stage2:
                dst, ps = fu.result()
                if Path(dst).exists():
                    n, d = abc_stats(dst)
                    cands[bn].append((d, n, dst, f"fp8bin/{name}", secs + ps))
        if not a.no_verify:
            todo = {}
            for bn, path, src, secs in semantic:
                todo[str(path)] = (bn, path, src, secs)
            for bn, items in cands.items():
                for d, n, path, src, secs in pareto(items):
                    todo[str(path)] = (bn, path, src, secs)
            vf = [ex.submit(verify, bn, path, src, secs) for bn, path, src, secs in todo.values()]
            for f in vf:
                print(f.result(), flush=True)
        for bn, items in sorted(cands.items()):
            print(bn, "pareto:", " ".join(f"{n}@{d}" for d, n, *_ in pareto(items)), flush=True)


if __name__ == "__main__":
    main()
