"""Base-10 logarithm on binary16 bit patterns."""
import math
import struct


def f(x: int) -> int:
    if (x & 0x7C00) == 0:  # Flush signed zeros and subnormals to zero.
        return 0xFC00
    if x > 0x7C00:  # Remaining negatives and all NaNs.
        return 0x7E00
    if x == 0x7C00:
        return 0x7C00

    value, = struct.unpack("<e", struct.pack("<H", x))
    # Round to binary32 before narrowing to binary16.
    intermediate, = struct.unpack("<f", struct.pack("<f", math.log10(value)))
    return struct.unpack("<H", struct.pack("<e", intermediate))[0]
