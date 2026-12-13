"""Reciprocal square root on bfloat16 bit patterns."""
from math import isqrt


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f

    if exponent == 0:  # Flush subnormals to signed zero.
        return sign | 0x7f80
    if sign or (exponent == 255 and fraction):
        return 0x7fc0
    if exponent == 255:  # Positive infinity.
        return 0

    # x = 2**(2*q + parity) * (128 + fraction) / 128.
    # In units of 2**(-q-1) / 128, the result is sqrt(num / den).
    q, parity = divmod(exponent - 127, 2)
    num = 1 << (23 - parity)
    den = 128 + fraction
    sig = isqrt(num // den)
    if 4 * num > den * (2 * sig + 1) ** 2:
        sig += 1
    # A rounded significand of 256 carries into the next exponent.
    return ((126 - q) << 7) + (sig - 128)
