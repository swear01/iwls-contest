"""ABC helpers for fpunary: synthesize a *derived sub-domain* truth table, read AIGER back,
and embed it into an aiglib.AIG.  Tables passed here are always small cores derived from the
function semantics (mantissa cores, exponent/special-case tables), never the full benchmark."""
import hashlib
import os
import re
import subprocess
from pathlib import Path

TMP = Path(__file__).resolve().parent.parent / "seeds/fpunary/tmp"
TMP.mkdir(parents=True, exist_ok=True)
CACHE = TMP / "cache"
CACHE.mkdir(exist_ok=True)

# name -> abc script applied after reading the table (the network is in the current frame)
SCRIPTS = {
    "sop": "collapse; sop; fx; strash; dc2",
    "sopr": "collapse; sop; fx; strash; dc2; balance; rewrite; refactor; balance; rewrite; rewrite -z; balance; refactor -z; rewrite -z; balance; dc2",
    "dch": "collapse; sop; fx; strash; dc2; &get -n; &dch; &if -K 6 -a; &mfs; &st; &dch; &if -K 6 -a; &mfs; &st; &put",
    "dchs": "collapse; sop; fx; strash; dc2; &get -n; &dch; &if -K 6; &mfs; &st; &dch; &if -K 6; &mfs; &st; &put",
    "bal": "collapse; sop; fx; strash; &get -n; &sopb; &put; dc2",
    "dsdb": "collapse; sop; fx; strash; &get -n; &dsdb; &put; dc2",
    "deep": "collapse; sop; fx; strash; dc2; &get -n; &deepsyn -T {T}; &put",
    "mux": "collapse; reorder; muxes; strash; dc2; balance; rewrite; refactor; balance; rewrite; rewrite -z; balance; refactor -z; rewrite -z; balance",
    "deeps": "collapse; sop; fx; strash; dc2; &get -n; &deepsyn -T {T}; &put; dc2; balance",
}


def read_aiger(data: bytes):
    """Return (n_in, outputs, ands) where ands = list of (lhs, r0, r1)."""
    nl = data.index(b"\n")
    hdr = data[:nl].decode().split()
    assert hdr[0] == "aig", hdr
    M, I, L, O, A = map(int, hdr[1:6])
    assert L == 0
    pos = nl + 1
    outs = []
    for _ in range(O):
        e = data.index(b"\n", pos)
        outs.append(int(data[pos:e]))
        pos = e + 1
    ands = []
    for k in range(A):
        lhs = 2 * (I + L + 1 + k)
        ds = []
        for _ in range(2):
            x, sh = 0, 0
            while True:
                b = data[pos]
                pos += 1
                x |= (b & 0x7F) << sh
                sh += 7
                if not b & 0x80:
                    break
            ds.append(x)
        r0 = lhs - ds[0]
        r1 = r0 - ds[1]
        ands.append((lhs, r0, r1))
    return I, outs, ands


def write_truth(path, cols, n):
    """cols: list of big ints (bit x = value on minterm x)."""
    N = 1 << n
    with open(path, "w") as fh:
        for c in cols:
            fh.write(format(c, f"0{N}b") + "\n")


def synth(cols, n, script="sop", T=20, timeout=900):
    """Synthesize multi-output table (cols over n inputs).  Returns aiger bytes (cached)."""
    scr = SCRIPTS[script].format(T=T)
    key = hashlib.sha1((scr + f"|{n}|" + ",".join(map(hex, cols))).encode()).hexdigest()[:20]
    out = CACHE / f"{key}.aig"
    if out.exists():
        return out.read_bytes(), n
    tt = TMP / f"{key}.{os.getpid()}.truth"
    write_truth(tt, cols, n)
    tmpaig = TMP / f"{key}.{os.getpid()}.aig"
    cmd = f'read_truth -xf "{tt}"; {scr}; write_aiger "{tmpaig}"'
    r = subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=timeout)
    if not tmpaig.exists():
        raise RuntimeError(f"abc failed: {cmd}\n{r.stdout}\n{r.stderr}")
    os.replace(tmpaig, out)
    tt.unlink()
    return out.read_bytes(), n


def embed(g, data, inputs):
    """Instantiate an AIGER (bytes) into AIG g with the given input literals; return output lits."""
    I, outs, ands = read_aiger(data)
    inputs = list(inputs) + [0] * (I - len(inputs))
    m = {0: 0}
    for i in range(I):
        m[i + 1] = inputs[i]

    def lit(l):
        return m[l >> 1] ^ (l & 1)

    for lhs, r0, r1 in ands:
        m[lhs >> 1] = g.AND(lit(r0), lit(r1))
    return [lit(o) for o in outs]


def table(g, cols, n, inputs, script="sop", T=20):
    if n == 0:
        return [c & 1 for c in cols]
    if n == 1:
        res = []
        for c in cols:
            v0, v1 = c & 1, (c >> 1) & 1
            res.append(v0 if v0 == v1 else (inputs[0] if v1 else inputs[0] ^ 1))
        return res
    full = (1 << (1 << n)) - 1
    live = [i for i, c in enumerate(cols) if c not in (0, full)]
    res = [1 if c == full else 0 for c in cols]
    if live:
        data, n2 = synth([cols[i] for i in live], n, script, T)
        outs = embed(g, data, list(inputs)[:n])
        for i, o in zip(live, outs):
            res[i] = o
    return res


def abc_post(src, dst, script, timeout=1800):
    """Whole-circuit ABC post-pass (recorded as a separate '+abc' variant)."""
    cmd = f'&r "{src}"; {script}; &w "{dst}"'
    subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=timeout)
    return Path(dst).exists()


def stats(path):
    r = subprocess.run(["abc", "-q", f'read_aiger "{path}"; print_stats'], capture_output=True, text=True)
    out = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout)
    m = re.search(r"and\s*=\s*(\d+).*?lev\s*=\s*(\d+)", out, re.S)
    return int(m[1]), int(m[2])
