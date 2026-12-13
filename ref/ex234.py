"""Binary16 reciprocal square with subnormal results flushed to positive zero."""


def f(x: int) -> int:
    exponent = (x >> 10) & 31
    fraction = x & 1023
    if exponent == 31:
        return 0x7E00 if fraction else 0
    if exponent == 0:
        return 0x7C00  # Both zero and subnormal inputs give +infinity.

    # |x| = (1024 + fraction) * 2**(exponent - 25).
    # Normalize its reciprocal square to a significand in [1, 2).
    denominator = (1024 + fraction) ** 2
    shift = (denominator - 1).bit_length()
    power = 50 - 2 * exponent - shift

    # Round the 11-bit significand once, to nearest with ties to even.
    significand, remainder = divmod(1 << (shift + 10), denominator)
    if 2 * remainder > denominator or (2 * remainder == denominator and significand & 1):
        significand += 1
    if significand == 2048:
        significand = 1024
        power += 1

    if power > 15:
        return 0x7C00
    if power < -14:
        return 0
    return ((power + 15) << 10) | (significand - 1024)
