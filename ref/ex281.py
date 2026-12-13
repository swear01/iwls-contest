"""Two stages of prefix-parity-controlled bit selection on a 13-bit word."""

WIDTH = 13


def f(x: int) -> int:
    z = 0
    parity = 0
    for i in range(WIDTH):
        parity ^= (x >> i) & 1
        source = WIDTH - 1 - i if parity else (i + 1) % WIDTH
        z |= ((x >> source) & 1) << i

    y = 0
    parity = 0
    for i in range(WIDTH):
        parity ^= (z >> i) & 1
        source = (i + 2) % WIDTH if parity else i
        y |= ((z >> source) & 1) << i
    return y
