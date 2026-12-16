"""Pool alternative implementations obtained by symmetries of the inputs."""

import argparse
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from aiglib import AIG
from cone_portfolio import load_graph
from seed11.exchange import read
from seed12.share import generate
from seed13.divisors import Divisors

SYMMETRIC = [
    f"ex{i}"
    for i in [240, 241, 244, 245, 246, 249, 250, 251, 252, 253, *range(255, 265)]
]


BUTTERFLIES = [f"ex{i}" for i in range(285, 290)]


def permutations(b, n):
    if b in BUTTERFLIES:
        # The first layer sorts adjacent pairs. Swapping a pair cannot
        # affect the key if both inputs lie outside the two 4-bit fields.
        inner = range(4, n - 5, 2)
        for mask in range(1, 1 << len(inner)):
            order = list(range(n))
            for bit, i in enumerate(inner):
                if mask >> bit & 1:
                    order[i], order[i + 1] = i + 1, i
            yield order
        return

    # Exchange factors in a product, or the two commutative arguments.
    yield [(i + n // 2) % n for i in range(n)]
    if b in ("ex250", "ex251", "ex252", "ex253"):
        stride = 4 if b in ("ex250", "ex251") else 2
        yield [i ^ stride for i in range(n)]
        yield [i ^ 8 if i & stride else i for i in range(n)]
        yield [i ^ 8 if not i & stride else i for i in range(n)]
        yield [i ^ (stride + 8) for i in range(n)]
        if stride == 2:
            yield [i ^ 4 for i in range(n)]


def rotate(g, roots, order, path):
    a = AIG(g.n)
    wires = [0] + [a.inputs[i] for i in order]

    def lit(x):
        return wires[x >> 1] ^ (x & 1)

    for l, r in g.nodes:
        wires.append(a.AND(lit(l), lit(r)))
    outs = [lit(x) for x in roots]
    if g.simulate(roots) != a.simulate(outs):
        raise ValueError("not a symmetry")
    size, depth = a.write(path, outs)
    return depth, size, path


def task(t):
    b, rows, base, out = t
    dest = out / b
    dest.mkdir()
    args = SimpleNamespace(
        area=4800,
        nodes=84000,
        cut=90,
        modes=["area", "depth"],
        method="joint",
        out=dest,
    )
    with TemporaryDirectory() as tmp:
        extra = []
        for d, a, path in rows:
            if a > args.area:
                continue
            g, ports = load_graph([path])
            roots = [next(iter(p)) for p in ports]
            for i, order in enumerate(permutations(b, g.n)):
                extra.append(rotate(g, roots, order, Path(tmp) / f"{d}-{i}.aig"))
        for_donor = sorted(extra, key=lambda x: x[1]) + base
        keep = []
        for _, k, p, d, a, *_ in generate(b, rows, for_donor, args, Divisors):
            if a < min([s for l, s, f in rows if l <= d] + [10**10]):
                keep.append((b, k.replace("share/", "mirror/"), p, d, a))
        return keep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("front", type=Path)
    ap.add_argument("--donors", type=Path, nargs="+", default=[])
    ap.add_argument(
        "--bench", choices=SYMMETRIC + BUTTERFLIES, nargs="+", default=SYMMETRIC
    )
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=1)
    args = ap.parse_args()
    rows = read([args.front])
    base = read(args.donors)
    args.out = args.out.resolve()
    args.out.mkdir(parents=True)
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w", buffering=1) as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for hits in pool.map(
            task, [(b, rows[b], base[b], args.out) for b in dict.fromkeys(args.bench)]
        ):
            w.writerows(hits)
