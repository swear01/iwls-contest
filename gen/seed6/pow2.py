#!/usr/bin/env python3
"""Alternative significand-core architectures for the bf16/fp16 power family
(recip, sq, sqrt, rsq, rsqrt: ex211-215, ex231-235).

Shared front end (from fpunary.power_decomp): x = (s, e, m); r = parity of (e - bias) for
sqrt/rsqrt; the core c(m, r) = normalized significand (+ small exponent offset c_hi) derived on a
reference binade; an exponent/special table Fe(e, s, c_hi, z, t) finishes the word.

Core architectures (all exact by construction, checked on 65536 inputs):
  thr<L>   direct threshold decoding: the high bits U = c >> L are a monotone step function of m
           (per parity); a bank of constant comparators [m >= t_i] (thermometer) is decoded to
           binary by XOR of the flip points; only the low L bits remain an ABC table.
  pwl<b>s<s>  piecewise linear with a real multiplier: c = A[hi] + ((B[hi] * lo') >> s) + R[v],
           hi = top bits of (r, m), lo' = low b bits (complemented for decreasing functions),
           A/B small tables on hi, R >= 0 narrow residual table; carry-save + ripple adder.
  idiv     recip only: restoring division 2^(2M+1) / (2^M + m), round-to-nearest(-even) with the
           remainder comparison; core = quotient bits (no table at all).
  isqrt    sqrt only: restoring integer square root of (2^M + m) << (M + parity), rounded.

    python3 gen/seed6/pow2.py --out out ex211 ...
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse

import fpunary as fp
import fpunary_abc as fa
from aiglib import AIG

DEC = {"recip": True, "rsq": True, "rsqrt": True, "sq": False, "sqrt": False}


def core_vals(d, rbits):
    ccols = fp.core_cols(d, rbits)
    n = d.M + rbits
    return [
        sum(((ccols[j] >> v) & 1) << j for j in range(len(ccols)))
        for v in range(1 << n)
    ], len(ccols)


def tab(g, fn, n, nout, inputs, script="sop"):
    return fa.table(g, fp.cols_from(fn, n, nout), n, inputs, script)


def ripple(g, a, b, cin=0):
    out, c = [], cin
    for x, y in zip(a, b):
        s, c = fp.full_add(g, x, y, c)
        out.append(s)
    return out, c


# ------------------------------------------------------------------ threshold decoding
def core_thr(g, d, m, r, L):
    M, k = d.M, d.k
    rbits = len(r)
    vals, W = core_vals(d, rbits)
    per_r = []
    for rr in range(k):
        cv = [vals[(rr << M) | mm] for mm in range(1 << M)]
        U = [c >> L for c in cv]
        flips = [mm for mm in range(1, 1 << M) if U[mm] != U[mm - 1]]
        th = {t: fp.const_ge(g, m, t) for t in flips}
        bits = []
        for j in range(W - L):
            lits = [th[t] for t in flips if ((U[t] ^ U[t - 1]) >> j) & 1]
            b = g.XOR_n(lits) if lits else 0
            bits.append(b ^ ((U[0] >> j) & 1))
        per_r.append(bits)
    if k == 1:
        hi = per_r[0]
    else:
        hi = [g.MUX(r[0], b1, b0) for b0, b1 in zip(per_r[0], per_r[1])]
    lo = (
        tab(
            g,
            lambda v: vals[min(v, len(vals) - 1)] & ((1 << L) - 1),
            M + rbits,
            L,
            list(m) + r,
        )
        if L
        else []
    )
    return lo + hi


# ------------------------------------------------------------------ piecewise linear
def pwl_params(vals, n, b, s, dec):
    nseg = 1 << (n - b)
    A, B, R = [], [], [0] * len(vals)
    for h in range(nseg):
        seg = vals[h << b : (h + 1) << b]
        lo = [((1 << b) - 1 - i) if dec else i for i in range(1 << b)]
        # least-squares-ish slope from endpoints, in units of 2^-s
        i0, i1 = (len(seg) - 1, 0) if dec else (0, len(seg) - 1)
        span = lo[i1] - lo[i0]
        slope = max(0, round((seg[i1] - seg[i0]) * (1 << s) / span)) if span else 0
        base = min(seg[i] - ((slope * lo[i]) >> s) for i in range(len(seg)))
        A.append(base)
        B.append(slope)
        for i in range(len(seg)):
            R[(h << b) | i] = seg[i] - base - ((slope * lo[i]) >> s)
    return A, B, R


def core_pwl(g, d, m, r, b, s):
    M = d.M
    rbits = len(r)
    vals, W = core_vals(d, rbits)
    n = M + rbits
    dec = DEC[d.fn]
    A, B, R = pwl_params(vals, n, b, s, dec)
    v = list(m) + r
    hi, lo = v[b:], v[:b]
    if dec:
        lo = [x ^ 1 for x in lo]
    nh = n - b
    Abits = max(max(A).bit_length(), 1)
    Bbits = max(max(B).bit_length(), 1)
    Rbits = max(R).bit_length()
    Al = tab(g, lambda x: A[x], nh, Abits, hi)
    Bl = tab(g, lambda x: B[x], nh, Bbits, hi)
    Rl = tab(g, lambda x: R[x], n, Rbits, v) if Rbits else []
    Wt = W + s + 2
    cols = [[] for _ in range(Wt)]
    for i, bb in enumerate(Bl):
        for j, ll in enumerate(lo):
            if i + j < Wt:
                cols[i + j].append(g.AND(bb, ll))
    prod = fp.reduce_columns(g, cols, "ripple") if any(cols) else [0] * Wt
    prod = (prod[s:] + [0] * Wt)[:W]
    a = (Al + [0] * W)[:W]
    rr = (Rl + [0] * W)[:W]
    cs = [[] for _ in range(W)]
    for vec in (a, rr, prod):
        for j in range(W):
            if vec[j] != 0:
                cs[j].append(vec[j])
    out = fp.reduce_columns(g, cs, "ripple")
    return out[:W], (Abits, Bbits, Rbits)


# ------------------------------------------------------------------ integer arithmetic
def sub(g, a, b):
    """a - b (same width); returns (diff, no_borrow)."""
    d, c = ripple(g, a, [x ^ 1 for x in b], 1)
    return d, c


def core_idiv(g, d, m):
    """recip: q = RNE(2^(2M+1) / D), D = 2^M + m; core c = q - 2^M -> c_lo = q[0:M], c_hi = q[M+1]."""
    M = d.M
    D = list(m) + [1]  # M+1 bits
    w = M + 2
    Dw = D + [0]  # width w
    rem = [0] * w
    rem[M] = 1  # partial remainder starts at 2^M (top of numerator)
    # numerator 2^(2M+1) = 2^M << (M+1); generate M+2 quotient bits (bit M+1 .. 0)
    q = []
    for step in range(M + 2):
        if step > 0:
            rem = [0] + rem[:-1]  # shift in a zero numerator bit
        diff, ok = sub(g, rem, Dw)
        q.append(ok)
        rem = [g.MUX(ok, x, y) for x, y in zip(diff, rem)]
    q = q[::-1]  # LSB first, M+2 bits
    # rounding: compare 2*rem with D
    two_r = [0] + rem  # w+1 bits
    diff, ge = sub(g, two_r, Dw + [0])
    eq = g.AND(ge, g.OR_n(diff) ^ 1)
    gt = g.AND(ge, eq ^ 1)
    up = g.OR(gt, g.AND(eq, q[0]))
    qq, _ = ripple(g, q, [up] + [0] * (len(q) - 1))
    return qq[:M] + [qq[M + 1]]


def core_isqrt(g, d, m, r):
    """sqrt: root = round(isqrt((2^M + m) << (M + p))), core c = root - 2^M (root in [2^M, 2^(M+1)])."""
    M = d.M
    p = r[0] if r else 0
    # radicand X = (2^M + m) << (M + p), as 2M+2 bit number
    2 * M + 2
    base = list(m) + [1]
    X0 = [0] * M + base + [0]  # p = 0
    X1 = [0] * (M + 1) + base  # p = 1
    X = [g.MUX(p, a, b) for a, b in zip(X1, X0)]
    nq = M + 1
    rem = [0] * (nq + 2)
    root = []  # MSB-first bits
    for i in range(nq - 1, -1, -1):
        pair = [X[2 * i], X[2 * i + 1]]
        rem = (pair + rem)[: nq + 2]
        # trial = (root << 2) | 1 , root LSB first
        rl = root[::-1]
        trial = [1, 0] + rl
        trial = (trial + [0] * (nq + 2))[: nq + 2]
        diff, ok = sub(g, rem, trial)
        rem = [g.MUX(ok, x, y) for x, y in zip(diff, rem)]
        root.append(ok)
    rootl = root[::-1]  # LSB first, nq bits
    # round up iff rem > root
    rv = (rootl + [0] * (nq + 2))[: nq + 2]
    diff, ge = sub(g, rem, rv)
    gt = g.AND(ge, g.OR_n(diff))
    qq, _ = ripple(g, rootl + [0], [gt] + [0] * nq)
    # c = root - 2^M: c_lo = qq[0:M], c_hi = qq[M+1] (root may round to 2^(M+1))
    return qq[:M] + [qq[M + 1]]


# ------------------------------------------------------------------ full circuit
def build(bench, arch, fe_script="sop", mode="ser"):
    d = fp.power_decomp(bench)
    E, M = d.E, d.M
    g = AIG(16)
    x = g.inputs
    m, e, s = list(x[:M]), x[M : M + E], x[15]
    if d.k == 1:
        r = []
    else:
        r = [e[0] ^ 1] if d.bias & 1 else [e[0]]
    info = ""
    if arch.startswith("thr"):
        core = core_thr(g, d, m, r, int(arch[3:]))
    elif arch.startswith("pwl"):
        b, sh = arch[3:].split("s")
        core, info = core_pwl(g, d, m, r, int(b), int(sh))
    elif arch == "idiv":
        core = core_idiv(g, d, m)
    elif arch == "isqrt":
        core = core_isqrt(g, d, m, r)
    else:
        raise ValueError(arch)
    _vals, W = core_vals(d, len(r))
    assert len(core) >= W, (len(core), W)
    clo, chi = core[:M], core[M : M + d.h]
    z = g.OR_n(m)
    ts = [fp.const_ge(g, m, t) for t in d.thr]
    if mode == "ser":
        cols, n = fp.fe_cols(d)
        fe = fa.table(g, cols, n, list(e) + [s] + chi + [z] + ts, fe_script)
    else:
        fes = []
        for j in range(1 << d.h):
            cols, n = fp.fe_cols(d, chi_fixed=j)
            fes.append(fa.table(g, cols, n, list(e) + [s] + [z] + ts, fe_script))
        fe = []
        for bb in range(E + 3):
            lvl = [f[bb] for f in fes]
            for bit in chi:
                lvl = [g.MUX(bit, lvl[i + 1], lvl[i]) for i in range(0, len(lvl), 2)]
            fe.append(lvl[0])
    eo, so, selc, seln = fe[:E], fe[E], fe[E + 1], fe[E + 2]
    mo = [g.AND(selc, c) for c in clo]
    top = d.nanm.bit_length() - 1
    mo[top] = g.OR(mo[top], seln)
    return g, mo + eo + [so], info


def archs_for(bench):
    fmt, fn = fp.fm.bench_info(bench)
    M = 7 if fmt == "bf16" else 10
    v = ["thr2", "thr4"] + (["thr6"] if M == 10 else [])
    v += (
        ["pwl3s0", "pwl4s1", "pwl4s2"]
        if M == 7
        else ["pwl4s1", "pwl5s2", "pwl6s3", "pwl5s1"]
    )
    if fn == "recip":
        v.append("idiv")
    if fn == "sqrt":
        v.append("isqrt")
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="out")
    ap.add_argument("--arch", nargs="*")
    ap.add_argument("benches", nargs="+")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for bench in a.benches:
        for arch in a.arch or archs_for(bench):
            for mode in ("ser",):
                knob = f"{arch}"
                try:
                    g, outs, info = build(bench, arch, "sop", mode)
                except Exception as ex:  # noqa: BLE001
                    print(f"{bench}\t{knob}\tFAIL\t{ex!r}", flush=True)
                    continue
                ok = fp.check_fast(bench, g, outs)
                p = out / f"{bench}_{knob}.aig"
                ands, lev = g.write(p, outs)
                print(
                    f"{bench}\t{knob}\t{'ok' if ok else 'MISMATCH'}\t{ands}\t{lev}\t{info}\t{p}",
                    flush=True,
                )
                if not ok:
                    p.rename(p.with_suffix(".bad.aig"))


if __name__ == "__main__":
    main()
