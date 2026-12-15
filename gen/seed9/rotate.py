#!/usr/bin/env python3
"""Generate rotation mixers. Octal dispatch targets d12; split dispatch d13.
The ring variant moves the final half turn beyond chi for 16-bit words.
"""

import argparse
import heapq
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(n, family, orders, mask=0):
    g = AIG(n)
    x = g.inputs
    lo, hi = x[:4], x[-4:]

    def xor(a, b):
        return g.XOR(a ^ (mask & 1), b) ^ (mask & 1)

    both = list(map(xor, lo, hi))
    counts = []

    def shift(bits, direction, order, stage, neg):
        # Each digit is one disjoint submask of the 4-bit rotation amount.
        # Enumerate values in the original scale, so digits can be interleaved.
        digits = (
            [order[:1], order[1:]]
            if stage == 3
            else (
                [order[:1], order[1:2], order[2:]]
                if stage == 2
                else [[b] for b in order]
            )
        )

        def data(p):
            return x[p % n] ^ neg if n >= 15 or 0 <= p < 2 * n else neg

        word = {p: data(p) for p in range(-16, 2 * n + 16)}
        base = n if direction == -1 else 0
        for j, digit in enumerate(digits):
            positions = {0}
            for b in (bit for row in digits[j + 1 :] for bit in row):
                positions |= {p + (1 << b) for p in positions}
            sel = {
                v: g.AND_n(bits[b] ^ 1 ^ (v >> b & 1) for b in digit)
                for v in range(16)
                if v & ~sum(1 << b for b in digit) == 0
            }

            def merge(terms):
                heap = [(g.depth(t), t) for t in terms]
                heapq.heapify(heap)
                while len(heap) > 1:
                    a = heapq.heappop(heap)[1]
                    b = heapq.heappop(heap)[1]
                    t = g.OR(a, b)
                    heapq.heappush(heap, (g.depth(t), t))
                return heap[0][1] if heap else 0

            def pick(p, sel=sel, word=word):
                terms = {}
                for v, s in sel.items():
                    a = word[p + direction * v]
                    if a:
                        terms.setdefault(a, []).append(s)
                if len(terms) == 1 and len(next(iter(terms.values()))) == len(sel):
                    return next(iter(terms))
                return merge(g.AND(a, g.OR_n(ss)) for a, ss in terms.items())

            word = {
                p: pick(p)
                for p in sorted(
                    {base + i + direction * v for i in range(n) for v in positions}
                )
            }
        counts.append(len(g.nodes) - sum(counts))
        return [word[base + i] ^ neg for i in range(n)]

    modes = {"octal": (3, 3, 3), "split": (2, 2, 2), "phase": (1, 1, 1)}
    sels = [lo, hi, both]
    if family == "ring":
        assert n == 16
        # Subtract 8*lo[3] everywhere. The remaining top selectors are
        # 0, hi[3]^lo[3], hi[3], thanks to 8 == -8 modulo 16.
        sels = [lo[:3], hi[:3] + [both[3]], both[:3] + [hi[3]]]
        modes[family] = (1, 1, 1)
    words = [
        shift(
            bits,
            direction,
            [b for b in order if b < len(bits)],
            stage,
            mask >> (j + 1) & 1,
        )
        for j, (bits, direction, order, stage) in enumerate(
            zip(sels, (-1, 1, -1), orders, modes[family])
        )
    ]
    q = [g.OR(xor(a, b), c) for a, b, c in zip(*words)]
    out = [xor(q[i], g.AND(q[(i + 1) % n] ^ 1, q[(i + 2) % n])) for i in range(n)]
    if family == "ring":
        out = [g.MUX(lo[3], out[i ^ 8], a) for i, a in enumerate(out)]
    return g, out, counts


def optimize(path, recipe):
    """Apply ABC recipes used by the round-nine representatives."""
    fast = "&dch -f; &if -g; &st; &b -d"
    area = "&put; dc2; dch -f; if -K 4; strash; dc2; &get"
    polish = fast + "; &put; rewrite; resub -K 6; resub -K 10 -N 2; balance"

    def abc(source, commands):
        subprocess.run(
            ["abc", "-q", f'{source} "{path}"; {commands}; write_aiger "{path}"'],
            check=True,
        )

    if recipe in ("g", "r"):
        abc("&r", (fast if recipe == "g" else area) + "; &put")
        return
    # Each ABC session restarts from the previous AIG, retaining phase choices.
    abc("&r", polish + "; &get; " + polish + "; &get; &put")
    for passes in (
        ["resub -K 12 -N 2 -z; balance", "resub -K 8 -N 3 -z; rewrite -z", "dc2"],
        [
            "rewrite -z; refactor -z; balance",
            "resub -K 12 -N 2 -z; balance",
            "drw; drf; balance",
        ],
    ):
        abc("read", "; ".join(cmd + "; &get; " + polish for cmd in passes))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=[f"ex{i}" for i in range(290, 295)])
    p.add_argument("family", choices=["octal", "split", "phase", "ring"])
    p.add_argument("file", type=Path)
    p.add_argument("--orders", default="0123,0123,0123")
    p.add_argument("--mask", type=int, default=0)
    p.add_argument("--post", choices=["g", "r", "5222"])
    args = p.parse_args()
    orders = [[int(i) for i in s] for s in args.orders.split(",")]
    assert len(orders) == 3 and all(sorted(o) == list(range(4)) for o in orders)
    g, out, stats = build(int(args.bench[2:]) - 278, args.family, orders, args.mask)
    print(args.bench, args.family, "raw", *g.write(args.file, out), stats)
    if args.post:
        optimize(args.file.resolve(), args.post)
