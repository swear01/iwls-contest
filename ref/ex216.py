"""Cube a bfloat16 value, returning its bfloat16 encoding."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f
    if exponent == 255:
        return 0x7fc0 if fraction else x
    if exponent == 0:
        return sign  # Even the largest subnormal cubes to zero.

    # The exact cubed significand is cube / 2**21.
    cube = (128 + fraction) ** 3
    shift = cube.bit_length() - 8
    out_exp = 127 + 3 * (exponent - 127) + shift - 14
    significand, remainder = divmod(cube, 1 << shift)
    half = 1 << (shift - 1)
    if remainder > half or (remainder == half and significand & 1):
        significand += 1
    if significand == 256:
        significand = 128
        out_exp += 1

    if out_exp <= 0:
        return sign
    if out_exp >= 255:
        return sign | 0x7f80
    return sign | (out_exp << 7) | (significand - 128)
