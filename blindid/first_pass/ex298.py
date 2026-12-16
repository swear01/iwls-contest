"""Partial two-bit recurrence. Bit pairs are ordered low bit first."""


def _pair(a, b, c, d, e, f):
    """Predict the pair before orienting its two bits."""
    if not e:
        return a, b & (1 - (a | d)) if c else b
    if not d:
        return a, 1 - (a | b) if (c | f) else b
    u = (a | b | c) if c != f else a & (1 - b)
    return u, (1 - a) | (c & f & (1 - b))


def f(x: int) -> int:
    hi = x >> 12
    a, b, c = hi & 1, (hi >> 1) & 1, hi >> 2
    l = x & 1
    u, v = a ^ (b & c), b ^ (c & l)
    if b & c:
        u, v = v, u
    y = (u | (v << 1)) << 12

    # Fold a lone boundary bit into the high pair when possible.
    if hi == 4 or (hi == 5 and not l) or (hi == 6 and l):
        x = (x & 4095) | y

    for i in range(10, -1, -2):
        a, b, c, d, e, g = ((x >> (j % 15)) & 1 for j in range(i, i + 6))
        if i == 10 and x >> 14:
            if hi == 5:
                u, v = 1 - a, a | (1 - b)
            elif hi == 6:
                u, v = 1 - (a | b), a | (1 - b)
            elif l:
                u, v = a & (1 - b), 1 - (a & b)
            else:
                u, v = 1 - a, a & (1 - b)
        else:
            near = (y >> (i + 2)) & 3
            far = (y >> (i + 4)) & 3
            u, v = _pair(a, b, c, d, e, g | (far >> 1))
            if (near >> int(far == 3)) & 1:
                u, v = v, u
        y |= (u | (v << 1)) << i

    # A sparse input allows a wraparound swap from the low nibble.
    if hi != 7 and (x & 0xD50) == 0 and (y >> 12) in (1, 2):
        swap = l ^ ((x >> 3) & 1) if x & 4 else l & (x >> 1)
        if swap:
            y ^= 3 << 12
    return y
