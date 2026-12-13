"""12-bit prefix-parity selection followed by a bitwise majority."""


def f(x: int) -> int:
    z = []
    parity = 0
    for i in range(12):
        parity ^= (x >> i) & 1
        source = 11 - i if parity else (i + 1) % 12
        z.append((x >> source) & 1)

    result = 0
    prior = 0
    for i, a in enumerate(z):
        b = z[(i + 2) % 12]
        majority = a if a == b else prior
        result |= majority << i
        prior ^= a
    return result
