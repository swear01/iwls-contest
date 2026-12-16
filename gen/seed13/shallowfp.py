"""Build shallow reciprocal ROMs with shared four-input function banks."""

import importlib
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from seed9.rp import specials
from structured_lib import G

FULL = 65535


def masks():
    """Enumerate all four-input functions reachable in at most three levels."""
    table = {0: 0, FULL: 0}
    for m in (0xAAAA, 0xCCCC, 0xF0F0, 0xFF00):
        table[m] = table[FULL ^ m] = 0
    options = defaultdict(list)
    for depth in range(1, 4):
        prev = list(table.items())
        for i, (a, ca) in enumerate(prev):
            for b, cb in prev[:i]:
                f = a | b
                if f in (a, b):
                    continue
                if f in table and table[f] < depth:
                    continue
                table[f] = table[FULL ^ f] = depth
                options[f].append((a, b, 0))
                options[FULL ^ f].append((a, b, 1))
    return table, options


DEP, OPT = masks()


@lru_cache(None)
def pairs(mask):
    choices = []
    for inv in (0, 1):
        f = mask ^ (FULL if inv else 0)
        if f.bit_count() > 10:
            continue
        a = f
        while a:
            a = (a - 1) & f
            if a not in DEP or not a:
                continue
            b = f ^ a
            if b in DEP and a < b:
                choices.append((a, b, inv))
    return choices


def bank(g, low, masks, cap, seed):
    """Prefer covers using existing nodes up to the specified reuse depth."""
    import random

    rng = random.Random(seed)
    made = {0: 0, FULL: 1}
    for x, m in zip(low, (0xAAAA, 0xCCCC, 0xF0F0, 0xFF00)):
        made[m] = x
        made[FULL ^ m] = x ^ 1

    def score(pair):
        a, b, _ = pair
        return (
            sum(DEP.get(x, 4) if x not in made else 0 for x in (a, b)),
            max(DEP.get(x, 4) for x in (a, b)),
        )

    def cover(m):
        if cap < 4 or DEP.get(m, 4) < 3:
            return None
        best = None
        for inv in (0, 1):
            f = m ^ (FULL if inv else 0)
            if f.bit_count() > 12:
                continue
            parts = [
                (a, v) for a, v in made.items() if not (a & ~f) and g.depth(v) < cap
            ]
            for i, (a, x) in enumerate(parts):
                for b, y in parts[:i]:
                    if a | b == f:
                        key = (max(g.depth(x), g.depth(y)), x, y, inv)
                        if best is None or key < best:
                            best = key
        if best is not None:
            _d, x, y, inv = best
            return g.OR(x, y) ^ inv
        return None

    def emit(m):
        if m not in made:
            v = cover(m)
            opts = OPT.get(m) or pairs(m)
            if v is not None:
                pass
            elif not opts:
                a = m & 255
                b = m ^ a
                v = g.OR(emit(a), emit(b))
            else:
                a, b, inv = min(opts, key=score)
                v = g.OR(emit(a), emit(b)) ^ inv
            made[m] = v
            made[FULL ^ m] = v ^ 1
        return made[m]

    order = sorted(masks)
    rng.shuffle(order)
    order.sort(key=lambda x: DEP.get(x, 4))
    for m in order:
        emit(m)
    return made


def front(g, bench, f):
    m, e, s = g.inputs[:10], g.inputs[10:15], g.inputs[-1]
    if bench != "ex234":
        return specials(g, bench, f, m, e, s)
    nz = g.OR_n(m)
    nan = g.AND(nz, g.AND_n(e))
    # Exponent bits [4:1] are 22 - e - (fraction >= 425) in the normal range.
    t = g.OR_t(
        [
            m[9],
            g.AND_t([m[8], m[7], m[6]]),
            g.AND_t([m[8], m[7], m[5], m[4]]),
            g.AND_t([m[8], m[7], m[5], m[3], g.OR_n(m[:3])]),
        ]
    )
    low = g.OR_t([e[3], e[4], g.AND_n(e[:3])]) ^ 1
    high = g.AND(e[4], g.OR(e[3], g.AND(e[2], e[1])))
    end = g.AND(e[4], g.OR(e[3], g.AND_n(e[:3])))
    norm = g.OR(low, high) ^ 1
    sat = g.OR(nan, low)
    tail = [g.OR_t([sat, g.AND(end ^ 1, nz ^ 1), g.AND(t, norm)])]
    carry = t ^ 1
    for j in range(4):
        v = g.XOR(e[j], carry) ^ (j in (0, 3))
        tail.append(g.OR(sat, g.AND(norm, v)))
        carry = g.OR_t([g.AND(e[0] ^ 1, t ^ 1)] + [x ^ 1 for x in e[1 : j + 1]])
    return norm, nan, tail + [0]


def select(g, addr, ids, split):
    # Merge adjacent one-hot rows whenever a cube fits their shared function.
    terms = {(i, 0) for i in ids}
    for k in range(len(addr)):
        d = 1 << k
        terms = {
            (i, mask | d) if (i ^ d, mask) in terms else (i, mask)
            for i, mask in terms
            if not i & d or (i ^ d, mask) not in terms
        }

    def cube(i, mask):
        xs = [v ^ 1 ^ ((i >> k) & 1) for k, v in enumerate(addr) if not (mask >> k) & 1]
        if split and len(xs) == 6:
            return g.AND(g.AND_n(xs[:3]), g.AND_n(xs[3:]))
        return g.AND_n(xs)

    return g.OR_t([cube(i, mask) for i, mask in sorted(terms)])


def build(bench, seed=0, cap=4, split=True):
    f = importlib.import_module(bench).f
    g = G(16)
    norm, nan, tail = front(g, bench, f)
    root = bench in ("ex233", "ex235")
    vals = [f(15 * 1024 + i) for i in range(2048 if root else 1024)]
    addr = g.inputs[4:10] + ([g.inputs[10] ^ 1] if root else [])
    cols = []
    for bit in range(10):
        rows = defaultdict(list)
        for i in range(1 << len(addr)):
            mask = sum(
                (v >> bit & 1) << k for k, v in enumerate(vals[16 * i : 16 * i + 16])
            )
            rows[mask].append(i)
        cols.append(rows)
    table = bank(g, g.inputs[:4], set().union(*cols), cap, seed)
    outputs = []
    for j, rows in enumerate(cols):
        inv = int(len(rows.get(FULL, [])) > len(rows.get(0, [])))
        terms = [
            g.AND(select(g, addr, h, split), table[m] ^ inv) for m, h in rows.items()
        ]
        y = g.AND(norm, g.OR_t(terms) ^ inv)
        outputs.append(y if j != 9 else g.OR(y, nan))
    return g, outputs + tail


def variant(b, seed, cap, mode):
    import subprocess

    tag = f"{mode}{cap}s{seed}"
    base = Path(f"{b}_{tag}.aig").absolute()
    out = base.with_suffix(".abc.aig")
    g, outputs = build(b, seed, cap, mode != "c")
    area, depth = g.write(base, outputs)
    command = (
        f"read {base.name}; balance; rewrite; refactor; rewrite -z; balance; "
        "resub -K 8; resub -K 10 -N 2; balance; rewrite -z; resub -K 12 -N 2; "
        "balance; rewrite; "
    )
    if mode != "c":
        command += (
            "resub -K 16 -N 2; resub -K 10 -N 3 -z; balance; rewrite -z; rewrite; "
        )
    if mode == "d":
        command += "dc2 -l; "
    command += f"write_aiger {out.name}"
    subprocess.run(["abc", "-c", command], check=True, stdout=subprocess.DEVNULL)
    print(b, tag, depth, area, flush=True)
    return f"{b}\tShallowFp/{tag}+abc\t{out}\n"


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor

    with open("alternatives.tsv", "w") as manifest, ThreadPoolExecutor(2) as pool:
        manifest.write("bench\tknob\tfile\n")
        jobs = []
        for b in ("ex231", "ex234", "ex233", "ex235"):
            variants = [
                (1 if b == "ex233" else 2, 4, "c"),
                (3, 5, "c"),
                (2, 4, "b") if b == "ex234" else (1, 4, "d"),
                (3, 6, "d"),
                (6 if b == "ex231" else 5, 6, "d"),
                (0, 7, "d"),
            ]
            jobs.extend(pool.submit(variant, b, *v) for v in variants)
        manifest.writelines(job.result() for job in jobs)
