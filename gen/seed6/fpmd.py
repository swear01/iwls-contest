#!/usr/bin/env python3
"""Round-6 structural seeds for FP8 mul/div/fmod (ex241 ex242 ex243 ex246 ex247 ex248).

Architectures (all tables derived from ref/exNNN.py and checked exponent-independent):
  mul/div
    effadd  : effective exponent/mantissa encoding (7-in table per operand, prenorm folded in),
              one exponent adder sx = eA +/- eB, mantissa table D(fA,fB) -> (frac, carry),
              normal path exp = sx + c0 + carry, underflow decided directly by sx < T constant
              threshold with a table U(sx,fA,fB); saturation by compare.
    codeadd : no normalizer.  Normal x normal: out = codeA +/- codeB + X(fA,fB) (one 3-operand
              code-domain adder).  Subnormal operands go to side tables L(fA,codeB) / L(codeA,fB),
              normal-underflow by constant threshold on eA +/- eB into U(sx,fA,fB).
  fmod (units form A = mA*2^sA, B = mB*2^sB, d = sA - sB)
    ressum  : parallel residues t_i = 2^(d+i) mod mB (one table per mantissa bit), r = sum a_i t_i,
              then one mod-reduce table and an exact encode table enc(r, sB).
    direct  : monolithic modular table r = (mA * 2^d) mod mB, then enc(r, sB).
Usage: python3 fpmd.py OUTDIR [bench ...]
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import os

import fp8bin_lib as L
from aiglib import AIG

REF = Path(os.environ.get("IWLS_REF", ROOT / "ref"))
BENCH = {
    "ex241": ("mul", 4, 3),
    "ex242": ("div", 4, 3),
    "ex243": ("fmod", 4, 3),
    "ex246": ("mul", 5, 2),
    "ex247": ("div", 5, 2),
    "ex248": ("fmod", 5, 2),
}
HOW = os.environ.get("TABHOW", "dch")


def load_ref(bench):
    import runpy

    return runpy.run_path(str(REF / f"{bench}.py"))["f"]


def bits(v, w):
    return [(v >> i) & 1 for i in range(w)]


def tab(g, fn, ins, nout):
    """Table over input literal list `ins` (LSB first); fn(idx)->int or None (dc=0)."""
    n = len(ins)
    cols = [0] * nout
    for x in range(1 << n):
        v = fn(x) or 0
        for j in range(nout):
            if (v >> j) & 1:
                cols[j] |= 1 << x
    if n <= 3:
        return L.table_bdd(g, cols, ins)
    return L.table(g, cols, ins, how=HOW)


def addc(g, a, b, cin, w):
    return L.add(g, L.zext(a, w), L.zext(b, w), cin, kind="prefix", w=w)


def csa3(g, a, b, c, w):
    a, b, c = L.zext(a, w), L.zext(b, w), L.zext(c, w)
    s = [g.XOR(g.XOR(x, y), z) for x, y, z in zip(a, b, c)]
    cy = [0] + [g.MAJ(x, y, z) for x, y, z in zip(a, b, c)][: w - 1]
    return L.add(g, s, cy, 0, kind="prefix", w=w)


def ge_const(g, v, c):
    """unsigned v >= c"""
    if c <= 0:
        return 1
    if c >= 1 << len(v):
        return 0
    return L.ge_u(g, v, L.const(c, len(v)), kind="prefix")


class Fmt:
    def __init__(self, E, M):
        self.E, self.M = E, M

    def units(self, code):
        e, f = code >> self.M, code & ((1 << self.M) - 1)
        return (f, 0) if e == 0 else ((1 << self.M) + f, e - 1)

    def eff(self, code):
        """(e_eff + M, frac) for nonzero code; normalised mantissa 1.frac."""
        e, f = code >> self.M, code & ((1 << self.M) - 1)
        if e:
            return e + self.M, f
        lz = self.M - (f.bit_length() - 1)
        return 1 - lz + self.M, ((f << lz) - (1 << self.M))


# ------------------------------------------------------------------ mul / div


def derive_md(op, fm, ref):
    """Map (sx, fA, fB) -> magnitude for nonzero, non-NaN operands; checks consistency."""
    M = fm.M
    tbl = {}
    for a in range(1, 0x7F):
        ea, fa = fm.eff(a)
        for b in range(1, 0x7F):
            eb, fb = fm.eff(b)
            sx = ea + eb if op == "mul" else ea - eb
            v = ref(a | (b << 8)) & 0x7F
            k = (sx, fa, fb)
            if tbl.setdefault(k, v) != v:
                raise RuntimeError(f"not exponent-independent at {k}")
    sxs = sorted({k[0] for k in tbl})
    mid = sxs[len(sxs) // 2]
    D = {
        (fa, fb): tbl[(mid, fa, fb)] - (mid << M)
        for fa in range(1 << M)
        for fb in range(1 << M)
        if (mid, fa, fb) in tbl
    }

    def formula(sx, fa, fb):
        return min((sx << M) + D[(fa, fb)], 0x7E)

    T = None
    for t in reversed(sxs):
        if all(formula(*k) == v for k, v in tbl.items() if k[0] == t):
            T = t
        else:
            break
    lo = (
        min(s for (s, fa, fb), v in tbl.items() if v != 0 and s < T)
        if any(v and k[0] < T for k, v in tbl.items())
        else T
    )
    return tbl, D, T, lo


def finish(g, nan, sign, mag, extra=None):
    outs = [g.OR(m, nan) for m in mag[:7]]
    outs.append(g.AND(sign, nan ^ 1))
    return outs


def sat7(g, val, frac_hi=None):
    """val (unsigned list): result min(val, 0x7e)."""
    hi = g.OR_n(val[7:]) if len(val) > 7 else 0
    full = g.AND_n(val[:7])
    s = g.OR(hi, full)
    lo = [g.OR(s, x) for x in val[:7]]
    lo[0] = g.AND(val[0], s ^ 1)  # 0x7e has lsb 0
    return lo


def specials(g, op, a, b):
    za, zb = L.is_zero(g, a), L.is_zero(g, b)
    na, nb = g.AND_n(a), g.AND_n(b)
    nan = g.OR(na, nb)
    if op == "div":
        nan = g.OR(nan, g.AND(za, zb))
    return za, zb, nan


def build_md(bench, arch):
    op, E, M = BENCH[bench]
    fm = Fmt(E, M)
    ref = load_ref(bench)
    tbl, D, T, lo = derive_md(op, fm, ref)
    g = AIG(16)
    x = g.inputs
    a, b = x[0:7], x[8:15]
    sign = g.XOR(x[7], x[15])
    za, zb, nan = specials(g, op, a, b)
    fA, fB = a[:M], b[:M]
    W = E + 3
    dvals = list(D.values())
    dmin = min(v >> M for v in dvals)
    off = (1 << E) + M + 2 if op == "div" else 0  # make sx nonnegative for div
    if arch == "effadd":

        def effcols(code):
            if code == 0 or code == 0x7F:
                return None
            e, f = fm.eff(code)
            return e | (f << W)

        ea = tab(g, effcols, a, W + M)
        eb = tab(g, effcols, b, W + M)
        eA, nfA = ea[:W], ea[W:]
        eB, nfB = eb[:W], eb[W:]
        if op == "mul":
            sxh = addc(g, eA, eB, 0, W + 1)
        else:
            sxh = csa3(g, eA, L.inv(L.zext(eB, W + 1)), L.const(off + 1, W + 1), W + 1)
    else:  # codeadd: sx from raw exponent fields (normal x normal only)
        eA, eB = a[M:], b[M:]
        nfA, nfB = fA, fB
        if op == "mul":
            sxh = addc(g, eA, eB, 0, W + 1)
        else:
            sxh = csa3(g, eA, L.inv(L.zext(eB, W + 1)), L.const(off + 1, W + 1), W + 1)
    # sx as stored = sx + M*2 (mul, eff) etc.  Map table sx -> hw value.
    if arch == "effadd":
        conv = lambda s: s + off
    else:
        conv = lambda s: s - 2 * M + off if op == "mul" else s + off  # raw e = eff - M
    # normal path
    if arch == "effadd":

        def dcol(i):
            fa, fb = i & ((1 << M) - 1), i >> M
            v = D.get((fa, fb))
            return (
                None if v is None else ((v >> M) - dmin) | ((v & ((1 << M) - 1)) << 2)
            )

        dt = tab(g, dcol, nfA + nfB, 2 + M)
        cy, frac = dt[0], dt[2:]
        assert all(((v >> M) - dmin) in (0, 1) for v in dvals)
        # exp = sx + dmin + cy ;  sx_true = hw - off (+M offsets folded in eff encoding)
        # out value = (sx_true<<M) + D  where sx_true is in eff units
        k = (dmin - off) % (1 << (W + 1))
        exp = addc(g, sxh, L.const(k, W + 1), cy, W + 1)
        val = frac + exp
        exp[-1]
        normal = sat7(g, val)
    else:
        # out = codeA +/- codeB + X(fA,fB); for raw codes sx_raw = eA+eB, value = ((sx_raw+2M)<<M)+D
        def xcol(i):
            fa, fb = i & ((1 << M) - 1), i >> M
            v = D.get((fa, fb))
            if v is None:
                return None
            if op == "mul":
                c = v + (2 * M << M) - fa - fb
            else:
                c = (
                    v - fa + fb
                )  # codeA - codeB = (eA-eB)<<M + fa - fb ; sx_eff = eA - eB
            return c % (1 << 10)

        X = tab(g, xcol, fA + fB, 10)
        if op == "mul":
            val = csa3(g, a, b, X, 10)
        else:
            val = csa3(g, a, L.inv(L.zext(b, 10)), X, 10)
            val = addc(g, val, L.const(1, 10), 0, 10)
        normal = sat7(g, val[:9])
        val[9]
    # underflow / low region: hw sx < conv(T)
    tlo, thi = conv(lo), conv(T)
    under = g.AND(ge_const(g, sxh, thi) ^ 1, 1)
    span = thi - tlo
    ub = max(1, (span - 1).bit_length()) if span > 0 else 0
    if span > 0:
        # idx = sxh - tlo (only meaningful when tlo <= sxh < thi)
        idx = addc(g, sxh, L.const((-tlo) % (1 << (W + 1)), W + 1), 0, W + 1)[:ub]
        inrange = ge_const(g, sxh, tlo)

        def ucol(i):
            j, fa, fb = i & ((1 << ub) - 1), (i >> ub) & ((1 << M) - 1), i >> (ub + M)
            if j >= span:
                return None
            return tbl.get((lo + j, fa, fb))

        U = tab(g, ucol, idx + nfA + nfB, 7)
        U = [g.AND(inrange, u) for u in U]
    else:
        U = [0] * 7
    mag = [g.MUX(under, u, n) for u, n in zip(U, normal)]
    if arch == "effadd":
        if op == "mul":
            z = g.OR(za, zb)
            mag = [g.AND(z ^ 1, m) for m in mag]
        else:
            mag = [g.AND(za ^ 1, g.OR(zb, m)) for m in mag]
            mag[0] = g.AND(mag[0], zb ^ 1)
    else:
        sa = L.is_zero(g, a[M:])
        sb = L.is_zero(g, b[M:])
        LA = tab(
            g, lambda i: ref((i & ((1 << M) - 1)) | ((i >> M) << 8)) & 0x7F, fA + b, 7
        )
        LB = tab(g, lambda i: ref(i & 0x7F | ((i >> 7) << 8)) & 0x7F, a + fB, 7)
        mag = [g.MUX(sa, la, g.MUX(sb, lb, m)) for la, lb, m in zip(LA, LB, mag)]
    return g, finish(g, nan, sign, mag)


# ------------------------------------------------------------------ fmod


def build_fmod(bench, arch):
    op, E, M = BENCH[bench]
    Fmt(E, M)
    load_ref(bench)
    g = AIG(16)
    x = g.inputs
    a, b = x[0:7], x[8:15]
    _za, zb, nan = specials(g, op, a, b)
    nan = g.OR(nan, zb)
    W = E
    eA, eB = a[M:], b[M:]
    nzA, nzB = g.OR_n(eA), g.OR_n(eB)
    mA = a[:M] + [nzA]
    mB = b[:M] + [nzB]
    # sA = eA - nzA ; sB = eB - nzB ; d = sA - sB
    sA = addc(g, eA, [nzA] * W, 0, W)  # eA - 1 if nz (adding all ones)
    sB = addc(g, eB, [nzB] * W, 0, W)
    d = csa3(g, sA, L.inv(L.zext(sB, W + 1)), L.const(1, W + 1), W + 1)
    dneg = d[W]
    dd = d[:W]
    MB = M + 1
    if arch == "ressum":
        ts = []
        for i in range(MB):
            ts.append(
                tab(
                    g,
                    lambda j, i=i: (
                        pow(2, (j >> MB) + i, j & ((1 << MB) - 1))
                        if j & ((1 << MB) - 1)
                        else None
                    ),
                    mB + dd,
                    MB,
                )
            )
        terms = [[g.AND(mA[i], t) for t in ts[i]] for i in range(MB)]
        SW = MB + 2
        s = terms[0]
        acc = L.zext(s, SW)
        # carry-save tree then one adder
        rest = terms[1:]
        while len(rest) >= 2:
            acc = csa3(g, acc, rest[0], rest[1], SW)
            rest = rest[2:]
        if rest:
            acc = addc(g, acc, rest[0], 0, SW)
        r = tab(
            g,
            lambda j: (
                ((j >> MB) % (j & ((1 << MB) - 1)))
                if j & ((1 << MB) - 1) and (j >> MB) < MB * (j & ((1 << MB) - 1))
                else None
            ),
            mB + acc,
            MB,
        )
    else:
        r = tab(
            g,
            lambda j: (
                (
                    (j & ((1 << MB) - 1))
                    * pow(2, j >> (2 * MB), (j >> MB) & ((1 << MB) - 1))
                    % ((j >> MB) & ((1 << MB) - 1))
                )
                if (j >> MB) & ((1 << MB) - 1)
                else None
            ),
            mA + mB + dd,
            MB,
        )

    def enc(j):
        rr, s = j & ((1 << MB) - 1), j >> MB
        v = rr << s
        sh = max(0, v.bit_length() - (M + 1))
        return (sh << M) + (v >> sh)

    code = tab(g, enc, r + sB, 7)
    mag = [g.MUX(dneg, ai, ci) for ai, ci in zip(a, code)]
    return g, finish(g, nan, x[7], mag)


def build(bench, arch):
    return (build_fmod if BENCH[bench][0] == "fmod" else build_md)(bench, arch)


ARCHS = {
    "mul": ["effadd", "codeadd"],
    "div": ["effadd", "codeadd"],
    "fmod": ["ressum", "direct"],
}


def main():
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    benches = sys.argv[2:] or list(BENCH)
    for bench in benches:
        ref = load_ref(bench)
        want = None
        for arch in ARCHS[BENCH[bench][0]]:
            g, outs = build(bench, arch)
            cols = g.simulate(outs)
            if want is None:
                want = [0] * 8
                for xx in range(1 << 16):
                    v = ref(xx)
                    for j in range(8):
                        if (v >> j) & 1:
                            want[j] |= 1 << xx
            bad = [j for j in range(8) if cols[j] != want[j]]
            p = out / f"{bench}_{arch}.aig"
            n, dep = g.write(str(p), outs)
            if bad:
                diff = cols[bad[0]] ^ want[bad[0]]
                xx = (diff & -diff).bit_length() - 1
                print(
                    f"{bench}\t{arch}\tFAIL bits {bad} e.g. x={xx:04x} ref={ref(xx):02x}",
                    flush=True,
                )
                p.rename(p.with_suffix(".bad.aig"))
            else:
                print(f"{bench}\t{arch}\t{n}\t{dep}\t{p}", flush=True)


if __name__ == "__main__":
    main()
