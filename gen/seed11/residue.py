"""E5M2 fmod (ex248), with virtual divisors and shared exponent recoding.

Example: python residue.py carry-binary-equal-nonzero-cycle out.aig
Choose delta, carry, prefix, tree or double for the modulo-7 phase decoder.
All modes use a binary mod-5 phase. Optional equal or fold flags reuse
periodic logic for equal exponents. Nonzero infers the highest residue
class by exclusion, cycle shares the 5/3/6 orbit, look shortens the
borrow chain, and short expands the exponent selectors.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(mode):
    arch, *flags = mode.split("-")
    if (
        not flags
        or "binary" not in flags
        or set(flags) - {"binary", "equal", "fold", "nonzero", "cycle", "look", "short"}
    ):
        raise ValueError(mode)
    if ("short" in flags and set(flags) - {"binary", "short"}) or (
        "fold" in flags and set(flags) - {"binary", "fold"}
    ):
        raise ValueError(mode)
    if ("nonzero" in flags and "equal" not in flags) or (
        "cycle" in flags and "nonzero" not in flags
    ):
        raise ValueError(mode)
    if "look" in flags and arch != "carry":
        raise ValueError(mode)
    g = AIG(16)
    x = g.inputs
    a, b = x[:7], x[8:15]
    u, v = a[2:], b[2:]

    def both(*vs):
        items = list(dict.fromkeys(v for v in vs if v != 1))
        if not items:
            return 1
        while len(items) > 1:
            items.sort(key=g.depth)
            items.append(g.AND(items.pop(0), items.pop(0)))
        return items[0]

    def anyof(*vs):
        return both(*(v ^ 1 for v in vs)) ^ 1

    def match(bits, val):
        return both(*(x ^ 1 ^ ((val >> i) & 1) for i, x in enumerate(bits)))

    def md(p, q):
        return [
            anyof(*(both(p[(t + i) % 3], w) for i, w in enumerate(q))) for t in range(3)
        ]

    def digit(i):
        return [eq[i], both(u[i], v[i] ^ 1), both(u[i] ^ 1, v[i])]

    def pair(p, q):
        return [g.XNOR(p, q), both(p, q ^ 1), both(p ^ 1, q)]

    def triple(p, q, r):
        return [
            anyof(
                *(
                    both(p[i], q[(i + k - t) % 3], r ^ 1 ^ k)
                    for i in range(3)
                    for k in range(2)
                )
            )
            for t in range(3)
        ]

    nan = anyof(both(*a), both(*b), match(b, 0))
    eq = [g.XNOR(p, q) for p, q in zip(u, v)]
    if arch in ("delta", "carry", "prefix"):
        borrow = 0
        d = []
        for i in range(5):
            d.append(g.XOR(eq[i] ^ 1, borrow))
            borrow = anyof(both(eq[i], borrow), digit(i)[2])
            if "look" in flags and i == 2:
                borrow = anyof(
                    digit(2)[2],
                    both(eq[2], digit(1)[2]),
                    both(eq[2], eq[1], digit(0)[2]),
                )
            if arch == "prefix":
                borrow = anyof(
                    *(both(digit(j)[2], *eq[j + 1 : i + 1]) for j in range(i + 1))
                )
        less = borrow
        step = both(match(d, 1), less ^ 1)
        same = match(d, 0)
        parity = d[0]
        dbit = d[1]
        p, q = pair(*d[:2]), pair(d[3], d[2])
        if arch == "delta":
            t0, t1, t2 = triple(p, q, d[4])
        else:
            r = md(p, q)
            t0, t1, t2 = [g.MUX(d[4], r[i - 1], r[i]) for i in range(3)]
    else:
        le = [digit(i)[1] ^ 1 for i in range(5)]
        less = anyof(*(both(digit(i)[2], *le[i + 1 :]) for i in range(5)))
        same = both(*eq)
        step = anyof(
            *(
                both(digit(i)[1], *eq[i + 1 :], *v[:i], match(u[:i], 0))
                for i in range(5)
            )
        )
        parity = eq[0] ^ 1
        dbit = g.XOR(eq[1] ^ 1, digit(0)[2])
        if arch == "tree":
            hi = md(digit(3), digit(2))
            lo = md(digit(0), digit(1))
            z, p, n = digit(4)
            t0, t1, t2 = md(md(lo, hi), [z, n, p])
        elif arch == "double":
            t0, t1, t2 = md(
                triple(digit(0), digit(1), u[4]), triple(digit(3), digit(2), v[4])
            )
        else:
            raise ValueError(mode)
    a4, a5, a6, a7 = [match(a[:2], i) for i in range(4)]
    b4, b5, b6, b7 = [match(b[:2], i) for i in range(4)]
    zero, one, two = [match(v, i) for i in range(3)]
    # At exponent zero, divisors 2 and 3 act as 4 and 6 at scale 1/2.
    # For two subnormals, the only nonzero remainder after bypass is 3%2.
    flt = anyof(both(a[1] ^ 1, b[1]), both(a[0] ^ 1, b[0], anyof(a[1] ^ 1, b[1])))
    passthru = anyof(less, both(same, flt))
    live = both(less ^ 1, same ^ 1)
    b4v = anyof(b4, both(b6, zero))
    b6v = anyof(both(b6, zero ^ 1), both(b7, zero))
    b5v = both(b5, zero ^ 1)
    b7v = both(b7, zero ^ 1)
    if "fold" in flags:
        passthru = less
        live = less ^ 1
        b6v = both(b[1], g.XNOR(b[0], zero))
        b4v = both(b[0] ^ 1, anyof(b[1] ^ 1, zero))
    # Equal exponent, A>=B. Remainder is the fraction difference.
    r1 = both(same, anyof(both(b4, a5), both(b5v, a6), both(b6, a7)))
    r2 = both(same, anyof(both(b4, a6), both(b5v, a7)))
    r3 = both(same, b4, a7)
    r2step = both(step, a[0], b4v)
    high6 = g.XNOR(parity, a5)
    en6 = both(live, b6v, a6 ^ 1)
    if "fold" in flags:
        # Apply the periodic laws even at d=0. For divisor 6 with d=0
        # only mA=5 and mA=7 need corrections (5 and 1 respectively).
        en6 = both(en6, both(same, anyof(a[0], zero)) ^ 1)
        r1 = both(same, anyof(both(b4, a5), both(b6, a7)))
        r2 = both(same, b4, a6)
        extra5 = both(same, b6, a5, zero ^ 1)
        passthru = anyof(less, both(same, zero, b7, a7 ^ 1), both(same, zero, b6, a5))
    if "equal" in flags:
        # At d=0 reuse the ordinary mod-7 cycle for (subnormal) B=3.
        # It yields fraction 0,1,2,0 and its exponent is already zero.
        passthru = less
        b7v = both(b7, anyof(zero ^ 1, same))
        live = less ^ 1
        r1 = both(same, anyof(both(b4, a5), both(b6, a7)))
        r2 = both(same, b4, a6)
        extra5 = both(same, b6, a5)
        en6 = both(live, b6v, a6 ^ 1, both(same, anyof(a[0], zero)) ^ 1)
    if "cycle" in flags:
        en6 = both(live, b6v, a6 ^ 1, same ^ 1)
    # Modulo 5, A=4,6,7 contributes a phase shift of 2,0,1 respectively.
    en5 = both(b5v, live)
    mid5 = both(en5, a5 ^ 1, g.XOR(parity, a7))
    # 1,2,4,3 = 2**i mod 5. Form i=d+[2,don't-care,0,1].
    valid5 = both(en5, a5 ^ 1)
    m = g.XOR(parity, a7)
    h = g.XOR(dbit, anyof(a4, both(parity, a7)))
    lo5 = both(valid5, m ^ 1, h ^ 1)
    hi5 = both(valid5, m ^ 1, h)
    f35 = both(mid5, h)
    # Modulo 7, 4,5,6 rotate through (4,1,2), (5,3,6), (6,5,3).
    en7 = both(b7v, live)
    lo7 = both(en7, t1, a4)
    mid7 = both(en7, anyof(both(t2, a[0] ^ 1), both(t1, a5)))
    hi7 = both(en7, anyof(both(t0, a7 ^ 1), both(t1, a6), both(t2, a5)))
    f37 = both(en7, anyof(both(t1, a5), both(t2, a6)))
    f57 = both(en7, anyof(both(t0, a5), both(t1, a6)))
    f67 = both(en7, anyof(both(t0, a6), both(t2, a5)))
    if "cycle" in flags:
        # Starting from 5 or 6, all reachable residues are 5,3,6.
        # Exactly 3 and 6 set fraction bit 1.
        f67 = both(en7, anyof(a5, a6), f57 ^ 1)
        mid7 = anyof(both(en7, t2, a4), f37)
    if "fold" in flags or "equal" in flags:
        f57 = anyof(f57, extra5)
        hi7 = anyof(hi7, extra5)
    if "short" in flags:
        # Fuse the final mod-3 rotation into the decoder.
        mid7 = anyof(both(en7, t2, a[0] ^ 1), both(en7, t1, a5))
        hi7 = anyof(both(en7, t0, a7 ^ 1), both(en7, t1, a6), both(en7, t2, a5))
        f37 = anyof(both(en7, t1, a5), both(en7, t2, a6))
        f57 = anyof(both(en7, t0, a5), both(en7, t1, a6))
        f67 = anyof(both(en7, t0, a6), both(en7, t2, a5))
    lo = anyof(r1, lo5, lo7)
    mid = anyof(r2, r3, r2step, both(en6, high6 ^ 1), mid5, mid7)
    hi = anyof(both(en6, high6), hi5, hi7)
    third = anyof(r3, f35, f37)
    if "nonzero" in flags:
        # A negative shift is handled by the bypass. Otherwise the
        # nonzero predicate for an odd divisor is a significand test.
        # Virtual divisor 4 can never reach the high class (r>=4).
        active = anyof(both(en5, a5 ^ 1), both(en7, a7 ^ 1), both(live, b6v, a6 ^ 1))
        hi = both(active, lo ^ 1, mid ^ 1)
    # The high four exponent bits need only v[1:] or v[1:]-1.
    lm = both(lo, zero ^ 1, one ^ 1)
    mm = both(mid, zero ^ 1)
    inc = anyof(hi, both(mm, v[0]))
    dec = anyof(lm, both(mm, v[0] ^ 1))
    res = [
        anyof(f57, both(one, anyof(lo, third)), both(zero, anyof(lo, mid))),
        anyof(f67, third, both(two, lo), both(one, mid), both(zero, hi)),
        anyof(both(v[0], anyof(lm, hi)), both(mm, v[0] ^ 1)),
    ]
    for i in range(1, 5):
        res.append(anyof(both(inc, v[i]), both(dec, g.XOR(v[i], match(v[1:i], 0)))))
    if "cycle" in flags:
        third = anyof(r3, f35)
    if "equal" in flags:
        res[1] = anyof(
            f67, third, both(two, lo), both(one, mid), both(zero, hi, same ^ 1)
        )
    if "short" in flags:
        for i in range(5):
            p = g.XOR(v[i], match(v[:i], 0))
            q = g.XOR(v[i], match(v[1:i], 0)) if i else v[i]
            res[2 + i] = anyof(
                both(hi, v[i]), both(mid, p, zero ^ 1), both(lo, q, one ^ 1, zero ^ 1)
            )
        res[0] = anyof(
            f57, both(one, lo), both(one, third), both(zero, lo), both(zero, mid)
        )
        res[1] = anyof(f67, third, both(two, lo), both(one, mid), both(zero, hi))
    out = [anyof(nan, both(passthru, p), q) for p, q in zip(a, res)]
    return g, out + [both(nan ^ 1, x[7])]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode")
    ap.add_argument("output")
    args = ap.parse_args()
    g, out = build(args.mode)
    print(g.write(args.output, out), [g.depth(v) for v in out])
