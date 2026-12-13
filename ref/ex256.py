def f(x: int) -> int:
    """Return the full unsigned product of the two 5-bit input words."""
    return (x & 31) * ((x >> 5) & 31)
