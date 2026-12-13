"""Self-controlled butterfly shuffle of twelve bits."""


def _switch(a: int, b: int, reverse: bool) -> tuple[int, int]:
    # The first uniform pair controls the exchange. Two mixed pairs are equal.
    selector = b if a == 0b10 else a
    swap = selector == 0b11
    return (b, a) if swap ^ reverse else (a, b)


def f(x: int) -> int:
    control = (x ^ (x >> 8)) & 15

    # Normalize each adjacent pair, putting a single one in the high bit.
    lanes = []
    for i in range(0, 12, 2):
        pair = (x >> i) & 3
        lanes.append(2 if pair == 1 else pair)

    # Switch the two lanes within each nibble.
    for i in (0, 2, 4):
        lanes[i], lanes[i + 1] = _switch(lanes[i], lanes[i + 1], True)

    # Cross corresponding lanes of the first two nibbles. One result
    # goes to the middle output, the other crosses with the last nibble.
    out = 0
    for i in (0, 1):
        middle, rest = _switch(lanes[i], lanes[i + 2], bool(control & 4))
        low, high = _switch(rest, lanes[i + 4], (control & 8) == 0)
        for block, pair in enumerate((low, middle, high)):
            for j in (0, 1):
                position = (2 * i + j) ^ (control & 3)
                out |= ((pair >> j) & 1) << (4 * block + position)
    return out
