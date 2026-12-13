"""Sine on binary16 encodings, with a binary32 intermediate."""

from math import sin
from struct import Struct

_half = Struct(">e")
_single = Struct(">f")
_bits = Struct(">H")


def f(x: int) -> int:
    """Return the binary16 encoding of the result."""
    if (x & 0x7c00) == 0x7c00:
        return 0x7e00  # Canonical quiet NaN for infinities and NaNs.

    value, = _half.unpack(_bits.pack(x))
    rounded, = _single.unpack(_single.pack(sin(value)))
    result, = _bits.unpack(_half.pack(rounded))
    if (result & 0x7c00) == 0:
        return result & 0x8000  # Flush subnormals, keeping the result sign.
    return result
