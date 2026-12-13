def f(x: int) -> int:
    """Return the full product of two packed unsigned 6-bit integers."""
    return (x & 63) * (x >> 6)
