"""FP4 E2M1 multiply with FP8 E4M3FN accumulation, rounded to nearest even."""


def magnitude(code: int, fraction_bits: int) -> int:
    """Decode unsigned magnitude in units of the format's smallest subnormal."""
    exponent = code >> fraction_bits
    if exponent == 0:
        return code
    hidden = 1 << fraction_bits
    return (hidden | (code & (hidden - 1))) << (exponent - 1)


def f(x: int) -> int:
    a, b, c = x & 15, (x >> 4) & 15, x >> 8
    if (c & 127) == 127:
        return 0x7f

    # Each FP4 unit is 1/2, so a product unit equals 128 FP8 units of 1/512.
    product = magnitude(a & 7, 1) * magnitude(b & 7, 1) * 128
    addend = magnitude(c & 127, 3)
    negative_product = (a ^ b) & 8
    total = (-product if negative_product else product) + (-addend if c & 128 else addend)
    if total == 0:
        return 0x80 if negative_product and c == 0x80 else 0

    # Keep four significant bits, with fixed spacing for subnormals.
    value = abs(total)
    shift = max(0, value.bit_length() - 4)
    step = 1 << shift
    significand, remainder = divmod(value, step)
    if 2 * remainder > step or (2 * remainder == step and significand & 1):
        significand += 1
    # A carry out of the significand automatically advances the exponent.
    encoded = (shift << 3) + significand
    return (0x80 if total < 0 else 0) | min(encoded, 0x7e)
