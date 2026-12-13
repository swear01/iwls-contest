#!/usr/bin/env python3
"""Structured-logic seed generators for ex280-ex299.

    python3 gen/structured.py --out seeds/structured [--bench ex295 ...] [--variant SUBSTR] [--no-verify]

Every variant is simulated on the full input domain against ref/exNNN.py before it is
written; then scripts/verify_seed.py (ABC &cec vs the truth table) registers it.
"""

import argparse
import itertools
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structured_lib import ROOT, G, abc_run, abc_stats, instantiate, read_aiger, ref_columns  # noqa: E402

BUILDERS = {}   # bench -> list of (variant, fn(g)->outs)
N_IN = {}
N_OUT = {}


def reg(bench, n_in, n_out, variant):
    def deco(fn):
        BUILDERS.setdefault(bench, []).append((variant, fn))
        N_IN[bench], N_OUT[bench] = n_in, n_out
        return fn
    return deco


# ---------------------------------------------------------------------------
# ex295-ex299: 2-bit-cell ring CA, n rounds
# ---------------------------------------------------------------------------
CA_N = {"ex295": 12, "ex296": 13, "ex297": 14, "ex298": 15, "ex299": 16}


def ca_round(g, s, x0, n, form="a"):
    m = [g.XOR(s[j], g.AND(s[(j + 1) % n], s[(j + 2) % n])) for j in range(n)]
    t = [0] * n
    for i in range(n // 2):
        a, b = m[2 * i], m[2 * i + 1]
        h = g.XOR(x0[2 * i], m[(2 * i + 2) % n])
        if form == "a":
            eq = g.XNOR(a, b)
            t[2 * i] = g.MUX(eq, a, h)
            t[2 * i + 1] = g.MUX(eq, b, h ^ 1)
        elif form == "b":     # diff encoding: v = a^b ; lo = v ? h : a ; hi = lo ^ v
            v = g.XOR(a, b)
            lo = g.MUX(v, h, a)
            t[2 * i], t[2 * i + 1] = lo, g.XOR(lo, v)
        elif form == "c":     # lo = v ? h : a ; hi = v ? ~h : b
            v = g.XOR(a, b)
            t[2 * i] = g.MUX(v, h, a)
            t[2 * i + 1] = g.MUX(v, h ^ 1, b)
        elif form == "d":     # x-form muxes
            v = g.XOR(a, b)
            t[2 * i] = g.MUXx(v, h, a)
            t[2 * i + 1] = g.MUXx(v, h ^ 1, b)
    return t


def ca_unroll(form):
    def build(g, n):
        x = g.inputs
        s = list(x)
        for _ in range(n):
            s = ca_round(g, s, x, n, form)
        return s
    return build


for _b, _n in CA_N.items():
    for _f in "abcd":
        reg(_b, _n, _n, f"ca_unroll_{_f}")(lambda g, n=_n, f=_f: ca_unroll(f)(g, n))


STAGE_SCRIPTS = {
    "dchg": "&st; &dch -f; &if -g; &dch -f; &if -g; &dch -f; &if -g",
    "dchgb": "&st; &dch -f; &if -g; &b -d -l; &dch -f; &if -g",
    "sopb": "&st; &dch -f; &if -g; &dch -f; &if -g; &sopb -C 16; &dch -f; &if -g",
    "area": "&st; &dch -f; &if -K 4 -a; &mfs; &st; &dc2; &dch -f; &if -K 4 -a; &mfs; &st; &dc2",
    "areag": "&st; &dch -f; &if -K 4 -a; &mfs; &st; &dc2; &dch -f; &if -g; &dch -f; &if -g",
}
TMP = ROOT / "seeds/structured/tmp"


def ca_stage(n, k, tag):
    """k CA rounds as an ABC-optimized block: inputs s[0..n-1], keys x0[0], x0[2], ..."""
    out = TMP / f"ca_stage_n{n}_k{k}_{tag}.aig"
    if not out.exists():
        TMP.mkdir(parents=True, exist_ok=True)
        nk = n // 2
        g = G(n + nk)
        st = g.inputs[:n]
        key = [0] * n
        for i in range(nk):
            key[2 * i] = g.inputs[n + i]
        for _ in range(k):
            st = ca_round(g, st, key, n, "a")
        raw = TMP / f"ca_stage_n{n}_k{k}_raw.aig"
        g.write(raw, st)
        abc_run(f'&r "{raw}"; {STAGE_SCRIPTS[tag]}; &w "{out}"')
    return read_aiger(out)


def ca_staged(g, n, k, tag):
    x = g.inputs
    keys = [x[2 * i] for i in range(n // 2)]
    s = list(x)
    done = 0
    while done < n:
        kk = min(k, n - done)
        s = instantiate(g, ca_stage(n, kk, tag), s + keys)
        done += kk
    return s


def ca_first(n, k):
    """First k rounds as a function of x alone (keys == state bits), collapsed to SOP by ABC."""
    out = TMP / f"ca_first_n{n}_k{k}.aig"
    if not out.exists():
        TMP.mkdir(parents=True, exist_ok=True)
        g = G(n)
        st = list(g.inputs)
        for _ in range(k):
            st = ca_round(g, st, g.inputs, n, "a")
        raw = TMP / f"ca_first_n{n}_k{k}_raw.aig"
        g.write(raw, st)
        abc_run(f'read_aiger "{raw}"; collapse; sop; fx; strash; &get; &dch -f; &if -g; &dch -f; &if -g; &w "{out}"')
    return read_aiger(out)


def ca_hybrid(g, n, k0, k, tag):
    x = g.inputs
    keys = [x[2 * i] for i in range(n // 2)]
    s = instantiate(g, ca_first(n, k0), list(x))
    done = k0
    while done < n:
        kk = min(k, n - done)
        s = instantiate(g, ca_stage(n, kk, tag), s + keys)
        done += kk
    return s


for _b, _n in CA_N.items():
    for _k in (1, 2, 3, 4, 5, 6, 7, 8):
        for _t in STAGE_SCRIPTS:
            reg(_b, _n, _n, f"ca_stage{_k}+{_t}")(lambda g, n=_n, k=_k, t=_t: ca_staged(g, n, k, t))
    for _k0 in (1, 2, 3):
        for _k in (3, 4, 6, 7):
            for _t in ("dchg", "sopb", "areag"):
                reg(_b, _n, _n, f"ca_first{_k0}c+stage{_k}+{_t}")(
                    lambda g, n=_n, k0=_k0, k=_k, t=_t: ca_hybrid(g, n, k0, k, t))


# ---------------------------------------------------------------------------
# ex280-ex284: prefix-parity-controlled selection
# ---------------------------------------------------------------------------
PFX_KINDS = ("sklansky", "ks", "bk", "direct", "ripple")


def pfx(g, xs, kind, inclusive=True):
    """Prefix XOR; inclusive P[i]=x0^..^xi, else exclusive E[i]=x0^..^x(i-1)."""
    if inclusive:
        return g.prefix_xor(xs, kind)
    P = g.prefix_xor(xs[:-1], kind) if len(xs) > 1 else []
    return [0] + P


def sel(g, s, t, e, mux):
    return g.MUX(s, t, e) if mux == "aoi" else g.MUXx(s, t, e)


def maj(g, a, b, c):
    """MAJ with c (the deep prefix) entering last."""
    return g.OR(g.AND(a, b), g.AND(c, g.OR(a, b)))


def ex280(g, k1, k2, mux):
    x, n = g.inputs, 12
    p = pfx(g, x, k1, True)
    z = [sel(g, p[i], x[11 - i], x[(i + 1) % n], mux) for i in range(n)]
    q = pfx(g, z, k2, False)
    return [maj(g, z[i], z[(i + 2) % n], q[i]) for i in range(n)]


def ex281(g, k1, k2, mux):
    x, n = g.inputs, 13
    p = pfx(g, x, k1, True)
    z = [sel(g, p[i], x[n - 1 - i], x[(i + 1) % n], mux) for i in range(n)]
    P = pfx(g, z, k2, True)
    return [sel(g, P[i], z[(i + 2) % n], z[i], mux) for i in range(n)]


def ex282(g, k1, k2, mux):
    x, n = g.inputs, 14
    pe = pfx(g, x, k1, False)
    s = [sel(g, pe[i], x[(-i) % n], x[i], mux) for i in range(n)]
    par = [0] + pfx(g, s[1:n], k2, True)      # par[j] = s1^..^sj
    return [maj(g, s[(j + 1) % n], s[(j + 3) % n], par[j]) for j in range(n)]


def ex283(g, k1, k2, mux):
    x, n = g.inputs, 15
    pe = pfx(g, x, k1, False)
    z = [sel(g, pe[i], x[(-i) % n], x[i], mux) for i in range(n)]
    r = [z[(i + 1) % n] for i in range(n)]
    par = pfx(g, r, k2, False)
    return [maj(g, r[i], r[(i + 2) % n], par[i]) for i in range(n)]


def ex284(g, k1, k2, mux):
    x, n = g.inputs, 16
    p = pfx(g, x, k1, True)
    w = [sel(g, p[i], x[15 - i], x[(i + 1) % n], mux) for i in range(n)]
    P = pfx(g, w, k2, True)
    return [sel(g, P[i], w[(i + 2) % n], w[i], mux) for i in range(n)]


# --- quadratic-form view: every prefix XOR of parity-selected bits is a degree-2 GF(2)
# polynomial in x.  Dickson reduction writes it as XOR_j U_j*V_j ^ L with linear U, V, L,
# which gives a shallow AND-of-parities form instead of mux-then-prefix-XOR.

def poly_x(i):
    return {frozenset([i])}


def poly_mul(a, b):
    r = set()
    for s_ in a:
        for t in b:
            r ^= {s_ | t}
    return r


def poly_mux(s_, t, e):
    return e ^ poly_mul(s_, t ^ e)


def dickson(q):
    """q: set of monomials (deg<=2).  Returns (pairs [(U,V)], L, const) with U,V,L sets of vars."""
    q = set(q)
    const = 1 if frozenset() in q else 0
    q.discard(frozenset())
    pairs = []
    while True:
        quad = [m for m in q if len(m) == 2]
        if not quad:
            break
        nb = {}
        for m in quad:
            a, b = tuple(m)
            nb.setdefault(a, set()).add(b)
            nb.setdefault(b, set()).add(a)
        a, b = min((tuple(sorted(m)) for m in quad), key=lambda ab: (len(nb[ab[0]]) + len(nb[ab[1]]), ab))
        A = nb[a] - {b}
        Bf = nb[b] - {a}
        # remove all monomials with a or b (quadratic ones)
        q = {m for m in q if not (len(m) == 2 and (a in m or b in m))}
        U = {a} ^ Bf
        V = {b} ^ A
        pairs.append((U, V))
        # add A*Bf
        for c in A:
            for d in Bf:
                q ^= {frozenset([c, d]) if c != d else frozenset([c])}
    L = {next(iter(m)) for m in q if len(m) == 1}
    return pairs, L, const


def build_quad(g, x, q):
    pairs, L, const = dickson(q)
    terms = [g.AND(g.XOR_t([x[v] for v in U]), g.XOR_t([x[v] for v in V])) for U, V in pairs]
    terms += [x[v] for v in L]
    return g.XOR_t(terms) ^ const


def pp_quad_sel(n, idx_t, idx_e, inclusive, offset=0):
    """symbolic z_i = P_i ? x[idx_t(i)] : x[idx_e(i)] with P = (in|ex)clusive prefix parity."""
    x = [poly_x(i) for i in range(n)]
    acc, P = set(), []
    for i in range(n):
        if inclusive:
            acc = acc ^ x[i]
            P.append(acc)
        else:
            P.append(acc)
            acc = acc ^ x[i]
    return [poly_mux(P[i], x[idx_t(i)], x[idx_e(i)]) for i in range(n)]


def ex280q(g, k1, mux):
    x, n = g.inputs, 12
    zs = pp_quad_sel(n, lambda i: 11 - i, lambda i: (i + 1) % n, True)
    p = pfx(g, x, k1, True)
    z = [sel(g, p[i], x[11 - i], x[(i + 1) % n], mux) for i in range(n)]
    out, acc = [], set()
    for i in range(n):
        out.append(maj(g, z[i], z[(i + 2) % n], build_quad(g, x, acc)))
        acc = acc ^ zs[i]
    return out


def ex281q(g, k1, mux):
    x, n = g.inputs, 13
    zs = pp_quad_sel(n, lambda i: n - 1 - i, lambda i: (i + 1) % n, True)
    p = pfx(g, x, k1, True)
    z = [sel(g, p[i], x[n - 1 - i], x[(i + 1) % n], mux) for i in range(n)]
    out, acc = [], set()
    for i in range(n):
        acc = acc ^ zs[i]
        out.append(sel(g, build_quad(g, x, acc), z[(i + 2) % n], z[i], mux))
    return out


def ex282q(g, k1, mux):
    x, n = g.inputs, 14
    ss = pp_quad_sel(n, lambda i: (-i) % n, lambda i: i, False)
    pe = pfx(g, x, k1, False)
    s_ = [sel(g, pe[i], x[(-i) % n], x[i], mux) for i in range(n)]
    out, acc = [], set()
    for j in range(n):
        if j >= 1:
            acc = acc ^ ss[j]
        out.append(maj(g, s_[(j + 1) % n], s_[(j + 3) % n], build_quad(g, x, acc)))
    return out


def ex283q(g, k1, mux):
    x, n = g.inputs, 15
    zs = pp_quad_sel(n, lambda i: (-i) % n, lambda i: i, False)
    pe = pfx(g, x, k1, False)
    z = [sel(g, pe[i], x[(-i) % n], x[i], mux) for i in range(n)]
    r = [z[(i + 1) % n] for i in range(n)]
    rs = [zs[(i + 1) % n] for i in range(n)]
    out, acc = [], set()
    for i in range(n):
        out.append(maj(g, r[i], r[(i + 2) % n], build_quad(g, x, acc)))
        acc = acc ^ rs[i]
    return out


def ex284q(g, k1, mux):
    x, n = g.inputs, 16
    ws = pp_quad_sel(n, lambda i: 15 - i, lambda i: (i + 1) % n, True)
    p = pfx(g, x, k1, True)
    w = [sel(g, p[i], x[15 - i], x[(i + 1) % n], mux) for i in range(n)]
    out, acc = [], set()
    for i in range(n):
        acc = acc ^ ws[i]
        out.append(sel(g, build_quad(g, x, acc), w[(i + 2) % n], w[i], mux))
    return out


for _b, _fn, _n in (("ex280", ex280q, 12), ("ex281", ex281q, 13), ("ex282", ex282q, 14),
                    ("ex283", ex283q, 15), ("ex284", ex284q, 16)):
    for _k1 in ("sklansky", "direct", "bk"):
        reg(_b, _n, _n, f"pq_{_k1}")(lambda g, f=_fn, a=_k1: f(g, a, "aoi"))


for _b, _fn, _n in (("ex280", ex280, 12), ("ex281", ex281, 13), ("ex282", ex282, 14),
                    ("ex283", ex283, 15), ("ex284", ex284, 16)):
    for _k1 in PFX_KINDS:
        for _k2 in PFX_KINDS:
            if _k1 != _k2 and "ripple" in (_k1, _k2):
                continue
            for _m in ("aoi", "xor"):
                if _m == "xor" and _k1 != _k2:
                    continue
                reg(_b, _n, _n, f"pp_{_k1}_{_k2}_{_m}")(
                    lambda g, f=_fn, a=_k1, b=_k2, m=_m: f(g, a, b, m))


# ---------------------------------------------------------------------------
# ex285-ex289: data-controlled butterflies
# ---------------------------------------------------------------------------

def swap2(g, s, a, b, mux="aoi"):
    """(s ? b : a, s ? a : b)"""
    return sel(g, s, b, a, mux), sel(g, s, a, b, mux)


def xperm(g, w, m, kind):
    """out[o] = w[o ^ m] with m = list of select bits (LSB first)."""
    nb = len(m)
    if kind == "stages":
        for b in range(nb):
            d = 1 << b
            w = [sel(g, m[b], w[o ^ d], w[o], "aoi") for o in range(len(w))]
        return w
    if kind == "stages_rev":
        for b in reversed(range(nb)):
            d = 1 << b
            w = [sel(g, m[b], w[o ^ d], w[o], "aoi") for o in range(len(w))]
        return w
    # one-hot
    dec = {}
    for v in range(1 << nb):
        dec[v] = g.AND_t([m[b] if (v >> b) & 1 else m[b] ^ 1 for b in range(nb)])
    return [g.OR_t([g.AND(dec[v], w[o ^ v]) for v in range(1 << nb)]) for o in range(len(w))]


def ex285(g, perm):
    x = g.inputs
    c = [g.XOR(x[j], x[j + 8]) for j in range(4)]
    lanes = []
    for i in range(6):
        l, h = x[2 * i], x[2 * i + 1]
        lanes.append((g.AND(l, h), g.OR(l, h)))      # (bit0, bit1) of normalized lane

    def switch(A, B, rev):
        swap = g.OR(A[0], g.AND(A[1], B[0]))          # selector == 3
        s = g.XOR(swap, rev)
        return (tuple(sel(g, s, B[j], A[j], "aoi") for j in (0, 1)),
                tuple(sel(g, s, A[j], B[j], "aoi") for j in (0, 1)))

    for i in (0, 2, 4):
        lanes[i], lanes[i + 1] = switch(lanes[i], lanes[i + 1], 1)
    blocks = [[0] * 4 for _ in range(3)]
    for i in (0, 1):
        middle, rest = switch(lanes[i], lanes[i + 2], c[2])
        low, high = switch(rest, lanes[i + 4], c[3] ^ 1)
        for blk, pair in enumerate((low, middle, high)):
            for j in (0, 1):
                blocks[blk][2 * i + j] = pair[j]
    out = []
    for blk in blocks:
        out += xperm(g, blk, c[:2], perm)
    return out


class Pusher:
    """Remember mux definitions so a later XOR with a shallow signal can be pushed
    into the mux data inputs (keeps the deep select path at +2 per stage)."""

    def __init__(self, g, depth):
        self.g, self.depth, self.defs, self.memo = g, depth, {}, {}

    def mux(self, s, t, e):
        r = self.g.MUX(s, t, e)
        c = r & 1
        if r > 1 and (r & ~1) not in self.defs:
            self.defs[r & ~1] = (s, t ^ c, e ^ c)
        return r

    def xor(self, lit, k, d=None):
        d = self.depth if d is None else d
        key = (lit, k, d)
        if key in self.memo:
            return self.memo[key]
        g = self.g
        if d > 0 and (lit & ~1) in self.defs:
            s, t, e = self.defs[lit & ~1]
            c = lit & 1
            r = g.MUX(s, self.xor(t ^ c, k, d - 1), self.xor(e ^ c, k, d - 1))
        else:
            r = g.XOR(lit, k)
        self.memo[key] = r
        return r


class Spec(Pusher):
    """Generalized push: evaluate fn(args) by cofactoring on the select of the deepest
    mux-defined argument (up to `depth` times), so shallow logic is applied before the
    deep select instead of after it."""

    def cof(self, lit, s, v):
        d = self.defs.get(lit & ~1)
        if d and d[0] == s:
            return (d[1] if v else d[2]) ^ (lit & 1)
        return lit

    def apply(self, fn, args, depth=None):
        depth = self.depth if depth is None else depth
        g = self.g
        if depth > 0:
            cand = [a for a in args if (a & ~1) in self.defs]
            if cand:
                a = max(cand, key=g.lev)
                s = self.defs[a & ~1][0]
                if g.lev(s) < g.lev(a):
                    r1 = self.apply(fn, [self.cof(x, s, 1) for x in args], depth - 1)
                    r0 = self.apply(fn, [self.cof(x, s, 0) for x in args], depth - 1)
                    return self.mux(s, r1, r0)
        return fn(*args)


def ex285m(g, depth):
    """ex285 with the nibble XOR-permutation folded in: c1 swaps the two chains, which
    equals XOR-ing c1 into every first-stage switch control; c0 swaps the two bits of
    every final lane, done by cofactoring through the last mux."""
    x = g.inputs
    S = Spec(g, depth)
    c = [g.XOR(x[j], x[j + 8]) for j in range(4)]
    lanes = [(g.AND(x[2 * i], x[2 * i + 1]), g.OR(x[2 * i], x[2 * i + 1])) for i in range(6)]

    def switch(A, B, flip):
        sw = S.apply(lambda alo, ahi, blo: g.XOR(g.OR(alo, g.AND(ahi, blo)), flip), [A[0], A[1], B[0]])
        return (tuple(S.mux(sw, B[j], A[j]) for j in (0, 1)), tuple(S.mux(sw, A[j], B[j]) for j in (0, 1)))

    for i in (0, 2, 4):
        lanes[i], lanes[i + 1] = switch(lanes[i], lanes[i + 1], c[1] ^ 1)
    blocks = [[0] * 4 for _ in range(3)]
    for i in (0, 1):
        middle, rest = switch(lanes[i], lanes[i + 2], c[2])
        low, high = switch(rest, lanes[i + 4], c[3] ^ 1)
        for blk, pair in enumerate((low, middle, high)):
            # bit j of the output pair = pair[j ^ c0]
            b0 = S.apply(lambda p0, p1: g.MUX(c[0], p1, p0), [pair[0], pair[1]])
            b1 = S.apply(lambda p0, p1: g.MUX(c[0], p0, p1), [pair[0], pair[1]])
            blocks[blk][2 * i], blocks[blk][2 * i + 1] = b0, b1
    return [b for blk in blocks for b in blk]


def ex287m(g, depth, datapush=False):
    x = g.inputs
    S = Spec(g, depth)
    c = [g.XOR(x[j], x[j + 10]) for j in range(4)]
    w = [(g.OR(x[2 * i], x[2 * i + 1]), g.AND(x[2 * i], x[2 * i + 1])) for i in range(7)]
    for st, stride in enumerate((1, 2, 4), start=1):
        for i in range(7):
            j = i ^ stride
            if j <= i or j >= 7:
                continue
            a, b = w[i], w[j]
            # cond = c ^ (a == 1); lower wire gets min if cond
            cond = S.apply(lambda t1, t2: g.XOR(c[st], g.AND(t1, t2 ^ 1)), [a[0], a[1]])
            if datapush:
                mn = [S.apply(g.AND, [a[t], b[t]], 1) for t in (0, 1)]
                mx = [S.apply(g.OR, [a[t], b[t]], 1) for t in (0, 1)]
            else:
                mn = [g.AND(a[t], b[t]) for t in (0, 1)]
                mx = [g.OR(a[t], b[t]) for t in (0, 1)]
            w[i] = tuple(S.mux(cond, mn[t], mx[t]) for t in (0, 1))
            w[j] = tuple(S.mux(cond, mx[t], mn[t]) for t in (0, 1))
    out = []
    for t1, t2 in w:
        out += [S.apply(lambda u1, u2: g.AND(u1, g.OR(u2, c[0])), [t1, t2]),
                S.apply(lambda u1, u2: g.AND(u1, g.OR(u2, c[0] ^ 1)), [t1, t2])]
    return out


def ex289m(g, depth):
    """XOR-permutation by m commutes with every butterfly stage except its own bit, where it
    becomes control ^ m_b.  So: four stages with controls before[i^1] ^ m_b, no output layer."""
    x = g.inputs
    S = Spec(g, depth)
    m = [g.XNOR(x[j], x[12 + j]) for j in range(4)]
    word = list(x)
    for b, s in enumerate((1, 2, 4, 8)):
        before = list(word)
        for i in range(16):
            if i & s:
                continue
            j = i + s
            if s == 1:
                # control x_j ^ m0 with data (x_i, x_j): a directional sort of the pair
                word[i] = g.MAJ(before[i], before[j], m[0] ^ 1)
                word[j] = g.MAJ(before[i], before[j], m[0])
                continue
            ctl = S.apply(lambda v: g.XOR(v, m[b]), [before[i ^ 1]])
            word[i], word[j] = S.mux(ctl, before[j], before[i]), S.mux(ctl, before[i], before[j])
    return word


for _d in (0, 1, 2, 3, 4):
    reg("ex285", 12, 12, f"bf_merged_spec{_d}")(lambda g, d=_d: ex285m(g, d))
    reg("ex287", 14, 14, f"bf_spec{_d}")(lambda g, d=_d: ex287m(g, d))
    reg("ex287", 14, 14, f"bf_specdp{_d}")(lambda g, d=_d: ex287m(g, d, True))
    reg("ex289", 16, 16, f"bf_merged_spec{_d}")(lambda g, d=_d: ex289m(g, d))


def ex286(g, mux, push=0):
    x = g.inputs
    P = Pusher(g, push)
    key = [g.XOR(x[j], x[j + 9]) for j in range(4)]
    word = list(x)
    for st, d in enumerate((1, 2, 4, 8)):
        before = list(word)
        for j in range(13 - d):
            if j & d:
                continue
            k = j + d
            if d == 1 and push:
                # control = x[j+1] == key0 : sort the pair, direction key0
                word[j] = g.MAJ(before[j], before[k], key[0])
                word[k] = g.MAJ(before[j], before[k], key[0] ^ 1)
                continue
            s = P.xor(before[j ^ 1], key[st] ^ 1)
            if mux == "aoi":
                word[j], word[k] = P.mux(s, before[k], before[j]), P.mux(s, before[j], before[k])
            else:
                word[j], word[k] = swap2(g, s, before[j], before[k], mux)
    return word


def ex287(g, mux):
    x = g.inputs
    c = [g.XOR(x[j], x[j + 10]) for j in range(4)]
    w = [(g.OR(x[2 * i], x[2 * i + 1]), g.AND(x[2 * i], x[2 * i + 1])) for i in range(7)]
    for st, stride in enumerate((1, 2, 4), start=1):
        for i in range(7):
            j = i ^ stride
            if j <= i or j >= 7:
                continue
            a, b = w[i], w[j]
            is1 = g.AND(a[0], a[1] ^ 1)
            cond = g.XOR(c[st], is1)
            if mux == "maj":
                w[i] = tuple(g.MAJ(a[t], b[t], cond ^ 1) for t in (0, 1))
                w[j] = tuple(g.MAJ(a[t], b[t], cond) for t in (0, 1))
            else:
                mn = [g.AND(a[t], b[t]) for t in (0, 1)]
                mx = [g.OR(a[t], b[t]) for t in (0, 1)]
                w[i] = tuple(sel(g, cond, mn[t], mx[t], "aoi") for t in (0, 1))
                w[j] = tuple(sel(g, cond, mx[t], mn[t], "aoi") for t in (0, 1))
    out = []
    for t1, t2 in w:
        out += [g.AND(t1, g.OR(t2, c[0])), g.AND(t1, g.OR(t2, c[0] ^ 1))]
    return out


def ex288(g, mux, push=0):
    x = g.inputs
    P = Pusher(g, push)
    key = [g.XOR(x[j], x[j + 11]) for j in range(4)]
    wires = list(x)
    for st, s in enumerate((1, 2, 4, 8)):
        before = list(wires)
        for base in range(0, 15, 2 * s):
            for left in range(base, base + s):
                right = left + s
                if right == 15:
                    continue
                if s == 1:
                    if push:   # sort the pair, ascending for key0 = 0
                        wires[left] = g.MAJ(before[left], before[right], key[0])
                        wires[right] = g.MAJ(before[left], before[right], key[0] ^ 1)
                        continue
                    sw = g.XOR(before[left], key[st])
                else:
                    sw = P.xor(before[left ^ 1], key[st] ^ 1)
                if mux == "aoi":
                    wires[left], wires[right] = P.mux(sw, before[right], before[left]), P.mux(sw, before[left], before[right])
                else:
                    wires[left], wires[right] = swap2(g, sw, before[left], before[right], mux)
    return wires


def ex289(g, mux, perm):
    x = g.inputs
    m = [g.XNOR(x[j], x[12 + j]) for j in range(4)]
    word = list(x)
    for s in (1, 2, 4, 8):
        before = list(word)
        for i in range(16):
            if i & s:
                continue
            j = i + s
            word[i], word[j] = swap2(g, before[i ^ 1], before[i], before[j], mux)
    return xperm(g, word, m, perm)


for _p in ("stages", "stages_rev", "onehot"):
    reg("ex285", 12, 12, f"bf_{_p}")(lambda g, p=_p: ex285(g, p))
    reg("ex289", 16, 16, f"bf_aoi_{_p}")(lambda g, p=_p: ex289(g, "aoi", p))
reg("ex289", 16, 16, "bf_xor_stages")(lambda g: ex289(g, "xor", "stages"))
for _m in ("aoi", "xor"):
    reg("ex286", 13, 13, f"bf_{_m}")(lambda g, m=_m: ex286(g, m))
    reg("ex288", 15, 15, f"bf_{_m}")(lambda g, m=_m: ex288(g, m))
for _p in (1, 2, 3, 4):
    reg("ex286", 13, 13, f"bf_push{_p}")(lambda g, p=_p: ex286(g, "aoi", p))
    reg("ex288", 15, 15, f"bf_push{_p}")(lambda g, p=_p: ex288(g, "aoi", p))
for _m in ("maj", "mux"):
    reg("ex287", 14, 14, f"bf_{_m}")(lambda g, m=_m: ex287(g, m))


# ---------------------------------------------------------------------------
# ex290-ex294: data-dependent rotations/shifts + cyclic chi
# ---------------------------------------------------------------------------
ROT = {  # bench: (n, hi_lsb, mode)  mode 'pair' = doubled-word shifts with zero fill, 'rot' = rotations
    "ex290": (12, 8, "pair"), "ex291": (13, 9, "pair"), "ex292": (14, 10, "pair"),
    "ex293": (15, 11, "rot"), "ex294": (16, 12, "rot")}


def shifter(g, src, sbits, kind):
    """out[i] = src(i, s) for the 4-bit amount s given by literal list sbits (LSB first).
    src(i, s) -> literal (or 0).  The amount enters as an additive offset (pos = base(i) -/+ s)."""
    n_i = shifter.n
    if kind == "onehot":
        dec = [g.AND_t([sbits[b] if (v >> b) & 1 else sbits[b] ^ 1 for b in range(4)]) for v in range(16)]
        out = []
        for i in range(n_i):
            groups = {}
            for v in range(16):
                l = src(i, v)
                if l:
                    groups.setdefault(l, []).append(dec[v])
            out.append(g.OR_t([g.AND(l, g.OR_t(ds)) for l, ds in groups.items()]))
        return out
    if kind == "radix4":
        d0 = [g.AND(sbits[0] if v & 1 else sbits[0] ^ 1, sbits[1] if v & 2 else sbits[1] ^ 1) for v in range(4)]
        d1 = [g.AND(sbits[2] if v & 1 else sbits[2] ^ 1, sbits[3] if v & 2 else sbits[3] ^ 1) for v in range(4)]
        # stage 1: high digit (shift 0,4,8,12) as function of (i, s_hi); stage 2: low digit
        # mid(i', vh) where i' ranges over an extended index set handled by src closure
        out = []
        for i in range(n_i):
            terms = []
            for vl in range(4):
                inner = {}
                for vh in range(4):
                    l = src(i, vl + 4 * vh)
                    if l:
                        inner.setdefault(l, []).append(d1[vh])
                mid = g.OR_t([g.AND(l, g.OR_t(ds)) for l, ds in inner.items()])
                if mid:
                    terms.append(g.AND(d0[vl], mid))
            out.append(g.OR_t(terms))
        return out
    if kind in ("barrel", "barrel_rev"):
        # value table V[(i, rem)] where rem = remaining amount handled by later stages
        order = [0, 1, 2, 3] if kind == "barrel" else [3, 2, 1, 0]
        # process stages from the output side backwards: out[i] = F(i, s) ; F_k(i, partial) ...
        memo = {}

        def F(i, k, acc):
            """value for output i after stages order[k:], with amount bits so far summing acc."""
            if k == 4:
                return src(i, acc)
            key = (i, k, acc)
            if key in memo:
                return memo[key]
            b = order[k]
            r = sel(g, sbits[b], F(i, k + 1, acc + (1 << b)), F(i, k + 1, acc), "aoi")
            memo[key] = r
            return r
        # canonicalize acc through src's position function so equal positions share
        return [F(i, 0, 0) for i in range(n_i)]
    raise ValueError(kind)


def rot_bench(g, bench, kl, kr, kc):
    n, hl, mode = ROT[bench]
    x = g.inputs
    lo = x[0:4]
    hi = x[hl:hl + 4]
    lh = [g.XOR(lo[b], hi[b]) for b in range(4)]
    shifter.n = n
    if mode == "pair":
        def pair(t):
            return x[t % n] if 0 <= t < 2 * n else 0
        L = shifter(g, lambda i, s: pair(i + n - s), lo, kl)
        R = shifter(g, lambda i, s: pair(i + s), hi, kr)
        C = shifter(g, lambda i, s: pair(i + n - s), lh, kc)
    else:
        L = shifter(g, lambda i, s: x[(i - s) % n], lo, kl)
        R = shifter(g, lambda i, s: x[(i + s) % n], hi, kr)
        C = shifter(g, lambda i, s: x[(i - s) % n], lh, kc)
    q = [g.OR(g.XOR(L[i], R[i]), C[i]) for i in range(n)]
    return [g.XOR(q[i], g.AND(q[(i + 1) % n] ^ 1, q[(i + 2) % n])) for i in range(n)]


for _b, (_n, _hl, _mode) in ROT.items():
    for _kl, _kr, _kc in (("barrel", "barrel", "barrel"), ("barrel_rev", "barrel_rev", "barrel_rev"),
                          ("onehot", "onehot", "onehot"), ("radix4", "radix4", "radix4"),
                          ("barrel", "barrel", "onehot"), ("onehot", "onehot", "barrel"),
                          ("radix4", "radix4", "onehot")):
        reg(_b, _n, _n, f"rot_{_kl}_{_kr}_{_kc}")(lambda g, b=_b, a=_kl, r=_kr, c=_kc: rot_bench(g, b, a, r, c))


# ---------------------------------------------------------------------------
# driver
# ---------------------------------------------------------------------------

def build_variant(bench, variant, fn, outdir):
    n_in, n_out = N_IN[bench], N_OUT[bench]
    t = time.monotonic()
    g = G(n_in)
    outs = fn(g)
    sim = g.simulate(outs)
    ref = ref_columns(bench, n_in, n_out, outdir / "tmp")
    if sim != ref:
        bad = [j for j in range(n_out) if sim[j] != ref[j]]
        raise AssertionError(f"{bench} {variant}: simulation mismatch on outputs {bad}")
    path = outdir / f"{bench}_{variant}.aig"
    ands, depth = g.write(path, outs)
    return path, ands, depth, time.monotonic() - t


POST = {
    "abcg": "&st; &dch -f; &if -g; &dch -f; &if -g; &dch -f; &if -g",
    "abca": "&st; &dch -f; &if -K 4 -a; &mfs; &st; &dc2; &dch -f; &if -K 4 -a; &mfs; &st; &dc2",
    "abcag": "&st; &dch -f; &if -K 4 -a; &mfs; &st; &dc2; &dch -f; &if -g; &dch -f; &if -g",
    "abcds": "&st; &deepsyn -T 60; &st",
}
POST_LONG = {"abcds300": "&st; &deepsyn -T 300; &st"}


def pareto(rows):
    """rows: (depth, ands, ...) -> non-dominated subset sorted by depth."""
    out = []
    for r in sorted(rows, key=lambda r: (r[0], r[1])):
        if not out or r[1] < out[-1][1]:
            out.append(r)
    return out


def post_pass(bench, variant, path, tag, outdir):
    t = time.monotonic()
    dst = outdir / f"{bench}_{variant}+{tag}.aig"
    if tag == "abcds" and path.stat().st_size > 20000:
        return None
    script = POST.get(tag) or POST_LONG[tag]
    abc_run(f'&r "{path}"; {script}; &w "{dst}"', timeout=1800)
    if not dst.exists():
        return None
    st = abc_stats(dst)
    return (st[0], st[1], f"{variant}+{tag}", dst, time.monotonic() - t) if st else None


def verify(bench, path, src, secs):
    r = subprocess.run([sys.executable, str(ROOT / "scripts/verify_seed.py"), bench, str(path),
                        "--src", src, "--gen-seconds", f"{secs:.2f}"], capture_output=True, text=True)
    return r.stdout.strip() or r.stderr.strip()


def long_pass(a):
    import csv
    from concurrent.futures import ThreadPoolExecutor
    rows = [r for r in csv.DictReader((ROOT / "seeds/points.tsv").open(), delimiter="\t")
            if r["src"].startswith("structured/") and (not a.bench or r["bench"] in a.bench)
            and "abcds300" not in r["src"]]
    jobs = []
    for bench in sorted({r["bench"] for r in rows}):
        mine = sorted({(int(r["ands"]), r["file"], r["src"][len("structured/"):]) for r in rows
                       if r["bench"] == bench})[: a.long]
        for _, f, v in mine:
            jobs.append((bench, v, Path(f)))
    with ThreadPoolExecutor(min(a.jobs, 8)) as pool:
        res = list(pool.map(lambda j: (j, post_pass(j[0], j[1], j[2], "abcds300", a.out)), jobs))
    for (bench, v, f), r in res:
        if r:
            print(verify(bench, r[3], f"structured/{r[2]}", r[4]), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "seeds/structured")
    ap.add_argument("--bench", nargs="*")
    ap.add_argument("--variant", default="")
    ap.add_argument("--no-verify", action="store_true")
    ap.add_argument("--no-post", action="store_true")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--long", type=int, default=0,
                    help="only run the long &deepsyn pass on the N smallest seeds (raw or post) per bench")
    a = ap.parse_args()
    if a.long:
        return long_pass(a)
    a.out.mkdir(parents=True, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    from structured_lib import score
    pool = ThreadPoolExecutor(min(a.jobs, 8))
    summary = []
    for bench in sorted(BUILDERS):
        if a.bench and bench not in a.bench:
            continue
        raw = []
        for variant, fn in BUILDERS[bench]:
            if a.variant and a.variant not in variant:
                continue
            path, ands, depth, secs = build_variant(bench, variant, fn, a.out)
            raw.append((depth, ands, variant, path, secs))
        front = pareto(raw)
        # keep the raw front plus the smallest raw point of each structure family prefix
        post = []
        if not a.no_post:
            small = sorted(front, key=lambda r: r[1])[:2]
            futs = [pool.submit(post_pass, bench, r[2], r[3], tag, a.out) for r in front for tag in POST
                    if tag != "abcds" or r in small]
            post = [f.result() for f in futs]
            post = [p for p in post if p]
        pfront = pareto(post)
        regs = [(r, f"structured/{r[2]}") for r in front] + [(r, f"structured/{r[2]}") for r in pfront]
        for r, src in regs:
            summary.append((bench, r[0], r[1], r[2]))
        print(f"{bench}: raw front " + " ".join(f"{r[1]}@{r[0]}({r[2]})" for r in front), flush=True)
        if pfront:
            print(f"{bench}: post front " + " ".join(f"{r[1]}@{r[0]}({r[2]})" for r in pfront), flush=True)
        print(f"{bench}: score raw={score(bench, [(r[0], r[1]) for r in front]):.1f} "
              f"all={score(bench, [(r[0], r[1]) for r in front + pfront]):.1f}", flush=True)
        if not a.no_verify:
            futs = [pool.submit(verify, bench, r[3], src, r[4]) for r, src in regs]
            for f in futs:
                print("  " + f.result(), flush=True)
    pool.shutdown()


if __name__ == "__main__":
    main()
