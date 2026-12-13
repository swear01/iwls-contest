#!/usr/bin/env python3
"""IWLS 2027 baseline: map AIGs (or the truth table itself) onto iwls27.genlib with a few ABC
recipes, verify each mapped BLIF against the truth table, cost it with sta.py, and keep the
team-local Pareto set as  OUT/exNNN_DDD.blif .

    baseline_map.py OUT exNNN [exNNN ...] [--aig-dir DIR]   # DIR/exNNN*.aig used as extra sources
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from sta import cost, read_genlib  # noqa: E402

RECIPES = ["map", "map -a", "dch; map", "dch; map -a", "amap", "dch; amap"]


def abc(cmd, timeout=600):
    r = subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=timeout)
    return re.sub(r"\x1b\[[0-9;]*m", "", r.stdout + r.stderr)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("benches", nargs="+")
    p.add_argument("--aig-dir", type=Path)
    p.add_argument("--genlib", type=Path, default=ROOT / "data/iwls27.genlib")
    a = p.parse_args()
    cells = read_genlib(a.genlib)
    a.out.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    for bench in a.benches:
        truth = ROOT / f"data/truth/{bench}.truth"
        sources = [("truth", f'read_truth -xf "{truth}"; strash')]
        if a.aig_dir:
            sources += [(f.stem, f'read_aiger "{f}"; strash') for f in sorted(a.aig_dir.glob(f"{bench}*.aig"))]
        points = []
        for sname, read in sources:
            for i, recipe in enumerate(RECIPES):
                blif = tmp / f"{bench}-{sname}-{i}.blif"
                abc(f'read_genlib "{a.genlib}"; {read}; {recipe}; write_blif "{blif}"')
                if not blif.exists():
                    continue
                check = abc(f'read_genlib "{a.genlib}"; read_blif "{blif}"; strash; &get; &cec -t "{truth}"')
                if "are equivalent" not in check:
                    print(f"{bench}\t{sname}\t{recipe}\tNOT VERIFIED", file=sys.stderr)
                    continue
                area, delay = cost(cells, blif)
                points.append((int(delay), area, blif, sname, recipe))
        best = {}
        for d, ar, f, s, r in sorted(points, key=lambda t: (t[0], t[1])):
            if all(ar < b[1] for b in best.values()):
                best[d] = (d, ar, f, s, r)
        for d, ar, f, s, r in best.values():
            shutil.copy(f, a.out / f"{bench}_{d:03d}.blif")
            print(f"{bench}\t{d}\t{ar:g}\t{s}\t{r}")
    shutil.rmtree(tmp)


if __name__ == "__main__":
    main()
