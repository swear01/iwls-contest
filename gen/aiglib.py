"""Tiny structurally hashed AIG builder for hand-written seeds.

Literals are ints: 2*var + complement.  0 = const0, 1 = const1.
    g = AIG(n_inputs); x = g.inputs          # list of input literals, x[0] is LSB
    y = g.xor(x[0], x[1]); g.write("out.aig", [y, ...])   # outputs LSB first
The builder folds constants, trivial identities and hashes AND nodes.
`simulate()` evaluates all 2^n input patterns with Python big-int bit-parallelism,
so a generator can check itself against ref/exNNN.py before calling verify_seed.py.
"""


class AIG:
    def __init__(self, n_inputs):
        self.n = n_inputs
        self.nodes = []          # (a, b) for AND var index n+1+i
        self.hash = {}
        self.inputs = [2 * (i + 1) for i in range(n_inputs)]
        self.level = [0] * (n_inputs + 1)

    # -- core -------------------------------------------------------------
    def AND(self, a, b):
        if a > b:
            a, b = b, a
        if a == 0 or a == (b ^ 1):
            return 0
        if a == 1 or a == b:
            return b
        key = (a, b)
        lit = self.hash.get(key)
        if lit is None:
            var = self.n + 1 + len(self.nodes)
            self.nodes.append(key)
            self.level.append(1 + max(self.level[a >> 1], self.level[b >> 1]))
            lit = 2 * var
            self.hash[key] = lit
        return lit

    @staticmethod
    def NOT(a):
        return a ^ 1

    def OR(self, a, b):
        return self.AND(a ^ 1, b ^ 1) ^ 1

    def XOR(self, a, b):
        if a <= 1:
            return b ^ a
        if b <= 1:
            return a ^ b
        if a == b:
            return 0
        if a == b ^ 1:
            return 1
        return self.OR(self.AND(a, b ^ 1), self.AND(a ^ 1, b))

    def XNOR(self, a, b):
        return self.XOR(a, b) ^ 1

    def MUX(self, s, t, e):
        """s ? t : e"""
        if s <= 1:
            return t if s else e
        if t == e:
            return t
        return self.OR(self.AND(s, t), self.AND(s ^ 1, e))

    def MAJ(self, a, b, c):
        return self.OR(self.AND(a, b), self.AND(c, self.OR(a, b)))

    def AND_n(self, lits):
        lits = list(lits)
        if not lits:
            return 1
        while len(lits) > 1:          # balanced tree
            lits = [self.AND(lits[i], lits[i + 1]) if i + 1 < len(lits) else lits[i]
                    for i in range(0, len(lits), 2)]
        return lits[0]

    def OR_n(self, lits):
        return self.AND_n([l ^ 1 for l in lits]) ^ 1

    def XOR_n(self, lits):
        lits = list(lits)
        if not lits:
            return 0
        while len(lits) > 1:
            lits = [self.XOR(lits[i], lits[i + 1]) if i + 1 < len(lits) else lits[i]
                    for i in range(0, len(lits), 2)]
        return lits[0]

    def depth(self, lit):
        return self.level[lit >> 1]

    # -- output -----------------------------------------------------------
    def write(self, path, outputs):
        """Write binary AIGER with only the cone of `outputs`, renumbered topologically."""
        keep, order = set(), []
        stack = [o >> 1 for o in outputs]
        # iterative DFS post-order
        seen = set()
        for root in stack:
            todo = [(root, False)]
            while todo:
                v, done = todo.pop()
                if v <= self.n or v in seen and not done:
                    continue
                if done:
                    if v not in keep:
                        keep.add(v)
                        order.append(v)
                    continue
                seen.add(v)
                a, b = self.nodes[v - self.n - 1]
                todo.append((v, True))
                todo.append((b >> 1, False))
                todo.append((a >> 1, False))
        remap = {0: 0}
        for i in range(1, self.n + 1):
            remap[i] = i
        for k, v in enumerate(order):
            remap[v] = self.n + 1 + k

        def m(lit):
            return 2 * remap[lit >> 1] + (lit & 1)

        M = self.n + len(order)
        out = bytearray(f"aig {M} {self.n} 0 {len(outputs)} {len(order)}\n".encode())
        for o in outputs:
            out += f"{m(o)}\n".encode()
        for v in order:
            a, b = self.nodes[v - self.n - 1]
            lhs, r0, r1 = 2 * remap[v], m(a), m(b)
            if r0 < r1:
                r0, r1 = r1, r0
            for delta in (lhs - r0, r0 - r1):
                while delta >= 0x80:
                    out.append((delta & 0x7F) | 0x80)
                    delta >>= 7
                out.append(delta)
        with open(path, "wb") as fh:
            fh.write(out)
        return len(order), max((self.depth(o) for o in outputs), default=0)

    # -- simulation -------------------------------------------------------
    def simulate(self, outputs):
        """Return one big int per output; bit x of it is the output value for input x."""
        n = self.n
        N = 1 << n
        full = (1 << N) - 1
        vals = [0]
        for i in range(n):
            # pattern where bit x is set iff bit i of x is 1
            block = ((1 << (1 << i)) - 1) << (1 << i)
            period = 1 << (i + 1)
            pat = 0
            rep = block
            # build by doubling
            pat = block
            width = period
            while width < N:
                pat |= pat << width
                width <<= 1
            vals.append(pat & full)
        for a, b in self.nodes:
            va = vals[a >> 1] ^ (full if a & 1 else 0)
            vb = vals[b >> 1] ^ (full if b & 1 else 0)
            vals.append(va & vb)
        return [vals[o >> 1] ^ (full if o & 1 else 0) for o in outputs]


def reference_columns(f, n_in, n_out):
    """Big-int columns of a reference model f(x) -> int, same layout as AIG.simulate."""
    cols = [0] * n_out
    for x in range(1 << n_in):
        v = f(x)
        for j in range(n_out):
            if (v >> j) & 1:
                cols[j] |= 1 << x
    return cols
