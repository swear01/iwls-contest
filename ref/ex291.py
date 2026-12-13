"""13-bit data-dependent shifts on a doubled word, followed by cyclic chi."""

WIDTH = 13
MASK = (1 << WIDTH) - 1


def f(x: int) -> int:
    lo = x & 15
    hi = x >> 9
    doubled = (x << WIDTH) | x

    def left(count: int) -> int:
        return ((doubled << count) >> WIDTH) & MASK

    right = (doubled >> hi) & MASK
    mixed = (left(lo) ^ right) | left(lo ^ hi)

    ring = (mixed << WIDTH) | mixed
    return (ring ^ (~(ring >> 1) & (ring >> 2))) & MASK
