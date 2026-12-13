"""Binary16 square with flushed subnormal results and a canonical NaN."""


def f(x: int) -> int:
    # Squaring discards the sign, including for zero and infinity.
    exponent = (x >> 10) & 31
    fraction = x & 1023
    if exponent == 31 and fraction:
        return 0x7E00
    if exponent >= 23:  # |x| >= 256
        return 0x7C00
    if exponent < 8:  # |x| < 2**-7
        return 0

    # The product has 20 fractional bits and lies in [1, 4).
    product = (1024 + fraction) ** 2
    normalize = int(product >= 2 << 20)
    result_exponent = 2 * exponent - 15 + normalize
    unit = 1 << (10 + normalize)
    significand, remainder = divmod(product, unit)
    if 2 * remainder > unit or (2 * remainder == unit and significand & 1):
        significand += 1
    return (result_exponent << 10) + (significand - 1024)
