"""Multiply two signed seven-bit words and encode their full product."""


def signed7(word: int) -> int:
    return word - 128 if word & 64 else word


def f(x: int) -> int:
    a = signed7(x & 0x7f)
    b = signed7((x >> 7) & 0x7f)
    return (a * b) & 0x3fff
