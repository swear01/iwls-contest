"""Bfloat16 sine in radians, with signed input flush-to-zero."""

import math


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0:
        return sign
    if exponent == 0xff:
        return 0x7fc0

    magnitude = math.ldexp(1 + fraction / 128, exponent - 127)
    value = math.sin(magnitude)
    if value < 0:
        sign ^= 0x8000

    # Every normal input here gives a sine of at least 2**-126 in magnitude.
    # frexp returns a fraction in [0.5, 1). Round to eight significant bits.
    mantissa, power = math.frexp(abs(value))
    biased = power - 1 + 127
    fraction = round(mantissa * 256) - 128
    # Addition carries into the exponent when the rounded fraction is 128.
    return sign | ((biased << 7) + fraction)
