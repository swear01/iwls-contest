#!/usr/bin/env python3
"""Exact tanh and sigmoid via exponent windows, segment models and a residual.

k counts high mantissa bits used to choose the segment (or Gray stride).
fitH maximizes exact matches using H fractional bits and a signed correction.
shift and local select power-of-two slopes for the full or low mantissa.
modW limits the sum to W bits. For tanh, gateW and diffW share the
identity path with a W-bit modular addition or subtraction.
rev reverses table inputs before ABC mux synthesis.

python3 gen/seed8/sig.py ex230 fit7 5 --script rev --prefix --out ex230.aig

python3 gen/seed8/sig.py ex209 shift 1 --out example.aig
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
import fpunary as fp
import fpunary_abc as fa
from aiglib import AIG


def table(g, xs, vals, bits, script):
    if script == "rev":
        order = [int(f"{v:0{len(xs)}b}"[::-1], 2) for v in range(len(vals))]
        vals = [vals[i] for i in order]
        xs = xs[::-1]
        script = "mux"
    cols = [
        int("".join("1" if (y >> j) & 1 else "0" for y in reversed(vals)), 2)
        for j in range(bits)
    ]
    return fa.table(g, cols, len(xs), xs, script)


def fit(ys, frac):
    """Choose floor((A + B*u) / 2**frac) to maximize exact matches."""
    unit = 1 << frac
    length = len(ys)
    slope = (ys[-1] - ys[0]) * unit / (length - 1)
    best = None
    for b in range(max(0, round(slope) - 2), round(slope) + 3):
        errors = sorted(y * unit - b * u for u, y in enumerate(ys))
        left = 0
        for j, right in enumerate(errors):
            while errors[left] + unit <= right:
                left += 1
            cost = (
                left - j,
                max(right - errors[0], errors[-1] + unit - right),
                b.bit_count(),
            )
            if best is None or cost < best[0]:
                best = cost, right, b
    _, a, b = best
    corr = [y - ((a + b * u) >> frac) for u, y in enumerate(ys)]
    return a, b, corr


def compress(g, cols):
    """Reduce the earliest arriving bits first, then use one prefix adder."""
    partial, carry = [], []
    for i, bits in enumerate(cols):
        while len(bits) >= 3:
            bits.sort(key=g.depth)
            s, c = fp.full_add(g, *bits[:3])
            bits[:3] = [s]
            if i + 1 < len(cols):
                cols[i + 1].append(c)
        partial.append(bits[0])
        carry.append(bits[1] if len(bits) == 2 else 0)
    return fp.prefix_add(g, partial, carry)[0]


def build(bench, arch, k, script="mux", prefix=False, cut=50):
    d = fp.window_decomp(bench)
    if not 0 <= k < d.M or (arch == "gray" and k == 0):
        raise ValueError(
            "k must be smaller than the mantissa width and Gray stride must be positive"
        )
    g = AIG(16)
    x = g.inputs
    m, e, s = x[: d.M], x[d.M : 15], x[15]
    addr = m + e[: d.b] + ([s] if d.sdep else [])
    n, M = len(addr), d.M
    rows = [0] * (1 << n)
    for (u, el, sg), y in d.core.items():
        rows[u + (el << M) + (sg << (M + d.b))] = y
    if arch.startswith(("gate", "diff")):
        diff = arch.startswith("diff")
        if not d.odd:
            raise ValueError("gate is specific to tanh")
        # Share the identity path and the slope-one predictor.
        w = int(arch[4:])
        if w > M + d.b:
            raise ValueError("gate slice must fit in the address")
        mask = (1 << w) - 1
        block = 1 << (M - k)
        controls, resid = [], []
        for i in range(0, len(rows), block):
            ys = rows[i : i + block]
            a = int(100 * (ys[-1] - ys[0]) >= cut * block)
            controls.append(a)
            resid.extend(
                (((y - a * (i + j)) * (-1 if diff else 1)) & mask) | (y & ~mask)
                for j, y in enumerate(ys)
            )
        slope = table(g, addr[M - k :], controls, 1, "sop")[0]
        p = len(g.nodes)
        r = table(g, addr, resid, 15, script)
        q = len(g.nodes)
        cols, nf = fp.window_fe_cols(d)
        fe = fa.table(g, cols, nf, e + [s, g.OR_n(m)], "sop")
        sel, ident = fe[16:]
        active = g.OR(ident, g.AND(sel, slope))
        first = [g.AND(v, active if j < w else ident) for j, v in enumerate(x[:15])]
        # For the subtractive form, ~(~x + D) gives x-D modulo 2**w.
        if diff:
            first[:w] = [v ^ 1 for v in first[:w]]
            carry = 0
            for j in range(w):
                fe[j], carry = g.XOR(fe[j], carry), g.OR(fe[j], carry)
        second = [g.OR(g.AND(sel, b), v) for b, v in zip(r, fe)]
        t = len(g.nodes)
        core = (fp.prefix_add if prefix else fp.ripple_add)(g, first[:w], second[:w])[0]
        if diff:
            core = [v ^ 1 for v in core]
        core.extend(g.OR(a, b) for a, b in zip(first[w:], second[w:]))
        core.append(g.OR(g.AND(sel, s), g.OR(g.AND(ident, s), fe[15])))
        print(
            bench,
            arch,
            k,
            script,
            "pred",
            p,
            "table",
            q - p,
            "fe",
            t - q,
            "add",
            len(g.nodes) - t,
            end=" ",
        )
        return g, core
    if arch.startswith("fit"):
        h = int(arch[3:])
        width = 15 + h
        block = 1 << (M - k)
        terms, fixes = [], []
        for i in range(0, len(rows), block):
            ys = rows[i : i + block]
            if d.sdep and (i >> (n - 1)):
                ys = [y ^ 32767 for y in ys]
            a, b, corr = fit(ys, h)
            terms.append((a % (1 << width)) + (b << width))
            fixes.extend(corr)
        lut = table(g, addr[M - k :], terms, max(terms).bit_length(), script)
        p = len(g.nodes)
        bits = max(max(fixes), -min(fixes)).bit_length() + 1
        corr = table(g, addr, fixes, bits, script)
        q = len(g.nodes)
        cols = [[v] for v in lut[:width]]
        for j in range(15):
            cols[h + j].append(corr[min(j, bits - 1)])
        for j, c in enumerate(lut[width:]):
            for i, u in enumerate(m[: M - k]):
                if i + j < width:
                    cols[i + j].append(g.AND(c, u))
        core = (compress(g, cols) if prefix else fp.reduce_columns(g, cols, "ripple"))[
            h:
        ]
        if d.sdep:
            core = [g.XOR(s, b) for b in core]
    elif arch == "gray":
        # Encode changes in the output word by adjacent bits or longer strides.
        p = 0
        gray = table(g, addr, [v ^ (v >> k) for v in rows], 15, script)
        q = len(g.nodes)
        core = list(gray)
        for j in reversed(range(15 - k)):
            if prefix:
                core[j] = g.XOR_n(gray[j::k])
            else:
                core[j] = g.XOR(gray[j], core[j + k])
    else:
        block = 1 << (M - k)
        shifts = [0, 1, 2, 4, 8, 16, 32, 64] if d.sdep else [0, 1]
        controls, resid = [], []
        for i in range(0, len(rows), block):
            ys = rows[i : i + block]
            if d.sdep and (i >> (n - 1)):
                ys = [y ^ 32767 for y in ys]
            slope = (ys[-1] - ys[0]) / (block - 1)
            a = min(shifts, key=lambda a: abs(a - slope))
            controls.append(a)
            u = (i % (1 << M)) if arch != "local" else 0
            resid.extend(y - a * (u + j) for j, y in enumerate(ys))
        ctrl = table(g, addr[M - k :], controls, 7, "sop")
        inp = m if arch != "local" else m[: M - k]
        pred = [
            g.OR_n(
                g.AND(inp[j - sh], c)
                for sh, c in enumerate(ctrl)
                if 0 <= j - sh < len(inp)
            )
            for j in range(15)
        ]
        p = len(g.nodes)
        # Beyond the low arithmetic slice, direct threshold bits avoid ripple.
        w = int(arch[3:]) if arch.startswith("mod") else 15
        mask = (1 << w) - 1
        combined = [(r & mask) | (v & ~mask) for r, v in zip(resid, rows)]
        r = table(g, addr, combined, 15, script)
        q = len(g.nodes)
        core = (fp.prefix_add if prefix else fp.ripple_add)(g, r[:w], pred[:w])[0]
        if d.sdep:
            core = [g.XOR(s, b) for b in core]
        core.extend(r[w:])
    t = len(g.nodes)
    cols, nf = fp.window_fe_cols(d)
    fe = fa.table(g, cols, nf, e + [s, g.OR_n(m)], "sop")
    sel, ident = fe[16:]
    outs = [
        g.OR(g.OR(g.AND(sel, c), g.AND(ident, b)), v)
        for b, c, v in zip(x, core + [s if d.odd else 0], fe)
    ]
    print(
        bench,
        arch,
        k,
        script,
        "pred",
        p,
        "table",
        q - p,
        "add",
        t - q,
        "fe",
        len(g.nodes) - t,
        end=" ",
    )
    return g, outs


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=["ex209", "ex210", "ex229", "ex230"])
    ap.add_argument(
        "arch",
        choices=["shift", "local", "gray"]
        + ["fit" + str(i) for i in range(3, 10)]
        + ["mod" + str(i) for i in range(3, 15)]
        + ["gate" + str(i) for i in range(3, 11)]
        + ["diff" + str(i) for i in range(3, 11)],
    )
    ap.add_argument("k", type=int)
    ap.add_argument("--prefix", action="store_true")
    ap.add_argument(
        "--cut", type=int, default=50, help="gate or diff slope cutoff in percent"
    )
    ap.add_argument("--script", default="mux", choices=("sop", "mux", "rev"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    g, outputs = build(a.bench, a.arch, a.k, a.script, a.prefix, a.cut)
    assert fp.check_fast(a.bench, g, outputs)
    print(*g.write(a.out, outputs))
