#!/usr/bin/env python3
"""Fixed-point model of an ex207 (bfloat16 tangent) datapath.

Same front end as the sine datapath (`gen/fptrig_aig.py`): per-exponent 2/pi ROM, one 8x34
multiply, the quadrant, |f| = the fraction of a quadrant, a folded squarer and the two Horner
chains -- which already give sin(r) and cos(r) for |r| <= pi/4.  Tangent adds a division:

    tan(m) = sin(r)/cos(r)      n even          (n = round(m*2/pi) mod 4)
           = -cos(r)/sin(r)     n odd           (the pole sits at f = +-1/2)

Measured on all 65,536 inputs: max |tan| = 6.2e3, so the pole never overflows bf16 and no
saturation mux is needed; result exponent fields span 1..139.  p < -5 rounds back to x (identity
binade), exactly as for the sine.

The division is modelled as it would be built: s is normalised to [2^23, 2^24) with a leading-one
search (shift `sh`), then a fixed-point quotient of NUM/DEN is formed with DIVB bits; the odd
quadrants swap the operands (2*cos is already normalised), so one divider serves both and the
variable scale -DIVB -+ sh is folded into the exponent.

    python3 gen/fptrigtan_proto.py            # exhaustive check against ref/ex207.py
    python3 gen/fptrigtan_proto.py --sweep    # width / division sensitivity
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen"))
sys.path.insert(0, str(ROOT / "ref"))
from fptrig_aig import cval, coef, cos_coefs, sin_coefs   # noqa: E402
from ex207 import f as ref_f                             # noqa: E402

TINY_P = -5
BIAS, SIG = 127, 8

# Measured minimum for 0/65536: gc=38, K=27, Q=26, DIVB=28, and the per-stage truncation has to
# be all but switched off (d=6, i.e. <= 0.2 LSB per stage).  The sine can afford Q=23 and d<=3
# because its output is a product; tangent divides, so the *relative* errors of sin and cos add on
# the quotient and both cores need ~2^-26 relative.
CFG = dict(gc=38, K=27, Q=26, sq=30, DIVB=28, nterm=5,
           # per-stage accumulator scales (as in the sine build) and truncation parameters
           s_h3=15, s_h2=18, s_h1=22, s_g3=17, s_g2=19, s_g1=23, sqkeep=26,
           m_h3=(0, 6), m_h2=(0, 6), m_h1=(0, 6), m_h0=(0, 6), m_sin=(0, 6),
           m_g3=(0, 6), m_g2=(0, 6), m_g1=(0, 6), m_g0=(0, 6))


def _lowsum(a, b, drop):
    lo, i = 0, 0
    while a:
        if a & 1 and drop - i > 0:
            lo += (1 << i) * (b & ((1 << (drop - i)) - 1))
        a >>= 1
        i += 1
    return lo


def _mp(cin, a, b, ascl, bscl, so, par, neg=False):
    alo, d = par[0], par[1]
    k0 = ascl + bscl - so
    drop = max(0, k0 - d)
    a = a - (a & ((1 << alo) - 1)) if alo else a
    p = a * b
    kept = p - _lowsum(a, b, drop)
    ceff = cin if drop <= k0 else (cin >> (drop - k0))
    rc = (1 << (k0 - 1)) if k0 - 1 - drop >= 0 else 0
    return ((ceff << k0) + (-kept if neg else kept) + rc) >> k0


def _msq(cfg, f):
    K, sq = cfg["K"], cfg["sq"]
    drop, alo = cfg["sqkeep"], 0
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
    gc, K, Q, DIVB = cfg["gc"], cfg["K"], cfg["Q"], cfg["DIVB"]
    T = 2 * K - cfg["sq"]
    A, B = sin_coefs(Q), cos_coefs(Q)
    sign = x & 0x8000
    e = (x >> 7) & 0xff
    frac = x & 0x7f
    if e == 0:
        return sign
    if e == 0xff:
        return 0x7fc0
    p = e - 127
    if p < TINY_P:
        return x
    Y = (((128 + frac) * cval(p, gc, 7)) >> (gc - K)) & ((1 << (K + 2)) - 1)
    r = (Y >> (K - 1)) & 1
    q0 = ((Y >> K) & 1) ^ r
    q1 = ((Y >> (K + 1)) & 1) ^ (((Y >> K) & 1) & r)
    f = abs(Y - (((((Y >> (K - 1)) + 1) >> 1) << K)))
    t = _msq(cfg, f)
    S = [cfg["s_h3"], cfg["s_h2"], cfg["s_h1"], Q]
    G = [cfg["s_g3"], cfg["s_g2"], cfg["s_g1"], Q]
    h = A[-1]
    for i in range(len(A) - 2, -1, -1):
        j = len(A) - 2 - i
        so = S[j]
        bscl = S[j - 1] if j > 0 else Q
        nb = S[j - 1] + 2 if j > 0 else Q + 1
        h = _mp(coef(abs(A[i]) / (1 << Q), so), t, h, T, bscl, so,
                cfg["m_h%d" % i], True)
    s = _mp(0, f, h, K, Q, Q, cfg["m_sin"])
    h = B[-1]
    for i in range(len(B) - 2, -1, -1):
        j = len(B) - 2 - i
        so = G[j]
        bscl = G[j - 1] if j > 0 else Q
        nb = G[j - 1] + 2 if j > 0 else Q + 1
        h = _mp(coef(abs(B[i]) / (1 << Q), so), t, h, T, bscl, so,
                cfg["m_g%d" % i], True)
    c = h
    if s <= 0:
        return sign
    # --- division: even quadrant s/c, odd quadrant c/s, s normalised to [2^23,2^24) ---
    ks = s.bit_length()
    sh = Q - ks                        # >= 0 (s <= 2^Q); s_norm lands in [2^(Q-1), 2^Q)
    s_norm = s << sh
    if q0 == 0:                        # tan(r) = s/c
        num, den = s_norm, c
        scale = -DIVB - sh
    else:                              # -cot(r) = -c/s, the 2c makes the numerator normalised
        num, den = c << 1, s_norm
        scale = -DIVB - 1 + sh
    qint = (num << DIVB) // den
    if qint <= 0:
        return sign
    # tan(m) = sign(f)*(s/c) for n even and -sign(f)*(c/s) for n odd -> sign = r ^ q0
    # (n mod 4 = 2 maps to +tan(r) again, so q1 does not enter)
    flip = sign ^ ((r ^ q0) << 15)
    k = qint.bit_length()
    sh_r = k - SIG
    n = qint >> sh_r
    rest = qint - (n << sh_r)
    half = 1 << (sh_r - 1)
    up = rest > half or (rest == half and (n & 1))
    if up:
        n += 1
    if n == 256:
        n, sh_r = 128, sh_r + 1
    biased = sh_r + scale + 134        # value = n * 2**(sh_r + scale), n in [128,256)
    if biased <= 0 or biased >= 255:
        return flip
    return flip | (biased << 7) + (n - 128)


def run(cfg=CFG):
    return [x for x in range(1 << 16) if model(x, cfg) != ref_f(x)]


def main():
    if "--sweep" not in sys.argv:
        bad = run()
        print(f"ex207 fixed point: {len(bad)} mismatches out of 65536")
        for x in bad[:10]:
            print(f"  x=0x{x:04x} p={((x >> 7) & 0xff) - 127:4d} ref=0x{ref_f(x):04x} "
                  f"model=0x{model(x):04x}")
        return 1 if bad else 0
    print("base", len(run()), {k: CFG[k] for k in ("gc", "K", "Q", "sq", "DIVB")})
    for key, vals in (("gc", (28, 30, 31, 32, 34)), ("K", (22, 23, 24, 25, 26)),
                      ("Q", (20, 21, 22, 23, 24)), ("sq", (28, 29, 30, 32)),
                      ("DIVB", (18, 20, 22, 24, 26, 28)), ("nterm", (3, 4, 5))):
        row = []
        for v in vals:
            cfg = dict(CFG)
            cfg[key] = v
            row.append(f"{v}:{len(run(cfg))}")
        print(f"  {key:5s} " + "  ".join(row), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
