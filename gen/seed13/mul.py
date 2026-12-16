"""Shared staircase comparisons for the upper half of 7x7 products."""

import subprocess
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG, reference_columns
from cone_portfolio import cone, expand
from seed9.shortmul import tree


def product(b, front):
    cut = 9
    signed = b == "ex263"
    g = AIG(14)
    a, c = g.inputs[:7], g.inputs[7:]
    sign = g.XOR(a[6], c[6]) if signed else 0
    limit = 64 if signed else 127

    @cache
    def ge(word, t):
        if t <= 0:
            return 1
        if t >= 1 << len(word):
            return 0
        if len(word) == 1:
            return word[0]
        opts = []
        for k in range(len(word) - 1, 0, -1):
            hi, lo = word[k:], word[:k]
            q, r = divmod(t, 1 << k)
            opts.append(g.OR(ge(hi, q + 1), g.AND(ge(hi, q), ge(lo, r))))
            opts.append(g.AND(ge(hi, q), g.OR(ge(hi, q + 1), ge(lo, r))))
        return min(opts, key=g.depth)

    @cache
    def mag(side, t):
        w = tuple(c if side else a)
        if not signed:
            return ge(w, t)
        if t > 64:
            return 0
        opts = [g.AND(ge(w, t), ge(w, 129 - t) ^ 1)]
        if t & (t - 1) == 0:
            prefix = w[t.bit_length() - 1 :]
            middle = g.AND(g.OR_n(prefix), g.AND_n(prefix) ^ 1)
            tie = g.AND_n([x ^ 1 ^ ((128 - t) >> j & 1) for j, x in enumerate(w)])
            opts.append(g.OR(middle, tie))
        return min(opts, key=g.depth)

    @cache
    def threshold(t):
        terms = []
        prev = limit + 1
        for i in range(1, limit + 1):
            j = (t + i - 1) // i
            if j >= prev:
                continue
            prev = j
            if i > j:
                continue
            x = g.AND(mag(0, i), mag(1, i))
            y = g.OR(mag(0, j), mag(1, j))
            # Both magnitudes reach i and at least one reaches j.
            terms.append(x if i == j else g.AND(x, y))
        return tree(g, g.OR, terms, 0)

    roots = expand(g, front)[:cut]
    for k in range(cut, 14):
        options = []
        for phase in [0, 1]:
            terms = []
            for t in range((1 - phase) << k, limit * limit + 1, 2 << k):
                terms.append(
                    g.AND(threshold(t) if t else 1, threshold(t + (1 << k)) ^ 1)
                )
            v = tree(g, g.OR, terms, 0) ^ phase
            if signed:
                # Negation flips bit k unless all lower k bits are zero.
                # Nonzero seven-bit factors have at most six trailing zeros.
                divisible = tree(
                    g,
                    g.OR,
                    [g.OR_n(a[:i] + c[: k - i]) ^ 1 for i in range(k - 6, 7)],
                    0,
                )
                v = g.XOR(
                    v, g.AND(sign, g.AND(g.AND(g.OR_n(a), g.OR_n(c)), divisible ^ 1))
                )
            options.append(v)
        roots.append(min(options, key=lambda x: (g.depth(x), cone(g, x).bit_count())))
    assert g.simulate(roots) == reference_columns(__import__(b).f, 14, 14)
    path = Path(f"{b}-sorted.aig")
    print(b, g.write(path, roots))
    dest = Path(f"{b}-sorted-abc.aig")
    flow = "".join(
        f"resub -K {k} -N 2; balance; rewrite -z; refactor -z; balance; "
        for k in range(6, 17, 2)
    )
    subprocess.run(["abc", "-c", f"read {path}; {flow}write_aiger {dest}"], check=True)
    return dest.resolve()


def main():
    front = Path(sys.argv[1])
    with Path("alternatives.tsv").open("w") as output:
        print("bench", "knob", "file", sep="\t", file=output)
        for line in front.read_text().splitlines():
            b, d, _, f = line.split("\t")
            if b in ["ex258", "ex263"] and d == "16":
                print(
                    b, "MulDepth/sorted+abc", product(b, Path(f)), sep="\t", file=output
                )


if __name__ == "__main__":
    main()
