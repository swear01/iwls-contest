#!/usr/bin/env python3
"""Alternative architectures for fp power-3 family (cube, cbrt, rcube, rcbrt; ex216-219, ex236-239).

Built on the core/Fe decomposition of fpunary.power_decomp (residue r=(e-bias) mod k, core(m,r)->c,
Fe(s,e,chi,z,t)).  New core structures:
  tab    monolithic core table (control, = fpunary pow/sop)
  bipXY  fpunary bipartite core (control)
  rpar   class-parallel: one table per class (residue r for k=3, else top mantissa bit), one-hot
         AND-OR select; for k=3 the one-hot residue is decoded directly from e (mod-3 decode)
  segA   interval difference: c = Base(top A bits of (r,m)) + Delta(r,m), Delta narrow
  sxXY   approximation + sparse correction: c = (T1(x0,x1) + T2(x0,x2)) XOR Fix(v), Fix sparse
New exponent structures:
  ser/par  fpunary monolithic / per-chi Fe tables (control)
  q3       carry path independent: B(s,e,z,t) table + (chi & ~X) adder, small flag table for
           (s_out, selC, selN) -- the exponent offset never goes through a wide table
Usage: python3 gen/seed6/pow3.py BENCH CORE FE OUTDIR
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]


import fpunary as fu
import fpunary_abc as fa
from aiglib import AIG


def r_onehot(g, d, e, T):
    """Direct decode of residue classes from e (k=3: mod-3 one-hot), table over E bits."""
    cols = fu.cols_from(lambda v: 1 << d.rtab[v], d.E, d.k)
    return fa.table(g, cols, d.E, e, "sop", T)


def r_bits(g, d, e, T):
    k = d.k
    if k == 1:
        return []
    if k == 2:
        return [e[0] ^ 1] if d.bias & 1 else [e[0]]
    rb = (k - 1).bit_length()
    return fa.table(g, fu.cols_from(lambda v: d.rtab[v], d.E, rb), d.E, e, "sop", T)


def core_vals(d):
    rb = (d.k - 1).bit_length()
    cc = fu.core_cols(d, rb)
    n = d.M + rb
    return (
        [sum(((cc[j] >> v) & 1) << j for j in range(len(cc))) for v in range(1 << n)],
        n,
        len(cc),
    )


def build_core(g, d, kind, m, e, T):
    M = d.M
    W = M + d.h
    if kind == "rpar":
        if d.k > 1:
            oh = r_onehot(g, d, e, T)
            parts = []
            for rr in range(d.k):
                parts.append(
                    fa.table(
                        g,
                        fu.cols_from(lambda v, rr=rr: d.core[rr][v], M, W),
                        M,
                        list(m),
                        "sop",
                        T,
                    )
                )
            sel = oh
        else:  # class by top mantissa bit
            t = m[M - 1]
            sel = [t ^ 1, t]
            parts = []
            for hb in (0, 1):
                parts.append(
                    fa.table(
                        g,
                        fu.cols_from(
                            lambda v, hb=hb: d.core[0][v | (hb << (M - 1))], M - 1, W
                        ),
                        M - 1,
                        list(m[: M - 1]),
                        "sop",
                        T,
                    )
                )
        return [
            g.OR_n([g.AND(s_, p[j]) for s_, p in zip(sel, parts)]) for j in range(W)
        ]
    if (
        kind == "arith"
    ):  # exact cube S^3 by two Dadda multipliers + per-normalisation RNE
        assert d.fn == "cube"
        S = list(m) + [1]
        n1 = M + 1

        def mul(a, b):
            cols = [[] for _ in range(len(a) + len(b))]
            for i, ai in enumerate(a):
                for j, bj in enumerate(b):
                    cols[i + j].append(
                        g.AND(ai, bj) if not (isinstance(ai, int) and ai == 1) else bj
                    )
            return fu.reduce_columns(g, cols)

        P = mul(mul(S, S), S)
        P = (P + [0] * (3 * n1))[: 3 * n1]
        top3 = 3 * M + 2
        branches = []
        for nv in range(3):
            sh = 2 * M + nv
            top = P[sh : sh + M + 1]
            inc = g.AND(P[sh - 1], g.OR(g.OR_n(P[: sh - 1]), top[0]))
            sig, _cy = fu.ripple_add(g, top, [0] * len(top), inc)
            # c = sig + (nv - 1) * 2^M, sig in [2^M, 2^(M+1)]: hi = nv + carry
            car = (
                sig[M] ^ 1 if True else 0
            )  # sig[M]==0 only when rounding carried to 2^(M+1)
            hi, _ = fu.ripple_add(g, fu.const_bits(nv, 2), [car, 0])
            branches.append(sig[:M] + hi)
        n2, n1b = P[top3], P[top3 - 1]
        return [g.MUX(n2, b2, g.MUX(n1b, b1, b0)) for b0, b1, b2 in zip(*branches)][:W]
    r = r_bits(g, d, e, T)
    vals, n, W = core_vals(d)
    inp = list(m) + r
    if kind == "tab":
        return fa.table(g, fu.cols_from(lambda v: vals[v], n, W), n, inp, "sop", T)
    if kind.startswith("bip"):
        return fu.bipartite_core(g, vals, n, inp, int(kind[3]), int(kind[4]), "sop", T)[
            :W
        ]
    if kind.startswith("seg"):
        A = int(kind[3:])
        sh = n - A
        base = {}
        for v in range(1 << n):
            base[v >> sh] = min(base.get(v >> sh, 1 << 30), vals[v])
        delta = [vals[v] - base[v >> sh] for v in range(1 << n)]
        nb = max(max(delta), 1).bit_length()
        Wb = W + 1
        B = fa.table(g, fu.cols_from(lambda u: base[u], A, Wb), A, inp[sh:], "sop", T)
        D = fa.table(g, fu.cols_from(lambda v: delta[v], n, nb), n, inp, "sop", T)
        s, _ = fu.prefix_add(g, B, D + [0] * (Wb - nb))
        return s[:W]
    if kind.startswith("sx"):
        a0, a1 = int(kind[2]), int(kind[3])
        a2 = n - a0 - a1
        Wm = W + 1
        mask = (1 << Wm) - 1
        T1, T2 = {}, {}
        for x0 in range(1 << a0):
            for x2 in range(1 << a2):
                dv = [
                    vals[(x0 << (a1 + a2)) | (x1 << a2) | x2]
                    - vals[(x0 << (a1 + a2)) | (x1 << a2)]
                    for x1 in range(1 << a1)
                ]
                T2[(x0, x2)] = round(sum(dv) / len(dv))
            for x1 in range(1 << a1):
                res = [
                    vals[(x0 << (a1 + a2)) | (x1 << a2) | x2] - T2[(x0, x2)]
                    for x2 in range(1 << a2)
                ]
                T1[(x0, x1)] = sorted(res)[
                    len(res) // 2
                ]  # median -> most residuals exactly 0
        approx = [
            (
                T1[(v >> (a1 + a2), (v >> a2) & ((1 << a1) - 1))]
                + T2[(v >> (a1 + a2), v & ((1 << a2) - 1))]
            )
            & mask
            for v in range(1 << n)
        ]
        fix = [(vals[v] ^ approx[v]) & ((1 << W) - 1) for v in range(1 << n)]
        x2b, x1b, x0b = inp[:a2], inp[a2 : a2 + a1], inp[a2 + a1 : n]
        t1 = fa.table(
            g,
            fu.cols_from(
                lambda u: T1[(u >> a1, u & ((1 << a1) - 1))] & mask, a0 + a1, Wm
            ),
            a0 + a1,
            x1b + x0b,
            "sop",
            T,
        )
        t2 = fa.table(
            g,
            fu.cols_from(
                lambda u: T2[(u >> a2, u & ((1 << a2) - 1))] & mask, a0 + a2, Wm
            ),
            a0 + a2,
            x2b + x0b,
            "sop",
            T,
        )
        s, _ = fu.prefix_add(g, t1, t2)
        fx = fa.table(g, fu.cols_from(lambda v: fix[v], n, W), n, inp, "sop", T)
        return [g.XOR(s[j], fx[j]) for j in range(W)]
    raise ValueError(kind)


def build_fe_q3(g, d, e, s, chi, z, ts, T):
    """Exponent = B(s,e,z,t) + (chi & ~X(s,e,z,t)); flags (so, selC, selN) from a narrow table."""
    E, h, nt = d.E, d.h, len(d.thr)
    import itertools

    B, X = {}, {}
    for s_ in (0, 1):
        for e_ in range(1 << E):
            for z_ in (0, 1):
                for t_ in itertools.product((0, 1), repeat=nt):
                    eos = {
                        c: fu.fe_lookup(d, s_, e_, c, z_, t_)[1]
                        for c in range(1 << h)
                        if (s_, e_, c, z_) + t_ in d.fe
                    }
                    key = (s_, e_, z_) + t_
                    if not eos:
                        B[key], X[key] = fu.fe_lookup(d, s_, e_, 0, z_, t_)[1], 1
                        continue
                    c0 = min(eos)
                    for b0, x0 in ((eos[c0] - c0, 0), (eos[c0], 1)):
                        if all(eos[c] == (b0 if x0 else b0 + c) for c in eos):
                            B[key], X[key] = b0 & ((1 << E) - 1), x0
                            break
                    else:
                        raise RuntimeError(
                            f"q3: exponent not affine in chi at {key}: {eos}"
                        )

    def fbx(v):
        e_ = v & ((1 << E) - 1)
        s_ = (v >> E) & 1
        z_ = (v >> (E + 1)) & 1
        t_ = tuple((v >> (E + 2 + i)) & 1 for i in range(nt))
        k = (s_, e_, z_) + t_
        return B[k] | (X[k] << E)

    n1 = E + 2 + nt
    bx = fa.table(g, fu.cols_from(fbx, n1, E + 1), n1, list(e) + [s, z] + ts, "sop", T)
    b, xm = bx[:E], bx[E]
    ce = [g.AND(c, xm ^ 1) for c in chi]
    eo, _ = fu.prefix_add(g, b, ce + [0] * (E - len(ce)))

    def ffl(v):
        e_ = v & ((1 << E) - 1)
        v >>= E
        s_ = v & 1
        v >>= 1
        c = v & ((1 << h) - 1)
        v >>= h
        z_ = v & 1
        v >>= 1
        t_ = tuple((v >> i) & 1 for i in range(nt))
        so, _, sc, sn = fu.fe_lookup(d, s_, e_, c, z_, t_)
        return so | (sc << 1) | (sn << 2)

    n2 = E + 1 + h + 1 + nt
    fl = fa.table(
        g, fu.cols_from(ffl, n2, 3), n2, list(e) + [s] + list(chi) + [z] + ts, "sop", T
    )
    return eo, fl[0], fl[1], fl[2]


def build(bench, core, fe, T=30):
    d = fu.power_decomp(bench)
    E, M = d.E, d.M
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M : M + E], x[15]
    c = build_core(g, d, core, m, e, T)
    clo, chi = c[:M], c[M : M + d.h]
    z = g.OR_n(m)
    ts = [fu.const_ge(g, m, t) for t in d.thr]
    if fe == "q3":
        eo, so, selc, seln = build_fe_q3(g, d, e, s, chi, z, ts, T)
    elif fe == "ser":
        cols, n = fu.fe_cols(d)
        f = fa.table(g, cols, n, list(e) + [s] + chi + [z] + ts, "sop", T)
        eo, so, selc, seln = f[:E], f[E], f[E + 1], f[E + 2]
    else:
        raise ValueError(fe)
    mo = [g.AND(selc, cj) for cj in clo]
    top = d.nanm.bit_length() - 1
    mo[top] = g.OR(mo[top], seln)
    return g, mo + eo + [so]


def main():
    bench, core, fe, outdir = sys.argv[1:5]
    g, outs = build(bench, core, fe)
    outs, nexc = fu.patch_exceptions(bench, g, outs)
    ok = fu.check_fast(bench, g, outs)
    Path(outdir).mkdir(parents=True, exist_ok=True)
    p = Path(outdir) / f"{bench}_{core}-{fe}.aig"
    if not ok:
        raise ValueError("self-check failed")
    a, l = g.write(p, outs)
    print(f"{bench}\t{core}-{fe}\t{a}\t{l}\t{nexc}\t{p.resolve()}", flush=True)


if __name__ == "__main__":
    main()
