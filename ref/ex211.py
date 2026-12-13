"""Reciprocal on bfloat16 encodings, flushing subnormals on input and output."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f

    if exponent == 0:
        return sign | 0x7f80
    if exponent == 255:
        return 0x7fc0 if fraction else sign

    if fraction == 0:
        out_exponent = 254 - exponent
        out_fraction = 0
    else:
        out_exponent = 253 - exponent
        # The normalized reciprocal is 2 / (1 + fraction/128).
        # Round its significand in units of 1/128. Halfway ties cannot occur.
        denominator = 128 + fraction
        significand = (32768 + denominator // 2) // denominator
        out_fraction = significand - 128

    if out_exponent <= 0:
        return sign
    return sign | (out_exponent << 7) | out_fraction
