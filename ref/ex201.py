"""Compute bfloat16 exp2 with subnormal outputs flushed to positive zero."""

import math


def f(x: int) -> int:
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0xff:
        if fraction:
            return 0x7fc0  # Canonical quiet NaN
        return 0 if x >> 15 else 0x7f80

    significand = fraction if exponent == 0 else 128 + fraction
    value = math.ldexp(significand, max(exponent, 1) - 127 - 7)
    if x >> 15:
        value = -value

    if value < -126:
        return 0
    if value >= 128:
        return 0x7f80

    # Split 2**value into a binary exponent and a significand in [1, 2).
    power = math.floor(value)
    significand = round(128 * 2.0 ** (value - power))
    # Addition carries into the exponent if the significand rounds to 256.
    return ((power + 127) << 7) + (significand - 128)
