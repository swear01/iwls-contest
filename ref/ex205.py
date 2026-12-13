"""Base-10 logarithm on bfloat16 bit patterns."""

from math import frexp, ldexp, log10


def f(x: int) -> int:
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0:  # Both signs of zero and subnormals
        return 0xff80
    if x & 0x8000 or (exponent == 255 and fraction):
        return 0x7fc0
    if exponent == 255:
        return 0x7f80

    value = ldexp(128 + fraction, exponent - 127 - 7)
    result = log10(value)
    if result == 0:
        return 0

    # All nonzero finite results are normal. Round the eight-bit significand
    # including its leading one. Addition carries a rounded 256 into the exponent.
    mantissa, power = frexp(abs(result))
    significand = round(mantissa * 256)
    biased_exponent = power - 1 + 127
    sign = 0x8000 if result < 0 else 0
    return sign | ((biased_exponent << 7) + significand - 128)
