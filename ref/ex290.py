"""A data-dependent 12-bit mixer followed by a cyclic chi layer."""

MASK = 0xfff


def f(x: int) -> int:
    a = x & 15
    h = x >> 8
    pair = (x << 12) | x

    # Take 12-bit slices after shifting two adjacent copies of x.
    # Counts above 12 deliberately shift in zeros.
    left = (pair << a) >> 12
    right = pair >> h
    cross = (pair << (a ^ h)) >> 12
    q = ((left ^ right) | cross) & MASK

    cyclic = (q << 12) | q
    return q ^ (~(cyclic >> 1) & (cyclic >> 2) & MASK)
