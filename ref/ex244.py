"""Saturating hypot of two FP8 E4M3FN numbers, rounded to nearest even."""

from bisect import bisect_left


def magnitude(code: int) -> int:
    """Decode a finite unsigned magnitude in units of 2**-9."""
    exponent, fraction = divmod(code, 8)
    if exponent == 0:
        return fraction
    return (8 + fraction) << (exponent - 1)


# Four times the squared midpoints between adjacent finite magnitudes.
# The last interval extends to infinity, saturating the result at 0x7e.
boundaries = [(magnitude(i) + magnitude(i + 1)) ** 2 for i in range(126)]


def f(x: int) -> int:
    a, b = x & 0x7f, (x >> 8) & 0x7f
    if a == 0x7f or b == 0x7f:
        return 0x7f
    target = 4 * (magnitude(a) ** 2 + magnitude(b) ** 2)
    lower = bisect_left(boundaries, target)
    if lower < len(boundaries) and boundaries[lower] == target and lower % 2:
        return lower + 1
    return lower
