#!/usr/bin/env bash
# Usage: run_solo.sh <parallel> <id>...   — one fresh codex exec (gpt-6.3-astra) per blind id.
set -u
A=$(cd "$(dirname "$0")" && pwd); R=$HOME/blindtt-solo
P=$1; shift
PROMPT='Read README.md in this directory and do the task it describes for table.tt.
Rules:
- Work only inside this directory. Do not read, list or search any file outside it: other directories on this machine contain material that would spoil the blind test. Do not use the web.
- Do not try to look up where this function comes from. Identify it from the truth table itself.
- Choose your own methods. Write any analysis tools you need (Python and numpy are available). Do not print the whole table into your context.
- Use at most 4 CPU cores.
- Status `verified` is allowed only when work/verify.py reports 0 mismatching bits over the full input domain, using a candidate that does not read table.tt. Report family / partial / unknown honestly.
- Make a serious attempt before giving up. Finish by running work/verify.py if a candidate exists.
Final reply: one line with the status, the function and the mismatch count.'
run_one() {
  id=$1; d=$R/$id; [ -f $A/logs/$id.done ] && return 0
  s=$(date +%s)
  timeout 5400 codex exec -m gpt-6.3-astra -c approval_policy="never" -s workspace-write --skip-git-repo-check -C "$d" \
    --json -o $A/logs/$id.last.txt "$PROMPT" > $A/logs/$id.jsonl 2> $A/logs/$id.stderr < /dev/null
  rc=$?; e=$(date +%s)
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "$(hostname)" "$rc" "$s" "$e" >> $A/logs/runs.tsv
  [ $rc -eq 0 ] && touch $A/logs/$id.done
}
export -f run_one; export A R PROMPT
printf '%s\n' "$@" | xargs -P "$P" -I{} bash -c 'run_one {}'
