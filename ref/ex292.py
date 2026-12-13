"""14-bit data-dependent rotation mixer followed by cyclic chi."""

MASK = (1 << 14) - 1


def f(x: int) -> int:
    lo = x & 15
    hi = x >> 10
    pair = (x << 14) | x

    # Extract from two copies only. At count 15 the outer bit is zero.
    left = ((pair << lo) >> 14) & MASK
    right = (pair >> hi) & MASK
    extra = ((pair << (lo ^ hi)) >> 14) & MASK
    z = (left ^ right) | extra

    next1 = ((z >> 1) | (z << 13)) & MASK
    next2 = ((z >> 2) | (z << 12)) & MASK
    return z ^ (~next1 & next2)
