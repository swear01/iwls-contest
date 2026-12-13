"""Cube root on bfloat16, flushing subnormal inputs to signed zero."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 255
    fraction = x & 127
    if exponent == 0:
        return sign
    if exponent == 255:
        return 0x7fc0 if fraction else x

    power, residue = divmod(exponent - 127, 3)
    # In units of the output's last place, the exact root is cbrt(target).
    target = (128 + fraction) << (14 + residue)
    lo, hi = 128, 256
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 <= target:
            lo = mid
        else:
            hi = mid
    # The midpoint cube has an odd numerator over 8, so ties are impossible.
    rounded = lo + (8 * target > (2 * lo + 1)**3)
    return sign | (((power + 127) << 7) + rounded - 128)
