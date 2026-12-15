#!/usr/bin/env python3
"""Integer square root via modular comparisons against triangular numbers.

For p = floor(sqrt(X//4)), the next bit is the sign test X >= 8*T(p)+1.
The difference fits a signed (k+2)-bit word for a k-bit result. Use only
the bottom k+2 input bits and k-1 bits of T(p) = p*(p+1)//2.
"""

import argparse
import heapq
import sys
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG


def threshold(g, x, c):
    bit = 1
    for j, y in enumerate(x):
        bit = (g.AND if c >> j & 1 else g.OR)(bit, y)
    return bit


def flash(g, x):
    m = len(x) // 2
    n = 1 << m
    ge = [threshold(g, x, i * i) for i in range(n)] + [0]
    return [
        g.OR_n([g.AND(ge[i], ge[i + (1 << j)] ^ 1) for i in range(1 << j, n, 2 << j)])
        for j in range(m)
    ]


def select(g, q, items):
    def mux(q, data):
        if not q:
            return data[0]
        half = len(data) // 2
        if data[:half] == data[half:]:
            return mux(q[:-1], data[:half])
        if all((a ^ b) == 1 for a, b in zip(data[:half], data[half:])):
            return g.XOR(q[-1], mux(q[:-1], data[:half]))
        return g.MUX(q[-1], mux(q[:-1], data[half:]), mux(q[:-1], data[:half]))

    return mux(q, items)


def triangle(g, p):
    r = []
    for j in range(len(p)):
        n = min(j + 2, len(p))
        vals = [((i * (i + 1) // 2) >> j) & 1 for i in range(1 << n)]
        if j == 2 and len(p) >= 3:
            y = g.MAJ(*p[:3])
            if n == 4:
                y = g.XOR(y, p[3])
        else:
            y = select(g, p[:n], vals)
        r.append(y)
    return r


def graytriangle(g, p):
    gray = [g.XOR(a, b) for a, b in zip(p, p[1:] + [0])]
    r = gray[:2]
    for j in range(2, len(p)):
        if j == 2:
            y = g.AND(gray[1], gray[0] ^ 1)
        elif j == 3:
            y = g.AND(gray[2], g.AND(gray[0], gray[1] ^ 1) ^ 1)
        else:
            vals = [0] * (1 << j)
            for i in range(1 << j):
                vals[i ^ (i >> 1)] = (i * (i + 1) // 2) >> j & 1
            y = select(g, gray[:j], vals)
        r.append(g.XOR(gray[j], y))
    return r


def grayflash(g, x, cut, mode):
    m = len(x) // 2
    out = []
    for j in reversed(range(m)):
        low = x[2 * j : cut]
        high = x[max(cut, 2 * j) :]
        w = 1 << len(low)
        banks = {}
        for h in range(1 << len(high)):
            start = h * w
            r = start + w
            a, b = isqrt(start), isqrt(r - 1)
            terms = []
            for i in range((a + 1) // 4 * 4 + 1, b + 1, 4):
                v = fastge(g, low, max(0, i * i - start), mode)
                u = fastge(g, low, (i + 2) ** 2 - start, mode)
                terms.append(g.AND(v, u ^ 1))
            t = combine(g, terms)
            if t:
                banks.setdefault(t, []).append(h)
        terms = []
        for y, active in banks.items():
            terms.append(g.AND(y, cube(g, high, active)))
        out.insert(0, g.XOR(combine(g, terms), out[0] if out else 0))
    return out


def sign(g, x, p, gray=False):
    tr = (graytriangle if gray else triangle)(g, p)
    carry = g.OR_n(x[:3])
    for j, y in enumerate(tr[:-1]):
        carry = g.MAJ(x[j + 3], y ^ 1, carry)
    return g.XOR(g.XOR(x[len(p) + 2], tr[-1]), carry)


def nonrest(g, x, first, mode, hybrid=False):
    # D = X - (2*P+1)^2.  Appending a digit d gives
    # D' = 4*D+d+3+8*(q ? ~P : P), q = [D >= 0].
    m = len(x) // 2
    v = x[2 * (m - first) :]
    q = short(g, v, mode) if hybrid else flash(g, v)
    # Only D[1:first+1] is needed, its sign is already known.
    lo = [v[0] ^ 1, g.XOR(v[1], v[0] ^ 1)]
    carry = g.OR_n(v[:2])
    if first >= 2:
        lo.append(g.XOR(v[2], carry ^ 1))
        carry = g.OR(carry, v[2])
        for i, b in enumerate((graytriangle if hybrid else triangle)(g, q[1:])[:-1]):
            a = v[3 + i]
            lo.append(g.XOR(g.XOR(a, b ^ 1), carry))
            carry = g.MAJ(a, b ^ 1, carry)
    for k in range(first + 1, m + 1):
        v = x[2 * (m - k) :]
        nxt = [v[0] ^ 1, g.XOR(v[1], v[0] ^ 1), g.XOR(v[2], g.OR_n(v[:2]) ^ 1)]
        carry = g.AND(g.OR_n(v[:2]), v[2] ^ 1)
        for i, a in enumerate(lo[1:]):
            b = g.XOR(q[0], q[i + 1]) if i + 1 < len(q) else q[0]
            if i == k - 2:
                q = [g.XOR(g.XOR(a, b), carry) ^ 1] + q
                break
            if k == m:
                carry = g.MAJ(a, b, carry)
            elif mode:
                ab = g.XOR(a, b)
                nxt.append(g.XOR(ab, carry))
                carry = g.MUX(ab, carry, a)
            else:
                ab = g.AND(a, b)
                t = g.AND(g.OR(a, b), ab ^ 1)
                u = g.AND(t, carry)
                nxt.append(g.AND(g.OR(t, carry), u ^ 1))
                carry = g.OR(ab, u)
        lo = nxt
    return q


def combine(g, terms):
    heap = [(g.depth(t), t) for t in terms if t]
    heapq.heapify(heap)
    while len(heap) > 1:
        a, b = heapq.heappop(heap)[1], heapq.heappop(heap)[1]
        c = g.OR(a, b)
        heapq.heappush(heap, (g.depth(c), c))
    return heap[0][1] if heap else 0


def fastge(g, x, t, mode):
    if t == 0:
        return 1
    if t >= 1 << len(x):
        return 0
    if len(x) <= 3 or mode == 0:
        return threshold(g, x, t)
    z = (t & -t).bit_length() - 1
    if z:
        return fastge(g, x[z:], t >> z, mode)
    j = (len(x) + 1) // 2
    y = x[j:]
    a, b = divmod(t, 1 << j)
    high = fastge(g, y, a + 1, mode)
    low = fastge(g, x[:j], b, mode)
    eq = g.AND_n(v ^ (1 - (a >> i & 1)) for i, v in enumerate(y))
    return g.OR(high, g.AND(eq, low))


def cube(g, x, rows):
    # Pair matching addresses and collapse cubes before factoring tails.
    live = {(r, (1 << len(x)) - 1) for r in rows}
    terms = []
    for j in reversed(range(len(x))):
        nxt = set()
        for r, m in live:
            if (r ^ (1 << j), m) in live:
                nxt.add((r & ~(1 << j), m ^ (1 << j)))
            else:
                nxt.add((r, m))
        live = nxt
    for r, m in sorted(live):
        terms.append(
            g.AND_n(v ^ (1 - (r >> j & 1)) for j, v in enumerate(x) if m >> j & 1)
        )
    return combine(g, terms)


def fasttri(g, x, p, mode):
    # Gray digits give the low two bits of T for free. For higher bits,
    # T_j = G_j XOR f_j(G_{j-1:0}).  Share the short f_j across stages.
    gray = [g.XOR(a, b) for a, b in zip(p, p[1:] + [0])]
    carry = g.OR_n(x[:3])
    for j, z in enumerate(gray):
        if j < 2:
            y = 0
        elif j == 2:
            a, b = gray[:2]
            y = g.AND(b, a ^ 1)
        elif j == 3:
            a, b, c = gray[:3]
            y = g.AND(c, g.AND(a, b ^ 1) ^ 1)
        elif j == 4:
            a, b, c, d = gray[:4]
            y = g.MUX(
                d, g.OR(g.AND(a, b), g.AND_n([a ^ 1, b ^ 1, c ^ 1])), g.AND(c, b ^ 1)
            )
        elif j == 5:
            a, b, c, d, e = gray[:5]
            u = g.AND(d, g.OR(b ^ 1, g.AND(a, c)))
            v = g.OR(g.AND(a ^ 1, g.OR(b ^ 1, c)), g.AND(g.AND(a, b), c ^ 1))
            y = g.MUX(e, g.MUX(d, g.MUX(c, a, b), v), u)
        else:
            vals = [0] * (1 << j)
            for i in range(1 << j):
                vals[i ^ (i >> 1)] = (i * (i + 1) // 2) >> j & 1
            y = select(g, gray[:j], vals)
        h = x[j + 3]
        if j == len(gray) - 1:
            return g.XOR(g.XOR(g.XOR(h, z), y), carry)
        t = g.XOR(y, z)
        if mode and g.depth(t) > g.depth(carry):
            carry = g.MUX(t, g.AND(h, carry), g.OR(h, carry))
        else:
            carry = g.MAJ(h, t ^ 1, carry)


def short(g, x, mode):
    # In the third step X[k+1] XOR q_m simplifies to a
    # two-literal product. Start from the Gray transition of the first pair.
    a, b, c, d = x[-1], x[-2], x[-3], x[-4]
    top = g.OR(a, b)
    gr = g.XOR(a, g.OR(b, g.OR(c, d)))
    q = [g.XOR(top, gr), top]
    for k in range(3, len(x) // 2 + 1):
        v = x[len(x) - 2 * k :]
        if k <= 4:
            t = graytriangle(g, q)
            low = g.OR_n(v[:3])
            for j, y in enumerate(t[:-1]):
                low = g.MAJ(v[j + 3], y ^ 1, low)
            flip = (
                g.AND(a, b ^ 1) if k == 3 else g.XOR(g.XOR(c, top), g.AND(gr, t[0] ^ 1))
            )
            bit = g.XOR(flip, low)
        else:
            bit = fasttri(g, v, q, mode) if mode else sign(g, v, q, True)
        q = [bit] + q
    return q


def generate(bench, output, arch, first, look):
    m = int(bench[2:]) - 271
    g = AIG(m * 2)
    x = g.inputs
    if arch == "mix":
        return g.write(output, nonrest(g, x, first, look, True))
    if arch == "odd":
        return g.write(output, grayflash(g, x, first, look))
    if arch == "nr":
        return g.write(output, nonrest(g, x, first, look))
    q = flash(g, x[2 * (m - first) :])
    for k in range(first + 1, m + 1):
        v = x[2 * (m - k) :]
        if arch == "fold":
            q = [fasttri(g, v, q, look)] + q
            continue
        r = min(look, len(q))
        tests = []
        for i in range(1 << r):
            p = [(i >> j) & 1 for j in range(r)] + q[r:]
            tests.append(sign(g, v, p, arch == "gray"))
        bit = select(g, q[:r], tests)
        q = [bit] + q
    return g.write(output, q)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("bench", choices=[f"ex{i}" for i in range(275, 280)])
    cli.add_argument("output", type=Path)
    cli.add_argument(
        "--arch", choices=["tri", "nr", "odd", "gray", "fold", "mix"], default="gray"
    )
    cli.add_argument(
        "--first",
        type=int,
        default=2,
        help="root prefix bits (odd uses a low input cut instead)",
    )
    cli.add_argument(
        "--look",
        type=int,
        default=0,
        help="speculative bits for tri/gray, 0 or 1 for alternative logic in other modes",
    )
    args = cli.parse_args()
    width = int(args.bench[2:]) - 271
    if (
        not (2 if args.arch == "mix" else 1)
        <= args.first
        <= (2 * width if args.arch == "odd" else width)
    ):
        cli.error("prefix or cut out of range")
    if not 0 <= args.look <= (width if args.arch in ("gray", "tri") else 1):
        cli.error("look out of range")
    print(generate(**vars(args)))
