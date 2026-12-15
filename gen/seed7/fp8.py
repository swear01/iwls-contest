#!/usr/bin/env python3
"""Seed7 FP8 generators (ex240/ex245 add, ex248 fmod) emitting BLIF of small tables.

    python3 gen/seed7/fp8.py BENCH ARCH OUT.blif
Archs: add: dual (both operand orders, no swap), swap (compare+swap, one delta),
       cand (dual + candidate constant adds selected by one-hot delta, no carry from delta)
       fmod: res (d mod 4 / d mod 3 from exponent residues, no subtractor), sub (5-bit subtract d)
Addition tables are checked against the reference during enumeration.
Run ABC read_blif, strash and write_aiger on the resulting BLIF.
"""

import argparse
import importlib.util
from itertools import product
from pathlib import Path

REF = Path(__file__).resolve().parents[2] / "ref"


def load(bench):
    s = importlib.util.spec_from_file_location(bench, f"{REF}/{bench}.py")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.f


class Blif:
    def __init__(self):
        self.lines, self.n, self.cache = [], 0, {}
        self.inputs = [f"x{i}" for i in range(16)]
        self.const = {}

    def k(self, v):
        if v not in self.const:
            nm = f"c{v}"
            self.lines.append(f".names {nm}" + ("\n1" if v else ""))
            self.const[v] = nm
        return self.const[v]

    def node(self, fn, ins):
        """fn: tuple(bits) -> 0/1, ins: list of signal names."""
        ins = list(ins)
        rows = [bits for bits in product((0, 1), repeat=len(ins)) if fn(bits)]
        if not rows:
            return self.k(0)
        if len(rows) == 1 << len(ins):
            return self.k(1)
        key = (tuple(ins), tuple(rows))
        if key in self.cache:
            return self.cache[key]
        nm = f"n{self.n}"
        self.n += 1
        self.lines.append(f".names {' '.join(ins)} {nm}")
        self.lines += ["".join(map(str, r)) + " 1" for r in rows]
        self.cache[key] = nm
        return nm

    def AND(self, a, b):
        return self.node(lambda t: t[0] & t[1], [a, b])

    def OR(self, a, b):
        return self.node(lambda t: t[0] | t[1], [a, b])

    def NOT(self, a):
        return self.node(lambda t: 1 - t[0], [a])

    def XOR(self, a, b):
        return self.node(lambda t: t[0] ^ t[1], [a, b])

    def MUX(self, s, a, b):
        return self.node(lambda t: t[1] if t[0] else t[2], [s, a, b])

    def OR_n(self, xs):
        xs = list(xs)
        if not xs:
            return self.k(0)
        while len(xs) > 1:
            xs = [
                self.OR(xs[i], xs[i + 1]) if i + 1 < len(xs) else xs[i]
                for i in range(0, len(xs), 2)
            ]
        return xs[0]

    def AND_n(self, xs):
        xs = list(xs)
        while len(xs) > 1:
            xs = [
                self.AND(xs[i], xs[i + 1]) if i + 1 < len(xs) else xs[i]
                for i in range(0, len(xs), 2)
            ]
        return xs[0]

    def word_fn(self, fn, ins, nout):
        """fn: int(ins as LSB-first word) -> int; returns nout bit signals."""
        return [
            self.node(
                lambda t, j=j: (fn(sum(b << i for i, b in enumerate(t))) >> j) & 1, ins
            )
            for j in range(nout)
        ]

    def add(self, a, b, n, cin=None):
        """Kogge-Stone adder of two n-bit words (lists padded), returns n bits (mod 2^n)."""
        a = (a + [self.k(0)] * n)[:n]
        b = (b + [self.k(0)] * n)[:n]
        g = [self.AND(x, y) for x, y in zip(a, b)]
        p = [self.XOR(x, y) for x, y in zip(a, b)]
        if cin is not None:
            g[0] = self.node(lambda t: t[0] | (t[1] & t[2]), [g[0], p[0], cin])
        G, P = g[:], p[:]
        d = 1
        while d < n:
            G2, P2 = G[:], P[:]
            for i in range(d, n):
                G2[i] = self.node(
                    lambda t: t[0] | (t[1] & t[2]), [G[i], P[i], G[i - d]]
                )
                P2[i] = self.AND(P[i], P[i - d])
            G, P, d = G2, P2, d * 2
        out = [p[0] if cin is None else self.XOR(p[0], cin)]
        out += [self.XOR(p[i], G[i - 1]) for i in range(1, n)]
        return out

    def write(self, path, outs):
        with open(path, "w") as fh:
            fh.write(".model top\n.inputs " + " ".join(self.inputs) + "\n")
            fh.write(".outputs " + " ".join(f"y{i}" for i in range(len(outs))) + "\n")
            fh.write("\n".join(self.lines) + "\n")
            fh.writelines(f".names {o} y{i}\n1 1\n" for i, o in enumerate(outs))
            fh.write(".end\n")


# ---------------------------------------------------------------- add
def add_tables(bench, E, M, CAP):
    """delta[(case, fx, fy, hx, hy, sub)] = rawcode - codeX (X = larger magnitude code)."""
    f = load(bench)
    K = M + 3  # cases 0..K-1 exact, K = far
    mask = (1 << (E + M)) - 1
    nan = mask
    delta = {}
    for a in range(256):
        for b in range(256):
            ca, cb = a & mask, b & mask
            if ca == nan or cb == nan:
                continue
            y = f(a | b << 8)

            # raw (unsaturated) magnitude code: reproduce ref without min()
            def units(c):
                e, fr = c >> M, c & ((1 << M) - 1)
                return ((1 << M | fr) << (e - 1)) if e else fr

            ua = units(ca) * (-1 if a & 0x80 else 1)
            ub = units(cb) * (-1 if b & 0x80 else 1)
            t = abs(ua + ub)
            if t == 0:
                raw = 0
            else:
                sh = max(0, t.bit_length() - (M + 1))
                q, r = divmod(t, 1 << sh)
                if 2 * r > (1 << sh) or (2 * r == (1 << sh) and q & 1):
                    q += 1
                raw = (sh << M) + q
            assert min(raw, nan - 1) == y & mask, (a, b)
            x, yy = (ca, cb) if ca >= cb else (cb, ca)
            ex, ey = x >> M, yy >> M
            case = min(max(ex, 1) - max(ey, 1), K)
            key = (
                case,
                x & ((1 << M) - 1),
                yy & ((1 << M) - 1),
                int(ex > 0),
                int(ey > 0),
                (a ^ b) >> 7 & 1,
                min(ex, CAP),
            )
            if t == 0:
                continue  # exact zero handled by explicit equal-magnitude detection
            dv = raw - x
            assert delta.setdefault(key, dv) == dv, (key, dv, delta[key])
    return delta, K


def gen_add(bench, arch, out):
    E, M = {"ex240": (4, 3), "ex245": (5, 2)}[bench]
    W = E + M
    CAP = M + 2
    delta, K = add_tables(bench, E, M, CAP)
    CW = CAP.bit_length()
    dmin, dmax = min(delta.values()), max(delta.values())
    DW = max(abs(dmin), dmax).bit_length() + 1  # signed width
    B = Blif()
    xa, xb = B.inputs[:8], B.inputs[8:]
    A, Bc = xa[:W], xb[:W]
    sub = B.XOR(xa[7], xb[7])
    nanA = B.AND_n(A)
    nanB = B.AND_n(Bc)

    def eff_exp(code):
        e = code[M:]
        h = B.OR_n(e)
        return e, h

    eA, hA = eff_exp(A)
    eB, hB = eff_exp(Bc)

    # geAB: codeA >= codeB (magnitude) - compare via subtraction carry
    def ge(x, y):
        ny = [B.NOT(v) for v in y]
        s = B.add(x + [B.k(0)], ny + [B.k(1)], W + 1, cin=B.k(1))
        return B.NOT(s[W])

    geAB = ge(A, Bc)

    def cases(ex, hx, ey, hy):
        """one-hot list len K+1: max(ex,1)-max(ey,1)==k for k<K, else far (assumes X>=Y)."""
        # effective exponent max(e,1): bit0 | ~h
        exe = [B.OR(ex[0], B.NOT(hx))] + ex[1:]
        eye = [B.OR(ey[0], B.NOT(hy))] + ey[1:]
        hs = []
        for k in range(K):
            # eye + k == exe : per-bit compare of constant-incremented word
            inc = B.word_fn(lambda v, k=k: v + k, eye, E + 1)
            eq = B.AND_n(
                [
                    B.node(lambda t: 1 - (t[0] ^ t[1]), [i, x])
                    for i, x in zip(inc, exe + [B.k(0)])
                ]
            )
            hs.append(eq)
        hs.append(B.NOT(B.OR_n(hs)))
        return hs

    def cls(ex):
        return B.word_fn(lambda v: min(v, CAP), ex, CW)

    def delta_bits(hs, fx, fy, hx, hy, cl):
        """signed DW-bit delta = OR_k hs[k] & LUT_k(fx, fy, hx, hy, sub, cls)."""
        ins = fx + fy + [hx, hy, sub] + cl
        bits = []
        for j in range(DW):
            terms = []
            for k, hk in enumerate(hs):

                def fn(t, k=k, j=j):
                    fxv = sum(b << i for i, b in enumerate(t[:M]))
                    fyv = sum(b << i for i, b in enumerate(t[M : 2 * M]))
                    key = (
                        k,
                        fxv,
                        fyv,
                        t[2 * M],
                        t[2 * M + 1],
                        t[2 * M + 2],
                        sum(b << i for i, b in enumerate(t[2 * M + 3 :])),
                    )
                    return ((delta.get(key, 0) % (1 << DW)) >> j) & 1

                lut = B.node(fn, ins)
                terms.append(B.AND(hk, lut))
            bits.append(B.OR_n(terms))
        return bits

    def onehot_delta(hs, fx, fy, hx, hy, cl):
        """one-hot over delta values v: OR_k hs[k] & [LUT_k == v]."""
        ins = fx + fy + [hx, hy, sub] + cl
        res = {}
        for v in range(dmin, dmax + 1):
            terms = []
            for k, hk in enumerate(hs):

                def fn(t, k=k, v=v):
                    fxv = sum(b << i for i, b in enumerate(t[:M]))
                    fyv = sum(b << i for i, b in enumerate(t[M : 2 * M]))
                    key = (
                        k,
                        fxv,
                        fyv,
                        t[2 * M],
                        t[2 * M + 1],
                        t[2 * M + 2],
                        sum(b << i for i, b in enumerate(t[2 * M + 3 :])),
                    )
                    return int(delta.get(key, None) == v)

                lut = B.node(fn, ins)
                if lut != B.k(0):
                    terms.append(B.AND(hk, lut))
            if terms:
                res[v] = B.OR_n(terms)
        return res

    def sat(code8):
        # code8: W+1 bit nonnegative raw code; saturate at 2^W - 2
        big = B.node(lambda t: int(t[-1] or all(t[:-1])), code8)  # >= 2^W -1
        return [
            B.node(lambda t, i=i: t[1] if not t[0] else (0 if i == 0 else 1), [big, c])
            for i, c in enumerate(code8[:W])
        ]

    def side(x, y, ex, hx, ey, hy):
        hs = cases(ex, hx, ey, hy)
        fx, fy = x[:M], y[:M]
        if arch == "cand":
            oh = onehot_delta(hs, fx, fy, hx, hy, cls(ex))
            acc = [B.k(0)] * (W + 1)
            for v, s in oh.items():
                cv = B.word_fn(lambda c, v=v: max(c + v, 0), x, W + 1)
                acc = [B.OR(a_, B.AND(s, c_)) for a_, c_ in zip(acc, cv)]
            return acc
        d = delta_bits(hs, fx, fy, hx, hy, cls(ex))
        dext = d + [d[-1]] * (W + 1 - DW)
        return B.add(x + [B.k(0)], dext, W + 1)

    if arch == "swap":
        X = [B.MUX(geAB, a_, b_) for a_, b_ in zip(A, Bc)]
        Y = [B.MUX(geAB, b_, a_) for a_, b_ in zip(A, Bc)]
        ex, hx = eff_exp(X)
        ey, hy = eff_exp(Y)
        raw = side(X, Y, ex, hx, ey, hy)
    else:
        rAB = side(A, Bc, eA, hA, eB, hB)
        rBA = side(Bc, A, eB, hB, eA, hA)
        raw = [B.MUX(geAB, p, q) for p, q in zip(rAB, rBA)]
    eqm = B.AND_n([B.node(lambda t: 1 - (t[0] ^ t[1]), [p, q]) for p, q in zip(A, Bc)])
    zero = B.AND(eqm, sub)
    raw = [B.AND(B.NOT(zero), r) for r in raw]
    mag = sat(raw)
    sgn_l = B.MUX(geAB, xa[7], xb[7])
    sgn = B.MUX(zero, B.AND(xa[7], xb[7]), sgn_l)
    nan = B.OR(nanA, nanB)
    outs = [B.OR(nan, m) for m in mag] + [B.AND(B.NOT(nan), sgn)]
    B.write(out, outs)


# ---------------------------------------------------------------- fmod (ex248)
def residue(mA, mB, d):
    return (mA << d) % mB if mB else 0


def gen_fmod(arch, out):
    B = Blif()
    x = B.inputs
    A, Bc = x[0:7], x[8:15]
    fA, eA = A[:2], A[2:]
    fB, eB = Bc[:2], Bc[2:]
    hA, hB = B.OR_n(eA), B.OR_n(eB)
    mA = fA + [hA]
    mB = fB + [hB]
    # effective exponents e' = max(e,1)
    eAe = [B.OR(eA[0], B.NOT(hA))] + eA[1:]
    eBe = [B.OR(eB[0], B.NOT(hB))] + eB[1:]
    # ge: eA' >= eB'
    nB = [B.NOT(v) for v in eBe]
    s = B.add(eAe + [B.k(0)], nB + [B.k(1)], 6, cin=B.k(1))
    geE = B.NOT(s[5])
    if arch == "sub":
        dmod = s[:5]  # effective exponent difference when geE
    else:
        # residues without subtractor: d mod 4 from low bits, d mod 3 from e mod 3
        m4 = B.word_fn(
            lambda v: v & 3,
            B.add(eAe[:2], [B.NOT(eBe[0]), B.NOT(eBe[1])], 2, cin=B.k(1)),
            2,
        )
        r3A = B.word_fn(lambda v: v % 3, eAe, 2)
        r3B = B.word_fn(lambda v: v % 3, eBe, 2)
        m3 = B.word_fn(lambda v: ((v & 3) - (v >> 2)) % 3, r3A + r3B, 2)
        # d>=1 and d>=2 flags: d==0 <=> eq, d==1 <=> eA'==eB'+1
        eq0 = B.AND_n(
            [B.node(lambda t: 1 - (t[0] ^ t[1]), [p, q]) for p, q in zip(eAe, eBe)]
        )
        inc1 = B.word_fn(lambda v: v + 1, eBe, 6)
        eq1 = B.AND_n(
            [
                B.node(lambda t: 1 - (t[0] ^ t[1]), [p, q])
                for p, q in zip(inc1, eAe + [B.k(0)])
            ]
        )
        dmod = m4 + m3 + [eq0, eq1]

    def rfun(t):
        mav = t[0] | t[1] << 1 | t[2] << 2
        mbv = t[3] | t[4] << 1 | t[5] << 2
        dd = t[6:]
        if arch == "sub":
            dv = sum(b << i for i, b in enumerate(dd))
        else:
            r4 = dd[0] | dd[1] << 1
            r3 = dd[2] | dd[3] << 1
            if dd[4]:
                dv = 0
            elif dd[5]:
                dv = 1
            else:
                # smallest d>=2 with d%4==r4, d%3==r3 (CRT mod 12), period valid for d>=2
                cands = [v for v in range(2, 14) if v % 4 == r4 and v % 3 == r3]
                if not cands:
                    return None
                dv = cands[0]
        return residue(mav, mbv, dv)

    # residue r (3 bits): per mB value a small table, then mux by mB
    rbits = []
    for j in range(3):
        per = []
        for mbv in range(8):

            def fn(t, j=j, mbv=mbv):
                tt = list(t[:3]) + [mbv & 1, mbv >> 1 & 1, mbv >> 2] + list(t[3:])
                r = rfun(tt)
                return 0 if r is None else (r >> j) & 1

            lut = B.node(fn, mA + dmod)
            sel = B.node(
                lambda t, mbv=mbv: int((t[0] | t[1] << 1 | t[2] << 2) == mbv), mB
            )
            per.append(B.AND(sel, lut))
        rbits.append(B.OR_n(per))
    # encode r * 2^(eB'-1)
    em1 = B.word_fn(lambda v: max(v - 1, 0), eBe, 5)
    em2 = B.word_fn(lambda v: max(v - 2, 0), eBe, 5)
    one = B.node(lambda t: int(sum(b << i for i, b in enumerate(t)) == 1), eBe)
    two = B.node(lambda t: int(sum(b << i for i, b in enumerate(t)) == 2), eBe)

    def enc_low(t):
        r = t[0] | t[1] << 1 | t[2] << 2
        o, w = t[3], t[4]
        if o:
            return (
                r & 3 if r < 4 else r - 4
            )  # eB'=1: units=r -> code r (r>=4 => e=1,f=r-4)
        if w and r < 2:
            return 2 * r  # units = 2r
        if r >= 4:
            return r - 4
        if r >= 2:
            return 2 * r - 4
        return 0

    low = [
        B.node(lambda t, j=j: (enc_low(t) >> j) & 1, rbits + [one, two])
        for j in range(2)
    ]
    p2 = rbits[2]
    p1 = B.AND(B.NOT(rbits[2]), rbits[1])
    p0 = B.node(lambda t: int(t[0] == 1 and not t[1] and not t[2]), rbits)
    # exponent field
    hi = []
    for j in range(5):
        # eB'=1: subnormal, exponent field = 1 iff r>=4 -> eBe (=1) when p2 else 0
        # general: p2 -> eB', p1 -> eB'-1, p0 -> eB'-2 ; small eB' handled since max(.,0) and low bits
        def fn(t, j=j):
            p2_, p1_, p0_, e_, e1_, e2_ = t
            return int((p2_ and e_) or (p1_ and e1_) or (p0_ and e2_))

        hi.append(B.node(fn, [p2, p1, p0, eBe[j], em1[j], em2[j]]))
    rcode = low + hi
    # result: eA'<eB' -> a ; else rcode ; NaN if a nan or b in (0, nan)
    lt = B.NOT(geE)
    mag = [B.MUX(lt, a_, r_) for a_, r_ in zip(A, rcode)]
    nan = B.OR(B.AND_n(A), B.OR(B.AND_n(Bc), B.NOT(B.OR_n(Bc))))
    outs = [B.OR(nan, m) for m in mag] + [B.AND(B.NOT(nan), x[7])]
    B.write(out, outs)


def main():
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("bench", choices=("ex240", "ex245", "ex248"))
    ap.add_argument("arch", help="dual, swap or cand for add, res or sub for fmod")
    ap.add_argument("out", type=Path, help="output BLIF file")
    args = ap.parse_args()
    choices = ("res", "sub") if args.bench == "ex248" else ("dual", "swap", "cand")
    if args.arch not in choices:
        ap.error(f"{args.bench} expects one of {', '.join(choices)}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    if args.bench == "ex248":
        gen_fmod(args.arch, args.out)
    else:
        gen_add(args.bench, args.arch, args.out)


if __name__ == "__main__":
    main()
