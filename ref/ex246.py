"""Saturating multiplication in a finite-only E5M2 format with bias 15."""


def _units(magnitude: int) -> int:
    """Return a finite magnitude in units of the smallest subnormal, 2**-16."""
    exponent, fraction = divmod(magnitude, 4)
    if exponent == 0:
        return fraction
    return (4 + fraction) << (exponent - 1)


def f(x: int) -> int:
    a = x & 0x7f
    b = (x >> 8) & 0x7f
    if a == 0x7f or b == 0x7f:
        return 0x7f
    sign = (x ^ (x >> 8)) & 0x80

    # The exact product has scale 2**-32. Keep three significant bits,
    # with spacing at least 2**-16 to cover gradual underflow.
    product = _units(a) * _units(b)
    shift = max(16, product.bit_length() - 3)
    significand, remainder = divmod(product, 1 << shift)
    half = 1 << (shift - 1)
    if remainder > half or (remainder == half and significand & 1):
        significand += 1

    # The implicit leading bit contributes one exponent step. Rounding
    # to 8 carries into the next exponent in the same encoding.
    magnitude = ((shift - 16) << 2) + significand
    return sign | min(magnitude, 0x7e)
