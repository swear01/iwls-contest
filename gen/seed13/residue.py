"""Share square residues across rows, with optional disjoint event grouping."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from math import isqrt

from aiglib import AIG, reference_columns


def build(n, k, gray=False, pack=True):
    g = AIG(n)
    lo = g.inputs[:k]
    hi = g.inputs[k:]
    m = n // 2

    def mins(bs):
        if not bs:
            return [1]
        if len(bs) == 1:
            return [bs[0] ^ 1, bs[0]]
        cut = len(bs) // 2
        left, right = mins(bs[:cut]), mins(bs[cut:])
        return [g.AND(l, h) for h in right for l in left]

    M = mins(hi)

    def enc(v):
        return v ^ (v >> 1) if gray else v

    base = []
    for b in range(m):
        hs = [M[h] for h in range(len(M)) if (enc(isqrt(h << k)) >> b) & 1]
        base.append(g.OR_n(hs) if hs else 0)

    ev = [{} for _ in range(m)]
    for t in range(1, 1 << m):
        sq = t * t
        u = sq & ((1 << k) - 1)
        if u:
            h = sq >> k
            d = enc(t) ^ enc(t - 1)
            for b in range(m):
                if (d >> b) & 1:
                    ev[b].setdefault(u, []).append(M[h])

    cache = {}

    def ge(u, bits=lo):
        if u <= 0:
            return 1
        if not bits or u >= (1 << len(bits)):
            return 0
        key = (u, len(bits))
        if key in cache:
            return cache[key]
        hb = bits[-1]
        half = 1 << (len(bits) - 1)
        if u <= half:
            v = g.OR(hb, ge(u, bits[:-1]))
        else:
            v = g.AND(hb, ge(u - half, bits[:-1]))
        cache[key] = v
        return v

    def xor_all(ls):
        if not ls:
            return 0
        while len(ls) > 1:
            ls = [
                g.XOR(ls[i], ls[i + 1]) if i + 1 < len(ls) else ls[i]
                for i in range(0, len(ls), 2)
            ]
        return ls[0]

    outs = []
    for b in range(m):
        # Two transitions cannot fire together if their high rows are disjoint.
        # In each such group an OR has the same value as a parity tree.
        groups = []
        for u, hs in sorted(ev[b].items(), key=lambda pair: -len(pair[1])):
            event = g.AND(g.OR_n(hs), ge(u))
            for rows, events in groups:
                if pack and rows.isdisjoint(hs):
                    rows.update(hs)
                    events.append(event)
                    break
            else:
                groups.append((set(hs), [event]))
        es = [g.OR_n(events) for _, events in groups]
        e = xor_all(es)
        outs.append(g.XOR(base[b], e) if e else base[b])

    if gray:
        res = [0] * m
        s = 0
        for b in range(m - 1, -1, -1):
            s = g.XOR(s, outs[b]) if s else outs[b]
            res[b] = s
        outs = res

    return g, outs


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("n", type=int, choices=[8, 10, 12, 14, 16])
    p.add_argument("k", type=int)
    p.add_argument("output", type=Path)
    p.add_argument("--gray", action="store_true")
    p.add_argument("--plain", action="store_true")
    a = p.parse_args()
    if not 1 <= a.k < a.n:
        p.error("k must split the input into two nonempty fields")
    g, y = build(a.n, a.k, a.gray, not a.plain)
    if g.simulate(y) != reference_columns(isqrt, a.n, a.n // 2):
        raise ValueError("simulation failed")
    print(g.write(a.output, y))
