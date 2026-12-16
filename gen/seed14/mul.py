"""Share symmetric product threshold tests across upper outputs."""

import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG, reference_columns
from cone_portfolio import cone, expand
from seed9.shortmul import tree


def make(job):
    b, path, split, dual = job
    n = 5 if b == "ex256" else 7
    g = AIG(2 * n)
    a, c = tuple(g.inputs[:n]), tuple(g.inputs[n:])
    signed = b == "ex263"
    limit = 64 if signed else 2**n - 1
    A, O = g.AND, g.OR

    @cache
    def ge(w, t):
        if t <= 0:
            return 1
        if t >= 1 << len(w):
            return 0
        if len(w) <= split:
            h = 1 << (len(w) - 1)
            return A(w[-1], ge(w[:-1], t - h)) if t >= h else O(w[-1], ge(w[:-1], t))
        opts = []
        for k in sorted(range(1, len(w)), key=lambda k: abs(k - split)):
            q, r = divmod(t, 1 << k)
            x, y, z = ge(w[k:], q), ge(w[k:], q + 1), ge(w[:k], r)
            opts.extend([O(y, A(x, z)), A(x, O(y, z))])
        return min(opts, key=g.depth)

    @cache
    def mag(w, t):
        if t > limit:
            return 0
        if t <= 0:
            return 1
        if signed:
            opt = A(ge(w, t), ge(w, 129 - t) ^ 1)
            if not t & (t - 1):
                prefix = w[t.bit_length() - 1 :]
                m = A(g.OR_n(prefix), g.AND_n(prefix) ^ 1)
                tie = g.AND_n([x ^ 1 ^ ((128 - t) >> j & 1) for j, x in enumerate(w)])
                opt = min([opt, O(m, tie)], key=g.depth)
            return opt
        return ge(w, t)

    @cache
    def both(t):
        return A(mag(a, t), mag(c, t))

    @cache
    def either(t):
        return O(mag(a, t), mag(c, t))

    @cache
    def threshold(t):
        if t <= 0:
            return 1
        if t > limit * limit:
            return 0
        pos = []
        neg = [both((t - 1) // limit + 1)]
        for i in range(1, limit + 1):
            j = (t - 1) // i + 1
            if i <= j <= limit and (i == 1 or (t - 1) // (i - 1) + 1 > j):
                pos.append((i, j))
            if i < j <= limit and (t - 1) // (i + 1) + 1 < j:
                neg.append(O(either(j), both(i + 1)))
        terms = [both(i) if i == j else A(both(i), either(j)) for i, j in pos]
        # The negative cover also includes the all-small square.
        m = int((t - 1) ** 0.5)
        if m * (m + 1) >= t:
            neg.append(either(m + 1))
        x, y = tree(g, O, terms, 0), tree(g, A, neg, 1)
        if dual == 1:
            return y
        return x

    cut = n + 2
    roots = expand(g, path)[:cut]
    sign = g.XOR(a[-1], c[-1])
    for k in range(cut, 2 * n):
        choices = []
        for phase in range(2):
            v = (
                tree(
                    g,
                    O,
                    [
                        A(threshold(t), threshold(t + (1 << k)) ^ 1)
                        for t in range((1 - phase) << k, limit * limit + 1, 2 << k)
                    ],
                    0,
                )
                ^ phase
            )
            if signed:
                div = tree(
                    g, O, [g.OR_n(a[:i] + c[: k - i]) ^ 1 for i in range(k - 6, 7)], 0
                )
                v = g.XOR(v, A(sign, A(A(g.OR_n(a), g.OR_n(c)), div ^ 1)))
            choices.append(v)
        roots.append(min(choices, key=lambda x: (g.depth(x), cone(g, x).bit_count())))
    assert g.simulate(roots) == reference_columns(__import__(b).f, g.n, g.n), job
    tag = f"s{split}u{dual}"
    file = Path(f"{b}-{tag}.aig")
    area, depth = g.write(file, roots)
    print(b, tag, area, depth, flush=True)
    dest = Path(f"{b}-{tag}-abc.aig")
    flow = "".join(
        f"resub -K {k} -N 2; balance; rewrite -z; refactor -z; balance; "
        for k in [8, 12, 16]
    )
    if depth > (12 if b == "ex256" else 16):
        return b, tag, file.resolve(), area, depth
    subprocess.run(["abc", "-q", f"read {file}; {flow}write_aiger {dest}"], check=True)
    h = AIG(g.n)
    r = expand(h, dest)
    assert h.simulate(r) == reference_columns(__import__(b).f, h.n, h.n)
    return b, tag, dest.resolve(), *h.write(dest, r)


if __name__ == "__main__":
    jobs = []
    for line in Path("../before.tsv").read_text().splitlines():
        b, d, _, _, p = line.split("\t")
        if (b, d) in [("ex258", "16"), ("ex263", "16"), ("ex256", "12")]:
            for s in [3, 4, 6]:
                for u in range(2):
                    jobs.append((b, Path(p).expanduser(), s, u))
    with ProcessPoolExecutor(3) as pool:
        results = list(pool.map(make, jobs))
    with open("alternatives.tsv", "w") as f:
        print("bench", "knob", "file", sep="\t", file=f)
        seen = set()
        for b, tag, p, size, d in sorted(results, key=lambda r: r[-2]):
            print("mapped", b, tag, size, d)
            if d <= (12 if b == "ex256" else 16) and (b, size) not in seen:
                seen.add((b, size))
                print(b, f"Stair14/{tag}+abc", p, sep="\t", file=f)
