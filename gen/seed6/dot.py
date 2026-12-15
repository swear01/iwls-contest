#!/usr/bin/env python3
"""Two-group semantic decomposition seeds for ex250..ex254 (portable, ABC + python only).

    python3 gen/seed6/dot.py BENCH ARCH OUT.aig

The 16 PIs are split into two 8-bit groups whose contribution to the dot/FMA is an exact
value (product / partial dot / popcount / FP8 addend).  Stage 1 encodes each group into a
compact exact code (8->k table, synthesised by ABC); stage 2 is the fused add/sub + RNE +
sign + special-case table over (codeA, codeB).  ARCH picks the code and the stage-2 shape:

  bin-flat   code = rank of the signed exact value (dense binary), stage 2 one fused table
  fp-flat    code = (sign, zero, 2-adic exponent, odd-mantissa idx)  "exact FP product code"
  bin-seg    bin code, stage 2 Shannon-segmented on the top code bits of BOTH groups
             (magnitude-order segmentation ~ leading-nonzero position), one table per segment
  fp-seg     fp code, stage 2 segmented on the exponent fields of both codes
  sym-flat   (ex250-252) symmetric: same stage-1 table for both groups and stage 2 on
             (min code, max code) after a code comparator/swap  [symmetry fold]
Unused code combinations are filled by copying the Hamming-nearest used row (cheap DC).
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import os
import runpy
import subprocess
import tempfile

from aiglib import AIG, reference_columns

REF = Path(os.environ.get("IWLS_REF", ROOT / "ref"))
TMP = ROOT / "seeds/seed6/tmp"
TMP.mkdir(parents=True, exist_ok=True)
SYN = "collapse; sop; fx; strash; dc2; dc2"
SYN_BDD = "collapse; muxes; strash; dc2; dc2"
S2 = {
    "sop": SYN,
    "bdd": SYN_BDD,
    "bal": "collapse; sop; fx; strash; dc2; &get; &if -g -K 6; &st; &put; dc2",
}


def read_aiger_bin(data):
    lines = data.split(b"\n", 1)
    _M, I, L, O, A = map(int, lines[0].split()[1:6])
    rest = lines[1]
    pos, outs, ands = 0, [], []
    for _ in range(O):
        e = rest.index(b"\n", pos)
        outs.append(int(rest[pos:e]))
        pos = e + 1
    for k in range(A):
        lhs = 2 * (I + L + 1 + k)
        ds = []
        for _ in range(2):
            x, sh = 0, 0
            while True:
                byte = rest[pos]
                pos += 1
                x |= (byte & 0x7F) << sh
                sh += 7
                if not byte & 0x80:
                    break
            ds.append(x)
        r0 = lhs - ds[0]
        ands.append((lhs, r0, r0 - ds[1]))
    return I, outs, ands


_C = {}


def synth(g, ins, table, nout, script=SYN):
    """table: list over 2^k input codes (LSB-first literal order) -> int."""
    k = len(ins)
    key = (k, nout, script, tuple(table))
    if key not in _C:
        rows = [
            "".join(str((table[v] >> j) & 1) for v in reversed(range(1 << k)))
            for j in range(nout)
        ]
        with tempfile.TemporaryDirectory(dir=TMP) as td:
            tf, af = Path(td) / "t.truth", Path(td) / "t.aig"
            tf.write_text("\n".join(rows) + "\n")
            for scr in (script, SYN):
                subprocess.run(
                    ["abc", "-q", f'read_truth -xf "{tf}"; {scr}; write_aiger "{af}"'],
                    capture_output=True,
                    check=False,
                )
                if af.exists():
                    break
            _C[key] = read_aiger_bin(af.read_bytes())
    _I, outs, ands = _C[key]
    m = {0: 0}
    for i in range(k):
        m[i + 1] = ins[i]

    def lit(x):
        return m[x >> 1] ^ (x & 1)

    for lhs, r0, r1 in ands:
        m[lhs >> 1] = g.AND(lit(r0), lit(r1))
    return [lit(o) for o in outs]


# ---------------------------------------------------------------- bench semantics
def e2m1_half(n):
    e, f = (n >> 1) & 3, n & 1
    return f if e == 0 else (2 + f) << (e - 1)


def fp8mag(c):
    e = c >> 3
    return c if e == 0 else (8 | (c & 7)) << (e - 1)


def spec(bench):
    """groups (bit lists), sem(xa)/sem(xb) -> (signed value, negzero flag) semantic key."""
    if bench in ("ex250", "ex251"):
        A, B = [0, 1, 2, 3, 8, 9, 10, 11], [4, 5, 6, 7, 12, 13, 14, 15]
        mag = e2m1_half if bench == "ex250" else (lambda n: n & 7)

        def s(v):  # v: 8 bits = nibble p | nibble q<<4
            p, q = v & 15, v >> 4
            m = mag(p) * mag(q)
            neg = (p ^ q) & 8
            return (-m if neg else m, 1 if (neg and m == 0) else 0)

        return A, B, s, s
    if bench == "ex252":
        A, B = [0, 1, 2, 3, 8, 9, 10, 11], [4, 5, 6, 7, 12, 13, 14, 15]

        def s(v):
            x, y = v & 15, v >> 4
            return ((x & 3) * (y & 3) + (x >> 2) * (y >> 2), 0)

        return A, B, s, s
    if bench == "ex253":
        A, B = [0, 2, 4, 6, 8, 10, 12, 14], [1, 3, 5, 7, 9, 11, 13, 15]
        return (
            A,
            B,
            (lambda v: ((v).bit_count(), 0)),
            (lambda v: (2 * (v).bit_count(), 0)),
        )
    if bench == "ex254":
        A, B = list(range(8)), list(range(8, 16))

        def sa(v):
            a, b = v & 15, v >> 4
            m = e2m1_half(a & 7) * e2m1_half(b & 7) * 128
            neg = (a ^ b) & 8
            return (-m if neg else m, 1 if (neg and m == 0) else 0)

        def sb(c):
            if c & 127 == 127:
                return (10**9, 0)  # NaN class
            m = fp8mag(c & 127)
            return (-m if c & 128 else m, 1 if c == 0x80 else 0)

        return A, B, sa, sb
    raise SystemExit(bench)


def odd_exp(v):
    if v == 0:
        return 0, 0
    e = 0
    while v % 2 == 0:
        v //= 2
        e += 1
    return v, e


def make_code(keys, kind):
    """keys: distinct semantic keys -> dict key->code int, nbits, exponent-bit positions."""
    keys = sorted(keys)
    if kind == "bin":
        nb = max(1, (len(keys) - 1).bit_length())
        return {k: i for i, k in enumerate(keys)}, nb, list(range(nb))[-2:]
    # fp code: [sign][zero/negzero][exp field][odd-mantissa index]
    special = [k for k in keys if k[0] == 10**9]
    reg = [k for k in keys if k[0] != 10**9]
    odds = sorted({odd_exp(abs(k[0]))[0] for k in reg if k[0] != 0})
    exps = sorted({odd_exp(abs(k[0]))[1] for k in reg if k[0] != 0})
    mb = max(1, (len(odds) - 1).bit_length())
    eb = max(1, (len(exps)).bit_length())  # +1 slot for zero/special
    code, nb = {}, mb + eb + 1
    for k in reg:
        sg = 1 if (k[0] < 0 or k[1]) else 0
        if k[0] == 0:
            code[k] = sg << (nb - 1)  # exp slot 0, mant 0 == zero
        else:
            o, e = odd_exp(abs(k[0]))
            code[k] = (sg << (nb - 1)) | ((exps.index(e) + 1) << mb) | odds.index(o)
    for i, k in enumerate(special):
        code[k] = 1 + i  # exp slot 0 with mant != 0 -> special
        assert len(odds) > 1
    assert len(set(code.values())) == len(code)
    return code, nb, list(range(mb, mb + eb))


def build(bench, arch):
    f = runpy.run_path(str(REF / f"{bench}.py"))["f"]
    A, B, sa, sb = spec(bench)
    kind, shape = arch.split("-")[:2]
    sym = kind == "sym"
    if sym:
        kind = "bin"
    ka = {v: sa(v) for v in range(256)}
    kb = {v: sb(v) for v in range(256)}
    if sym:
        allk = set(ka.values()) | set(kb.values())
        ca, na, ea = make_code(allk, kind)
        cb, nb, eb = ca, na, ea
    else:
        ca, na, ea = make_code(set(ka.values()), kind)
        cb, nb, eb = make_code(set(kb.values()), kind)

    # joint table over codes; check consistency against the reference
    def xin(va, vb):
        x = 0
        for i, bit in enumerate(A):
            x |= ((va >> i) & 1) << bit
        for i, bit in enumerate(B):
            x |= ((vb >> i) & 1) << bit
        return x

    J = {}
    for va in range(256):
        for vb in range(256):
            key = (ca[ka[va]], cb[kb[vb]])
            y = f(xin(va, vb))
            if J.setdefault(key, y) != y:
                raise ValueError((bench, arch, va, vb))
    g = AIG(16)
    x = g.inputs
    la = [x[i] for i in A]
    lb = [x[i] for i in B]
    codeA = synth(g, la, [ca[ka[v]] for v in range(256)], na)
    codeB = (
        synth(g, lb, [cb[kb[v]] for v in range(256)], nb)
        if not (bench == "ex254" and kind == "raw")
        else lb
    )
    if sym:
        # the joint function is symmetric: order the codes (lo, hi) with a comparator; table on (lo, hi)
        lt = less_than(g, codeA, codeB)
        lo = [g.MUX(lt, a, b) for a, b in zip(codeA, codeB)]
        hi = [g.MUX(lt, b, a) for a, b in zip(codeA, codeB)]
        for (p, q), y in list(J.items()):
            J[(min(p, q), max(p, q))] = y
        J = {(p, q): y for (p, q), y in J.items() if p <= q}
        codeA, codeB = lo, hi
    n = na + nb
    used = {p | (q << na): y for (p, q), y in J.items()}
    full = fill(used, n)
    ins = codeA + codeB
    if shape == "flat":
        out = synth(
            g, ins, full, 8, S2[arch.split("-")[2] if arch.count("-") > 1 else "sop"]
        )
    else:  # segmented: Shannon on the exponent/high code bits of both groups
        sel = [ea[-1], na + eb[-1]] + ([ea[-2], na + eb[-2]] if shape == "seg4" else [])
        out = segment(g, ins, full, sel)
    return g, out, f


def less_than(g, a, b):
    """a < b, unsigned, LSB-first (balanced prefix comparator)."""
    lt = 0
    for i in range(len(a)):
        ai, bi = a[i], b[i]
        l = g.AND(ai ^ 1, bi)
        eq = g.XNOR(ai, bi)
        lt = g.OR(l, g.AND(eq, lt))
    return lt


def fill(used, n):
    keys = list(used)
    tab = []
    for v in range(1 << n):
        if v in used:
            tab.append(used[v])
        else:
            best = min(keys, key=lambda u: ((u ^ v).bit_count(), u))
            tab.append(used[best])
    return tab


def segment(g, ins, tab, sel):
    rest = [i for i in range(len(ins)) if i not in sel]
    outs_per = []
    for s in range(1 << len(sel)):
        sub = []
        for r in range(1 << len(rest)):
            v = 0
            for j, i in enumerate(sel):
                v |= ((s >> j) & 1) << i
            for j, i in enumerate(rest):
                v |= ((r >> j) & 1) << i
            sub.append(tab[v])
        outs_per.append(synth(g, [ins[i] for i in rest], sub, 8))
    # one-hot decode of selector, AND-OR merge
    dec = []
    for s in range(1 << len(sel)):
        dec.append(
            g.AND_n([ins[i] if (s >> j) & 1 else ins[i] ^ 1 for j, i in enumerate(sel)])
        )
    return [
        g.OR_n([g.AND(dec[s], outs_per[s][o]) for s in range(len(dec))])
        for o in range(8)
    ]


def main():
    bench, arch, out = sys.argv[1:4]
    g, o, f = build(bench, arch)
    sim = g.simulate(o)
    ref = reference_columns(f, 16, 8)
    if sim != ref:
        raise ValueError("simulation mismatch")
    a, d = g.write(out, o)
    print(f"{bench}\t{arch}\t{a}\t{d}\t{out}")


if __name__ == "__main__":
    main()
