#!/usr/bin/env python3
"""Portable unsigned-division AIG generator (ex265..ex269: n=4..8).

Inputs: A = pi[0..n-1] (LSB first), B = pi[n..2n-1]; outputs q[0..n-1], B=0 -> all ones.
Architectures (each a distinct structure, not a knob of one):
  flashK<k>      radix-2^k digit recurrence, each digit by a parallel thermometer of
                 compares P >= m*B (m=1..2^k-1), remainder via one-hot select of P-m*B.
                 k=1 is plain restoring; k=n is one-shot flash (no recurrence).
  hilo<h>        high h quotient bits from one flash digit on A>>(n-h), low bits by a
                 non-restoring (sign-driven add/sub) recurrence: different archs per half.
  cofB           fixed-divisor cofactors: one-hot decode of B, A//b as shared BDD of A.
  cofA           fixed-dividend cofactors: one-hot decode of A, a//B as shared BDD of B.
  recip          reciprocal table R(B)=ceil(2^(2n)/B) (BDD over B) times A, top n bits
                 (exact, no correction) + B==0 override.
  recipc         truncated reciprocal R'(B)=floor(2^(n+1)/B) (n+2 bits), q0=(A*R')>>(n+1),
                 then +1/+2 correction by compares A >= (q0+t)*B (quotient threshold).
Usage: div.py OUTDIR n arch [arch ...]   -> OUTDIR/ex<261+n>_<arch>.aig
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import os

from aiglib import AIG, reference_columns


def add(g, a, b, cin=0, w=None):
    """Sklansky prefix adder, returns (sum[w], cout)."""
    w = w or max(len(a), len(b))
    a = a + [0] * (w - len(a))
    b = b + [0] * (w - len(b))
    a, b = a[:w], b[:w]
    p = [g.XOR(x, y) for x, y in zip(a, b)]
    G = [g.AND(x, y) for x, y in zip(a, b)]
    P = p[:]
    # incorporate cin as position -1
    G = [cin] + G
    P = [0] + P
    n = w + 1
    d = 1
    while d < n:
        G2, P2 = G[:], P[:]
        for i in range(n):
            if (i // d) % 2 == 1:
                j = (i // d) * d - 1
                G2[i] = g.OR(G[i], g.AND(P[i], G[j]))
                P2[i] = g.AND(P[i], P[j])
        G, P = G2, P2
        d *= 2
    c = G  # c[i] = carry out of position i-1 (c[0]=cin)
    s = [g.XOR(p[i], c[i]) for i in range(w)]
    return s, c[w]


def sub(g, a, b, w):
    """a - b over w bits: (diff, nb) where nb=1 iff a>=b (no borrow)."""
    b = b + [0] * (w - len(b))
    return add(g, a, [x ^ 1 for x in b[:w]], 1, w)


def ge(g, a, b, w):
    """carry-only prefix compare a>=b (cheaper than full sub)."""
    a = a + [0] * (w - len(a))
    b = b + [0] * (w - len(b))
    # tree: (gt, eq) combine MSB-first
    items = [
        (g.AND(a[i], b[i] ^ 1), g.XOR(a[i], b[i]) ^ 1) for i in range(w)
    ]  # LSB first
    while len(items) > 1:
        nxt = []
        for i in range(0, len(items), 2):
            if i + 1 < len(items):
                lo, hi = items[i], items[i + 1]
                nxt.append((g.OR(hi[0], g.AND(hi[1], lo[0])), g.AND(hi[1], lo[1])))
            else:
                nxt.append(items[i])
        items = nxt
    gt, eq = items[0]
    return g.OR(gt, eq)


def cmul(g, B, m, w, memo):
    """m*B as a w-bit vector (shift/add with prefix adders, memoized)."""
    if m in memo:
        return memo[m]
    if m == 0:
        r = [0] * w
    elif m % 2 == 0:
        r = ([0] + cmul(g, B, m // 2, w, memo))[:w]
    elif m == 1:
        r = (B + [0] * w)[:w]
    else:
        r, _ = add(g, cmul(g, B, m - 1, w, memo), (B + [0] * w)[:w], 0, w)
    memo[m] = r
    return r


def therm2bin(g, T, k):
    """T[m] (m=1..2^k-1) monotone thresholds -> k-bit digit."""
    M = 1 << k
    Tf = lambda m: 1 if m == 0 else (0 if m >= M else T[m])
    bits = []
    for j in range(k):
        terms = []
        for m in range(1 << j, M, 1 << (j + 1)):
            terms.append(g.AND(Tf(m), Tf(m + (1 << j)) ^ 1))
        bits.append(g.OR_n(terms))
    return bits


def onehot(g, T, M):
    Tf = lambda m: 1 if m == 0 else (0 if m >= M else T[m])
    return [g.AND(Tf(m), Tf(m + 1) ^ 1) for m in range(M)]


def flash_digit(g, P, B, k, w, need_rem=True):
    """P (w bits) / B for one radix-2^k digit; returns (digit bits, remainder n bits)."""
    M = 1 << k
    memo = {}
    P = (P + [0] * w)[:w]
    T, D = {}, {0: P}
    for m in range(1, M):
        mb = cmul(g, B, m, w, memo)
        # overflow of m*B beyond w bits handled by widening: compute with w+k bits
        if need_rem:
            D[m], T[m] = sub(g, P, mb, w)
        else:
            T[m] = ge(g, P, mb, w)
    digit = therm2bin(g, T, k)
    if not need_rem:
        return digit, None
    oh = onehot(g, T, M)
    rem = [g.OR_n([g.AND(oh[m], D[m][i]) for m in range(M)]) for i in range(w)]
    return digit, rem


def arch_flash(g, n, A, B, k, first=None):
    first = first or ((n - 1) % k + 1)
    q = [0] * n
    R = []
    pos = n
    kk = first
    while pos > 0:
        kk = min(kk, pos)
        pos -= kk
        P = A[pos : pos + kk] + R  # (R << kk) | A bits
        w = n + kk
        digit, rem = flash_digit(g, P, B, kk, w, need_rem=pos > 0)
        for i in range(kk):
            q[pos + i] = digit[i]
        if rem is not None:
            R = rem[:n]
        kk = k
    return q


def arch_hilo(g, n, A, B, h):
    """high h bits flash, low n-h bits non-restoring recurrence."""
    q = [0] * n
    pos = n - h
    P = A[pos:]
    digit, rem = flash_digit(g, P, B, h, n + h, need_rem=pos > 0)
    for i in range(h):
        q[pos + i] = digit[i]
    if pos == 0:
        return q
    # non-restoring: keep signed remainder r (w=n+2 bits two's complement); start r=rem>=0
    w = n + 3
    r = rem[:n] + [0, 0, 0]
    sign = 0
    Bw = B + [0] * (w - n)
    for j in range(pos - 1, -1, -1):
        sh = ([A[j]] + r)[:w]
        # if previous r>=0: r = 2r+a - B else r = 2r+a + B
        addend = [g.XOR(x, sign ^ 1) for x in Bw]  # sign=0 -> ~B (+1)  ; sign=1 -> B
        r, _ = add(g, sh, addend, sign ^ 1, w)
        sign = r[w - 1]
        q[j] = sign ^ 1
    bz = g.AND_n([x ^ 1 for x in B])
    return [g.OR(x, bz) for x in q]


def bdd(g, vars_, tt, memo):
    """tt: tuple of 2^len(vars) bits, index bit i = vars_[i]. Shannon on top var."""
    key = (len(vars_), tt)
    if key in memo:
        return memo[key]
    if all(x == 0 for x in tt):
        r = 0
    elif all(x == 1 for x in tt):
        r = 1
    else:
        half = len(tt) // 2
        v = vars_[-1]
        lo = bdd(g, vars_[:-1], tt[:half], memo)
        hi = bdd(g, vars_[:-1], tt[half:], memo)
        r = g.MUX(v, hi, lo)
    memo[key] = r
    return r


def decoder(g, X):
    """one-hot of all 2^len(X) values, built from split halves (shared)."""
    if len(X) == 1:
        return [X[0] ^ 1, X[0]]
    h = len(X) // 2
    lo, hi = decoder(g, X[:h]), decoder(g, X[h:])
    return [g.AND(hi[v >> h], lo[v & ((1 << h) - 1)]) for v in range(1 << len(X))]


def arch_cof(g, n, A, B, on):
    N = 1 << n
    memo = {}
    if on == "B":
        dec = decoder(g, B)
        q = []
        for j in range(n):
            terms = [dec[0]]
            for b in range(1, N):
                tt = tuple(((a // b) >> j) & 1 for a in range(N))
                terms.append(g.AND(dec[b], bdd(g, A, tt, memo)))
            q.append(g.OR_n(terms))
        return q
    dec = decoder(g, A)
    q = []
    for j in range(n):
        terms = []
        for a in range(N):
            tt = tuple(1 if b == 0 else ((a // b) >> j) & 1 for b in range(N))
            terms.append(g.AND(dec[a], bdd(g, B, tt, memo)))
        q.append(g.OR_n(terms))
    return q


def mul(g, X, Y, w):
    """array/Wallace (3:2 CSA) multiplier truncated to w bits, final prefix adder."""
    cols = [[] for _ in range(w)]
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            if i + j < w:
                t = g.AND(x, y)
                if t:
                    cols[i + j].append(t)
    while any(len(c) > 2 for c in cols):
        nc = [[] for _ in range(w)]
        for i, c in enumerate(cols):
            k = 0
            while len(c) - k >= 3:
                a, b, d = c[k : k + 3]
                k += 3
                s = g.XOR(g.XOR(a, b), d)
                cy = g.OR(g.AND(a, b), g.AND(d, g.XOR(a, b)))
                nc[i].append(s)
                if i + 1 < w:
                    nc[i + 1].append(cy)
            nc[i].extend(c[k:])
        cols = nc
    x = [c[0] if len(c) > 0 else 0 for c in cols]
    y = [c[1] if len(c) > 1 else 0 for c in cols]
    s, _ = add(g, x, y, 0, w)
    return s


def arch_recip(g, n, A, B):
    N = 1 << n
    k = 2 * n
    rw = k + 1
    memo = {}
    R = []
    for i in range(rw):
        tt = tuple(
            0 if b == 0 else (((1 << k) + b - 1) // b >> i) & 1 for b in range(N)
        )
        R.append(bdd(g, B, tt, memo))
    prod = mul(g, A, R, k + n)
    bz = g.AND_n([x ^ 1 for x in B])
    return [g.OR(prod[k + j], bz) for j in range(n)]


def arch_recipc(g, n, A, B):
    N = 1 << n
    k = n + 1
    memo = {}
    rbits = n + 2
    R = []
    for i in range(rbits):
        tt = tuple(0 if b == 0 else (((1 << k) // b) >> i) & 1 for b in range(N))
        R.append(bdd(g, B, tt, memo))
    prod = mul(g, A, R, k + n + 1)
    q0 = prod[k : k + n + 1]  # may be up to n+1 bits
    # estimate error: q - q0 in {0,1,2}? check by brute force
    emax = 0
    for b in range(1, N):
        r = (1 << k) // b
        for a in range(N):
            e = a // b - ((a * r) >> k)
            assert e >= 0
            emax = max(emax, e)
    w = 2 * n + 1
    qs = [q0]
    corr = []
    for t in range(1, emax + 1):
        qt, _ = add(
            g,
            q0,
            [1 if i == 0 else 0 for i in range(n + 1)]
            if t == 1
            else [0, 1] + [0] * (n - 1),
            0,
            n + 1,
        )
        qs.append(qt)
        corr.append(ge(g, A, mul(g, qt, B, w), w))  # A >= (q0+t)*B
    # quotient threshold: largest t with corr true (monotone)
    sel = onehot(g, {t + 1: corr[t] for t in range(emax)}, emax + 1)
    bz = g.AND_n([x ^ 1 for x in B])
    return [
        g.OR(g.OR_n([g.AND(sel[t], qs[t][j]) for t in range(emax + 1)]), bz)
        for j in range(n)
    ]


def build(n, arch):
    g = AIG(2 * n)
    A = [g.inputs[i] for i in range(n)]
    B = [g.inputs[n + i] for i in range(n)]
    if arch.startswith("flashK"):
        k = int(arch[6:].split("f")[0])
        first = int(arch.split("f")[2]) if arch.count("f") > 1 else None
        q = arch_flash(g, n, A, B, k, first)
    elif arch.startswith("hilo"):
        q = arch_hilo(g, n, A, B, int(arch[4:]))
    elif arch == "cofB":
        q = arch_cof(g, n, A, B, "B")
    elif arch == "cofA":
        q = arch_cof(g, n, A, B, "A")
    elif arch == "recip":
        q = arch_recip(g, n, A, B)
    elif arch == "recipc":
        q = arch_recipc(g, n, A, B)
    else:
        raise SystemExit("unknown arch " + arch)
    return g, q


if __name__ == "__main__":
    out, n = sys.argv[1], int(sys.argv[2])
    os.makedirs(out, exist_ok=True)
    mask = (1 << n) - 1
    for arch in sys.argv[3:]:
        g, q = build(n, arch)
        p = os.path.join(out, f"ex{261 + n}_{arch}.aig")

        def quotient(x):
            return (x & mask) // (x >> n) if x >> n else mask

        if g.simulate(q) != reference_columns(quotient, 2 * n, n):
            raise ValueError(f"{arch} simulation failed")
        area, depth = g.write(p, q)
        print(arch, n, area, depth, p)
