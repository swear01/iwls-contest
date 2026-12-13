"""Two prefix-parity passes on a 15-bit word, with a rotation between them."""

WIDTH = 15


def f(x: int) -> int:
    # Select the forward or reflected input using parity of earlier input bits.
    z = 0
    parity = 0
    for i in range(WIDTH):
        source = (-i) % WIDTH if parity else i
        z |= ((x >> source) & 1) << i
        parity ^= (x >> i) & 1

    # Rotate right by one, then take a bitwise majority with the lookahead
    # bit and the parity of the preceding bits of the rotated word.
    r = (z >> 1) | ((z & 1) << (WIDTH - 1))
    y = 0
    parity = 0
    for i in range(WIDTH):
        current = (r >> i) & 1
        ahead = (r >> ((i + 2) % WIDTH)) & 1
        bit = current if current == ahead else parity
        y |= bit << i
        parity ^= current
    return y
