"""Two-term dot product of signed half-unit inputs, rounded once to E4M3."""


def _product(a: int, b: int) -> tuple[int, bool]:
    """Return the product in quarter units and preserve the sign of zero."""
    negative = bool((a ^ b) & 8)
    magnitude = (a & 7) * (b & 7)
    return (-magnitude if negative else magnitude), negative


def f(x: int) -> int:
    p, p_negative = _product(x & 15, (x >> 8) & 15)
    q, q_negative = _product((x >> 4) & 15, (x >> 12) & 15)
    total = p + q
    if total == 0:
        return 0x80 if p_negative and q_negative else 0

    # Normalize abs(total)/4 to a leading one and three fraction bits.
    magnitude = abs(total)
    leading = magnitude.bit_length() - 1
    exponent = leading - 2 + 7
    significand, remainder = divmod(magnitude << 3, 1 << leading)
    twice = 2 * remainder
    if twice > (1 << leading) or (twice == (1 << leading) and significand & 1):
        significand += 1

    # Addition carries a rounded significand of 16 into the next exponent.
    sign = 0x80 if total < 0 else 0
    return sign | ((exponent << 3) + (significand - 8))
