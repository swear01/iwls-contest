#!/usr/bin/env python3
"""Generate rounded cube-root AIGs with calibrated, truncated partial products.

Use --arch reuse --bits 6 --prec 9 --drop 4 for ex237, or
--arch fused --fast --bits 3 on BF16 for three parallel shallow banks.
Run in the experiment directory. Table synthesis invokes ABC on PATH.
"""

import argparse
import heapq
import importlib
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def table(g, addr, values, width):
    """Use ABC to factor multi-output coefficient or exponent functions."""
    n = len(addr)
    assert len(values) == (1 << n)
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        tt = Path(tmp) / "in.truth"
        aig = Path(tmp) / "out.aig"
        tt.write_text(
            "".join(
                "".join(str((v >> j) & 1) for v in values[::-1]) + "\n"
                for j in range(width)
            )
        )
        cmd = f"read_truth -xf {tt}; collapse; sop; fx; strash; dc2; write_aiger {aig}"
        subprocess.run(["abc", "-q", cmd], check=True)
        with aig.open("rb") as stream:
            head = stream.readline().split()
            assert int(head[2]) == n and int(head[4]) == width
            outputs = [int(stream.readline()) for _ in range(width)]
            data = iter(stream.read())

            def delta():
                result = shift = 0
                while True:
                    b = next(data)
                    result |= (b & 127) << shift
                    if b < 128:
                        return result
                    shift += 7

            lits = [0] + addr

            def lit(x):
                return lits[x >> 1] ^ (x & 1)

            for i in range(int(head[5])):
                a = len(lits) * 2 - delta()
                b = a - delta()
                lits.append(g.AND(lit(a), lit(b)))
            return list(map(lit, outputs))


def product(a, x, drop):
    """Quantize each partial product row before summing."""
    return sum((a << j) >> drop for j in range(x.bit_length()) if x >> j & 1)


def calibrate(row, prec, drop):
    """Sweep offsets by exact interval overlap for each plausible slope."""
    scale = 1 << (prec - drop)

    def trial(a):
        offsets = [(v * scale - product(a, i, drop)) for i, v in enumerate(row)]
        events = Counter(offsets)
        events.subtract(x + scale for x in offsets)
        best = count = 0
        for b in sorted(events):
            count += events[b]
            if count > best:
                best, bias = count, b
        err = [((x - bias + scale - 1) // scale) for x in offsets]
        return max(1, max(map(abs, err))), len(row) - best, a.bit_count(), a, bias, err

    delta = row[-1] - row[0]
    return min(
        trial(a)
        for a in range(
            max(0, ((delta - 2) << prec) // (len(row) - 1)),
            ((delta + 2) << prec) // (len(row) - 1) + 2,
        )
    )


def sum_bits(g, cols, compact=False):
    carry = 0
    out = []
    for col, nxt in zip(cols, cols[1:] + [[]]):
        col.append(carry)
        while len(col) >= 3:
            col.sort(key=g.depth, reverse=True)
            a, b, c = (col.pop() for _ in range(3))
            if compact:
                both = g.AND(a, b)
                ab = g.AND(g.OR(a, b), both ^ 1)
                pc = g.AND(ab, c)
                nxt.append(g.OR(both, pc))
                col.append(g.AND(g.OR(ab, c), pc ^ 1))
            else:
                ab = g.XOR(a, b)
                nxt.append(g.MUX(ab, c, a))
                col.append(g.XOR(ab, c))
        if len(col) == 2:
            out.append(g.XOR(*col))
            carry = g.AND(*col)
        else:
            out.append(col[0])
            carry = 0
    return out


def exponent(g, e, nz, inf, zero, reciprocal, fast, all_m, unary, fuse=False):
    """Divide by three with shared prefix residues and bias carry predicates."""
    x = [v ^ reciprocal for v in e]
    E = len(x)
    bias = (1 << (E - 1)) - 1
    cache = {}

    def rem(i, j):
        if (i, j) not in cache:
            if i == j:
                t = [1, 0, 0]
            elif j - i == 1:
                t = [x[i] ^ 1, x[i], 0]
            else:
                k = (j + i) // 2 if fast else i + 1
                hi, lo = rem(k, j), rem(i, k)
                t = [
                    g.OR_n(
                        [
                            g.AND(a, lo[(r - (u << (k - i))) % 3])
                            for u, a in enumerate(hi)
                        ]
                    )
                    for r in range(3)
                ]
            cache[i, j] = t
        return cache[i, j]

    def low_fn(v):
        h = v >> 2 & 3
        l = v & 3
        a = ((h % 3) * 4 + l) + 2 * bias - (2 if reciprocal else 0) + (v >> 4 == 0)
        return (a // 3) & 3

    addr = x[:2] + rem(2, E)[1:] + [nz if reciprocal else all_m ^ 1]
    if fuse:
        normal = g.OR(inf, zero) ^ 1
        special1 = g.OR(zero, g.AND(inf, nz)) if reciprocal else inf
        valid = g.AND(inf, nz ^ 1) ^ 1 if reciprocal else zero ^ 1
    if unary:
        # Thermometer code for (low two bits + rounding carry).
        u, v = x[:2]
        c = nz ^ 1 if reciprocal else all_m
        p, t = g.AND(u, c), g.OR(u, c)
        ge = [1, g.OR(v, t), g.OR(v, p), g.AND(v, t), g.AND(v, p), 0]
        q = []
        for j in range(2):
            terms = []
            for h, sel in enumerate(rem(2, E)):
                values = [
                    ((4 * h + z + 2 * bias - 2 * reciprocal) // 3 >> j) & 1
                    for z in range(5)
                ]
                runs = [
                    k
                    for k in range(6)
                    if ([0] + values + [0])[k] != ([0] + values + [0])[k + 1]
                ]
                hit = g.OR_n(
                    [g.AND(ge[l], ge[r] ^ 1) for l, r in zip(runs[::2], runs[1::2])]
                )
                terms.append(g.AND(sel, hit))
            if fuse:
                terms.append(special1)
            q.append(g.OR_n(terms))
    else:
        q = table(g, addr, [low_fn(i) for i in range(1 << len(addr))], 2)
    for j in range(2, E):
        h = rem(j + 1, E)
        a, b, c = (h[(u - (2 * bias >> (j + 1))) % 3] for u in range(3))
        carry = g.OR_n(
            (x[2:j] + [g.AND_n([x[0], x[1], nz ^ 1])])
            if reciprocal
            else x[1:j] + [g.AND(x[0], all_m)]
        )
        terms = [g.AND(a, g.AND(x[j], carry)), g.AND(c, g.OR(x[j], carry) ^ 1), b]
        if fuse:
            terms.append(special1)
        q.append(g.OR_n(terms))
    special1, special0 = (
        (g.OR(zero, g.AND(inf, nz)), inf) if reciprocal else (inf, zero)
    )
    out = [g.OR(special1, g.AND(v, special0 ^ 1)) for v in q]
    r = [
        rem(0, E)[(((2 * bias + 1) - bias - t) if reciprocal else (t + bias)) % 3]
        for t in range(3)
    ]
    if fuse:
        out = [g.AND(v, valid) for v in q]
        left = rem(4, 8)
        right = rem(0, 4)
        r[2] = g.OR(
            g.OR(g.AND(left[1], right[2]), g.AND(left[2], right[1])),
            g.AND(normal, g.AND(left[0], right[0])),
        )
    return out, r


def dictionary(g, m, r, values, bits):
    """Encode steps relative to each block's origin by dictionary index."""
    size = 1 << bits
    M = len(m)
    rows = [values[i : i + size] for i in range(0, len(values), size)]
    deltas = [tuple(a - row[0] for a in row) for row in rows]
    codes = sorted(set(deltas))
    w = (len(codes) - 1).bit_length()
    coeff = [(row[0] << w) | codes.index(delta) for row, delta in zip(rows, deltas)]
    bp = table(g, m[bits:] + r[1:], coeff + coeff[-(len(rows) // 3) :], M + w)
    start = len(g.nodes)
    dw = max(max(d) for d in codes).bit_length()
    data = [v for d in codes for v in d]
    data += [0] * ((size << w) - len(data))
    d = table(g, m[:bits] + bp[:w], data, dw)
    print("patterns", len(codes), "decode", len(g.nodes) - start, end=" ")
    return sum_bits(g, [[v] + d[i : i + 1] for i, v in enumerate(bp[w:])])


def parallel(g, m, r, values, gray):
    """Joint synthesis of the three banks, optionally in Gray code."""
    M = len(m)
    n = 1 << M
    mask = n - 1

    def encode(x):
        x &= mask
        return x ^ (x >> 1) if gray else x

    data = [
        sum(encode(values[i + k * n]) << (k * M) for k in range(3)) for i in range(n)
    ]
    core = table(g, m, data, 3 * M)
    y = [g.OR_n([g.AND(t, a) for t, a in zip(r, core[j::M])]) for j in range(M)]
    if gray:
        y = [g.XOR_n(y[i:]) for i in range(M)]
    return y


def shared(g, addr, classes, values, width):
    """Extract common subsets across coefficients of one-hot row selectors."""
    from itertools import combinations

    dec = [
        g.AND_n([x ^ (1 - (i >> j & 1)) for j, x in enumerate(addr)])
        for i in range(1 << len(addr))
    ]
    rows = [g.AND(c, x) for c in classes for x in dec]
    invert = sum(
        (sum(v >> j & 1 for v in values) * 2 > len(values)) << j for j in range(width)
    )
    masks = [v ^ invert for v in values]
    heap = []

    def offer(i, j):
        w = (masks[i] & masks[j]).bit_count()
        if w >= 2:
            heapq.heappush(heap, (-w, max(g.depth(rows[i]), g.depth(rows[j])), i, j))

    for i, j in combinations(range(len(rows)), 2):
        offer(i, j)
    while heap:
        w, _, i, j = heapq.heappop(heap)
        common = masks[i] & masks[j]
        if common.bit_count() != -w:
            offer(i, j)
            continue
        masks[i] ^= common
        masks[j] ^= common
        masks.append(common)
        rows.append(g.OR(rows[i], rows[j]))
        for k in range(len(rows) - 1):
            offer(k, len(rows) - 1)
    return [
        g.OR_n([x for x, mask in zip(rows, masks) if mask >> j & 1]) ^ (invert >> j & 1)
        for j in range(width)
    ]


def tiny(g, pins):
    """Enumerate minimal depth three-input truth tables."""
    lits = {0: 0, 255: 1}
    for x, mask in zip(pins, (170, 204, 240)):
        lits[mask] = x
        lits[255 ^ mask] = x ^ 1
    while len(lits) < 256:
        keys = list(lits)
        for i, a in enumerate(keys):
            for b in keys[:i]:
                v = a & b
                if v not in lits:
                    lits[v] = g.AND(lits[a], lits[b])
                    lits[v ^ 255] = lits[v] ^ 1
    return lits


def merge(g, items):
    heap = [(g.depth(v), v) for v in items if v]
    heapq.heapify(heap)
    while len(heap) > 1:
        v = g.OR(heapq.heappop(heap)[1], heapq.heappop(heap)[1])
        heapq.heappush(heap, (g.depth(v), v))
    return heap[0][1] if heap else 0


def decode(g, addr):
    return [
        g.AND_n([x ^ (1 - (i >> j & 1)) for j, x in enumerate(addr)])
        for i in range(1 << len(addr))
    ]


def split(g, m, r, values, reciprocal, normal, nan, bits):
    """Gate decoded high addresses and merge repeated low-address masks."""
    lo = decode(g, m[:bits])
    direct = tiny(g, m[:bits]) if normal == 1 and bits == 3 else {}
    hi = [g.AND(normal, x) for x in decode(g, m[bits:])]
    n = len(lo) * len(hi)

    def bank(k, j):
        groups = {}
        for i, h in enumerate(hi):
            mask = sum(
                (((values[k * n + i * len(lo) + t] >> j) ^ reciprocal) & 1) << t
                for t in range(len(lo))
            )
            groups.setdefault(mask, []).append(h)
        terms = []
        for mask, sel in groups.items():
            invert = mask.bit_count() * 2 > len(lo)
            hit = (
                merge(g, [x for i, x in enumerate(lo) if (mask >> i & 1) ^ invert])
                ^ invert
            )
            terms.append(g.AND(merge(g, sel), direct.get(mask, hit)))
        return merge(g, terms)

    return [
        merge(
            g,
            [g.AND(t, bank(k, j)) for k, t in enumerate(r)]
            + ([nan] if j == len(m) - 1 else []),
        )
        for j in range(len(m))
    ]


def shallow_exp(g, e, nz, all_m, normal, reciprocal, f, M):
    """Shannon partition exponent bits, including exceptional rows."""

    def select(dec, mask):
        inv = mask.bit_count() * 2 > len(dec)
        return merge(g, [v for i, v in enumerate(dec) if (mask >> i & 1) ^ inv]) ^ inv

    hi, lo = decode(g, e[4:]), decode(g, e[:4])

    def mod(d, r):
        return select(d, sum(1 << i for i in range(r, len(d), 3)))

    r = []
    for k in (1, 2, 0):
        terms = []
        for u in range(3):
            a, b = mod(hi, u), mod(lo, (k - u) % 3)
            if k == 0 and u == 0:
                a = g.AND(a, normal)
            terms.append(g.AND(a, b))
        r.append(merge(g, terms))
    t = nz if reciprocal else all_m
    data = [
        [
            f((v << M) | (i * (1 if reciprocal else (1 << M) - 1))) >> M
            for v in range(256)
        ]
        for i in (0, 1)
    ]
    q = []
    for j in range(8):
        groups = {}
        for h in range(16):
            key = tuple(
                sum((vals[16 * h + i] >> j & 1) << i for i in range(16))
                for vals in data
            )
            groups[key] = groups.get(key, 0) | (1 << h)
        terms = []
        for (a, b), mask in groups.items():
            same = select(lo, a & b)
            lhs = g.AND(select(lo, a & ~b), t ^ 1)
            rhs = g.AND(select(lo, b & ~a), t)
            terms.append(g.AND(select(hi, mask), merge(g, [same, lhs, rhs])))
        q.append(merge(g, terms))
    return q, r


def generate(bench, bits, prec, drop, output, arch="pw", fast=False):
    M = 7 if bench in ("ex217", "ex219") else 10
    E = 15 - M
    bias = (1 << (E - 1)) - 1
    N = 1 << M
    reciprocal = bench.endswith("9")
    f = importlib.import_module(bench).f
    g = AIG(16)
    m, e, sign = g.inputs[:M], g.inputs[M:-1], g.inputs[-1]
    nz = g.OR_n(m)
    inf, zero = g.AND_n(e), g.OR_n(e) ^ 1
    nan = g.AND(inf, nz)
    normal = g.OR(inf, zero) ^ 1
    all_m = g.AND_n(m) if not reciprocal else 0
    if arch == "low":
        assert E == 8
        ex, oh = shallow_exp(g, e, nz, all_m, normal, reciprocal, f, M)
        normal = 1
    else:
        ex, oh = exponent(
            g,
            e,
            nz,
            inf,
            zero,
            reciprocal,
            fast,
            all_m,
            arch in ("reuse", "split", "fused"),
            arch == "fused",
        )
        if arch == "fused":
            assert E == 8 and fast
            normal = 1
    cost_e = len(g.nodes)
    values = [
        (f(bias * N + x) - bias * N) ^ (-1 if reciprocal else 0) for x in range(3 * N)
    ]
    correction = []
    cost_x = 0
    if arch in ("low", "split", "fused"):
        out = split(g, m, oh, values, reciprocal, normal, nan, bits)
        cost_c = len(g.nodes) - cost_e

    elif arch in ("pw", "fa", "share", "reuse"):
        length = 1 << bits
        rows = [
            calibrate(values[i : i + length], prec, drop)
            for i in range(0, len(values), length)
        ]
        if not all(r[0] == 1 and r[3] < (1 << prec) for r in rows):
            raise ValueError("fit out of range, try smaller --bits or larger --prec")
        correction = [v for r in rows for v in r[-1]]
        q = prec - drop
        width = M + q
        minus = -1 in correction
        coeff = [
            ((b - (minus << q)) & ((1 << width) - 1)) | (a << width)
            for _, _, _, a, b, _ in rows
        ]
        r = oh[1:]
        inp = m[bits:] + r
        if arch in ("share", "reuse"):
            bp = shared(g, m[bits:], oh, coeff, width + prec)
        else:
            coeff += coeff[-N // length :]
            bp = table(g, inp, coeff, width + prec)
        cost_c = len(g.nodes) - cost_e
        cols = [[v] for v in bp[:width]]
        for k in (1, -1):
            if k in correction:
                if arch == "reuse":
                    terms = []
                    for i, v in enumerate(correction):
                        if v != k:
                            continue
                        addr = [b ^ (1 - (i >> j & 1)) for j, b in enumerate(m)]
                        hi = g.AND(oh[i // N], g.AND_n(addr[bits:]))
                        terms.append(g.AND(hi, g.AND_n(addr[:bits])))
                else:
                    terms = [
                        g.AND_n([b ^ (1 - (i >> j & 1)) for j, b in enumerate(m + r)])
                        for i, v in enumerate(correction)
                        if v == k
                    ]
                cols[q].append(g.OR_n(terms) ^ (k == -1))
        cost_x = len(g.nodes) - cost_c - cost_e
        for i, x in enumerate(m[:bits]):
            for j, a in enumerate(bp[width:]):
                if 0 <= i + j - drop < width:
                    cols[i + j - drop].append(g.AND(a, x))
        y = sum_bits(g, cols, arch != "pw")[q:]
    else:
        if arch == "dict":
            y = dictionary(g, m, oh, values, bits)
        else:
            y = parallel(g, m, oh, values, arch == "gray")
        cost_c = len(g.nodes) - cost_e
    if arch not in ("low", "split", "fused"):
        out = [g.AND(normal, b ^ reciprocal) for b in y]
        out[-1] = g.OR(nan, out[-1])
    ands, depth = g.write(output, out + ex[:E] + [g.AND(sign, nan ^ 1)])
    # Counts below report only live gates after structural hashing.
    live = set()

    def visit(v):
        if v > 16 and v not in live:
            live.add(v)
            for arg in g.nodes[v - 17]:
                visit(arg >> 1)

    for y in out + ex + [g.AND(sign, nan ^ 1)]:
        visit(y >> 1)
    stages = [
        sum(v <= 16 + i for v in live)
        for i in (cost_e, cost_e + cost_c, cost_e + cost_c + cost_x)
    ]
    print(
        bench,
        arch,
        bits,
        prec,
        drop,
        ands,
        depth,
        "exp",
        stages[0],
        "core",
        stages[1] - stages[0],
        "fix",
        stages[2] - stages[1],
        "errors",
        sum(map(abs, correction)),
        "other",
        ands - stages[2],
        flush=True,
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex217", "ex219", "ex237", "ex239"])
    ap.add_argument("output", type=Path)
    ap.add_argument("--bits", type=int, default=5)
    ap.add_argument("--prec", type=int, default=7)
    ap.add_argument("--drop", type=int, default=2)
    ap.add_argument(
        "--arch",
        choices=[
            "pw",
            "fa",
            "share",
            "reuse",
            "dict",
            "gray",
            "bank",
            "split",
            "low",
            "fused",
        ],
        default="pw",
    )
    ap.add_argument("--fast", action="store_true")
    args = ap.parse_args()
    if not 0 <= args.drop < args.prec or not 1 <= args.bits <= (
        7 if args.bench in ("ex217", "ex219") else 10
    ):
        ap.error("require 0 <= drop < prec and 1 <= bits <= mantissa width")
    if args.arch in ("low", "fused") and args.bench not in ("ex217", "ex219"):
        ap.error("low and fused require a BF16 benchmark")
    if args.arch == "fused" and not args.fast:
        ap.error("fused requires --fast")
    generate(**vars(args))
