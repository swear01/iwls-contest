"""Shared helpers for the structured-logic seed family (ex280-ex299)."""

import heapq
import importlib.util
import os
import pickle
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen"))
from aiglib import AIG, reference_columns  # noqa: E402


class G(AIG):
    """AIG with timing-driven multi-input helpers."""

    def lev(self, lit):
        return self.level[lit >> 1]

    def XOR_t(self, lits):
        """XOR of many literals, always combining the two earliest-arriving."""
        lits = [l for l in lits]
        c = 0
        h = []
        for i, l in enumerate(lits):
            if l <= 1:
                c ^= l
            else:
                heapq.heappush(h, (self.lev(l), i, l))
        if not h:
            return c
        k = len(lits)
        while len(h) > 1:
            _, _, a = heapq.heappop(h)
            _, _, b = heapq.heappop(h)
            r = self.XOR(a, b)
            k += 1
            heapq.heappush(h, (self.lev(r), k, r))
        return h[0][2] ^ c

    def AND_t(self, lits):
        h = []
        for i, l in enumerate(lits):
            if l == 0:
                return 0
            if l == 1:
                continue
            heapq.heappush(h, (self.lev(l), i, l))
        if not h:
            return 1
        k = len(lits)
        while len(h) > 1:
            _, _, a = heapq.heappop(h)
            _, _, b = heapq.heappop(h)
            r = self.AND(a, b)
            k += 1
            heapq.heappush(h, (self.lev(r), k, r))
        return h[0][2]

    def OR_t(self, lits):
        return self.AND_t([l ^ 1 for l in lits]) ^ 1

    def MUX(self, s, t, e):
        """s ? t : e with select/data coincidence folded to a single AND/OR."""
        if s > 1:
            if t == s:
                return self.OR(s, e)
            if t == s ^ 1:
                return self.AND(s ^ 1, e)
            if e == s:
                return self.AND(s, t)
            if e == s ^ 1:
                return self.OR(s ^ 1, t)
        return AIG.MUX(self, s, t, e)

    def MUXx(self, s, t, e):
        """s ? t : e as e ^ (s & (t ^ e)) (XOR form)."""
        return self.XOR(e, self.AND(s, self.XOR(t, e)))

    # prefix XOR: returns inclusive prefixes P[i] = x0^..^xi
    def prefix_xor(self, xs, kind="sklansky"):
        n = len(xs)
        if kind == "ripple":
            out, acc = [], 0
            for v in xs:
                acc = self.XOR(acc, v)
                out.append(acc)
            return out
        if kind == "direct":   # every prefix its own timing-driven tree (shares via strash)
            return [self.XOR_t(xs[: i + 1]) for i in range(n)]
        P = list(xs)
        if kind == "sklansky":
            d = 1
            while d < n:
                for i in range(n):
                    if (i // d) % 2 == 1:
                        j = (i // d) * d - 1
                        P[i] = self.XOR(P[i], P[j])
                d *= 2
            return P
        if kind == "ks":
            d = 1
            while d < n:
                P = [self.XOR(P[i], P[i - d]) if i >= d else P[i] for i in range(n)]
                d *= 2
            return P
        if kind == "bk":   # Brent-Kung
            d = 1
            while d < n:
                for i in range(2 * d - 1, n, 2 * d):
                    P[i] = self.XOR(P[i], P[i - d])
                d *= 2
            d //= 2
            while d >= 1:
                for i in range(3 * d - 1, n, 2 * d):
                    P[i] = self.XOR(P[i], P[i - d])
                d //= 2
            return P
        raise ValueError(kind)


def read_aiger(path):
    """Parse binary AIGER (combinational).  Returns (n_in, ands[(lhs,r0,r1)], outs)."""
    data = Path(path).read_bytes()
    nl = data.index(b"\n")
    hdr = data[:nl].split()
    M, I, L, O, A = map(int, hdr[1:6])
    assert L == 0
    pos = nl + 1
    outs = []
    for _ in range(O):
        e = data.index(b"\n", pos)
        outs.append(int(data[pos:e]))
        pos = e + 1
    ands = []
    for k in range(A):
        lhs = 2 * (I + 1 + k)
        vals = []
        for _ in range(2):
            x, sh = 0, 0
            while True:
                b = data[pos]
                pos += 1
                x |= (b & 0x7F) << sh
                sh += 7
                if not b & 0x80:
                    break
            vals.append(x)
        r0 = lhs - vals[0]
        r1 = r0 - vals[1]
        ands.append((lhs, r0, r1))
    return I, ands, outs


def instantiate(g, aig_file_or_parsed, inputs):
    """Copy an AIGER into g, substituting `inputs` literals.  Returns output literals."""
    I, ands, outs = aig_file_or_parsed if isinstance(aig_file_or_parsed, tuple) else read_aiger(aig_file_or_parsed)
    m = {0: 0}
    for i in range(I):
        m[i + 1] = inputs[i]

    def lit(l):
        return m[l >> 1] ^ (l & 1)

    for lhs, r0, r1 in ands:
        m[lhs >> 1] = g.AND(lit(r0), lit(r1))
    return [lit(o) for o in outs]


def abc_run(script, timeout=3600):
    r = subprocess.run(["nice", "-n", "10", "abc", "-q", script], capture_output=True, text=True,
                       timeout=timeout)
    return re.sub(r"\x1b\[[0-9;]*m", "", r.stdout + r.stderr)


def abc_stats(path):
    out = abc_run(f'read_aiger "{path}"; print_stats')
    m = re.search(r"\band\s*=\s*(\d+).*?\blev\s*=\s*(\d+)", out, re.S)
    return (int(m[2]), int(m[1])) if m else None


_REF_CACHE = {}


def ref_columns(bench, n_in, n_out, cache_dir):
    key = bench
    if key in _REF_CACHE:
        return _REF_CACHE[key]
    cp = Path(cache_dir) / f"{bench}.refcols.pkl"
    if cp.exists():
        cols = pickle.loads(cp.read_bytes())
    else:
        spec = importlib.util.spec_from_file_location(bench, ROOT / "ref" / f"{bench}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        cols = reference_columns(mod.f, n_in, n_out)
        cp.parent.mkdir(parents=True, exist_ok=True)
        cp.write_bytes(pickle.dumps(cols))
    _REF_CACHE[key] = cols
    return cols


def vbs_front(bench):
    for line in (ROOT / "data/vbs_fronts.tsv").read_text().splitlines():
        p = line.split("\t")
        if p[0] == bench:
            return [tuple(map(int, t.split(":"))) for t in p[1].split()]
    return []


def score(bench, points):
    """BRIEF formula: mean over VBS depths L of floor(100*VBS(L)/min ours at depth<=L)."""
    front = vbs_front(bench)
    s = []
    for L, a in front:
        best = min((A for D, A in points if D <= L), default=None)
        s.append(0 if best is None else (100 * a) // best)
    return sum(s) / len(s) if s else 0.0
