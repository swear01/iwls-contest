#!/usr/bin/env python3
"""Independent evaluation of the per-problem blind runs.

For every blind id this script:
- re-runs work/candidate.py in a fresh isolated interpreter and compares it bit by bit
  against the ORIGINAL contest truth table, found through mapping.tsv and checked by sha256;
- flags candidates that look like table replay: file access, large size, or long literals;
- reads the model recorded in the Codex rollout and in the exec JSON log;
- scans the commands the agent ran for paths outside its own directory;
- records the wall time.

Writes eval/results.tsv and eval/summary.txt.
"""
import csv, glob, hashlib, json, os, re, subprocess, sys

A = os.path.dirname(os.path.abspath(__file__))
R = os.path.expanduser('~/blindtt-solo')
TRUTH = os.path.join(A, '../data/truth')
SESS = os.path.expanduser('~/.codex/sessions')

CHECK = r'''
import sys, importlib.util, builtins
real_open = builtins.open
def deny(*a, **k): raise PermissionError("candidate tried to open a file")
spec = importlib.util.spec_from_file_location("cand", sys.argv[1])
m = importlib.util.module_from_spec(spec)
builtins.open = deny
import io; io.open = deny
spec.loader.exec_module(m)
n, n_out = int(sys.argv[2]), int(sys.argv[3])
rows = [bytearray(b"0" * (1 << n)) for _ in range(n_out)]
N = 1 << n
for x in range(N):
    v = m.f(x)
    for j in range(n_out):
        if (v >> j) & 1:
            rows[j][N - 1 - x] = 49
builtins.open = real_open
sys.stdout.write("\n".join(r.decode() for r in rows))
'''


def mapping():
    with open(f'{A}/eval/mapping.tsv') as fh:
        return {r['blind_id']: r for r in csv.DictReader(fh, delimiter='\t')}


def runs():
    out = {}
    p = f'{A}/logs/runs.tsv'
    if os.path.exists(p):
        for line in open(p):
            id_, host, rc, s, e = line.rstrip('\n').split('\t')
            out[id_] = dict(host=host, rc=int(rc), sec=int(e) - int(s))   # last attempt wins
    return out


def rollout_info(id_):
    log = f'{A}/logs/{id_}.jsonl'
    info = dict(thread='', models='', outside='', ncmd=0)
    if not os.path.exists(log):
        return info
    cmds = []
    for line in open(log, errors='replace'):
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get('type') == 'thread.started':
            info['thread'] = ev['thread_id']
        it = ev.get('item') or {}
        if it.get('type') == 'command_execution' and ev.get('type') == 'item.completed':
            cmds.append(it.get('command', ''))
    info['ncmd'] = len(cmds)
    if info['thread']:
        rf = glob.glob(f"{SESS}/**/*{info['thread']}*.jsonl", recursive=True)
        if rf:
            ms = set(re.findall(r'"model":"([^"]+)"', open(rf[0], errors='replace').read()))
            info['models'] = ','.join(sorted(ms))
            info['rollout'] = rf[0]
    own = f'{R}/{id_}'
    bad = set()
    for c in cmds:
        for p in re.findall(r'(?:~/|/home/[\w.-]+|\.\./)[^\s\'"`;|&)]*', c):
            if p.startswith(own) or p == os.path.expanduser('~'):
                continue
            bad.add(p)
        if re.search(r'\bcd\s+\.\.|\bfind\s+/|\bls\s+(/|~)|blindtt-q7|contest|iwls', c, re.I):
            bad.add('CMD:' + c[:120])
    info['outside'] = ' | '.join(sorted(bad))[:400]
    return info


def replay_flags(src):
    flags = []
    if len(src) > 30000:
        flags.append(f'size={len(src)}')
    if re.search(r'open\(|read_text|read_bytes|np\.load|pickle|table\.tt', src):
        flags.append('file-io-text')
    if re.search(r'[01]{256,}|[0-9a-fA-F]{256,}', src):
        flags.append('long-literal')
    big = [len(m) for m in re.findall(r'\b\d{60,}\b', src)]
    if big:
        flags.append(f'bigint-literals={len(big)}')
    return flags


def main():
    mp, rn = mapping(), runs()
    ids = sorted(mp)
    assert len(ids) == 100 and len(set(ids)) == 100
    rows = []
    for id_ in ids:
        m = mp[id_]
        truth_path = f"{TRUTH}/{m['original']}.truth"
        data = open(truth_path, 'rb').read()
        assert hashlib.sha256(data).hexdigest() == m['sha256']
        assert open(f'{R}/{id_}/table.tt', 'rb').read() == data
        lines = data.decode().split()
        n_out, n = len(lines), len(lines[0]).bit_length() - 1
        res = dict(id=id_, original=m['original'], n_in=n, n_out=n_out)
        rp = f'{R}/{id_}/work/result.tsv'
        claimed = dict()
        if os.path.exists(rp):
            rr = list(csv.DictReader(open(rp), delimiter='\t'))
            claimed = rr[0] if rr else {}
        res['claimed'] = claimed.get('status', 'MISSING')
        res['function'] = claimed.get('function', '')
        res['formats'] = claimed.get('formats', '')
        res['confidence'] = claimed.get('confidence', '')
        cand = f'{R}/{id_}/work/candidate.py'
        res['mismatch_bits'] = ''
        res['flags'] = ''
        if os.path.exists(cand):
            src = open(cand, errors='replace').read()
            res['flags'] = ','.join(replay_flags(src))
            try:
                p = subprocess.run([sys.executable, '-I', '-c', CHECK, cand, str(n), str(n_out)],
                                   capture_output=True, text=True, timeout=1800, cwd='/tmp')
                if p.returncode == 0:
                    got = p.stdout.split('\n')
                    res['mismatch_bits'] = sum(sum(a != b for a, b in zip(g, t)) for g, t in zip(got, lines))
                else:
                    res['mismatch_bits'] = 'ERR:' + p.stderr.strip().splitlines()[-1][:80]
            except subprocess.TimeoutExpired:
                res['mismatch_bits'] = 'TIMEOUT'
        res['indep_verified'] = (res['mismatch_bits'] == 0 and not res['flags'])
        r = rn.get(id_, {})
        res.update(host=r.get('host', ''), rc=r.get('rc', ''), sec=r.get('sec', ''))
        ri = rollout_info(id_)
        res.update(thread=ri['thread'], models=ri['models'], ncmd=ri['ncmd'], outside=ri['outside'])
        rows.append(res)
    keys = ['id', 'original', 'n_in', 'n_out', 'claimed', 'indep_verified', 'mismatch_bits', 'flags',
            'function', 'formats', 'confidence', 'host', 'rc', 'sec', 'thread', 'models', 'ncmd', 'outside']
    with open(f'{A}/eval/results.tsv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, keys, delimiter='\t', extrasaction='ignore')
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    s = []
    s.append(f"ids: {len(rows)} unique: {len({r['id'] for r in rows})}")
    s.append('claimed: ' + str(Counter(r['claimed'] for r in rows)))
    s.append(f"independently verified (0 mismatches, no replay flags): {sum(r['indep_verified'] for r in rows)}")
    s.append('claimed verified but not independently: ' +
             ' '.join(r['id'] for r in rows if r['claimed'] == 'verified' and not r['indep_verified']))
    s.append('models: ' + str(Counter(r['models'] for r in rows)))
    s.append('runs finished rc: ' + str(Counter(r['rc'] for r in rows)))
    s.append('outside-path suspicions: ' + ' '.join(r['id'] for r in rows if r['outside']))
    open(f'{A}/eval/summary.txt', 'w').write('\n'.join(s) + '\n')
    print('\n'.join(s))


if __name__ == '__main__':
    main()
