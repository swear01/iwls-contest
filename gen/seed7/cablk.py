#!/usr/bin/env python3
"""Cross-round cellular automaton blocks for ex295, ex297 and ex299.

Each output pair uses a 4K+1 bit window. Synthesize one block with ABC
and instantiate it by rotation. The last stage may use fewer rounds.
win and mdom build truth tables. swin and smdom build majority networks.
The mdom variants carry the mixed state m[j] = s[j] ^ (s[j+1] & s[j+2])
between blocks, with a leading mix and a final pair update.

    python3 gen/seed7/cablk.py ex297 smdom 3 out/ex297.aig out/blk
"""

import argparse
import importlib
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from aiglib import AIG, reference_columns
from fpunary_abc import embed, read_aiger, write_truth

CA_N = {"ex295": 12, "ex297": 14, "ex299": 16}


def mix(s, n):
    return [s[j] ^ (s[(j + 1) % n] & s[(j + 2) % n]) for j in range(n)]


def rnd_from_m(m, key, n):
    t = [0] * n
    for i in range(n // 2):
        a, b = m[2 * i], m[2 * i + 1]
        h = key[i] ^ m[(2 * i + 2) % n]
        if a != b and a != h:
            a, b = 1 - a, 1 - b
        t[2 * i], t[2 * i + 1] = a, b
    return t


def rnd(s, key, n):
    return rnd_from_m(mix(s, n), key, n)


def window(kind, K):
    # In the mixed domain, the first pair update precedes the first mix
    # and reads one extra key beyond the ordinary state-domain window.
    return 4 * K + 1, 2 * K - int(kind in ("win", "swin"))


def block_tt(kind, K, n):
    W, NK = window(kind, K)
    cols = [0, 0]
    for x in range(1 << (W + NK)):
        state = [(x >> j) & 1 for j in range(W)] + [0] * (n - W)
        keys = [(x >> (W + j)) & 1 for j in range(NK)] + [0] * (n // 2 - NK)
        for _ in range(K):
            if kind == "win":
                state = rnd(state, keys, n)
            else:
                state = mix(rnd_from_m(state, keys, n), n)
        for j in range(2):
            cols[j] |= state[j] << x
    return cols


def struct_block(kind, K, path):
    """Majority-form rounds on a shrinking linear window."""
    W, NK = window(kind, K)
    g = AIG(W + NK)
    xs = list(g.inputs)
    st = xs[:W]
    keys = xs[W:]

    def mixw(s):
        return [g.XOR(s[j], g.AND(s[j + 1], s[j + 2])) for j in range(len(s) - 2)]

    def Rw(m):
        t = []
        for i in range((len(m) - 1) // 2):
            a, b = m[2 * i], m[2 * i + 1]
            h = g.XOR(keys[i], m[2 * i + 2])
            ab, oab = g.AND(a, b), g.OR(a, b)
            t += [g.OR(ab, g.AND(h, oab)), g.OR(ab, g.AND(h ^ 1, oab))]
        return t

    if kind == "swin":
        for _ in range(K):
            st = Rw(mixw(st))
    else:  # smdom: m -> (R, M)^K
        for _ in range(K):
            st = mixw(Rw(st))
    g.write(str(path), st[:2])


SCRIPTS = {
    "d": "collapse; sop; strash; dch -f; balance; dc2; balance; &get -n; &synch2; &dch; &if -K 6 -C 16; &mfs; &st; &b -d; &put; dch -f; if -K 6; mfs2; strash; balance",
}
DEPTH = [
    "&get -n; &synch2; &if -g; &b -d; &put",
    "&get -n; &dch; &if -g; &put; balance",
    "&get -n; &if -g; &if -g; &b -d; &put",
    "dch -f; &get -n; &if -K 6 -C 16; &st; &b -d; &put; balance",
    "balance; resyn2; dch -f; balance",
    "&get -n; &st; &b -d; &put",
]


def synth_block(kind, K, n, blkdir):
    W, NK = window(kind, K)
    tag = f"{kind}_K{K}"
    aig = blkdir / (tag + ".aig")
    if not aig.exists():
        with tempfile.TemporaryDirectory(dir=blkdir) as td:
            tmp = Path(td)
            if kind in ("swin", "smdom"):
                struct_block(kind, K, tmp / "src.aig")
                load = "read_aiger src.aig; strash"
                scripts = DEPTH + [a + "; " + b for a in DEPTH[:3] for b in DEPTH[:3]]
            else:
                write_truth(tmp / "src.tt", block_tt(kind, K, n), W + NK)
                load = "read_truth -xf src.tt"
                scripts = [
                    SCRIPTS["d"],
                    SCRIPTS["d"] + "; resyn2; balance",
                    "collapse; strash; balance; resyn2; dch; balance",
                ]
            best = None
            for i, script in enumerate(scripts):
                dest = tmp / f"{i}.aig"
                cmd = f"{load}; {script}; write_aiger {dest.name}"
                run = subprocess.run(
                    ["abc", "-q", cmd],
                    capture_output=True,
                    text=True,
                    cwd=tmp,
                    check=False,
                )
                # Some ABC builds lack optional commands such as resyn2.
                if run.returncode or not dest.is_file():
                    continue
                count, outs, ands = read_aiger(dest.read_bytes())
                if count != W + NK or len(outs) != 2:
                    raise ValueError("Unexpected block shape")
                levels = [0] * (count + 1)
                for _, b, c in ands:
                    levels.append(1 + max(levels[b >> 1], levels[c >> 1]))
                cost = (max(levels[o >> 1] for o in outs), len(ands))
                if best is None or cost < best[0]:
                    best = (cost, dest)
            if best is None:
                raise RuntimeError(f"ABC failed on {tag}: {run.stdout} {run.stderr}")
            best[1].replace(aig)
            print(tag, "block depth/and", best[0], file=sys.stderr)
    return W, NK, aig.read_bytes()


def gmix(g, s, n):
    return [g.XOR(s[j], g.AND(s[(j + 1) % n], s[(j + 2) % n])) for j in range(n)]


def gR(g, m, key, n):  # round from m (majority form)
    t = [0] * n
    for i in range(n // 2):
        a, b = m[2 * i], m[2 * i + 1]
        h = g.XOR(key[i], m[(2 * i + 2) % n])
        ab, oab = g.AND(a, b), g.OR(a, b)
        t[2 * i] = g.OR(ab, g.AND(h, oab))
        t[2 * i + 1] = g.OR(ab, g.AND(h ^ 1, oab))
    return t


def stage(g, blk, s, key, n):
    W, NK = blk[0], blk[1]
    P = n // 2
    out = [0] * n
    for i in range(P):
        st = [s[(2 * i + j) % n] for j in range(W)]
        kk = [key[(i + j) % P] for j in range(NK)]
        o = embed(g, blk[2], st + kk)
        out[2 * i], out[2 * i + 1] = o
    return out


def build(bench, arch, K, blkdir):
    n = CA_N[bench]
    g = AIG(n)
    x = list(g.inputs)
    key = [x[2 * i] for i in range(n // 2)]
    if arch in ("win", "swin"):
        s = x
        left = n
        while left:
            k = min(K, left)
            s = stage(g, synth_block(arch, k, n, blkdir), s, key, n)
            left -= k
        return g, s
    if arch in ("mdom", "smdom"):
        m = gmix(g, x, n)
        left = n - 1  # rounds remaining after final R
        while left:
            k = min(K, left)
            m = stage(g, synth_block(arch, k, n, blkdir), m, key, n)
            left -= k
        return g, gR(g, m, key, n)
    raise SystemExit("unknown arch")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bench", choices=sorted(CA_N))
    ap.add_argument("arch", choices=("win", "swin", "mdom", "smdom"))
    ap.add_argument("K", type=int, help="rounds per block")
    ap.add_argument("out", type=Path)
    ap.add_argument(
        "blkdir",
        type=Path,
        nargs="?",
        help="block cache (defaults to the output directory)",
    )
    a = ap.parse_args()
    n = CA_N[a.bench]
    if a.K < 1 or window(a.arch, a.K)[0] > n:
        ap.error("K must be positive with 4K+1 no larger than the ring")
    if a.arch in ("win", "mdom") and sum(window(a.arch, a.K)) > 16:
        ap.error("use a structural block for more than 16 truth-table inputs")
    blkdir = a.blkdir or a.out.parent
    blkdir.mkdir(parents=True, exist_ok=True)
    g, outs = build(a.bench, a.arch, a.K, blkdir)
    if g.simulate(outs) != reference_columns(importlib.import_module(a.bench).f, n, n):
        raise SystemExit("CA simulation failed")
    a.out.parent.mkdir(parents=True, exist_ok=True)
    print(a.bench, a.arch, a.K, *g.write(a.out, outs))
