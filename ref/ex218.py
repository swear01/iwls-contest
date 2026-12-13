"""Reciprocal cube on bfloat16 bit patterns, with underflow flushed to zero."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 0xff:
        return 0x7fc0 if fraction else sign
    if exponent == 0:
        # Both zero and every subnormal have an overflowing reciprocal cube.
        return sign | 0x7f80

    # |x| = (128 + fraction) * 2**(exponent - 127 - 7).
    d = (128 + fraction) ** 3
    k = (d - 1).bit_length()  # ceil(log2(d)), so 1 <= 2**k / d < 2
    out_exp = 127 - 3 * (exponent - 127 - 7) - k
    if out_exp >= 255:
        return sign | 0x7f80
    if out_exp <= 0:
        return sign

    # Round the normalized significand to eight bits. No ties are possible.
    significand = ((1 << (k + 7)) + d // 2) // d
    return sign | (out_exp << 7) | (significand - 128)
