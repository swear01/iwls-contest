"""Hyperbolic tangent on bfloat16 bit patterns."""

from math import frexp, ldexp, tanh


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0:
        return sign  # Flush subnormals and preserve signed zero.
    if exponent == 255:
        return 0x7fc0 if fraction else sign | 0x3f80

    magnitude = ldexp(128 + fraction, exponent - 127 - 7)
    mantissa, power = frexp(tanh(magnitude))
    # frexp returns a mantissa in [0.5, 1). Include the implicit bit
    # when rounding so that 256 carries into the next exponent.
    significand = round(mantissa * 256)
    return sign | (((power - 1 + 127) << 7) + significand - 128)
