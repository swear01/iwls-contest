"""Unsigned 4-bit quotient with an all-ones result for division by zero."""


def f(x: int) -> int:
    dividend = x & 0xF
    divisor = (x >> 4) & 0xF
    return dividend // divisor if divisor else 0xF
