#!/usr/bin/env python3
"""Seed6 CA (ex295-299) structural generators. Portable: needs only python3 + abc on PATH.
Usage: ca.py BENCH ARCH OUT.aig   (ARCH in majunroll, rawunroll, pvdirect, cof2-majunroll)"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

CA_N = {"ex295": 12, "ex296": 13, "ex297": 14, "ex298": 15, "ex299": 16}

from aiglib import AIG, reference_columns


def raw_round(g, s, x0, n):
    m = [g.XOR(s[j], g.AND(s[(j + 1) % n], s[(j + 2) % n])) for j in range(n)]
    t = [0] * n
    for i in range(n // 2):
        a, b = m[2 * i], m[2 * i + 1]
        e = g.XOR(a, b)
        h = g.XOR(x0[2 * i], m[(2 * i + 2) % n])
        t[2 * i] = g.MUX(e, h, a)
        t[2 * i + 1] = g.MUX(e, h ^ 1, b)
    return t


def maj_round(g, s, x0, n):
    """raw state; pair rule rewritten as majority: t0'=MAJ(m0,m1,h), t1'=MAJ(m0,m1,~h)."""
    m = [g.XOR(s[j], g.AND(s[(j + 1) % n], s[(j + 2) % n])) for j in range(n)]
    t = [0] * n
    for i in range(n // 2):
        a, b = m[2 * i], m[2 * i + 1]
        h = g.XOR(x0[2 * i], m[(2 * i + 2) % n])
        ab, oab = g.AND(a, b), g.OR(a, b)
        t[2 * i] = g.OR(ab, g.AND(h, oab))
        t[2 * i + 1] = g.OR(ab, g.AND(h ^ 1, oab))
    return t


def pv_round(g, p, v, x0, n, first=False, s=None):
    """state in (p,v): pair i = (p_i, p_i^v_i); lone bit (odd n) is 0 after round 1."""
    P = n // 2
    if first:
        st = s
    else:
        st = [0] * n
        for i in range(P):
            st[2 * i] = p[i]
            st[2 * i + 1] = g.XOR(p[i], v[i])
    m = [g.XOR(st[j], g.AND(st[(j + 1) % n], st[(j + 2) % n])) for j in range(n)]
    np_, nv = [], []
    for i in range(P):
        if first:
            e = g.XOR(m[2 * i], m[2 * i + 1])
        else:
            # e = v_i ^ (p_{i+1} & (q_i ^ q_{i+1}))  [n even, interior]; generic fallback otherwise
            e = g.XOR(m[2 * i], m[2 * i + 1])
        h = g.XOR(x0[2 * i], m[(2 * i + 2) % n])
        np_.append(g.MUX(e, h, m[2 * i]))
        nv.append(e)
    return np_, nv


def pv_round_direct(g, p, v, x0, n):
    """pv round written directly in (p,v,q) algebra, distinct factoring."""
    P = n // 2
    q = [g.XOR(p[i], v[i]) for i in range(P)]

    def bit(j):
        if j == n - 1 and n % 2:
            return 0
        return p[j // 2] if j % 2 == 0 else q[j // 2]

    np_, nv = [], []
    for i in range(P):
        j0 = 2 * i
        b1, b2, b3, b4 = (
            bit((j0 + 1) % n),
            bit((j0 + 2) % n),
            bit((j0 + 3) % n),
            bit((j0 + 4) % n),
        )
        # m0 = p ^ (q & b2); m1 = q ^ (b2 & b3); e = v ^ b2&(q ^ b3)
        e = g.XOR(v[i], g.AND(b2, g.XOR(b1, b3)))
        m0 = g.XOR(p[i], g.AND(b1, b2))
        m2 = g.XOR(b2, g.AND(b3, b4))
        # p' = e ? x0^m2 : m0
        np_.append(g.MUX(e, g.XOR(x0[j0], m2), m0))
        nv.append(e)
    return np_, nv


def pv_to_bits(g, p, v, n):
    out = [0] * n
    for i in range(n // 2):
        out[2 * i] = p[i]
        out[2 * i + 1] = g.XOR(p[i], v[i])
    return out


def build_on(g, n, arch, x):
    if arch in ("rawunroll", "majunroll"):
        rf = raw_round if arch == "rawunroll" else maj_round
        s = x
        for _ in range(n):
            s = rf(g, s, x, n)
        return s
    if arch in ("pvunroll", "pvdirect"):
        p, v = pv_round(g, None, None, x, n, first=True, s=x)
        for _ in range(n - 1):
            p, v = (pv_round_direct if arch == "pvdirect" else pv_round)(g, p, v, x, n)
        return pv_to_bits(g, p, v, n)
    if arch.startswith("cof"):
        # cofN-<inner>: Shannon split on input bits 0..N-1 (pair 0), constant-folded cofactors, output mux tree
        k, inner = arch[3:].split("-")
        k = int(k)
        cof = {}
        for c in range(1 << k):
            xx = list(x)
            for b in range(k):
                xx[b] = (c >> b) & 1
            cof[c] = build_on(g, n, inner, xx)

        def tree(bitpos, base, j):
            if bitpos < 0:
                return cof[base][j]
            lo = tree(bitpos - 1, base, j)
            hi = tree(bitpos - 1, base | (1 << bitpos), j)
            return g.MUX(x[bitpos], hi, lo)

        return [tree(k - 1, 0, j) for j in range(n)]
    raise SystemExit("unknown arch " + arch)


def build(n, arch):
    g = AIG(n)
    return g, build_on(g, n, arch, list(g.inputs))


if __name__ == "__main__":
    bench, arch, out = sys.argv[1:4]
    n = CA_N[bench]
    g, outs = build(n, arch)
    if g.simulate(outs) != reference_columns(__import__(bench).f, n, n):
        raise ValueError("CA simulation failed")
    print(bench, arch, g.write(out, outs))
