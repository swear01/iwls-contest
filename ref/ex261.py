"""Full-width product of two packed 5-bit two's-complement integers."""


def f(x: int) -> int:
    a = ((x & 31) ^ 16) - 16
    b = (((x >> 5) & 31) ^ 16) - 16
    return (a * b) & 1023
