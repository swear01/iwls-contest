#!/usr/bin/env python3
"""Generate E5M2/E4M3 add AIGs with split exponent and cancellation decoders."""

import argparse
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(g, m, style):
    H = 1 << m
    E = 7 - m
    top = (1 << E) - 1
    A, O, X = g.AND, g.OR, g.XOR

    def union(xs):
        xs = set(xs) - {0}
        while len(xs) > 1:
            x, y = sorted(xs, key=lambda k: (g.depth(k), k))[:2]
            xs -= {x, y}
            xs.add(O(x, y))
        return next(iter(xs), 0)

    def eq(bits, n):
        return g.AND_n([x ^ 1 ^ (n >> i & 1) for i, x in enumerate(bits)])

    def decode(bits):
        return [eq(bits, i) for i in range(1 << len(bits))]

    def mask(rows, cols, fn):
        # Group identical row cofactors to share rounding thresholds.
        terms = defaultdict(list)
        for i, r in enumerate(rows):
            terms[union(c for j, c in enumerate(cols) if fn(i, j))].append(r)
        return union(A(c, union(rs)) for c, rs in terms.items())

    def gt(x, y):
        if len(x) == 1:
            return A(x[0], y[0] ^ 1)
        k = len(x) // 2
        same = g.AND_n([g.XNOR(u, v) for u, v in zip(x[k:], y[k:])])
        return O(gt(x[k:], y[k:]), A(same, gt(x[:k], y[:k])))

    a, b = g.inputs[:8], g.inputs[8:]
    sub = X(a[7], b[7])
    nan = O(g.AND_n(a[:7]), g.AND_n(b[:7]))
    sign = union([A(a[7], b[7]), A(a[7], gt(a[:7], b[:7])), A(b[7], gt(b[:7], a[:7]))])
    frac = [[] for _ in range(m)]
    exp = [[nan] for _ in range(E)]
    sat = [nan]

    def round_code(v, d):
        """Return rounded code relative to the larger exponent, in fraction LSBs."""
        s = v.bit_length() - m - 1
        q, r = divmod(v, 1 << s)
        q += 2 * r > 1 << s or (2 * r == 1 << s and q & 1)
        return (s - d - 1) * H + q

    ordered = [(a, b), (b, a)]
    swapped = style.startswith("sort")
    if swapped:
        flip = gt(b[m:7], a[m:7])
        ordered = [tuple([g.MUX(flip, q, p) for p, q in zip(x, y)] for x, y in ordered)]

    def emit_order(side, x, y):
        e, f = x[m:7], y[m:7]
        u, v = (a[m:7], b[m:7]) if swapped else (e, f)
        hi, hj = decode(u[2:]), decode(v[2:])
        lo, lj = decode(u[:2]), decode(v[:2])

        def signed_gap(d):
            return union(
                A(
                    mask(hi, hj, lambda i, j, k=k: i - j == k),
                    mask(lo, lj, lambda i, j, k=k: i - j == d - 4 * k),
                )
                for k in (d // 4, d // 4 + 1)
            )

        def gap(d):
            if swapped and d:
                return O(signed_gap(-d), signed_gap(d))
            return signed_gap(d)

        high = eq(e, top)
        ex = decode(e)
        if not side:
            # The only carry into the reserved code from exponent top-1.
            sat.append(
                g.AND_n([gap(0), eq(e, top - 1), sub ^ 1, g.AND_n(x[:m] + y[:m])])
            )
        fx, fy = decode(x[:m]), decode(y[:m])
        # At a raw exponent of zero the effective significand is twice the fraction.
        z = eq(f, 0)
        sm = [
            O(
                A(z, fy[i // 2]) if i % 2 == 0 else 0,
                A(z ^ 1, fy[i - H]) if i >= H else 0,
            )
            for i in range(H * 2)
        ]
        control = defaultdict(list)
        tight = defaultdict(list)
        gaps = [gap(d) for d in range(m + 3)]
        distant = union(gaps) ^ 1 if swapped else A(gt(e, f), union(gaps[1:]) ^ 1)
        control[0].append(distant)
        for i in range(m):
            frac[i].append(A(distant, x[i]))

        def emit(sel, col, fn):
            # Reserved values -2*H-t store the exact cancellation residual
            # t in half units of the larger input, before left normalization.
            values = [[fn(i, j) for j in range(len(col))] for i in range(H)]

            def test(pred):
                if style in ("transpose", "sortcol", "fusecol", "sortfusecol"):
                    return mask(col, fx, lambda j, i: pred(values[i][j]))
                return mask(fx, col, lambda i, j: pred(values[i][j]))

            for i in range(m):
                frac[i].append(
                    A(
                        sel,
                        test(lambda v, i=i: v is not None and v >= -H and v >> i & 1),
                    )
                )
            for k in (-1, 0, 1):
                control[k].append(
                    A(sel, test(lambda v, k=k: v is not None and v // H == k))
                )
            for t in range(1, 2 * H):
                tight[t].append(A(sel, test(lambda v, t=t: v == -2 * H - t)))
            sat.append(A(A(sel, high), test(lambda v: v is not None and v >= H - 1)))

        if not side:
            normal = A(gaps[0], ex[0] ^ 1)
            emit(A(normal, sub ^ 1), fy, lambda i, j: round_code(2 * H + i + j, 0))
            emit(
                A(normal, sub),
                fy,
                lambda i, j: -2 * H - 2 * abs(i - j) if i != j else None,
            )
            tiny = A(gaps[0], ex[0])
            tiny_bits = frac + [exp[0]]
            for k in range(m + 1):
                v = g.MUX(
                    sub,
                    mask(fx, fy, lambda i, j, k=k: abs(i - j) >> k & 1),
                    mask(fx, fy, lambda i, j, k=k: (i + j) >> k & 1),
                )
                tiny_bits[k].append(A(tiny, v))

        def gap_code(d, minus, i, j):
            value = ((H + i) << d) + (-j if minus else j)
            if d == 1 and value < 2 * H:
                return -2 * H - value
            return round_code(value, d)

        if "fuse" in style:
            # Merge every (gap, smaller operand, sign) with identical output
            # for all fractions of the larger operand, before combining rows.
            columns = defaultdict(list)
            for d, gate in enumerate(gaps[1:], 1):
                for minus in (0, 1):
                    active = A(gate, sub ^ (1 - minus))
                    for j, bit in enumerate(sm):
                        key = tuple(gap_code(d, minus, i, j) for i in range(H))
                        columns[key].append(A(active, bit))
            keys = list(columns)
            emit(1, [union(v) for v in columns.values()], lambda i, j: keys[j][i])
        else:
            for d, gate in enumerate(gaps[1:], 1):
                emit(A(gate, sub ^ 1), sm, lambda i, j, d=d: gap_code(d, False, i, j))
                emit(A(gate, sub), sm, lambda i, j, d=d: gap_code(d, True, i, j))

        # Normalized cancellation and tiny corrections share their shift decoder.
        for t, gates in tight.items():
            trigger = union(gates)
            shift = m + 2 - t.bit_length()
            control[-shift].append(trigger)
            for i in range(m):
                valid = [
                    ex[v] for v in range(1, shift + 1) if ((t << (v - 1)) >> 1) >> i & 1
                ]
                if t << (shift - 1) >> i & 1:
                    valid.append(union(ex[: shift + 1]) ^ 1)
                frac[i].append(A(trigger, union(valid)))

        for k, gates in control.items():
            sel = union(gates)
            for i in range(E):
                if k == 1:
                    cand = X(e[i], g.AND_n(e[:i]))
                elif k < 0:
                    carry = 0
                    for j in range(i):
                        carry = (O if -k >> j & 1 else A)(e[j] ^ 1, carry)
                    cand = A(X(e[i], carry) ^ (-k >> i & 1), union(ex[:-k]) ^ 1)
                else:
                    cand = e[i]
                exp[i].append(A(sel, cand))

    for side, (x, y) in enumerate(ordered):
        emit_order(side, x, y)
    overflow = union(sat)
    return (
        [O(nan, A(union(frac[0]), overflow ^ 1))]
        + [O(overflow, union(v)) for v in frac[1:] + exp]
        + [A(sign, nan ^ 1)]
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bench", choices=["ex240", "ex245"])
    cli.add_argument("output", type=Path)
    cli.add_argument(
        "--style",
        default="rows",
        choices=[
            "rows",
            "transpose",
            "sort",
            "sortcol",
            "fuse",
            "fusecol",
            "sortfuse",
            "sortfusecol",
        ],
    )
    args = cli.parse_args()
    g = AIG(16)
    outputs = build(g, 2 if args.bench == "ex245" else 3, args.style)
    print(g.write(args.output, outputs), [g.depth(v) for v in outputs])
