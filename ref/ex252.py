"""Four unsigned 2-bit products accumulated exactly, scaled by 1/4, then encoded as E4M3."""


def f(x: int) -> int:
    dot = sum(((x >> i) & 3) * ((x >> (8 + i)) & 3) for i in range(0, 8, 2))
    if dot == 0:
        return 0

    k = dot.bit_length() - 1
    exponent = k - 2 + 7  # Divide by four, then apply the E4M3 bias.
    # The scaled significand is an exact dyadic value. round ties to even.
    significand = round(8 * dot / (1 << k))
    # Subtract the hidden bit. A rounded significand of 16 carries into the exponent.
    return (exponent << 3) + (significand - 8)
