#!/usr/bin/env python3
"""Build sinh and sigmoid predictors for ex208, ex228, ex210 and ex230.

The fpunary window selects the live binades. Each binade has a predictor P.
A table stores the XOR of P and the exact reference output. Use -w to
represent small errors as signed additive residuals before the XOR patch.

  ident    Copy the input for sinh near zero.
  exp      Multiply by log2(e) and shift to obtain integer and fractional
           parts. Look up the fractional power of two with r address bits.
  mitch    Use the Mitchell linear approximation for the fractional power.
  quant    Round the linear approximation to sigmoid near zero.
  bsplit   Select a separate mantissa table per binade for sinh.

Each entry in the comma-separated architecture string takes the form
kind:k0-k1, with unbiased exponent bounds and an optional n or p suffix
for the negative or positive side of sigmoid. Unlisted binades use the
direct table. Simulate all 65,536 inputs before writing the AIG.

    python3 gen/seed7/hyp7.py ex208 'ident:-4--1,exp:0-6' -q 16 -r 11 -w 6 --out out/ex208.aig
"""

import argparse
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import fpunary as fp
import fpunary_abc as fa
from aiglib import AIG

LOG2E = 1 / math.log(2)


def parse(arch):
    regs = []
    for part in arch.split(","):
        if not part:
            continue
        kind, rng = part.split(":")
        side = None
        if rng[-1] in "np":
            side = 1 if rng[-1] == "n" else 0
            rng = rng[:-1]
        i = rng.index("-", 1)
        regs.append((kind, int(rng[:i]), int(rng[i + 1 :]), side))
    return regs


def fe_and_mux(g, d, core, x, script):
    E, M = d.E, d.M
    m, e, s = x[:M], x[M : M + E], x[15]
    z = g.OR_n(m)
    fc, nf = fp.window_fe_cols(d)
    fe = fa.table(g, fc, nf, list(e) + [s, z], script)
    K, selc, seli = fe[:16], fe[16], fe[17]
    outs = []
    for j in range(16):
        cj = core[j]
        if j == 15 and d.odd:
            cj = g.XOR(s, core[15])
        outs.append(g.OR(g.OR(g.AND(selc, cj), g.AND(seli, x[j])), K[j]))
    return outs


def add_rows(g, rows, W):
    cols = [[] for _ in range(W)]
    for r in rows:
        for w, b in enumerate(r[:W]):
            if b:
                cols[w].append(b)
    # constants 1 in rows: fold as literal 1 (AIG const true = 1)
    return fp.reduce_columns(g, cols)


def fixed_x(g, d, m, el, k0, k1):
    """X = (2^M + m) << (k - k0) for binade k in [k0, k1]; weight 2^(k0 - M)."""
    M, b = d.M, d.b
    nk = k1 - k0
    sw = max(1, nk.bit_length())
    el0 = (d.bias + k0) % (1 << b)
    shv, _ = fp.prefix_add(g, list(el), fp.const_bits((-el0) % (1 << b), b))
    sh = shv[:sw]
    W = M + 1 + nk
    cur = list(m) + [1] + [0] * nk
    for i, sb in enumerate(sh):
        a = 1 << i
        cur = [g.MUX(sb, cur[j - a] if j >= a else 0, cur[j]) for j in range(W)]
    return cur


def const_mul(g, X, L, W):
    rows = []
    for i in range(L.bit_length()):
        if (L >> i) & 1:
            rows.append([0] * i + list(X))
    return add_rows(g, rows, W)


def pred_exp(g, d, m, el, k0, k1, neg, mitch, q, r):
    M, bias = d.M, d.bias
    X = fixed_x(g, d, m, el, k0, k1)
    L = round(LOG2E * (1 << q))
    F = M - k0 + q  # fraction bits of Y
    Wy = F + max(1, (int(2 ** (k1 + 1) * LOG2E) + 1).bit_length()) + 1
    Y = const_mul(g, X, L, Wy)
    I = Y[F:]
    f = Y[F - r : F] if F >= r else [0] * (r - F) + Y[:F]
    if mitch:
        tab = (f[-M:] if r >= M else [0] * (M - r) + f) + [0]
    else:

        def tv(i):
            fm_ = (i + 0.5) / (1 << r)
            if neg:
                return round((1 << M) * (2 ** (1 - fm_) - 1))
            return round((1 << M) * (2**fm_ - 1))

        tab = fa.table(g, fp.cols_from(tv, r, M + 1), r, f, "sop")
    if not neg:
        c0 = (bias - 1) << M  # sinh = e^x / 2
        rows = [fp.const_bits(c0, 16), [0] * M + list(I), tab]
    else:
        w = len(I)
        c0 = (((bias - 1) << M) + (1 << M) - (1 << (w + M))) % (1 << 16)
        if mitch:  # 2^(1-f) ~ 2 - f  -> mantissa = 2^M - f
            tab = None
        rows = [fp.const_bits(c0, 16), [0] * M + [g.NOT(i) for i in I]]
        if tab is None:
            ff = f[-M:] if r >= M else [0] * (M - r) + f
            rows[0] = fp.const_bits(
                (c0 + (1 << M) + 1) % (1 << 16), 16
            )  # 2^M - f = 2^M + ~f + 1
            rows.append([c ^ 1 for c in ff] + [1] * (16 - M))  # sign-extended ~f
        else:
            rows.append(tab)
    if not neg:
        out = add_rows(g, [r_ + [0] * (17 - len(r_)) for r_ in rows], 17)
        ovf = g.OR(out[16], g.OR(out[15], g.AND_n(out[M:15])))
        inf = ((1 << (15 - M)) - 1) << M
        return [
            g.OR(g.AND(ovf, (inf >> j) & 1), g.AND(g.NOT(ovf), o))
            for j, o in enumerate(out[:16])
        ]
    return add_rows(g, rows, 16)


def pred_quant(g, d, m, el, k0, k1, s):
    """sigmoid near 0: word(1/2) +/- |x| * 2^(M-1+s)."""
    M, bias = d.M, d.bias
    X = fixed_x(g, d, m, el, k0, k1)  # weight 2^(k0-M)
    # target units: 1 lsb of word = 2^-(M+1) (pos) -> multiply x by 2^(M+1)/... use scale
    # pos: delta = x * 2^(M-1); neg: delta = x * 2^M.  delta = X * 2^(k0-M+M-1+s) = X*2^(k0-1+s)
    half = (bias - 1) << M
    sh = k0 - 1  # pos shift exponent; neg is one more (mux on s)
    W = len(X)
    Xs = [g.MUX(s, X[j - 1] if j >= 1 else 0, X[j]) for j in range(W)] + [
        g.AND(s, X[-1])
    ]
    # rounding: take bits >= 2^0 after scaling by 2^sh, add half
    if sh >= 0:
        D = [0] * sh + Xs
    else:
        cut = -sh
        rb = Xs[cut - 1] if cut - 1 < len(Xs) else 0
        D = Xs[cut:]
        D, _ = fp.prefix_add(g, D + [0], [0] * (len(D) + 1), rb)
    D = (D + [0] * 16)[:16]
    Dx = [g.XOR(b, s) for b in D]  # two's complement negate when s
    out, _ = fp.prefix_add(g, Dx, fp.const_bits(half, 16), s)
    return out


def build(bench, arch, script="sop", q=12, r=9, w=0):
    d = fp.window_decomp(bench)
    E, M, b = d.E, d.M, d.b
    F = fp.fm.ref_table(bench)
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M : M + E], x[15]
    el = e[:b]
    cin = list(m) + list(el) + ([s] if d.sdep else [])
    n = len(cin)
    regs = parse(arch)
    zero = [0] * 16
    P = list(zero)
    for kind, k0, k1, side in regs:
        if kind == "bsplit":
            continue
        if kind == "ident":
            pw = list(x[:15]) + [0 if d.odd else x[15]]
        elif kind in ("exp", "mitch"):
            pw = pred_exp(g, d, m, el, k0, k1, side == 1, kind == "mitch", q, r)
        elif kind == "quant":
            pw = pred_quant(g, d, m, el, k0, k1, s)
        else:
            raise ValueError(kind)
        sel = g.OR_n(
            [fp.eq_const(g, el, (d.bias + k) % (1 << b)) for k in range(k0, k1 + 1)]
        )
        if side is not None and d.sdep:
            sel = g.AND(sel, s if side == 1 else s ^ 1)
        P = [g.OR(p, g.AND(sel, w)) for p, w in zip(P, pw)]
    # exact mismatch table over the core inputs
    Psim = g.simulate(P)
    emap = {}
    for s2, e2 in d.live:
        emap[(e2 % (1 << b), s2 if d.sdep else 0)] = e2
    bs = [k for kind, k0, k1, _ in regs if kind == "bsplit" for k in range(k0, k1 + 1)]

    pvw = {}

    def cval(v):
        pvw[v] = (None, None)
        mm, ell = v & ((1 << M) - 1), (v >> M) & ((1 << b) - 1)
        ss = (v >> (M + b)) & 1 if d.sdep else 0
        e2 = emap.get((ell, ss))
        if e2 is None:
            return 0
        if (e2 - d.bias) in bs:
            return 0
        xx = (ss << 15) | (e2 << M) | mm
        want = F[xx] & (0x7FFF if d.odd else 0xFFFF)
        pv = sum(((Psim[j] >> xx) & 1) << j for j in range(16))
        pvw[v] = (pv, want)
        return want ^ pv

    cv = [cval(v) for v in range(1 << n)]
    if w:  # hybrid: narrow signed additive residual where it fits, XOR patch elsewhere
        rv = [0] * (1 << n)
        for v in range(1 << n):
            pv, want = pvw[v]
            if pv is None or pv == 0:
                continue
            dlt = ((want - pv + 0x8000) % 0x10000) - 0x8000
            if -(1 << (w - 1)) <= dlt < (1 << (w - 1)):
                rv[v] = dlt % (1 << w)
                cv[v] = 0
        Rt = fa.table(g, fp.cols_from(lambda v: rv[v], n, w), n, cin, script)
        Rt = Rt + [Rt[-1]] * (16 - w)
        P, _ = fp.prefix_add(g, P, Rt)
    nz = sum(1 for c in cv if c)
    C = fa.table(g, fp.cols_from(lambda v: cv[v], n, 16), n, cin, script)
    core = [g.XOR(p, c) for p, c in zip(P, C)]
    if bs:  # per-binade m-only tables, AND-OR muxed by exponent decode
        for k in bs:
            e2 = d.bias + k
            xx0 = e2 << M
            tv = [F[xx0 | mm] & (0x7FFF if d.odd else 0xFFFF) for mm in range(1 << M)]
            tb = fa.table(g, fp.cols_from(tv.__getitem__, M, 16), M, m, script)
            sel = fp.eq_const(g, el, e2 % (1 << b))
            if d.sdep:
                sel = g.AND(sel, s ^ 1)
            core = [g.OR(c, g.AND(sel, t)) for c, t in zip(core, tb)]
    outs = fe_and_mux(g, d, core, x, script)
    return g, outs, f"patch_nonzero={nz}/{1 << n}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=("ex208", "ex210", "ex228", "ex230"))
    ap.add_argument("arch")
    ap.add_argument("--script", default="sop", choices=sorted(fa.SCRIPTS))
    ap.add_argument("-q", type=int, default=12)
    ap.add_argument("-r", type=int, default=9)
    ap.add_argument(
        "-w", type=int, default=0, help="additive residual width (0 = pure XOR patch)"
    )
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if not 0 <= a.w <= 16 or a.q < 0 or a.r < 1:
        ap.error("use 0 <= w <= 16, q >= 0 and r >= 1")
    g, outs, info = build(a.bench, a.arch, a.script, a.q, a.r, a.w)
    if not fp.check_fast(a.bench, g, outs):
        print(a.bench, a.arch, "SIM_FAIL", info)
        sys.exit(1)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    ands, lev = g.write(a.out, outs)
    print(a.bench, a.arch, a.script, "ok", ands, lev, info, flush=True)
