"""Integer interpolation and exact residual correction for unary float AIGs."""
from fpexp2_aig import embed_table
from intarith import BitHeap


def line(row, shift, precision):
    """Minimise the spread, then choose an intercept covering the most samples."""
    if len(row) == 1:
        return row[0][1] << precision, 0
    unit = 1 << precision

    def span(s):
        z = [(y << (precision + shift)) - s * x for x, y in row]
        return max(z) - min(z)

    # Width of the required intercept interval is convex in the slope.
    left, right = 0, 1 << (precision + 2)
    while left < right:
        mid = (left + right) // 2
        if span(mid) <= span(mid + 1):
            right = mid
        else:
            left = mid + 1
    slope = left
    low = sorted(y * unit - ((slope * x) >> shift) for x, y in row)
    start = best = 0
    for end, b in enumerate(low):
        while b - low[start] >= unit:
            start += 1
        if end - start + 1 > best:
            best, base = end - start + 1, b
    return base, slope


def rom(g, address, words, width):
    cols = [sum(((word >> j) & 1) << i for i, word in enumerate(words))
            for j in range(width)]
    return embed_table(g, cols, len(address), address)


def interpolate(circuit, table, addr, lo, shift, prec, width, adder):
    """Evaluate (base + floor(slope * lo / 2**shift)) >> prec in one heap."""
    g, ar = circuit.g, circuit.ar
    sw = max(s for _, s in table).bit_length()
    words = [(b << sw) | s for b, s in table]
    coeff = rom(g, addr, words, sw + width + prec)
    slope, base = coeff[:sw], coeff[sw:]
    heap = BitHeap(ar, width + prec + shift)
    for i, a in enumerate(lo):
        for j, b in enumerate(slope):
            heap.add(g.AND(a, b), i + j)
    for j, b in enumerate(base):
        heap.add(b, j + shift)
    heap.compress("tdm")
    return heap.finish(adder)[prec + shift:]


def correct_bits(g, bits, inputs, fixes):
    """Decode the sparse input exceptions once and share them across output bits."""
    errors = [(g.AND_n([b ^ 1 ^ ((key >> i) & 1) for i, b in enumerate(inputs)]), diff)
              for key, diff in fixes.items()]
    return [g.XOR(bit, g.OR_n(hit for hit, diff in errors if (diff >> j) & 1))
            for j, bit in enumerate(bits)]


def verify(g, out, values):
    for j, col in enumerate(g.simulate(out)):
        if any((v >> j ^ col >> x) & 1 for x, v in enumerate(values)):
            raise ValueError(f"output {j} failed full-domain simulation")
