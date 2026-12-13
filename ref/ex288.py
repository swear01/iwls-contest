"""A 15-wire, data-controlled butterfly network."""


def f(x: int) -> int:
    key = (x ^ (x >> 11)) & 15
    wires = [(x >> i) & 1 for i in range(15)]
    for stage, stride in enumerate((1, 2, 4, 8)):
        # Each switch reads the wires as they were at the start of the stage.
        before = wires.copy()
        direction = (key >> stage) & 1
        for base in range(0, 15, 2 * stride):
            for left in range(base, base + stride):
                right = left + stride
                if right == 15:
                    continue
                if stride == 1:
                    # Sort the pair, ascending for direction 0.
                    swap = before[left] ^ direction
                else:
                    swap = before[left ^ 1] ^ direction ^ 1
                if swap:
                    wires[left], wires[right] = before[right], before[left]
    return sum(bit << i for i, bit in enumerate(wires))
