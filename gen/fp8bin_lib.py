"""Word-level helpers on top of aiglib.AIG for the fp8bin family.

Vectors are lists of literals, LSB first.  Signed vectors are two's complement.
`kind` selects adder/comparator structure: 'ripple' (small, deep) or 'prefix'
(Sklansky, shallow).
"""

import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiglib import AIG  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def const(v, w):
    return [1 if (v >> i) & 1 else 0 for i in range(w)]


def zext(a, w):
    return list(a[:w]) + [0] * (w - len(a))


def sext(a, w):
    return list(a[:w]) + [a[-1]] * (w - len(a))


def inv(a):
    return [x ^ 1 for x in a]


def mux(g, s, t, e):
    w = max(len(t), len(e))
    t, e = zext(t, w), zext(e, w)
    return [g.MUX(s, t[i], e[i]) for i in range(w)]


def and_v(g, s, a):
    return [g.AND(s, x) for x in a]


def or_reduce(g, a):
    return g.OR_n(a)


# ---------------------------------------------------------------- adders

def _ripple(g, a, b, cin):
    s, c = [], cin
    for x, y in zip(a, b):
        p = g.XOR(x, y)
        s.append(g.XOR(p, c))
        c = g.OR(g.AND(x, y), g.AND(p, c))
    return s, c


def _prefix(g, a, b, cin):
    """Sklansky prefix adder with carry-in."""
    n = len(a)
    p = [g.XOR(x, y) for x, y in zip(a, b)]
    G = [g.AND(x, y) for x, y in zip(a, b)]
    P = list(p)
    # fold cin into position 0
    G[0] = g.OR(G[0], g.AND(P[0], cin))
    P[0] = 0
    d = 1
    while d < n:
        G2, P2 = list(G), list(P)
        for i in range(n):
            if (i // d) % 2 == 1:
                j = (i // d) * d - 1
                G2[i] = g.OR(G[i], g.AND(P[i], G[j]))
                P2[i] = g.AND(P[i], P[j])
        G, P = G2, P2
        d *= 2
    s = [g.XOR(p[0], cin)] + [g.XOR(p[i], G[i - 1]) for i in range(1, n)]
    return s, G[n - 1]


def add(g, a, b, cin=0, kind="ripple", w=None):
    """Unsigned add; result width w (default max+1)."""
    n = max(len(a), len(b))
    if w is None:
        w = n + 1
    m = max(n, w)
    a, b = zext(a, m), zext(b, m)
    s, c = (_ripple if kind == "ripple" else _prefix)(g, a, b, cin)
    return (s + [c])[:w]


def sadd(g, a, b, kind="ripple", w=None):
    """Signed add (sign-extend), width w."""
    n = max(len(a), len(b)) + 1
    w = w or n
    m = max(n, w)
    s, _ = (_ripple if kind == "ripple" else _prefix)(g, sext(a, m), sext(b, m), 0)
    return s[:w]


def ssub(g, a, b, kind="ripple", w=None):
    n = max(len(a), len(b)) + 1
    w = w or n
    m = max(n, w)
    s, _ = (_ripple if kind == "ripple" else _prefix)(g, sext(a, m), inv(sext(b, m)), 1)
    return s[:w]


def sub_u(g, a, b, kind="ripple"):
    """a - b for unsigned, returns (diff width n, borrow_free=carry i.e. a>=b)."""
    n = max(len(a), len(b))
    s, c = (_ripple if kind == "ripple" else _prefix)(g, zext(a, n), inv(zext(b, n)), 1)
    return s, c


def ge_u(g, a, b, kind="ripple"):
    """a >= b unsigned, carry chain only."""
    n = max(len(a), len(b))
    a, b = zext(a, n), zext(b, n)
    if kind == "ripple":
        c = 1
        for x, y in zip(a, b):
            y = y ^ 1
            c = g.MAJ(x, y, c)
        return c
    # prefix: compare from MSB with a tree (gt, eq) pairs
    items = []
    for x, y in zip(a, b):
        items.append((g.AND(x, y ^ 1), g.XNOR(x, y)))   # (gt, eq)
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


def is_zero(g, a):
    return g.AND_n([x ^ 1 for x in a])


def eq_const(g, a, v):
    return g.AND_n([x if (v >> i) & 1 else x ^ 1 for i, x in enumerate(a)])


# ---------------------------------------------------------------- shifters

def shr_sticky(g, x, amt, big=0):
    """Right shift x by unsigned amt (list), returns (y, sticky).  big=1 forces all-out."""
    y, st = list(x), 0
    w = len(x)
    for j, s in enumerate(amt):
        k = 1 << j
        if k >= w:
            lost = g.OR_n(y)
            st = g.OR(st, g.AND(s, lost))
            y = [g.AND(s ^ 1, v) for v in y]
            continue
        lost = g.OR_n(y[:k])
        st = g.OR(st, g.AND(s, lost))
        y = [g.MUX(s, y[i + k] if i + k < w else 0, y[i]) for i in range(w)]
    if big != 0:
        st = g.OR(st, g.AND(big, g.OR_n(y)))
        y = [g.AND(big ^ 1, v) for v in y]
    return y, st


def shl(g, x, amt, w=None):
    w = w or len(x)
    y = zext(x, w)
    for j, s in enumerate(amt):
        k = 1 << j
        y = [g.MUX(s, y[i - k] if i - k >= 0 else 0, y[i]) for i in range(w)]
    return y


def normalize(g, x, mask=None):
    """Left-normalize x so its MSB is 1.  Returns (y, lz bits LSB first).
    If mask is given, detection uses x|mask (limits the shift), shifting uses x."""
    w = len(x)
    det = list(x) if mask is None else [g.OR(a, b) for a, b in zip(x, zext(mask, w))]
    J = max(1, (w - 1).bit_length())
    lz = [0] * J
    y = list(x)
    for j in reversed(range(J)):
        k = 1 << j
        if k >= w:
            continue
        top = det[w - k:]
        c = g.AND_n([v ^ 1 for v in top])
        lz[j] = c
        y = [g.MUX(c, y[i - k] if i - k >= 0 else 0, y[i]) for i in range(w)]
        det = [g.MUX(c, det[i - k] if i - k >= 0 else 0, det[i]) for i in range(w)]
    return y, lz


def decoder(g, a, n):
    """one-hot of unsigned a, positions 0..n-1"""
    return [eq_const(g, a, v) for v in range(n)]


# ---------------------------------------------------------------- multiplier

def mul_array(g, a, b, kind="ripple"):
    """Unsigned array multiplier (carry-save rows + final adder)."""
    rows = [[g.AND(x, y) for x in a] for y in b]
    w = len(a) + len(b)
    acc = zext(rows[0], w)
    for j in range(1, len(rows)):
        sh = [0] * j + rows[j]
        acc = add(g, acc, zext(sh, w), kind=kind, w=w)
    return acc


def mul_dadda(g, a, b, kind="prefix"):
    """Column compression with full/half adders (Wallace-like) + final adder."""
    w = len(a) + len(b)
    cols = [[] for _ in range(w + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            cols[i + j].append(g.AND(x, y))
    while max(len(c) for c in cols) > 2:
        new = [[] for _ in range(w + 1)]
        for i, c in enumerate(cols):
            c = list(c)
            while len(c) >= 3:
                x, y, z = c.pop(), c.pop(), c.pop()
                p = g.XOR(x, y)
                new[i].append(g.XOR(p, z))
                if i + 1 <= w:
                    new[i + 1].append(g.OR(g.AND(x, y), g.AND(p, z)))
            if len(c) == 2 and len(cols[i]) > 3:
                x, y = c.pop(), c.pop()
                new[i].append(g.XOR(x, y))
                if i + 1 <= w:
                    new[i + 1].append(g.AND(x, y))
            new[i].extend(c)
        cols = new
    r0 = [c[0] if len(c) > 0 else 0 for c in cols[:w]]
    r1 = [c[1] if len(c) > 1 else 0 for c in cols[:w]]
    return add(g, r0, r1, kind=kind, w=w)


# ---------------------------------------------------------------- tables

def tt_cols(fn, n, nout):
    cols = [0] * nout
    for x in range(1 << n):
        v = fn(x)
        for j in range(nout):
            if (v >> j) & 1:
                cols[j] |= 1 << x
    return cols


def table_bdd(g, cols, inputs, order=None):
    """Multi-output table as shared Shannon mux tree (ROBDD-like, strashed).
    cols: big-int truth tables over len(inputs) vars (bit x = value at x)."""
    n = len(inputs)
    order = list(order) if order is not None else list(reversed(range(n)))
    memo = {}

    def cof(tt, v, val, nv):
        # restrict variable v (index in original) -> still indexed over all vars
        res = 0
        for x in range(1 << nv):
            if ((x >> v) & 1) == val:
                if (tt >> x) & 1:
                    res |= 1 << x
                    res |= 1 << (x ^ (1 << v))
        return res

    full = (1 << (1 << n)) - 1

    def build(tt, depth):
        if tt == 0:
            return 0
        if tt == full:
            return 1
        key = (tt, depth)
        if key in memo:
            return memo[key]
        if (tt ^ full, depth) in memo:
            return memo[(tt ^ full, depth)] ^ 1
        v = order[depth]
        t1 = cof(tt, v, 1, n)
        t0 = cof(tt, v, 0, n)
        if t1 == t0:
            r = build(t0, depth + 1)
        else:
            r = g.MUX(inputs[v], build(t1, depth + 1), build(t0, depth + 1))
        memo[key] = r
        return r

    return [build(c & full, 0) for c in cols]


def write_truth(path, cols, n):
    with open(path, "w") as fh:
        for c in cols:
            fh.write(format(c, "0%db" % (1 << n)) + "\n")


def read_aiger(data):
    i = data.index(b"\n")
    hdr = data[:i].split()
    M, I, L, O, A = map(int, hdr[1:6])
    pos = i + 1
    outs = []
    for _ in range(O):
        j = data.index(b"\n", pos)
        outs.append(int(data[pos:j]))
        pos = j + 1
    ands = []

    def num():
        nonlocal pos
        x, sh = 0, 0
        while True:
            b = data[pos]
            pos += 1
            x |= (b & 0x7F) << sh
            sh += 7
            if not b & 0x80:
                return x

    for k in range(A):
        lhs = 2 * (I + L + 1 + k)
        d0 = num()
        d1 = num()
        r0 = lhs - d0
        r1 = r0 - d1
        ands.append((lhs, r0, r1))
    return I, outs, ands


TMP = ROOT / "seeds/fp8bin/tmp"
CACHE = TMP / "tabcache"


def table_abc(g, cols, inputs, script="dch", T=10):
    """Synthesize a small derived table with ABC and embed it."""
    import hashlib
    n = len(inputs)
    if n < 2:
        return table_bdd(g, cols, inputs)
    CACHE.mkdir(parents=True, exist_ok=True)
    full = (1 << (1 << n)) - 1
    cols = [c & full for c in cols]
    scripts = {
        "dch": "collapse; sop; fx; strash; dc2; &get -n; &dch; &if -K 6 -a; &mfs; &st; &dch; &if -K 6 -a; &mfs; &st; &put; dc2",
        "deep": "collapse; sop; fx; strash; dc2; &get -n; &deepsyn -T %d; &put" % T,
        "bal": "collapse; sop; fx; strash; dc2; &get -n; &dch; &if -K 4 -g; &st; &put; dc2",
    }
    scr = scripts[script]
    key = hashlib.sha1((scr + str(n) + ",".join(map(hex, cols))).encode()).hexdigest()[:20]
    out = CACHE / f"{key}.aig"
    if not out.exists():
        tt = TMP / f"{key}.{os.getpid()}.truth"
        write_truth(tt, cols, n)
        tmpaig = TMP / f"{key}.{os.getpid()}.aig"
        cmd = f'read_truth -xf "{tt}"; {scr}; write_aiger "{tmpaig}"'
        r = subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=600)
        if not tmpaig.exists():
            raise RuntimeError(f"abc failed: {cmd}\n{r.stdout}\n{r.stderr}")
        os.replace(tmpaig, out)
        tt.unlink()
    I, outs, ands = read_aiger(out.read_bytes())
    m = {0: 0}
    ins = list(inputs) + [0] * (I - n)
    for i in range(I):
        m[i + 1] = ins[i]

    def lit(l):
        return m[l >> 1] ^ (l & 1)

    for lhs, r0, r1 in ands:
        m[lhs >> 1] = g.AND(lit(r0), lit(r1))
    return [lit(o) for o in outs]


def table(g, cols, inputs, how="bdd"):
    if how == "bdd":
        return table_bdd(g, cols, inputs)
    return table_abc(g, cols, inputs, script=how)


def abc_stats(path):
    r = subprocess.run(["abc", "-q", f'read_aiger "{path}"; print_stats'], capture_output=True, text=True)
    out = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout)
    m = re.search(r"and\s*=\s*(\d+).*?lev\s*=\s*(\d+)", out, re.S)
    return int(m[1]), int(m[2])
