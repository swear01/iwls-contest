def f(x: int) -> int:
    """Multiply the two unsigned 7-bit fields of a 14-bit input."""
    return (x & 0x7f) * ((x >> 7) & 0x7f)
