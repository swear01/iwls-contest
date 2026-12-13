"""Logistic sigmoid with bfloat16 input and output."""
import math
import struct


def f(x: int) -> int:
    if (x & 0x7fff) > 0x7f80:
        return 0x7fc0  # Canonical quiet NaN
    value = struct.unpack(">f", struct.pack(">I", x << 16))[0]

    # Keep the exponential bounded even at the two infinities.
    t = math.exp(-abs(value))
    result = (t if value < 0 else 1.0) / (1.0 + t)
    if result < 2.0 ** -126:
        return 0  # Flush subnormal outputs to positive zero.

    # Round to eight significant bits, including the implicit leading 1.
    fraction, exponent = math.frexp(result)
    significand = round(fraction * 256)
    # Addition lets a rounded significand of 256 carry into the exponent.
    return ((exponent - 1 + 127) << 7) + (significand - 128)
