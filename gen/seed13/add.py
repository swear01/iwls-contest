#!/usr/bin/env python3
"""Generate FP8 adders and check every input against the benchmark reference.

Row and col specialize both operand orders in parallel. The blend suffix
selects subnormal fractions inside the gap decoder. Fold and binary use
one common rounding carry and parallel or binary shift selection. The raw
prefix switches alignment to unadjusted exponent differences.

For +abc candidates run rewrite; rewrite -z; balance; refactor; balance
on row/col variants or dc2; dc2; dch; if -K 4; st; dc2 on folded variants.
"""

import argparse
import sys
from collections import defaultdict
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG, reference_columns


def build(g, m, style):
    A, O, X = g.AND, g.OR, g.XOR
    h = 1 << m
    w = 7 - m
    top = (1 << w) - 1

    def tree(op, items):
        xs = set(items) - {int(op == A)}
        while len(xs) > 1:
            x, y = sorted(xs, key=lambda v: (g.depth(v), v))[:2]
            xs.remove(x)
            xs.remove(y)
            xs.add(op(x, y))
        return next(iter(xs), int(op == A))

    def anyof(xs):
        return tree(O, xs)

    def allof(xs):
        return tree(A, xs)

    def eq(bits, n):
        return allof(b ^ 1 ^ (n >> i & 1) for i, b in enumerate(bits))

    def same(a, b):
        return allof(X(u, v) ^ 1 for u, v in zip(a, b))

    def gt(a, b):
        return anyof(
            A(A(u, v ^ 1), same(a[i + 1 :], b[i + 1 :]))
            for i, (u, v) in enumerate(zip(a, b))
        )

    a, b = g.inputs[:8], g.inputs[8:]
    sub = X(a[7], b[7])
    nan = O(allof(a[:7]), allof(b[:7]))
    sign = A(
        nan ^ 1,
        anyof([A(a[7], b[7]), A(a[7], gt(a[:7], b[:7])), A(b[7], gt(b[:7], a[:7]))]),
    )
    out = [[nan] for _ in range(7)]

    def emit_side(side, x, y):
        e, f = x[m:7], y[m:7]
        ex = [eq(e, i) for i in range(top + 1)]
        tiny = eq(f, 0)

        def successor(u, v):
            return anyof(
                allof(
                    [
                        u[i],
                        v[i] ^ 1,
                        eq(u[:i], 0),
                        allof(v[:i]),
                        same(u[i + 1 :], v[i + 1 :]),
                    ]
                )
                for i in range(len(u))
            )

        # Radix-four decomposition avoids the delay of a signed subtractor.
        hi, hj = e[2:], f[2:]
        lo, lj = e[:2], f[:2]
        high = [
            same(hi, hj),
            successor(hi, hj),
            A(X(hi[0], hj[0]) ^ 1, successor(hi[1:], hj[1:])),
        ]
        low = {
            k: anyof(A(eq(lo, i), eq(lj, i - k)) for i in range(4) if 0 <= i - k < 4)
            for k in range(-3, 4)
        }
        low[0] = same(lo, lj)

        def gap(d):
            if d == 0:
                return same(e, f)
            return anyof(A(v, low.get(d - 4 * k, 0)) for k, v in enumerate(high))

        far = O(A(gt(hi, hj), high[1] ^ 1), A(high[1], gt(lo, lj)))
        if m == 3:
            far = A(far, gap(5) ^ 1)
        controls = defaultdict(list)
        controls[0].append(far)
        for i in range(m):
            out[i].append(A(far, x[i]))

        def value(d, i, j, minus, base):
            # Evaluate at a representative exponent. Only cancellation
            # or saturation depends on absolute magnitude.
            p = ((h + i) << (base - 1)) if base else i
            q = ((h + j) << (base - d - 1)) if base > d else j
            t = abs(p - q) if minus else p + q
            shift = max(0, t.bit_length() - m - 1)
            q, r = divmod(t, 1 << shift)
            q += 2 * r > 1 << shift or (2 * r == 1 << shift and q & 1)
            return q + h * shift

        @cache
        def predicate(mask):
            rev = style.startswith("col")
            rows, cols = (y, x) if rev else (x, y)

            def bit(i, j, s):
                return (mask >> ((j * h + i if rev else i * h + j) + s * h * h)) & 1

            def field(s):
                terms = defaultdict(list)
                for i in range(h):
                    word = sum(bit(i, j, s) << j for j in range(h))
                    terms[word].append(i)
                return anyof(
                    A(
                        dec(rows, tuple(field)),
                        dec(cols, tuple(j for j in range(h) if word >> j & 1)),
                    )
                    for word, field in terms.items()
                )

            return g.MUX(sub, field(1), field(0))

        def dec(bits, indices):
            if len(indices) > h // 2:
                return dec(bits, tuple(i for i in range(h) if i not in indices)) ^ 1
            if len(indices) == h // 2:
                for i, v in enumerate(bits[:m]):
                    if all(j >> i & 1 for j in indices):
                        return v
                    if all(not (j >> i & 1) for j in indices):
                        return v ^ 1
            return anyof(eq(bits[:m], j) for j in indices)

        def masks(d, base):
            result = defaultdict(int)
            for s in range(2):
                for i in range(h):
                    for j in range(h):
                        v = value(d, i, j, s, base)
                        bit = 1 << ((s * h + i) * h + j)
                        if not v:
                            continue
                        result["e", v // h - base] |= bit
                        if v - base * h >= h - 1:
                            result["s", 0] |= bit
                        for k in range(m):
                            if v >> k & 1:
                                result["f", k] |= bit
            return result

        for d in range(side, m + 3):
            gate = gap(d)
            # Distinguish exact tiny paths from normalized ones.
            normal = masks(d, m + 4)
            tinycode = masks(d, d)

            def emit(mn, mt, gate=gate, d=d):
                p = predicate(mn)
                t = predicate(mt)
                if p == t:
                    return A(gate, p)
                if "blend" in style:
                    return A(gate, g.MUX(tiny, t, p))
                return O(A(gate, A(tiny ^ 1, p)), allof([ex[d], tiny, t]))

            for kind, k in sorted(set(normal) | set(tinycode)):
                mn = normal[kind, k]
                mt = tinycode[kind, k]
                if kind == "e":
                    controls[k].append(A(gate, A(tiny ^ 1, predicate(mn))))
                    controls[k].append(allof([ex[d], tiny, predicate(mt)]))
                elif kind == "s":
                    for row in out[1:]:
                        row.append(allof([gate, ex[top], predicate(mn)]))
                else:
                    clip = normal["s", 0] & mn
                    if k == 0 and clip:
                        smaller = (
                            A(ex[top] ^ 1, ex[top - 1] ^ 1) if not d else ex[top] ^ 1
                        )
                        sat = clip if d else 1 << (h * h - 1)
                        out[k].append(allof([gate, smaller, tiny ^ 1, predicate(clip)]))
                        mn &= ~clip
                        if d == 0:
                            out[k].append(
                                allof([gate, ex[top - 1], predicate(clip ^ sat)])
                            )
                    if d <= 1:
                        z = anyof(ex[d : m + 2])
                        out[k].append(allof([gate, z ^ 1, predicate(mn)]))
                        for base in range(d, m + 2):
                            out[k].append(
                                allof(
                                    [
                                        ex[base],
                                        eq(f, base - d),
                                        predicate(masks(d, base)["f", k]),
                                    ]
                                )
                            )
                    else:
                        out[k].append(emit(mn, mt))
        for delta, terms in controls.items():
            pred = anyof(terms)
            c = 0
            for t, v in enumerate(e):
                k = delta >> t & 1
                out[m + t].append(
                    allof(
                        [pred, X(v, c) ^ k, anyof(ex[:-delta]) ^ 1 if delta < 0 else 1]
                    )
                )
                c = (O if k else A)(v, c)

    emit_side(0, a, b)
    emit_side(1, b, a)
    return [anyof(row) for row in out] + [sign]


def folded(g, m, style):
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    allof, anyof = g.AND_n, g.OR_n

    def add(u, v, c):
        out = []
        for p, q in zip(u, v):
            t = X(p, q)
            out.append(X(t, c))
            c = O(A(p, q), A(t, c))
        return out, c

    def pick(c, u, v):
        return [M(c, p, q) for p, q in zip(u, v)]

    def eq(u, k):
        return allof(b ^ 1 ^ (k >> i & 1) for i, b in enumerate(u))

    def effective(e):
        return [O(e[0], anyof(e[1:]) ^ 1)] + e[1:]

    a, b = g.inputs[:8], g.inputs[8:]
    nan = O(allof(a[:7]), allof(b[:7]))
    sub = X(a[7], b[7])
    ea, eb = a[m:7], b[m:7]
    same = anyof(X(p, q) for p, q in zip(a[: m + 1], b[: m + 1])) ^ 1
    e1, e2 = effective(ea), effective(eb)
    if "raw" in style:
        e1, e2 = ea, eb
    diff, ge = add(e1, [v ^ 1 for v in e2], 1)
    order = 0
    for p, q in zip(a[: m + 1], b[: m + 1]):
        order = g.MAJ(p ^ 1, q, order)
    # Effective exponent 1 merges raw exponents 0 and 1.
    flip = O(ge ^ 1, A(eq(diff, 0), order))
    same = A(same, eq(diff, 0))
    sign = allof([nan ^ 1, M(flip, b[7], a[7]), A(sub, same) ^ 1])
    e = pick(flip, e2, e1)
    top = allof(e)
    x = pick(flip, b[:m], a[:m]) + [O(anyof(ea), anyof(eb))]
    y = pick(flip, a[:m], b[:m]) + [A(anyof(ea), anyof(eb))]
    if "raw" in style:
        e = effective(e)
        den = A(x[m], y[m] ^ 1)
        y = pick(den, [0] + y[:-1], y)
    gaps = []
    for k in range(m + 3):
        if not k:
            gaps.append(eq(diff, 0))
        else:
            gaps.append(M(ge, eq(diff, k), eq(diff, -k)))

    def aligned(i):
        return anyof(A(gap, y[i + d]) for d, gap in enumerate(gaps) if 0 <= i + d <= m)

    small = [aligned(i) for i in range(m + 1)]
    guard, q = aligned(-1), aligned(-2)
    sticky = anyof(A(gap, anyof(y[: d - 2])) for d, gap in enumerate(gaps) if d > 2)
    tail = O(q, sticky)
    half = X(guard, A(q, O(sticky, guard)))
    # The integer floor before injecting the selected rounding carry.
    z, c = add(x, [X(sub, t) for t in small], 0)
    z.append(X(c, sub))
    lower = A(sub, z[m] ^ 1)
    upper = A(sub ^ 1, c)
    norm = X(sub, A(guard, O(tail, X(sub, z[0]))))
    cin = M(
        lower, O(guard, A(q, sticky)) ^ 1, M(upper, anyof([guard, tail, z[1]]), norm)
    )
    res, _ = add(z, [0] * len(z), cin)
    # Addition or subtraction can cross one bin by rounding.
    up = res[m + 1]
    frac = pick(up, res[1 : m + 1], res[:m])

    def step(e, inc):
        t, _ = add(e, [inc ^ 1] * len(e), inc)
        return t

    high = A(
        sub ^ 1,
        O(A(top, O(up, allof(frac))), A(eq(e, (1 << len(e)) - 2), A(up, allof(frac)))),
    )

    # Each shift can stop early at the smallest exponent. The
    # final bit in the half-unit position only contributes exponent.
    ext = [half] + res
    shifts = []
    active = up ^ 1
    fields = [[] for i in range(m)]
    for j in range(m + 2):
        if j:
            active = A(active, eq(e, j) ^ 1)
        lead = ext[m + 1 - j]
        shifts.append(A(active, lead))
        take = A(active, O(lead, eq(e, j + 1)))
        for i, row in enumerate(fields):
            if i + 1 >= j:
                row.append(A(take, ext[i + 1 - j]))
        active = A(active, lead ^ 1)
    frac = [O(A(up, res[i + 1]), anyof(row)) for i, row in enumerate(fields)]
    if "binary" in style:
        delta = [
            anyof(t for j, t in enumerate(shifts) if -j >> k & 1) for k in range(len(e))
        ]
        out, _ = add(e, delta, up)
        out = [A(v, O(up, anyof(shifts))) for v in out]
    else:
        values = [
            add(e, [(-j >> k) & 1 for k in range(len(e))], 0)[0] for j in range(m + 2)
        ]
        out = [
            anyof(A(t, v) for t, v in zip(shifts + [up], row))
            for row in zip(*values, step(e, 1))
        ]
    return (
        [O(nan, A(frac[0], high ^ 1))]
        + [O(v, O(nan, high)) for v in frac[1:] + out]
        + [sign]
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("bench", choices=["ex245", "ex240"])
    p.add_argument("output", type=Path)
    p.add_argument(
        "--style",
        choices=(
            "row",
            "col",
            "colblend",
            "rowblend",
            "fold",
            "binary",
            "raw",
            "rawbinary",
        ),
        default="col",
    )
    args = p.parse_args()
    g = AIG(16)
    z = (build if args.style.startswith(("row", "col")) else folded)(
        g, 2 if args.bench == "ex245" else 3, args.style
    )
    print(g.write(args.output, z), [g.depth(t) for t in z])
    assert g.simulate(z) == reference_columns(__import__(args.bench).f, 16, 8)
