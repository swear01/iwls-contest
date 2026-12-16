"""ex250 shared rounding thresholds and seven-bit sign correction.

python3 gen/seed13/dot.py out.aig --block 3 --lsb --abc 32
"""

import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import reference_columns
from ex250 import f
from seed12.dot import Dot


class Radix(Dot):
    def union(self, vs):
        """Reduce early-arriving literals first."""
        vs = [v for v in vs if v]
        while len(vs) > 1:
            vs.sort(key=self.depth)
            vs = [self.OR(vs[0], vs[1])] + vs[2:]
        return vs[0] if vs else 0

    def build_radix(
        self,
        block=0,
        pairs=False,
        fast=False,
        dual=False,
        rawsign=False,
        lsb=False,
        orient=False,
    ):
        p, sp = self.prod(0)
        q, sq = self.prod(4)
        sub = self.XOR(sp, sq)
        c = sub
        raw = []
        for i, (a, b) in enumerate(zip(p[:7], q[:7])):
            # At bit zero the complement and carry-in cancel in the sum.
            # For b=1 the carry is a. For b=0 it is the subtract control.
            if i == 0 and lsb:
                raw.append(self.XOR(a, b))
                c = self.MUX(b, a, sub)
                gen, prop = c, 0
                start = 0
                continue
            t = self.XOR(b, sub)
            g, r = self.AND(a, t), self.OR(a, t)
            propagate = self.AND(g ^ 1, r)
            raw.append(
                self.XOR(propagate, c)
                if not orient
                else self.AND(self.OR(propagate, c), self.AND(propagate, c) ^ 1)
            )
            if dual:
                r = propagate
            if block and i % block == 0:
                start = c
                gen, prop = g, r
            elif block:
                gen = self.OR(g, self.AND(r, gen))
                prop = self.AND(prop, r)
            c = self.OR(g, self.AND(r, c))
            if block and (i % block == block - 1 or i == 6):
                c = self.OR(gen, self.AND(prop, start))
        # 144+144 is the only overflow. Its low byte (32) already has
        # fraction bits 00x, but needs a different exponent and LSB.
        hi = self.AND(self.AND(p[7], q[7]), sub ^ 1)
        # Only 144 has bit 7 set. A high p rules out a negative
        # difference, and a high q beats every p with a clear bit 7.
        if rawsign:
            inv = self.AND(sub, self.MAJ(p[7], self.XOR(q[7], sub), c) ^ 1)
        else:
            inv = self.AND(self.AND(sub, p[7] ^ 1), self.OR(q[7], c ^ 1))
        v = []
        nz = 0
        for t in raw:
            v.append(self.XOR(t, self.AND(nz, inv)))
            nz = self.OR(nz, t)
        # Negating a negative difference flips bits above its first one.
        high = self.XOR(p[7], q[7])
        v.append(self.XOR(self.XOR(high, self.XOR(c, sub)), self.AND(inv, nz)))
        nz = self.OR(nz, v[7])
        ge = [0] * 9
        for i in reversed(range(8)):
            ge[i] = self.union(v[i:]) if fast else self.OR(ge[i + 1], v[i])
        sign = self.OR(self.AND(sp, sq), self.AND(nz, self.XOR(sp, inv)))
        if pairs:
            # Group under the leading nonzero radix-four digit. The
            # selected window has a single remaining binary shift.
            sel = [self.AND(ge[i], ge[i + 2] ^ 1) for i in range(0, 8, 2)]
            odd, u, w, x, y, z = [
                self.union(
                    self.AND(s, v[2 * i + 1 - k])
                    for i, s in enumerate(sel)
                    if 2 * i + 1 >= k
                )
                for k in range(6)
            ]
            top, mid, low, guard = [
                self.MUX(odd, m, n) for m, n in [(u, w), (w, x), (x, y), (y, z)]
            ]
            sticky = self.union(
                [self.AND(odd, z), self.AND(ge[6], self.OR(v[0], v[1]))]
            )
        else:
            lead = [self.AND(t, ge[i + 1] ^ 1) for i, t in enumerate(v)]
            top, mid, low, guard = [
                self.union(self.AND(lead[i], v[i - k]) for i in range(k, 8))
                for k in range(1, 5)
            ]
            sticky = self.union(self.AND(v[i], ge[i + 5]) for i in range(3))
        c = self.AND(guard, low)
        lsb = self.MUX(guard, self.AND(low ^ 1, sticky), low)
        frac = [self.OR(hi, lsb), self.XOR(mid, c), self.XOR(top, self.AND(mid, c))]
        # Rounded exponent boundaries 31, 62 and 124 share bits 2..4.
        core = self.AND_n(v[2:5])
        a, b, h = [
            self.OR(ge[k], self.AND(core, self.AND_n(v[k - 5 : 2] + v[5:k])))
            for k in (5, 6, 7)
        ]
        h = self.OR(h, hi)
        e0 = self.union(
            [
                self.AND(v[0], ge[1] ^ 1),
                self.AND(v[2], ge[3] ^ 1),
                self.AND(ge[4], a ^ 1),
                self.AND(b, h ^ 1),
                hi,
            ]
        )
        e1 = self.OR(self.AND(ge[1], ge[3] ^ 1), self.AND(a, h ^ 1))
        e2 = self.OR(self.AND(ge[0], ge[3] ^ 1), h)
        return frac + [e0, e1, e2, ge[3], sign]


def optimize(g, y, out, target):
    # Serializing between passes preserves ABC's traversal order.
    rewrite = "rewrite -z; refactor -z; balance; rewrite; balance"
    resub = "rewrite -z; balance; refactor -z; balance; rewrite"
    refine = f"resub -K 12 -N 3; {resub}; resub -K 8 -F 2 -N 2; {resub}"
    steps = [
        "balance; rewrite; balance; rewrite -z; balance",
        f"{rewrite}; rewrite -z; balance; resub -K 8; balance; rewrite; refactor; balance; rewrite -z; balance; dch -f; if -K 4 -g -D 32; balance; rewrite; balance; {rewrite}; resub -K 10; balance",
    ]
    if target != 32:
        steps.append(
            f"{refine}; dch -f; if -K 4 -g -D {target}; balance; rewrite; balance; {rewrite}; resub -K 12 -N 3; balance; {resub}; balance; resub -K 8 -N 2; balance"
        )
    else:
        steps.extend([refine, refine])
    with TemporaryDirectory(dir=".") as tmp:
        path = Path(tmp) / "0.aig"
        g.write(path, y)
        for i, step in enumerate(steps, 1):
            dest = Path(tmp) / f"{i}.aig"
            subprocess.run(
                ["abc", "-q", f"read {path}; {step}; print_stats; write_aiger {dest}"],
                check=True,
            )
            path = dest
        Path(out).write_bytes(path.read_bytes())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out")
    p.add_argument("--block", type=int, choices=range(9), default=0)
    for flag in ["pairs", "fast", "dual", "rawsign", "lsb", "orient"]:
        p.add_argument("--" + flag, action="store_true")
    p.add_argument(
        "--abc",
        type=int,
        choices=(29, 30, 31, 32),
        help="ABC mapping target, actual depth may differ",
    )
    args = vars(p.parse_args())
    out = args.pop("out")
    target = args.pop("abc")
    g = Radix(16)
    y = g.build_radix(**args)
    if g.simulate(y) != reference_columns(f, 16, 8):
        raise ValueError("simulation mismatch")
    if target:
        optimize(g, y, out, target)
    else:
        print(g.write(out, y))
