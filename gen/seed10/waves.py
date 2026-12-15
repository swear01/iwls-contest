#!/usr/bin/env python3
"""Fast sine/tangent with sliding product windows and parallel leading-run detection."""

import argparse
import heapq
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]

from fpexp2_aig import Circuit
from fptrig_fit import CONFIG
from fptrig_proto import PREC, TWO_OVER_PI
from intarith import BitHeap, add2
from seed6.trig import safe_rom
from seed9.trigon import fit, reduce_angle


def decode(g, bits):
    return [
        g.AND_n(b ^ 1 ^ ((i >> j) & 1) for j, b in enumerate(bits))
        for i in range(1 << len(bits))
    ]


def balance(g, terms):
    queue = [(g.depth(b), b) for b in terms if b]
    heapq.heapify(queue)
    while len(queue) > 1:
        x = g.OR(heapq.heappop(queue)[1], heapq.heappop(queue)[1])
        heapq.heappush(queue, (g.depth(x), x))
    return queue[0][1] if queue else 0


def rom(g, inputs, words, width, low=3, flat=False):
    """Decode high bits once and share all repeated low cofactors."""
    cuts = decode(g, inputs[:low])
    stride = len(cuts)
    high = decode(g, inputs[low:])
    full = (1 << stride) - 1
    pool = {0: 0, full: 1}
    out = []
    for j in range(width):
        buckets = {}
        for i, sel in enumerate(high):
            group = words[i * stride : (i + 1) * stride]
            v = sum(((x >> j) & 1) << k for k, x in enumerate(group))
            if v:
                buckets.setdefault(v, []).append(sel)
        terms = []
        for v, sels in buckets.items():
            if v not in pool:
                neg = int(v.bit_count() > stride // 2)
                pool[v] = (
                    g.OR_n(t for k, t in enumerate(cuts) if ((v >> k) & 1) ^ neg) ^ neg
                )
                pool[v ^ full] = pool[v] ^ 1
            terms.append(g.AND(pool[v], g.OR_n(sels)))
        out.append(balance(g, terms) if flat else g.OR_n(terms))
    return out


def product(c, m, emin, gc, nb, block, low, flat, split):
    g = c.g
    bias = (1 << (14 - m)) - 1
    span = (1 << block) - 1
    exp = g.inputs[m:15]

    def model(e, v):
        return (TWO_OVER_PI * v) >> (PREC + bias + m - e - gc)

    # The low exponent selects a window after the product. Each word is
    # computed with the largest exponent of the bank, sharing all mantissas.
    def partial(pos, n, hidden):
        off = 1 << m if hidden else 0
        entries = [
            model(e + span, (v << pos) + off) if e + span >= emin else 0
            for e in range(0, 1 << len(exp), span + 1)
            for v in range(1 << n)
        ]
        addr = g.inputs[pos : pos + n] + exp[block:]
        return rom(g, addr, entries, nb + span, min(low, len(addr)), flat)

    if split:
        first = partial(0, split, False)
        second = partial(split, m - split, True)
        bits, _ = add2(c.ar, first, second, 0, "arrc0")
    else:
        bits = partial(0, m, True)
    sh = [a ^ 1 for a in exp[:block]]
    if flat:
        shifts = decode(g, sh)
        bits = [
            balance(g, [g.AND(b, bits[j + i]) for i, b in enumerate(shifts)])
            for j in range(nb)
        ]
        return bits, model
    # Select groups of four shifts per stage, largest group first.
    for i in reversed(range(0, len(sh), 2)):
        mux = decode(g, sh[i : i + 2])
        bits = [
            g.OR_n(g.AND(sel, bits[j + (k << i)]) for k, sel in enumerate(mux))
            for j in range(nb + (1 << i) - 1)
        ]
    return bits, model


def normal(g, prod, gc, index, tail, cap, limit):
    # A run of equal bits includes the half-quadrant bit itself. The
    # first transition defines the normalized binary point.
    top = list(reversed(prod[:gc]))
    hot = []
    for k in range(limit):
        a = top[: k + 1] + [top[k + 1] ^ 1]
        hot.append(g.OR(g.AND_n(a), g.AND_n(t ^ 1 for t in a)))
    hot.append(
        g.OR(g.AND_n(top[: limit + 1]), g.AND_n(t ^ 1 for t in top[: limit + 1]))
    )
    code = [
        g.OR_n(s for k, s in enumerate(hot) if (min(k, cap) >> j) & 1) for j in range(3)
    ]
    rev = g.XOR(prod[gc], top[0])
    # In the residual the reflection bit cancels the direction bit.
    norm = []
    for i in range(index + tail):
        sign = top[0] if i < index else prod[gc]
        bits = [
            g.XOR(top[i + k + 2], sign) if i + k + 2 < gc else (0 if i < index else rev)
            for k in range(limit + 1)
        ]
        norm.append(g.OR_n(g.AND(s, b) for s, b in zip(hot, bits)))
    return norm[:index][::-1] + code + [rev], norm[index:][::-1], hot, rev


def thresholds(
    c, ref, m, emin, gc, model, index, tail, cap, steps, addr, lo, mark, direct
):
    """One coefficient row encodes a base and the sorted transition positions.
    Evaluate every comparison alongside the precomputed incremented results.
    """
    g = c.g
    rows = [[] for _ in range(1 << len(addr))]
    for v in range(emin << m, 32768 - (1 << m)):
        p = model(v >> m, (1 << m) + (v % (1 << m)))
        f = p >> (gc - 1) & 1
        rev = f ^ (p >> gc & 1)
        mag = (p ^ -f) % (1 << (gc - 1))
        if direct:
            t = mag >> (gc - 1 - index - tail)
            a = (rev << index) | (t >> tail)
        else:
            k = gc - 1 - mag.bit_length()
            if k > cap:
                continue
            t = (mag << k) >> (gc - 2 - index - tail)
            a = ((rev * 8 + k) << index) | ((t >> tail) % (1 << index))
        rows[a].append(((t ^ -rev) % (1 << tail), ref(v) & 32767))
    words = []
    for i, row in enumerate(rows):
        if not row:
            words.append(words[i - (1 << index)] if i >= 1 << index else 0)
            continue
        base = min(y for x, y in row)
        word = base
        for n in range(steps):
            last = max(x for x, y in row if y <= base + n)
            first = min((x for x, y in row if y > base + n), default=(1 << tail))
            # x>tau triggers a step. Choose a threshold ending in ones.
            tau = (1 << tail) - 1
            if first < 1 << tail:
                shift = max(0, (first ^ last).bit_length() - 1)
                tau = max(last, ((first >> shift) << shift) - 1)
            word |= tau << (15 + n * tail)
        words.append(word)
    bits = rom(g, addr, words, 15 + tail * steps, flat=True)
    mark(bits)
    base = bits[:15]
    compare = [1]
    for i in range(steps):
        tau = bits[15 + i * tail : 15 + (i + 1) * tail]
        compare.append(c.cmp_gt(lo, tau))
    compare.append(0)
    values = [base]
    for delta in range(1, steps + 1):
        values.append(
            add2(c.ar, base, [(delta >> j) & 1 for j in range(15)], 0, "arrc0")[0]
        )
    sel = [g.AND(compare[i], compare[i + 1] ^ 1) for i in range(steps + 1)]
    return [
        balance(g, [g.AND(s, w[j]) for s, w in zip(sel, values)]) for j in range(15)
    ]


def build(
    bench,
    index,
    gc,
    prec,
    tail,
    cap,
    block,
    low,
    limit,
    drop,
    fast,
    flat,
    split,
    steps,
    direct,
    packed,
):
    ref, m, tan = CONFIG[bench]
    c = Circuit()
    c.ar.fa_mode = "depth"
    g = c.g
    x = g.inputs
    exp = x[m:15]
    stages = []

    def mark(bits):
        stages.append((len(g.nodes), max(map(g.depth, bits))))

    emin = min(v >> m for v in range(1 << m, 32768) if ref(v) != v)
    nb = gc + 1 + int(not tan)
    if packed:
        p, model = reduce_angle(
            c, m, (1 << (14 - m)) - 1, emin, nb, gc, block, "arrc0", True
        )
    else:
        p, model = product(c, m, emin, gc, nb, block, low, flat, split)
    mark(p)
    if direct:
        rev = g.XOR(p[gc], p[gc - 1])
        addr = [g.XOR(b, p[gc - 1]) for b in p[gc - 1 - index : gc - 1]] + [rev]
        lo = [g.XOR(b, p[gc]) for b in p[gc - 1 - index - tail : gc - 1 - index]]
    else:
        addr, lo, hot, rev = normal(g, p, gc, index, tail, cap, limit)
    mark(addr + lo)
    if steps:
        val = thresholds(
            c, ref, m, emin, gc, model, index, tail, cap, steps, addr, lo, mark, direct
        )
        val.append(g.XOR(x[15], p[-1]))
        fixes = {}
    else:
        table, fixes = fit(
            ref, m, tan, emin, model, gc, index, tail, prec, cap, drop, True
        )
        sw = max(s for _, s in table).bit_length()
        words = [(b << sw) | s for b, s in table]
        coeff = (
            rom(g, addr, words, sw + 15 + prec, flat=flat)
            if fast or flat
            else safe_rom(g, addr, words, sw + 15 + prec)
        )
        mark(coeff)
        shift = index + tail - m
        h = BitHeap(c.ar, 15 + prec + shift)
        for i, a in enumerate(lo):
            for j, b in enumerate(coeff[:sw]):
                if i + j >= drop:
                    h.add(g.AND(a, b), i + j)
        for j, b in enumerate(coeff[sw:]):
            h.add(b, j + shift)
        for j in range(len(exp)):
            up = g.OR_n(
                hot[k]
                for k in range(cap + 1, limit + 1)
                if tan and ((k - cap) >> j) & 1
            )
            down = g.OR_n(
                hot[k] for k in range(cap + 1, limit + 1) if ((cap - k) >> j) & 1
            )
            h.add(g.MUX(rev, up, down), m + j + prec + shift)
        h.compress("tdm")
        val = h.finish("arrc0")[prec + shift :] + [g.XOR(x[15], p[-1])]
    mark(val)
    if limit < 15 or split or steps:
        # Recompute masks for clipped leading runs and share the decoder
        # with the residuals from interpolation.
        cols = g.simulate(val)
        for v in range(emin << m, 32768 - (1 << m)):
            y = sum(((a >> v) & 1) << j for j, a in enumerate(cols))
            diff = ref(v) ^ y
            if diff:
                fixes[v] = diff
            else:
                fixes.pop(v, None)
    special = g.AND_n(exp)
    active = g.AND(special ^ 1, c.ge_const(exp, emin))
    keep = g.AND(g.OR_n(exp), g.OR(special, active) ^ 1)
    nan = (1 << 15) - (1 << (m - 1))
    masks = [
        (g.AND_n(a ^ 1 ^ ((v >> j) & 1) for j, a in enumerate(x[:15])), d)
        for v, d in fixes.items()
    ]
    out = []
    for j, b in enumerate(val):
        err = g.OR_n(hit for hit, d in masks if (d >> j) & 1)
        bypass = g.AND(x[j], keep if j < 15 else g.OR(special, active) ^ 1)
        base = g.OR(bypass, special if (nan >> j) & 1 else 0)
        out.append(
            g.OR(g.AND(b, g.AND(active, err ^ 1)), g.OR(g.AND(b ^ 1, err), base))
        )
    mark(out)
    print(
        bench, "product/normal/coeff/mac/corrections", stages, "exceptions", len(fixes)
    )
    return g, out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=CONFIG)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--packed",
        action="store_true",
        help="combine the arithmetic reducer with the shared cofactor table",
    )
    parser.add_argument(
        "--direct",
        action="store_true",
        help="lookup thresholds without leading-run normalization",
    )
    parser.add_argument(
        "--flat",
        action="store_true",
        help="use a one-hot exponent window instead of multiple stages",
    )
    parser.add_argument(
        "--split",
        type=int,
        default=0,
        help="split mantissa lookup after this many low bits",
    )
    parser.add_argument("--steps", type=int, default=0, choices=range(6))
    parser.add_argument(
        "--fast",
        action="store_true",
        help="use cofactor tables even for grouped exponent shifts",
    )
    parser.add_argument("--limit", type=int, default=15, choices=range(3, 16))
    parser.add_argument("--low", type=int, default=3, choices=(3, 4))
    parser.add_argument("--cap", type=int, default=5, choices=range(3, 8))
    defaults = {
        "ex206": (4, 20, 7, 11, 4, 5),
        "ex207": (5, 20, 6, 9, 4, 4),
        "ex226": (6, 23, 6, 10, 5, 3),
        "ex227": (6, 23, 6, 10, 5, 3),
    }
    keys = ["index", "gc", "prec", "tail", "block", "drop"]
    for k in keys:
        parser.add_argument("--" + k, type=int)
    a = parser.parse_args()
    for k, d in zip(keys, defaults[a.bench]):
        if getattr(a, k) is None:
            setattr(a, k, d)
    if a.index + a.tail + 2 > a.gc or a.index + a.tail < CONFIG[a.bench][1]:
        parser.error("invalid angular precision")
    if a.gc > 60 or (not a.direct and a.gc <= a.limit):
        parser.error("Invalid width for leading runs")
    if a.direct and not a.steps:
        parser.error("Direct addressing requires transition thresholds")
    m = CONFIG[a.bench][1]
    if not 0 <= a.split < m or not 1 <= a.block <= 15 - m:
        parser.error("Invalid product decomposition")
    if a.split and a.packed:
        parser.error("Use one product decomposition")
    if min(a.prec, a.tail, a.index) < 1 or a.drop < 0:
        parser.error("Invalid interpolation widths")
    path = a.out
    del a.out
    path.parent.mkdir(parents=True, exist_ok=True)
    g, out = build(**vars(a))
    print(g.write(path, out))
