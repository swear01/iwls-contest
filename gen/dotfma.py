#!/usr/bin/env python3
"""Semantic seed generators for the packed dot-product / FMA -> FP8 E4M3 benches ex250..ex254.

    python3 gen/dotfma.py --out seeds/dotfma [--benches ex250 ...] [--no-verify]

Common pipeline: exact integer accumulation in a bit heap (gen/intarith.py), sign/magnitude
handling by parallel P+Q, P-Q, Q-P heaps (no conditional negation in series), then an
E4M3 round-to-nearest-even encoder of the small integer magnitude.  The encoder is either
  tab  : a table derived from the encoding function on the magnitude sub-domain only
         (<= 9 inputs), synthesised by ABC (collapse/sop/fx/dc2) and spliced in, or
  norm : structural leading-one detect + mux shifter + RNE increment.
ex254 (FP4 x FP4 + FP8 addend into E4M3FN) uses the same idea on a fixed-point grid of
1/512 units: aligned integer add/sub, then a subnormal-aware RNE encoder with saturation.
"""

import argparse
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from aiglib import AIG, reference_columns  # noqa: E402
from intarith import Arith, BitHeap, add2  # noqa: E402


# ---------------------------------------------------------------------------
# sub-function synthesis through ABC (tables over a small sub-domain)
# ---------------------------------------------------------------------------
def read_aiger_bin(data):
    lines = data.split(b"\n", 1)
    hdr = lines[0].split()
    M, I, L, O, A = map(int, hdr[1:6])
    rest = lines[1]
    pos = 0
    outs = []
    for _ in range(O):
        e = rest.index(b"\n", pos)
        outs.append(int(rest[pos:e]))
        pos = e + 1
    ands = []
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
        r1 = r0 - ds[1]
        ands.append((lhs, r0, r1))
    return I, outs, ands


_SYN_CACHE = {}


def synth_table(g, ins, func, nout, script):
    """Instantiate func: int(k bits) -> int(nout bits) over literal list ins (LSB first)."""
    k = len(ins)
    key = (k, nout, script, tuple(func(v) for v in range(1 << k)))
    if key not in _SYN_CACHE:
        rows = []
        for j in range(nout):
            rows.append("".join(str((func(v) >> j) & 1) for v in reversed(range(1 << k))))
        with tempfile.TemporaryDirectory() as td:
            tf = Path(td) / "t.truth"
            af = Path(td) / "t.aig"
            tf.write_text("\n".join(rows) + "\n")
            for scr in (script, SCRIPTS["sop"]):     # fall back if a script fails on tiny k
                cmd = f'read_truth -xf "{tf}"; {scr}; write_aiger "{af}"'
                subprocess.run(["abc", "-q", cmd], capture_output=True)
                if af.exists():
                    break
            _SYN_CACHE[key] = read_aiger_bin(af.read_bytes())
    I, outs, ands = _SYN_CACHE[key]
    assert I == k, (I, k)
    m = {0: 0}
    for i in range(k):
        m[i + 1] = ins[i]

    def lit(x):
        return m[x >> 1] ^ (x & 1)

    for lhs, r0, r1 in ands:
        m[lhs >> 1] = g.AND(lit(r0), lit(r1))
    return [lit(o) for o in outs]


SCRIPTS = {
    "sop": "collapse; sop; fx; strash; dc2; dc2",
    "bdd": "collapse; muxes; strash; dc2; dc2",
    "res": "collapse; sop; fx; strash; resyn2; resyn2",
    "bal": "collapse; sop; fx; strash; dc2; &get; &if -g -K 6; &st; &put; dc2",
    "flat": "collapse; sop; strash; balance",
    "flatb": "collapse; sop; fx; strash; balance; &get; &sopb; &st; &if -g -K 6; &st; &put",
}


def suffix_zero(g, bits):
    """z[t] = AND of !bits[u] for u > t (shared balanced suffix-AND)."""
    b = len(bits)
    SA = suffix_and(g, [x ^ 1 for x in bits])      # SA[t] = AND(!bits[t:])
    return [SA[t + 1] for t in range(b)]


def increment(g, word, c):
    """word + c with log-depth carries (carry_j = c & AND(word[0..j-1])), prefix-AND shared."""
    return increment_prefix(g, word, c)


def increment_prefix(g, word, c):
    """word + c sharing one balanced prefix-AND (O(n log n) instead of O(n^2) ANDs)."""
    n = len(word)
    out = [g.XOR(word[0], c)]
    if n == 1:
        return out
    PO = prefix_and(g, word[:n - 1])          # PO[i] = AND(word[0..i])
    for j in range(1, n):
        out.append(g.XOR(word[j], g.AND(c, PO[j - 1])))
    return out


def suffix_and(g, bits):
    """SA[t] = AND(bits[t:]) for t in 0..n-1; SA[n] = 1.  Balanced and shared."""
    n = len(bits)
    if n == 0:
        return [1]
    out = [1] * (n + 1)

    def rec(lo, hi):
        if hi - lo == 1:
            out[lo] = bits[lo]
            return
        mid = (lo + hi) // 2
        rec(lo, mid)
        rec(mid, hi)
        for t in range(lo, mid):
            out[t] = g.AND(out[t], out[mid])

    rec(0, n)
    return out


def suffix_or(g, bits):
    """SO[t] = OR(bits[t:]) for t in 0..n-1; SO[n] = 0.  Balanced and shared."""
    n = len(bits)
    if n == 0:
        return [0]
    out = [0] * (n + 1)

    def rec(lo, hi):
        if hi - lo == 1:
            out[lo] = bits[lo]
            return
        mid = (lo + hi) // 2
        rec(lo, mid)
        rec(mid, hi)
        for t in range(lo, mid):
            out[t] = g.OR(out[t], out[mid])

    rec(0, n)
    return out


def prefix_or(g, bits):
    """PO[t] = OR(bits[0..t]) for t in 0..n-1.  Balanced and shared."""
    n = len(bits)
    if n == 0:
        return []
    out = [0] * n

    def rec(lo, hi):
        if hi - lo == 1:
            out[lo] = bits[lo]
            return
        mid = (lo + hi) // 2
        rec(lo, mid)
        rec(mid, hi)
        for t in range(mid, hi):
            out[t] = g.OR(out[t], out[mid - 1])

    rec(0, n)
    return out


def prefix_and(g, bits):
    """PA[t] = AND(bits[0..t]) for t in 0..n-1.  Balanced and shared."""
    n = len(bits)
    if n == 0:
        return []
    out = [1] * n

    def rec(lo, hi):
        if hi - lo == 1:
            out[lo] = bits[lo]
            return
        mid = (lo + hi) // 2
        rec(lo, mid)
        rec(mid, hi)
        for t in range(mid, hi):
            out[t] = g.AND(out[t], out[mid - 1])

    rec(0, n)
    return out


# ---------------------------------------------------------------------------
# E4M3 encoders of an unsigned integer magnitude M in quarter units
# ---------------------------------------------------------------------------
def enc_q(M):
    """E4M3 bits (7, no sign) of M/4, RNE; enc_q(0) = 0.  All nonzero results normal here."""
    if M == 0:
        return 0
    top = M.bit_length() - 1
    sig, rem = divmod(M << 3, 1 << top)
    if 2 * rem > (1 << top) or (2 * rem == (1 << top) and sig & 1):
        sig += 1
    return ((top - 2 + 7) << 3) + (sig - 8)


def enc_norm(g, ar, mbits, scale_exp, maxval=None):
    """Structural E4M3 encoder for value = M * 2^scale_exp, M = mbits (LSB first), M < 2^b.
    Assumes every nonzero result is normal and below the format max (true for ex250..253)."""
    b = len(mbits)
    # one-hot leading-one position, top in [0, b-1]
    za = suffix_zero(g, mbits)
    hot = {t: g.AND(mbits[t], za[t]) for t in range(b)}
    none_above = g.AND(za[0], mbits[0] ^ 1)
    # normalised fraction bits f1..f3 and guard/sticky for each top
    def pick(rel):
        terms = []
        for t in range(b):
            src = t - rel
            if 0 <= src < b:
                terms.append(g.AND(hot[t], mbits[src]))
        return g.OR_n(terms)
    f = [pick(r) for r in (1, 2, 3)]          # f1 (msb of fraction) .. f3 (lsb)
    guard = pick(4)
    sticky_terms = []
    for t in range(b):
        lows = [mbits[s] for s in range(0, t - 4)]
        if lows:
            sticky_terms.append(g.AND(hot[t], g.OR_n(lows)))
    sticky = g.OR_n(sticky_terms)
    lsb = f[2]
    rnd = g.AND(guard, g.OR(sticky, lsb))
    # exponent field E = top + scale_exp + 7 (as integer per hot position) then the
    # 7-bit field {E, f} + rnd (carry into exponent is the right behaviour)
    fields = []
    for t in range(b):
        fields.append((hot[t], t + scale_exp + 7))
    ebits = []
    for j in range(4):
        ebits.append(g.OR_n([h for h, e in fields if (e >> j) & 1]))
    word = [f[2], f[1], f[0]] + ebits         # LSB first, 7 bits
    out = increment(g, word, rnd)
    nz = none_above ^ 1
    return [g.AND(o, nz) for o in out]


# ---------------------------------------------------------------------------
# signed two-term combination:  (-1)^sp P + (-1)^sq Q  -> sign, |.|
# ---------------------------------------------------------------------------
def heap_value(ar, W, terms, tree, adder):
    """terms: list of (lit, col, neg) bits; returns W-bit two's complement bits."""
    h = BitHeap(ar, W)
    for lit, col, neg in terms:
        h.add(lit, col, neg)
    h.compress(tree)
    return h.finish(adder)


def signed_pair(ar, Pt, Qt, sp, sq, wmag, tree, adder):
    """Pt/Qt: lists of (lit, col) positive bits of P and Q.  Returns (sign, magnitude bits,
    candidate magnitudes (S, P-Q, Q-P) and selects) for |(-1)^sp P + (-1)^sq Q|."""
    g = ar.g
    W = wmag + 1
    S = heap_value(ar, W, [(l, c, False) for l, c in Pt] + [(l, c, False) for l, c in Qt], tree, adder)[:wmag]
    Dpq = heap_value(ar, W, [(l, c, False) for l, c in Pt] + [(l, c, True) for l, c in Qt], tree, adder)
    Dqp = heap_value(ar, W, [(l, c, True) for l, c in Pt] + [(l, c, False) for l, c in Qt], tree, adder)
    p_lt_q = Dpq[W - 1]          # P - Q < 0
    q_lt_p = Dqp[W - 1]
    same = g.XNOR(sp, sq)
    # magnitude select
    sel_s = same
    sel_pq = g.AND(same ^ 1, q_lt_p)    # P > Q
    sel_qp = g.AND(same ^ 1, p_lt_q)    # Q > P
    mag = [g.OR(g.OR(g.AND(sel_s, S[i]), g.AND(sel_pq, Dpq[i])), g.AND(sel_qp, Dqp[i])) for i in range(wmag)]
    sign = g.OR(g.AND(same, sp), g.OR(g.AND(sel_pq, sp), g.AND(sel_qp, sq)))
    return sign, mag, (S, Dpq[:wmag], Dqp[:wmag]), (sel_s, sel_pq, sel_qp)


def finish_enc(g, ar, sign, mag, cands, sels, enc, scale_in=0):
    """Encode; enc = ('tab', script) | ('norm',) | ('tabsel', script) (encode each candidate)."""
    shift = [0] * scale_in
    if enc[0] == "tab":
        out = synth_table(g, shift + mag, enc_q, 7, SCRIPTS[enc[1]])
    elif enc[0] == "norm":
        out = enc_norm(g, ar, shift + mag, -2)
    elif enc[0] == "tabsel":
        outs = [synth_table(g, shift + c, enc_q, 7, SCRIPTS[enc[1]]) for c in cands]
        out = [g.OR_n([g.AND(s, o[j]) for s, o in zip(sels, outs)]) for j in range(7)]
    else:
        raise ValueError(enc)
    return out + [sign]


# ---------------------------------------------------------------------------
# benches
# ---------------------------------------------------------------------------
def pp_terms(g, a, b, base=0):
    return [(g.AND(a[i], b[j]), i + j + base) for i in range(len(a)) for j in range(len(b))]


def e2m1_int(g, c):
    """3-bit E2M1 magnitude code -> integer in half units (0,1,2,3,4,6,8,12), 4 bits."""
    f, e0, e1 = c
    b0 = g.AND(f, e1 ^ 1)
    b1 = g.OR(g.AND(e0, e1 ^ 1), g.AND(g.AND(e1, e0 ^ 1), f))
    b2 = g.OR(g.AND(e1, e0 ^ 1), g.AND(g.AND(e1, e0), f))
    b3 = g.AND(e1, e0)
    return [b0, b1, b2, b3]


def e2m1_prod_val(u):
    """u = code_a | code_b << 3 -> product in quarter units."""
    t = [0, 1, 2, 3, 4, 6, 8, 12]
    return t[u & 7] * t[(u >> 3) & 7]


def build_ex250_251(bench, tree, adder, enc, prod, arith="pair"):
    g = AIG(16)
    ar = Arith(g)
    x = g.inputs
    a, b, c, d = x[0:4], x[4:8], x[8:12], x[12:16]
    sp = g.XOR(a[3], c[3])
    sq = g.XOR(b[3], d[3])
    if bench == "ex251":
        Pt = pp_terms(g, a[:3], c[:3])
        Qt = pp_terms(g, b[:3], d[:3])
        wmag = 7
    else:
        if prod == "pp":
            Pt = pp_terms(g, e2m1_int(g, a[:3]), e2m1_int(g, c[:3]))
            Qt = pp_terms(g, e2m1_int(g, b[:3]), e2m1_int(g, d[:3]))
            P4 = Q4 = None
        else:  # product table over the 6-bit code pair
            P4 = synth_table(g, a[:3] + c[:3], e2m1_prod_val, 8, SCRIPTS[prod])
            Q4 = synth_table(g, b[:3] + d[:3], e2m1_prod_val, 8, SCRIPTS[prod])
            Pt = [(l, i) for i, l in enumerate(P4)]
            Qt = [(l, i) for i, l in enumerate(Q4)]
        wmag = 9
    if arith == "abs" and bench == "ex250":
        mag, sign = ex250_sum_abs(g, ar, P4, Q4, sp, sq, 10, tree, adder)
        if enc[0] == "norm":
            out = enc_q_shift(g, mag, "sop")
        else:
            out = synth_table(g, mag, enc_q, 7, SCRIPTS[enc[1]])
        return g, out + [sign]
    sign, mag, cands, sels = signed_pair(ar, Pt, Qt, sp, sq, wmag, tree, adder)
    # zero total: sign must be (sp & sq); signed_pair gives sp when same sign -> ok,
    # and 0 when different signs with P == Q -> ok.
    return g, finish_enc(g, ar, sign, mag, cands, sels, enc)


def ex250_sum_abs(g, ar, P4, Q4, sp, sq, wmag, tree, adder):
    """|(-1)^sp Q4 + (-1)^sq P4| ... i.e. |Q4 +/- P4| as two rows + carry-in.
    T = Q4 + (-1)^s_diff P4 over 10 bits: ~P4 at cols 0..7, s_diff at cols 8..9,
    and the +1 of the complement as the adder's carry-in."""
    s_diff = g.XOR(sp, sq)
    A = list(Q4) + [0] * (wmag - len(Q4))
    B = [g.XOR(lit, s_diff) for lit in P4] + [s_diff] * (wmag - len(P4))
    if adder == "ripple":
        T, c = [], s_diff
        for i in range(wmag):
            s, c = ar.fa(A[i], B[i], c)
            T.append(s)
    else:
        T = add2(ar, A, B, s_diff, adder)[0]
    neg = g.AND(T[wmag - 1], s_diff)
    PO = prefix_or(g, T)
    mag = [T[0]] + [g.XOR(T[i], g.AND(neg, PO[i - 1])) for i in range(1, wmag - 1)]
    nz = PO[wmag - 1]
    sign = g.MUX(s_diff, g.AND(nz, g.MUX(neg, sp, sq)), sp)
    return mag, sign


def enc_q_shift(g, mag, script):
    """E4M3 code (7 bits) of mag/4 for unsigned mag (<= 9 bits, every nonzero result normal):
    sig = RNE(mag*8 / 2^top) from a barrel shifter, code = ((top+4)<<3) + sig."""
    b = len(mag)
    SO = suffix_or(g, mag)                       # SO[t] = OR(mag[t:]), SO[b] = 0
    hot = [g.AND(mag[t], SO[t + 1] ^ 1) for t in range(b)]
    tb = [g.OR_n([hot[t] for t in range(b) if (t >> j) & 1]) for j in range(b.bit_length())]
    tb += [0] * (4 - len(tb))
    # W = mag*16 (b+4 bits): after >>top, bit0 = guard, bits1..4 = significand
    W = [0, 0, 0, 0] + list(mag)
    n = len(W)
    s8, s4, s2, s1 = tb[3], tb[2], tb[1], tb[0]
    m1 = [g.MUX(s8, W[k + 8] if k + 8 < n else 0, W[k]) for k in range(12)]
    stA = g.AND(s8, g.OR_n(W[0:8]))
    m2 = [g.MUX(s4, m1[k + 4], m1[k]) for k in range(8)]
    stB = g.AND(s4, g.OR_n(m1[0:4]))
    m3 = [g.MUX(s2, m2[k + 2], m2[k]) for k in range(6)]
    stC = g.AND(s2, g.OR_n(m2[0:2]))
    m4 = [g.MUX(s1, m3[k + 1], m3[k]) for k in range(5)]
    stD = g.AND(s1, m3[0])
    sticky = g.OR_n([stA, stB, stC, stD])
    guard = m4[0]
    q = m4[1:5]
    t = synth_table(g, q + [guard, sticky], enc254_round_tab, 5, SCRIPTS[script])
    low = t[:3]
    d0, d1 = t[3], t[4]
    # a = top + 4 (top <= 8), then E = a + d0 + 2*d1 over 5 bits
    a0 = tb[0]
    a1 = tb[1]
    a2 = tb[2] ^ 1
    a3 = g.XOR(tb[3], tb[2])
    a4 = g.AND(tb[3], tb[2])
    r0 = g.XOR(a0, d0)
    c1 = g.AND(a0, d0)
    r1 = g.XOR(g.XOR(a1, d1), c1)
    c2 = g.MAJ(a1, d1, c1)
    r2 = g.XOR(a2, c2)
    c3 = g.AND(a2, c2)
    r3 = g.XOR(a3, c3)
    c4 = g.AND(a3, c3)
    r4 = g.XOR(a4, c4)
    nz = SO[0]
    return [g.AND(x, nz) for x in low + [r0, r1, r2, r3]]



def build_ex252(tree, adder, enc):
    g = AIG(16)
    ar = Arith(g)
    x = g.inputs
    terms = []
    for i in range(0, 8, 2):
        terms += pp_terms(g, x[i:i + 2], x[8 + i:8 + i + 2])
    W = 6
    v = heap_value(ar, W, [(l, c, False) for l, c in terms], tree, adder)
    if enc[0] == "norm":
        out = enc_norm(g, ar, v, -2)
    else:
        out = synth_table(g, v, enc_q, 7, SCRIPTS[enc[1]])
    return g, out + [0]


def oddeven_merge_sort(n):
    """Batcher odd-even mergesort comparator list for n = 2^k wires."""
    pairs = []

    def merge(lo, hi, r):
        step = r * 2
        if step < hi - lo:
            merge(lo, hi, step)
            merge(lo + r, hi, step)
            pairs.extend((i, i + r) for i in range(lo + r, hi - r, step))
        else:
            pairs.append((lo, lo + r))

    def sort(lo, hi):
        if hi - lo >= 1:
            mid = lo + (hi - lo) // 2
            sort(lo, mid)
            sort(mid + 1, hi)
            merge(lo, hi, 1)

    sort(0, n - 1)
    return pairs


def sort_thermo(g, bits):
    """Thermometer code t[k] = [popcount >= k+1] via a sorting network (comparator = AND/OR)."""
    n = 1
    while n < len(bits):
        n *= 2
    w = list(bits) + [0] * (n - len(bits))
    for i, j in oddeven_merge_sort(n):
        w[i], w[j] = g.OR(w[i], w[j]), g.AND(w[i], w[j])
    return w[:len(bits)]


def popcount_sort(g, bits):
    """Binary popcount: bit0 = balanced XOR tree, higher bits from the sorted thermometer."""
    t = sort_thermo(g, bits)
    n = len(bits)
    T = [1] + t + [0]                     # T[k] = [count >= k]
    nb = n.bit_length()
    out = [g.XOR_n(bits)]
    for j in range(1, nb):
        terms = []
        for k in range(1, n + 1):
            if (k >> j) & 1 and not ((k - 1) >> j) & 1:
                end = k + (1 << j)
                terms.append(g.AND(T[k], T[end] ^ 1) if end <= n else T[k])
        out.append(g.OR_n(terms))
    return out


def build_ex253_sort(enc, combine):
    """popcounts of the 8 low and 8 high lane bits by sorting networks; then either a 5-bit
    add + encoder table (combine='add') or one table over (c1, c0) (combine='tab2')."""
    g = AIG(16)
    ar = Arith(g)
    x = g.inputs
    c0 = popcount_sort(g, [x[i] for i in range(0, 16, 2)])
    c1 = popcount_sort(g, [x[i] for i in range(1, 16, 2)])
    if combine == "tab2":
        out = synth_table(g, c0 + c1, lambda v: enc_q(2 * ((v & 15) + 2 * (v >> 4))) if (v & 15) <= 8 and (v >> 4) <= 8 else 0,
                          7, SCRIPTS[enc[1]])
        return g, out + [0]
    v = add2(ar, (c0 + [0])[:5], ([0] + c1)[:5], 0, combine)[0]
    if enc[0] == "norm":
        out = enc_norm(g, ar, v, -1)
    else:
        out = synth_table(g, v, lambda t: enc_q(2 * t), 7, SCRIPTS[enc[1]])
    return g, out + [0]


def build_ex253(tree, adder, enc):
    g = AIG(16)
    ar = Arith(g)
    x = g.inputs
    terms = [(x[i], i & 1, False) for i in range(16)]
    v = heap_value(ar, 5, terms, tree, adder)
    if enc[0] == "norm":
        out = enc_norm(g, ar, v, -1)
    else:
        out = synth_table(g, v, lambda t: enc_q(2 * t), 7, SCRIPTS[enc[1]])
    return g, out + [0]


# ---- ex254: FP4 x FP4 + FP8 -> E4M3FN -------------------------------------

def enc254_round_tab(v):
    """(q[0..3], guard, sticky) -> t = q + rnd (5 bits), the RNE rounding table."""
    q, guard, sticky = v & 15, (v >> 4) & 1, (v >> 5) & 1
    rnd = guard & (sticky | (q & 1))
    t = q + rnd
    return t                       # up to 16 (bit 4 = carry)


def enc254_tab(g, mag, script):
    """value M (19 bits) -> E4M3FN code (7 bits), table-encoder variant.
    shift s = max(0, bitlen-4); barrel-shift M*2 by s to expose [guard, q0..q3];
    the RNE decision + increment is the 6-input table `enc254_round_tab`; code =
    (s<<3) + t, saturated at 0x7e.  Prefix trees are shared (O(n log n))."""
    b = len(mag)
    # s = max(0, top-3) in binary, from the suffix-OR of mag[4:] only
    SO = suffix_or(g, mag[4:])                 # SO[i] = OR(mag[4+i:])
    def so(t):
        return SO[t - 4] if t <= b else 0
    s3 = so(11)
    s2 = g.OR(g.AND(so(7), so(11) ^ 1), so(15))
    s1 = g.OR_n([g.AND(so(5), so(7) ^ 1), g.AND(so(9), so(11) ^ 1),
                 g.AND(so(13), so(15) ^ 1), so(17)])
    s0 = g.OR_n([g.AND(so(4), so(5) ^ 1), g.AND(so(6), so(7) ^ 1),
                 g.AND(so(8), so(9) ^ 1), g.AND(so(10), so(11) ^ 1),
                 g.AND(so(12), so(13) ^ 1), g.AND(so(14), so(15) ^ 1),
                 g.AND(so(16), so(17) ^ 1), so(18)])
    # W = M*2 (20 bits, W[i] = mag[i-1]): after >>s, bit0 = guard, bits1..4 = q
    W = [0] + list(mag)
    m1 = [g.MUX(s3, W[k + 8], W[k]) for k in range(12)]
    stA = g.AND(s3, g.OR_n(W[0:8]))
    m2 = [g.MUX(s2, m1[k + 4], m1[k]) for k in range(8)]
    stB = g.AND(s2, g.OR_n(m1[0:4]))
    m3 = [g.MUX(s1, m2[k + 2], m2[k]) for k in range(6)]
    stC = g.AND(s1, g.OR_n(m2[0:2]))
    m4 = [g.MUX(s0, m3[k + 1], m3[k]) for k in range(5)]
    stD = g.AND(s0, m3[0])
    sticky = g.OR_n([stA, stB, stC, stD])
    guard = m4[0]
    q = m4[1:5]
    t = synth_table(g, q + [guard, sticky], enc254_round_tab, 5, SCRIPTS[script])
    low = t[:3]
    d0, d1 = t[3], t[4]                        # delta = t[3] + 2*t[4]
    # E = s + delta over 5 bits
    c1 = g.AND(s0, d0)
    e0 = g.XOR(s0, d0)
    c2a = g.OR(g.AND(s1, d1), g.AND(c1, g.OR(s1, d1)))
    e1 = g.XOR(g.XOR(s1, d1), c1)
    c3 = g.AND(s2, c2a)
    e2 = g.XOR(s2, c2a)
    c4 = g.AND(s3, c3)
    e3 = g.XOR(s3, c3)
    e4 = c4
    E = [e0, e1, e2, e3, e4]
    # saturation: code >= 0x7f -> 0x7e (0x7e has bits 1..6 set, bit0 clear)
    over = g.OR(e4, g.AND(g.AND_n(E[:4]), g.AND_n(low)))
    out = [g.AND(low[0], over ^ 1)] + [g.OR(x, over) for x in (low[1], low[2])] + \
          [g.OR(x, over) for x in E[:4]]
    return out


def ex254_sum_abs(g, ar, P4, Ct, sp, sc, wmag, tree, adder):
    """magnitude |(-1)^sp P + (-1)^sc C| and its sign.
    P = P4 << 7 (8 bits at cols 7..14); Ct = addend magnitude bits (cols 0..17).
    T = C + (-1)^s_diff P over 19 bits: the two's-complement -P puts ~P4 at cols
    7..14 and 1s at 15..18, while its +1 (together with the low complement block
    0..6, which are all ones) is a carry-in of s_diff at col 7, so cols 0..6 of T
    are just C's bits and the adder runs over cols 7..18 only."""
    s_diff = g.XOR(sp, sc)
    C = [0] * wmag
    for lit, col in Ct:
        C[col] = lit
    lo, hi = 7, 7 + len(P4)
    B = [0] * wmag
    for i, lit in enumerate(P4):
        B[lo + i] = g.XOR(lit, s_diff)
    for col in range(hi, wmag):
        B[col] = s_diff
    A2, B2 = C[lo:], B[lo:]
    if adder == "ripple":
        out, c = [], s_diff
        for i in range(len(A2)):
            s, c = ar.fa(A2[i], B2[i], c)
            out.append(s)
    else:
        out = add2(ar, A2, B2, s_diff, adder)[0]
    T = C[:lo] + out
    neg = g.AND(T[wmag - 1], s_diff)            # C < P and signs differ
    PO = prefix_or(g, T)
    # |T| = T when T >= 0; else ~T+1 -> bit i = T[i] ^ PO[i-1] (the +1 cancels bit 0)
    mag = [T[0]] + [g.XOR(T[i], g.AND(neg, PO[i - 1])) for i in range(1, wmag)]
    nz = PO[wmag - 1]
    sign = g.MUX(s_diff, g.AND(nz, g.MUX(neg, sp, sc)), sp)
    return mag, sign


def enc254_addend_val(v):
    """(m, e) -> aligned E4M3 addend magnitude in 1/512 units (18 bits).
    v = m | e << 3 (m = v & 7, e = (v >> 3) & 15)."""
    m, e = v & 7, (v >> 3) & 15
    sig = m | (8 if e else 0)
    return sig << max(e - 1, 0)


def build_ex254(tree, adder, enc, prod, arith="abs", align="struct"):
    """Fixed point in 1/512 units.  product = P4 * 128, P4 = E2M1 product in quarter units
    (<= 144 -> exact multiple of 128: bits 7..14); addend = E4M3 magnitude (<= 2^18)."""
    g = AIG(16)
    ar = Arith(g)
    x = g.inputs
    a, b, c = x[0:4], x[4:8], x[8:16]
    sp = g.XOR(a[3], b[3])
    sc = c[7]
    # product bits in quarter units (8 bits), placed at column +7
    if prod == "pp":
        Pt = pp_terms(g, e2m1_int(g, a[:3]), e2m1_int(g, b[:3]), 7)
        P4 = None
    else:
        P4 = synth_table(g, a[:3] + b[:3], e2m1_prod_val, 8, SCRIPTS[prod])
        Pt = [(l, i + 7) for i, l in enumerate(P4)]
    # addend magnitude: e = c[3..6], m = c[0..2]; value = e==0 ? m : (8|m) << (e-1)
    e = c[3:7]
    m = c[0:3]
    if align == "tab":
        # 7-input table over (m, e) -> 18-bit aligned addend magnitude (68 ANDs vs 132)
        CB = synth_table(g, m + e, enc254_addend_val, 18, SCRIPTS[prod])
        Ct = [(lit, i) for i, lit in enumerate(CB) if lit != 0]
    else:
        enz = g.OR_n(e)
        sig = m + [enz]                   # 4-bit significand (hidden bit = e != 0)
        # shift amount s = max(e-1, 0): one-hot decode of e
        eh = []
        for v in range(16):
            eh.append(g.AND_n([e[j] if (v >> j) & 1 else e[j] ^ 1 for j in range(4)]))
        Ct = []
        WC = 19
        for col in range(WC):
            terms = []
            for v in range(16):
                s = max(v - 1, 0)
                k = col - s
                if 0 <= k < 4:
                    terms.append(g.AND(eh[v], sig[k]))
            if terms:
                Ct.append((g.OR_n(terms), col))
    wmag = 19
    if arith == "abs":
        mag, sign = ex254_sum_abs(g, ar, P4, Ct, sp, sc, wmag, tree, adder)
    else:
        sign, mag, cands, sels = signed_pair(ar, Pt, Ct, sp, sc, wmag, tree, adder)
    # Encoder with fixed subnormal spacing (shift = max(0, bitlen-4)), saturate at 0x7e.
    if enc[0] == "norm":
        out = enc254_norm(g, mag)
    else:
        out = enc254_tab(g, mag, enc[1])
    nan = g.AND_n(c[0:7])
    res = out + [sign]
    res = [g.OR(r, nan) for r in res[:7]] + [g.AND(res[7], nan ^ 1)]
    return g, res


def enc254_norm(g, mag):
    """value M (19 bits) -> E4M3FN code (7 bits) with subnormal spacing and saturation 0x7e.
    shift = max(0, bitlen-4); q = round(M / 2^shift) (RNE); code = shift*8 + q (carry ok)."""
    b = len(mag)
    # one-hot of shift s in 0..b-4 : s = t-3 for top t >= 3, s = 0 for top < 3
    za = suffix_zero(g, mag)
    hot = {t - 3: g.AND(mag[t], za[t]) for t in range(4, b)}
    hot[0] = za[3]                                    # top <= 3 -> shift 0
    S = max(hot)
    def pick(rel):
        return g.OR_n([g.AND(hot[s], mag[s + rel]) for s in range(S + 1) if 0 <= s + rel < b])
    qb = [pick(r) for r in range(4)]                 # q bits 0..3 (bit3 = leading one or 0)
    guard = g.OR_n([g.AND(hot[s], mag[s - 1]) for s in range(1, S + 1)])
    sticky = g.OR_n([g.AND(hot[s], g.OR_n(mag[:s - 1])) for s in range(2, S + 1)])
    rnd = g.AND(guard, g.OR(sticky, qb[0]))
    sbits = [g.OR_n([hot[s] for s in range(S + 1) if (s >> j) & 1]) for j in range(5)]
    # code = shift*8 + q ; q in [0,15]: q bit3 adds 8 -> (shift + q3)*8 + q[0:3]
    # word = q[0..2], then E = shift + q3
    E = increment(g, sbits, qb[3])
    word = qb[:3] + E                                 # 8 bits LSB first
    out = increment(g, word, rnd)
    # saturation: code >= 0x7f -> 0x7e (code fits in 8 bits; >= 127 iff bit7 or all ones in 0..6)
    over = g.OR(out[7], g.AND_n(out[:7]))
    sat = [g.MUX(over, (0x7E >> j) & 1, out[j]) for j in range(7)]
    return sat


# ---------------------------------------------------------------------------
def ref(bench):
    import runpy
    return runpy.run_path(str(ROOT / "ref" / f"{bench}.py"))["f"]


def variants(bench):
    vs = []
    trees = ("dadda", "tdm")
    adders = ("arr0", "arrc0", "ripple", "sklansky")
    encs = [("tab", "sop"), ("tab", "bdd"), ("tab", "bal"), ("tab", "flat"), ("tab", "flatb"), ("norm",)]
    for tree in trees:
        for adder in adders:
            if bench in ("ex250", "ex251"):
                prods = ("pp", "sop", "flat") if bench == "ex250" else ("pp",)
                for enc in encs + [("tabsel", "sop"), ("tabsel", "bal"), ("tabsel", "flat"), ("tabsel", "flatb")]:
                    for prod in prods:
                        name = f"{tree}-{adder}-{'-'.join(enc)}-p{prod}"
                        vs.append((name, lambda t=tree, a=adder, e=enc, p=prod: build_ex250_251(bench, t, a, e, p)))
                if bench == "ex250":
                    for prod in ("sop", "bdd", "bal", "flat"):
                        for enc in [("tab", s) for s in ("sop", "bdd", "bal", "flat", "flatb")] + [("norm",)]:
                            name = f"{tree}-{adder}-abs-{'-'.join(enc)}-p{prod}"
                            vs.append((name, lambda t=tree, a=adder, e=enc, p=prod:
                                       build_ex250_251(bench, t, a, e, p, "abs")))
            elif bench == "ex252":
                for enc in encs:
                    vs.append((f"{tree}-{adder}-{'-'.join(enc)}", lambda t=tree, a=adder, e=enc: build_ex252(t, a, e)))
            elif bench == "ex253":
                for enc in encs:
                    vs.append((f"{tree}-{adder}-{'-'.join(enc)}", lambda t=tree, a=adder, e=enc: build_ex253(t, a, e)))
                    if tree == "dadda":
                        vs.append((f"sortpop-{adder}-{'-'.join(enc)}", lambda a=adder, e=enc: build_ex253_sort(e, a)))
                        if enc[0] == "tab" and adder == "arr0":
                            vs.append((f"sortpop-tab2-{enc[1]}", lambda e=enc: build_ex253_sort(e, "tab2")))
            elif bench == "ex254":
                for prod in ("pp", "sop", "flat"):
                    vs.append((f"{tree}-{adder}-norm-p{prod}", lambda t=tree, a=adder, p=prod: build_ex254(t, a, ("norm",), p, "pair")))
                for prod in ("sop", "bdd", "bal", "flat"):
                    for enc in [("tab", s) for s in ("sop", "bdd", "bal", "flat", "flatb")] + [("norm",)]:
                        ename = "-".join(enc)
                        vs.append((f"{tree}-{adder}-abs-{ename}-p{prod}",
                                   lambda t=tree, a=adder, e=enc, p=prod: build_ex254(t, a, e, p, "abs")))
                        vs.append((f"{tree}-{adder}-abs-{ename}-p{prod}-at",
                                   lambda t=tree, a=adder, e=enc, p=prod: build_ex254(t, a, e, p, "abs", "tab")))
    return vs


_REF = {}


def gen_bench(args):
    bench, out, verify, only, pareto, polish = args
    cands = []
    if bench not in _REF:
        _REF[bench] = reference_columns(ref(bench), 16, 8)
    outdir = Path(out)
    outdir.mkdir(parents=True, exist_ok=True)
    res, seen = [], {}
    for name, fn in variants(bench):
        if only and not any(o in name for o in only):
            continue
        t0 = time.time()
        g, outs = fn()
        if g.simulate(outs) != _REF[bench]:
            sim = g.simulate(outs)
            bad = [j for j in range(8) if sim[j] != _REF[bench][j]]
            res.append((bench, name, f"SIMFAIL{bad}", 0, 0))
            continue
        path = outdir / f"{bench}_{name}.aig"
        ands, lev = g.write(str(path), outs)
        sec = time.time() - t0
        if (ands, lev) in seen:
            path.unlink()
            res.append((bench, name, "dup:" + seen[(ands, lev)], ands, lev))
            continue
        seen[(ands, lev)] = name
        cands.append((name, path, ands, lev, sec))
    # keep only the (depth, ands) Pareto front; the rest is deleted, not registered
    front, best = [], None
    for c in sorted(cands, key=lambda c: (c[3], c[2])):
        if best is None or c[2] < best:
            front.append(c)
            best = c[2]
    keep = {c[0] for c in front} if pareto else {c[0] for c in cands}
    if polish:
        from intarith_polish import polish_front
        extra = polish_front(front, outdir, bench)
        cands += extra
        keep |= {c[0] for c in extra}
    # seeds deeper than the deepest VBS depth can never score (the GPU stage only relaxes
    # depth upward); drop them unless nothing shallower exists
    from intarith_polish import vbs_max_depth
    dmax = vbs_max_depth(bench)
    kept = [c for c in cands if c[0] in keep]
    always = set()
    for group in (kept, [c for c in kept if "+" not in c[0]]):
        if group:
            always.add(min(group, key=lambda c: (c[3], c[2]))[0])
    keep = {c[0] for c in kept if c[3] <= dmax or c[0] in always}
    for name, path, ands, lev, sec in cands:
        if name not in keep:
            path.unlink()
            res.append((bench, name, "dominated", ands, lev))
            continue
        status = "gen"
        if verify:
            r = subprocess.run([sys.executable, str(ROOT / "scripts/verify_seed.py"), bench, str(path),
                                "--src", f"dotfma/{name}", "--gen-seconds", f"{sec:.3f}"],
                               capture_output=True, text=True)
            status = r.stdout.strip().split("\t")[2] if r.stdout else "verify-error"
        res.append((bench, name, status, ands, lev))
    return res


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", default=str(ROOT / "seeds/dotfma"))
    p.add_argument("--benches", nargs="*", default=[f"ex{i}" for i in range(250, 255)])
    p.add_argument("--only", nargs="*")
    p.add_argument("--no-verify", action="store_true")
    p.add_argument("--no-polish", action="store_true", help="skip the ABC post-pass variants")
    p.add_argument("--all", action="store_true", help="keep/register all variants, not only the Pareto front")
    p.add_argument("--jobs", type=int, default=5)
    a = p.parse_args()
    if os.nice(0) < 10:
        os.nice(10)
    with ProcessPoolExecutor(min(a.jobs, 8)) as ex:
        for res in ex.map(gen_bench, [(b, a.out, not a.no_verify, a.only, not a.all, not a.no_polish) for b in a.benches]):
            for r in res:
                print("\t".join(map(str, r)), flush=True)


if __name__ == "__main__":
    main()
