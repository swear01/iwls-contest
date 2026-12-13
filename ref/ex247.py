"""Divide two finite-only E5M2 bytes with saturation and ties to even."""


def _units(mag: int) -> int:
    """Magnitude in units of the least subnormal (2**-16)."""
    exponent, fraction = divmod(mag, 4)
    return fraction if not exponent else (4 + fraction) << (exponent - 1)


def f(x: int) -> int:
    a, b = x & 127, (x >> 8) & 127
    sign = (x ^ (x >> 8)) & 128
    if a == 127 or b == 127 or a == b == 0:
        return 127
    if b == 0:
        return sign | 126

    # The exact quotient in subnormal units is num / den.
    num, den = _units(a) << 16, _units(b)
    lo, hi = 0, 126
    while lo < hi:
        mid = (lo + hi) // 2
        boundary = (_units(mid) + _units(mid + 1)) * den
        if 2 * num > boundary or (2 * num == boundary and mid & 1):
            lo = mid + 1
        else:
            hi = mid
    return sign | lo
