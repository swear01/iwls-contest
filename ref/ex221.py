"""Binary16 exp2 with binary32 intermediate rounding and subnormal flush."""
import math
import struct


def f(x: int) -> int:
    value = struct.unpack('<e', x.to_bytes(2, 'little'))[0]
    if math.isnan(value):
        return 0x7e00
    if value < -14:
        return 0
    if value >= 16:
        return 0x7c00

    # Round to single precision before converting back to half.
    single = struct.unpack('<f', struct.pack('<f', 2.0 ** value))[0]
    return int.from_bytes(struct.pack('<e', single), 'little')
