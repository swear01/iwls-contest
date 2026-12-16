"""Compile odd CA by recoding the frozen final pair and sharing table cofactors.

Address indices refer to x with its third-to-last bit omitted. The final
pair stays equal or stays complementary after the spare bit clears.
Example: python3 gen/seed11/odd.py ex296 odd.aig --mode byte --bits 1,2,3,4,5
"""

import argparse
import sys
from collections import defaultdict
from heapq import heapify, heappop, heappush
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def columns(n):
    """Bit-parallel implementation of the reference CA."""
    full = (1 << (1 << n)) - 1
    x = [(full // ((1 << (1 << i)) + 1)) << (1 << i) for i in range(n)]
    s = x
    for _ in range(n):
        m = [s[j] ^ (s[(j + 1) % n] & s[(j + 2) % n]) for j in range(n)]
        s = []
        for i in range(0, n - 1, 2):
            a, b = m[i : i + 2]
            h = x[i] ^ m[i + 2]
            both = a & b
            d = a ^ b
            s.extend((both | (d & h), both | (d & ~h)))
        s.append(0)
    return s[:-1]


def recode(cols, n):
    # D = A XOR (C ? x0 : B) for the last raw pair A,B and spare C.
    # Given D, recover A and drop it from each half table.
    bits = 1 << (n - 3)
    half = (1 << bits) - 1
    result = []
    for d in (0, 1):
        row = []
        for tt in cols:
            value = 0
            for bc in range(4):
                mask = half // 3 if bc & 2 else (0 if bc & 1 else half)
                for a in (0, 1):
                    keep = mask if a == d else half ^ mask
                    value |= ((tt >> ((2 * bc + a) * bits)) & keep) << (bc * bits)
            row.append(value)
        result.append(row)
    return result


def reorder(tables, n, bits):
    ids = list(range(n))
    tables = list(tables)
    full = (1 << (1 << n)) - 1
    for a, var in enumerate(bits):
        b = ids.index(var)
        if a == b:
            continue
        sh = (1 << b) - (1 << a)
        mask = full // ((1 << (1 << b)) + 1) & (
            (full // ((1 << (1 << a)) + 1)) << (1 << a)
        )
        for j, t in enumerate(tables):
            diff = ((t >> sh) ^ t) & mask
            tables[j] = t ^ diff ^ (diff << sh)
        ids[a], ids[b] = ids[b], ids[a]
    return tables, ids


def build(n, bits, mode="tree", chunk=8):
    if (
        len(bits) < 3
        or len(set(bits)) != len(bits)
        or not set(bits) <= set(range(n - 1))
    ):
        raise ValueError("choose at least three distinct indices from 0 through n-2")
    if chunk > 1 << len(bits):
        raise ValueError("chunk cannot exceed the number of addresses")
    g = AIG(n)
    x = g.inputs
    a, b, c = x[-3:]
    selector = g.XOR(a, g.MUX(c, x[0], b))
    cols = recode(columns(n), n)
    coding = mode
    if mode in ("delta", "auto"):
        mode = "byte"
    signals = x[:-3] + [b, c]
    width = 1 << len(bits)
    full = (1 << width) - 1

    def decode(lits):
        return [
            g.AND_n(t ^ 1 ^ (i >> j & 1) for j, t in enumerate(lits))
            for i in range(1 << len(lits))
        ]

    basis = decode([signals[i] for i in bits])

    def join(literals):
        terms = [(g.depth(t), t) for t in literals if t]
        if not terms:
            return 0
        heapify(terms)
        while len(terms) > 1:
            a = heappop(terms)[1]
            b = heappop(terms)[1]
            v = g.OR(a, b)
            heappush(terms, (g.depth(v), v))
        return terms[0][1]

    # A shared decoder for arbitrary three-variable functions.
    def triple(inputs):
        words = {0: 0, 255: 1}
        for v, lit in zip((170, 204, 240), inputs):
            words[v] = lit
            words[v ^ 255] = lit ^ 1
        while len(words) < 256:
            old = list(words)
            for i, a in enumerate(old):
                for b in old[:i]:
                    val = a & b
                    if val not in words:
                        words[val] = g.AND(words[a], words[b])
                        words[val ^ 255] = words[val] ^ 1
        return words

    if mode in ("byte", "bank", "share"):
        small = triple([signals[i] for i in bits[:3]])
        upper = decode([signals[i] for i in bits[3:]])

    def masklut(h, len_, word):
        if not word:
            return 0
        if len_ == 8 and mode in ("byte", "bank", "share"):
            return g.AND(small[word], upper[h // 8])
        if len_ == 1:
            return basis[h]
        half = len_ // 2
        return g.OR(
            masklut(h, half, word & ((1 << half) - 1)),
            masklut(h + half, half, word >> half),
        )

    cache = {0: 0, full: 1}

    def lut(word):
        if word not in cache:
            pieces = []
            for h in range(0, width, chunk):
                sub = word >> h & ((1 << chunk) - 1)
                pieces.append(masklut(h, chunk, sub))
            cache[word] = (
                g.OR_n(pieces)
                if mode in ("tree", "byte", "bank", "share")
                else join(pieces)
            )
            cache[word ^ full] = cache[word] ^ 1
        return cache[word]

    def table(tables, d):
        rows, order = reorder(tables, n - 1, bits)
        recover = []
        if coding in ("delta", "auto"):
            # Estimate the cost of a column from its distinct nonempty
            # residual functions and active row count.
            def cost(tt):
                words = [tt >> h & full for h in range(0, 1 << (n - 1), width)]
                return sum(bool(w) for w in words) + sum(
                    (w.bit_count() + 7) // 8 for w in set(words)
                )

            for i in range(0, n - 3, 2):
                a, b = rows[i : i + 2]
                diff = a ^ b
                which = i + 1 if coding == "delta" or cost(b) > cost(a) else i
                if coding == "delta" or cost(diff) < cost(rows[which]):
                    rows[which] = diff
                    recover.append(which)
        bank = decode([signals[i] for i in order[len(bits) :]])
        groups = defaultdict(list)
        for i, term in enumerate(bank):
            w = tuple(t >> (width * i) & full for t in rows)
            groups[w].append(term)
        masks = [defaultdict(list) for _ in rows]
        for pattern, terms in groups.items():
            en = join(terms)
            if mode in ("inside", "bank", "share"):
                en = g.AND(en, selector ^ (1 - d))
            for out, word in zip(masks, pattern):
                if word:
                    out[word].append(en)
        if mode == "share":
            return [[g.AND(lut(k), join(v)) for k, v in out.items()] for out in masks]
        outputs = [
            join(g.AND(lut(k), join(v)) for k, v in out.items()) for out in masks
        ]
        for i in recover:
            outputs[i] = g.XOR(outputs[i], outputs[i ^ 1])
        return outputs

    fixed = table(cols[0][:-1], 0)
    live = table(cols[1][:-1], 1)
    if mode == "share":
        result = [join(t + f) for t, f in zip(live, fixed)]
        return g, result + [
            g.OR(join(fixed[-1]), g.AND(selector, join(live[-1]) ^ 1)),
            0,
        ]
    if mode in ("inside", "bank"):
        result = [g.OR(t, f) for t, f in zip(live, fixed)]
        return g, result + [g.OR(fixed[-1], g.AND(selector, live[-1] ^ 1)), 0]
    result = [g.MUX(selector, t, f) for t, f in zip(live, fixed)]
    return g, result + [g.MUX(selector, live[-1] ^ 1, fixed[-1]), 0]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex296", "ex298"])
    ap.add_argument("out", type=Path)
    ap.add_argument("--bits", default="1,2,3,4,5,6")
    ap.add_argument(
        "--mode",
        choices=["inside", "tree", "heap", "byte", "bank", "share", "delta", "auto"],
        default="byte",
    )
    ap.add_argument("--chunk", type=int, choices=[4, 8, 16, 32, 64], default=8)
    args = ap.parse_args()
    g, o = build(
        13 if args.bench == "ex296" else 15,
        list(map(int, args.bits.split(","))),
        args.mode,
        args.chunk,
    )
    print(g.write(args.out, o))
