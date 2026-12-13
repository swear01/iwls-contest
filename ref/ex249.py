"""Euclidean norm of two E5M2-like bytes, in units of the least subnormal."""

from bisect import bisect_left


def magnitude(code: int) -> int:
    exponent, fraction = divmod(code, 4)
    if exponent == 0:
        return fraction
    return (4 + fraction) << (exponent - 1)


SPECIAL = 0x7F
# Squared midpoints multiplied by four, stopping at the largest finite code.
BOUNDARIES = [(magnitude(i) + magnitude(i + 1)) ** 2 for i in range(0x7E)]


def f(x: int) -> int:
    a, b = x & 0x7F, (x >> 8) & 0x7F
    if SPECIAL in (a, b):
        return SPECIAL
    target = 4 * (magnitude(a) ** 2 + magnitude(b) ** 2)
    # Every reachable midpoint has an even lower code.
    return bisect_left(BOUNDARIES, target)
