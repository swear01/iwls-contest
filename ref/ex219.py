"""Reciprocal cube root of a bfloat16 bit pattern, rounded to nearest."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 7) & 0xff
    fraction = x & 0x7f

    if exponent == 0:  # Treat subnormals as signed zero.
        return sign | 0x7f80
    if exponent == 255:
        return 0x7fc0 if fraction else sign

    # |x| = (m / 128) * 2**(exponent - 127).
    # Choose q so 2**q <= |x|**(-1/3) <= 2**(q+1).
    m = 128 + fraction
    q = (127 - exponent - 1) // 3
    r = 127 - exponent - 3 * q  # 1, 2 or 3

    # In units of 2**(q-7), the target significand t satisfies
    # m * (2*t)**3 = 2**(31+r). Compare with each midpoint exactly.
    target = 1 << (31 + r)
    lo, hi = 128, 256
    while lo < hi:
        k = (lo + hi) // 2
        if m * (2 * k + 1)**3 < target:
            lo = k + 1
        else:
            hi = k

    # A rounded significand of 256 carries into the next exponent.
    return sign | (((q + 127) << 7) + (lo - 128))
