"""Saturating FP8 E4M3FN multiplication, round to nearest, ties to even."""


def _units(magnitude: int) -> int:
    """Decode a finite magnitude in units of 2**-9."""
    exponent, fraction = divmod(magnitude, 8)
    if exponent == 0:
        return fraction
    return (8 + fraction) << (exponent - 1)


def f(x: int) -> int:
    a, b = x & 0xff, x >> 8
    sign = (a ^ b) & 0x80
    a &= 0x7f
    b &= 0x7f
    if a == 0x7f or b == 0x7f:
        return 0x7f

    # The product is in units of 2**-18. Retain four significant bits,
    # with a minimum spacing of 2**-9 for subnormals.
    product = _units(a) * _units(b)
    shift = max(9, product.bit_length() - 4)
    step = 1 << shift
    significand, remainder = divmod(product, step)
    if 2 * remainder > step or (2 * remainder == step and significand & 1):
        significand += 1

    # Each doubling of the spacing advances the code by eight. Addition
    # also handles a rounded significand carrying into the next exponent.
    magnitude = (shift - 9) * 8 + significand
    return sign | min(magnitude, 0x7e)
