#!/usr/bin/env python3
"""Round-7 prefix-parity seeds (ex280-ex284): control/data meeting-point architectures.

    python3 gen/seed7/prefix.py [--bench ex281 ...] [--only KNOB] [--out aig]

Bench model (from gen/seed6/prefix.py spec): z_k = s_k ? x[T_k] : x[E_k], s_k prefix parity,
c_i = XOR_{k in K_i} z_k (K_i contiguous prefix), out_i = MAJ(z_a,z_b,c_i) or c_i ? z_a : z_b.

Architectures (knob = arch_variant):
  aff_<net>_<sel>   The 2-bit scan state (s, p) evolves by an affine map per bit:
                    s' = s ^ B,  p' = p ^ A*s ^ C   (A = x_T^x_E, B = x_k, C = local z).
                    Composition (A,B,C)o(A',B',C') = (A^A', B^B', C^C'^(A'&B)) is associative, so
                    every c_i is ONE parallel-prefix scan over this monoid (net = sk/ks/bk/rip);
                    control (s) is consumed inside the scan, never as a long parity then a mux.
                    sel: x = plain final mux; e2 = late-term cofactor expansion of the last combine.
  csel_b<bs>_<pin>  Carry-select on block entry state: for every output, compute the local
                    function for all 4 values of (sigma=s at block start, pi=p at block start),
                    with z_a/z_b re-derived under sigma; the late (sigma,pi) only meet at the
                    final 4:1 mux.  pin = how block-entry pi is made: aff (monoid scan) / xor.
Every AIG is simulated on the full domain against ref/exNNN.py before writing.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from seed6.prefix import spec
from structured_lib import G, ref_columns


class Ctx:
    def __init__(self, bench):
        self.n, self.S, self.T, self.E, self.outs = spec(bench)
        self.incl = 0 in self.S[0]  # inclusive parity contains its current bit
        self.g = G(self.n)
        self.x = self.g.inputs
        self.pc = {}
        k0s = {K[0] for _, _, _, K in self.outs if K}
        assert len(k0s) == 1
        self.k0 = k0s.pop()
        for _, _, _, K in self.outs:
            assert K == list(range(self.k0, self.k0 + len(K)))

    def par(self, Sset):
        S = frozenset(Sset)
        if S in self.pc:
            return self.pc[S]
        vs = sorted(S)
        if not vs:
            r = 0
        elif len(vs) == 1:
            r = self.x[vs[0]]
        else:
            h = 1
            while h * 2 < len(vs):
                h *= 2
            r = self.g.XOR(self.par(vs[:h]), self.par(vs[h:]))
        self.pc[S] = r
        return r

    def zk(self, k, s):
        return self.g.MUX(s, self.x[self.T[k]], self.x[self.E[k]])

    # ---- affine monoid
    def elem(self, k):
        g, x = self.g, self.x
        if getattr(self, "linsets", False):
            if k < self.k0:
                return (frozenset(), frozenset([k]), 0)
            C = g.MUX(x[k], x[self.T[k]], x[self.E[k]]) if self.incl else x[self.E[k]]
            return (frozenset([self.T[k]]) ^ frozenset([self.E[k]]), frozenset([k]), C)
        if k < self.k0:
            return (0, x[k], 0)
        A = g.XOR(x[self.T[k]], x[self.E[k]])
        C = g.MUX(x[k], x[self.T[k]], x[self.E[k]]) if self.incl else x[self.E[k]]
        return (A, x[k], C)

    def comb(self, L, R):
        g = self.g
        A1, B1, C1 = L
        A2, B2, C2 = R
        if getattr(self, "linsets", False):
            # A, B carried as variable sets (frozenset); telescoping cancels, shared balanced parity
            return (
                A1 ^ A2,
                B1 ^ B2,
                g.XOR_t([C1, C2, g.AND(self.par(A2), self.par(B1))]),
            )
        return (g.XOR(A1, A2), g.XOR(B1, B2), g.XOR_t([C1, C2, g.AND(A2, B1)]))

    def scan(self, els, net):
        n = len(els)
        P = list(els)
        if net == "rip":
            for i in range(1, n):
                P[i] = self.comb(P[i - 1], P[i])
        elif net == "sk":
            d = 1
            while d < n:
                for i in range(n):
                    if (i // d) % 2 == 1:
                        P[i] = self.comb(P[(i // d) * d - 1], P[i])
                d *= 2
        elif net == "ks":
            d = 1
            while d < n:
                P = [self.comb(P[i - d], P[i]) if i >= d else P[i] for i in range(n)]
                d *= 2
        elif net == "bk":
            d = 1
            while d < n:
                for i in range(2 * d - 1, n, 2 * d):
                    P[i] = self.comb(P[i - d], P[i])
                d *= 2
            d //= 2
            while d >= 1:
                for i in range(3 * d - 1, n, 2 * d):
                    P[i] = self.comb(P[i - d], P[i])
                d //= 2
        else:
            raise KeyError(net)
        return P

    def final(self, kind, za, zb, c):
        g = self.g
        if kind == "maj":
            return g.MUX(c, g.OR(za, zb), g.AND(za, zb))
        return g.MUX(c, za, zb)


def build_aff(cx, net, sel):
    n = cx.n
    els = [cx.elem(k) for k in range(n)]
    P = cx.scan(els, net)
    z = [cx.zk(k, cx.par(cx.S[k])) for k in range(n)]
    res = []
    for kind, a, b, K in cx.outs:
        if not K:
            res.append(cx.final(kind, z[a], z[b], 0))
            continue
        j = K[-1]
        if sel == "x" or j == 0:
            res.append(cx.final(kind, z[a], z[b], P[j][2]))
        else:
            # cofactor expansion on the last combine: c = C1 ^ C2 ^ (A2 & B1), with split
            # point m = largest power-of-two boundary; B1 (=s at m) is the late control.
            m = 1
            while m * 2 <= j:
                m *= 2
            L = P[m - 1]
            R = els[m]
            for k in range(m + 1, j + 1):
                R = cx.comb(R, els[k])
            # c = L.C ^ R.C ^ (R.A & L.B): select on L.B (sigma) and L.C (pi) at the end
            res.append(csel_merge(cx, kind, a, b, L[1], L[2], R[2], R[0], m))
    return res


def csel_merge(cx, kind, a, b, sig, pi, Cloc, Aloc, start):
    """y = F(sigma, pi) with z_a/z_b recomputed under sigma = s at block start."""
    g = cx.g
    if isinstance(sig, frozenset):
        sig = cx.par(sig)
    if isinstance(Aloc, frozenset):
        Aloc = cx.par(Aloc)
    F = {}
    for sv in (0, 1):
        zz = []
        for k in (a, b):
            if cx.S[k] >= frozenset(range(start)):
                s = cx.par(cx.S[k] - frozenset(range(start))) ^ sv
            else:
                s = cx.par(cx.S[k])
            zz.append(cx.zk(k, s))
        q = g.XOR(Cloc, Aloc) if sv else Cloc
        for pv in (0, 1):
            F[sv, pv] = cx.final(kind, zz[0], zz[1], q ^ pv)
    m1 = g.MUX(sig, F[1, 1], F[0, 1])
    m0 = g.MUX(sig, F[1, 0], F[0, 0])
    return g.MUX(pi, m1, m0)


def build_csel(cx, bs, pin):
    g = cx.g
    n = cx.n
    els = [cx.elem(k) for k in range(n)]
    starts = list(range(0, n, bs))
    # block-entry state (sigma, pi) for each block start st: composite of elements [0, st)
    entry = {0: (0, 0, 0)}
    if pin == "aff":
        P = cx.scan(els, "sk")
        for st in starts[1:]:
            entry[st] = P[st - 1]
    else:  # xor: sigma = balanced parity, pi = timing XOR of z's
        for st in starts[1:]:
            zs = [cx.zk(k, cx.par(cx.S[k])) for k in range(cx.k0, st)]
            entry[st] = (None, cx.par(range(st)), g.XOR_t(zs))
    res = []
    for kind, a, b, K in cx.outs:
        if not K:
            z = [cx.zk(k, cx.par(cx.S[k])) for k in (a, b)]
            res.append(cx.final(kind, z[0], z[1], 0))
            continue
        j = K[-1]
        st = max(s for s in starts if s <= j)
        st = max(st, 0)
        if st == 0:
            loc = els[0]
            for k in range(1, j + 1):
                loc = cx.comb(loc, els[k])
            z = [cx.zk(k, cx.par(cx.S[k])) for k in (a, b)]
            res.append(cx.final(kind, z[0], z[1], loc[2]))
            continue
        R = els[st]
        for k in range(st + 1, j + 1):
            R = cx.comb(R, els[k])
        _, sig, pi = entry[st]
        res.append(csel_merge(cx, kind, a, b, sig, pi, R[2], R[0], st))
    return res


def knobs():
    out = []
    for net in ("sk", "ks", "bk", "rip"):
        for sel in ("x", "e2"):
            out.append(f"aff_{net}_{sel}")
            out.append(f"affL_{net}_{sel}")
    for bs in (2, 3, 4, 5, 6, 8):
        for pin in ("aff", "xor"):
            out.append(f"csel_b{bs}_{pin}")
            if pin == "aff":
                out.append(f"cselL_b{bs}_{pin}")
    return out


def build(bench, knob):
    cx = Ctx(bench)
    p = knob.split("_")
    if p[0].endswith("L"):  # linear-set variant of the monoid
        cx.linsets = True
        p[0] = p[0][:-1]
    if p[0] == "aff":
        res = build_aff(cx, p[1], p[2])
    else:
        res = build_csel(cx, int(p[1][1:]), p[2])
    return cx.g, res, cx.n


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument(
        "--bench", nargs="*", default=["ex280", "ex281", "ex282", "ex283", "ex284"]
    )
    ap.add_argument("--out", default="aig")
    ap.add_argument(
        "--only", default="", help="Generate only variants containing this substring"
    )
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for bench in a.bench:
        for knob in knobs():
            if a.only and a.only not in knob:
                continue
            g, res, n = build(bench, knob)
            ref = ref_columns(bench, n, n, out / "cache")
            if g.simulate(res) != ref:
                raise ValueError(f"Simulation failed for {bench} {knob}")
            p = out / f"{bench}_{knob}.aig"
            ands, dep = g.write(p, res)
            print(f"{bench}\t{knob}\t{dep}\t{ands}\t{p}", flush=True)


if __name__ == "__main__":
    main()
