#!/usr/bin/env python3
"""AND breakdown by block for fpunary raw seeds (analysis only; writes nothing to seeds/points).

Rebuilds a variant with the generator, tags every AND node with the block that created it
(first creator wins under structural hashing), restricts to the cone of the final outputs,
then cuts each block out as a standalone AIG (fanins from other blocks become PIs) and counts
it with ABC `strash; print_stats`.

    python3 gen/fpunary_breakdown.py ex231:pow/bip34-sop-ser ...
"""
import inspect
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fpunary as fp  # noqa: E402
from aiglib import AIG  # noqa: E402

STACK = []
LABEL = {}  # var -> label
_and = AIG.AND


def _AND(self, a, b):
    n0 = len(self.nodes)
    r = _and(self, a, b)
    if len(self.nodes) > n0:
        lab = STACK[0] if STACK else "final"
        if lab.startswith("core.sq") and "core.sq.mult" in STACK:
            lab = "core.sq.mult"
        LABEL[r >> 1] = lab
    return r


AIG.AND = _AND


def labelled(fn, lab):
    def w(*a, **k):
        STACK.append(lab(a, k) if callable(lab) else lab)
        try:
            return fn(*a, **k)
        finally:
            STACK.pop()
    return w


def table_label(a, k):
    ctx = inspect.stack()[2]
    src = (ctx.code_context or [""])[0]
    if ctx.function == "bipartite_core":
        return "core.bip." + src.strip().split("=")[0].strip()  # t1 / t2 / cr
    if ctx.function == "build_power":
        if "rcols" in src:
            return "front.r"
        return "core.tab" if "ccols" in src else "Fe"
    if ctx.function == "build_window":
        return "core.tab" if "cc," in src else "Fe"
    return "tab." + ctx.function


fp.fa.table = labelled(fp.fa.table, table_label)
fp.add3 = labelled(fp.add3, "core.bip.add3")
_red = labelled(fp.reduce_columns, "core.sq.mult")


def _reduce(*a, **k):  # partial products before the reduction, rounding/normalise after it
    r = _red(*a, **k)
    if STACK and STACK[0] == "core.sq.pp":
        STACK[0] = "core.sq.round"
    return r


fp.reduce_columns = _reduce
fp.square_core = labelled(fp.square_core, "core.sq.pp")
fp.const_ge = labelled(fp.const_ge, "front.thr")
fp.patch_exceptions = labelled(fp.patch_exceptions, "patch")
_orn, _mux = AIG.OR_n, AIG.MUX
AIG.OR_n = labelled(_orn, "front.z")
AIG.MUX = labelled(_mux, "Fe.chimux")


def abc_count(g, label, cone):
    """Standalone AIG of one block -> ABC strash; print_stats -> (ands, lev)."""
    nodes = sorted(v for v in cone if LABEL.get(v) == label)
    if not nodes:
        return 0, 0
    inside = set(nodes)
    pis, outs = {}, []
    used_out = set()
    for v in cone:
        if v in inside:
            continue
        a, b = g.nodes[v - g.n - 1] if v > g.n else (None, None)
        for l in (a, b):
            if l is not None and (l >> 1) in inside:
                used_out.add(l >> 1)
    for v in FINAL_OUT_VARS:
        if v in inside:
            used_out.add(v)
    h = AIG(0)
    m = {}

    def lit(l):
        v = l >> 1
        if v == 0:
            return l
        if v in inside:
            return m[v] ^ (l & 1)
        if v not in pis:
            h.n += 1
            pis[v] = 2 * h.n
        return pis[v] ^ (l & 1)
    # fanins first: allocate PIs before ANDs (AIG var numbering needs inputs first)
    for v in nodes:
        for l in g.nodes[v - g.n - 1]:
            if (l >> 1) not in inside:
                lit(l)
    h.inputs = [2 * (i + 1) for i in range(h.n)]
    h.level = [0] * (h.n + 1)
    for v in nodes:
        a, b = g.nodes[v - g.n - 1]
        m[v] = _and(h, lit(a), lit(b))
    with tempfile.TemporaryDirectory(dir=fp.ROOT / "seeds/fpunary/tmp") as td:
        p = Path(td) / "b.aig"
        h.write(p, [m[v] for v in sorted(used_out)])
        r = subprocess.run(["abc", "-q", f"read {p}; strash; print_stats"], capture_output=True, text=True)
    mm = re.search(r"and\s*=\s*(\d+)\s+lev\s*=\s*(\d+)", r.stdout)
    return int(mm.group(1)), int(mm.group(2))


def cone_of(g, outs):
    seen, st = set(), [o >> 1 for o in outs]
    while st:
        v = st.pop()
        if v <= g.n or v in seen:
            continue
        seen.add(v)
        a, b = g.nodes[v - g.n - 1]
        st += [a >> 1, b >> 1]
    return seen


FINAL_OUT_VARS = set()


def breakdown(bench, variant, T=60):
    LABEL.clear()
    g, outs = fp.build_variant(bench, variant, T)
    outs, nexc = fp.patch_exceptions(bench, g, outs)
    assert fp.check_fast(bench, g, outs), "self-check failed"
    cone = cone_of(g, outs)
    FINAL_OUT_VARS.clear()
    FINAL_OUT_VARS.update(o >> 1 for o in outs)
    labs = sorted(set(LABEL[v] for v in cone))
    excl = {l: sum(1 for v in cone if LABEL[v] == l) for l in labs}
    alone = {l: abc_count(g, l, cone) for l in labs}
    lev = max(g.level[o >> 1] for o in outs)
    return len(cone), lev, nexc, excl, alone, g


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        bench, variant = spec.split(":")
        tot, lev, nexc, excl, alone, _ = breakdown(bench, variant)
        print(f"{bench}\t{variant}\ttotal={tot}\tlev={lev}\texc={nexc}\t" +
              "\t".join(f"{l}={excl[l]}({alone[l][0]}@{alone[l][1]})" for l in excl), flush=True)
