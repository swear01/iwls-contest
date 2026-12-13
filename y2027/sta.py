#!/usr/bin/env python3
"""IWLS 2027 cost model for a mapped BLIF over iwls27.genlib.

    sta.py LIB.genlib FILE.blif [...]   ->  file  area  delay

Area  = sum of cell areas (transistors).
Delay = static timing: primary inputs arrive at 0 with no load penalty; a gate's output
        arrives at max(input arrival) + D + (F - 1), where D = genlib block delay + 1 and
        F = number of pins it drives (each fanout pin and each primary output counts 1).
This follows the published rules (genlib block = D - 1, fanout coefficient 1, all input loads 1).
"""
import re
import sys
from collections import defaultdict


def read_genlib(path):
    cells = {}
    text = open(path, encoding="utf-8-sig").read().replace("\r", "")
    for m in re.finditer(r"^GATE\s+(\S+)\s+([\d.]+)\s+(\w+)=([^;]*);(.*?)(?=^GATE|\Z)", text, re.M | re.S):
        name, area, _out, _expr, rest = m.groups()
        pins = re.findall(r"PIN\s+(\S+)\s+\S+\s+([\d.]+)\s+[\d.]+\s+([\d.]+)\s+([\d.]+)", rest)
        block = max((float(p[2]) for p in pins), default=0.0)
        fan = max((float(p[3]) for p in pins), default=0.0)
        cells[name] = (float(area), block, fan)
    return cells


def cost(cells, path):
    lines = open(path).read().replace("\\\n", " ").splitlines()
    inputs, outputs, gates = [], [], []
    for line in lines:
        tok = line.split()
        if not tok:
            continue
        if tok[0] == ".inputs":
            inputs += tok[1:]
        elif tok[0] == ".outputs":
            outputs += tok[1:]
        elif tok[0] == ".gate":
            pins = dict(t.split("=", 1) for t in tok[2:])
            out = pins.pop("O") if "O" in pins else pins.pop(list(pins)[-1])
            gates.append((tok[1], list(pins.values()), out))
        elif tok[0] in (".names", ".latch", ".subckt"):
            raise ValueError(f"{path}: unmapped construct {tok[0]}")
    load = defaultdict(int)
    for _, ins, _ in gates:
        for n in ins:
            load[n] += 1
    for o in outputs:
        load[o] += 1
    driver = {out: (cell, ins) for cell, ins, out in gates}
    arrival = {n: 0.0 for n in inputs}
    area = sum(cells[c][0] for c, _, _ in gates)

    def arr(n):
        if n in arrival:
            return arrival[n]
        cell, ins = driver[n]
        _, block, fan = cells[cell]
        t = max((arr(i) for i in ins), default=0.0) + block + fan * load[n]
        arrival[n] = t
        return t

    sys.setrecursionlimit(1 << 20)
    delay = max((arr(o) for o in outputs), default=0.0)
    return area, delay


if __name__ == "__main__":
    cells = read_genlib(sys.argv[1])
    for f in sys.argv[2:]:
        a, d = cost(cells, f)
        print(f"{f}\t{a:g}\t{d:g}")
