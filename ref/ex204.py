"""Base-2 logarithm on bfloat16 bit patterns."""

import math


def f(x: int) -> int:
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0:  # Both signed zeros and all subnormals
        return 0xff80
    if x & 0x8000 or (exponent == 255 and fraction):
        return 0x7fc0  # Canonical quiet NaN
    if exponent == 255:
        return 0x7f80  # Positive infinity

    value = math.ldexp(1 + fraction / 128, exponent - 127)
    result = math.log2(value)
    if result == 0:
        return 0

    # Every finite nonzero result is normal. Round the full significand
    # to eight bits, allowing a carry into the exponent at a power of two.
    mantissa, power = math.frexp(abs(result))
    significand = round(mantissa * 256)
    biased = power - 1 + 127
    return ((result < 0) << 15) + (biased << 7) + (significand - 128)
