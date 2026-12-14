#!/usr/bin/env python3
"""Fixed-point model of a 16-bit exponential datapath: ex200 (bf16 exp), ex220 (fp16 exp),
ex222 (fp16 exp10), ex221 (fp16 exp2).

Every number in `Spec` is a hardware width and every operation is an integer operation, so the
model is a direct transcription of the netlist that `gen/fpexp_aig.py` grows.

    python3 gen/fpexp_proto.py                      # ex200, exhaustive check
    python3 gen/fpexp_proto.py --bench ex220        # fp16 exp
    python3 gen/fpexp_proto.py --bench ex222 --dist # fp16 exp10: tie-distance budget
    python3 gen/fpexp_proto.py --bench ex221 --sweep
    python3 gen/fpexp_proto.py --exact              # same decomposition in exact rationals

Object of the exercise: find the *narrowest* integer datapath that reproduces the reference on
all 65,536 inputs, then grow exactly that into an AIG.  The single number that sets every width
is the distance from the exact significand to a rounding tie (`--dist`).

Datapath (M = mantissa bits, E = exponent bits, bias, u = 2^M+frac)

    x -> s, e, frac;  p = e-bias;  u = frac + (2^M if e else 0)
    value = u * 2^(p-M)                       (so |x| in [2^p, 2^(p+1)))
    V   = u * logc        Q(NVF)              constant multiply: signed-digit rows, no AND cells
    Y   = V >> (M+NVF-QY-p)   Q(QY)           y = value*logc; k.f = Y/2^QY
    s=1 -> k = ~k, F = -F (mod 2^QY)          one adder + a mux per bit
    S   = T[i] + (SL[i]*lo >> QY) + (Q2[i]*lo[cq:]^2 >> qsh)    2^f in Q(QS)
    sig = round(S to M+1 significant bits)     optionally through a 24-bit (binary32) stage first
    word = ((k+bias+carry) << M) | mant,  0 when the exponent is <= 0, inf when it >= 2^E-1
"""
import argparse
import math
import sys
from decimal import Decimal, getcontext
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ref"))
import ex200, ex201, ex220, ex221, ex222  # noqa: E402

getcontext().prec = 140
_L2E = Decimal(1).exp().ln() / Decimal(2).ln()          # log2(e)
_L2_10 = Decimal(10).ln() / Decimal(2).ln()             # log2(10)
_LN2 = Decimal(2).ln()
_TWO = Decimal(2)


class Fmt:
    def __init__(self, e, m, bias, qnan, inf, one, flush):
        self.e, self.m, self.bias = e, m, bias
        self.qnan, self.inf, self.one = qnan, inf, one
        self.flush = flush          # 'pre': |x| biased exponent <= 0 ; 'post': after the carry


BF16 = Fmt(8, 7, 127, 0x7fc0, 0x7f80, 0x3f80, "pre")
FP16 = Fmt(5, 10, 15, 0x7e00, 0x7c00, 0x3c00, "post")

BENCH = {
    #        format  logc     e_lo e_hi  dbl(24-bit intermediate)  ref
    "ex200": (BF16, _L2E,    118, 133, False, ex200),
    "ex220": (FP16, _L2E,      3,  18, True,  ex220),
    "ex222": (FP16, _L2_10,    1,  17, False, ex222),
    "ex221": (FP16, Decimal(1), 3, 18, True,  ex221),
}

# --- datapath widths (ex200 defaults; per-bench sets in BENCHW) --------------
def _w(qy, nvf, qs, a, cq, cut, slbits, l2drop, comp=0):
    return dict(qy=qy, nvf=nvf, qs=qs, a=a, cq=cq, cut=cut, slbits=slbits, l2drop=l2drop, comp=comp)


WIDTHS = {
    "ex200": _w(25, 31, 26, 7, 8, 23, 21, 8),
    "ex220": _w(27, 32, 28, 7, 10, 26, 29, 10),
    "ex222": _w(30, 36, 31, 8, 12, 27, 30, 10),
    "ex221": _w(27, 20, 28, 7, 10, 27, 27, 8),
}
KQ2 = 12


def _sc(v, n):
    return int((v * (1 << n)).to_integral_value())


_LOG_CACHE = {}


def log_int(bench, nvf):
    key = (bench, nvf)
    if key not in _LOG_CACHE:
        _LOG_CACHE[key] = _sc(BENCH[bench][1], nvf)
    return _LOG_CACHE[key]


def tables(a, qs, slbits):
    n = 1 << a
    pw = [_TWO ** (Decimal(i) / n) for i in range(n)]
    T = [_sc(v, qs) for v in pw]
    SL = [_sc(v * _LN2, qs) for v in pw]
    if slbits:
        m = (1 << (qs + 2)) - (1 << (qs + 2 - slbits))
        SL = [v & m for v in SL]
    Q2 = [_sc(v * _LN2 * _LN2 / 2, KQ2) for v in pw]
    return T, SL, Q2


class Spec:
    """One datapath configuration for one bench; every field is a width or a truncation."""

    def __init__(self, bench="ex200", **kw):
        w = dict(WIDTHS[bench])
        w.update(kw)
        self.bench = bench
        self.fmt, self.logc = BENCH[bench][0], BENCH[bench][1]
        self.elo, self.ehi, self.dbl = BENCH[bench][2], BENCH[bench][3], BENCH[bench][4]
        self.qy, self.nvf, self.qs, self.a = w["qy"], w["nvf"], w["qs"], w["a"]
        self.cq, self.cut, self.comp, self.l2drop = w["cq"], w["cut"], w["comp"], w["l2drop"]
        self.nb = self.qy - self.a
        self.cq = min(self.cq, self.nb)
        self.T, self.SL, self.Q2 = tables(self.a, self.qs, w["slbits"])
        self.rne = self.fmt.e == 5      # fp16 references round half-to-even; bf16 never ties

    def y_shift(self, p):
        return self.fmt.m + self.nvf - self.qy - p


def rne(v, shift):
    """v/2**shift rounded to nearest, ties to even (what `struct.pack` and Python's round do)."""
    if shift <= 0:
        return v << -shift
    q, r = v >> shift, v & ((1 << shift) - 1)
    half = 1 << (shift - 1)
    if r > half or (r == half and (q & 1)):
        q += 1
    return q


def pp_keep(a, b, cut):
    """Value of the partial-product heap that keeps only columns >= cut (what the truncated
    multipliers in gen/fpexp_aig.py compute)."""
    if cut <= 0:
        return a * b
    keep, j = 0, 0
    while a:
        if a & 1:
            sh = cut - j
            keep += (b if sh <= 0 else (b & ~((1 << sh) - 1))) << j
        a >>= 1
        j += 1
    return keep


def model(x, sp=None):
    sp = sp or Spec()
    F, M, E = sp.fmt, sp.fmt.m, sp.fmt.e
    qy, a, qs = sp.qy, sp.a, sp.qs
    s = x >> (E + M)
    e = (x >> M) & ((1 << E) - 1)
    frac = x & ((1 << M) - 1)
    if e == (1 << E) - 1:
        return F.qnan if frac else (0 if s else F.inf)
    if e < sp.elo:
        return F.one
    if e > sp.ehi:
        return 0 if s else F.inf
    p = e - F.bias
    u = frac + ((1 << M) if e else 0)
    V = u * log_int(sp.bench, sp.nvf)
    sh = sp.y_shift(p)
    Y = (V >> sh) if sh >= 0 else (V << -sh)
    k = Y >> qy
    Fr = Y & ((1 << qy) - 1)
    if s:
        k, Fr = -k - 1, (-Fr) & ((1 << qy) - 1)
    fzero = s and Fr == 0          # y integer and negative: f = 1.0 exactly (field wraps)
    i = Fr >> sp.nb
    lo = Fr & ((1 << sp.nb) - 1)
    term = (pp_keep(sp.SL[i], lo, sp.cut) + sp.comp) >> qy
    cq = sp.cq
    loc = lo >> (sp.nb - cq) if cq < sp.nb else lo
    l2 = loc * loc
    if sp.l2drop:
        l2 &= ~((1 << sp.l2drop) - 1)
    qsh = 2 * qy + KQ2 - qs - 2 * (sp.nb - cq)
    quad = pp_keep(sp.Q2[i], l2, qsh) >> qsh
    S = sp.T[i] + term + quad
    # significand: round to M+1 bits, optionally through a 24-bit stage first
    if sp.dbl:
        sig = rne(rne(S, qs - 23), 23 - M)     # binary32 intermediate, then fp16
    elif sp.rne:
        sig = rne(S, qs - M)
    else:
        sig = (S + (1 << (qs - M - 1))) >> (qs - M)
    carry = (sig >> (M + 1)) | (1 if fzero else 0)
    mant = sig & ((1 << M) - 1) if not fzero else 0
    Eo = k + F.bias + carry
    if F.flush == "pre" and k + F.bias <= 0:
        return 0
    if Eo <= 0:
        return 0
    if Eo >= (1 << E) - 1:
        return F.inf
    return (Eo << M) + mant


def model_exact(x, bench="ex200"):
    """The same decomposition in exact rationals: any mismatch left is an algorithm problem,
    not a width problem."""
    from fractions import Fraction
    F = BENCH[bench][0]
    M, E = F.m, F.e
    s = x >> (E + M)
    e = (x >> M) & ((1 << E) - 1)
    frac = x & ((1 << M) - 1)
    if e == (1 << E) - 1:
        return F.qnan if frac else (0 if s else F.inf)
    if e < BENCH[bench][2]:
        return F.one
    if e > BENCH[bench][3]:
        return 0 if s else F.inf
    p = e - F.bias
    u = frac + ((1 << M) if e else 0)
    mag = Fraction(u, 1 << M) * Fraction(2) ** p          # |x|
    y = mag * Fraction(BENCH[bench][1])                   # |y|
    k = y.numerator // y.denominator
    f = y - k
    if s:
        k, f = -k - 1, 1 - f
    v = 2.0 ** float(f)                       # significand in [1,2); 53 bits is plenty here
    sc = v * (1 << M)
    n = int(sc)
    if sc - n > 0.5 or (sc - n == 0.5 and n % 2):
        n += 1
    carry, mant = n >> (M + 1), n & ((1 << M) - 1)
    if s and f == 0:                       # f = 1.0 exactly: the significand field wraps
        carry, mant = 1, 0
    Eo = k + F.bias + carry
    if F.flush == "pre" and k + F.bias <= 0:
        return 0
    if Eo <= 0:
        return 0
    if Eo >= (1 << E) - 1:
        return F.inf
    return (Eo << M) + mant


def run(sp=None, quiet=False):
    sp = sp or Spec()
    ref = BENCH[sp.bench][5].f
    bad = []
    for x in range(1 << 16):
        g, w = model(x, sp), ref(x)
        if g != w:
            bad.append((x, w, g))
    return bad


def dist(bench="ex200", top=10):
    F, logc, elo, ehi, _, ref = BENCH[bench]
    M, E = F.m, F.e
    rows = []
    for x in range(1 << 16):
        s = x >> (E + M)
        e = (x >> M) & ((1 << E) - 1)
        frac = x & ((1 << M) - 1)
        if not (elo <= e <= ehi):
            continue
        if ref.f(x) in (0, F.inf, F.qnan):
            continue                              # saturating output: no rounding decision
        p = e - F.bias
        mag = math.ldexp(frac + (1 << M), p - M)
        v = math.exp(-mag) if (s and bench in ("ex200", "ex220")) else mag
        if bench == "ex222":
            v = 10.0 ** (-mag if s else mag)
        elif bench == "ex221":
            v = 2.0 ** (-mag if s else mag)
        elif s:
            v = math.exp(-mag)
        m, pw = math.frexp(v)
        mN = m * (1 << (M + 1))
        d = abs(mN - math.floor(mN) - 0.5)
        rows.append((d, x, mN))
    rows.sort()
    print(f"{bench}: live {len(rows)}  min tie distance {rows[0][0]:.4e} (x=0x{rows[0][1]:04x})"
          f"  -> {math.log2(rows[0][0]) - (M + 1):.1f} bits of significand")
    for thr in (1e-7, 3e-7, 1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 3e-4):
        print(f"   < {thr:8.1e} : {sum(1 for r in rows if r[0] < thr):6d}")
    for r in rows[:top]:
        print(f"   x=0x{r[1]:04x} mN={r[2]:.10f} d={r[0]:.3e} ref=0x{ref.f(r[1]):04x}")
    return rows


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", default="ex200", choices=sorted(BENCH))
    ap.add_argument("--exact", action="store_true")
    ap.add_argument("--dist", action="store_true")
    ap.add_argument("--sweep", action="store_true")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--set", default="", help="width overrides, e.g. qy=27,cut=25")
    args = ap.parse_args(argv)
    kw = {}
    for kv in filter(None, args.set.split(",")):
        k, v = kv.split("=")
        kw[k] = int(v)
    if args.dist:
        dist(args.bench, args.top)
        return 0
    if args.exact:
        ref = BENCH[args.bench][5].f
        bad = [x for x in range(1 << 16) if model_exact(x, args.bench) != ref(x)]
        print(f"{args.bench} exact (rational) decomposition: {len(bad)} mismatches / 65536")
        for x in bad[:args.top]:
            print(f"  x=0x{x:04x} ref=0x{ref(x):04x} got=0x{model_exact(x, args.bench):04x}")
        return 1 if bad else 0
    if args.sweep:
        def show(label, **over):
            sp = Spec(args.bench, **over)
            bad = run(sp)
            print(f"  {label:34s} {len(bad):6d} mismatches")
            return sp, bad
        base = Spec(args.bench)
        print(f"sweep for {args.bench} (base: {WIDTHS[args.bench]}):")
        show("baseline")
        for qy in (base.qy - 3, base.qy - 2, base.qy - 1, base.qy, base.qy + 1):
            show(f"qy={qy}", qy=qy)
        for nvf in (base.nvf - 2, base.nvf - 1, base.nvf, base.nvf + 1):
            show(f"nvf={nvf}", nvf=nvf)
        for qs in (base.qs - 2, base.qs - 1, base.qs, base.qs + 1):
            show(f"qs={qs}", qs=qs)
        for a in (6, 7, 8):
            show(f"a={a}", a=a)
        for cq in (6, 8, 10, 12):
            show(f"cq={cq}", cq=cq)
        for cut in (base.cut - 2, base.cut - 1, base.cut, base.cut + 1, base.cut + 2):
            show(f"cut={cut}", cut=cut)
        for sl in (base.qs - 7, base.qs - 5, base.qs - 3):
            show(f"slbits={sl}", slbits=sl)
        for l2 in (0, 4, 8, 10, 12):
            show(f"l2drop={l2}", l2drop=l2)
        return 0
    sp = Spec(args.bench, **kw) if kw else Spec(args.bench)
    bad = run(sp)
    print(f"{args.bench} model qy={sp.qy} nvf={sp.nvf} qs={sp.qs} a={sp.a} cq={sp.cq} "
          f"cut={sp.cut} l2drop={sp.l2drop}: {len(bad)} mismatches out of 65536")
    for x, w, g in bad[:args.top]:
        print(f"  x=0x{x:04x} ref=0x{w:04x} got=0x{g:04x}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
