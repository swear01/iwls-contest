"""ex295-ex299: n-bit ring, n rounds.
Each round, for all j in parallel: m[j] = s[j] XOR (s[(j+1)%n] AND s[(j+2)%n]).
Cells are pairs (2i, 2i+1) for i < n//2; with odd n, bit n-1 is not in any pair and is cleared to 0.
Pair i keeps (m[2i], m[2i+1]) when equal. Otherwise it becomes low = h, high = NOT h,
where h = x[2i] XOR m[(2i+2) % n] and x is the ORIGINAL input."""
def f(x, n):
    s = list((x >> j) & 1 for j in range(n)); x0 = s[:]
    for _ in range(n):
        m = [s[j] ^ (s[(j+1) % n] & s[(j+2) % n]) for j in range(n)]
        t = [0]*n
        for i in range(n // 2):
            a, b = m[2*i], m[2*i+1]
            if a == b: t[2*i], t[2*i+1] = a, b
            else:
                h = x0[2*i] ^ m[(2*i+2) % n]; t[2*i], t[2*i+1] = h, h ^ 1
        s = t
    return sum(v << j for j, v in enumerate(s))
if __name__ == '__main__':
    from gen import load
    for k, name in enumerate(['ex295','ex296','ex297','ex298','ex299']):
        n, y = load(name); n_bad = 0
        for x in range(1 << n):
            n_bad += bin(f(x, n) ^ int(y[x])).count('1')
        print(name, n, 'mismatching bits:', n_bad)
