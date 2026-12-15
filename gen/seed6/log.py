#!/usr/bin/env python3
"""Reduced-precision fixed-point log_b (ln/log10) with sparse exact XOR correction.

Same datapath as gen/fpunary.py build_log (V = p*Kq + Lq(m), one's complement, leading-one
normalise, round), but the fraction width Q is chosen freely instead of the conservative
M+1-pmin+guard+bitlen(pmax) bound: the old Q carries ~bitlen(|p|) bits only to bound the
p*Kq error.  Inputs whose rounding flips are fixed with shared exact-match XOR decoders
(gen/fpfit.correct_bits).  Kq is applied as a CSD shift-add (fewer adders than plain binary).

    python3 gen/seed6/log.py ex205 --Q 14 --small tab --out x.aig
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse
import math

import fpunary as fu
import fpunary_abc as fa
import fpunary_model as fm
from aiglib import AIG
from fpfit import correct_bits


def csd(k):
    d, i = [], 0
    while k:
        if k & 1:
            r = 2 - (k & 3)
            d.append((i, r))
            k -= r
        k >>= 1
        i += 1
    return d


def build(
    bench,
    Q,
    small="tab",
    adder="ripple",
    tab="sop",
    fe="sop",
    T=60,
    kmode="csd",
    maxexc=4000,
    ltrim=0,
    mode="add",
    G=4,
):
    fmt, fn = fm.bench_info(bench)
    E, M, bias, _nanm = fm.FMTS[fmt]
    F = fm.ref_table(bench)
    em = (1 << E) - 1
    K, LF = fu.LOGK[fn], fu.LOGF[fn]
    main_p = [
        p for p in range(1 - bias, em - bias) if small == "fx" or p not in (0, -1)
    ]
    pos = []
    for p in main_p:
        for mv in range(1 << M):
            v = abs(LF((1 + mv / (1 << M)) * 2.0**p))
            if v > 0:
                pos.append(math.floor(math.log2(v)))
    pmin, pmax = min(pos), max(pos)
    Lq = [math.floor(LF(1 + mv / (1 << M)) * 2**Q) for mv in range(1 << M)]
    if ltrim:  # drop low table bits (kept as zeros): smaller L table
        Lq = [(v >> ltrim) << ltrim for v in Lq]
    g = AIG(16)
    x = g.inputs
    m, e, s = x[:M], x[M : M + E], x[15]
    add = fu.ripple_add if adder == "ripple" else fu.prefix_add
    Wi = pmax + 2
    W = Wi + Q
    pb, _ = add(g, e + [0], fu.const_bits((-bias) % (1 << (E + 1)), E + 1))
    pext = pb + [pb[-1]] * (W - len(pb))
    if mode == "mul" and fn != "log2":
        # structure B: exact log2 as concatenation X = p.L2(m) (Q bits), then V = X*K by one
        # CSD constant multiplier whose partial products are truncated G bits below 2^-Q.
        L2 = [math.floor(math.log2(1 + mv / (1 << M)) * 2**Q) for mv in range(1 << M)]
        lt = fu.smooth_table(g, L2, M, Q, m, tab, T)
        WX = Q + E + 2  # log2 integer part needs the full exponent width
        X = lt + (pb + [pb[-1]] * WX)[: WX - Q]
        Kb = Q + G  # K scaled by 2^Kb; product has Q+Kb fraction bits
        Kq = round(K * 2**Kb)
        WW = WX + G
        Xs = [0] * G + X + [X[-1]] * 8  # X with Q+G fraction bits
        V = None
        for i, r in csd(Kq):
            # term = X*2^i / 2^Kb (in Q+G fraction bits) = Xs shifted right by Kb - i
            k = Kb - i
            t = (Xs[k:] + [Xs[-1]] * WW)[:WW] if k >= 0 else ([0] * (-k) + Xs)[:WW]
            if r < 0:
                t = [b ^ 1 for b in t]
            if V is None:
                V = t if r > 0 else add(g, t, [0] * WW, 1)[0]
            else:
                V, _ = add(g, V, t, 1 if r < 0 else 0)
        V = V[G : G + W]
    else:
        Kq = 1 << Q if fn == "log2" else round(K * 2**Q)
        terms = (
            csd(Kq)
            if kmode == "csd"
            else [(i, 1) for i in range(Kq.bit_length()) if (Kq >> i) & 1]
        )
        P = None
        for i, r in terms:
            sh = [0] * i + pext[: W - i]
            if P is None:
                if r > 0:
                    P = sh
                else:  # -sh = ~sh + 1
                    P, _ = add(g, [b ^ 1 for b in sh], [0] * W, 1)
            elif r > 0:
                P, _ = add(g, P, sh)
            else:
                P, _ = add(g, P, [b ^ 1 for b in sh], 1)
        lt = fu.smooth_table(g, Lq, M, Q, m, tab, T)
        V, _ = add(g, P, lt + [0] * (W - Q))
    neg = V[W - 1]
    U = [g.XOR(b, neg) for b in V[: W - 1]]
    lo = Q + (pmin - M - 1)
    hi = Q + pmax
    assert lo >= 0, "Q too small for pmin"
    u = U[lo : hi + 1]
    nst = (pmax - pmin).bit_length()
    nu, sh = fu.normalize(g, u, nst)
    mant = nu[-1 - M : -1]
    rb = nu[-2 - M]
    mr, cy = add(g, mant, [0] * M, rb)
    WE = E + 1
    shx = [b ^ 1 for b in sh] + [1] * (WE - len(sh))
    e1, _ = add(g, fu.const_bits(bias + pmax, WE), shx, 1)
    eo, _ = add(g, e1, [0] * WE, cy)
    outs_main = mr + eo[:E] + [neg]
    # sparse exact correction of the main path (only where the main path is selected)
    live = set()
    for p in main_p:
        ev = p + bias
        for mv in range(1 << M):
            if not (ev == bias and mv == 0):
                live.add((ev << M) | mv)
    sim = g.simulate(outs_main)
    fixes = {}
    for xi in live:
        got = sum(((sim[j] >> xi) & 1) << j for j in range(16))
        if got != F[xi]:
            fixes[xi] = got ^ F[xi]
    if len(fixes) > maxexc:
        raise ValueError(f"{len(fixes)} exceptions")
    outs_main = correct_bits(g, outs_main, x[:15], fixes)
    tabs = []
    if small == "tab":
        for p in (0, -1):
            ev = bias + p
            tb = [F[(ev << M) | mv] for mv in range(1 << M)]
            to = fa.table(
                g,
                fu.cols_from(lambda v, tb=tb: tb[v], M, 16),
                M,
                m,
                tab if not tab.startswith("bip") else "sop",
                T,
            )
            tabs.append((fu.eq_const(g, e, ev), to))

    def fK(v):
        e_, s_, z = v & em, (v >> E) & 1, v >> (E + 1)
        if (
            s_ == 0
            and 0 < e_ < em
            and (e_ - bias in main_p)
            and not (e_ == bias and z == 0)
        ):
            return 1 << 16
        if s_ == 0 and small == "tab" and e_ - bias in (0, -1):
            return 0
        if s_ == 0 and e_ == bias and z == 0:
            return F[bias << M]
        ys = [F[(s_ << 15) | (e_ << M) | mv] for mv in range(1 << M)]
        assert len(set(ys[1:])) == 1, (e_, s_)
        return ys[z]

    fet = fa.table(g, fu.cols_from(fK, E + 2, 17), E + 2, e + [s, g.OR_n(m)], fe, T)
    Kw, selm = fet[:16], fet[16]
    outs = []
    for j in range(16):
        o = g.OR(g.AND(selm, outs_main[j]), Kw[j])
        for sel, to in tabs:
            o = g.OR(o, g.AND(g.AND(sel, s ^ 1), to[j]))
        outs.append(o)
    assert fu.check_fast(bench, g, outs), "full-domain check failed"
    return g, outs, len(fixes)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench")
    ap.add_argument("--Q", type=int, required=True)
    ap.add_argument("--small", default="tab")
    ap.add_argument("--adder", default="ripple")
    ap.add_argument("--tab", default="sop")
    ap.add_argument("--kmode", default="csd")
    ap.add_argument("--ltrim", type=int, default=0)
    ap.add_argument("--mode", default="add")
    ap.add_argument("--G", type=int, default=4)
    ap.add_argument("--maxexc", type=int, default=4000)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    g, outs, n = build(
        a.bench,
        a.Q,
        a.small,
        a.adder,
        a.tab,
        kmode=a.kmode,
        maxexc=a.maxexc,
        ltrim=a.ltrim,
        mode=a.mode,
        G=a.G,
    )
    a.out.parent.mkdir(parents=True, exist_ok=True)
    ands, lev = g.write(a.out, outs)
    print(
        f"{a.bench} {a.mode} G={a.G} Q={a.Q} {a.small} {a.adder} {a.tab} {a.kmode}: {ands} AND @ {lev}, {n} exceptions"
    )
