"""E5M2 division and multiplication via uncorrected exponent diagonals."""

import importlib
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import reference_columns
from seed12.fpmd import Gates
from seed13.shallowfp import bank


@lru_cache(None)
def reference(bench):
    return reference_columns(importlib.import_module(bench).f, 16, 8)


def build(bench, seed):
    """Bits 0/1 mix regular and early boundary decoding. Bit 2 switches
    mantissa comparison, bit 3 changes the quotient decrement condition.
    """
    g = Gates(16)
    A, O, X = g.all, g.any, g.XOR
    x = g.inputs
    a, b = x[:7], x[8:15]
    u, v = a[2:], b[2:]
    div = bench == "ex247"
    za, zb = g.match(a, 0), g.match(b, 0)
    nan = O(A(*a), A(*b), A(za, zb) if div else 0)
    sign = A(X(x[7], x[15]), nan ^ 1)
    valid = za ^ 1 if div else O(za, zb) ^ 1
    sa, sb = g.match(u, 0), g.match(v, 0)
    ta, tb = A(sa, g.match(a[:2], 1)), A(sb, g.match(b[:2], 1))

    # A raw fraction i with zero exponent represents 2*i at that exponent.
    # Normalize minimum subnormals separately in the exponent datapath.
    def frac(z, s):
        return [A(z[0], s ^ 1), A(z[1], O(*z[2:], z[0]))]

    ma, mb = frac(a, sa), frac(b, sb)

    def mask(fn):
        return sum(
            1 << (i + 4 * j) for i in range(4) for j in range(4) if fn(4 + i, 4 + j)
        )

    def value(i, j):
        return (
            round(4 * i * 2 ** (i < j) / j)
            if div
            else round(i * j / (8 if i * j >= 30 else 4))
        )

    nf = [mask(lambda i, j, k=k: value(i, j) >> k & 1) for k in range(2)]
    if div:
        lt = mask(lambda i, j: i < j)
        edge = [
            mask(lambda i, j, k=k, t=t: round(i * 2**t / j) >> k & 1)
            for t in (-1, 0, 1, 2)
            for k in range(2)
        ]
        masks = [lt, *nf, *edge]
    else:
        hi = mask(lambda i, j: i * j >= 30)
        edge = [
            mask(lambda i, j, k=k, t=t: round(i * j / 2**t) >> k & 1)
            for t in (6, 5, 4, 3)
            for k in range(2)
        ]
        masks = [hi, *nf, *edge]
    table = bank(g, ma + mb, masks, 4, seed)
    pick = table.__getitem__
    f0, f1 = map(pick, nf)
    e = list(map(pick, edge))
    # Q = ea + ~eb for division, ea + eb + 1 for multiplication.
    w = [t ^ div for t in v]
    p = [O(i, j) for i, j in zip(u, w)]
    h = [A(i, j) for i, j in zip(u, w)]
    z = [A(i, j ^ 1) for i, j in zip(p, h)]

    def prefix(i):
        return O(
            A(int(not div), *p[:i]),
            *(A(h[k], *p[k + 1 : i]) for k in range(int(not div), i)),
        )

    q = [X(z[i], prefix(i)) for i in range(4)]
    c = prefix(4)
    under = A(p[4] ^ 1, c ^ 1)
    over = A(h[4], c)
    top = O(h[4], A(p[4], c))
    mid = O(under, over) ^ 1

    def at(i):
        return A(
            g.match(q, i % 16),
            under if i < 16 else A(top ^ 1, under ^ 1) if i < 32 else A(top, over ^ 1),
        )

    regular = at
    if div and seed & 2:

        def at(i):
            if i == 15:
                return A(p[4] ^ 1, *z[:4])
            if i == 14:
                if seed & 1:
                    return regular(i)
                return A(
                    p[4] ^ 1, O(*(A(p[k] ^ 1, *h[:k], *z[k + 1 : 4]) for k in range(4)))
                )
            if i in (16, 17):
                j = i - 16
                carry = O(
                    *(
                        A(h[k], *(t ^ 1 for t in p[j:k]), *z[k + 1 : 4])
                        for k in range(j, 4)
                    )
                )
                return O(
                    A(z[0] if j else 1, z[4], *(t ^ 1 for t in p[j:4])),
                    A(z[0] if j else 1, p[4] ^ 1, carry),
                )
            return 0

    if not div and seed & 2:

        def near(k):
            return O(*(A(p[j] ^ 1, *h[k:j], *z[j + 1 : 4]) for j in range(k, 4)))

        def at(i):
            if i == 16:
                return A(p[4] ^ 1, *z[:4])
            if i == 15:
                return A(p[4] ^ 1, near(0))
            if i == 14:
                return A(p[4] ^ 1, z[0], near(1))
            return A(p[4] ^ 1, O(A(p[0] ^ 1, near(1)), A(h[0], z[1], near(2))))

    q16 = at(16)
    if div:
        # Subtract 0, 1 or 2 from Q-16. Only denominator 1 adds 1.
        less = pick(lt)
        if seed & 4:
            less = O(A(ma[1] ^ 1, mb[1]), A(ma[0] ^ 1, mb[0], O(ma[1] ^ 1, mb[1])))
        plus = A(tb, ta ^ 1, valid)
        minus2 = A(ta, O(*mb))
        minus = O(A(less, ta ^ 1), A(ta, tb ^ 1, O(*mb) ^ 1))
        same = A(less ^ 1, X(ta, tb) ^ 1)
        q47 = A(h[4], *z[:4])
        high = O(nan, zb, over, A(plus, u[4]))
        sat = A(O(A(tb, *u[:4]), q47), *ma, g.match(mb, 0))
        exception = A(g.match(ma, 0), mb[1], g.match(q, 0))
        count = A(valid, mid, same)
        down = A(valid, mid, q16 ^ 1, minus)
        if seed & 8:
            down = A(valid, mid, q16 ^ 1, O(less, ta), minus2 ^ 1, tb ^ 1)
        down2 = A(minus2, v[4] ^ 1, A(*v[1:4]) ^ 1)
        rise = A(q16, g.match(a[:2], 3), sa ^ 1, g.match(mb, 0))
        out = []
        for i in range(4):
            less1 = X(q[i], g.match(q[:i], 0))
            less2 = X(v[i] ^ 1, A(*v[1:i]) if i else 0)
            out.append(
                O(
                    high,
                    A(q[i], count),
                    A(less1, down) if i else A(q[0] ^ 1, valid, mid, q16 ^ 1, minus),
                    A(less2, down2),
                    A(plus, u[i]),
                    rise if i == 0 else 0,
                )
            )
        out += [
            O(nan, zb, plus, A(top, valid, O(g.match(q, 0) ^ 1, minus ^ 1, over))),
            sign,
        ]
        # Q<=17 gives round(a/b * 2^(Q-15)) directly. Only numerator
        # 1 needs the neighboring diagonal at Q=18.
        normal = A(valid, mid, O(*q[1:], top), A(g.match(v, 13), ta) ^ 1, zb ^ 1)
        terms = [
            [nan, A(normal, f0, sat ^ 1, A(tb, u[4]) ^ 1), A(over, exception)],
            [nan, zb, A(plus, u[4]), A(normal, f1), A(over, exception ^ 1)],
        ]
        for i in range(14, 19):
            sel = at(i)
            for j in range(2):
                if i <= 17:
                    terms[j].append(A(valid, ta ^ 1, sel, e[2 * (i - 14) + j]))
                if i >= 16:
                    tiny = [[1, 0], [mb[1], mb[1] ^ 1], [X(*mb), O(*mb)]]
                    terms[j].append(A(ta, g.match(v, 31 - i), tiny[i - 16][j]))

    else:
        tiny = O(ta, tb)
        bump = pick(hi)
        if seed & 4:
            bump = O(A(ma[1], O(*mb)), A(mb[1], O(*ma)))
        q47 = A(top, *q)
        high = O(nan, over, A(q47, bump))
        normal = A(valid, mid, O(top, *q), A(tiny, g.match(p, 16)) ^ 1)
        rise = A(
            O(A(q16, tiny ^ 1), A(tiny, g.match(p, 16))),
            O(A(g.match(ma, 0), *mb), A(g.match(mb, 0), *ma)),
            valid,
        )
        out = []
        for i in range(4):
            out.append(
                O(
                    high,
                    A(mid, valid, tiny ^ 1, X(q[i], A(bump, *q[:i]))),
                    A(valid, tiny, p[4], p[i]),
                    rise if not i else 0,
                )
            )
        out += [O(nan, A(top, tiny ^ 1, valid), A(*q, bump, mid, valid)), sign]
        terms = [
            [nan, A(normal, f0, O(q47 ^ 1, O(ma[1], mb[1]) ^ 1))],
            [high, A(normal, f1)],
        ]
        for j in range(2):
            for i in range(13, 17):
                terms[j].append(A(valid, tiny ^ 1, at(i), e[2 * (i - 13) + j]))
                terms[j].append(A(valid, tiny, g.match(p, i), e[2 * (i - 13) + j]))
    return g, [O(*t) for t in terms] + out


def run(bench, seed):
    g, y = build(bench, seed)
    dest = Path(f"{bench}_{seed}.aig").absolute()
    cost = g.write(dest, y)
    if g.simulate(y) != reference(bench):
        raise ValueError((bench, seed))
    print(bench, seed, cost)
    return dest


def variants(bench, seed):
    path = run(bench, seed)
    recipe = "balance; rewrite; refactor; rewrite -z; balance; resub -K 8; resub -K 10 -N 2; balance; rewrite -z; resub -K 12 -N 2; balance; rewrite"
    extra = "resub -K 16 -N 2; resub -K 10 -N 3 -z; balance; rewrite -z; rewrite"
    script = f"read {path.name}"
    for index, cmd in enumerate([recipe, extra, recipe + "; " + extra]):
        dest = path.with_suffix(f".{index}.aig")
        script += f"; {cmd}; write_aiger {dest.name}"
        if index == 0:
            continue
        yield f"{bench}\tFpmd14/s{seed}r{index}+abc\t{dest}\n"
    subprocess.run(["abc", "-c", script], check=True, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    with open("alternatives.tsv", "w") as f:
        f.write("bench\tknob\tfile\n")
        for b, seeds in [("ex247", [0, 2, 3, 4, 10, 11]), ("ex246", [2, 6])]:
            for s in seeds:
                f.writelines(variants(b, s))
