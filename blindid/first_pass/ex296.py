"""Partial model of the two-bit digit transform, with a three-digit window."""


def emit(q, h, d):
    """Predict d's image given the next two higher input digits q,h."""
    a, b = d & 1, d >> 1
    if not q & 1 or (q == 1 and not h):
        if not h & 1:
            return d
        return 2 if a else b | (h >> 1)
    if (q, h) in ((1, 1), (3, 2)):
        return 1 if a else 3 * b
    if q == 1:
        if h == 2:
            return 2 * (1 - b) if a else 1
        return 2 - a
    if h == 0:
        return 1 if a else d
    if h == 1:
        return 2 if a else 1 - b
    return 3 * (1 - b) if a else 1


def exchange(q, h, d):
    """Estimate the feedback bit from the low three digits."""
    if not q & 1 or (q == 1 and not h):
        return (d == 3) if not h & 1 else (h == 1 and d & 1)
    if q == 1:
        return (h == 1 and d == 0) or (h == 2 and d == 1)
    return (h == 2 and d == 2) or (h == 3 and d == 1)


def boosted(d):
    return 3 if d == 2 else emit(0, 1, d)


def boundary(digits, out, low, parity):
    """Apply corrections at the high end when input bit 12 is set."""
    top, d, e = digits[5], digits[4], digits[3]
    if top == 3:
        if not low and d != 3:
            out[4] = emit(0, 3, d)
            if d != 1:
                out[3] = emit(1, 2, e)
            return
        # A leading run of ones clears whole pairs.
        i = 4
        while i >= 0 and digits[i] == 3:
            out[i] = 0
            i -= 1
        if i >= 0:
            out[i] = 2 | (digits[i] & 1)
        if i >= 1:
            t = digits[i-1]
            out[i-1] = boosted(t) if digits[i] == 1 else t
    elif top in (1, 2) and not parity:
        out[4] = boosted(d) if top == 1 else emit(0, 1, d)
        if d == 0 or (d == 2 and top == 2):
            out[3] = emit(3, 0, e)
        elif d == 1:
            out[3] = boosted(e)
        elif d == 2:
            out[3] = emit(0, 1, e)
        elif top == 1:
            out[3] = emit(3, 3, e)
        else:
            out[3] = 3 if not e & 1 else e - 1


def f(x: int) -> int:
    digits = [(x >> i) & 3 for i in range(0, 12, 2)]
    top, flag, low = digits[5], x >> 12, x & 1
    a, b = top & 1, top >> 1
    parity = a ^ (low if flag else b)
    if not parity:
        high = 3 * (a ^ (b & flag))
    else:
        high = 2 - a
        # Only apply the exchange formula when a gap isolates the low digits.
        gap = top != 3 and digits[4] == 0 and not digits[3] & 1
        if gap and exchange(digits[2], digits[1], digits[0]):
            high ^= 3

    out = [emit(digits[i+2], digits[i+1], digits[i]) for i in range(4)]
    out.extend([emit(0, top, digits[4]), high])
    if flag:
        boundary(digits, out, low, parity)
    return sum(value << (2*i) for i, value in enumerate(out))
