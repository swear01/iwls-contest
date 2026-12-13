"""Natural exponential on bfloat16 words, flushing subnormal results."""
import math


def f(x: int) -> int:
    sign = x >> 15
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 255:
        if fraction:
            return 0x7fc0
        return 0 if sign else 0x7f80

    significand = fraction + (128 if exponent else 0)
    value = math.ldexp(significand, max(exponent, 1) - 127 - 7)
    if sign:
        value = -value

    # Beyond these bounds exp is safely outside the bfloat16 normal range.
    if value >= 128:
        return 0x7f80
    if value <= -128:
        return 0

    mantissa, power = math.frexp(math.exp(value))
    biased = power - 1 + 127
    if biased <= 0:
        return 0
    # Round to eight significant bits. A carry increments the exponent.
    word = (biased << 7) + (round(mantissa * 256) - 128)
    return min(word, 0x7f80)
