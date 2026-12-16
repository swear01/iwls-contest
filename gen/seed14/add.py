"""FP8 add by factored exponent-gap and fraction cofactors."""

import sys
from collections import defaultdict
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "gen"), str(ROOT / "ref")]
from seed12.share import Share
from seed13.shallowfp import bank
from structured_lib import G, read_aiger, reference_columns


def build(m, bits=2, order=0, cap=4, mode=0):
    h = 1 << m
    w = 7 - m
    top = (1 << w) - 1
    g = G(16)
    a, b = g.inputs[:8], g.inputs[8:]
    A, O, X = g.AND, g.OR, g.XOR
    allof, anyof = lambda xs: g.AND_t(list(xs)), g.OR_t
    sub = X(a[7], b[7])
    nan = O(allof(a[:7]), allof(b[:7]))

    def eq(v, k):
        return allof(x ^ 1 ^ (k >> i & 1) for i, x in enumerate(v))

    def gt(u, v):
        return anyof(
            allof([p, q ^ 1] + [X(x, y) ^ 1 for x, y in zip(u[i + 1 :], v[i + 1 :])])
            for i, (p, q) in enumerate(zip(u, v))
        )

    sign = A(
        nan ^ 1,
        anyof([A(a[7], b[7]), A(a[7], gt(a[:7], b[:7])), A(b[7], gt(b[:7], a[:7]))]),
    )
    output = [[nan] for i in range(7)]

    # Nonzero magnitudes that cancel below the exponent range
    # clamp at exponent 0. Keep their normal deltas and gate the
    # corresponding shifted exponent code at the output.
    def code(e, f, i, j, s):
        x = (h + i) << (e - 1) if e else i
        y = (h + j) << (f - 1) if f else j
        v = abs(x - y) if s else x + y
        n = max(0, v.bit_length() - m - 1)
        u, r = divmod(v, 1 << n)
        u += 2 * r > 1 << n or (2 * r == 1 << n and u & 1)
        return h * n + u

    # Split the seven input fraction/sign relation into a 3-bit
    # address and a shared four-variable Boolean function bank.
    frac = a[:m] + b[:m]
    indexes = [
        (0, 1, 3, 4),
        (1, 2, 4, 5),
        (0, 1, 2, 3),
        (0, 2, 3, 5),
        (0, 1, 2, 5),
        (0, 1, 2, 4),
        (0, 1, 4, 5),
    ]
    low = [frac[i] for i in indexes[order]] if m == 3 else frac
    high = [x for x in frac if x not in low] + [sub]
    data = []
    for k in range(2 * h * h):
        word = sum((k >> i & 1) << frac.index(x) for i, x in enumerate(low + high[:-1]))
        data.append((word % h, word // h, k // (h * h)))

    terms = defaultdict(list)
    expo = defaultdict(list)

    def side(rev, x, y):
        u, v = x[m:7], y[m:7]
        l, r = u[:bits], v[:bits]
        p, q = u[bits:], v[bits:]
        radix = 1 << bits

        def relation(u, v, d):
            if len(u) == 3 and d == 1:
                return O(
                    A(relation(u[:2], v[:2], 1), X(u[2], v[2]) ^ 1),
                    A(relation(u[:2], v[:2], -3), A(u[2], v[2] ^ 1)),
                )
            if d == 0:
                return allof(X(i, j) ^ 1 for i, j in zip(u, v))
            n = 1 << len(u)
            return anyof(A(eq(u, k), eq(v, k - d)) for k in range(n) if 0 <= k - d < n)

        @cache
        def gap(d):
            if not d:
                return relation(u, v, 0)
            return anyof(
                A(relation(p, q, k), relation(l, r, d - radix * k))
                for k in range(1 + d // radix + 1)
            )

        @cache
        def shift(d):
            out = []
            c = 0
            for i, z in enumerate(u):
                k = (d >> i) & 1
                out.append(X(z, c) ^ k)
                c = (O if k else A)(z, c)
            if d < 0:
                out = [A(t, c) for t in out]
            if d > 0:
                out = [O(t, c) for t in out]
            return out

        bound = m + 2
        far = anyof(
            [
                A(
                    gt(p, q),
                    anyof(
                        relation(p, q, k)
                        for k in range(1, 1 + (bound + radix - 1) // radix)
                    )
                    ^ 1,
                )
            ]
            + [
                A(
                    relation(p, q, k),
                    anyof(
                        A(
                            eq(l, i),
                            anyof(
                                eq(r, j)
                                for j in range(radix)
                                if radix * k + i - j > bound
                            ),
                        )
                        for i in range(radix)
                    ),
                )
                for k in range(1, 1 + (bound + radix - 1) // radix)
            ]
        )
        for i in range(7):
            output[i].append(A(far, x[i]))
        for d in range(rev, bound + 1):
            # At fixed gap the exponent increment is independent of
            # scale except with a zero smaller exponent.
            def masks(e, clamp=False, d=d):
                z = defaultdict(int)
                for k, (i, j, s) in enumerate(data):
                    if rev:
                        i, j = j, i
                    val = code(e, e - d, i, j, s)
                    if val:
                        z["e", val // h - e] |= 1 << k
                    if clamp:
                        val = min(val, 126)
                    for t in range(m):
                        if val >> t & 1:
                            z["f", t] |= 1 << k
                return z

            regular = masks(m + 4)
            tiny = masks(d)
            # Group rows for each output by identical fraction masks.
            for key in sorted(set(regular) | set(tiny)):
                kind, i = key
                if kind != "e":
                    continue
                mn, mt = regular[key], tiny[key]
                coeff = tuple(shift(i))
                if mn == mt:
                    expo[coeff].append((gap(d), mn, 1))
                else:
                    expo[coeff].append((gap(d), mn, eq(v, 0) ^ 1))
                    expo[coeff].append((A(eq(u, d), eq(v, 0)), mt, 1))

            for i in range(m):
                key = "f", i
                normal = regular[key]
                exceptions = {}
                for e in list(range(d, max(d + 1, m + 2 if d <= 1 else d + 1))) + [
                    top - 1,
                    top,
                ]:
                    t = masks(e, True)[key]
                    if t != normal:
                        exceptions[e] = t
                for e, t in exceptions.items():
                    terms[i, t].append((eq(u, e), eq(v, e - d)))
                terms[i, normal].append(
                    (gap(d), anyof(eq(u, e) for e in exceptions) ^ 1)
                )

    side(0, a, b)
    side(1, b, a)

    @cache
    def groups(mask):
        chunks = defaultdict(list)
        for i in range(1 << len(high)):
            chunks[(mask >> (i * 16)) & 65535].append(i)
        return chunks

    allmasks = {t for i, t in terms} | {t for vs in expo.values() for c, t, l in vs}
    table = bank(g, low, set().union(*(groups(t) for t in allmasks)), cap, order)

    @cache
    def select(ids):
        if len(ids) > (1 << (len(high) - 1)):
            return select(tuple(i for i in range(1 << len(high)) if i not in ids)) ^ 1
        return anyof(eq(high, i) for i in ids)

    @cache
    def predicate(mask):
        return anyof(A(select(tuple(ids)), table[t]) for t, ids in groups(mask).items())

    for (i, t), rows in terms.items():
        if t:
            for row in rows:
                output[i].append(allof([*row, predicate(t)]))
    for zs, rows in expo.items():
        products = [allof([c, predicate(t), l]) for c, t, l in rows if t]
        for i, z in enumerate(zs):
            if mode == 0:
                output[m + i].append(A(z, anyof(products)))
            elif mode == 1:
                output[m + i].extend(A(z, p) for p in products)
            else:
                output[m + i].extend(
                    allof([z, c, predicate(t), l]) for c, t, l in rows if t
                )
    return g, [anyof(o) for o in output] + [sign]


@cache
def truth(m):
    return reference_columns(__import__("ex245" if m == 2 else "ex240").f, 16, 8)


def emit(m, *args):
    g, z = build(m, *args)
    name = "_".join(map(str, [m, *args])) + ".aig"
    print(name, g.write(name, z), [g.depth(v) for v in z], flush=True)
    sim = g.simulate(z)
    for i, (x, y) in enumerate(zip(sim, truth(m))):
        if x != y:
            k = ((x ^ y) & -(x ^ y)).bit_length() - 1
            raise AssertionError((i, hex(k)))
    return name


def augment(graph, sources):
    """Test all pairs of base signals using sampled then exhaustive signatures."""
    import random

    rng = random.Random(322)
    full = (1 << 65536) - 1
    gs = graph.g
    vals = gs.simulate(range(0, 2 * len(graph.labels), 2))
    truth = [0] * graph.original
    for t, x in zip(vals, graph.labels):
        truth[x // 2] = t ^ (full if x & 1 else 0)
    del vals
    ids = {t: i for i, t in enumerate(truth)}
    picks = rng.sample(range(65536), 256)

    @cache
    def sig(i):
        t = truth[i]
        return sum((t >> k & 1) << j for j, k in enumerate(picks))

    for p in sources:
        live, _, _ = graph.analyse(graph.initial(p))
        live = list(range(1, 17)) + live
        target = {sig(i) for i in live}
        values = [(i, sig(i)) for i in live if sig(i)]

        def tryedge(t, a, b, phase=0):
            k = ids.get(t, 0)
            if k <= 16 or k in (a // 2, b // 2):
                return
            edge = (*sorted((a, b)), phase)
            if edge not in graph.edges[k]:
                graph.edges[k].append(edge)

        for n, (i, x) in enumerate(values):
            for j, y in values[:n]:
                xy = x & y
                if xy and xy != x and xy != y and xy in target:
                    tryedge(truth[i] & truth[j], 2 * i, 2 * j)
                if xy and xy != x and x ^ xy in target:
                    tryedge(truth[i] & ~truth[j], 2 * i, 2 * j + 1)
                if xy and xy != y and y ^ xy in target:
                    tryedge(truth[j] & ~truth[i], 2 * i + 1, 2 * j)
                if xy != x and xy != y and x | y in target:
                    tryedge(truth[i] | truth[j], 2 * i + 1, 2 * j + 1, 1)


def transform(path, variant):
    g = G(16)
    _n, ands, outs = read_aiger(path)

    def expand(xs):
        translation = [0] + xs

        def get(i):
            return translation[i >> 1] ^ (i & 1)

        for _, u, v in ands:
            translation.append(g.AND(get(u), get(v)))
        return [get(x) for x in outs]

    xs = g.inputs.copy()
    if variant & 1:
        xs[:7], xs[8:15] = xs[8:15], xs[:7]
    if variant & 2:
        xs[7], xs[15] = xs[15], xs[7]
    if variant & 4:
        xs[7] ^= 1
        xs[15] ^= 1
    z = expand(xs)
    if variant not in (0, 3):
        z[-1] = expand(g.inputs)[-1]
    return g, z


def run(m, manifest):
    b = "ex245" if m == 2 else "ex240"
    sources = {}
    for line in Path("../before.tsv").read_text().splitlines():
        bench, d, a, _, path = line.split("\t")
        if bench == b and int(d) <= 20:
            sources[Path(path).expanduser()] = int(d), int(a)
    paths = list(sources)
    for key in [3, 1, 2, 4, 5, 6, 7]:
        for p, (d, a) in sources.items():
            name = Path(f"{b}_swap{key}d{d}.aig")
            g, z = transform(p, key)
            g.write(name, z)
            paths.append(name)
    paths.append(Path(emit(m)))
    graph = Share(paths)
    graph.saturate(paths)
    augment(graph, sources)
    for p, (d, a) in sources.items():
        driver = graph.initial(p)
        for i in range(3):
            graph.cluster(driver, True)
            graph.sweep(driver, "slack", 80, False)
            graph.cluster(driver, True)
            graph.sweep(driver, "slack", 80, True)
        name = Path(f"{b}_allslack{d}.aig")
        area, depth = graph.emit(driver, name)
        print(name, area, depth, a - area, flush=True)

        if area < a and depth <= d:
            g, z = transform(name, 0)
            assert g.simulate(z) == truth(m)
            manifest.write(f"{b}\tFPadd14/swap{d}\t{name.resolve()}\n")


if __name__ == "__main__":
    with open("alternatives.tsv", "w") as log:
        log.write("bench\tknob\tfile\n")
        for m in (2, 3):
            run(m, log)
