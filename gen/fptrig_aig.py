#!/usr/bin/env python3
"""Semantic AIG generator for ex206 -- bfloat16 sine in radians (bf16 in, bf16 out).

Grows the fixed-point datapath validated by `gen/fptrig_proto.py` (0/65536 mismatches against
`ref/ex206.py`) into a real AIG, and carries a **hardware-faithful integer model** of the same
datapath so widths can be swept quickly (`--sweep`) without rebuilding.

    python3 gen/fptrig_aig.py                      # build, self-check on all 65536 inputs, write
    python3 gen/fptrig_aig.py --variants all       # also write the small / shallow variants
    python3 gen/fptrig_aig.py --blocks             # per-block AND breakdown
    python3 gen/fptrig_aig.py --sweep              # width sensitivity scan
    python3 gen/fptrig_aig.py --bench ex206 --out seeds/fptrigira/ex206_datapath.aig

Datapath
--------
    x[15:0] -> s = x15 | e = x[14:7] | frac = x[6:0],   p = e-127,   m = (128+frac) * 2**(p-7)

    C[p]  = (2**(p-7) * 2/pi) mod 4       34 bits (2 integer + 32 fractional)  [ABC-derived table]
    Prod  = (128+frac) * C[p]             only columns 0..33 are needed
    Y     = Prod >> 6                     y = m*(2/pi) mod 4, 28 bits
    r     = Y[25] (round bit)             q = (Y[27:26] + r) mod 4      (quadrant)
    |f|   = r ? 2**26 - Y[25:0] : Y[25:0] f = y - n, |f| <= 2**25,  r = sign(f)
    t     = round(|f|**2 / 2**30)         Q22, t = |f|**2
    sin   = |f| * (A1 - t*(A3' - t*(A5 - t*(A7' - t*A9))))         (A' = |A|)
    cos   =       (B0 - t*(B2' - t*(B4 - t*(B6' - t*B8))))
    mag   = q[0] ? cos : sin,   flip = s ^ q[1] ^ (~q[0] & r)
    out   = rne8(mag) packed with flip, plus the e==0 / e==0xff / p<-5 muxes.

Two things make this smaller than the fixed-point model it comes from:

* the pi/2 multiply of the range reduction is folded into the polynomial coefficients (the
  polynomial is written in f, the *fraction of a quadrant*), so the datapath needs one 8x34
  multiply, one 26x26 squarer and eight Horner multiplies -- not a second full matrix multiply;
* every Horner stage drops the low partial-product columns that cannot reach its error budget
  (`m_*` in CFG, tuned by the greedy pass in `--tune`), and drops low bits of `t` on the inner
  stages.  Partial products below a stage's kept window carry only ~1 LSB, and the inner stages
  are attenuated by t <= 0.25 per level.

The polynomial coefficients alternate in sign, so *every* Horner stage is a subtract of a
non-negative product: the magnitudes stay positive, and only the last multiply carries `f`'s sign.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "ref"))
from aiglib import AIG, reference_columns          # noqa: E402
from intarith import Arith, BitHeap                 # noqa: E402
from fptrig_proto import two_over_pi_mod4           # noqa: E402

TINY_P = -5

# in/out format of the benchmark.  SIG = significand bits, EB = exponent field bits.
FMT = {
    "ex206": dict(SB=15, ELO=7, EHI=14, UMSB=128, ULOG=7, BIAS=127, SIG=8, EB=8, NAN=0x7fc0),
    "ex226": dict(SB=15, ELO=10, EHI=14, UMSB=1024, ULOG=10, BIAS=15, SIG=11, EB=5, NAN=0x7e00),
}


def cval(p, gc, ulog):
    """C_p = (2**(p-ulog) * 2/pi) mod 4 with gc fractional bits (floor).

    ulog = log2 of the multiplier's MSB (7 for bf16's u = 128+frac, 10 for fp16's 1024+frac):
    the (-ulog) is what makes the mod-4 reduction legal, because u is then an integer.
    """
    from fptrig_proto import PREC, TWO_OVER_PI
    shift = p - ulog - PREC + gc
    y = TWO_OVER_PI << shift if shift >= 0 else TWO_OVER_PI >> (-shift)
    return y % (4 << gc)

# ---------------------------------------------------------------------------
# tuned configuration (see gen/fptrig.md for how these were chosen)
# ---------------------------------------------------------------------------
CFG16 = dict(
    bench="ex226",
    gc=39,          # ROM constant fractional bits (C has gc+2 = 41 bits)
    K=27,           # |f| <= 2**(K-1)
    sq=31,          # t = round(|f|^2 / 2**sq);  T = 2K-sq = 23
    Q=27,           # polynomial scale
    tiny=-6,
    rom="deep", romw=None,
    sqkeep=26, sqalo=0,
    s_h3=16, s_h2=18, s_h1=20, s_g3=16, s_g2=16, s_g1=20,
    m_h3=(0, 0), m_h2=(13, 0), m_h1=(7, 1), m_h0=(2, 0), m_sin=(0, 2),
    m_g3=(0, 1), m_g2=(12, 2), m_g1=(7, 2), m_g0=(1, 0),
    tree="tdm", adder="sklansky",
)

CFG = dict(
    bench="ex206",
    gc=32,          # ROM constant fractional bits (C has gc+2 bits)
    K=26,           # |f| <= 2**(K-1); y keeps K fractional bits
    sq=30,          # t = round(|f|^2 / 2**sq);   (2K-sq) fractional bits
    Q=23,           # polynomial scale (outer accumulators)
    s_h3=12, s_h2=15, s_h1=18,      # inner Horner accumulators can sit at coarser scales
    s_g3=14, s_g2=16, s_g1=20,
    rom="deep",     # ABC script tag for C[p] (key of fpunary_abc.SCRIPTS)
    romw=None,      # ROM output bits (None -> gc+2)
    sqkeep=27, sqalo=0,
    #                (alo = low operand bits of t dropped, drop = low product columns dropped)
    #                <- `--tune` output; drop+2 everywhere leaves 4 inputs wrong (see fptrig.md)
    m_h3=(0, 0), m_h2=(10, 0), m_h1=(9, 0), m_h0=(3, 1), m_sin=(1, 3),
    m_g3=(0, 0), m_g2=(10, 0), m_g1=(5, 0), m_g0=(1, 5),
    tree="dadda", adder="sklansky",
    tiny=-5,
)

# (name, tree, adder) variants: same function, different compression / final adder
VARIANTS = [
    ("balanced", "dadda", "sklansky"),
    ("small", "array", "ripple"),
    ("shallow", "tdm", "arrc0"),
    ("tdm", "tdm", "sklansky"),
]


def coef(v, q):
    return int(round(v * (1 << q)))


def sin_coefs(q):
    h = math.pi / 2
    return [coef(h, q), coef(-h ** 3 / 6, q), coef(h ** 5 / 120, q), coef(-h ** 7 / 5040, q),
            coef(h ** 9 / 362880, q)]


def cos_coefs(q):
    h = math.pi / 2
    return [coef(1.0, q), coef(-h * h / 2, q), coef(h ** 4 / 24, q), coef(-h ** 6 / 720, q),
            coef(h ** 8 / 40320, q)]


# ---------------------------------------------------------------------------
# fixed-point multiply helpers
# ---------------------------------------------------------------------------
def _prod(g, ar, cfg, cin, cscl, a, ascl, b, bscl, so, ow, par, neg, bconst=None):
    """(cin*2**-cscl  +/-  a*b) at scale `so`, `ow` output bits.

    par = (alo, drop[, comp]).  The product occupies columns 0,1,2,...; column
    k0 = ascl+bscl-so becomes output bit 0.  The heap's column 0 is product column `drop`, so
    `drop` low columns are thrown away (their carry with them); `comp` re-injects a constant.
    The single round-to-nearest cell sits at product column k0-1 when it is still above the heap
    floor.  With drop=0 and comp=0 the stage is exact + correctly rounded.
    """
    alo, d = par[0], par[1]
    comp = par[2] if len(par) > 2 else 0
    k0 = ascl + bscl - so
    col0 = max(0, k0 - d)                 # lowest product column kept: lose <= 2**-d LSB
    W = k0 + ow + 1 - col0
    bh = BitHeap(ar, W)
    rc = k0 - 1 - col0
    sh = k0 + so - cscl - col0
    bh.add_const(((cin << sh) if sh >= 0 else (cin >> -sh)) + comp
                 + ((1 << rc) if rc >= 0 else 0))
    if bconst is None:
        nb = len(b)
        for i in range(alo, len(a)):
            ai = a[i]
            if ai == 0:
                continue
            jlo, jhi = max(0, col0 - i), min(nb, col0 + W - i)
            for j in range(jlo, jhi):
                bh.add(g.AND(ai, b[j]), i + j - col0, neg=neg)
    else:
        nb = bconst.bit_length()
        for i in range(alo, len(a)):
            ai = a[i]
            if ai == 0:
                continue
            for j in range(nb):
                if (bconst >> j) & 1:
                    col = i + j - col0
                    if 0 <= col < W:
                        bh.add(ai, col, neg=neg)
    bh.compress(cfg["tree"])
    bits = bh.finish(cfg["adder"])
    base = k0 - col0
    return bits[base:base + ow]


def addmul(g, ar, cfg, cin, cscl, a, ascl, b, bscl, so, ow, par):
    return _prod(g, ar, cfg, cin, cscl, a, ascl, b, bscl, so, ow, par, False,
                 b if isinstance(b, int) else None)


def submul(g, ar, cfg, cin, cscl, a, ascl, b, bscl, so, ow, par):
    """cin - a*b (the caller guarantees a non-negative result)."""
    return _prod(g, ar, cfg, cin, cscl, a, ascl, b, bscl, so, ow, par, True,
                 b if isinstance(b, int) else None)


# ---------------------------------------------------------------------------
# hardware-faithful model (mirrors _prod bit for bit; checked against the AIG)
# ---------------------------------------------------------------------------
def _lowsum(a, b, drop):
    """Sum of the partial products of a*b that sit in product columns < drop."""
    lo, i = 0, 0
    while a:
        if a & 1 and drop - i > 0:
            lo += (1 << i) * (b & ((1 << (drop - i)) - 1))
        a >>= 1
        i += 1
    return lo


def _use_booth(cfg, na, nb, alo, drop, k0, ow):
    """Static decision: is a Booth row set cheaper than the plain pp array for this stage?"""
    W = k0 + ow + 1 - drop
    plain = sum(1 for i in range(alo, na) for j in range(nb) if 0 <= i + j - drop < W)
    return bool(cfg.get("booth")) and plain >= cfg.get("booth_min", 150)


def _use_booth_old(cfg, a, b, alo, drop, k0, ow):
    nb = len(b)
    plain = sum(1 for i in range(alo, len(a)) for j in range(nb)
                if a[i] != 0 and 0 <= i + j - drop < k0 + ow + 1 - drop)
    return bool(cfg.get("booth")) and plain >= cfg.get("booth_min", 150)


def _mp(cin, a, b, ascl, bscl, so, par, neg=False, cfg=None, na=None, nb=None, ow=None):
    alo, d = par[0], par[1]
    comp = par[2] if len(par) > 2 else 0
    k0 = ascl + bscl - so
    drop = max(0, k0 - d)                          # lowest product column kept
    a = a - (a & ((1 << alo) - 1)) if alo else a
    p = a * b
    kept = p - _lowsum(a, b, drop)
    ceff = cin if drop <= k0 else (cin >> (drop - k0))
    rc = (1 << (k0 - 1)) if k0 - 1 - drop >= 0 else 0
    s = (ceff << k0) + (-kept if neg else kept) + (comp << drop) + rc
    return s >> k0


def _msq(cfg, f):
    K, sq = cfg["K"], cfg["sq"]
    drop, alo = cfg["sqkeep"], cfg["sqalo"]
    f = f - (f & ((1 << alo) - 1)) if alo else f
    p = f * f
    lo = 0
    for i in range(K):
        if (f >> i) & 1:
            for j in range(i, K):
                if (f >> j) & 1:
                    c = 2 * i if i == j else i + j + 1
                    if c < drop:
                        lo += 1 << c
    rc = (1 << (sq - 1)) if sq - 1 - drop >= 0 else 0
    return (p - lo + rc) >> sq


def model(x, cfg=CFG):
    """Integer model of the whole datapath.  Returns the benchmark's output word."""
    gc, K, Q = cfg["gc"], cfg["K"], cfg["Q"]
    fm = FMT[cfg["bench"]]
    SIG, BIAS, ELO, EB, SB, UMSB = fm["SIG"], fm["BIAS"], fm["ELO"], fm["EB"], fm["SB"], fm["UMSB"]
    T = 2 * K - cfg["sq"]
    nterm = cfg.get("nterm", 5)
    A, B = sin_coefs(Q)[:nterm], cos_coefs(Q)[:nterm]
    sign = x & (1 << SB)
    e = (x >> ELO) & ((1 << EB) - 1)
    frac = x & ((1 << ELO) - 1)
    if e == (1 << EB) - 1:
        return fm["NAN"]
    if e == 0:
        return sign
    p = e - BIAS
    if p < cfg["tiny"]:
        return x
    Y = (((UMSB + frac) * cval(p, gc, fm["ULOG"])) >> (gc - K)) & ((1 << (K + 2)) - 1)
    r = (Y >> (K - 1)) & 1
    q0 = ((Y >> K) & 1) ^ r
    q1 = ((Y >> (K + 1)) & 1) ^ (((Y >> K) & 1) & r)
    f = abs(Y - (((((Y >> (K - 1)) + 1) >> 1) << K)))
    t = _msq(cfg, f)
    S = [cfg["s_h3"], cfg["s_h2"], cfg["s_h1"], Q]
    G = [cfg["s_g3"], cfg["s_g2"], cfg["s_g1"], Q]
    if len(A) < 5 or len(B) < 5:                     # term-count scan: keep the safest scales
        S, G = [Q] * 4, [Q] * 4

    def chain(C, SC, nxt):
        """Horner over C, stage j (= len(C)-2-i) producing the accumulator at scale SC[j]."""
        h = C[-1]                                   # innermost coefficient, scale Q
        for i in range(len(C) - 2, -1, -1):
            j = len(C) - 2 - i
            so = SC[j]
            cin = coef(abs(C[i]) / (1 << Q), so)
            bscl = SC[j - 1] if j > 0 else Q
            nb = SC[j - 1] + 2 if j > 0 else Q + 1
            h = _mp(cin, t, h, T, bscl, so, cfg.get("m_%s%d" % (nxt, i), (0, 0)),
                    True, cfg, T, nb, so + 2)
        return h
    sv = _mp(0, f, chain(A, S, "h"), K, Q, Q, cfg["m_sin"], False, cfg, K, Q + 2, Q + 2)
    cv = chain(B, G, "g")
    mag = cv if q0 else sv
    flip = (sign ^ ((q1 << SB) if q1 else 0) ^ ((r << SB) if not q0 else 0))
    if mag <= 0:
        return flip
    # round to SIG significant bits (nearest, ties to even)
    k = mag.bit_length()
    sh = k - SIG
    carry = 0
    if sh <= 0:
        n = mag << (-sh)
    else:
        n = mag >> sh
        rest = mag - (n << sh)
        half = 1 << (sh - 1)
        if rest > half or (rest == half and (n & 1)):
            n += 1
        if n == (1 << SIG):
            n >>= 1
            sh += 1
    biased = sh + SIG - 1 + BIAS - Q
    if biased <= 0 or biased >= (1 << EB) - 1:
        return flip
    return flip | (biased << ELO) + (n - UMSB)


def ref_module(cfg=CFG):
    import importlib
    return importlib.import_module(cfg["bench"]).f


def model_mismatches(cfg=CFG):
    ref_f = ref_module(cfg)
    return [x for x in range(1 << 16) if model(x, cfg) != ref_f(x)]


# ---------------------------------------------------------------------------
# blocks
# ---------------------------------------------------------------------------
def build_rom(g, cfg, ebits):
    """C[p]: gc+2 single-output tables of the 8 exponent bits, synthesized by ABC."""
    import fpunary_abc as fa
    fa.TMP = ROOT / "seeds/fptrigira/tmp"
    fa.CACHE = fa.TMP / "cache"
    fa.TMP.mkdir(parents=True, exist_ok=True)
    fa.CACHE.mkdir(parents=True, exist_ok=True)
    gc = cfg["gc"]
    fm = FMT[cfg["bench"]]
    ulog, bias, tiny = fm["ULOG"], fm["BIAS"], cfg["tiny"]
    nb = cfg["romw"] or (gc + 2)
    cols = []
    for b in range(nb):
        c = 0
        for e in range(1, (1 << len(ebits)) - 1):
            p = e - bias
            if p < tiny:
                continue                                   # don't care: identity path
            if (cval(p, gc, ulog) >> b) & 1:
                c |= 1 << e
        cols.append(c)
    return fa.table(g, cols, len(ebits), ebits, cfg["rom"])


def build_mult1(g, ar, cfg, C, u):
    """Prod[0..gc+1] = (u*C) mod 2**(gc+2)."""
    nb = len(C)
    bh = BitHeap(ar, nb)
    for i in range(len(u)):
        for j in range(nb):
            if i + j < nb:
                bh.add(C[j] if i == len(u) - 1 else g.AND(u[i], C[j]), i + j)
    bh.compress(cfg["tree"])
    return bh.finish(cfg["adder"])


def build_absf(g, ar, cfg, Y):
    """|f| = r ? 2**K - Y[K-1:0] : Y[K-1:0]  (two's complement conditional negate)."""
    K = cfg["K"]
    r = Y[K - 1]
    bh = BitHeap(ar, K + 1)
    for i in range(K):
        bh.add(g.XOR(Y[i], r), i)
    bh.add(r, 0)
    bh.compress(cfg["tree"])
    return bh.finish(cfg["adder"])[:K]


def build_quadrant(g, Y, cfg):
    K = cfg["K"]
    r = Y[K - 1]
    c = g.AND(Y[K], r)
    return [g.XOR(Y[K], r), g.XOR(Y[K + 1], c)]


def build_square(g, ar, cfg, f):
    """t = round(|f|**2 / 2**sq), folded squarer."""
    K, sq = cfg["K"], cfg["sq"]
    T = 2 * K - sq
    drop, comp = cfg["sqkeep"], 0
    col0 = drop
    W = 2 * K - col0 + 1
    bh = BitHeap(ar, W)
    rc = sq - 1 - col0
    bh.add_const(comp + ((1 << rc) if rc >= 0 else 0))
    for i in range(K):
        for j in range(i, K):
            col = (2 * i if i == j else i + j + 1) - col0
            if col >= 0:
                bh.add(f[i] if i == j else g.AND(f[i], f[j]), col)
    bh.compress(cfg["tree"])
    bits = bh.finish(cfg["adder"])
    base = sq - drop
    return bits[base:base + T]


def build_poly(g, ar, cfg, t, f, tr=None):
    """(sin, cos) magnitudes, scale Q."""
    tr = tr if tr is not None else {}
    Q, T, K = cfg["Q"], 2 * cfg["K"] - cfg["sq"], cfg["K"]
    A, B = sin_coefs(Q), cos_coefs(Q)
    S = [cfg["s_h3"], cfg["s_h2"], cfg["s_h1"], Q]          # accumulator scales, inner -> outer
    G = [cfg["s_g3"], cfg["s_g2"], cfg["s_g1"], Q]
    h3 = submul(g, ar, cfg, coef(abs(A[3]) / (1 << Q), S[0]), S[0], t, T, A[4], Q,
                S[0], S[0] + 2, cfg["m_h3"])
    h2 = submul(g, ar, cfg, coef(A[2] / (1 << Q), S[1]), S[1], t, T, h3, S[0],
                S[1], S[1] + 2, cfg["m_h2"])
    h1 = submul(g, ar, cfg, coef(abs(A[1]) / (1 << Q), S[2]), S[2], t, T, h2, S[1],
                S[2], S[2] + 2, cfg["m_h1"])
    h0 = submul(g, ar, cfg, A[0], Q, t, T, h1, S[2], Q, Q + 2, cfg["m_h0"])
    s = addmul(g, ar, cfg, 0, Q, f, K, h0, Q, Q, Q + 2, cfg["m_sin"])
    g3 = submul(g, ar, cfg, coef(abs(B[3]) / (1 << Q), G[0]), G[0], t, T, B[4], Q,
                G[0], G[0] + 2, cfg["m_g3"])
    g2 = submul(g, ar, cfg, coef(B[2] / (1 << Q), G[1]), G[1], t, T, g3, G[0],
                G[1], G[1] + 2, cfg["m_g2"])
    g1 = submul(g, ar, cfg, coef(abs(B[1]) / (1 << Q), G[2]), G[2], t, T, g2, G[1],
                G[2], G[2] + 2, cfg["m_g1"])
    c = submul(g, ar, cfg, B[0], Q, t, T, g1, G[2], Q, Q + 2, cfg["m_g0"])
    tr.update(h3=h3, h2=h2, h1=h1, h0=h0, g3=g3, g2=g2, g1=g1, g0=c)
    return s, c


def _mux_tree(g, leaves, sels):
    lv = list(leaves)
    for s in sels:
        lv = [g.MUX(s, lv[i + 1], lv[i]) for i in range(0, len(lv), 2)]
    return lv[0]


def build_round(g, ar, cfg, mag, flip):
    """Round mag/2**Q to 8 significant bits (nearest, ties to even) and pack with flip."""
    Q = cfg["Q"]
    fm = FMT[cfg["bench"]]
    SIG, EB, BIAS, MB = fm["SIG"], fm["EB"], fm["BIAS"], fm["SIG"] - 1
    n = len(mag)
    # suff[i] = OR(mag[i:]) as a log-depth doubling scan over the reversed vector
    p = list(reversed(mag))
    step = 1
    while step < n:
        p = [g.OR(p[i], p[i - step]) if i >= step else p[i] for i in range(n)]
        step *= 2
    suff = list(reversed(p)) + [0]

    def geq(t):
        return 0 if t < 1 else (suff[t - 1] if t <= n else 0)

    b4 = geq(16)                                      # k = bit_length(mag), binary search
    b3 = _mux_tree(g, [geq(8), geq(24)], [b4])
    b2 = _mux_tree(g, [geq(4 + 8 * i) for i in range(4)], [b3, b4])
    b1 = _mux_tree(g, [geq(2 + 4 * i) for i in range(8)], [b2, b3, b4])
    b0 = _mux_tree(g, [geq(1 + 2 * i) for i in range(16)], [b1, b2, b3, b4])
    k = [b0, b1, b2, b3, b4]
    # shift = k - SIG; shift-1 = k-(SIG+1).  For bf16 shift>=3, for fp16 shift>=3 too
    # (shift<=2 means the value is an fp16 subnormal, which is flushed).
    sh1 = _sub_const(g, ar, cfg, k, SIG + 1, 6)
    nlev = 5 if SIG > 8 else 4
    cur = list(mag) + [0] * 18
    stick = 0
    for j in range(nlev):
        s = sh1[j]
        step = 1 << j
        low = g.OR_n(cur[:step]) if step else 0
        stick = g.OR(stick, g.AND(s, low))
        cur = [g.MUX(s, cur[i + step], cur[i]) if i + step < len(cur) else cur[i]
               for i in range(len(cur))]
    rnd, sig = cur[0], cur[1:1 + SIG]
    up = g.AND(rnd, g.OR(stick, sig[0]))
    bh = BitHeap(ar, SIG + 2)
    for i, lit in enumerate(sig):
        bh.add(lit, i)
    bh.add(up, 0)
    bh.compress(cfg["tree"])
    sm = bh.finish(cfg["adder"])[:SIG + 1]
    carry, mant = sm[SIG], sm[:MB]
    # biased exponent = (k-SIG) + (SIG-1) + BIAS - Q + carry = k + BIAS - Q - 1 + carry
    bh2 = BitHeap(ar, EB + 1)
    for i in range(EB + 1):
        bh2.add(k[i] if i < 5 else 0, i)
    bh2.add(carry, 0)
    bh2.add_const(BIAS - Q - 1)
    bh2.compress(cfg["tree"])
    bexp = bh2.finish(cfg["adder"])[:EB]
    # flush to (signed) zero when the biased exponent is <= 0:  biased = k + carry - (Q+1-BIAS)
    thresh = Q + 2 - BIAS
    if thresh > 0:
        bh3 = BitHeap(ar, 7)
        for i in range(6):
            bh3.add(k[i] if i < 5 else 0, i)
        bh3.add(carry, 0)
        bh3.add_const((1 << 6) - thresh)
        bh3.compress(cfg["tree"])
        flush = bh3.finish(cfg["adder"])[6] ^ 1
    else:
        flush = 0
    return mant + bexp + [flip], flush


def _sub_const(g, ar, cfg, k, c, w):
    bh = BitHeap(ar, w)
    for i in range(w):
        bh.add(k[i] if i < len(k) else 0, i)
    bh.add_const(-c)
    bh.compress(cfg["tree"])
    return bh.finish(cfg["adder"])[:w]


def _lt_const(g, ar, cfg, bits, c, w):
    """[bits < c] for w-bit unsigned bits."""
    bh = BitHeap(ar, w + 1)
    for i, b in enumerate(bits):
        bh.add(b, i)
    bh.add_const((1 << w) - c)
    bh.compress(cfg["tree"])
    return bh.finish(cfg["adder"])[w] ^ 1


def build(cfg=CFG, tr=None):
    tr = tr if tr is not None else {}
    g = AIG(16)
    ar = Arith(g)
    x = g.inputs
    fm = FMT[cfg["bench"]]
    sign = x[fm["SB"]]
    ebits = x[fm["ELO"]:fm["EHI"] + 1]
    frac = x[0:fm["ELO"]]
    C = build_rom(g, cfg, ebits)
    Prod = build_mult1(g, ar, cfg, C, frac + [1])
    gc, K = cfg["gc"], cfg["K"]
    gs = gc - K
    Y = Prod[gs:gs + K + 2]
    q = build_quadrant(g, Y, cfg)
    f = build_absf(g, ar, cfg, Y)
    t = build_square(g, ar, cfg, f)
    s, c = build_poly(g, ar, cfg, t, f, tr)
    tr.update(C=C, Prod=Prod, Y=Y, q=q, f=f, t=t, s=s, c=c)
    mag = [g.MUX(q[0], c[i], s[i]) for i in range(min(len(s), len(c)))]
    r = Y[K - 1]
    flip = g.XOR(g.XOR(sign, q[1]), g.AND(q[0] ^ 1, r))
    tr.update(mag=mag, flip=flip)
    word, flush = build_round(g, ar, cfg, mag, flip)
    if flush:
        word = [g.MUX(flush, flip if i == fm["SB"] else 0, word[i]) for i in range(16)]
    tr.update(word=word)
    # special cases: e==0 -> sign ; 1<=e<=121 (p<-5) -> x ; e==255 -> 0x7fc0
    eb = len(ebits)
    lt = _lt_const(g, ar, cfg, ebits, fm["BIAS"] + cfg["tiny"], eb)   # p < tiny -> x
    e0 = g.AND_n([b ^ 1 for b in ebits])
    eall = g.AND_n(ebits)
    nan = fm["NAN"]
    outs = []
    for i in range(16):
        v = word[i] if i < len(word) else 0
        v = g.MUX(eall, (nan >> i) & 1, v)
        v = g.MUX(lt, x[i], v)
        v = g.MUX(e0, sign if i == fm["SB"] else 0, v)
        outs.append(v)
    return g, outs


# ---------------------------------------------------------------------------
# checks, stats, sweep
# ---------------------------------------------------------------------------
_REF = None


_REF = {}


def ref_cols(cfg=CFG):
    if cfg["bench"] not in _REF:
        _REF[cfg["bench"]] = reference_columns(ref_module(cfg), 16, 16)
    return _REF[cfg["bench"]]


def aig_mismatches(g, outs, cfg=CFG):
    ref = ref_cols(cfg)
    got = g.simulate(outs)
    bad, diff = [], 0
    for x in range(1 << 16):
        a = 0
        for j in range(16):
            a |= ((got[j] >> x) & 1) << j
        b = 0
        for j in range(16):
            b |= ((ref[j] >> x) & 1) << j
        if a != b:
            diff += 1
            if len(bad) < 6:
                bad.append((x, b, a))
    return diff, bad


def abc_stats(path):
    r = subprocess.run(["abc", "-q", f'read_aiger "{path}"; print_stats'],
                       capture_output=True, text=True)
    out = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout + r.stderr)
    m = re.search(r"and\s*=\s*(\d+).*?lev\s*=\s*(\d+)", out, re.S)
    return (int(m[1]), int(m[2])) if m else None


def blocks(cfg=CFG):
    """Per-block AND counts."""
    rec, prev = {}, [0]

    def wrap(fname, label):
        f = globals()[fname]

        def w(*a, **k):
            if a and isinstance(a[0], AIG):
                rec.setdefault("_start", len(a[0].nodes))
            r = f(*a, **k)
            if a and isinstance(a[0], AIG):
                rec[label] = len(a[0].nodes)
            return r
        globals()[fname] = w

    for fname, label in (("build_rom", "ROM"), ("build_mult1", "mult1"),
                         ("build_absf", "|f|"), ("build_square", "square"),
                         ("build_poly", "poly"), ("build_round", "round")):
        wrap(fname, label)
    g, outs = build(cfg)
    tot = len(g.nodes)
    print(f"{'block':8s} {'AND':>7s}")
    for label in ("ROM", "mult1", "|f|", "square", "poly", "round"):
        if label in rec:
            print(f"{label:8s} {rec[label] - prev[0]:7d}")
            prev[0] = rec[label]
    print(f"{'muxes':8s} {tot - prev[0]:7d}")
    print(f"{'total':8s} {tot:7d}")


# --- area proxy and the greedy drop/alo search that produced CFG -------------
def _stages(cfg):
    """(name, cin, const-or-None, operand bits, out bits) for the eight Horner multiplies."""
    Q, K, T = cfg["Q"], cfg["K"], 2 * cfg["K"] - cfg["sq"]
    A, B = sin_coefs(Q), cos_coefs(Q)
    return [("h3", abs(A[3]), A[4], T, Q + 1), ("h2", abs(A[2]), None, T, Q + 1),
            ("h1", abs(A[1]), None, T, Q + 1), ("h0", abs(A[0]), None, T, Q + 2),
            ("sin", 0, None, K, Q + 2),
            ("g3", abs(B[3]), B[4], T, Q + 1), ("g2", abs(B[2]), None, T, Q + 1),
            ("g1", abs(B[1]), None, T, Q + 1), ("g0", abs(B[0]), None, T, Q + 2)], A, B


def so_scale(nm, cfg):
    return {"h0": cfg["Q"], "h1": cfg["s_h1"], "h2": cfg["s_h2"], "h3": cfg["s_h3"],
            "g0": cfg["Q"], "g1": cfg["s_g1"], "g2": cfg["s_g2"], "g3": cfg["s_g3"],
            "sin": cfg["Q"]}[nm]


def ppcount(cfg=CFG):
    """Partial-product cell count -- the dominant area term (ANDs ~= 1 pp + 7 per removed cell)."""
    Q, K = cfg["Q"], cfg["K"]
    T = 2 * K - cfg["sq"]
    st, A, B = _stages(cfg)
    n = 0
    d = cfg["sqkeep"]
    for i in range(K):
        for j in range(i, K):
            if (2 * i if i == j else i + j + 1) - d >= 0:
                n += 1
    for nm, cin, bc, abits, ow in st:
        alo, d = cfg["m_" + nm][0], cfg["m_" + nm][1]
        ascl = K if nm == "sin" else T
        k0 = ascl + Q - so_scale(nm, cfg)
        drop = max(0, k0 - d)
        W = k0 + ow + 1 - drop
        bbits = bc.bit_length() if bc is not None else ow
        for i in range(alo, abits):
            for j in range(bbits):
                if bc is not None and not (bc >> j) & 1:
                    continue
                if 0 <= i + j - drop < W:
                    n += 1
    return n


def tune(cfg=CFG, rounds=6, verbose=True):
    """Greedy coordinate descent on (alo, drop) per stage, minimising ppcount."""
    best, cur = dict(cfg), ppcount(cfg)
    assert not model_mismatches(best), "start from a clean configuration"
    T = 2 * cfg["K"] - cfg["sq"]
    k0 = {nm: (cfg["K"] if nm == "sin" else T) for nm, *_ in _stages(cfg)[0]}
    for r in range(rounds):
        moved = False
        for nm in k0:
            for alo in range(0, 11):
                for drop in range(0, k0[nm] + 1):
                    c = dict(best, **{"m_" + nm: (alo, drop)})
                    a = ppcount(c)
                    if a >= cur or model_mismatches(c):
                        continue
                    best, cur, moved = c, a, True
        for sqkeep in range(0, cfg["sq"] + 1):
            c = dict(best, sqkeep=sqkeep)
            a = ppcount(c)
            if a < cur and not model_mismatches(c):
                best, cur, moved = c, a, True
        if verbose:
            print(f"round {r}: pp {cur}")
        if not moved:
            break
    if verbose:
        print(json.dumps({k: v for k, v in best.items() if k.startswith(("m_", "sq"))}))
    return best


def sweep(cfg=CFG):
    """Width sensitivity scan: how far each width can be reduced before a mismatch appears."""
    from ex206 import f as ref_f
    base = dict(cfg)
    print("baseline", len(model_mismatches(base)), "/65536", json.dumps(
        {k: base[k] for k in ("gc", "K", "sq", "Q")}))

    def scan(key, vals, label):
        print(f"\n{label}")
        for v in vals:
            c = dict(base)
            c[key] = v
            bad = model_mismatches(c)
            show = ", ".join(f"0x{x:04x}" for x in bad[:3])
            print(f"  {key:3s}={v:3d}  mismatches {len(bad):5d}  {show}")

    scan("gc", (28, 30, 31, 32, 34, 36), "reduction constant fractional bits (ROM width = gc+2)")
    scan("K", (22, 23, 24, 25, 26), "kept fraction bits of y (|f| width)")
    scan("Q", (20, 21, 22, 23, 24), "polynomial scale")
    scan("sq", (28, 29, 30, 32, 34), "squarer truncation scale (t = |f|^2/2^sq)")
    print("\npoly order (terms in s(t)/c(t), 5 = Taylor series used above)")
    for nterm in (3, 4, 5):
        c = dict(base, nterm=nterm)
        bad = model_mismatches(c)
        print(f"  {nterm} terms  mismatches {len(bad):5d}  "
              + ", ".join(f"0x{x:04x}" for x in bad[:3]))

    print("\ninner accumulator scales (Q; the outer stage stays at Q)")
    for key in ("s_h3", "s_h2", "s_h1", "s_g3", "s_g2", "s_g1"):
        toks = []
        for v in range(8, 24, 2):
            c = dict(base)
            c[key] = v
            toks.append(f"{v}:{len(model_mismatches(c))}")
        print(f"  {key:5s} " + "  ".join(toks))

    print("\npartial-product columns dropped per stage (drop=0 is exact)")
    names = ("h3", "h2", "h1", "h0", "sin", "g3", "g2", "g1", "g0")
    for shift in (2, 4, 6, 8):
        c = dict(base)
        for n in names:
            c["m_" + n] = (c["m_" + n][0], min(c["m_" + n][1],
                                               (cfg["K"] if n == "sin" else 2 * cfg["K"] - cfg["sq"])) + shift)
        bad = model_mismatches(c)
        print(f"  drop+{shift}  mismatches {len(bad):5d}  "
              + ", ".join(f"0x{x:04x}" for x in bad[:3]))


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--bench", default="ex206", choices=("ex206", "ex226"))
    p.add_argument("--out", default=None)
    p.add_argument("--variants", default="", help="'all' or a comma list of " +
                   ",".join(v[0] for v in VARIANTS))
    p.add_argument("--blocks", action="store_true")
    p.add_argument("--sweep", action="store_true")
    p.add_argument("--tune", action="store_true", help="greedy drop/alo search on the model")
    p.add_argument("--no-verify", action="store_true")
    a = p.parse_args()
    cfg = CFG if a.bench == "ex206" else CFG16
    os.nice(10) if os.nice(0) < 10 else None
    if a.sweep:
        sweep(cfg)
        return 0
    if a.tune:
        tune()
        return 0
    if a.blocks:
        blocks(cfg)
        return 0
    g, outs = build(cfg)
    d, bad = aig_mismatches(g, outs, cfg)
    print(f"mismatches {d}/65536 " + " ".join(f"0x{x:04x}:{w:04x}!={o:04x}"
                                              for x, w, o in bad))
    if d:
        return 1
    n = model_mismatches(cfg)
    print(f"model      {len(n)}/65536")
    if n:
        return 1
    if a.out is None:
        a.out = str(ROOT / "seeds/fptrigira" / (a.bench + "_datapath.aig"))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    ands, lev = g.write(a.out, outs)
    print(f"wrote {a.out}  and={ands} lev={lev}  (aig nodes {len(g.nodes)})")
    print(f"abc        {abc_stats(a.out)}")
    names = [v[0] for v in VARIANTS] if a.variants == "all" else \
        [s for s in a.variants.split(",") if s]
    for name, tree, adder in VARIANTS:
        if name not in names:
            continue
        c = dict(cfg, tree=tree, adder=adder)
        gv, ov = build(c)
        dv, _ = aig_mismatches(gv, ov, c)
        dst = str(a.out).replace(".aig", f"_{name}.aig")
        av, lv = gv.write(dst, ov)
        print(f"variant {name:9s} mismatches {dv:3d}  and={av} lev={lv}  {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
