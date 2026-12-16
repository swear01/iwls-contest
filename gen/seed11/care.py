#!/usr/bin/env python3
"""Search for exact replacements using the observable assignments at each gate."""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aiglib import AIG
from cone_portfolio import load_graph


def improve(src, dest, engine, seed, slack=0, *, engine_flags=()):
    if not 0 <= slack <= 999:
        raise ValueError("invalid depth allowance")
    g, bank = load_graph([src])
    roots = [next(iter(col)) for col in bank]
    if g.n > 16:
        raise ValueError("at most 16 inputs")
    text = (
        f"{g.n} {len(g.nodes)} {len(roots)}\n"
        + "".join(f"{a} {b}\n" for a, b in g.nodes)
        + " ".join(map(str, roots))
        + "\n"
    )
    cmd = [str(engine), str(seed)]
    if slack:
        cmd.extend(["--slack", str(slack)])
    cmd.extend(engine_flags)
    result = subprocess.run(cmd, input=text, text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    if len(lines) != len(g.nodes) + 1:
        raise ValueError("incomplete gate stream")
    new = AIG(g.n)
    wires = [0] + new.inputs

    def lit(x):
        return wires[x >> 1] ^ (x & 1)

    for line in lines[:-1]:
        x, y, p = map(int, line.split())
        wires.append(new.AND(lit(x), lit(y)) ^ p)
    out = [lit(int(x)) for x in lines[-1].split()]
    if new.simulate(out) != g.simulate(roots):
        raise ValueError("output mismatch")
    size, depth = new.write(dest, out)
    if size > len(g.nodes) or depth > max(map(g.depth, roots)) + slack:
        raise ValueError("cost regression")
    return size, depth


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--engine", type=Path, required=True)
    p.add_argument(
        "--seed",
        type=int,
        default=0,
        help="0 for strict gains, positive for neutral rewrites, negative to also try two-gate rewrites",
    )
    p.add_argument(
        "--slack",
        type=int,
        default=0,
        help="extra depth allowed for engines supporting --slack",
    )
    args = p.parse_args()
    print(improve(args.source, args.out, args.engine.resolve(), args.seed, args.slack))
