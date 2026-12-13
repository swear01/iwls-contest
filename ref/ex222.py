"""Binary16 base-10 exponential with subnormal results flushed to +0."""
import struct


def f(x: int) -> int:
    value, = struct.unpack('<e', x.to_bytes(2, 'little'))
    if (x & 0x7fff) > 0x7c00:
        return 0x7e00
    # Outside [-5, 5] the binary16 result is already determined.
    if value >= 5:
        return 0x7c00
    if value <= -5:
        return 0

    power = 10.0 ** value
    if power >= 65520:  # midpoint between 65504 and 65536
        return 0x7c00
    rounded = int.from_bytes(struct.pack('<e', power), 'little')
    return 0 if rounded < 0x0400 else rounded
