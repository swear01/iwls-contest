#!/usr/bin/env python3
"""Build log10 and ln seeds with a predicted output exponent.

For x = 2^p (1+f), the result is p*K + L(f) where L(f) = log_b(1+f).
For p outside {0, -1}, the result binade is k0 = floor(log2(|p|K))
or one of its neighbours. An exponent ROM supplies |p|K in units of
the predicted binade and two exponent candidates. A carry or borrow
selects the exponent. Direct fraction tables cover p in {0, -1}.
Shared exact-match XOR decoders correct residual rounding errors.

  shift   Share an L ROM and scale with a one-hot shifter.
  bank    Round L independently in each binade and select one ROM.
  bip     Approximate L as A(f_hi,f_mid) + B(f_hi,f_lo) and merge the
          terms with the exponent offset using carry-save addition.

    python3 gen/seed7/binlog.py ex225 --arch bip --G 12 --out out/ex225.aig
"""

import argparse
import importlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from aiglib import AIG
from logtab import SCRIPTS, rom

INFO = {
    "ex225": (5, 10, "log10"),
    "ex223": (5, 10, "ln"),
    "ex205": (8, 7, "log10"),
    "ex203": (8, 7, "ln"),
}


def padd(g, a, b, cin=0):
    n = len(a)
    G = [g.AND(x, y) for x, y in zip(a, b)]
    P = [g.XOR(x, y) for x, y in zip(a, b)]
    G[0] = g.OR(G[0], g.AND(P[0], cin))
    Gs, Ps, d = list(G), list(P), 1
    while d < n:
        nG, nP = list(Gs), list(Ps)
        for i in range(d, n):
            nG[i] = g.OR(Gs[i], g.AND(Ps[i], Gs[i - d]))
            nP[i] = g.AND(Ps[i], Ps[i - d])
        Gs, Ps, d = nG, nP, d * 2
    return [g.XOR(P[0], cin)] + [g.XOR(P[i], Gs[i - 1]) for i in range(1, n)]


def build(bench, arch="shift", G=3, a0=4, a1=3, maxexc=6000, script="db"):
    E, M, fn = INFO[bench]
    K = math.log10(2) if fn == "log10" else math.log(2)
    LF = math.log10 if fn == "log10" else math.log
    bias, em = (1 << (E - 1)) - 1, (1 << E) - 1
    ref = importlib.import_module(bench).f
    F = [ref(v) for v in range(1 << 16)]
    g = AIG(16)
    x = g.inputs
    f, e, s = x[:M], x[M : M + E], x[15]
    main = [p for p in range(1 - bias, em - bias) if p not in (0, -1)]
    k0 = {p: math.floor(math.log2(abs(p) * K)) for p in main}
    ks = sorted(set(k0.values()))
    kmin = min(ks)
    WU = M + G + 2

    # exponent ROM fields
    def erow(ev):
        p = ev - bias
        if p not in k0:
            return {"off": 0, "ha": 0, "hb": 0, "neg": 0, "grp": 0}
        a, k = abs(p), k0[p]
        off = round(a * K / 2**k * 2 ** (M + G))
        neg = int(p < 0)
        if arch == "bip" and neg:
            off += 2
        return {
            "off": off % (1 << WU),
            "ha": k + bias,
            "hb": k + bias + (1 if p > 0 else -1),
            "neg": neg,
            "grp": 1 << ks.index(k),
        }

    rows = [erow(ev) for ev in range(1 << E)]
    widths = {"off": WU, "ha": E, "hb": E, "neg": 1, "grp": len(ks)}
    order = ["off", "ha", "hb", "neg", "grp"]
    words = []
    for r in rows:
        w, sh = 0, 0
        for k in order:
            w |= r[k] << sh
            sh += widths[k]
        words.append(w)
    bits = rom(g, e, words, sum(widths.values()), script)
    fld, sh = {}, 0
    for k in order:
        fld[k] = bits[sh : sh + widths[k]]
        sh += widths[k]
    off, neg, grp = fld["off"], fld["neg"][0], fld["grp"]
    ha1 = padd(g, fld["ha"], [0] * E, 1)
    hb1 = padd(g, fld["hb"], [0] * E, 1)

    def onehot(vecs):  # vecs[i] for group i, all width WU
        return [
            g.OR_n([g.AND(grp[i], v[j]) for i, v in enumerate(vecs)]) for j in range(WU)
        ]

    def ext(v):
        v = list(v)[:WU]
        return v + [0] * (WU - len(v))

    Lval = [LF(1 + i / (1 << M)) for i in range(1 << M)]
    if arch == "shift":
        WL = M + G - kmin
        Lt = [math.floor(v * 2**WL) for v in Lval]
        lt = rom(g, f, Lt, max(Lt).bit_length(), script)
        lsh = onehot([ext(lt[k - kmin :]) for k in ks])
        U = padd(g, off, [g.XOR(b, neg) for b in lsh], neg)
    elif arch == "bank":
        vecs = []
        for k in ks:
            Lk = [round(v * 2 ** (M + G - k)) for v in Lval]
            vecs.append(ext(rom(g, f, Lk, max(Lk).bit_length(), script)))
        lsh = onehot(vecs)
        U = padd(g, off, [g.XOR(b, neg) for b in lsh], neg)
    else:  # bip
        a2 = M - a0 - a1
        WL = M + G - kmin + 2
        Lt = [v * 2**WL for v in Lval]
        A, B = [0] * (1 << (a0 + a1)), [0] * (1 << (a0 + a2))
        for h in range(1 << a0):
            # slope term B(h, lo): mean over mid of L(h,mid,lo) - L(h,mid,0)
            for lo in range(1 << a2):
                dv = [
                    Lt[(h << (a1 + a2)) | (md << a2) | lo]
                    - Lt[(h << (a1 + a2)) | (md << a2)]
                    for md in range(1 << a1)
                ]
                B[(h << a2) | lo] = math.floor(sum(dv) / len(dv))
            for md in range(1 << a1):
                A[(h << a1) | md] = round(
                    sum(
                        Lt[(h << (a1 + a2)) | (md << a2) | lo] - B[(h << a2) | lo]
                        for lo in range(1 << a2)
                    )
                    / (1 << a2)
                )
        fl, fm, fh = f[:a2], f[a2 : a2 + a1], f[a2 + a1 :]
        At = rom(g, fm + fh, A, max(A).bit_length(), script)
        Bt = rom(g, fl + fh, B, max(max(B), 1).bit_length(), script)
        Av = onehot([ext(At[k - kmin + 2 :]) for k in ks])
        Bv = onehot([ext(Bt[k - kmin + 2 :]) for k in ks])
        Av = [g.XOR(b, neg) for b in Av]
        Bv = [g.XOR(b, neg) for b in Bv]
        sv = [g.XOR(g.XOR(a, b), c) for a, b, c in zip(off, Av, Bv)]
        cv = [0] + [g.MAJ(a, b, c) for a, b, c in zip(off, Av, Bv)][:-1]
        U = padd(g, sv, cv, 0)
    other = g.OR(U[M + G + 1], g.NOT(U[M + G]))

    def pick(j):  # U bit for mantissa position j (j=-1: round)
        alt = g.MUX(neg, U[G + j - 1], U[G + j + 1])
        return g.MUX(other, alt, U[G + j])

    mant = [pick(j) for j in range(M)]
    rb = pick(-1)
    mr = padd(g, mant, [0] * M, rb)
    cy = g.AND(rb, g.AND_n(mant))
    ex0 = [g.MUX(other, b, a) for a, b in zip(fld["ha"], fld["hb"])]
    ex1 = [g.MUX(other, b, a) for a, b in zip(ha1, hb1)]
    exo = [g.MUX(cy, b, a) for a, b in zip(ex0, ex1)]
    outs_main = mr + exo + [neg]
    live = [
        (ev << M) | mv for ev in range(1, em) if ev - bias in k0 for mv in range(1 << M)
    ]
    sim = g.simulate(outs_main)
    fixes = {}
    for xi in live:
        got = sum(((sim[j] >> xi) & 1) << j for j in range(16))
        if got != F[xi]:
            fixes[xi] = got ^ F[xi]
    if len(fixes) > maxexc:
        raise ValueError(f"{len(fixes)} exceptions")
    errs = [
        (g.AND_n([b ^ 1 ^ ((key >> i) & 1) for i, b in enumerate(x[:15])]), d)
        for key, d in fixes.items()
    ]
    outs_main = [
        g.XOR(b, g.OR_n([h for h, d in errs if (d >> j) & 1]))
        for j, b in enumerate(outs_main)
    ]
    # direct tables for p in {0,-1}
    tabs = []
    for p in (0, -1):
        ev = bias + p
        to = rom(g, f, [F[(ev << M) | mv] for mv in range(1 << M)], 16, script)
        sel = g.AND(
            g.AND_n([b ^ 1 ^ ((ev >> i) & 1) for i, b in enumerate(e)]), g.NOT(s)
        )
        tabs.append((sel, to))
    # special/selection ROM over (e, s)
    spec = []
    for v in range(1 << (E + 1)):
        ev, sv = v & em, v >> E
        if sv == 0 and ev - bias in k0:
            spec.append(1 << 16)
        elif sv == 0 and ev - bias in (0, -1):
            spec.append(0)
        else:
            ys = {F[(sv << 15) | (ev << M) | mv] for mv in range(1, 1 << M)}
            y0 = F[(sv << 15) | (ev << M)]
            assert len(ys) == 1
            y = ys.pop()
            spec.append(y0 | ((y ^ y0) << 18))
    nz = g.OR_n(f)
    sw = rom(g, e + [s], spec, 34, script)
    selm = sw[16]
    outs = []
    for j in range(16):
        o = g.OR(g.AND(selm, outs_main[j]), g.XOR(sw[j], g.AND(nz, sw[18 + j])))
        for sel, to in tabs:
            o = g.OR(o, g.AND(sel, to[j]))
        outs.append(o)
    sim = g.simulate(outs)
    for j in range(16):
        exp = sum(((F[v] >> j) & 1) << v for v in range(1 << 16))
        assert sim[j] == exp, f"bit {j} mismatch"
    return g, outs, len(fixes)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=sorted(INFO))
    ap.add_argument("--arch", default="shift", choices=("shift", "bank", "bip"))
    ap.add_argument("--G", type=int, default=3)
    ap.add_argument("--a0", type=int, default=4)
    ap.add_argument("--a1", type=int, default=3)
    ap.add_argument("--script", choices=sorted(SCRIPTS), default="db")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    if a.G < 2:
        ap.error("need at least two guard bits for rounding")
    if a.arch == "bip" and (min(a.a0, a.a1) < 0 or a.a0 + a.a1 > INFO[a.bench][1]):
        ap.error("the bipartite split must fit the mantissa")
    g, outs, n = build(a.bench, a.arch, a.G, a.a0, a.a1, script=a.script)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    print(
        a.bench, a.arch, f"G={a.G}", "exceptions", n, "ands/lev", g.write(a.out, outs)
    )
