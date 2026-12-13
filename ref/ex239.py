"""Binary16 reciprocal cube root with input subnormals treated as zero."""


def _scaled(bits: int) -> int:
    """Value of a positive normal binary16 number in units of 2**-24."""
    return (1024 + (bits & 0x3ff)) << ((bits >> 10) - 1)


def f(x: int) -> int:
    sign = x & 0x8000
    magnitude = x & 0x7fff
    if magnitude < 0x0400:
        return sign | 0x7c00
    if magnitude == 0x7c00:
        return sign
    if magnitude > 0x7c00:
        return 0x7e00

    # All normal inputs give normal results. Search in increasing value order.
    a = _scaled(magnitude)
    lo, hi = 0x0400, 0x7bff
    while lo < hi:
        i = (lo + hi) // 2
        # The midpoint is b / 2**25. Compare |x| * midpoint**3 with 1
        # exactly, selecting the even encoding in case of a tie.
        b = _scaled(i) + _scaled(i + 1)
        product = a * b**3
        if product < 1 << 99 or (product == 1 << 99 and i & 1):
            lo = i + 1
        else:
            hi = i
    return sign | lo
