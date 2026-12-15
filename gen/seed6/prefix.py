#!/usr/bin/env python3
"""Round-6 prefix-parity seeds (ex280-ex284): new quadratic / segmented / cofactor architectures.

    cd <this dir>; OMP_NUM_THREADS=1 nice -n 15 python3 prefix.py [--bench ex280 ...] [--out aig]

Every bench is   z_k = s_k ? x[t_k] : x[e_k]    (s_k = in/exclusive prefix parity of x)
                 out_i = MAJ(z_a, z_b, c_i)  or  out_i = c_i ? z_a : z_b,   c_i = XOR_{k in K_i} z_k.
c_i is a GF(2) quadratic in x.  Architectures (knob = <carch>_<darch>_<sel>):
  carch  dk   Dickson reduction  c = XOR U_j V_j ^ L   (greedy pair choice)
         seg  segmented shared prefix: s_k = (XOR of whole blocks below) ^ (partial block), so
              sum s_k d_k = XOR_c X_c * T_c  ^  local quadratics;  X_c (block parity) shared by
              every output, T_c = suffix sum of block differences
         seg3/seg4/seg6 block size
  darch  mux  z via mux of parity, a|b / a&b from z
         shan a|b and a&b Shannon-expanded on the late parity s_a (s_b = s_a ^ local) -> local leaves
  sel    x    collapse c to one literal (timing-driven XOR with mux-folding of products), final mux
         eN   late-select expansion up to N levels: mux(t ^ R, A, B) = mux(t, sel(R,B,A), sel(R,A,B))
              (complementary cofactors precomputed for both values of the latest term)
Every AIG is simulated on the full domain against ref/exNNN.py before writing.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse

from structured_lib import G, ref_columns

# ----------------------------------------------------------------------------- specs


def spec(bench):
    if bench == "ex280":
        n = 12
        incl = True
        t = lambda k: 11 - k
        e = lambda k: (k + 1) % n
        outs = [("maj", i, (i + 2) % n, list(range(i))) for i in range(n)]
    elif bench == "ex281":
        n = 13
        incl = True
        t = lambda k: n - 1 - k
        e = lambda k: (k + 1) % n
        outs = [("sel", (i + 2) % n, i, list(range(i + 1))) for i in range(n)]
    elif bench == "ex282":
        n = 14
        incl = False
        t = lambda k: (-k) % n
        e = lambda k: k
        outs = [
            ("maj", (j + 1) % n, (j + 3) % n, list(range(1, j + 1))) for j in range(n)
        ]
    elif bench == "ex283":
        n = 15
        incl = False
        t = lambda k: (-k) % n
        e = lambda k: k
        outs = [
            ("maj", (i + 1) % n, (i + 3) % n, [(k + 1) % n for k in range(i)])
            for i in range(n)
        ]
    elif bench == "ex284":
        n = 16
        incl = True
        t = lambda k: 15 - k
        e = lambda k: (k + 1) % n
        outs = [("sel", (i + 2) % n, i, list(range(i + 1))) for i in range(n)]
    else:
        raise KeyError(bench)
    S = [frozenset(range(k + 1)) if incl else frozenset(range(k)) for k in range(n)]
    T = [t(k) for k in range(n)]
    E = [e(k) for k in range(n)]
    return n, S, T, E, outs


# ----------------------------------------------------------------------------- algebra
# A linear form is a frozenset of var indices (plus const handled separately).


def lin(*vs):
    r = set()
    for v in vs:
        r ^= {v}
    return frozenset(r)


def zpoly(S, T, E, k):
    """z_k = E ^ S*(T^E) as monomial set."""
    d = lin(T[k], E[k])
    q = {frozenset([E[k]])}
    for a in S[k]:
        for b in d:
            q ^= {frozenset([a, b]) if a != b else frozenset([a])}
    return q


def dickson(q, rule="minnb"):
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
        if rule == "minnb":
            key = lambda ab, nb=nb: (len(nb[ab[0]]) + len(nb[ab[1]]), ab)
        else:
            key = lambda ab, nb=nb: (-len(nb[ab[0]]) - len(nb[ab[1]]), ab)
        a, b = min((tuple(sorted(m)) for m in quad), key=key)
        A = nb[a] - {b}
        Bf = nb[b] - {a}
        q = {m for m in q if not (len(m) == 2 and (a in m or b in m))}
        pairs.append((frozenset({a} ^ Bf), frozenset({b} ^ A)))
        for c in A:
            for d in Bf:
                q ^= {frozenset([c, d]) if c != d else frozenset([c])}
    L = frozenset(next(iter(m)) for m in q if len(m) == 1)
    return pairs, L, const


def poly_of_terms(pairs, L, const):
    q = set()
    for U, V in pairs:
        for a in U:
            for b in V:
                q ^= {frozenset([a, b]) if a != b else frozenset([a])}
    for v in L:
        q ^= {frozenset([v])}
    if const:
        q ^= {frozenset()}
    return q


# ----------------------------------------------------------------------------- builder


class B:
    def __init__(self, n):
        self.g = G(n)
        self.x = self.g.inputs
        self.par_cache = {}

    def par(self, S):
        """parity of var set S, balanced over sorted index order (shares across outputs)."""
        S = frozenset(S)
        if S in self.par_cache:
            return self.par_cache[S]
        vs = sorted(S)
        if not vs:
            r = 0
        elif len(vs) == 1:
            r = self.x[vs[0]]
        else:
            # split at the largest power of two boundary to share prefix-like subtrees
            h = 1
            while h * 2 < len(vs):
                h *= 2
            r = self.g.XOR(self.par(vs[:h]), self.par(vs[h:]))
        self.par_cache[S] = r
        return r

    def lev(self, l):
        return self.g.lev(l)

    # terms: list of ('l', lit) or ('p', U_lit, V_lit)
    def tdepth(self, t):
        return (
            self.lev(t[1]) if t[0] == "l" else max(self.lev(t[1]), self.lev(t[2])) + 1
        )

    def collapse(self, terms):
        """timing-driven XOR of terms; products folded as mux(U, V^R, R) when shallower."""
        g = self.g
        lits = [t[1] for t in terms if t[0] == "l"]
        prods = sorted(
            [t for t in terms if t[0] == "p"],
            key=lambda t: max(self.lev(t[1]), self.lev(t[2])),
        )
        # fold products, earliest first, into the running XOR of the linear part
        R = g.XOR_t(lits)
        pending = []
        for _, U, V in prods:
            # option 1: AND then XOR later (deferred, put as literal)
            # option 2: fold now
            dU, dV, dR = self.lev(U), self.lev(V), self.lev(R)
            and_d = max(dU, dV) + 1
            fold_d = max(dU, max(dV, dR) + 2, dR) + 2
            xor_d = max(and_d, dR) + 2
            if fold_d < xor_d and R > 1:
                # put the later of U/V as select
                if dV > dU:
                    U, V = V, U
                R = g.MUX(U, g.XOR(V, R), R)
            else:
                pending.append(g.AND(U, V))
        return g.XOR_t([R] + pending)

    def sel(self, terms, A, Bv, budget):
        """mux(XOR terms, A, Bv) with up to `budget` levels of late-term cofactor expansion."""
        g = self.g
        if not terms:
            return Bv
        best = None
        c = self.collapse(terms)
        cand = g.MUX(c, A, Bv)
        best = (self.lev(cand), 0, cand)
        if budget > 0 and len(terms) > 1:
            # latest term
            i = max(range(len(terms)), key=lambda j: self.tdepth(terms[j]))
            t = terms[i]
            rest = terms[:i] + terms[i + 1 :]
            if t[0] == "l":
                hi = self.sel(rest, Bv, A, budget - 1)
                lo = self.sel(rest, A, Bv, budget - 1)
                r = g.MUX(t[1], hi, lo)
            else:
                U, V = t[1], t[2]
                if self.lev(V) > self.lev(U):
                    U, V = V, U
                hi = self.sel(rest + [("l", V)], A, Bv, budget - 1)
                lo = self.sel(rest, A, Bv, budget - 1)
                r = g.MUX(U, hi, lo)
            if self.lev(r) < best[0]:
                best = (self.lev(r), 1, r)
        return best[2]


# ----------------------------------------------------------------------------- c_i term lists


def terms_dickson(b, q, rule):
    pairs, L, const = dickson(q, rule)
    assert poly_of_terms(pairs, L, const) == q
    terms = [("p", b.par(U), b.par(V)) for U, V in pairs]
    if L:
        terms.append(("l", b.par(L)))
    if const:
        terms.append(("l", 1))
    return terms


def terms_seg(b, n, S, T, E, K, bs):
    """c = XOR_{k in K} z_k, z_k = e_k ^ s_k d_k, s_k split on blocks of size bs."""
    blocks = [frozenset(range(j, min(j + bs, n))) for j in range(0, n, bs)]
    linear = lin(*[E[k] for k in K])
    Tc = {}  # block index -> linear form T_c
    local = set()  # residual quadratic monomials
    for k in K:
        d = lin(T[k], E[k])
        rem = set(S[k])
        for ci, blk in enumerate(blocks):
            if blk <= S[k]:
                Tc[ci] = Tc.get(ci, frozenset()) ^ d
                rem -= blk
        for a in rem:
            for v in d:
                local ^= {frozenset([a, v]) if a != v else frozenset([a])}
    terms = []
    lin_extra = set()
    for ci, Tl in Tc.items():
        if not Tl:
            continue
        X = blocks[ci]
        terms.append(("p", b.par(X), b.par(Tl)))
    loc_lin = {m for m in local if len(m) == 1}
    local -= loc_lin
    for m in loc_lin:
        lin_extra ^= set(m)
    if local:
        pairs, L, const = dickson(local)
        assert not const
        terms += [("p", b.par(U), b.par(V)) for U, V in pairs]
        lin_extra ^= set(L)
    allL = frozenset(set(linear) ^ lin_extra)
    if allL:
        terms.append(("l", b.par(allL)))
    return terms


# ----------------------------------------------------------------------------- whole bench


def build(bench, carch, darch, selb):
    n, S, T, E, outs = spec(bench)
    b = B(n)
    g, x = b.g, b.x
    s_lit = [b.par(S[k]) for k in range(n)]
    z = [g.MUX(s_lit[k], x[T[k]], x[E[k]]) for k in range(n)]

    def zcof(k, ref, val):
        """z_k given s_ref == val, where S[k] ^ S[ref] is small: local function."""
        delta = S[k] ^ S[ref]
        dl = b.par(delta) ^ val  # s_k = s_ref ^ delta
        return g.MUX(dl, x[T[k]], x[E[k]])

    res = []
    for kind, a, bb, K in outs:
        q = set()
        for k in K:
            q ^= zpoly(S, T, E, k)
        if carch.startswith("dk"):
            terms = terms_dickson(b, q, "maxnb" if carch == "dkmax" else "minnb")
        elif carch.startswith("seg"):
            terms = terms_seg(b, n, S, T, E, K, int(carch[3:]))
        elif carch == "zx":
            terms = [("l", z[k]) for k in K]
        else:
            raise KeyError(carch)
        budget = 0 if selb == "x" else int(selb[1:])
        if kind == "maj":
            if darch == "mux":
                A, Bv = g.OR(z[a], z[bb]), g.AND(z[a], z[bb])
            else:  # Shannon on s_a
                o1 = g.OR(x[T[a]], zcof(bb, a, 1))
                o0 = g.OR(x[E[a]], zcof(bb, a, 0))
                a1 = g.AND(x[T[a]], zcof(bb, a, 1))
                a0 = g.AND(x[E[a]], zcof(bb, a, 0))
                A, Bv = g.MUX(s_lit[a], o1, o0), g.MUX(s_lit[a], a1, a0)
            res.append(b.sel(terms, A, Bv, budget))
        else:
            res.append(b.sel(terms, z[a], z[bb], budget))
    return g, res


CARCH = ["dk", "dkmax", "seg3", "seg4", "seg6", "zx"]
DARCH = ["mux", "shan"]
SELS = ["x", "e1", "e2", "e3"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--bench", nargs="*", default=["ex280", "ex281", "ex282", "ex283", "ex284"]
    )
    ap.add_argument("--out", default=str(ROOT / "seeds/seed6/aig"))
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for bench in a.bench:
        n = spec(bench)[0]
        ref = ref_columns(bench, n, n, ROOT / "seeds/seed6/cache")
        for c in CARCH:
            for d in DARCH:
                for s_ in SELS:
                    knob = f"{c}_{d}_{s_}"
                    if a.only and a.only not in knob:
                        continue
                    g, res = build(bench, c, d, s_)
                    if g.simulate(res) != ref:
                        print(f"{bench}\t{knob}\tSIM_FAIL", flush=True)
                        continue
                    p = out / f"{bench}_{knob}.aig"
                    ands, dep = g.write(p, res)
                    print(f"{bench}\t{knob}\t{dep}\t{ands}\t{p}", flush=True)


if __name__ == "__main__":
    main()
