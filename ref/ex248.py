"""Truncating floating-point remainder on two finite-only E5M2 bytes."""


def _units(magnitude: int) -> int:
    """Decode in units of the smallest positive subnormal."""
    exponent, fraction = divmod(magnitude, 4)
    if exponent == 0:
        return fraction
    return (4 + fraction) << (exponent - 1)


def _encode(units: int) -> int:
    if units < 4:
        return units
    shift = units.bit_length() - 3
    significand = units >> shift
    assert (significand << shift) == units
    return ((shift + 1) << 2) | (significand - 4)


def f(x: int) -> int:
    """Return fmod(low byte, high byte), including the sign of zero."""
    a = x & 0x7f
    b = (x >> 8) & 0x7f
    if a == 0x7f or b in (0, 0x7f):
        return 0x7f
    return (x & 0x80) | _encode(_units(a) % _units(b))
