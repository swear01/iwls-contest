"""14-bit parity-controlled selection followed by a majority operation."""


def f(x: int) -> int:
    # Select from x[i] or x[-i mod 14] using the parity below i.
    selected = []
    parity = 0
    for i in range(14):
        index = (-i) % 14 if parity else i
        selected.append((x >> index) & 1)
        parity ^= (x >> i) & 1

    # At position j, parity is the XOR of selected[1] through selected[j].
    result = 0
    parity = 0
    for j in range(14):
        u = selected[(j + 1) % 14]
        v = selected[(j + 3) % 14]
        result |= ((u & v) | ((u ^ v) & parity)) << j
        parity ^= u
    return result
