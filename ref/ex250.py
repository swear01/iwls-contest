"""Two E2M1 products summed exactly and rounded once to E4M3."""


def _twice_value(nibble: int) -> int:
    """Decode in half units, including E2M1 subnormals."""
    exponent = (nibble >> 1) & 3
    fraction = nibble & 1
    magnitude = fraction if exponent == 0 else (2 + fraction) << (exponent - 1)
    return -magnitude if nibble & 8 else magnitude


def f(x: int) -> int:
    a, b, c, d = ((x >> shift) & 15 for shift in (0, 4, 8, 12))
    total = (_twice_value(a) * _twice_value(c)
             + _twice_value(b) * _twice_value(d))
    if total == 0:
        # Only the sum of two negative zeros yields negative zero.
        return 128 if (a ^ c) & (b ^ d) & 8 else 0

    # The exact sum is in quarter units. Every nonzero result is normal.
    magnitude = abs(total)
    top = magnitude.bit_length() - 1
    exponent = top - 2
    significand, remainder = divmod(magnitude << 3, 1 << top)
    halfway_test = 2 * remainder
    if halfway_test > (1 << top) or (halfway_test == (1 << top) and significand & 1):
        significand += 1

    # Addition carries a rounded significand of 16 into the next exponent.
    return (128 if total < 0 else 0) + ((exponent + 7) << 3) + (significand - 8)
