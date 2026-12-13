"""Binary16 log2 with subnormal inputs flushed to zero."""
import math
import struct


def f(x: int) -> int:
    exponent = (x >> 10) & 31
    if exponent == 0:
        return 0xfc00  # log2 of either signed zero
    if x == 0x7c00:
        return 0x7c00  # positive infinity
    if x & 0x8000 or exponent == 31:
        return 0x7e00  # canonical quiet NaN
    value = struct.unpack('>e', x.to_bytes(2, 'big'))[0]
    return int.from_bytes(struct.pack('>e', math.log2(value)), 'big')
