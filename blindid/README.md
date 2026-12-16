# Blind function identification

The original 100 independent runs took only anonymous truth tables as input. The [results](eval/results.tsv) record 97 exact first-pass models. Of those, 96 named or described the algorithm, and ex295 produced an equivalent structural circuit. The first attempts for ex296, ex297 and ex298 were partial. Applying the ex299 cellular automaton at the other widths subsequently solved all 100. See the [experiment report](../experiments/2026-blind-id/REPORT.md).

## Replay from this repository

With the contest truth tables in `data/truth`, run the following from the repository root.

```sh
python3 blindid/verify_results.py
```

Use `--truth DIR` for an alternate truth directory. The verifier checks all 100 [input hashes and mappings](eval/mapping.tsv), counts mismatched output bits on every input, checks the recorded first-pass counts and validates the final [reference functions](../ref/). It needs no model calls, session logs or original worker folders. It rechecks functional results only. Model provenance, timing and descriptive labels are historical records.

The 96 unchanged first-pass programs are in `ref/`. The four different initial answers are preserved in [first_pass/](first_pass/) under their original benchmark numbers. Use the final versions in `ref/` for synthesis.

The original run harness (`README_solo.md`, `run_solo.sh`, `evaluate.py`) is kept for methodology. It depends on the original run layout and logs. The [analysis scripts](crack/) document the shared rule.
