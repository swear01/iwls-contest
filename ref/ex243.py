"""Truncating remainder of two E4M3FN bytes."""


def magnitude(code: int) -> int:
    """Return a finite unsigned magnitude in units of 2**-9."""
    exponent, fraction = divmod(code, 8)
    if exponent == 0:
        return fraction
    return (8 + fraction) << (exponent - 1)


def f(x: int) -> int:
    a = x & 0x7f
    b = (x >> 8) & 0x7f
    if a == 0x7f or b in (0, 0x7f):
        return 0x7f

    remainder = magnitude(a) % magnitude(b)
    # Retain the leading four significant bits, including the implicit one.
    shift = max(0, remainder.bit_length() - 4)
    encoded = (shift << 3) + (remainder >> shift)
    return (x & 0x80) | encoded
