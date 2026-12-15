#!/usr/bin/env python3
"""Compact fixed-point bf16 exp datapath (ex200 bf16 exp, ex202 bf16 exp10).

New structure relative to gen/fpexp_aig.py:
  * no interpolation multiply and no quadratic block, and no 63-bit T/SL/Q2 table.
  * the reduced argument F = frac(x_abs*log2c) is computed exactly in Q fractional bits
    (constant multiply of the 8-bit significand by log2(c), then a barrel shift).
  * the rounded 8-bit significand is obtained from a single 256-entry table on the top
    8 bits of F (m0 = bucket base, tau = position of the one rounding threshold inside
    the bucket) plus a 1-bit comparator `lo > tau`.  With 2^-8 buckets the value
    128*2^F spans < 0.7 mantissa LSB per bucket, so there is at most one threshold.
  * sign fold is done as a two's-complement negate of F (only 24/25 bits) and the
    exponent is ~k_abs (no carry chain for the sign fold).
  * ex202 needs the reference's binary32 intermediate double rounding; that is encoded
    directly in the threshold table (the threshold shifts by 2^-17 either way depending
    on the parity of the bucket base) - still one table.

    python3 gen/fpexp2_aig.py --bench ex200 --blocks
    python3 gen/fpexp2_aig.py --bench ex200 --out seeds/fpexp2/ex200.aig
    python3 gen/fpexp2_aig.py --bench ex202 --out seeds/fpexp2/ex202.aig
"""
import argparse, hashlib, os, subprocess, sys, tempfile
from decimal import Decimal, getcontext
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "ref"))

from aiglib import AIG                    # noqa: E402
from intarith import Arith, BitHeap, add2  # noqa: E402
import ex200, ex202                        # noqa: E402

getcontext().prec = 120
TWO = Decimal(2)
LN2 = TWO.ln()
L2E = Decimal(1).exp().ln() / LN2
L2_10 = Decimal(10).ln() / LN2

BENCH = {
    "ex200": dict(elo=118, ehi=133, logc=L2E, dbl=False, Q=24, NVF=25, ref=ex200,
                  tree="tdm", adder="sklansky", tab="deep40"),
    "ex202": dict(elo=116, ehi=132, logc=L2_10, dbl=True, Q=25, NVF=24, ref=ex202,
                  tree="tdm", adder="sklansky", tab="db"),
}
A = 8

TMP = ROOT / "seeds/fpexp2/tmp"
CACHE = TMP / "cache"
CACHE.mkdir(parents=True, exist_ok=True)
TAB_SCRIPTS = {
    "db": "collapse; sop; fx; strash; dc2; &get -n; &b; &put; &get -n; &b; &put",
    "deep20": "collapse; sop; fx; strash; dc2; &get -n; &deepsyn -T 20; &put; &get -n; &b; &put",
    "deep40": "collapse; sop; fx; strash; dc2; &get -n; &deepsyn -T 40; &put; &get -n; &b; &put",
}
TAB_SCRIPT = TAB_SCRIPTS["db"]


# ---------------------------------------------------------------- tables
def make_tables(bench, Q, NVF):
    """Return (m0[256], tau'[256]) where m = m0[h] + (l > tau'[h])."""
    sp = BENCH[bench]
    nb = Q - A
    N = 1 << nb
    eps = Decimal(2) ** (-17) if sp["dbl"] else Decimal(0)
    m0, tau = [], []
    for h in range(256):
        Av = Decimal(128) * (TWO ** (Decimal(h) / Decimal(256)))
        base = int((Av + Decimal("0.5")).to_integral_value(rounding="ROUND_FLOOR"))
        target = Decimal(base) + Decimal("0.5")
        if sp["dbl"]:
            # binary32 intermediate lands on the tie within 2^-17 of it; RNE picks even
            target += eps if (base & 1) == 0 else -eps
        if target >= Av:
            lv = Decimal(1 << Q) * ((target / Av).ln() / LN2)
            tt = int(lv.to_integral_value(rounding="ROUND_CEILING"))
        else:
            tt = 0
        if tt > N:
            tt = N
        tau.append(min(tt - 1, N - 1))
        m0.append(base)
    return m0, tau


def _read_aiger(data):
    nl = data.index(b"\n")
    M, I, L, O, Ad = map(int, data[:nl].decode().split()[1:6])
    assert L == 0
    pos = nl + 1
    outs = []
    for _ in range(O):
        e = data.index(b"\n", pos)
        outs.append(int(data[pos:e]))
        pos = e + 1
    ands = []
    for k in range(Ad):
        lhs = 2 * (I + 1 + k)
        ds = []
        for _ in range(2):
            x, sh = 0, 0
            while True:
                b = data[pos]
                pos += 1
                x |= (b & 0x7F) << sh
                sh += 7
                if not b & 0x80:
                    break
            ds.append(x)
        r0 = lhs - ds[0]
        ands.append((lhs, r0, r0 - ds[1]))
    return I, outs, ands


def synth_table(cols, n, script):
    key = hashlib.sha1((script + f"|{n}|" + ",".join(map(hex, cols))).encode()).hexdigest()[:20]
    out = CACHE / f"{key}.aig"
    if out.exists():
        return out.read_bytes()
    tt = TMP / f"{key}.{os.getpid()}.truth"
    with tt.open("w") as fh:
        for c in cols:
            fh.write(format(c, f"0{1 << n}b") + "\n")
    tmp = TMP / f"{key}.{os.getpid()}.aig"
    cmd = f'read_truth -xf "{tt}"; {script}; write_aiger "{tmp}"'
    r = subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=900)
    if not tmp.exists():
        raise RuntimeError(f"abc table synth failed:\n{r.stdout}\n{r.stderr}")
    os.replace(tmp, out)
    tt.unlink()
    return out.read_bytes()


def embed_table(g, cols, n, inputs, script=TAB_SCRIPT):
    I, outs, ands = _read_aiger(synth_table(cols, n, script))
    m = {0: 0}
    for i in range(I):
        m[i + 1] = inputs[i]

    def lit(l):
        return m[l >> 1] ^ (l & 1)

    for lhs, r0, r1 in ands:
        m[lhs >> 1] = g.AND(lit(r0), lit(r1))
    return [lit(o) for o in outs]


# ---------------------------------------------------------------- builder
def sd_digits(v):
    out, i = [], 0
    while v:
        if v & 1:
            if v & 3 == 3:
                out.append((i, -1)); v += 1
            else:
                out.append((i, +1))
            v >>= 1
        else:
            v >>= 1
        i += 1
    return out


class Circuit:
    """Shared combinational building blocks for the 16-bit exponential generators."""

    def __init__(self):
        self.g = AIG(16)
        self.ar = Arith(self.g)

    def barrel(self, v, sh, nout, maxshift):
        g = self.g
        need = nout + maxshift
        cur = (list(v) + [0] * need)[:need]
        for lvl in range(len(sh)):
            step = 1 << lvl
            cur = [g.MUX(sh[lvl], cur[j + step] if j + step < len(cur) else 0, cur[j])
                   for j in range(len(cur))]
        return cur[:nout]

    def diff_const(self, bits, c):
        """bits - c  (mod 2^len(bits)), LSB-first; constant c."""
        n = len(bits)
        cb = [((c >> j) & 1) ^ 1 for j in range(n)]
        return add2(self.ar, list(bits), cb, 1, "sklansky")[0]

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


    def prefix_and(self, bits):
        """Sklansky prefix AND: P[i] = AND(bits[0..i]); depth ceil(log2 n)."""
        g = self.g
        P = list(bits)
        n = len(P)
        step = 1
        while step < n:
            Q = list(P)
            for i in range(n):
                if (i // step) % 2 == 1:
                    j = (i // step) * step - 1
                    Q[i] = g.AND(P[i], P[j])
            P = Q
            step <<= 1
        return P

    def inc(self, x, cin):
        """y = x + cin (mod 2^len); shallow AND-prefix incrementer."""
        g = self.g
        P = self.prefix_and(x)
        y = [g.XOR(x[0], cin)]
        for i in range(1, len(x)):
            c = g.AND(cin, P[i - 1])
            y.append(g.XOR(x[i], c))
        return y

    def cmp_gt(self, a, b):
        """a > b balanced prefix network (LSB-first)."""
        g = self.g
        G, P = [], []
        for i in range(len(a)):
            G.append(g.AND(a[i], b[i] ^ 1))     # a_i & ~b_i
            P.append(g.OR(a[i], b[i] ^ 1))      # a_i | ~b_i  (>= propagate)
        while len(G) > 1:
            nG, nP = [], []
            n = len(G)
            i = 0
            while i < n:
                if i + 1 < n:
                    # combine higher (i+1) with lower (i)
                    nG.append(g.OR(G[i + 1], g.AND(P[i + 1], G[i])))
                    nP.append(g.AND(P[i + 1], P[i]))
                else:
                    nG.append(G[i]); nP.append(P[i])
                i += 2
            G, P = nG, nP
        return G[0]


class Build(Circuit):
    def __init__(self, bench, tree=None, adder=None, table_script=None,
                 Q=None, NVF=None):
        self.bench = bench
        sp = BENCH[bench]
        tree = tree or sp["tree"]
        adder = adder or sp["adder"]
        table_script = table_script or TAB_SCRIPTS[sp["tab"]]
        self.sp = sp
        self.elo, self.ehi = sp["elo"], sp["ehi"]
        self.Q = Q or sp["Q"]
        self.NVF = NVF or sp["NVF"]
        self.nb = self.Q - A
        self.tree, self.adder, self.tab_script = tree, adder, table_script
        super().__init__()
        self.marks = []
        self.Cf = int((sp["logc"] * (1 << self.NVF)).to_integral_value())
        self.m0, self.tau = make_tables(bench, self.Q, self.NVF)

    def mark(self, name):
        self.marks.append((name, len(self.g.nodes), max(self.g.level)))

    def one(x):
        pass

    def build(self):
        g, ar = self.g, self.ar
        Q, nb, NVF = self.Q, self.nb, self.NVF
        x = g.inputs
        s = x[15]
        e = x[7:15]
        frac = x[0:7]
        self.mark("start")

        # ---- decode / range controls (early) ----
        is255 = g.AND_n(e)
        nzfrac = g.OR_n(frac)
        is_nan = g.AND(is255, nzfrac)
        is_inf0 = g.AND(is255, nzfrac ^ 1)
        low = self.ge_const(e, self.elo) ^ 1
        high = self.ge_const(e, self.ehi + 1)
        self.mark("dec")

        # ---- P = (128+frac)*Cf ----
        Cf = self.Cf
        Pw = (255 * Cf).bit_length()
        heap = BitHeap(ar, Pw)
        heap.add_const((1 << 7) * Cf)
        for sh, sgn in sd_digits(Cf):
            for i in range(7):
                heap.add(frac[i], sh + i, neg=(sgn < 0))
        heap.compress(self.tree)
        P = heap.finish(self.adder)
        P = (P + [0] * Pw)[:Pw]
        self.mark("mult")

        # ---- Y = (P >> s0) >> sel,  sel = ehi - e in [0, nlive-1] ----
        s0 = NVF + 134 - Q - self.ehi
        assert s0 >= 0, s0
        V = P[s0:]
        w = Q + 8
        nlive = self.ehi - self.elo + 1
        selbits = 4 if nlive <= 16 else 5
        kin = [(self.ehi >> j) & 1 for j in range(selbits)]
        sel = add2(ar, kin, [b ^ 1 for b in e[:selbits]], 1, "sklansky")[0]
        if selbits == 5:
            # 4-level barrel on sel[3:0]; the only value >=16 is sel==16, a static shift
            Y4 = self.barrel(V, sel[:4], w, 15)
            V16 = (V[16:] + [0] * w)[:w]
            hi16 = sel[4]
            Y = [g.MUX(hi16, V16[j], Y4[j]) for j in range(w)]
        else:
            Y = self.barrel(V, sel, w, nlive - 1)
        self.mark("shift")

        Fabs = Y[:Q]
        kabs = Y[Q:Q + 8]

        # ---- sign fold ----
        Fabs_hi = Fabs[nb:Q]
        Fabs_lo = Fabs[:nb]
        lo_nz = g.OR_n(Fabs_lo)
        lneg = self.inc([b ^ 1 for b in Fabs_lo], 1)
        # negative high: ~hi + (lo == 0)
        hneg1 = self.inc([b ^ 1 for b in Fabs_hi], 1)
        hneg0 = [b ^ 1 for b in Fabs_hi]
        hneg = [g.MUX(lo_nz, hneg0[i], hneg1[i]) for i in range(8)]
        l = [g.MUX(s, lneg[i], Fabs_lo[i]) for i in range(nb)]
        h = [g.MUX(s, hneg[i], Fabs_hi[i]) for i in range(8)]
        # k = s ? ~kabs : kabs  (9-bit signed: bit8 = s)
        k = [g.MUX(s, kabs[i] ^ 1, kabs[i]) for i in range(8)] + [s]
        self.mark("abs")

        # ---- table: h -> (m0[8], tau'[nb]) ----
        cols = []
        for j in range(8):
            c = 0
            for i in range(256):
                if (self.m0[i] >> j) & 1:
                    c |= 1 << i
            cols.append(c)
        for j in range(nb):
            c = 0
            for i in range(256):
                if (self.tau[i] >> j) & 1:
                    c |= 1 << i
            cols.append(c)
        tbl = embed_table(g, cols, 8, h, self.tab_script)
        m0 = tbl[:8]
        taup = tbl[8:8 + nb]
        self.mark("tab")

        # ---- comparator l > taup ----
        c1 = self.cmp_gt(l, taup)
        # ---- m8 = m0 + c1 : field = low 7 bits, carry when m0==255 & c1 ----
        m8 = self.inc(m0, c1)
        field = m8[:7]
        carry = g.AND(c1, g.AND_n(m0))
        self.mark("cmp")

        # ---- exponent: E0 = k + 127 early, Eo = E0 + carry late ----
        kx = k + [k[8]]            # 10-bit sign extend
        const127 = [(127 >> j) & 1 for j in range(10)]
        E0, _ = add2(ar, kx, const127, 0, "ripple")
        E0 = (E0 + [0] * 10)[:10]
        # early flags on E0
        e0_neg = E0[9]
        lo8_zero = g.AND_n([b ^ 1 for b in E0[:8]])
        e0_eq0 = g.AND(lo8_zero, g.AND(E0[8] ^ 1, E0[9] ^ 1))
        ge255 = g.AND(E0[9] ^ 1, g.OR(E0[8], g.AND_n(E0[:8])))
        eq254 = g.AND_n([E0[9] ^ 1, E0[8] ^ 1, E0[7], E0[6], E0[5], E0[4],
                         E0[3], E0[2], E0[1], E0[0] ^ 1])
        Eo = self.inc(E0, carry)
        flush = g.OR(e0_neg, g.AND(e0_eq0, carry ^ 1))
        ovf = g.OR(ge255, g.AND(eq254, carry))
        normal = field + Eo[:8]          # 15 bits LSB first
        self.mark("pack")

        # ---- output muxes ----
        one15 = [(0x3f80 >> j) & 1 for j in range(15)]
        inf15 = [(0x7f80 >> j) & 1 for j in range(15)]
        nan15 = [(0x7fc0 >> j) & 1 for j in range(15)]
        # early special value and flag
        sp_early = g.OR_n([is255, low, high])
        # early special value: is255 -> (frac? nan : (s?0:inf)); low -> one; high -> (s?0:inf)
        sp = []
        for j in range(15):
            vhi = g.MUX(s, 0, inf15[j])
            v255 = g.MUX(is_nan, nan15[j], g.MUX(s, 0, inf15[j]))
            sp.append(g.MUX(is255, v255, g.MUX(low, one15[j], vhi)))
        # late: normal vs flush->0 vs ovf->inf, suppressed when sp_early
        use_n = g.AND_n([sp_early ^ 1, flush ^ 1, ovf ^ 1])
        use_i = g.AND_n([sp_early ^ 1, flush ^ 1, ovf])
        use_s = sp_early
        out = []
        for j in range(15):
            val = 0
            if inf15[j]:
                val = g.OR(g.AND(use_n, normal[j]), use_i)
            else:
                val = g.AND(use_n, normal[j])
            if j in [k for k in range(15) if True]:
                pass
            out.append(g.OR(val, g.AND(use_s, sp[j])))
        self.mark("mux")

        return out + [0], Pw

    def blocks(self):
        rows, prev = [], 0
        for name, nodes, lev in self.marks + [("total", len(self.g.nodes), max(self.g.level))]:
            rows.append((name, nodes - prev, nodes, lev))
            prev = nodes
        return rows


def check(bench, outs):
    sp = BENCH[bench]
    g_outs = outs
    return g_outs


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", default="ex200", choices=sorted(BENCH))
    ap.add_argument("--out", default="")
    ap.add_argument("--blocks", action="store_true")
    ap.add_argument("--tree", default=None)
    ap.add_argument("--adder", default=None)
    ap.add_argument("--tab-script", default=None)
    ap.add_argument("--q", type=int, default=0)
    ap.add_argument("--nvf", type=int, default=0)
    ap.add_argument("--no-check", action="store_true")
    a = ap.parse_args(argv)
    b = Build(a.bench, tree=a.tree, adder=a.adder, table_script=a.tab_script,
              Q=a.q or None, NVF=a.nvf or None)
    outs, Pw = b.build()
    if a.blocks:
        print(f"{a.bench}: Q={b.Q} NVF={b.NVF} Cf={b.Cf} Pw={Pw}")
        for name, dn, tn, lev in b.blocks():
            print(f"  {name:6s} +{dn:5d} = {tn:5d}  lev {lev}")
    g = b.g
    if not a.no_check:
        cols = g.simulate(outs)
        ref = BENCH[a.bench]["ref"].f
        bad = 0
        first = []
        for x in range(1 << 16):
            want = ref(x)
            got = 0
            for j in range(16):
                if (cols[j] >> x) & 1:
                    got |= 1 << j
            if got != want:
                bad += 1
                if len(first) < 5:
                    first.append((x, want, got))
        print(f"self-check {a.bench}: {bad} mismatches / 65536", 
              " ".join(f"x={x:#06x} ref={w:#06x} got={gg:#06x}" for x, w, gg in first))
    if a.out:
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        n, lev = g.write(str(out), outs)
        print(f"wrote {out}: {n} AND, lev {lev}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
