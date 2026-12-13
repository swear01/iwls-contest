"""Data-dependent rotations followed by a cyclic 15-bit chi transform."""

WIDTH = 15
MASK = (1 << WIDTH) - 1


def rol(word: int, distance: int) -> int:
    distance %= WIDTH
    return ((word << distance) | (word >> (WIDTH - distance))) & MASK


def f(x: int) -> int:
    low = x & 15
    high = x >> 11
    z = (rol(x, low) ^ rol(x, -high)) | rol(x, low ^ high)
    return z ^ (~rol(z, -1) & rol(z, -2))
