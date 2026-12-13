"""Natural logarithm on a binary16 bit pattern, with binary32 intermediate rounding."""

from math import log
from struct import Struct

_half = Struct('>e')
_single = Struct('>f')
_word = Struct('>H')


def f(x: int) -> int:
    """Return the 16 output bits for the unsigned 16-bit input word x."""
    if (x & 0x7c00) == 0:  # Both signed zeros and all subnormals
        return 0xfc00
    if x == 0x7c00:  # Positive infinity
        return x
    if x > 0x7c00:  # NaNs and remaining negative inputs
        return 0x7e00

    value, = _half.unpack(_word.pack(x))
    rounded, = _single.unpack(_single.pack(log(value)))
    return _word.unpack(_half.pack(rounded))[0]
