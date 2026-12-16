"""Recover shallow outputs by mapping overlapping groups with the same deadline."""

import argparse
import csv
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cone_portfolio import choose, cone, expand, load_graph
from seed11.exchange import read


def map_group(job):
    path, j, folder, flow, indices = job
    out = folder / f"t{j}.aig"
    run = subprocess.run(
        ["abc", "-q", f'&r "{path}"; {flow}; &w "{out}"'],
        check=False,
        capture_output=True,
        cwd=folder,
        timeout=45,
    )
    if run.returncode or not out.exists():
        raise RuntimeError((flow, run.stdout[-100:]))
    return out, indices


def solve(b, rows, cap, args, pool, donors):
    allowed = [(d, a, p) for d, a, p in rows if d <= cap]
    if not allowed:
        return
    old = min(allowed, key=lambda r: r[1])
    # Donors just beyond the target may already meet timing at individual outputs.
    inputs = [old] + [
        r for r in rows if cap < r[0] <= cap + args.span and r[1] <= args.area
    ][: args.seeds]
    existing = {p for _, _, p in inputs}
    for d, a, path in sorted(donors):
        if len(inputs) >= 1 + args.seeds + args.extra:
            break
        if cap < d <= cap + args.span and a <= args.area and path not in existing:
            inputs.append((d, a, path))
            existing.add(path)
    if len(inputs) == 1:
        return
    g, bank = load_graph([r[2] for r in inputs])

    def add(indices, ys):
        for i, y in zip(indices, ys, strict=True):
            if g.depth(y) <= cap:
                bank[i].setdefault(y, -1)

    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        jobs = []
        for idx, (d, a, p) in enumerate(inputs[1:]):
            source, ports = load_graph([p])
            roots = [next(iter(c)) for c in ports]
            late = [i for i, y in enumerate(roots) if source.depth(y) > cap]
            groups = [tuple(late)]
            if args.intensive:
                groups.append(tuple(range(len(roots))))
            if args.split:
                groups.extend((i,) for i in late)
                groups.extend(tuple(late[i : i + 3]) for i in range(0, len(late), 2))
            for ids in dict.fromkeys(groups):
                if not ids:
                    continue
                tmpfile = folder / f"group{idx}_{len(jobs)}.aig"
                source.write(tmpfile, [roots[i] for i in ids])
                for k, pre in [
                    (4, "&dch -f;"),
                    (5, "&b -d;"),
                    (6, "&sopb; &st;"),
                    (7, "&dch -f;"),
                ]:
                    flow = f"{pre} &if -g -K {k} -C 24; &st; &b -d"
                    jobs.append((tmpfile, len(jobs), folder, flow, ids))
                if args.intensive:
                    for x, y in [(4, 5), (6, 4), (7, 6), (5, 7)]:
                        flow = f"&dch -f; &if -g -K {x} -C 48; &st; &b -d; &sopb; &st; &if -g -K {y} -C 32; &st; &b -d"
                        jobs.append((tmpfile, len(jobs), folder, flow, ids))
        for path, ids in pool.map(map_group, jobs):
            add(ids, expand(g, path))
    choices = []
    for j, col in enumerate(bank):
        options = [(x, cone(g, x)) for x in col if g.depth(x) <= cap]
        # Keep a baseline cone for every bit, including high-cost fallbacks.
        choices.append(options)
    area, depth, result = choose(g, choices, args.width)
    if args.diagnose:
        print(
            b,
            cap,
            area,
            " ".join(str(min(c.bit_count() for _, c in opts)) for opts in choices),
            flush=True,
        )
    if area < old[1]:
        path = args.out / f"{b}_L{cap}.aig"
        if g.write(path, result) != (area, depth):
            raise ValueError("cone accounting")
        return b, f"criticalgroup/L{cap}", path, depth, area
    return None


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("front", type=Path)
    p.add_argument("targets", nargs="+", help="exNNN@level")
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--span", type=int, default=5)
    p.add_argument("--area", type=int, default=3800)
    p.add_argument("--seeds", type=int, default=2)
    p.add_argument("--width", type=int, default=15)
    p.add_argument("--split", action="store_true")
    p.add_argument("--donors", type=Path, nargs="+", default=[])
    p.add_argument("--extra", type=int, default=0)
    p.add_argument("--intensive", action="store_true")
    p.add_argument("--diagnose", action="store_true")
    args = p.parse_args()
    donors = read(args.donors)
    rows = read([args.front])
    args.out = args.out.resolve()
    args.out.mkdir(parents=True)
    with (
        ProcessPoolExecutor(args.jobs) as pool,
        (args.out / "manifest.tsv").open("w", buffering=1) as f,
    ):
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["bench", "knob", "file", "depth", "ands"])
        for t in dict.fromkeys(args.targets):
            b, l = t.split("@")
            r = solve(b, rows[b], int(l), args, pool, donors[b])
            if r:
                w.writerow(r)
