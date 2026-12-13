"""Full-width product of two signed six-bit integers."""


def signed6(word: int) -> int:
    return word - 64 if word & 32 else word


def f(x: int) -> int:
    a = signed6(x & 63)
    b = signed6((x >> 6) & 63)
    return (a * b) & 0xfff
