#!/usr/bin/env python3
"""Structural seeds for the self-controlled butterfly shuffles (ex285-ex289).

These benches are small (the VBS stops at 154-310 AND, depth 10-19) and our area is already within
1.1-1.4x, but ex285 scores 41.5 purely from *depth misses*: the VBS starts at level 10 and our
shallowest point is level 12. Flat synthesis cannot get there because the function is a controlled
permutation rather than a sum of products, so this generator builds the permutation itself:

    control = (x ^ (x >> 8)) & 15
    lanes   = per adjacent pair: 0b01 -> 0b10, everything else unchanged
    switch  = two-lane exchange whose condition is a function of both lanes
    route   = each 2-bit lane block goes to one of four output positions chosen by control & 3

Everything is simulated on all 4,096 inputs against `ref/ex285.py` before it is written.

    python3 gen/butterfly.py --bench ex285 ex286 ex287 ex288 ex289 --out seeds/bfly
    python3 gen/butterfly.py --bench ex285 --dry          # verify, write nothing

Then register with `scripts/verify_seed.py` (ABC &cec against the truth table). Area and depth in
the output come from ABC `print_stats`, not from the builder.
"""
import argparse
import importlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen"))
sys.path.insert(0, str(ROOT / "ref"))
from aiglib import AIG, reference_columns  # noqa: E402


def bits_of(x_lits, lo, n):
    return x_lits[lo:lo + n]


def mux4(g, sel1, sel0, a):
    """4:1 mux, a[0] chosen by (sel1,sel0)==(0,0), a[1] by (0,1), a[2] by (1,0), a[3] by (1,1)."""
    return g.MUX(sel1, g.MUX(sel0, a[3], a[2]), g.MUX(sel0, a[1], a[0]))


def switch(g, a, b, reverse):
    """The reference's _switch: selector = b if a == 0b10 else a; swap iff (selector == 0b11) ^ reverse.

    Returns (out_a, out_b) as 2-bit tuples. `reverse` is a literal (0/1 for constants or a control bit).
    """
    a_is_2 = g.AND(a[0] ^ 1, a[1])                      # a == 0b10
    sel = [g.MUX(a_is_2, b[0], a[0]), g.MUX(a_is_2, b[1], a[1])]
    swap = g.XOR(g.AND(sel[0], sel[1]), reverse)        # sel == 0b11, possibly inverted
    return ([g.MUX(swap, b[0], a[0]), g.MUX(swap, b[1], a[1])],
            [g.MUX(swap, a[0], b[0]), g.MUX(swap, a[1], b[1])])


def build(bench, pics=12):
    """12 inputs, 12 outputs, one AIG."""
    g = AIG(pics)
    x = g.inputs
    control = [g.XOR(x[i], x[i + 8]) for i in range(4)]  # (x ^ (x>>8)) & 15

    lanes = []
    for k in range(6):
        i = 2 * k
        pair_is_1 = g.AND(x[i], x[i + 1] ^ 1)            # pair == 0b01
        lanes.append((g.AND(pair_is_1 ^ 1, x[i]),        # 0b01 -> 0b10, else unchanged
                      g.MUX(pair_is_1, 1, x[i + 1])))

    # switch lanes within each nibble, reverse = True
    for i in (0, 2, 4):
        lanes[i], lanes[i + 1] = switch(g, lanes[i], lanes[i + 1], 1)

    out = [0] * 12
    for i in (0, 1):
        middle, rest = switch(g, lanes[i], lanes[i + 2], control[2])
        low, high = switch(g, rest, lanes[i + 4], control[3] ^ 1)
        for block, pair in enumerate((low, middle, high)):
            for p in range(4):
                # source index (i',j) with 2*i'+j == p ^ (control & 3)
                c0 = control[0] ^ ((p >> 0) & 1)
                c1 = control[1] ^ ((p >> 1) & 1)
                # a[2*i'+j] is block bit j of lane i'; both i' come from the two loop iterations,
                # so collect them first (see below): we need the same block of both i.
                out[4 * block + p] = (block, p, c0, c1)
    # the routing needs both i values per (block, position); rebuild with that in mind
    out = [0] * 12
    per_i = {}
    for i in (0, 1):
        middle, rest = switch(g, lanes[i], lanes[i + 2], control[2])
        low, high = switch(g, rest, lanes[i + 4], control[3] ^ 1)
        per_i[i] = (low, middle, high)
    for block in range(3):
        for p in range(4):
            a = [per_i[i][block][j] for i in range(2) for j in range(2)]
            c0 = control[0] ^ ((p >> 0) & 1)
            c1 = control[1] ^ ((p >> 1) & 1)
            out[4 * block + p] = mux4(g, c1, c0, a)
    return g, out


def verify(bench, g, out, dry, dest):
    mod = importlib.import_module(bench)
    want = reference_columns(mod.f, 12, 12)
    got = g.simulate(out)
    bad = sum(1 for j in range(12) if want[j] != got[j])
    if bad:
        print(f"  {bench}: MISMATCH in {bad}/12 output columns -- not written")
        return False
    nodes = len([n for n in g.nodes])
    lvl = max(g.depth(o) for o in out)
    print(f"  {bench}: simulate 4096/4096 ok, builder nodes {nodes}, builder level {lvl}")
    if not dry:
        dest.parent.mkdir(parents=True, exist_ok=True)
        g.write(dest, out)
        stats = subprocess.run(["abc", "-q", f'read_aiger "{dest}"; print_stats'],
                               capture_output=True, text=True).stdout
        line = " ".join(stats.split())
        print(f"  {bench}: wrote {dest.name}; abc {line}")
    return True


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", nargs="+", default=["ex285"])
    ap.add_argument("--out", type=Path, default=ROOT / "seeds/bfly")
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args(argv)
    for bench in args.bench:
        g, out = build(bench)
        dest = args.out / f"{bench}_bfly.aig"
        if not verify(bench, g, out, args.dry, dest):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
