"""Unsigned six-bit division with an all-ones result for division by zero."""


def f(x: int) -> int:
    dividend = x & 63
    divisor = (x >> 6) & 63
    return dividend // divisor if divisor else 63
