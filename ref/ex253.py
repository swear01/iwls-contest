"""Encode half the sum of eight unsigned two-bit lanes as FP8 E4M3."""


def f(x: int) -> int:
    total = sum((x >> shift) & 3 for shift in range(0, 16, 2))
    if total == 0:
        return 0

    # Dividing by two lowers the exponent by one without changing the fraction.
    leading = total.bit_length() - 1
    exponent = leading - 1 + 7
    unit = 1 << leading
    # The quotient is exact in binary. Python rounds ties to even.
    fraction = round(8 * (total - unit) / unit)
    return (exponent << 3) | fraction
