#!/usr/bin/env python3
"""Finite E5M2 fmod (ex248). Separate the 4, 5, 6 and 7 divisor paths.

Run python gen/seed8/fmod.py phase-phase output.aig. Choose phase to expand
each output as a function of the exponent phase, class to share normalized
exponent classes, residue for one-hot decoding, or split to preselect a
mantissa before the phase arrives. Two modes select the mod-5 and mod-7
architectures in order. For example, residue-h12-pair expands mod-7 phases
1 and 2 and groups phase 0 by class. Use r01 for expansion of phases 0 and
1 with residue decoding for the rest. Flags pair and tree regroup mod-3
logic, binary uses a two-bit subtractor for mod-4, and late delays masking
on exact-residue designs.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def build(arch):
    mode5, mode7, *flags = arch.split("-")
    if "late" in flags and (
        mode5 not in ("split", "residue") or mode7 not in ("split", "residue")
    ):
        raise ValueError("late requires exact residue paths")
    unknown = set(flags) - {"pair", "tree", "late", "binary"}
    if unknown or ("pair" in flags and "tree" in flags):
        raise ValueError(arch)
    g = AIG(16)
    x = g.inputs
    a, b = x[:7], x[8:15]
    ea, eb = a[2:], b[2:]

    def join(*vs):
        if 0 in vs:
            return 0
        pool = list(dict.fromkeys(v for v in vs if v != 1))
        if not pool:
            return 1
        while len(pool) > 1:
            pool.sort(key=g.depth)
            pool.append(g.AND(pool.pop(0), pool.pop(0)))
        return pool[0]

    def union(*vs):
        return join(*(v ^ 1 for v in vs)) ^ 1

    def match(vs, k):
        return join(*(v ^ 1 ^ ((k >> i) & 1) for i, v in enumerate(vs)))

    def mod3(vs):
        # Two adjacent bits modulo 3 are 0 for equal bits and ±1 otherwise.
        # Attach the fifth bit to a nonzero pair to balance the six-input OR.
        def pair(part):
            return [g.XNOR(*part), match(part, 1), match(part, 2)]

        lhs, rhs = pair(vs[:2]), pair(vs[2:4])
        return [
            union(
                *(
                    join(lhs[i], rhs[(t - i - k) % 3], vs[4] ^ 1 ^ k)
                    for i in range(3)
                    for k in range(2)
                )
            )
            for t in range(3)
        ]

    def paired():
        # Pair corresponding exponent bits to share comparator terms.
        # The mod-3 weights of each vector are +1, -1, +1, -1, +1.
        u = [ea[0], eb[0], eb[1], ea[1], ea[4]]
        v = [eb[2], ea[2], ea[3], eb[3], eb[4]]
        return diff(mod3(u), mod3(v))

    def compact():
        # Reuse per-bit subtraction flags in a 2+2+1 ternary tree.
        def digit(i):
            p, q = ea[i], eb[i]
            return [eq[i], join(p, q ^ 1), join(p ^ 1, q)]

        lo = diff(digit(0), digit(1))
        hi = diff(digit(3), digit(2))
        zero, plus, minus = digit(4)
        return diff(diff(lo, hi), [zero, minus, plus])

    def diff(u, v):
        return [
            union(*(join(u[(j + i) % len(u)], m) for j, m in enumerate(v)))
            for i in range(len(u))
        ]

    def dec(vs):
        return [g.XOR(v, match(vs[:i], 0)) for i, v in enumerate(vs)]

    fa = [match(a[:2], t) for t in range(4)]
    fb = [match(b[:2], t) for t in range(4)]
    za, zb = match(ea, 0), match(eb, 0)
    nan = union(join(*a), join(*b), join(zb, fb[0]))
    eq = [g.XNOR(p, q) for p, q in zip(ea, eb)]
    le = [union(p ^ 1, q) for p, q in zip(ea, eb)]
    less = [join(p ^ 1, q, *le[i + 1 :]) for i, (p, q) in enumerate(zip(ea, eb))]
    lt = union(*less)
    same = join(*eq)
    more = union(*less, zb) ^ 1
    step = union(
        *(
            join(ea[i], eb[i] ^ 1, *eq[i + 1 :], *eb[:i], match(ea[:i], 0))
            for i in range(5)
        )
    )
    b1, b2 = match(eb, 1), match(eb, 2)
    # Output code for r * 2**(eb-1), ignoring eb=0 (handled separately).
    e1 = dec(eb)
    e2 = [eb[0]] + dec(eb[1:])
    e2 = [join(v, b1 ^ 1) for v in e2]
    codes = [
        [0] * 7,
        [b1, b2] + e2,
        [0, b1] + e1,
        [b1, 1] + e1,
        [0, 0] + eb,
        [1, 0] + eb,
        [0, 1] + eb,
    ]
    outputs = [[nan, join(lt, v)] for v in a]
    # Subnormal divisors 1, 2 and 3. For mB=3 the parity of ea-1
    # determines whether residues 1 and 2 exchange places.
    outputs[0].append(join(zb, fb[2], a[0], match(ea[1:], 0)))
    flip3 = g.XOR(ea[0], fa[1])
    for i in range(2):
        outputs[i].append(
            join(
                zb,
                fb[3],
                union(join(za, fa[i + 1]), join(za ^ 1, fa[2] ^ 1, flip3 ^ i)),
            )
        )

    groups = [[] for _ in range(7)]
    if "late" in flags:
        # Delay the validity mask until the normalized exponent is selected.
        valid = more
        more = 1
    # Divisor 4 leaves a remainder only for d=0,1. Divisor 6
    # has a parity cycle for d>0 and two corrections at d=0.
    for r in (1, 2, 3):
        groups[r].append(join(same, fb[0], zb ^ 1, fa[r]))
    groups[2].append(join(step, fb[0], zb ^ 1, a[0]))
    even6 = g.XNOR(ea[0], eb[0])
    high6 = g.XOR(even6, fa[1])
    groups[5].append(join(same, fb[2], zb ^ 1, fa[1]))
    groups[1].append(join(same, fb[2], zb ^ 1, fa[3]))
    groups[2].append(join(more, fb[2], high6 ^ 1, fa[2] ^ 1, same ^ 1))
    groups[4].append(join(more, fb[2], high6, fa[2] ^ 1, join(same, fa[3]) ^ 1))

    def decode(m, mode, phases):
        for d, phase in enumerate(phases):
            style = mode
            if mode.startswith("h"):
                style = "phase" if str(d) in mode[1:] else "class"
            if mode.startswith("r") and mode != "residue":
                style = "phase" if str(d) in mode[1:] else "residue"
            rows = [((4 + t) << d) % m for t in range(4)]
            if style in ("phase", "class"):
                for j in range(7 if style == "phase" else 2):
                    val = union(*(join(fa[t], codes[r][j]) for t, r in enumerate(rows)))
                    outputs[j].append(join(phase, more, fb[m - 4], val))
                if style == "phase":
                    continue
                for c in (1, 2, 4):
                    select = union(
                        *(fa[t] for t, r in enumerate(rows) if c <= r < 2 * c)
                    )
                    groups[c].append(join(more, fb[m - 4], select, phase))
            elif style == "residue":
                for t, r in enumerate(rows):
                    if r:
                        groups[r].append(join(more, fb[m - 4], fa[t], phase))
            elif style == "split":
                for t, r in enumerate(rows):
                    if r:
                        groups[r].append(join(join(more, fb[m - 4], fa[t]), phase))
            else:
                raise ValueError(mode)

    if "binary" in flags:
        d0 = eq[0] ^ 1
        d1 = g.XOR(eq[1] ^ 1, join(ea[0] ^ 1, eb[0]))
        phases5 = [match([d0, d1], i) for i in range(4)]
    else:
        phases5 = diff(*[[match(e[:2], i) for i in range(4)] for e in (ea, eb)])
    decode(5, mode5, phases5)
    phases7 = (
        paired()
        if "pair" in flags
        else compact()
        if "tree" in flags
        else diff(mod3(ea), mod3(eb))
    )
    decode(7, mode7, phases7)
    event = [union(*rs) for rs in groups]
    if "late" in flags:
        event = [join(valid, v) for v in event]
    for j in range(2):
        outputs[j].extend(join(codes[r][j], event[r]) for r in range(1, 7))
    for c in (1, 2, 4):
        sel = union(*(v for rs in groups[c : min(7, 2 * c)] for v in rs))
        if "late" in flags:
            sel = join(valid, sel)
        for j in range(2, 7):
            outputs[j].append(join(codes[c][j], sel))
    return g, [union(*vs) for vs in outputs] + [join(x[7], nan ^ 1)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("arch")
    ap.add_argument("output")
    args = ap.parse_args()
    g, outputs = build(args.arch)
    print(g.write(args.output, outputs), [g.depth(v) for v in outputs])
