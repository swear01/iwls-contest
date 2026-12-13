"""Binary16 tangent with an intermediate binary32 rounding step."""

import math
import struct


def f(x: int) -> int:
    magnitude = x & 0x7fff
    if magnitude >= 0x7c00:
        return 0x7e00
    if magnitude < 0x0400:
        return x & 0x8000

    angle = struct.unpack(">e", x.to_bytes(2, "big"))[0]
    tangent = struct.unpack(">f", struct.pack(">f", math.tan(angle)))[0]
    if abs(tangent) >= 65520.0:
        return 0xfc00 if tangent < 0 else 0x7c00
    bits = int.from_bytes(struct.pack(">e", tangent), "big")
    if (bits & 0x7fff) < 0x0400:
        return bits & 0x8000
    return bits
