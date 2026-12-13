"""Natural logarithm on bfloat16 bit patterns."""
import math
import struct


def f(x: int) -> int:
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0:
        return 0xff80  # Both signs of zero and subnormal inputs
    if x & 0x8000 or x > 0x7f80:
        return 0x7fc0
    if x == 0x7f80:
        return x
    value = math.ldexp(128 + fraction, exponent - 134)
    bits = int.from_bytes(struct.pack('>d', math.log(value)), 'big')
    if not bits:
        return 0
    sign = (bits >> 63) << 15
    exp = ((bits >> 52) & 0x7ff) - 1023 + 127
    frac = bits & ((1 << 52) - 1)
    # Drop 45 fraction bits, rounding to nearest with ties to even.
    rounded = (frac + (1 << 44) - 1 + ((frac >> 45) & 1)) >> 45
    return sign | ((exp << 7) + rounded)
