def f(x: int) -> int:
    """Unsigned 7-bit quotient, with all bits set on division by zero."""
    dividend = x & 0x7F
    divisor = x >> 7
    return dividend // divisor if divisor else 0x7F
