"""Bfloat16 integer powers with shared slope classes and an alternating carry recurrence."""

import argparse
import heapq
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def tree(g, terms, inv=0):
    q = [(g.depth(y), y ^ inv) for y in terms if y != inv]
    if not q:
        return inv
    heapq.heapify(q)
    while len(q) > 1:
        v = g.OR(heapq.heappop(q)[1], heapq.heappop(q)[1])
        heapq.heappush(q, (g.depth(v), v))
    return q[0][1] ^ inv


def decode(g, x):
    if len(x) == 1:
        return [x[0] ^ 1, x[0]]
    k = len(x) // 2
    a = decode(g, x[:k])
    return [g.AND(p, q) for q in decode(g, x[k:]) for p in a]


def lut(g, x):
    n = 1 << len(x)
    full = (1 << n) - 1
    lib = {0: 0, full: 1}
    for j, v in enumerate(x):
        t = sum(1 << i for i in range(n) if i >> j & 1)
        lib[t], lib[full ^ t] = v, v ^ 1
    while len(lib) <= full:
        old = list(lib.items())
        for i, (a, p) in enumerate(old):
            for b, q in old[:i]:
                if a & b in lib:
                    continue
                v = g.AND(p, q)
                lib[a & b], lib[full ^ (a & b)] = v, v ^ 1
    return lib


def table(g, x, values, width, k=3):
    k = min(len(x), k)
    lib = lut(g, x[:k])
    w = 1 << k
    if k == len(x):
        return [
            lib[sum((v >> j & 1) << i for i, v in enumerate(values))]
            for j in range(width)
        ]
    dec = decode(g, x[k:])
    out = []
    for j in range(width):
        bins = defaultdict(list)
        for i, v in enumerate(dec):
            row = sum((values[w * i + l] >> j & 1) << l for l in range(w))
            bins[row].append(v)

        def choice(pol, bins=bins):
            terms = [
                g.AND(tree(g, ds), lib[r] ^ pol)
                for r, ds in bins.items()
                if lib[r] != pol
            ]
            return len(terms), sum(1 << g.depth(t) for t in terms), tree(g, terms) ^ pol

        out.append(min(choice(0), choice(1))[2])
    return out


def shapes(rows, mode):
    # Normalize differences before matching rows to compact slope classes.
    # One free binary correction per sample is fed into the carry input.
    groups = defaultdict(dict)
    w = len(rows[0])
    for i, row in enumerate(rows):
        for f in range(1 << w):
            y = [v - (f >> j & 1) for j, v in enumerate(row)]
            p = tuple(v - y[0] for v in y)
            if min(p) < 0:
                continue
            groups[p][i] = (y[0], f)

    def score(p, items):
        count = len(items)
        ones = sum(min(f.bit_count(), w - f.bit_count()) for _, f in items.values())
        cost = sum(v.bit_count() for v in p)
        return (count * 16 - mode * ones - cost, count, -cost)

    todo = set(range(len(rows)))
    result = []
    while todo:
        options = [
            (p, {i: c for i, c in group.items() if i in todo})
            for p, group in groups.items()
        ]
        p, group = max(
            ((p, ds) for p, ds in options if ds), key=lambda pair: score(*pair)
        )
        result.append((p, group))
        todo.difference_update(group)
    return result


def add(g, a, b, c, fast):
    prop = [g.OR(x, y) for x, y in zip(a, b)]
    gen = [g.AND(x, y) for x, y in zip(a, b)]
    out = []
    first = c
    for i, (x, y) in enumerate(zip(a, b)):
        if fast and i:
            c = tree(
                g,
                [tree(g, [v] + prop[k + 1 : i], 1) for k, v in enumerate(gen[:i])]
                + [tree(g, [first] + prop[:i], 1)],
            )
        z = g.AND(prop[i], gen[i] ^ 1)
        u = g.AND(z, c)
        out.append(g.AND(g.OR(z, c), u ^ 1))
        c = g.OR(gen[i], u)
    return out


def core(g, x, vals, k, mode, fast):
    w = 1 << k
    rows = [vals[i : i + w] for i in range(0, 128, w)]
    base = [0] * len(rows)
    fix = [0] * 128
    dec = decode(g, x[k:])
    terms = [[] for _ in range(7)]
    patterns = shapes(rows, mode)
    for p, group in patterns:
        for i, (a, f) in group.items():
            base[i] = a
            for j in range(w):
                fix[i * w + j] = f >> j & 1
        sel = tree(g, [dec[i] for i in group])
        for j, v in enumerate(table(g, x[:k], p, max(p).bit_length())):
            terms[j].append(g.AND(sel, v))
    d = [tree(g, t) for t in terms]
    a = table(g, x[k:], base, 7)
    c = table(g, x, fix, 1)[0]
    print(
        "shapes",
        len(patterns),
        "inputs",
        max(map(g.depth, a)),
        max(map(g.depth, d)),
        g.depth(c),
    )
    return add(g, a, d, c, fast)


def ge(g, x, t, y=1):
    for j, v in enumerate(x):
        y = (g.AND if t >> j & 1 else g.OR)(v, y)
    return y


def exponent(g, b):
    m, e, s = g.inputs[:7], g.inputs[7:15], g.inputs[15]
    nz = tree(g, m)
    nan = g.AND(g.AND_n(e), nz)
    if b == "ex214":
        # Clamp 381-2e-k where k is 0,1,2. Upper bits are ~[e+1+(k==2)] XOR 64.
        a = ge(g, m, 54)
        low = g.OR(e[6], e[7]) ^ 1
        normal = g.OR(
            g.AND(g.XOR(e[7], e[6]), g.AND_n([e[7]] + e[1:6]) ^ 1),
            g.AND(low, g.AND_n(e[:6])),
        )
        ov = g.OR(nan, g.AND(low, g.AND_n(e[:6]) ^ 1))
        edge = g.AND_n([e[7], e[6] ^ 1, g.AND_n(e[1:6]), e[0] ^ 1, nz ^ 1])
        out = [g.OR_n([ov, edge, g.AND(normal, g.OR(nz ^ 1, a))])]
        for j in range(7):
            c = a ^ 1 if not j else g.AND(g.OR(e[0], a), g.AND_n(e[1:j]))
            out.append(g.OR(ov, g.AND(normal, g.XOR(e[j], c) ^ int(j != 6))))
        return normal, nan, out + [0]
    inv = b == "ex218"
    a, b = ge(g, m, 34), ge(g, m, 76)
    low = ge(g, e, 84 if inv else 85, a if inv else 1) ^ 1
    stop = ge(g, e, 169, nz if inv else b)
    normal = g.OR(low, stop) ^ 1
    sat = g.OR(low, nan) if inv else stop
    # c[2] = floor((3*(e mod 4)+offset)/4), then
    # c[j+1] = floor((3*e[j]+c[j])/2). Encode c by its three cutpoints.
    if inv:
        p = g.OR(nz ^ 1, g.AND(a, b ^ 1))
        q = g.MUX(e[0], a ^ 1, g.OR(nz ^ 1, b))
        u = g.OR(g.OR(e[0], e[1]), nz)
        v = g.OR(e[1], g.AND(e[0], a))
        z = g.AND(e[1], g.OR(e[0], b))
    else:
        p = g.AND(a, b ^ 1)
        q = g.MUX(e[0], a, b ^ 1)
        u = g.OR(g.OR(e[0], e[1]), b)
        v = e[1]
        z = g.AND(g.AND(e[0], e[1]), a)
    raw = [g.XOR(e[0], p), g.XOR(e[1], q)]
    for bit in e[2:7]:
        raw.append(g.XOR(bit, g.OR(g.AND(u, v ^ 1), z)))
        u, v, z = g.OR(bit, v), g.AND(bit, u), g.AND(bit, z)
    exp = [g.OR(sat, g.AND(normal, y ^ inv)) for y in raw]
    top = g.OR(e[7], z)
    exp.append(g.OR(nan, top ^ 1) if inv else top)
    return normal, nan, exp + [g.AND(s, nan ^ 1)]


def phase(g, x, vals, degree, k, fast, zero):
    # Split radix at bit k. Jointly decode the low k exact bits and the
    # high signed discrepancy after truncating each projected input term.
    if zero:
        vals[0] = 0
    powers = {11: (1,), 12: (2,), 13: (0, 1), 14: (0, 1)}[degree]

    def proj(q):
        p = q - k
        return ([0] * max(0, p) + x[max(0, -p) :])[: 7 - k]

    projected = [proj(q) for q in powers]
    dif = [(v >> k) - sum((i << q) >> k for q in powers) for i, v in enumerate(vals)]
    packed = [(d << k) | (v & ((1 << k) - 1)) for d, v in zip(dif, vals)]
    raw = table(g, x, packed, 7, 2 if degree == 14 else 3)
    a = projected[0]
    b = raw[k:]
    if len(projected) > 1:
        # Carry-save compression allows the two projected powers to start
        # processing before the residual LUT is ready.
        p, q = projected
        a, b = [], [0]
        for i, j, r in zip(p, q, raw[k:]):
            andij = g.AND(i, j)
            xorij = g.AND(g.OR(i, j), andij ^ 1)
            c = g.AND(xorij, r)
            a.append(g.AND(g.OR(xorij, r), c ^ 1))
            b.append(g.OR(andij, c))
    return raw[:k] + add(g, a, b, 0, fast)


def echo(g, x, vals, step, mask):
    # Fold a shifted input into each truth column. This can eliminate
    # constant rows and lets one decoder serve both the raw and xor cases.
    ys = []
    for j in range(7):
        a = j - step
        if 0 <= a < len(x) and mask >> j & 1:
            col = [(v >> j & 1) ^ (i >> a & 1) for i, v in enumerate(vals)]
            ys.append(g.XOR(table(g, x, col, 1)[0], x[a]))
        else:
            ys.append(table(g, x, [v >> j & 1 for v in vals], 1)[0])
    return ys


def root(g, ref, k, mode, fast):
    # Split the radius at k low output bits. The remainder after the
    # quotient is taken against the input *after* discarding k+1 bits.
    m, e, s = g.inputs[:7], g.inputs[7:15], g.inputs[15]
    anye = tree(g, e)
    full = g.AND_n(e)
    nan = g.OR(g.AND(s, anye), g.AND(full, tree(g, m)))
    ov = g.OR(g.AND(s, anye), full)
    normal = g.AND_n([s ^ 1, anye, full ^ 1])
    expo = [g.XOR(e[j + 1], tree(g, e[: j + 1]) ^ 1) ^ int(j == 6) for j in range(7)]
    expo.append(g.AND(e[7], tree(g, e[:7])))
    tail = [g.OR(ov, g.AND(anye, v)) for v in expo] + [g.AND(s, anye ^ 1)]
    x = m + [e[0] ^ 1]
    vals = [ref(127 * 128 + (i % 128) - 128 * (i // 128)) % 128 for i in range(256)]
    packed = [
        (((i >> (k + 1)) - (y >> k)) << k) | (y & ((1 << k) - 1))
        for i, y in enumerate(vals)
    ]
    d = table(g, x, packed, 7, 3 if mode == 31 else 2)
    hi = add(g, [y ^ 1 for y in x[k + 1 :]], d[k:], 0, fast)
    mo = [g.AND(normal, y) for y in d[:k] + [v ^ 1 for v in hi]]
    mo[-1] = g.OR(mo[-1], nan)
    return mo + tail


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex213", "ex214", "ex216", "ex218"])
    ap.add_argument("out")
    ap.add_argument("--k", type=int, default=2, choices=[0, 1, 2, 3])
    ap.add_argument(
        "--mode",
        type=int,
        choices=[1, 4, 10, 11, 12, 13, 14, 21, 22, 23, 24, 31, 32],
        default=1,
        help="1/4 slope, 10 XOR, 11-14 projected sum, 21-24 zero-masked, 31/32 root",
    )
    ap.add_argument(
        "--mask", type=int, default=127, help="Fraction columns to predict in mode 10"
    )
    ap.add_argument(
        "--fast",
        action="store_true",
        help="Use parallel carries in arithmetic fraction cores",
    )
    args = ap.parse_args()
    g = AIG(16)
    ref = __import__(args.bench).f
    if args.bench == "ex213":
        if args.mode not in (31, 32):
            ap.error("ex213 uses mode 31 or 32")
        print(args.out, g.write(args.out, root(g, ref, args.k, args.mode, args.fast)))
        return
    inv = args.bench != "ex216"
    vals = [(ref(127 * 128 + i) - 127 * 128) * (1 - 2 * inv) - inv for i in range(128)]
    norm, nan, tail = exponent(g, args.bench)
    if args.mode >= 30:
        ap.error("modes 31 and 32 require ex213")
    if args.mode == 10:
        y = echo(g, g.inputs[:7], vals, args.k, args.mask)
    elif args.mode >= 11:
        zero = inv and args.mode >= 20
        if zero:
            norm = g.AND(norm, g.OR_n(g.inputs[:7]))
        y = phase(g, g.inputs[:7], vals, args.mode % 10 + 10, args.k, args.fast, zero)
    else:
        if args.k < 2:
            ap.error("slope mode needs k >= 2")
        y = core(g, g.inputs[:7], vals, args.k, args.mode, args.fast)
    mo = [g.AND(norm, x ^ inv) for x in y]
    mo[-1] = g.OR(mo[-1], nan)
    print(args.out, g.write(args.out, mo + tail), [g.depth(x) for x in tail])


if __name__ == "__main__":
    main()
