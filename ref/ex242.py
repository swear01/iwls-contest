"""Saturating E4M3FN division with round-to-nearest, ties-to-even."""

from bisect import bisect_left


def units(magnitude: int) -> int:
    """Exact finite magnitude in multiples of 2**-9."""
    exponent, fraction = divmod(magnitude, 8)
    if exponent == 0:
        return fraction
    return (8 + fraction) << (exponent - 1)


FINITE = tuple(units(i) for i in range(0x7f))


def f(x: int) -> int:
    a = x & 0x7f
    b = (x >> 8) & 0x7f
    sign = (x ^ (x >> 8)) & 0x80
    if a == 0x7f or b == 0x7f or a == b == 0:
        return 0x7f
    if b == 0:
        return sign | 0x7e

    # The quotient in output units is numer / denom. Locate its two
    # neighbors and compare with their midpoint using integer arithmetic.
    numer = FINITE[a] << 9
    denom = FINITE[b]
    hi = bisect_left(FINITE, (numer + denom - 1) // denom)
    if hi == len(FINITE):
        return sign | 0x7e
    if hi == 0:
        return sign
    midpoint = (FINITE[hi - 1] + FINITE[hi]) * denom
    if 2 * numer < midpoint or (2 * numer == midpoint and hi & 1):
        return sign | (hi - 1)
    return sign | hi
