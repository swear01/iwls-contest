"""Cube a binary16 value, round once, and flush subnormal results."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 10) & 31
    fraction = x & 1023
    if exponent == 31:
        return 0x7e00 if fraction else x
    if exponent == 0:
        return sign  # Even the largest subnormal cubes to below half an ulp at zero.

    # Exact magnitude is cube * 2**scale.
    cube = (1024 + fraction) ** 3
    scale = 3 * (exponent - 25)
    # Keep 11 significant bits, with a minimum spacing of 2**-24.
    shift = max(cube.bit_length() - 11, -24 - scale)
    significand, remainder = divmod(cube, 1 << shift)
    half = 1 << (shift - 1)
    if remainder > half or (remainder == half and significand & 1):
        significand += 1

    if significand < 1024:
        return sign
    biased = scale + shift + 25
    # Addition carries a rounded significand of 2048 into the next exponent.
    magnitude = (biased << 10) + (significand - 1024)
    return sign | min(magnitude, 0x7c00)
