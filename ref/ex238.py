"""Binary16 reciprocal cube with signed flush-to-zero and canonical NaNs."""


def f(x: int) -> int:
    sign = x & 0x8000
    exp = (x >> 10) & 31
    frac = x & 1023
    if exp == 31:
        return 0x7e00 if frac else sign
    if exp == 0:
        # Every nonzero subnormal also overflows when reciprocally cubed.
        return sign | 0x7c00

    # |x| = (1024 + frac) * 2**(exp - 25)
    den = (1024 + frac) ** 3
    power = 75 - 3 * exp
    # floor(log2(2**power / den)), using ceil(log2(den)).
    exponent = power - (den - 1).bit_length()
    if exponent < -14:
        return sign
    if exponent > 15:
        return sign | 0x7c00

    # Round the normalized significand to 11 bits, nearest with ties to even.
    sig, rem = divmod(1 << (power - exponent + 10), den)
    if 2 * rem > den or (2 * rem == den and sig & 1):
        sig += 1
    # Addition allows a rounded significand of 2048 to carry into the exponent.
    return sign | (((exponent + 15) << 10) + sig - 1024)
