"""Binary16 square root with signed input flushing and canonical NaNs."""

from math import isqrt


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 10) & 31
    fraction = x & 1023

    if exponent == 0:
        return sign
    if x == 0x7C00:
        return x
    if sign or exponent == 31:
        return 0x7E00

    half_exp, parity = divmod(exponent - 15, 2)
    radicand = (1024 + fraction) << (10 + parity)
    root = isqrt(radicand)
    # Round up exactly when radicand > (root + 1/2)**2.
    if radicand - root * root > root:
        root += 1
    return ((half_exp + 15) << 10) + (root - 1024)
