"""ABC post-pass on semantic seeds (kept as separate '+<script>' variants).

polish_front(cands, ...) runs every script on every raw front seed and returns the polished
points that are not dominated by the raw front or by each other (strictly better somewhere).
"""
import re
import subprocess
from pathlib import Path

POLISH = {
    "dc2": "&dc2",
    "dch": "&dch; &if -K 6 -a; &st; &dc2",
    "dch2": "&dch; &if -K 6 -a; &st; &dc2; &dch; &if -K 6 -a; &st; &dc2",
    "syn2": "&syn2",
    "drw": "&put; drw -l; drf -l; drw -l; &get",
    "dc2b": "&dc2; &b -d; &dc2",
}
STATS = re.compile(r"and\s*=\s*(\d+).*?lev\s*=\s*(\d+)", re.S)


def run_script(src, dst, script, timeout=300):
    cmd = f'&r "{src}"; {script}; &w "{dst}"; &ps'
    try:
        r = subprocess.run(["abc", "-q", cmd], capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
    out = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout + r.stderr)
    m = STATS.search(out)
    if not m or not Path(dst).exists():
        return None
    return int(m[1]), int(m[2])


def dominated(pt, pts):
    a, d = pt
    return any(a2 <= a and d2 <= d and (a2, d2) != (a, d) for a2, d2 in pts) or (a, d) in pts


def polish_front(front, outdir, bench, scripts=None):
    """front: [(name, path, ands, lev, sec)] -> [(name+scr, path, ands, lev, sec)] new points."""
    scripts = scripts or list(POLISH)
    raw = [(c[2], c[3]) for c in front]
    found = []
    for name, path, ands, lev, sec in front:
        for s in scripts:
            dst = Path(outdir) / f"{bench}_{name}+{s}.aig"
            st = run_script(path, dst, POLISH[s])
            if st is None:
                continue
            found.append((f"{name}+{s}", dst, st[0], st[1], sec))
    keep = []
    allpts = raw + [(c[2], c[3]) for c in found]
    for c in sorted(found, key=lambda c: (c[3], c[2])):
        pt = (c[2], c[3])
        others = [p for p in allpts if p != pt] + [(k[2], k[3]) for k in keep]
        if dominated(pt, raw) or dominated(pt, [(k[2], k[3]) for k in keep]) or \
                any(a2 <= pt[0] and d2 <= pt[1] and (a2, d2) != pt for a2, d2 in others):
            c[1].unlink(missing_ok=True)
            continue
        keep.append(c)
    return keep


def vbs_max_depth(bench):
    root = Path(__file__).resolve().parent.parent
    for line in open(root / "data/vbs_fronts.tsv"):
        b, *rest = line.split("\t")
        if b == bench:
            return max(int(p.split(":")[0]) for p in rest[0].split())
    return 10 ** 9
