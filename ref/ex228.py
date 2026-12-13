"""Hyperbolic sine on binary16 bit patterns."""
from math import sinh
from struct import pack, unpack


def f(x: int) -> int:
    sign = x & 0x8000
    magnitude = x & 0x7fff
    if magnitude > 0x7c00:
        return 0x7e00
    if magnitude < 0x0400:
        return sign

    value = unpack('>e', pack('>H', magnitude))[0]
    # sinh(12) already exceeds the half-precision overflow threshold.
    if value >= 12:
        return sign | 0x7c00
    rounded = unpack('>f', pack('>f', sinh(value)))[0]
    if rounded >= 65520:
        return sign | 0x7c00
    return sign | unpack('>H', pack('>e', rounded))[0]
