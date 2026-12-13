"""A 13-wire butterfly with data-dependent switch controls."""


def f(x: int) -> int:
    key = (x ^ (x >> 9)) & 15
    word = x
    for stage, distance in enumerate((1, 2, 4, 8)):
        before = word
        control = (key >> stage) & 1
        for j in range(13 - distance):
            if j & distance:
                continue
            neighbor = (before >> (j ^ 1)) & 1
            if neighbor == control:
                k = j + distance
                if ((before >> j) ^ (before >> k)) & 1:
                    word ^= (1 << j) | (1 << k)
    return word
