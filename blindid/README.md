# Blind function identification

One agent session per truth table identified the function without the benchmark descriptions.
* Result: 97/100 bit-exact on the first pass.
* ex295–298 were then recognized as the ex299 rule at other widths, giving 100/100.
* The identified models are in `../ref/`, and the full report is in
  `../experiments/2026-blind-id/REPORT.md`.

| File | What |
|---|---|
| `evaluate.py` | Checks a candidate `f(x)` bit-exactly against the truth table |
| `run_solo.sh` | One session per table |
| `eval/mapping.tsv`, `eval/results.tsv` | Shard mapping and per-table results |
| `crack/` | Helper analyses (CA rule) |
