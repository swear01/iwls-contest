def f(x: int) -> int:
    dividend = x & 31
    divisor = (x >> 5) & 31
    return dividend // divisor if divisor else 31
