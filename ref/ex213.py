"""bfloat16 square root with signed input flush-to-zero and canonical NaN."""

from math import isqrt


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f

    if exponent == 0:
        return sign
    if sign or exponent == 0xff:
        return 0x7f80 if x == 0x7f80 else 0x7fc0

    # Split the unbiased exponent into 2*k + parity, even for negative k.
    k, parity = divmod(exponent - 127, 2)
    # Square of the output significand in units of 1/128.
    square = (128 + fraction) << (7 + parity)
    root = isqrt(square)
    # The midpoint squared is root**2 + root + 1/4. Ties are impossible.
    if square - root * root > root:
        root += 1
    return ((k + 127) << 7) + (root - 128)
