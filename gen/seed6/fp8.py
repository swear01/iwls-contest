#!/usr/bin/env python3
"""FP8 add and hypot via code-domain tables. Example for ex245 (E5M2 addition).

code(v) = 4*(E-1) + m with E = max(e,1), m = hidden<<2|frac is uniform over normals and subnormals.
X = larger magnitude, d = EX-EY clamped to 5, c = min(EX-1,3) (normalization cap).
result code = eX + s (upper 5 bits) , L[1:0] (low bits) where (s,L) = T(mX,mY,dc,sub,c) is a 12-input table
(don't-cares merged in a Shannon tree). Then zero / NaN / saturation fixes.
Usage: fp8.py BENCH OUT.aig [--split one|fc] [--final add|cand]
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]


FMT = {
    "ex240": (4, 3, "add"),
    "ex245": (5, 2, "add"),
    "ex244": (4, 3, "hyp"),
    "ex249": (5, 2, "hyp"),
}
from aiglib import AIG, reference_columns


def mag(code, MB):
    e, fr = divmod(code, 1 << MB)
    return ((1 << MB) + fr) << (e - 1) if e else fr


def rnd_code(m, MB):
    shift = max(0, m.bit_length() - (MB + 1))
    step = 1 << shift
    q, r = divmod(m, step)
    if 2 * r > step or (2 * r == step and q & 1):
        q += 1
    return (shift << MB) + q


_HB = {}


def hyp_code(X, Y, MB):
    import bisect

    if MB not in _HB:
        _HB[MB] = [(mag(i, MB) + mag(i + 1, MB)) ** 2 for i in range(400)]
    t = 4 * (mag(X, MB) ** 2 + mag(Y, MB) ** 2)
    lo = bisect.bisect_left(_HB[MB], t)
    if _HB[MB][lo] == t and lo % 2:
        lo += 1
    return lo


def build_table(EB, MB, op, DMAX, split):
    """key=(sub,dc,c,mx,my,close) -> rel = code - (eX<<MB)"""
    T = {}
    for a in range(128):
        for b in range(128):
            if a == 0x7F or b == 0x7F:
                continue
            for sub in (0, 1) if op == "add" else (0,):
                X, Y = (a, b) if a >= b else (b, a)
                if sub and X == Y:
                    continue
                eX, eY = X >> MB, Y >> MB
                EX, EY = max(eX, 1), max(eY, 1)
                mX = ((1 << MB) if eX else 0) | (X & ((1 << MB) - 1))
                mY = ((1 << MB) if eY else 0) | (Y & ((1 << MB) - 1))
                d = EX - EY
                dc = min(d, DMAX)
                cc = min(EX - 1, MB + 1) if op == "add" else 0
                if op == "add":
                    v = mag(X, MB) - mag(Y, MB) if sub else mag(X, MB) + mag(Y, MB)
                    code = rnd_code(v, MB)
                else:
                    code = hyp_code(X, Y, MB)
                rel = code - (eX << MB)
                close = int(sub and d <= 1)
                if split == "fc" and not close:
                    cc = 0
                key = (sub, dc, cc, mX, mY)
                if key in T:
                    assert T[key] == rel, (key, T[key], rel, a, b)
                else:
                    T[key] = rel
    return T


def lut(g, vars_, table, nbits):
    """vars_: list of (literal list, width, name) ; table: dict key tuple-> value. DC-merging Shannon per bit."""
    # flatten keys into bit tuples
    flat = []
    for k, v in table.items():
        bits = []
        for (lits, w), kv in zip(vars_, k):
            bits += [(kv >> i) & 1 for i in range(w)]
        flat.append((tuple(bits), v))
    lits = []
    for ls, w in vars_:
        lits += ls[:w]
    len(lits)
    outs = []
    memo = {}

    def rec(level, items, bit):
        vals = {(v >> bit) & 1 for _, v in items}
        if len(vals) == 1:
            return 1 if vals.pop() else 0
        k = (level, bit, frozenset((b[level:], (v >> bit) & 1) for b, v in items))
        if k in memo:
            return memo[k]
        i0 = [(b, v) for b, v in items if b[level] == 0]
        i1 = [(b, v) for b, v in items if b[level] == 1]
        if not i0:
            r = rec(level + 1, i1, bit)
        elif not i1:
            r = rec(level + 1, i0, bit)
        else:
            # compatible merge?
            d0 = {b[level + 1 :]: (v >> bit) & 1 for b, v in i0}
            d1 = {b[level + 1 :]: (v >> bit) & 1 for b, v in i1}
            if all(d1.get(kk, vv) == vv for kk, vv in d0.items()):
                r = rec(level + 1, items, bit)
            else:
                r = g.MUX(lits[level], rec(level + 1, i1, bit), rec(level + 1, i0, bit))
        memo[k] = r
        return r

    for bit in range(nbits):
        outs.append(rec(0, flat, bit))
    return outs


def add(g, a, b, cin=0):
    """ripple add, returns len(a)+... same width as a (b sign-extended by caller)"""
    out = []
    c = cin
    for x, y in zip(a, b):
        out.append(g.XOR(g.XOR(x, y), c))
        c = g.OR(g.AND(x, y), g.AND(c, g.XOR(x, y)))
    return out, c


def eq_const(g, bits, k):
    r = 1
    for i, x in enumerate(bits):
        r = g.AND(r, x if (k >> i) & 1 else x ^ 1)
    return r


def addv(g, a, b, cin=0):
    return add(g, a, b, cin)


def main():
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("bench", choices=FMT)
    ap.add_argument("out")
    ap.add_argument("--order", default="sub,dc,c,mx,my")
    ap.add_argument(
        "--split", default="one", choices=["one", "fc"]
    )  # one table / far-close tables
    ap.add_argument(
        "--final", default="add", choices=["add", "cand"]
    )  # final exponent adder / candidate select
    ap.add_argument("--dmax", type=int, default=0)
    o = ap.parse_args()
    EB, MB, op = FMT[o.bench]
    EB + MB
    DMAX = o.dmax or (MB + 3)
    g = AIG(16)
    A = [g.inputs[i] for i in range(8)]
    B = [g.inputs[8 + i] for i in range(8)]
    sub = g.XOR(A[7], B[7]) if op == "add" else 0
    gt, eq = 0, 1
    for i in range(7):
        ai, bi = A[i], B[i]
        gt = g.OR(g.AND(ai, bi ^ 1), g.AND(g.XOR(ai, bi) ^ 1, gt))
        eq = g.AND(eq, g.XOR(ai, bi) ^ 1)
    selA = g.OR(gt, eq)
    X = [g.MUX(selA, A[i], B[i]) for i in range(7)]
    Y = [g.MUX(selA, B[i], A[i]) for i in range(7)]

    def E(v):
        e = v[MB:7]
        nz = 0
        for x in e:
            nz = g.OR(nz, x)
        return [g.OR(e[0], nz ^ 1)] + e[1:], nz

    EX, hX = E(X)
    EY, hY = E(Y)
    d, _ = add(g, EX, [x ^ 1 for x in EY], 1)
    # dc = min(d, DMAX)
    dbits = max(1, DMAX.bit_length())
    big = 0
    for v in range(DMAX, 1 << EB):
        big = g.OR(big, eq_const(g, d, v))
    dc = [g.MUX(big, 1 if (DMAX >> i) & 1 else 0, d[i]) for i in range(dbits)]
    eXb = X[MB:7]
    CM = MB + 1 if op == "add" else 0
    cb = max(1, CM.bit_length())
    c = [0] * cb
    for v in range(1 << EB):
        cv = min(max(v, 1) - 1, CM)
        e = eq_const(g, eXb, v)
        c = [g.OR(c[i], e) if (cv >> i) & 1 else c[i] for i in range(cb)]
    mX = X[0:MB] + [hX]
    mY = Y[0:MB] + [hY]
    T = build_table(EB, MB, op, DMAX, o.split)
    lo = min(T.values())
    hi = max(T.values())
    q = 1 << MB
    off = ((-lo + q - 1) // q) * q
    nb = (hi + off).bit_length()
    vm = {
        "sub": ([sub], 1),
        "dc": (dc, dbits),
        "c": (c, cb),
        "mx": (mX, MB + 1),
        "my": (mY, MB + 1),
    }
    names = [n for n in o.order.split(",") if not (op == "hyp" and n in ("sub", "c"))]
    canon = ["sub", "dc", "c", "mx", "my"]

    def mk(filt):
        tab = {}
        for k, v in T.items():
            kk = dict(zip(canon, k))
            if filt(kk):
                tab[tuple(kk[nm] for nm in names)] = v + off
        return lut(g, [vm[nm] for nm in names], tab, nb)

    if o.split == "one":
        R = mk(lambda kk: True)
    else:
        close = g.AND(sub, g.AND(d[1] ^ 1, eq_const(g, d[2:], 0)))
        Rc = mk(lambda kk: kk["sub"] and kk["dc"] <= 1)
        Rf = mk(lambda kk: not (kk["sub"] and kk["dc"] <= 1))
        R = [g.MUX(close, x, y) for x, y in zip(Rc, Rf)]
    low = R[0:MB]
    rh = R[MB:]
    K = off // q
    W2 = EB + 2
    if o.final == "add":
        ex7 = eXb + [0] * (W2 - EB)
        s1, _ = add(g, ex7, rh + [0] * (W2 - len(rh)))
        kneg = ((1 << W2) - K) & ((1 << W2) - 1)
        up, _ = add(g, s1, [1 if (kneg >> i) & 1 else 0 for i in range(W2)])
    else:
        # precompute eX + j - K for each rh value j, select one-hot
        up = [0] * W2
        for j in range(1 << len(rh)):
            if j - K + 0 < -(1 << EB) or j > (hi + off) // q:
                continue
            kj = (j - K) & ((1 << W2) - 1)
            cand, _ = add(
                g, eXb + [0] * (W2 - EB), [1 if (kj >> i) & 1 else 0 for i in range(W2)]
            )
            selj = eq_const(g, rh, j)
            up = [g.OR(u, g.AND(selj, cb)) for u, cb in zip(up, cand)]
    maxe = (1 << EB) - 1
    ovf = 0
    for x in up[EB : W2 - 1]:
        ovf = g.OR(ovf, x)
    allm = 1
    for x in low:
        allm = g.AND(allm, x)
    sat = g.OR(ovf, g.AND(eq_const(g, up[0:EB], maxe), allm))
    zero = g.AND(sub, eq) if op == "add" else 0
    nan = g.OR(eq_const(g, A[0:7], 127), eq_const(g, B[0:7], 127))
    magv = low + up[0:EB]
    out = []
    for i in range(7):
        m = g.MUX(sat, 1 if (0x7E >> i) & 1 else 0, magv[i])
        m = g.AND(m, zero ^ 1)
        out.append(g.OR(m, nan))
    if op == "add":
        sX = g.MUX(selA, A[7], B[7])
        out.append(g.AND(g.AND(sX, zero ^ 1), nan ^ 1))
    else:
        out.append(0)
    if g.simulate(out) != reference_columns(__import__(o.bench).f, 16, 8):
        raise ValueError(f"{o.bench} simulation failed")
    print(o.bench, g.write(o.out, out))


if __name__ == "__main__":
    main()
