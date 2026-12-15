#!/usr/bin/env python3
"""Build hybrid seeds by choosing an implementation per output under a depth cap.

The input TSVs contain verified bench/depth/ands/file rows. All sources for a
benchmark must use the same I/O order. Output is a candidate manifest awaiting
independent ABC equivalence checks. No score is awarded by this generator.
"""

import argparse
import csv
from collections import defaultdict
from pathlib import Path

from aiglib import AIG
from fpexp2_aig import _read_aiger


def expand(graph, path):
    """Import one circuit into the shared graph and return its mapped outputs."""
    n, outputs, nodes = _read_aiger(path.read_bytes())
    if n != graph.n:
        raise ValueError(f"incompatible inputs in {path}")
    mapping = [0] + graph.inputs

    def lit(x):
        return mapping[x >> 1] ^ (x & 1)

    for _, a, b in nodes:
        mapping.append(graph.AND(lit(a), lit(b)))
    return [lit(out) for out in outputs]


def load_graph(files):
    """Share equal ANDs across all source circuits before costing the outputs."""
    graph = None
    choices = []
    for index, path in enumerate(files):
        if graph is None:
            with path.open("rb") as f:
                graph = AIG(int(f.readline().split()[2]))
            outputs = expand(graph, path)
            choices = [{} for _ in outputs]
        else:
            outputs = expand(graph, path)
        if len(outputs) != len(choices):
            raise ValueError(f"incompatible I/O in {path}")
        for bank, out in zip(choices, outputs):
            bank.setdefault(out, index)
    return graph, choices


def cone(graph, literal):
    """Return a bitmap of reachable AND nodes. Inputs have no area cost."""
    pending = [literal >> 1]
    bits = bytearray((len(graph.nodes) + 7) // 8)
    while pending:
        i = pending.pop() - graph.n - 1
        if i < 0 or bits[i // 8] & (1 << (i % 8)):
            continue
        bits[i // 8] |= 1 << (i % 8)
        a, b = graph.nodes[i]
        pending.extend((a >> 1, b >> 1))
    return int.from_bytes(bits, "little")


def choose(graph, options, width):
    """Bounded search over unions of cones, counting a shared AND only once."""
    # Start with expensive outputs. Smaller cones often reuse their logic.
    order = sorted(
        range(len(options)), key=lambda j: -min(c.bit_count() for _, c in options[j])
    )
    beam = {0: ()}
    for j in order:
        expanded = {}
        for used, roots in beam.items():
            for lit, bits in options[j]:
                expanded.setdefault(used | bits, roots + (lit,))
        beam = {u: expanded[u] for u in sorted(expanded, key=int.bit_count)[:width]}
    best = min(beam, key=int.bit_count)
    roots = [None] * len(order)
    for j, lit in zip(order, beam[best]):
        roots[j] = lit
    return best.bit_count(), max(map(graph.depth, roots)), roots


def generate(bench, rows, dest, width, caps):
    graph, banks = load_graph([r[2] for r in rows])
    choices = [
        [(graph.depth(lit), lit, cone(graph, lit)) for lit in bank] for bank in banks
    ]
    bound = float("inf")
    for cap in sorted(set(caps)):
        bound = min(
            bound, min((a for d, a, _ in rows if d <= cap), default=float("inf"))
        )
        opts = [[(lit, c) for d, lit, c in col if d <= cap] for col in choices]
        if not all(opts):
            continue
        area, depth, roots = choose(graph, opts, width)
        if area >= bound:
            continue
        path = dest / f"{bench}_beam{width}_l{cap}.aig"
        if graph.write(path, roots) != (area, depth):
            raise ValueError("unexpected output cost")
        bound = area
        sources = [str(bank[root]) for bank, root in zip(banks, roots)]
        yield (
            bench,
            f"cone-beam/w{width}-l{cap}",
            path.resolve(),
            depth,
            area,
            ",".join(sources),
        )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path, nargs="+")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--bench", nargs="+")
    p.add_argument("--width", type=int, default=5)
    p.add_argument(
        "--targets", type=Path, help="TSV with bench and L columns of depth caps"
    )
    args = p.parse_args()
    if args.width < 1:
        p.error("width must be positive")
    rows, targets = defaultdict(dict), defaultdict(list)
    for path in args.inputs:
        with path.open() as stream:
            for r in csv.DictReader(stream, delimiter="\t"):
                b = r["bench"]
                if args.bench and b not in args.bench:
                    continue
                f = Path(r["file"]).expanduser().resolve()
                rows[b][f] = (int(r["depth"]), int(r["ands"]), f)
    if args.targets:
        with args.targets.open() as stream:
            for r in csv.DictReader(stream, delimiter="\t"):
                targets[r["bench"]].append(int(r["L"]))
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "manifest.tsv").open("w", buffering=1) as fh:
        writer = csv.writer(fh, delimiter="\t", lineterminator="\n")
        writer.writerow(["bench", "knob", "file", "depth", "ands", "source_indices"])
        for b in sorted(rows):
            candidates = list(rows[b].values())
            caps = (
                targets[b]
                if args.targets
                else range(1, max(d for d, _, _ in candidates) + 1)
            )
            writer.writerows(generate(b, candidates, args.out, args.width, caps))


if __name__ == "__main__":
    main()
