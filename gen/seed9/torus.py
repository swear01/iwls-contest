#!/usr/bin/env python3
"""Cellular automata using redundant mixed-pair conditions across rounds.

For mixed bits (a,b), z detects 00, u detects 11, d detects disagreement
and t detects 10. Each cell updates those signals using its right neighbor.
The skip branch bypasses d on the low bit and preserves the odd boundary.

Usage: python3 gen/seed9/torus.py ex295 rails out.aig
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG

SIZES = {"ex295": 12, "ex296": 13, "ex298": 15}


def build(bench, arch):
    n = SIZES[bench]
    g = AIG(n)
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    x = g.inputs
    cells = range(n // 2)
    key = x[: 2 * len(cells) : 2]
    m = [X(x[j], A(x[(j + 1) % n], x[(j + 2) % n])) for j in range(n)]

    def rails(a, b):
        u, z = A(a, b), A(a ^ 1, b ^ 1)
        return z, u, O(z, u) ^ 1, A(a, b ^ 1), a

    prev_u0 = 0
    state = [rails(m[2 * i], m[2 * i + 1]) for i in cells]
    for step in range(n):
        # p and q are the low and high bits after the conditional swap.
        p, q, r, h = [], [], [], []
        for i, (z, u, d, t, a) in enumerate(state):
            j = (i + 1) % len(cells)
            a1 = state[j][4]
            if not j and n % 2:
                # The spare bit mixes with p0 AND q0, exactly u0.
                a1 = m[-1] if not step else prev_u0
            h.append(X(key[i], a1))
            r.append(A(d, h[i]))
            if arch in ("pivot", "pair", "bridge", "axis", "skip", "cross") and (
                j or not n % 2
            ):
                v, w = state[j][1], state[j][3]
                c = X(key[i], w)
                # h = c XOR v. If v=1, then w=0 and c is the key.
                if arch == "pivot":
                    p.append(M(v, M(key[i], u, z ^ 1), O(u, A(d, c))))
                elif arch == "pair":
                    p.append(O(u, O(A(v, A(key[i] ^ 1, z ^ 1)), A(v ^ 1, A(d, c)))))
                elif arch == "axis":
                    p.append(O(u, A(z ^ 1, X(c, v))))
                elif arch == "skip":
                    p.append(O(u, M(v, A(key[i] ^ 1, z ^ 1), A(c, z ^ 1))))
                elif arch == "cross":
                    p.append(A(z ^ 1, O(u, X(c, v))))
                else:
                    p.append(O(u, A(d, X(c, v))))
            else:
                p.append(O(u, r[i]))
            q.append(O(u, A(d, h[i] ^ 1)))
        prev_u0 = state[0][1]
        if step == n - 1:
            return g, [v for pair in zip(p, q) for v in pair] + [0] * (n % 2)
        nxt = []
        for i, (z, u, d, t, a) in enumerate(state):
            j = (i + 1) % len(cells)
            if not j and n % 2:
                # The spare zero makes both mix products vanish here.
                # A swap preserves z,u,d. Only the 10 rail changes.
                if arch in ("axis", "skip", "cross"):
                    nxt.append((z, u, d, r[i], p[i]))
                else:
                    nxt.append(rails(p[i], q[i]))
                continue
            _, v, _, w, _ = state[j]
            # For d=1 the next high bit is NOT(key XOR w), since
            # a1 XOR (a1 AND b1) is the right pair's 10 rail w.
            k = X(key[i], w)
            nt = A(d, k)
            nz = O(A(z, v ^ 1), A(u, v))
            nu = O(A(u, p[j] ^ 1), A(A(d, k ^ 1), p[j]))
            if arch in ("skip", "cross"):
                nu = M(p[j], A(u ^ 1, O(z, k) ^ 1), u)
            nd = O(nz, nu) ^ 1
            na = O(nt, nu)
            if arch == "early":
                nd = O(O(A(z, v), nt), O(A(u, r[j]), A(d, p[j] ^ 1)))
                na = M(p[j], d, p[i])
            nxt.append((nz, nu, nd, nt, na))
        state = nxt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=SIZES)
    parser.add_argument(
        "arch",
        choices=["rails", "early", "pivot", "pair", "bridge", "axis", "skip", "cross"],
    )
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    g, outputs = build(args.bench, args.arch)
    print(args.bench, args.arch, *g.write(args.out, outputs))
