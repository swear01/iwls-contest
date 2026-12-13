"""Addition in an 8-bit format with one sign bit, five exponent bits and two fraction bits."""


def _units(byte: int) -> int:
    """Finite value in units of the smallest positive subnormal."""
    exponent, fraction = divmod(byte & 0x7f, 4)
    magnitude = (4 + fraction) << (exponent - 1) if exponent else fraction
    return -magnitude if byte & 0x80 else magnitude


def f(x: int) -> int:
    a, b = x & 0xff, x >> 8
    if (a & 0x7f) == 0x7f or (b & 0x7f) == 0x7f:
        return 0x7f

    total = _units(a) + _units(b)
    if total == 0:
        return a & b & 0x80
    sign = 0x80 if total < 0 else 0
    magnitude = abs(total)

    # Retain three significant bits and round to nearest, ties to even.
    shift = max(0, magnitude.bit_length() - 3)
    step = 1 << shift
    q, remainder = divmod(magnitude, step)
    if 2 * remainder > step or (2 * remainder == step and q & 1):
        q += 1
    # A carry to q = 8 advances the exponent automatically.
    return sign | min(4 * shift + q, 0x7e)
