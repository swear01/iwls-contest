#!/usr/bin/env python3
"""Fixed-point model of a range-reduction + Horner sine for ex206 (bfloat16 sine in radians).

The point of this file is to nail the *algorithm and its precision* before any AIG exists. It
models exactly what a datapath can do -- a 26-bit per-exponent reduction constant, an 8x26
multiply, a 24-bit fixed-point polynomial -- in integer arithmetic, and compares bit for bit with
`ref/ex206.py` on all 65,536 inputs. Every bit width here maps 1:1 onto a hardware width.

    python3 gen/fptrig_proto.py            # fixed-point datapath, exhaustive check
    python3 gen/fptrig_proto.py --exact    # same algorithm in exact rationals

Result (2026-12-14): the fixed-point datapath matches ref/ex206.py on all 65,536 inputs with
K+GUARD = 34 fractional bits on the per-exponent constant, an 8x36 multiply, and a Q24 polynomial
of FOUR odd/even terms. Three terms leave six inputs wrong; no leading-zero normalisation is
needed, so the datapath is a plain fixed-point pipeline (constant ROM, one 8x36 multiply, one
25x25 multiply by pi/2, the Horner chain, rounding, and the special-case muxes).
"""
import argparse
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ref"))
from ex206 import f as ref_f  # noqa: E402

# --- parameters that become hardware widths ---------------------------------
K = 26          # fractional bits of the per-exponent 2/pi constant
Q = 24          # fractional bits of the reduced argument r and of the polynomial
TINY_P = -5     # |x| < 2**TINY_P returns x (the cubic correction is below the rounding quantum)


GUARD = 8        # extra fractional bits on the constant, because the multiplier is u < 256
# Measured, with the 4-term series and exact rounding: 26 fractional bits on the constant leave 60
# wrong inputs, 34 (K + GUARD) leave none, and more change nothing -- the constant's error is
# absolute (2**-k * u * pi/2) and independent of the exponent, so no wide Payne-Hanek ROM is needed.
PREC = 320


def _pi_dec(digits):
    """pi to `digits` decimals by Machin's formula; float math.pi is only good for 53 bits, and the
    reduction constant is scaled by 2**61, which made every constant wrong by ~91 LSB."""
    from decimal import Decimal as D, getcontext

    getcontext().prec = digits + 20

    def atan_inv(n):
        n, total, term, i = D(n), D(0), D(1) / D(n), 0
        while True:
            piece = term / (2 * i + 1)
            if piece == 0:
                return total
            total += piece if i % 2 == 0 else -piece
            term /= D(n) * D(n)
            i += 1

    return 16 * atan_inv(5) - 4 * atan_inv(239)


_PI = _pi_dec(PREC // 3 + 40)
TWO_OVER_PI = int((2 / _PI) * (1 << PREC))


def two_over_pi_mod4(p, k=None):
    k = (K + GUARD) if k is None else k
    """C_p = (2**(p-7) * 2/pi) mod 4, as an integer with k fractional bits (integer part in the top 2 bits).

    The -7 is what makes the mod legal: the reduced product is (128 + frac) * C_p, and the multiplier
    is an integer, so dropping multiples of 4 from the constant shifts the product by a multiple of 4.
    """
    shift = p - 7 - PREC + k
    y = TWO_OVER_PI << shift if shift >= 0 else TWO_OVER_PI >> (-shift)
    return y % (4 << k)


def reduce_magnitude(p, frac, k=None):
    """m = (1 + frac/128) * 2**p  ->  quadrant q = n mod 4 and r = m - n*pi/2, |r| <= pi/4."""
    u = 128 + frac                                    # u = (128 + frac)/128
    C = two_over_pi_mod4(p, k)                        # k fractional bits, integer part mod 4
    sh = (K + GUARD if k is None else k) - K          # bring the constant's scale to 2**-K
    Y = (u * C) >> sh if sh >= 0 else (u * C) << -sh  # y = m*2/pi, scaled by 2**K, mod 4
    n = (Y + (1 << (K - 1))) >> K                     # round to nearest
    fr = Y - n * (1 << K)                             # (y - n) * 2**K, |fr| <= 2**(K-1)
    P = int(round(math.pi / 2 * (1 << Q)))
    R = (fr * P) >> K                                 # r scaled by 2**Q
    return n & 3, R


def _coef(v, q=Q):
    return int(round(v * (1 << q)))


SIN_C3, SIN_C5, SIN_C7, SIN_C9 = _coef(-1 / 6), _coef(1 / 120), _coef(-1 / 5040), _coef(1 / 362880)
COS_C2, COS_C4, COS_C6, COS_C8 = _coef(-1 / 2), _coef(1 / 24), _coef(-1 / 720), _coef(1 / 40320)
ONE = 1 << Q


def _mul(a, b, q=Q):
    """Multiply two q-bit fixed-point numbers, rounding instead of truncating (3 truncations in the\n    Horner chain would otherwise bias the result low by 2-3 LSB)."""
    return (a * b + (1 << (q - 1))) >> q


def poly_sin(R):
    """sin(r) in Q24 fixed point, |r| <= pi/4."""
    r2 = _mul(R, R)
    s = SIN_C9
    s = SIN_C7 + _mul(r2, s)
    s = SIN_C5 + _mul(r2, s)
    s = SIN_C3 + _mul(r2, s)
    s = ONE + _mul(r2, s)
    return _mul(R, s)


def poly_cos(R):
    """cos(r) in Q24 fixed point, |r| <= pi/4."""
    r2 = _mul(R, R)
    s = COS_C8
    s = COS_C6 + _mul(r2, s)
    s = COS_C4 + _mul(r2, s)
    s = COS_C2 + _mul(r2, s)
    s = ONE + _mul(r2, s)
    return s


def rne_to_bf16(sign_bit, mag_q24, q=Q):
    """Round |value| = mag_q24 / 2**Q to 8 significant bits, ties to even, then pack with the sign.

    Returns the bf16 word. mag_q24 must be > 0.
    """
    assert mag_q24 > 0
    shift = mag_q24.bit_length() - 8                  # bits to drop to keep 8 significant bits
    if shift <= 1:
        return sign_bit | (mag_q24 << max(0, -shift))
    n = mag_q24 >> shift
    rest = mag_q24 - (n << shift)
    half = 1 << (shift - 1)
    if rest > half or (rest == half and (n & 1)):
        n += 1
    if n == 256:                                      # carry into the next binade
        n = 128
        shift += 1
    # value = n * 2**(shift - Q - 7) = (n / 128) * 2**(shift - Q); biased exponent = shift - Q + 127
    biased = shift - q + 134
    return sign_bit | (biased << 7) + (n - 128)


def model(x, k=K, q=Q):
    sign = x & 0x8000
    e = (x >> 7) & 0xff
    frac = x & 0x7f
    if e == 0:
        return sign
    if e == 0xff:
        return 0x7fc0
    p = e - 127
    if p < TINY_P:
        return x                                      # sin(m) rounds back to m at 8 bits
    n, R = reduce_magnitude(p, frac)
    v = poly_sin(R) if n in (0, 2) else poly_cos(R)
    if n in (2, 3):
        v = -v                                        # sin(m) = -sin(r) or -cos(r)
    if v < 0:
        sign ^= 0x8000
        v = -v
    if v <= 0:
        return sign
    return rne_to_bf16(sign, v, q)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=K)
    ap.add_argument("--q", type=int, default=Q)
    args = ap.parse_args(argv)
    bad = []
    for x in range(1 << 16):
        try:
            got = model(x, args.k, args.q)
        except Exception as exc:                      # noqa: BLE001 - report, do not crash the sweep
            bad.append((x, ref_f(x), f"exc {exc}"))
            continue
        want = ref_f(x)
        if got != want:
            bad.append((x, want, got))
    print(f"K={args.k} Q={args.q}: {len(bad)} mismatches out of 65536")
    for x, want, got in bad[:12]:
        e = (x >> 7) & 0xff
        frac = x & 0x7f
        print(f"  x=0x{x:04x} e={e:3d} f={frac:3d}  ref=0x{want:04x} model=0x{got if isinstance(got, int) else 0}"
              f"{'' if isinstance(got, int) else got}")
    return 1 if bad else 0




# --- exact (normalised) variant ----------------------------------------------
# Before choosing hardware widths it is worth knowing whether the *algorithm* is right: reduce to
# |r| <= pi/4, then three odd series terms. This variant keeps r as an exact rational, so any
# mismatch left is an algorithm problem (missing series term, tie behaviour), not a width problem.

def _sin_frac(r):
    r2 = r * r
    return r * (1 - r2 / 6 + r2 ** 2 / 120 - r2 ** 3 / 5040 + r2 ** 4 / 362880)


def _cos_frac(r):
    r2 = r * r
    return 1 - r2 / 2 + r2 ** 2 / 24 - r2 ** 3 / 720 + r2 ** 4 / 40320


def _round_frac(sign_bit, v):
    """Round a positive Fraction to 8 significant bits (ties to even) and assemble the bf16 word."""
    from fractions import Fraction

    assert v > 0
    e = v.numerator.bit_length() - v.denominator.bit_length()      # floor(log2(v)) candidate
    while Fraction(2) ** e > v:
        e -= 1
    while Fraction(2) ** (e + 1) <= v:
        e += 1
    m = v / Fraction(2) ** e                                       # in [1, 2)
    scaled = m * 128                                               # in [128, 256]
    n = scaled.numerator // scaled.denominator
    frac = scaled - n
    if frac > Fraction(1, 2) or (frac == Fraction(1, 2) and n % 2):
        n += 1
    if n == 256:
        n = 128
        e += 1
    return sign_bit | ((e + 127) << 7) + (n - 128)


def model_exact(x, q=Q):
    from fractions import Fraction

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
    # exact reduction: the K-bit constant is itself a source of error, so use pi to PREC bits
    from fractions import Fraction

    mag = Fraction(2) ** p * (1 + Fraction(frac, 128))
    y = mag * 2 / Fraction(_PI)
    nfull = int((y + Fraction(1, 2)).__floor__())
    n = nfull % 4
    r = mag - Fraction(nfull) * Fraction(_PI) / 2
    if n in (1, 3):
        v = _cos_frac(r)
    else:
        v = _sin_frac(r)
    if n in (2, 3):
        v = -v
    if v < 0:
        sign ^= 0x8000
        v = -v
    if v == 0:
        return sign
    return _round_frac(sign, v)


def main_exact():
    bad = [(x, ref_f(x), model_exact(x)) for x in range(1 << 16) if model_exact(x) != ref_f(x)]
    print(f"exact (rational) model: {len(bad)} mismatches out of 65536")
    for x, want, got in bad[:10]:
        print(f"  x=0x{x:04x} ref=0x{want:04x} model=0x{got:04x}")
    return 1 if bad else 0


if __name__ == "__main__":
    if "--exact" in sys.argv:
        sys.exit(main_exact())
    sys.exit(main(sys.argv[1:]))
