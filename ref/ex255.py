def f(x: int) -> int:
    """Return the full product of the two unsigned nibbles in x."""
    return (x & 0xF) * ((x >> 4) & 0xF)
