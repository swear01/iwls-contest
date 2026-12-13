"""Binary16 reciprocal square root with signed input subnormals flushed to zero."""

import math
import struct


def f(x: int) -> int:
    sign = x & 0x8000
    magnitude = x & 0x7fff
    if magnitude < 0x0400:
        return sign | 0x7c00
    if sign or magnitude > 0x7c00:
        return 0x7e00
    if magnitude == 0x7c00:
        return 0

    value = struct.unpack('<e', x.to_bytes(2, 'little'))[0]
    result = 1.0 / math.sqrt(value)
    return int.from_bytes(struct.pack('<e', result), 'little')
