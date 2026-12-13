"""Natural exponential on binary16 bit patterns."""
import math
from struct import pack, unpack


def f(x: int) -> int:
    value = unpack(">e", pack(">H", x))[0]
    if math.isnan(value):
        return 0x7E00
    # These bounds also handle infinities and keep exp in a safe range.
    if value >= 12:
        return 0x7C00
    if value <= -10:
        return 0

    # Round through binary32 before converting to binary16.
    y = unpack(">f", pack(">f", math.exp(value)))[0]
    if y >= 65520:  # halfway between the largest half and 2**16
        return 0x7C00
    bits = unpack(">H", pack(">e", y))[0]
    return 0 if bits < 0x0400 else bits
