#!/usr/bin/env python3
"""Segmented-ROM generators for exp-family benches (ex200/201/202/220/221/222).

Architectures (all: select-bit decode  x  ABC-synthesised per-segment tables, AND-OR merged):
  expseg   : segment on the exponent field; each live binade gets its own table over (sign, frac).
  sexpseg  : sign-parallel; segment on (sign, exponent); tables over frac only.
  hiseg    : exponent + top-H fraction bits select; table over (sign, low frac). (residual split)
Identical segment tables are merged (their decode conditions OR-ed), so saturating binades
(1.0 / 0 / inf / NaN) collapse into constant groups. Self-checks all 65536 inputs.

  python3 exp.py ex200 expseg --out out/ex200_expseg.aig [--script db] [--hi 2]
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

import argparse
import hashlib
import importlib.util
import os
import subprocess

from aiglib import AIG

FMT = {"ex200": 7, "ex201": 7, "ex202": 7, "ex220": 10, "ex221": 10, "ex222": 10}
SCRIPTS = {
    "db": "collapse; sop; fx; strash; dc2; &get -n; &b; &put; &get -n; &b; &put",
    "dch": "collapse; sop; fx; strash; dc2; &get -n; &dch; &if -K 6; &mfs; &st; &b; &put",
    "lite": "collapse; strash; balance",
}
TMP = ROOT / "seeds/seed6/tmp"
TMP.mkdir(parents=True, exist_ok=True)


def ref(bench):
    spec = importlib.util.spec_from_file_location(bench, ROOT / "ref" / f"{bench}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [mod.f(x) for x in range(65536)]


def read_aiger(data):
    nl = data.index(b"\n")
    _M, I, _L, O, A = map(int, data[:nl].split()[1:6])
    pos = nl + 1
    outs = []
    for _ in range(O):
        e = data.index(b"\n", pos)
        outs.append(int(data[pos:e]))
        pos = e + 1
    ands = []
    for k in range(A):
        lhs = 2 * (I + 1 + k)
        ds = []
        for _ in range(2):
            x = sh = 0
            while True:
                b = data[pos]
                pos += 1
                x |= (b & 0x7F) << sh
                sh += 7
                if not b & 0x80:
                    break
            ds.append(x)
        r0 = lhs - ds[0]
        ands.append((lhs, r0, r0 - ds[1]))
    return I, outs, ands


def synth(cols, n, script):
    if n == 0:
        return None
    key = hashlib.sha1(f"{script}|{n}|{cols}".encode()).hexdigest()[:20]
    out = TMP / f"{key}.aig"
    if not out.exists():
        tt = TMP / f"{key}.{os.getpid()}.truth"
        tt.write_text("".join(format(c, f"0{1 << n}b") + "\n" for c in cols))
        tmp = TMP / f"{key}.{os.getpid()}.aig"
        subprocess.run(
            [
                "abc",
                "-q",
                f'read_truth -xf "{tt}"; {SCRIPTS[script]}; write_aiger "{tmp}"',
            ],
            capture_output=True,
            check=True,
            text=True,
            timeout=900,
            cwd=TMP,
        )
        os.replace(tmp, out)
        tt.unlink()
    return out.read_bytes()


def embed(g, cols, n, inputs, script):
    full = (1 << (1 << n)) - 1
    if n == 0:
        return [c & 1 for c in cols]
    res = [None] * len(cols)
    live = []
    for j, c in enumerate(cols):
        if c == 0:
            res[j] = 0
        elif c == full:
            res[j] = 1
        elif c in [cols[k] for k in live]:
            res[j] = ("dup", [cols[k] for k in live].index(c))
        else:
            live.append(j)
    if not live:
        return res
    I, outs, ands = read_aiger(synth([cols[k] for k in live], n, script))
    m = {0: 0}
    for i in range(I):
        m[i + 1] = inputs[i]
    lit = lambda l: m[l >> 1] ^ (l & 1)
    for lhs, a, b in ands:
        m[lhs >> 1] = g.AND(lit(a), lit(b))
    lo = [lit(o) for o in outs]
    for k, j in enumerate(live):
        res[j] = lo[k]
    return [lo[r[1]] if isinstance(r, tuple) else r for r in res]


def bal_or(g, lits):
    lits = [l for l in lits if l != 0]
    if any(l == 1 for l in lits):
        return 1
    while len(lits) > 1:
        lits = [
            g.OR(lits[i], lits[i + 1]) if i + 1 < len(lits) else lits[i]
            for i in range(0, len(lits), 2)
        ]
    return lits[0] if lits else 0


def build(bench, arch, script="db", hi=2, dscript="db"):
    m = FMT[bench]
    vals = ref(bench)
    g = AIG(16)
    X = g.inputs
    if arch == "expseg":
        sel = list(range(m, 15))
        tab = list(range(m)) + [15]
    elif arch == "sexpseg":
        sel = list(range(m, 16))
        tab = list(range(m))
    elif arch == "hiseg":
        sel = list(range(m - hi, 16))
        tab = list(range(m - hi))
    else:
        raise ValueError(arch)
    nt = len(tab)
    ns = len(sel)
    groups = {}  # table cols tuple -> list of select patterns
    for s in range(1 << ns):
        base = sum(((s >> k) & 1) << b for k, b in enumerate(sel))
        cols = [0] * 16
        for t in range(1 << nt):
            x = base | sum(((t >> k) & 1) << b for k, b in enumerate(tab))
            v = vals[x]
            for j in range(16):
                if (v >> j) & 1:
                    cols[j] |= 1 << t
        groups.setdefault(tuple(cols), []).append(s)
    # biggest group becomes the default (no decode needed: out = default unless other group fires)
    order = sorted(groups.items(), key=lambda kv: -len(kv[1]))
    dflt_cols, _ = order[0]
    rest = order[1:]
    # decoder: one output per non-default group, function of select bits
    dec_cols = []
    for _, pats in rest:
        c = 0
        for s in pats:
            c |= 1 << s
        dec_cols.append(c)
    dec = embed(g, dec_cols, ns, [X[b] for b in sel], dscript) if rest else []
    tin = [X[b] for b in tab]
    outs = []
    tabs = [embed(g, list(cols), nt, tin, script) for cols, _ in rest]
    dtab = embed(g, list(dflt_cols), nt, tin, script)
    anyfire = bal_or(g, dec)
    for j in range(16):
        terms = [g.AND(d, t[j]) for d, t in zip(dec, tabs)]
        terms.append(g.AND(anyfire ^ 1, dtab[j]))
        outs.append(bal_or(g, terms))
    sim = g.simulate(outs)
    for j in range(16):
        exp = sum(((vals[x] >> j) & 1) << x for x in range(65536))
        if sim[j] != exp:
            raise ValueError(f"output {j} mismatch")
    return g, outs, len(groups)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("bench", choices=FMT)
    ap.add_argument("arch", choices=["expseg", "sexpseg", "hiseg"])
    ap.add_argument("--script", choices=SCRIPTS, default="db")
    ap.add_argument("--hi", type=int, default=2)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    g, outs, ng = build(a.bench, a.arch, a.script, a.hi)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    area, depth = g.write(a.out, outs)
    print(f"{a.bench} {a.arch} groups={ng} {area} AND @ {depth} exact")
