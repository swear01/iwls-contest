#!/usr/bin/env python3
"""Round-6 hyperbolic / sigmoid seeds (ex208 ex209 ex210 ex228 ex229 ex230).

Shared front/back end = fpunary window decomposition (binade classes K/I/G, Fe table for
specials and saturation, odd functions share one s=0 core and flip the sign bit).  The core
(the output word as an integer over (m, e_low[, s])) is realised by different architectures:

  res<k>      binade compression + direct residual: v = H[seg] + R(v), seg = binade bits + top k
              mantissa bits, H = segment minimum (ABC table), R = narrow residual table over all
              core inputs; one adder.
  pwl<k>      piecewise linear + sparse correction: seg as above, u = low mantissa bits reversed
              on decreasing segments, pred = A[seg] + B[seg]*u' (shared multiplier, AND array +
              Dadda), out = pred XOR C(core inputs); C is a sparse XOR table (mostly-zero, ABC).
  sig<k>      sigmoid sign complement: one core T(m, e_low) = sigma(-|x|) word (negative side);
              s=1 -> T, s=0 -> ONE - round(2^(M+1) * T) by an exponent-driven right shift, then
              a sparse XOR patch on the core inputs (+s) for double-rounding/tie mismatches.
              The positive side core is ``pwl``/``res``-free: it reuses the negative table.
  win/<sc>    control: existing fpunary direct window table (not a new structure).

Every circuit is simulated on all 65536 inputs against ref/exNNN.py before writing.

    python3 gen/seed6/hyper.py ex208 res3 --out out/ex208-res3.aig
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse

import fpunary as fp
import fpunary_abc as fa
import fpunary_model as fm
from aiglib import AIG


def core_vals(d):
    cc, n = fp.window_core_cols(d)
    vals = [sum(((cc[j] >> v) & 1) << j for j in range(16)) for v in range(1 << n)]
    return vals, n


def fe_and_mux(g, d, core, x, script="sop"):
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


def split(n, M, k):
    """segment = top (n-M) + k bits, u = low M-k bits"""
    return M - k


def res_core(g, vals, n, cin, M, k, script):
    lo = split(n, M, k)
    nseg = n - lo
    H = [min(vals[(sg << lo) | u] for u in range(1 << lo)) for sg in range(1 << nseg)]
    R = [vals[v] - H[v >> lo] for v in range(1 << n)]
    W = 16
    h = fa.table(g, fp.cols_from(lambda sg: H[sg], nseg, W), nseg, cin[lo:], script)
    rb = max(max(R), 1).bit_length()
    r = fa.table(g, fp.cols_from(lambda v: R[v], n, rb), n, cin, script)
    s, _ = fp.prefix_add(g, h, r + [0] * (W - rb))
    return s, rb


def pwl_core(g, vals, n, cin, M, k, script):
    lo = split(n, M, k)
    nseg = n - lo
    U = 1 << lo
    A, B, D = [], [], []
    for sg in range(1 << nseg):
        ys = [vals[(sg << lo) | u] for u in range(U)]
        dec = ys[-1] < ys[0]
        if dec:
            ys = ys[::-1]
        mu = (U - 1) / 2
        my = sum(ys) / U
        sl = sum((u - mu) * (y - my) for u, y in enumerate(ys)) / max(
            1e-9, sum((u - mu) ** 2 for u in range(U))
        )
        b = max(0, round(sl))
        cnt = {}
        for u, y in enumerate(ys):
            cnt[y - b * u] = cnt.get(y - b * u, 0) + 1
        a = max(cnt, key=cnt.get)
        A.append(a & 0xFFFF)
        B.append(b)
        D.append(1 if dec else 0)
    wb = max(max(B), 1).bit_length()
    W = 16
    tab = fa.table(
        g,
        fp.cols_from(
            lambda sg: A[sg] | (B[sg] << W) | (D[sg] << (W + wb)), nseg, W + wb + 1
        ),
        nseg,
        cin[lo:],
        script,
    )
    a, bb, dd = tab[:W], tab[W : W + wb], tab[W + wb]
    u = [g.XOR(c, dd) for c in cin[:lo]]
    cols = [[a[w]] for w in range(W)]
    for i in range(wb):
        for j in range(lo):
            if i + j < W:
                cols[i + j].append(g.AND(bb[i], u[j]))
    pred = fp.reduce_columns(g, cols)

    def predv(v):
        sg, uu = v >> lo, v & (U - 1)
        if D[sg]:
            uu = U - 1 - uu
        return (A[sg] + B[sg] * uu) & 0xFFFF

    C = [vals[v] ^ predv(v) for v in range(1 << n)]
    nz = sum(1 for c in C if c)
    cor = fa.table(g, fp.cols_from(lambda v: C[v], n, W), n, cin, script)
    return [g.XOR(p, c) for p, c in zip(pred, cor)], nz


def build(bench, arch, script="sop"):
    d = fp.window_decomp(bench)
    E, M = d.E, d.M
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M : M + E], x[15]
    info = ""
    if arch.startswith("sig"):
        return build_sig(bench, d, int(arch[3:]) if arch[3:] else 0, script)
    vals, n = core_vals(d)
    cin = list(m) + list(e[: d.b]) + ([s] if d.sdep else [])
    if arch.startswith("res"):
        core, rb = res_core(g, vals, n, cin, M, int(arch[3:]), script)
        info = f"resbits={rb}"
    elif arch.startswith("pwl"):
        core, nz = pwl_core(g, vals, n, cin, M, int(arch[3:]), script)
        info = f"corr_nonzero={nz}/{1 << n}"
    elif arch.startswith("win"):
        core = fa.table(
            g, fp.cols_from(lambda v: vals[v], n, 16), n, cin, arch[3:] or "sop"
        )
    else:
        raise ValueError(arch)
    return g, fe_and_mux(g, d, core, x, script), info


def build_sig(bench, d, k, script):
    """sigma(x) = 1 - sigma(-x): one negative-side core shared by both signs."""
    E, M, bias = d.E, d.M, d.bias
    F = fm.ref_table(bench)
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M : M + E], x[15]
    es = sorted({ee for _, ee in d.live})
    b = next(bb for bb in range(E + 1) if len({ee % (1 << bb) for ee in es}) == len(es))
    n = M + b
    emap = {ee % (1 << b): ee for ee in es}

    def T(v):
        mm, el = v & ((1 << M) - 1), v >> M
        ee = emap.get(el, es[0])
        return F[0x8000 | (ee << M) | mm]

    tv = [T(v) for v in range(1 << n)]
    cin = list(m) + list(e[:b])
    if k:
        core, _ = pwl_core(g, tv, n, cin, M, k, script)
    else:
        core = fa.table(g, fp.cols_from(lambda v: tv[v], n, 16), n, cin, script)
    # positive side: ONE - round(2^(M+1) * y); y = (2^M + f) * 2^(Ey - bias - M)
    # 2^(M+1) y = (2^M+f) * 2^(Ey - bias + 1); shift right by sh = bias - 1 - Ey (>= 1 since y < 0.5)
    ONE = bias << M
    ey = core[M : M + E]
    f = core[:M]
    hid = g.OR_n(ey)
    sig = list(f) + [hid]  # M+1 bits
    # sh = (bias-1) - Ey, computed as (bias-1) + ~Ey + 1
    nsh = max(1, (M + 2).bit_length())
    shv, _ = fp.prefix_add(g, fp.const_bits(bias - 1, E), [c ^ 1 for c in ey], 1)
    big = g.OR_n(shv[nsh:]) if len(shv) > nsh else 0
    sh = shv[:nsh]
    # right shift with a round (half-up) bit: compute (sig << 1) >> sh then add 1, drop lsb
    W = M + 2
    cur = [0] + sig  # sig*2
    for i, sb in enumerate(sh):
        amt = 1 << i
        cur = [g.MUX(sb, cur[j + amt] if j + amt < W else 0, cur[j]) for j in range(W)]
    cur = [g.AND(c, big ^ 1) for c in cur]
    rr, _ = fp.prefix_add(g, cur, [1] + [0] * (W - 1))
    R = rr[1:] + [0]
    R = (R + [0] * 16)[:16]
    pos, _ = fp.prefix_add(g, fp.const_bits(ONE, 16), [c ^ 1 for c in R], 1)
    core2 = [g.MUX(s, core[j], pos[j]) for j in range(16)]

    # sparse patch over (m, e_low, s): compare against the true core of the live binades
    def posv(v):
        mm, el = v & ((1 << M) - 1), v >> M
        ee = emap.get(el, es[0])
        y = T(v)
        eyv, fv = (y >> M) & ((1 << E) - 1), y & ((1 << M) - 1)
        sigv = (fv | (1 << M)) if eyv else fv
        shn = bias - 1 - eyv
        r = (((sigv << 1) >> shn) + 1) >> 1 if shn < (1 << nsh) and shn >= 0 else 0
        return (ONE - r) & 0xFFFF, F[(ee << M) | mm]

    cl = []
    nz = 0
    for v in range(1 << (n + 1)):
        if v >> n:
            c = 0
        else:
            p, want = posv(v)
            ee = emap.get(v >> M, es[0])
            if d.cls.get((0, ee), ("?",))[0] != "G":
                want = p
            c = p ^ want
        nz += c != 0
        cl.append(c)
    pin = cin + [s]
    cor = fa.table(g, fp.cols_from(lambda v: cl[v], n + 1, 16), n + 1, pin, script)
    core3 = [g.XOR(a, c) for a, c in zip(core2, cor)]
    # Fe: sigmoid is not odd; sdep core handled via s mux above
    d2 = d
    d2.odd = False
    outs = fe_and_mux(g, d2, core3, x, script)
    return g, outs, f"patch_nonzero={nz}"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("bench")
    ap.add_argument("arch")
    ap.add_argument("--script", default="sop")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    g, outs, info = build(a.bench, a.arch, a.script)
    ok = fp.check_fast(a.bench, g, outs)
    if not ok:
        print(a.bench, a.arch, "SIM_FAIL", info)
        sys.exit(1)
    ands, lev = g.write(a.out, outs)
    print(a.bench, a.arch, a.script, "ok", ands, lev, info, flush=True)
