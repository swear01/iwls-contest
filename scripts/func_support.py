#!/usr/bin/env python3
"""Per-output functional support of an AIG: which PIs really change each PO.

Structural cones over-approximate — every output of a table-like circuit "depends" on all inputs —
so this simulates all 2**n patterns as bit-parallel columns and then flips one PI at a time. Flipping
PI i maps pattern x to x ^ (1 << i), which is a fixed bit permutation of the column, so it costs a
mask and two shifts.

    func_support.py FILE [FILE ...]
"""
import subprocess
import sys


def load_blif(path):
    raw = open(path).read().replace("\\\n", " ")
    fanin, outputs, inputs = {}, [], []
    pending = None
    for line in raw.splitlines():
        t = line.split()
        if not t:
            continue
        if pending:                                   # cube line after a single-name .names
            if t == ["1"]:
                fanin[pending] = ("__one__",)
            pending = None
            continue
        if t[0] == ".names":
            n = t[1:]
            if len(n) == 1:
                pending = n[0]                        # constant: cube follows
                fanin.setdefault(n[0], ())
            else:
                fanin.setdefault(n[-1], tuple(n[:-1]))
        elif t[0] == ".outputs":
            outputs = t[1:]
        elif t[0] == ".inputs":
            inputs = t[1:]
    return fanin, inputs, outputs


def simulate(fanin, inputs, outputs, n):
    N = 1 << n
    full = (1 << N) - 1
    vals = {}
    for i, name in enumerate(inputs):
        period = 1 << i
        unit = ((1 << period) - 1) << period          # zeros then ones for one period pair
        pat, width = unit, 2 * period
        while width < N:
            pat |= pat << width
            width <<= 1
        vals[name] = pat & full
    sys.setrecursionlimit(1000000)

    def value(cur):
        if cur in vals:
            return vals[cur]
        acc = full
        for i in fanin.get(cur, ("__zero__",)):
            acc &= full if i == "__one__" else value(i)
        vals[cur] = acc
        return acc

    for o in outputs:
        value(o)
    return vals, full


def flip(column, i, n):
    period = 1 << i
    N = 1 << n
    full = (1 << N) - 1
    low = ((1 << period) - 1) << period
    pat, width = low, 2 * period
    while width < N:
        pat |= pat << width
        width <<= 1
    lowmask = pat & full
    return ((column & lowmask) << period) | (((column >> period) & lowmask))


def report(path):
    blif = "/tmp/_support.blif"
    subprocess.run(["abc", "-q", f'read_aiger "{path}"; write_blif "{blif}"'],
                   capture_output=True, text=True)
    fanin, inputs, outputs = load_blif(blif)
    n = len(inputs)
    vals, full = simulate(fanin, inputs, outputs, n)
    supp = []
    for o in outputs:
        base = vals.get(o, 0)
        dep = sum(1 for i in range(n) if flip(base, i, n) != base)
        supp.append(dep)
    return n, supp


if __name__ == "__main__":
    for f in sys.argv[1:]:
        n, supp = report(f)
        print(f"{f}: {n} PI, per-output functional support {supp}")
