"""Square a bfloat16 bit pattern, flushing tiny results to positive zero."""


def f(x: int) -> int:
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 255 and fraction:
        return 0x7fc0  # canonical quiet NaN
    if exponent >= 191:
        return 0x7f80  # overflow or infinity
    if exponent < 64:
        return 0

    # Square the significand with its hidden bit and 14 fractional bits.
    product = (128 + fraction) ** 2
    carry = product >> 15
    biased = 2 * exponent - 127 + carry
    # Normalize and round to nearest, breaking ties toward even.
    significand = round(product / (1 << (7 + carry)))
    return (biased << 7) + (significand - 128)
