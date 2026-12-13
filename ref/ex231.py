"""Binary16 reciprocal with subnormal inputs and outputs flushed to signed zero."""


def f(x: int) -> int:
    sign = x & 0x8000
    exponent = (x >> 10) & 31
    fraction = x & 1023
    if exponent == 31:
        return 0x7e00 if fraction else sign
    if exponent == 0:
        return sign | 0x7c00

    # 1.0 reciprocates exactly. Other significands require a left shift
    # and a corresponding decrement of the result exponent.
    out_exp = 30 - exponent
    if not fraction:
        return sign | (out_exp << 10)
    out_exp -= 1
    if out_exp <= 0:
        return sign

    divisor = 1024 + fraction
    significand, remainder = divmod(1 << 21, divisor)
    if 2 * remainder > divisor or (2 * remainder == divisor and significand & 1):
        significand += 1
    return sign | (out_exp << 10) | (significand - 1024)
