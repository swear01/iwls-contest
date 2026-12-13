"""Hyperbolic sine on bfloat16 bit patterns."""

import math


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0:
        return sign  # Flush subnormals to signed zero.
    if exponent == 255:
        return 0x7fc0 if fraction else x

    magnitude = math.ldexp(128 + fraction, exponent - 127 - 7)
    if magnitude >= 90:  # Already beyond bfloat16 range. Avoid host overflow.
        return sign | 0x7f80

    mantissa, power = math.frexp(math.sinh(magnitude))
    # Round to eight significant bits, ties to even. A carry of 256
    # advances the exponent automatically, including overflow to infinity.
    significand = round(mantissa * 256)
    encoded = ((power - 1 + 127) << 7) + (significand - 128)
    return sign | min(encoded, 0x7f80)
