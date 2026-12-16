"""Partial model for a seven-site ring. Bit 2*i is the low bit of site i."""

LOW = 0x1555
MASK = 0x3fff


def rotate(x, k):
    return ((x >> k) | (x << (14 - k))) & MASK


def fixed(x):
    a, b = x & LOW, (x >> 1) & LOW
    conflicts = (a & b) | ((a | b) & rotate(a, 2))
    return x == LOW or not conflicts


def special(x):
    """Return the exact response on the subdomains identified analytically."""
    if fixed(x):
        return x
    a, b = x & LOW, (x >> 1) & LOW
    if x.bit_count() == 2:
        # The only nontrivial two-bit excitations are 3, 11 and 21.
        for i in range(0, 14, 2):
            u = rotate(x, i)
            if u == 3:
                return rotate(3 | (3 << 6) | (3 << 8) | (3 << 12), 14-i)
            if u == 5:
                return rotate(3 | (1 << 2) | (1 << 4) | (3 << 6), 14-i)
            if u == 6:
                return rotate(LOW | (2 << 2), 14-i)
    if not b:
        # Runs of low bits. Mark the penultimate digit 3 and earlier ones 2.
        pair = a & rotate(a, 2)
        triple = pair & rotate(a, 4)
        four = triple & rotate(a, 6)
        if not four or a.bit_count() == 5:
            five = four & rotate(a, 8)
            return (a ^ triple ^ five) | ((pair ^ five) << 1)
    if a == LOW:
        # Short runs of digit 1 against a background of 3s.
        ones = LOW ^ b
        if not (ones & rotate(ones, 2) & rotate(ones, 4)):
            return (ones & rotate(b, 2)) | ((ones | rotate(ones, 2)) << 1)
    return None


# Largest signed Walsh correlations of each of the two output bits.
# Each term is (input parity mask, weight).
EVEN = (
    (0x05, 2964), (0x09, 1848), (0x03, 1696), (0x16, -1536),
    (0x26, -1204), (0x1b, 1160), (0x1d, -1132), (0x1f, -1092),
    (0x0a, 932), (0x0e, -928), (0x29, 916), (0x2f, -896),
    (0x59, -868), (0x53, 860), (0x7d, -852), (0x2a, 816),
    (0x36, 788), (0x5e, -772), (0x109, 760), (0x12, 740),
    (0x3d, -728), (0x85, 724), (0x25, 712), (0x20, -688),
    (0x51, 684), (0x3f, 680), (0x15a, 672), (0x39, -636),
    (0x01, 632), (0x6d, 628), (0x145, 616), (0x14d, 616),
)
ODD = (
    (0x01, 4018), (0x05, -2350), (0x06, 1930), (0x0d, -1610),
    (0x09, 1438), (0x15, -1390), (0x0a, 1246), (0x1a, -1242),
    (0x02, 1210), (0x12, 1178), (0x13, -1110), (0x25, -930),
    (0x59, 906), (0x3e, -870), (0x5e, -862), (0x22, 830),
    (0x18, 782), (0x64, 770), (0x655, 766), (0x1b, 758),
    (0x49, -750), (0x155, -730), (0x2a, 722), (0xb5, -698),
    (0x03, 690), (0x00, 682), (0x04, 682), (0x3f, 674),
    (0xbd, 674), (0x99, 670), (0x115, 650), (0x6d, -650),
)


def predict_bit(x, terms):
    score = sum(-w if (x & mask).bit_count() & 1 else w for mask, w in terms)
    return int(score < 0)


def normalize(x):
    # 023 -> 003 and 323 -> 303 in increasing site order.
    a, b = x & LOW, (x >> 1) & LOW
    previous_equal = rotate(LOW ^ a ^ b, 12)
    clear = previous_equal & (LOW ^ a) & rotate(a & b, 2)
    return x & ~(clear << 1)


def f(x: int) -> int:
    x = normalize(x)
    answer = special(x)
    if answer is not None:
        return answer
    out = 0
    for k in range(0, 14, 2):
        local = rotate(x, k)
        pair = predict_bit(local, EVEN) | (predict_bit(local, ODD) << 1)
        out |= pair << k
    return out
