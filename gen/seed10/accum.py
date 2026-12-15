"""Generate a narrow exact-alignment FP4 by FP4 plus FP8 FMA for ex254.

    python3 gen/seed10/accum.py out.aig --mode mod --finish inverse --direct

Use the exact product code (5 + EA + EB + carry, 8/9/12) and align only
six bits of the smaller magnitude. Quarter units and sticky suffice because
deep cancellation always leaves a multiple of a half unit. The shift and
packed backends share a leading-one detector. Spec rounds three windows.
Dual and inverse choose between adjacent sums without waiting for sticky.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(mode="bin", finish="shift", direct=False):
    # Construct the common DAG in a fixed order to make the AIG numbering
    # and ABC mappings reproducible. AIG.write prunes every unused cone.
    g = AIG(16)
    x = g.inputs
    M, either, X, H = g.AND, g.OR, g.XOR, g.MUX
    A, R = g.AND_n, g.OR_n

    def add(a, b, carry=0):
        out = []
        for i, j in zip(a, b):
            p = X(i, j)
            out.append(X(p, carry))
            carry = either(M(i, j), M(p, carry))
        return out, carry

    def decode(a, i):
        return A(u ^ (1 - (i >> k & 1)) for k, u in enumerate(a))

    # Normalized product coefficient is 8, 9 or 12.
    af = M(x[0], either(x[1], x[2]))
    bf = M(x[4], either(x[5], x[6]))
    pm = [M(af, bf), 0, X(af, bf)]
    cm = x[8:11]
    ce = x[11:15]
    p0 = either(decode(x[:3], 0), decode(x[4:7], 0))
    cz = decode(ce, 0)
    sp, sc = X(x[3], x[7]), x[15]
    sub = X(sp, sc)
    sat = M(A(x[9:15]), either(x[8], 1 ^ sub))
    nan = A(x[8:15])
    bypass = either(sat, p0)
    # E=1 with a clear hidden bit retains the denormal value. Even a tiny
    # subtractand can round 128 down to 120 at the binade boundary.
    ec = [either(ce[0], cz)] + ce[1:]
    if mode in ("bin", "mod", "fold"):
        tmp, cy = add(x[1:3], x[5:7], pm[0])
        pe, _ = add(tmp + [cy, 0], [1, 0, 1, 0])
        diff, ge = add(ec, [i ^ 1 for i in pe], 1)
        if mode == "fold":
            # Compute EC + !EA + !EB + !pm[0] + 4 modulo 16.
            # Two carry-save compressions keep product normalization off this path.
            a, b, c = x[1] ^ 1, x[5] ^ 1, pm[0] ^ 1
            d, e, f = x[2] ^ 1, x[6] ^ 1, ec[1]
            row0 = [X(X(a, b), c), X(X(d, e), f), ec[2] ^ 1, ec[3]]
            row1 = [ec[0], g.MAJ(a, b, c), g.MAJ(d, e, f), ec[2]]
            diff, _ = add(row0, row1)

        def gap(i):
            if mode == "bin":
                return M(ge ^ int(i < 0), decode(diff, i))
            # -11 <= EC-EP <= 10. Only +5 aliases (-11) modulo 16.
            return M(ce[3] if i == 5 else 1, decode(diff, i))
    else:
        sa = [decode(x[1:3], i) for i in range(4)]
        sb = [decode(x[5:7], i) for i in range(4)]
        es = [
            R(M(a, b) for i, a in enumerate(sa) for j, b in enumerate(sb) if i + j == k)
            for k in range(7)
        ]
        ps = [H(pm[0], ([0] + es)[i], (es + [0])[i]) for i in range(8)]
        pe = [R(y for j, y in enumerate(ps) if ((j + 5) >> i) & 1) for i in range(4)]
        ge = R(
            M(y, R(decode(ec, k) for k in range(j + 5, 16))) for j, y in enumerate(ps)
        )

        def gap(i):
            return R(
                M(y, decode(ec, j + 5 + i))
                for j, y in enumerate(ps)
                if 0 <= j + 5 + i < 16
            )

    if mode == "diag":
        # Share diagonals before the carry from multiplying two 1.5s.
        def diagonal(k):
            return R(
                M(v, decode(ec, 5 + j + k))
                for j, v in enumerate(es)
                if 0 <= 5 + j + k < 16
            )

        def gap(i):
            return H(pm[0], diagonal(i + 1), diagonal(i))

        ge0 = R(
            M(v, R(decode(ec, k) for k in range(j + 5, 16))) for j, v in enumerate(es)
        )
        ge = M(ge0, M(pm[0], diagonal(0)) ^ 1)
    eq = gap(0)
    lt = either(M(cm[2] ^ 1, pm[2]), M(pm[0], R(cm) ^ 1))
    c_big = M(ge, M(eq, lt) ^ 1)
    exp = [H(ge, c, p) for c, p in zip(ce, pe)]
    left = [H(c_big, c, p) for c, p in zip(cm, pm)] + [1]
    right = [H(c_big, p, c) for c, p in zip(cm, pm)] + [1 ^ cz]
    shifts = [eq] + [either(gap(i), gap(-i)) for i in range(1, 6)]
    # Two fractional bits and sticky suffice. Only an exponent gap
    # of 0 or 1 can cancel more than a single leading bit.
    sh = [
        R(M(en, right[j + i]) for i, en in enumerate(shifts) if 0 <= j + i < 4)
        for j in range(-2, 4)
    ]
    sticky = R([R(shifts) ^ 1] + [M(shifts[i], R(right[: i - 2])) for i in range(3, 6)])
    if direct:
        # Decode the direction and amount in parallel with the larger operand.
        groups = (
            [(eq, right)]
            + [(gap(i), pm + [1]) for i in range(1, 6)]
            + [(gap(-i), cm + [1 ^ cz]) for i in range(1, 6)]
        )
        amounts = [0] + list(range(1, 6)) * 2
        sh = [
            R(
                M(en, bits[j + i])
                for i, (en, bits) in zip(amounts, groups)
                if 0 <= j + i < 4
            )
            for j in range(-2, 4)
        ]
        sticky = R(
            [R(shifts) ^ 1]
            + [
                M(en, R(bits[: i - 2]))
                for i, (en, bits) in zip(amounts, groups)
                if i >= 3
            ]
        )
    lsb = X(sh[0], M(sub, sticky))
    grd = X(sh[1], M(sub, either(sh[0], sticky)))
    frac = R([sticky] + sh[:2])
    integer, carry = add(left, [X(sub, b) for b in sh[2:]], M(sub, frac ^ 1))
    overflow = M(carry, sub ^ 1)
    mag = [lsb, grd] + integer + [overflow]
    sel = []
    above = 0
    for i in range(6, 0, -1):
        sel.append(M(mag[i], 1 ^ above))
        above = either(above, mag[i])

    def norm(i):
        return R(
            M(enable, mag[i + 1 - k])
            for k, enable in enumerate(sel)
            if 0 <= i + 1 - k < 7
        )

    lo = [norm(i) for i in (2, 3, 4)]
    guard = norm(1)
    rest = R([sticky, norm(0), M(overflow, lsb)])
    inc = M(guard, either(rest, lo[0]))
    fracout, up = add(lo, [0] * 3, inc)
    adjusted = []
    for i in range(4):
        adjusted.append(R(en for k, en in enumerate(sel) if ((1 - k) >> i) & 1))
    eout, _ = add(exp, adjusted, up)
    raw = fracout + [M(above, y) for y in eout]
    if finish == "packed":
        # The constant exponent increment equals 1 - normalization amount.
        # Fold the rounding carry into a single increment of the whole code.
        epre, _ = add(exp, adjusted)
        raw, _ = add(lo + epre, [0] * 7, inc)
        raw = [M(above, y) for y in raw]
    if finish == "spec":
        # Round in parallel at the three possible inexact leading positions.
        # At most one is active. Lower windows are exact by construction.
        candidate = []
        hits = {d: [] for d in range(-4, 3)}
        for k, en in enumerate(sel):
            j = 3 - k
            word = [mag[i + j] if i + j >= 0 else 0 for i in range(3)]
            if k <= 2:
                up = M(mag[j - 1], R([word[0], sticky] + mag[: j - 1]))
                word, cy = add(word, [0] * 3, up)
                hits[2 - k].append(M(en, cy))
                hits[1 - k].append(M(en, cy ^ 1))
            else:
                hits[1 - k].append(en)
            candidate.append(word)
        raw = [R(M(en, word[i]) for en, word in zip(sel, candidate)) for i in range(3)]
        terms = [
            (R(h), add(exp, [(d >> i) & 1 for i in range(4)])[0])
            for d, h in hits.items()
        ]
        raw += [R(M(en, word[i]) for en, word in terms) for i in range(4)]
    sign = M(above, H(c_big, sc, sp))
    if finish in ("dual", "inverse"):
        # Adjacent integer sums cover all three inexact rounding positions.
        # Both are independent of guard and sticky, which arrive later.
        terms = [X(sub, b) for b in sh[2:]]
        if finish == "inverse":
            # Complement the early input instead. The late aligned operand
            # needs no XOR and rounding direction is sign independent.
            rev = [X(sub, b) for b in left]
            z0, c0 = add(rev, sh[2:])
            z1, c1 = add(rev, sh[2:], 1)
        else:
            z0, c0 = add(left, terms)
            z1, c1 = add(left, terms, 1)
        # At base precision add rounded |small|, taking ties towards even.
        base_up = M(sh[1], R([sh[0], sticky, X(left[0], sh[2])]))
        carry_in = base_up if finish == "inverse" else X(sub, base_up)
        # An overflow sum is shifted down by one, with z0[0] as guard.
        high_up = M(z0[0], either(z0[1], frac))
        high = M(sub ^ 1, c0)
        up = H(high, high_up, carry_in)
        z = [H(up, v, u) for u, v in zip(z0, z1)]
        if finish == "inverse":
            z = [X(sub, b) for b in z]
        eplus = M(sub ^ 1, either(c0, M(c1, carry_in)))
        # For cancellation, round in units of half the base spacing.
        # Results smaller than 4 are exact multiples of that half unit.
        low_up = M(sh[0], either(sh[1], sticky))
        dec = either(sh[1], low_up)
        half = [X(sh[1], low_up)] + [H(dec, u, v) for u, v in zip(z0, z1)]
        if finish == "inverse":
            half = [X(sh[1], low_up)] + [H(dec, v, u) ^ 1 for u, v in zip(z0, z1)]
        steady = either(sub ^ 1, half[4])
        active = steady
        flags = [M(steady, eplus), M(steady, eplus ^ 1)]
        for v in reversed(half[:4]):
            flags.append(M(v, active ^ 1))
            active = either(v, active)
        raw = []
        for i in range(3):
            low = R(M(flags[k + 2], half[i - k]) for k in range(i + 1))
            raw.append(either(low, M(steady, H(high, z[i + 1], z[i]))))
        exps = [add(exp, [((1 - k) >> i) & 1 for i in range(4)])[0] for k in range(6)]
        raw += [R(M(en, w[i]) for en, w in zip(flags, exps)) for i in range(4)]
        sign = M(active, H(c_big, sc, sp))
    alt_sign = M(sc, either(sp, M(cz, 1 ^ R(cm)) ^ 1))
    out = [H(bypass, x[8 + i], v) for i, v in enumerate(raw)] + [
        M(1 ^ nan, H(bypass, alt_sign, sign))
    ]
    return g, out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out")
    p.add_argument(
        "--mode", choices=["bin", "hot", "mod", "fold", "diag"], default="bin"
    )
    p.add_argument(
        "--finish",
        choices=["shift", "spec", "packed", "dual", "inverse"],
        default="shift",
    )
    p.add_argument("--direct", action="store_true")
    args = p.parse_args()
    g, out = build(args.mode, args.finish, args.direct)
    print(g.write(args.out, out), [g.depth(v) for v in out])
