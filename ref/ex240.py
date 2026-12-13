"""Saturating FP8 E4M3FN addition with round-to-nearest, ties-to-even."""


def _units(byte: int) -> int:
    """Decode a finite operand in units of the smallest subnormal, 2**-9."""
    exponent = (byte >> 3) & 15
    fraction = byte & 7
    magnitude = ((8 + fraction) << (exponent - 1)) if exponent else fraction
    return -magnitude if byte & 0x80 else magnitude


def f(x: int) -> int:
    a, b = x & 0xff, x >> 8
    if (a & 0x7f) == 0x7f or (b & 0x7f) == 0x7f:
        return 0x7f

    total = _units(a) + _units(b)
    if total == 0:
        return a & b & 0x80

    magnitude = abs(total)
    shift = max(0, magnitude.bit_length() - 4)
    step = 1 << shift
    significand, remainder = divmod(magnitude, step)
    if 2 * remainder > step or (2 * remainder == step and significand & 1):
        significand += 1

    # The implicit leading bit adds one to the stored exponent. A carry
    # from rounding rolls into the next exponent by the same addition.
    code = (shift << 3) + significand
    code = min(code, 0x7e)
    return code | (0x80 if total < 0 else 0)
