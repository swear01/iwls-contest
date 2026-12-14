#!/usr/bin/env python3
"""Structural metrics for one AIG (or a list): AND, level, output-cone sharing, level histogram.

BLIF from ABC wraps long `.inputs` / `.outputs` lines with a trailing backslash, so join
continuations first — parsing only the first line silently drops the tail outputs and skews the
sharing number.

    struct_one.py FILE [FILE ...]
"""
import subprocess
import sys
from collections import Counter


def load_blif(path):
    raw = open(path).read().replace("\\\n", " ")
    fanin, outputs = {}, []
    for line in raw.splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == ".names":
            names = t[1:]
            fanin.setdefault(names[-1], tuple(names[:-1]))
        elif t[0] == ".outputs":
            outputs = t[1:]
    return fanin, outputs


def metrics(path):
    blif = "/tmp/_struct.blif"
    subprocess.run(["abc", "-q", f'read_aiger "{path}"; write_blif "{blif}"'],
                   capture_output=True, text=True)
    fanin, outputs = load_blif(blif)
    memo = {}

    def level(n):
        if n in memo:
            return memo[n]
        ins = fanin.get(n, ())
        memo[n] = 0 if not ins else 1 + max(level(i) for i in ins)
        return memo[n]

    ands = [n for n, ins in fanin.items() if len(ins) == 2]
    for n in ands:
        level(n)
    hist = Counter(memo[n] for n in ands)
    lv = max(hist) if hist else 0
    cone = 0
    for o in outputs:
        if o not in fanin:
            continue
        seen, todo = set(), [o]
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            todo.extend(fanin.get(n, ()))
        cone += len(seen)
    pis = sum(1 for n, ins in fanin.items() if not ins)
    return {"and": len(ands), "lev": lv, "pis": pis, "pos": len(outputs),
            "sharing": round(cone / max(len(ands), 1), 2),
            "top25": round(100 * sum(c for l, c in hist.items() if l > lv * 0.75) / max(len(ands), 1)),
            "l13": [hist[l] for l in range(1, 4)]}


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(f, metrics(f))
