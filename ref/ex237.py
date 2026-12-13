"""Binary16 real cube root with signed input flush and two rounding steps."""

from math import cbrt
from struct import pack, unpack


def f(x: int) -> int:
    magnitude = x & 0x7fff
    if magnitude < 0x0400:
        return x & 0x8000
    if magnitude >= 0x7c00:
        return x if magnitude == 0x7c00 else 0x7e00

    value, = unpack('>e', pack('>H', x))
    single, = unpack('>f', pack('>f', cbrt(value)))
    return int.from_bytes(pack('>e', single), 'big')
