"""Retimed CA using one-hot future disagreement rails and conditional outputs.
Example: python3 gen/seed10/ring.py ex295 carry result.aig
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from aiglib import AIG

SIZES = {f"ex{i}": i - 283 for i in range(295, 300)}
MODES = ("carry", "combo", "roll", "split", "mux", "dual", "onehot", "delay")


def onehot(g, m, key, arch):
    """Update post-swap Z/O/A/B classes with optional deferred key selection."""
    n = g.n
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    cells = range(n // 2)
    z = [A(m[2 * i] ^ 1, m[2 * i + 1] ^ 1) for i in cells]
    u = [A(m[2 * i], m[2 * i + 1]) for i in cells]
    d = [O(z[i], u[i]) ^ 1 for i in cells]
    low = m[::2]
    for step in range(n):
        a, b = [], []
        for i, k in enumerate(key):
            h = low[(i + 1) % len(low)]
            if arch == "delay":
                t, f = A(d[i], h), A(d[i], h ^ 1)
                a.append(M(k, f, t))
                b.append(M(k, t, f))
            else:
                s = X(k, h)
                a.append(A(d[i], s))
                b.append(A(d[i], s ^ 1))
        p = [O(u[i], a[i]) for i in cells]
        if step == n - 1:
            return g, [bit for i in cells for bit in (p[i], O(u[i], b[i]))] + [0] * (
                n % 2
            )
        low, z2, u2, d2 = [], [], [], []
        for i in cells:
            j = (i + 1) % len(cells)
            v, r, l = (0, 0, 0) if not j and n % 2 else (u[j], a[j], p[j])
            z2.append(M(v, u[i], z[i]))
            u2.append(O(A(u[i], l ^ 1), O(A(a[i], v), A(b[i], r))))
            d2.append(O(O(A(z[i], v), A(u[i], r)), O(A(a[i], v ^ 1), A(b[i], r ^ 1))))
            low.append(O(a[i], M(l, b[i], u[i])))
        if n % 2:
            low.append(u[0])
        z, u, d = z2, u2, d2


def build(bench, arch):
    n = SIZES[bench]
    g = AIG(n)
    A, O, X, M = g.AND, g.OR, g.XOR, g.MUX
    x = g.inputs
    m = [X(x[j], A(x[(j + 1) % n], x[(j + 2) % n])) for j in range(n)]
    count = n // 2
    cells = range(count)
    key = x[: count * 2 : 2]
    if arch in ("onehot", "delay"):
        return onehot(g, m, key, arch)
    z = [A(m[2 * i] ^ 1, m[2 * i + 1] ^ 1) for i in cells]
    u = [A(m[2 * i], m[2 * i + 1]) for i in cells]
    w = [A(m[2 * i], m[2 * i + 1] ^ 1) for i in cells]
    exact = arch == "carry"
    if exact and n % 2:
        raise ValueError("carry requires an even ring")
    compress = exact or arch in ("dual", "roll", "combo")
    wrap = exact or arch in ("combo", "roll")
    if compress:
        # When the next low bit is set, disagreement becomes x XOR Y.
        for i in cells:
            if 2 * i + 3 >= n and (not wrap or n % 2):
                continue
            a, b, c, h = (x + x)[2 * i : 2 * i + 4]
            both = A(c, h)
            z[i] = O(A(A(a ^ 1, b ^ 1), both ^ 1), A(A(a, b), both))
            w[i] = O(A(A(a, b ^ 1), both ^ 1), A(A(a ^ 1, b), both))
            u[i] = O(
                A(A(a, b), c ^ 1), O(A(A(a, b ^ 1), both), A(A(a ^ 1, b), A(c, h ^ 1)))
            )
    spare = m[-1]
    prevp = []
    for step in range(n):
        p, q, e, f = [], [], [], []
        for i in cells:
            j = (i + 1) % count
            tail = not j and n % 2
            v = 0 if tail else u[j]
            t = spare if tail else w[j]
            k = key[i]
            nz = z[i] ^ 1
            nu = u[i] ^ 1
            c = X(k, t)
            low = A(nz, c ^ 1)
            high = A(nz, c)
            # e and f partition disagreeing pairs. f is next round's 10,
            # e can turn into 11 exactly when the right low bit is set.
            e.append(A(nu, low))
            f.append(A(nu, high))
            if compress and step == 0 and (2 * i + 3 < n or (wrap and not n % 2)):
                a, b, g1, h = (x + x)[2 * i : 2 * i + 4]
                switch = M(g1, h, b)
                one = A(a, switch ^ 1)
                zero = A(a ^ 1, switch)
                f[i] = M(t, zero, one)
                e[i] = M(t, one, zero)
                if exact:
                    # Four-level cover for the first future 10 rail.
                    xx, yy, aa, bb, cc, dd = (x + x)[2 * i : 2 * i + 6]
                    cd = A(cc, dd)
                    first = A(O(xx, yy), A(aa, bb) ^ 1)
                    second = O(A(yy ^ 1, aa ^ 1), cd)
                    veto = A(A(A(xx, aa) ^ 1, A(xx ^ 1, bb) ^ 1), A(O(yy, bb), cd))
                    f[i] = A(A(first, second), veto ^ 1)
                    bc = A(bb, cc)
                    case1 = O(A(bb ^ 1, A(xx, aa)), A(bc, A(xx ^ 1, aa)))
                    case2 = O(A(bc ^ 1, A(xx ^ 1, aa ^ 1)), A(bc, A(yy ^ 1, aa ^ 1)))
                    case3 = O(A(bb ^ 1, A(xx ^ 1, yy ^ 1)), A(A(xx, yy), A(aa, bb)))
                    p.append(O(case1, O(case2, case3)) ^ 1)
                    q.append(0)
                    continue
                p.append(O(u[i], M(m[(2 * i + 2) % n], zero, one)))
                q.append(O(u[i], M(m[(2 * i + 2) % n], one, zero)))
                continue
            if step == n - 1 and arch in ("dual", "roll"):
                p.append(O(u[i], M(v, A(k ^ 1, nz), high)))
                q.append(O(u[i], M(v, A(k, nz), low)))
            elif arch != "mux":
                p.append(O(u[i], O(A(v, A(k ^ 1, nz)), A(v ^ 1, f[i]))))
                q.append(O(u[i], O(A(v, A(k, nz)), A(v ^ 1, e[i]))))
            else:
                p.append(M(v, O(u[i], A(k ^ 1, nz)), O(u[i], f[i])))
                q.append(M(v, O(u[i], A(k, nz)), O(u[i], e[i])))
        if step == n - 1:
            return g, [v for pair in zip(p, q) for v in pair] + [0] * (n % 2)
        if step and arch == "carry" and not n % 2:
            p = prevp
        spare = u[0]
        z2, u2 = [], []
        for i in cells:
            j = (i + 1) % count
            if not j and n % 2:
                z2.append(z[i])
                u2.append(u[i])
            else:
                z2.append(M(u[j], u[i], z[i]))
                u2.append(M(p[j], e[i], u[i]))
        if step == n - 2 and arch == "combo":
            out = []
            for i in cells:
                j = (i + 1) % count
                k = key[i]
                if not j and n % 2:
                    h = X(k, spare)
                    out.extend([O(u2[i], A(z2[i] ^ 1, h ^ c)) for c in (0, 1)])
                    continue
                jj = (j + 1) % count
                selector = p[jj] if jj or not n % 2 else 0
                # Mixed low bit next door is f[j] OR u2[j].
                # With selector=1 it simplifies to e[j] OR f[j].
                for c in (0, 1):
                    a = A(z2[i] ^ 1, X(k ^ c, O(z[j], u[j]) ^ 1))
                    b = A(z2[i] ^ 1, X(k ^ c, O(u[j], f[j])))
                    out.append(O(u2[i], M(selector, a, b)))
            return g, out + [0] * (n % 2)
        if arch == "carry" and not n % 2:
            nextp, nextq = [], []
            for i in cells:
                j = (i + 1) % count
                jj = (j + 1) % count
                for bit, out in enumerate((nextp, nextq)):
                    off = key[i] ^ bit ^ 1
                    # If u[j] is true, next z is u[i]. If e[j] is
                    # true, u[j] is false and next z is z[i].
                    r1 = A(e[j], A(off, z[i] ^ 1))
                    r0 = A(u[j], A(off, u[i] ^ 1))
                    if step == 0:
                        a, b, h, k = (x + x)[2 * j : 2 * j + 4]
                        switch = M(h, k, b)
                        one = A(a, switch ^ 1)
                        zero = A(a ^ 1, switch)
                        gate = A(off, z[i] ^ 1)
                        if bit == 0:
                            gate = A(off, O(x[2 * i + 1], A(a, b)))
                            term0 = A(A(off, a), A(b, h ^ 1))
                            term1 = A(A(A(off, x[2 * i + 1] ^ 1), A(a, b ^ 1)), A(h, k))
                            term2 = A(A(off, A(a ^ 1, b)), A(h, k ^ 1))
                            r0 = O(term1, O(term0, term2))
                        r1 = O(A(A(w[jj], gate), one), A(A(w[jj] ^ 1, gate), zero))
                    first = M(p[jj], r1, r0)
                    second = A(u2[j] ^ 1, A(z2[i] ^ 1, X(key[i] ^ bit, f[j])))
                    out.append(O(O(u2[i], first), second))
            if step == n - 2:
                return g, [b for pair in zip(nextp, nextq) for b in pair]
            prevp = nextp
        z, u, w = z2, u2, f


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bench", choices=SIZES)
    parser.add_argument("arch", choices=MODES)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    g, o = build(args.bench, args.arch)
    print(args.bench, args.arch, *g.write(args.out, o))
