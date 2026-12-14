#!/usr/bin/env python3
"""Grow the fixed-point model of `gen/fpexp_proto.py` into an AIG, for
ex200 (bf16 exp), ex220 (fp16 exp), ex222 (fp16 exp10) and ex221 (fp16 exp2).

    python3 gen/fpexp_aig.py --bench ex220 --blocks      # build + exhaustive self-check
    python3 gen/fpexp_aig.py --bench ex220 --out seeds/fpexp/ex220.aig
    abc -q 'read_truth -xf data/truth/ex220.truth; st; &get; &cec -t seeds/fpexp/ex220.aig'

The netlist mirrors `fpexp_proto.model` operation for operation, so a bit-exact model plus a
bit-exact netlist is a proof by exhaustion: `aiglib.simulate` evaluates all 2**16 inputs with
big-int bit parallelism and compares against `ref/exNNN.py`.  (Registration is the caller's job;
this script never touches seeds/points.tsv.)

Blocks
    dec     decode, live comparator, special-case lines
    mult1   V = u*logc by signed-digit shift-add (no AND cells); for exp2 it is a pure shift
    shift   Y = (V >> PRE) >> t: barrel shifter
    abs     sign fold: k -> ~k, F -> -F
    tab     T / SL / Q2 on the top A fraction bits (one ABC &deepsyn call, shared decode)
    interp  term = SL[i]*lo >> QY, truncated partial-product heap
    quad    Q2[i]*lo[cq:]^2
    round   significand rounding: round-to-nearest-even, optionally via a 24-bit (binary32) stage
    pack    exponent add, flush/clamp, specials mux
"""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "ref"))

import fpexp_proto as P                       # noqa: E402
from aiglib import AIG, reference_columns     # noqa: E402
from intarith import Arith, BitHeap, add2     # noqa: E402
import fpunary_abc as FABC                    # noqa: E402

CFG = {"tree": "tdm", "adder": "bk"}


def sd_digits(v):
    """Canonical signed-digit expansion: [(shift, +-1)], no two adjacent nonzeros."""
    out, i = [], 0
    while v:
        if v & 1:
            if v & 3 == 3:
                out.append((i, -1))
                v += 1
            else:
                out.append((i, +1))
            v >>= 1
        else:
            v >>= 1
        i += 1
    return out


class Build:
    def __init__(self, sp):
        self.sp = sp
        self.fmt = sp.fmt
        self.g = AIG(16)
        self.ar = Arith(self.g)
        self.marks = []

    def mark(self, name):
        self.marks.append((name, len(self.g.nodes), max(self.g.level)))

    def blocks(self):
        rows, prev = [], 0
        for name, nodes, lev in self.marks + [("total", len(self.g.nodes), max(self.g.level))]:
            rows.append((name, nodes - prev, nodes, lev))
            prev = nodes
        return rows

    # ---------------- primitives ----------------
    def ge_const(self, bits, c):
        g = self.g
        eq, gt = 1, 0
        for i in range(len(bits) - 1, -1, -1):
            xi = bits[i]
            if (c >> i) & 1:
                eq = g.AND(eq, xi)
            else:
                gt = g.OR(gt, g.AND(eq, xi))
                eq = g.AND(eq, xi ^ 1)
        return g.OR(gt, eq)

    def le_const(self, bits, c):
        return self.ge_const([b ^ 1 for b in bits], (1 << len(bits)) - 1 - c)

    def barrel(self, v, sh, nout):
        g = self.g
        cur = list(v) + [0] * (1 << len(sh))
        for lvl in range(len(sh)):
            step = 1 << lvl
            cur = [g.MUX(sh[lvl], cur[j + step] if j + step < len(cur) else 0, cur[j])
                   for j in range(len(cur))]
        return cur[:nout]

    def rne(self, S, shift):
        """q = round(S / 2**shift), ties to even.  Returns q (free of S's low bits)."""
        g, ar = self.g, self.ar
        if shift <= 0:
            return list(S)
        guard = S[shift - 1]
        st = g.OR_n(S[:shift - 1]) if shift > 1 else 0
        lsb = S[shift] if shift < len(S) else 0
        up = g.AND(guard, g.OR(st, lsb))
        q = list(S[shift:])
        if not q:
            return [up]
        out = add2(ar, q, [up] + [0] * (len(q) - 1), 0, CFG["adder"])[0]
        return (out + [0] * (len(q) + 1))[:len(q) + 1]

    # ---------------- datapath ----------------
    def build(self):
        sp, F = self.sp, self.sp.fmt
        g, ar = self.g, self.ar
        M, E, BIAS = F.m, F.e, F.bias
        qy, a, qs, nvf, nb = sp.qy, sp.a, sp.qs, sp.nvf, sp.qy - sp.a
        x = g.inputs
        s, e, frac = x[E + M], x[M:E + M], x[0:M]
        self.mark("start")

        live = g.AND(self.ge_const(e, sp.elo), self.le_const(e, sp.ehi))
        small = self.le_const(e, sp.elo - 1)          # e < elo -> 1.0
        e_all1 = g.AND_n(list(e))
        frac_nz = g.OR_n(list(frac))
        is_nan = g.AND(e_all1, frac_nz)
        is_inf = g.AND(e_all1, frac_nz ^ 1)
        self.mark("dec")

        # ---- V = (2^M + frac)*logc in Q(nvf) ----
        L = P.log_int(sp.bench, nvf)
        W = M + 3 + nvf
        if L & (L - 1) == 0:                       # power of two (exp2): pure wiring
            k0 = L.bit_length() - 1                # V = (2^M + frac) << k0
            V = ([0] * k0 + list(frac) + [1])
            V = (V + [0] * W)[:W]
        else:
            h = BitHeap(ar, W)
            h.add_const((1 << M) * L)
            for sh, sgn in sd_digits(L):
                for i in range(M):
                    h.add(frac[i], sh + i, neg=(sgn < 0))
            h.compress(CFG["tree"])
            V = (h.finish(CFG["adder"]) + [0] * W)[:W]
        self.mark("mult1")

        # ---- Y = (V >> PRE) >> t,  t = ehi - e in [0, ehi-elo] ----
        PRE = self.sp.y_shift(sp.ehi - F.bias)     # shift at e = ehi
        span = sp.ehi - sp.elo
        tb = max(1, span.bit_length())
        tbits = add2(ar, [((sp.ehi + 1) >> j) & 1 for j in range(tb)],
                     [b ^ 1 for b in e[:tb]], 0, "ripple")[0]
        KI = self.sp.kbits
        Y = self.barrel(V[PRE:], tbits, qy + KI)
        k, Fr = Y[qy:qy + KI], Y[:qy]
        self.mark("shift")

        # ---- sign fold ----
        Fn = add2(ar, [b ^ 1 for b in Fr], [0] * qy, 1, CFG["adder"])[0]
        Fs = [g.MUX(s, Fn[i], Fr[i]) for i in range(qy)]
        ks = [g.MUX(s, k[i] ^ 1, k[i]) for i in range(KI)]
        fzero = g.AND(s, g.AND_n([b ^ 1 for b in Fr]))
        self.mark("abs")

        # ---- tables ----
        ihi = Fs[nb:qy]
        lo = Fs[:nb]
        cols, cuts = [], []
        for vals in (sp.T, sp.SL, sp.Q2):
            cuts.append(len(cols))
            for b in range(max(vals).bit_length()):
                c = 0
                for i, v in enumerate(vals):
                    if (v >> b) & 1:
                        c |= 1 << i
                cols.append(c)
        cuts.append(len(cols))
        tl = FABC.table(g, cols, a, ihi, script="deeps")
        T, SL, Q2 = tl[cuts[0]:cuts[1]], tl[cuts[1]:cuts[2]], tl[cuts[2]:cuts[3]]
        self.mark("tab")

        # ---- interp ----
        TW = len(SL) + nb + 2
        TH = BitHeap(ar, TW)
        for j, sl in enumerate(SL):
            for i in range(nb):
                if i + j >= sp.cut:
                    TH.add(g.AND(lo[i], sl), i + j)
        TH.add_const(sp.comp)
        TH.compress(CFG["tree"])
        term = (TH.finish(CFG["adder"]) + [0] * TW)[:TW]
        self.mark("interp")

        # ---- quad ----
        cq = min(sp.cq, nb)
        loc = lo[nb - cq:]
        sq = BitHeap(ar, 2 * cq + 2)
        for i in range(cq):
            sq.add(loc[i], 2 * i)
            for j in range(i + 1, cq):
                sq.add(g.AND(loc[i], loc[j]), i + j + 1)
        sq.compress(CFG["tree"])
        loc2 = (sq.finish(CFG["adder"]) + [0] * (2 * cq + 2))[:2 * cq + 2]
        if sp.l2drop:
            for i in range(sp.l2drop):
                loc2[i] = 0
        qsh = 2 * qy + P.KQ2 - qs - 2 * (nb - cq)
        QW = len(Q2) + len(loc2) + 2
        QH = BitHeap(ar, QW)
        for j, q in enumerate(Q2):
            for i in range(len(loc2)):
                if i + j - qsh >= 0:
                    QH.add(g.AND(loc2[i], q), i + j)
        QH.compress(CFG["tree"])
        quad = (QH.finish(CFG["adder"]) + [0] * QW)[:QW]
        self.mark("quad")

        # ---- S = T + term>>QY + quad>>qsh ----
        SW = qs + 3
        S = BitHeap(ar, SW)
        for i, v in enumerate(T):
            S.add(v, i)
        for i, v in enumerate(term[qy:]):
            S.add(v, i)
        for i, v in enumerate(quad[qsh:]):
            S.add(v, i)
        if not sp.rne:                              # round-half-up folded into the heap
            shift = qs - M
            S.add_const(1 << (shift - 1))
        S.compress(CFG["tree"])
        Sb = (S.finish(CFG["adder"]) + [0] * SW)[:SW]
        self.mark("sumS")

        # ---- significand ----
        if sp.rne:
            sig = self.rne(self.rne(Sb, qs - 23), 23 - M) if sp.dbl else self.rne(Sb, qs - M)
        else:
            sig = Sb[qs - M:]
        mant = sig[0:M]
        carry = sig[M + 1]                        # 1 only when the significand wrapped
        self.mark("round")

        # ---- pack: E = ks + bias (+carry); flush when k+bias <= 0 ----
        KI2 = KI + 1
        ksx = list(ks) + [ks[KI - 1]]              # sign-extend
        Epre = add2(ar, ksx, [(BIAS >> j) & 1 for j in range(KI2)], 0, CFG["adder"])[0]
        Epre = (Epre + [0] * KI2)[:KI2]
        carry = g.OR(carry, fzero)                 # f = 1.0 exactly: bump the exponent
        Ef = add2(ar, Epre, [carry] + [0] * (KI2 - 1), 0, CFG["adder"])[0]
        Ef = (Ef + [0] * KI2)[:KI2]
        flush = Epre[KI2 - 1] if F.flush == "pre" else Ef[KI2 - 1]
        flush = g.OR(flush, g.AND_n([b ^ 1 for b in (Epre if F.flush == "pre" else Ef)]))
        over = self.ge_const(Ef, (1 << E) - 1)
        self.mark("pack")

        INF, NAN, ONE = F.inf, F.qnan, F.one
        b = lambda w: [(w >> i) & 1 for i in range(16)]
        body = [mant[j] if j < M else Ef[j - M] for j in range(16)]
        body = [g.MUX(over, b(INF)[j], body[j]) for j in range(16)]
        body = [g.AND(body[j], flush ^ 1) for j in range(16)]
        infw = [g.AND(b(INF)[j], s ^ 1) for j in range(16)]
        cst = [g.MUX(small, b(ONE)[j], infw[j]) for j in range(16)]
        out = [g.MUX(live, body[j], cst[j]) for j in range(16)]
        out = [g.MUX(is_inf, infw[j], out[j]) for j in range(16)]
        out = [g.MUX(is_nan, b(NAN)[j], out[j]) for j in range(16)]
        self.mark("mux")
        return out

    def shift_const(self, v, k):
        """v << k as a list (pure wiring)."""
        if k <= 0:
            return v
        return [0] * k + v


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", default="ex200")
    ap.add_argument("--out", default=None)
    ap.add_argument("--blocks", action="store_true")
    ap.add_argument("--no-write", action="store_true")
    ap.add_argument("--tree", default="tdm")
    ap.add_argument("--adder", default="bk")
    ap.add_argument("--set", default="", help="width overrides: qy=27,cut=24,...")
    args = ap.parse_args(argv)
    CFG["tree"], CFG["adder"] = args.tree, args.adder
    kw = {}
    for kv in filter(None, args.set.split(",")):
        k, v = kv.split("=")
        kw[k] = int(v)
    sp = P.Spec(args.bench, **kw)
    sp.rne = sp.fmt.e == 5                     # fp16 references round half-to-even
    sp.kbits = _kbits(sp)
    b = Build(sp)
    outs = b.build()
    n, lev = len(b.g.nodes), max(b.g.level)
    if args.blocks:
        print(f"{'block':10s} {'AND':>7s} {'nodes':>7s} {'lev':>4s}")
        for name, d, tot, lv in b.blocks():
            print(f"{name:10s} {d:7d} {tot:7d} {lv:4d}")
    print(f"{args.bench}: qy={sp.qy} nvf={sp.nvf} qs={sp.qs} a={sp.a} cq={sp.cq} cut={sp.cut} "
          f"slbits={kw.get('slbits','-')} l2drop={sp.l2drop} dbl={sp.dbl} kbits={sp.kbits}: "
          f"nodes {n} lev {lev}")
    cols = b.g.simulate(outs)
    refc = reference_columns(P.BENCH[args.bench][5].f, 16, 16)
    bad = 0
    for j in range(16):
        d = cols[j] ^ refc[j]
        if d:
            bad += bin(d).count("1")
            x = (d & -d).bit_length() - 1
            want = sum(((refc[k] >> x) & 1) << k for k in range(16))
            got = sum(((cols[k] >> x) & 1) << k for k in range(16))
            print(f"  MISMATCH x=0x{x:04x} ref=0x{want:04x} got=0x{got:04x}")
    print(f"self-check: {'OK, 0/65536' if bad == 0 else str(bad) + ' wrong output bits'}")
    if not args.no_write and bad == 0:
        outp = Path(args.out or (ROOT / f"seeds/fpexp/{args.bench}.aig"))
        outp.parent.mkdir(parents=True, exist_ok=True)
        nodes, lev = b.g.write(outp, outs)
        print(f"wrote {outp} ({nodes} nodes in the cone, lev {lev})")
    return 0 if bad == 0 else 1


def _kbits(sp):
    """bits needed to hold k = floor(|y|) and its one's complement, from the live range."""
    mag = int(2.0 ** (sp.ehi - sp.fmt.bias + 1) * float(sp.logc)) + 1
    n = 2
    while (1 << (n - 1)) < mag + 2:
        n += 1
    return n


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
