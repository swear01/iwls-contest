"""Reciprocal square of a bfloat16 value, with subnormal results flushed."""


def f(x: int) -> int:
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 255:
        return 0x7fc0 if fraction else 0  # canonical NaN or 1 / infinity
    if exponent == 0:
        return 0x7f80  # zero and all subnormals yield positive infinity

    # 1/x² = 2**(-2*(exponent-127)) * 2**14 / denominator.
    # Choose the smallest shift that normalizes the latter factor to [1, 2).
    denominator = (128 + fraction) ** 2
    shift = (denominator - 1).bit_length() - 14
    out_exp = 127 - 2 * (exponent - 127) - shift
    if out_exp >= 255:
        return 0x7f80
    if out_exp <= 0:
        return 0

    # Round once to eight significant bits. No halfway cases occur since
    # a power of two divided by an integer cannot be an odd half above 1.
    significand = ((1 << (21 + shift)) + denominator // 2) // denominator
    return (out_exp << 7) + (significand - 128)
