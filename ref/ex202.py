"""Base-10 exponential with bfloat16 input and output."""
import struct


def f(x: int) -> int:
    if (x & 0x7fff) > 0x7f80:
        return 0x7fc0  # Canonical quiet NaN

    value = struct.unpack(">f", (x << 16).to_bytes(4, "big"))[0]
    # Beyond these bounds the result always overflows or flushes to zero.
    # This also handles both infinities.
    if value >= 39:
        return 0x7f80
    if value <= -39:
        return 0

    result = 10.0 ** value
    if result >= 2.0 ** 128:
        return 0x7f80
    bits = int.from_bytes(struct.pack(">f", result), "big")
    # Round the binary32 intermediate to nearest bfloat16, ties to even.
    rounded = (bits + 0x7fff + ((bits >> 16) & 1)) >> 16
    return rounded if rounded >= 0x0080 else 0
