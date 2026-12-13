"""XOR-controlled butterfly on the weights of seven adjacent bit pairs."""


def f(x: int) -> int:
    control = (x ^ (x >> 10)) & 15
    weights = [((x >> (2 * i)) & 3).bit_count() for i in range(7)]

    for stage, stride in enumerate((1, 2, 4), start=1):
        direction = (control >> stage) & 1
        for i in range(7):
            j = i ^ stride
            if j <= i or j >= 7:
                continue
            a, b = weights[i], weights[j]
            # The lower wire gets the smaller weight if this bit is set.
            if direction ^ (a & 1):
                weights[i], weights[j] = min(a, b), max(a, b)
            else:
                weights[i], weights[j] = max(a, b), min(a, b)

    codes = (0, 1 if control & 1 else 2, 3)
    return sum(codes[w] << (2 * i) for i, w in enumerate(weights))
