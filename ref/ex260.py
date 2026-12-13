"""Full-width product of two packed signed four-bit integers."""


def signed4(n: int) -> int:
    return (n & 7) - (n & 8)


def f(x: int) -> int:
    a = signed4(x)
    b = signed4(x >> 4)
    return (a * b) & 0xff
