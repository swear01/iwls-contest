"""Tangent in radians on bfloat16 bit patterns."""

from math import frexp, ldexp, tan


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 255
    fraction = x & 127
    if exponent == 0:
        return sign
    if exponent == 255:
        return 0x7FC0

    magnitude = ldexp(128 + fraction, exponent - 127 - 7)
    result = tan(magnitude)
    if result < 0:
        sign ^= 0x8000

    mantissa, power = frexp(abs(result))
    # Round to eight significant bits. Addition carries into the exponent.
    rounded = round(mantissa * 256)
    return sign | (((power - 1 + 127) << 7) + rounded - 128)
