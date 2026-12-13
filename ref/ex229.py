"""Hyperbolic tangent on binary16 bit patterns."""
import math
import struct


def f(x: int) -> int:
    magnitude = x & 0x7fff
    if magnitude < 0x0400:
        return x & 0x8000  # Preserve the sign when flushing subnormals.
    if magnitude > 0x7c00:
        return 0x7e00  # Canonical positive quiet NaN.
    value, = struct.unpack(">e", x.to_bytes(2, "big"))
    return int.from_bytes(struct.pack(">e", math.tanh(value)), "big")
