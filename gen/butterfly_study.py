"""One self-controlled butterfly for 12..16 wires, with two exact factorizations."""

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aiglib import AIG
from seed11.fly import build as fly


def network(n, mode):
    g = AIG(n)
    x = g.inputs
    keys = [g.XOR(x[i], x[n - 4 + i]) for i in range(4)]
    wires = x[:]
    # An ordered pair is 00, 11, or the unique mixed code selected by key 0.
    # A half switch can break this property in the next stage.
    ordered = set(range(0, n - 1, 2))
    for stage, d in enumerate((1, 2, 4, 8)):
        prev = wires[:]
        if stage == 0 and mode != "direct":
            for j in ordered:
                a, b = prev[j : j + 2]
                wires[j] = g.MAJ(a, b, keys[0])
                wires[j + 1] = g.MAJ(a, b, keys[0] ^ 1)
            continue
        keep = ordered.copy()
        for j in range(n - d):
            if j & d:
                continue
            base = j & ~1
            if mode == "shared" and base in ordered and base + d in ordered:
                # When the left pair is mixed, a homogeneous right pair
                # differs at just one wire. When both are mixed they agree.
                selector = g.MAJ(prev[base], prev[base + 1], prev[base + d])
            else:
                selector = prev[j ^ 1]
            swap = g.XNOR(selector, keys[stage])
            wires[j] = g.MUX(swap, prev[j + d], prev[j])
            wires[j + d] = g.MUX(swap, prev[j], prev[j + d])
            if stage and (base not in ordered or base + d not in ordered):
                keep.difference_update([base, base + d])
        ordered = keep
    return g, wires


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument(
        "--truth", type=Path, default=Path(__file__).resolve().parents[1] / "data/truth"
    )
    args = p.parse_args()
    args.out = args.out.resolve()
    args.out.mkdir(parents=True)
    with (args.out / "manifest.tsv").open("w") as stream:
        w = csv.writer(stream, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for n in range(12, 17):
            b = f"ex{273 + n}"
            truth = [
                int(s, 2) for s in (args.truth / (b + ".truth")).read_bytes().split()
            ]
            for mode in ("direct", "majority", "shared", "pola11", "wing12", "wing14"):
                g, y = (
                    fly(n, mode[:-2], int(mode[-2:]))
                    if mode[-2:].isdigit()
                    else network(n, mode)
                )
                if g.simulate(y) != truth:
                    raise ValueError((b, mode))
                path = args.out / f"{b}_{mode}.aig"
                a, d = g.write(path, y)
                w.writerow([b, "butterfly/" + mode, path, d, a])


if __name__ == "__main__":
    main()
