#!/usr/bin/env python3
"""Exact sinh for bf16 and fp16. Near zero, accumulate the rounded cubic
remainder in ulps. Farther out, use a log phase shared across binades or a
dyadic line per segment, patching the exact result at residual exceptions.
Run from a scratch directory with ABC in PATH.
"""

import argparse
import importlib
import math
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from structured_lib import G, instantiate


def rom(g, xs, ys, w):
    assert len(ys) == 1 << len(xs)
    cols = [sum(((v >> j) & 1) << i for i, v in enumerate(ys)) for j in range(w)]
    full = (1 << len(ys)) - 1
    live = sorted(set(cols) - {0, full})
    m = {0: 0, full: 1}
    if live:
        with TemporaryDirectory(dir=".") as tmp:
            p = Path(tmp)
            (p / "t.truth").write_text("".join(f"{v:0{len(ys)}b}\n" for v in live))
            cmd = "read_truth -xf t.truth; collapse; sop; fx; strash; dc2; balance; write_aiger t.aig"
            subprocess.run(["abc", "-q", cmd], cwd=p, check=True, capture_output=True)
            m.update(zip(live, instantiate(g, p / "t.aig", xs)))
    return [m[c] for c in cols]


def add(g, a, b):
    if g.fast:
        base = [g.XOR(x, y) for x, y in zip(a, b)]
        prop = list(base)
        gen = [g.AND(x, y) for x, y in zip(a, b)]
        step = 1
        while step < len(a):
            for i in range(step, len(a)):
                if i & step:
                    j = (i // step) * step - 1
                    gen[i] = g.OR(gen[i], g.AND(prop[i], gen[j]))
                    prop[i] = g.AND(prop[i], prop[j])
            step *= 2
        return [g.XOR(v, c) for v, c in zip(base, [0] + gen)]
    carry = 0
    ss = []
    for x, y in zip(a, b):
        t = g.XOR(x, y)
        ss.append(g.XOR(t, carry))
        carry = g.OR(g.AND(x, y), g.AND(t, carry))
    return ss


def bits(n, w):
    return [(n >> j) & 1 for j in range(w)]


def phase(g, m, e, b, rows, a):
    # Two small tables for the constant product, shifted after addition.
    M, Q, R = len(m), a.q, a.r
    D = 1 << M
    h = M // 2
    C = math.log2(math.e) * (1 << Q) / D
    lo = [round(i * C) for i in range(1 << h)]
    hi = [round((D + (i << h)) * C) for i in range(1 << (M - h))]
    top = max(rows)
    phase_width = Q + 2
    if a.static:
        h = 0
        hi = [round((D + i) * C) for i in range(D)]
        p = rom(g, m, hi, phase_width)
    else:
        p = add(g, rom(g, m[:h], lo, phase_width), rom(g, m[h:], hi, phase_width))
    # For k >= 1, exponent low bits encode k - 1.
    p += [0] * (top - 1)
    for i in range((top - 1).bit_length()):
        s = 1 << i
        p = [g.MUX(e[i], x, y) for x, y in zip([0] * s + p, p)]
    p = p[Q - 1 - R :]
    E = 15 - M
    print("phase product + shifter", len(g.nodes))

    # In each coarse phase bucket the output usually changes once.
    # Represent the transition by a threshold on the fine bits.
    def f(t):
        return round(D * (2 ** ((t + 0.5) / (1 << R)) - 1))

    if a.direct:
        table = [min(D - 1, f(i)) for i in range(1 << R)]
        y = rom(g, p[:R], table, M) + add(g, (p[R:] + [0] * E)[:E], bits(b - 1, E))

        def approx(k, i):
            t = (hi[i >> h] + lo[i % (1 << h)]) >> (Q - k - R)
            return ((b - 1 + (t >> R)) << M) + table[t % (1 << R)]

        return patch(g, m, e, b, rows, y, approx)
    u = R - a.hi
    H = 1 << u
    tab = []
    for i in range(1 << a.hi):
        vals = [f(i * H + j) for j in range(H)]
        base = vals[H // 2]
        cut = sum(v < base for v in vals)
        if cut == 0:
            cut = sum(v == base for v in vals)
            base += 1
        tab.append(((base - 1) << (u + 1)) + (H - cut))
    ramp = rom(g, p[u:R], tab, M + u + 2)
    inc = add(g, p[:u] + [0], ramp[: u + 1])[-1]
    F = ramp[u + 1 :]
    out = add(g, F[:M] + (p[R:] + [0] * E)[:E], [inc] + [0] * (M - 1) + bits(b - 1, E))
    print("phase with ramp", len(g.nodes))

    def predict(k, i):
        t = (hi[i >> h] + lo[i % (1 << h)]) >> (Q - k - R)
        v = tab[(t % (1 << R)) >> u]
        return (
            ((b - 1 + (t >> R)) << M) + (v >> (u + 1)) + (int((v % H) + (t % H) >= H))
        )

    return patch(g, m, e, b, rows, out, predict)


def patch(g, m, e, b, rows, out, predict):
    w = (len(rows) - 1).bit_length()
    D = 1 << len(m)
    T = [0] * (D << w)
    n = len(g.nodes)
    for k, ys in rows.items():
        i0 = ((b + k) % (1 << w)) * D
        err = [
            y ^ predict(k, i) if y != (2 * b + 1) * D else 0 for i, y in enumerate(ys)
        ]
        print(k, "exceptions", sum(bool(v) for v in err))
        T[i0 : i0 + D] = err
    cor = rom(g, m + e[:w], T, 15)
    print("patch cost", len(g.nodes) - n)
    return [g.XOR(x, y) for x, y in zip(out, cor)]


def fit(ys, Q, cv):
    """Optimize dyadic slope and intercept for exact hits on rounded values."""
    if len(ys) == 1:
        return (ys[0] * Q - cv[0], 0)
    n = len(ys) - 1
    center = round(((ys[-1] - ys[0]) * Q - cv[n] + cv[0]) / n)
    best = (-1, 0, 0)
    for b in range(max(0, center - 2 * Q // n - 2), center + 2 * Q // n + 3):
        # y <= (a+b*i)/Q < y+1 is an interval for a. Find maximum overlap.
        v = sorted(y * Q - b * i - cv[i] for i, y in enumerate(ys))
        l = 0
        for r, x in enumerate(v):
            while x - v[l] >= Q:
                l += 1
            if r - l + 1 > best[0]:
                best = r - l + 1, x, b
    return best[1:]


def segmented(g, m, e, b, rows, a):
    """Truncated quadratic around the segment midpoint, common per binade."""
    M = len(m)
    w = (len(rows) - 1).bit_length()
    Q = 1 << a.q
    L = (
        {k: a.lo for k in rows}
        if a.arch == "line"
        else dict(zip(rows, map(int, a.widths), strict=True))
    )
    W = 15 + a.q
    coeffs = {}
    curv = {}
    for k, ys in rows.items():
        U = 1 << L[k]
        c = round(0.71 * Q * 2 ** (2 * k - M)) if a.quad else 0
        curv[k] = [c * (i - U // 2) ** 2 for i in range(U)]
        for j in range(0, len(ys), U):
            block = [v for v in ys[j : j + U] if v != (2 * b + 1) << M]
            if not block:
                continue
            p, s = fit(block, Q, curv[k])
            coeffs[k, j >> L[k]] = p + (s << W)
    # The extra low bits of a longer segment enter the common multiplier
    # only where they are not used in the coefficient address.
    low = min(L.values())
    high = max(L.values())
    mult = list(m[:low])
    for i in range(low, high):
        en = [0] * (1 << w)
        for k in L:
            en[(b + k) % (1 << w)] = int(L[k] > i)
        mult.append(g.AND(m[i], rom(g, e[:w], en, 1)[0]))
    table = [0] * (1 << (M - low + w))
    for k in L:
        for j in range(1 << (M - low)):
            table[((b + k) % (1 << w) << (M - low)) + j] = coeffs.get(
                (k, j >> (L[k] - low)), 0
            )
    A = rom(g, m[low:] + e[:w], table, max(table).bit_length())
    print("arc coefficients", len(g.nodes))
    cols = [[v] for v in A[:W]]
    if any(map(any, curv.values())):
        cwidth = max(L[k] for k, c in curv.items() if any(c))
        vals = [0] * (1 << (w + cwidth))
        for k in L:
            for j in range(1 << cwidth):
                vals[((b + k) % (1 << w) << cwidth) + j] = curv[k][j % len(curv[k])]
        correction = rom(g, m[:cwidth] + e[:w], vals, max(vals).bit_length())
        for i, x in enumerate(correction):
            cols[i].append(x)
    print("with curvature", len(g.nodes))
    for i, x in enumerate(mult):
        for j, y in enumerate(A[W:]):
            cols[i + j].append(g.AND(x, y))
    y = reduce_cols(g, cols)[a.q :]
    print("arc incl multiply", len(g.nodes))

    def predict(k, i):
        ps = coeffs[k, i >> L[k]]
        t = i % (1 << L[k])
        return (ps % (1 << W) + (ps >> W) * t + curv[k][t]) // Q

    return patch(g, m, e, b, rows, y, predict)


def reduce_cols(g, cols):
    W = len(cols)
    while max(map(len, cols)) > 2:
        nxt = [[] for _ in range(W + 1)]
        for i, col in enumerate(cols):
            col.sort(key=g.lev, reverse=True)
            while len(col) >= 3:
                x, y, z = col.pop(), col.pop(), col.pop()
                t = g.XOR(x, y)
                nxt[i].append(g.XOR(t, z))
                nxt[i + 1].append(g.OR(g.AND(x, y), g.AND(t, z)))
            nxt[i].extend(col)
        cols = nxt[:W]
    return add(g, *zip(*[(c + [0, 0])[:2] for c in cols]))


def cubic(g, m, e, b, rows, split):
    """Share the leading x^3/6 correction, with two bits of shift per binade."""
    M = len(m)
    D = 1 << M
    low = min(rows)
    w = (split - low - 1).bit_length()
    scale = 2 ** (2 * (split - 1))
    c = [int((D + i) ** 3 * scale / (3 * D * D)) for i in range(D)]
    width = max(c).bit_length()
    p = rom(g, m, c, width)
    print("cube table", len(g.nodes))
    tbl = [0] * (1 << w)
    err = [0] * (D << w)
    for k in range(low, split):
        addr = (k + b) % (1 << w)
        shift = 2 * (split - 1 - k)
        tbl[addr] = 1 << (shift // 2)
        for i in range(D):
            pred = ((c[i] >> shift) + 1) // 2
            err[addr * D + i] = pred ^ (rows[k][i] - (b + k) * D - i)
    selectors = rom(g, e[:w], tbl, split - low)
    shifted = [
        g.OR_n(
            g.AND(en, p[i + 2 * j])
            for j, en in enumerate(selectors)
            if i + 2 * j < width
        )
        for i in range(width)
    ]
    pred = add(g, shifted + [0], bits(1, width + 1))[1:]
    print("cube exceptions", sum(bool(x) for x in err))
    patch = rom(g, m + e[:w], err, width)
    return [g.XOR(x, y) for x, y in zip(pred, patch)] + [0] * (15 - width)


def build(a):
    f = importlib.import_module(a.bench).f
    M, b, low, top = (7, 127, -4, 6) if a.bench == "ex208" else (10, 15, -5, 3)
    D = 1 << M
    if not low < a.split <= top:
        raise ValueError("split must lie inside the active binades")
    g = G(16)
    g.fast = a.fast
    x = g.inputs
    m, e = x[:M], x[M:15]
    rows = {k: [f((k + b) * D + i) for i in range(D)] for k in range(low, top + 1)}
    split = a.split
    big = {k: v for k, v in rows.items() if k >= split}
    core = (phase if a.arch == "phase" else segmented)(g, m, e, b, big, a)
    print("big total", len(g.nodes))
    w = (split - low - 1).bit_length()
    T = [0] * (D << w)
    for k in range(low, split):
        i0 = ((b + k) % (1 << w)) * D
        T[i0 : i0 + D] = [y - ((b + k) * D + i) for i, y in enumerate(rows[k])]
    n = len(g.nodes)
    delta = cubic(g, m, e, b, rows, split) if a.cube else rom(g, m + e[:w], T, 15)
    print("near delta", len(g.nodes) - n)
    near = add(g, x[:15], delta)
    E = 15 - M
    fe = [
        (
            0
            if i == 0
            else 1
            if i < b + low
            else 2
            if i < b + split
            else 4
            if i <= b + top
            else 8
        )
        | (16 if i == b + top else 0)
        | (32 if i == 2 * b + 1 else 0)
        for i in range(1 << E)
    ]
    tiny, small, large, inf, tlast, ismax = rom(g, e, fe, 6)
    nan = g.AND(ismax, g.OR_n(m))
    ov = g.AND(tlast, rom(g, m, [int(v == (2 * b + 1) * D) for v in rows[top]], 1)[0])
    large = g.AND(large, ov ^ 1)
    inf = g.OR(inf, ov)
    outputs = [
        g.OR_t(
            [
                g.AND(tiny, x[j]),
                g.AND(small, near[j]),
                g.AND(large, core[j]),
                inf if j >= M else nan if j == M - 1 else 0,
            ]
        )
        for j in range(15)
    ]
    outputs.append(g.AND(x[15], nan ^ 1))
    truth = [f(i) for i in range(65536)]
    for j, c in enumerate(g.simulate(outputs)):
        got = c.to_bytes(8192, "little")
        for i in range(65536):
            assert (got[i >> 3] >> (i % 8)) & 1 == (truth[i] >> j) & 1, (i, j)
    print("raw", g.write(a.out, outputs))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=["ex208", "ex228"])
    parser.add_argument("arch", choices=["phase", "line", "arc"])
    parser.add_argument("--split", type=int, default=1)
    parser.add_argument("--q", type=int, default=17)
    parser.add_argument("--r", type=int, default=10)
    parser.add_argument("--hi", type=int, default=7)
    parser.add_argument("--lo", type=int, default=4)
    parser.add_argument("--out", required=True)
    parser.add_argument("--widths", default="665444")
    parser.add_argument("--quad", action="store_true")
    parser.add_argument("--fast", action="store_true")
    parser.add_argument("--direct", action="store_true")
    parser.add_argument("--static", action="store_true")
    parser.add_argument("--cube", action="store_true")
    a = parser.parse_args()
    if a.arch == "phase" and (
        a.split != 1
        or a.q < a.r + (6 if a.bench == "ex208" else 3)
        or (not a.direct and a.r <= a.hi)
    ):
        parser.error(
            "phase requires split 1, q >= r + maximum exponent and r > hi for ramps"
        )
    if a.cube and (a.split > 0 or a.split < -2):
        parser.error("use cubic correction with split -2 through 0")
    build(a)
