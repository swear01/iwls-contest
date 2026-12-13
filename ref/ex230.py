"""Logistic sigmoid on binary16 bit patterns."""
import math
import struct


def float32(value):
    return struct.unpack("<f", struct.pack("<f", value))[0]


def f(x: int) -> int:
    value = struct.unpack("<e", struct.pack("<H", x))[0]
    if math.isnan(value):
        return 0x7E00
    # Below this bound the sigmoid is already subnormal or zero in
    # binary16. Skip exp here to avoid overflow for large negative inputs.
    if value <= -10.0:
        return 0
    exponential = float32(math.exp(-value))
    denominator = float32(1.0 + exponential)
    sigmoid = float32(1.0 / denominator)
    bits = struct.unpack("<H", struct.pack("<e", sigmoid))[0]
    return 0 if bits < 0x0400 else bits
