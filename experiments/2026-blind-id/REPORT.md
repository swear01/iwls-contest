# IWLS 2026 blind function identification: one gpt-6.3-astra session per benchmark

Date: 2026-12-12, from 10:59 to 11:37.

## Setup

- **Inputs.** All 100 contest truth tables were shuffled and renamed `f001`–`f100`. Each one sits alone in its own directory, `~/blindtt-solo/fNNN/`, which holds only two files:
  - `table.tt`, read-only and byte-identical to the original (the sha256 is checked);
  - the neutral `README.md`, which is a copy of `README_solo.md`. It states only the bit order.
  - The mapping back to the original names is kept on the evaluation side, in `eval/mapping.tsv`.
- **Sessions.** Each benchmark ran in its own fresh `codex exec -m gpt-6.3-astra` with the `workspace-write` sandbox, no approvals, at most 4 cores and a 90-minute limit. The script is `run_solo.sh`.
  - No session saw another benchmark, this conversation, the contest material, VBS, other teams' material, RTLREX, earlier DeepSeek results or any answer.
  - The runs used GPU host A (66 benchmarks, 8 in parallel) and GPU host B (34 benchmarks, 4 in parallel).
- **Shared-context trial (not counted).** An earlier trial handled all 100 benchmarks in one session. It is stored in `trial-shared-context/` for reference only.

## Results (independent evaluation: `evaluate.py` → `eval/results.tsv`, `eval/summary.txt`)

| | count |
|---|---:|
| Benchmarks processed (unique anonymous IDs) | 100/100 |
| Actual model `gpt-6.3-astra` in every Codex rollout | 100/100 |
| Runs finished with exit 0 within the limit | 100/100 |
| **Verified bit-exact over the full input domain, with a named or algorithmic description** | **96** |
| Verified bit-exact, but only as a structural circuit with no named function (ex295) | 1 |
| Partial: invariants found, 18–32 % of output bits mismatch (ex296, ex297, ex298) | 3 |
| Unknown | 0 |

Independent checks:
- The evaluator re-ran each `candidate.py` in an isolated interpreter with file opening disabled and compared it against the **original** contest tables. Every self-reported `verified` reproduced with 0 mismatching bits.
- No candidate replays the table. The largest candidate is 19 KB (ex295) and the rest are at most 3.3 KB, and none contains long literals or file I/O.
- The commands every session ran were scanned for paths outside its own directory. All 7 hits were false positives: `../table.tt` read from inside `work/`, and `cd work && cd ..`. No session touched the contest, the mapping or other benchmarks.

### What was identified

- **ex200–ex239** (bfloat16 and binary16 unary functions): all 40 verified.
  - The functions are exp, exp2, exp10, ln, log2, log10, sin, tan, sinh, tanh, sigmoid, 1/x, x², √x, 1/x², 1/√x, x³, ∛x, x⁻³ and 1/∛x.
  - The special-value rules were pinned down too: NaN canonicalization, subnormal flushing, and rounding through binary32.
- **ex240–ex249** (FP8 E4M3FN and E5M2, two operands): add, mul, div, fmod and hypot, all verified. Saturation, NaN, finite-only and subnormal behaviour were identified as well.
- **ex250–ex254**: verified.
  - ex250, ex251: FP4/sign-magnitude dot products into FP8.
  - ex252, ex253: uint2 dot product and sum, encoded as FP8.
  - ex254: FP4·FP4 + FP8 FMA.
- **ex255–ex279** (integers): all 25 verified. These are unsigned and signed multiplication, division, square and isqrt at several widths.
- **ex280–ex294** (structured logic): all 15 verified with an algorithmic description.
  - ex280–ex284: prefix-parity-controlled selection or reflection followed by majority.
  - ex285–ex289: data-controlled butterfly shuffles.
  - ex290–ex294: data-dependent rotations followed by a cyclic chi.
- **ex299**: a 16-round XOR-AND cellular automaton with input-controlled pair sorting, verified.
- **Not fully identified.**
  - ex295: rotation-equivariant six-cell map. The candidate is exact, but it is an ANF that uses the symmetry; no compact rule was found.
  - ex296, ex297 and ex298: two-bit cell maps or recurrences. Only invariants were found.

### Methods the sessions used

The descriptions come from each `work/NOTES.md`.

- **Word grouping and format probing.** The sessions tested bit-field splits such as 1/8/7, 1/5/10, E4M3 and E5M2, decoded the inputs and compared the result against libm, rounded through binary32 or binary64. Special values were then settled from the residual mismatches.
- **Integer relation tests.** They checked candidate arithmetic relations on operand splits (`a*b`, `a//b`, `isqrt`, signed variants) over the full domain.
- **Structural analysis for the structured-logic benchmarks.** They looked at:
  - support and sensitivity;
  - rotation equivariance;
  - Hamming-weight preservation, which pointed to permutation networks;
  - prefix parity;
  - ANF and degree analysis.
  They then fitted parametric circuits and checked them exactly.

## Time and resources

- Per benchmark: 42 s to 1,553 s. The sum is 14,045 s, and the wall time was 38 minutes.
  - Arithmetic benchmarks took about 1 minute each.
  - Structured logic took 2–26 minutes.
- Costs: Codex subscription. No per-token cost was recorded.

## Caveats

- **Blindness depends on instructions and the log audit.** The sandbox does not block reads, and the audit found no outside access. Even so, memorized prior knowledge of the public contest cannot be ruled out. Every claim is, however, backed by an exact executable candidate.
- **"Verified" means bit-exact over the full domain against the original table.** It is not an ABC `&cec`. These are functional models, not AIGs.

## Files (`experiments (iwls-astra)/`)

- `README_solo.md`, `run_solo.sh`, `evaluate.py`: the harness. Rerun the evaluation with `python3 evaluate.py`.
- `eval/mapping.tsv`: blind ID to original name and sha256.
- `eval/shards.txt`: the abandoned shard plan.
- `eval/results.tsv`, `eval/summary.txt`: the per-benchmark evaluation, including the model, time and evidence.
- `logs/fNNN.jsonl`, `.last.txt`, `.stderr`, `runs.tsv`: the exec logs. Rollouts are in `~/.codex/sessions/2026/12/12/`, matched by `thread`.
- `~/blindtt-solo/fNNN/work/`: each session's `result.tsv`, `candidate.py`, `verify.py`, `NOTES.md` and analysis tools.
- `trial-shared-context/`: the abandoned single-session trial, kept as a log only.

## Follow-up (main session, not blind): ex295–ex298 solved

- **How.** The fix came from knowing that structured logic comes in groups of five benchmarks with widths 12–16. The isolated sessions could not use this, because each saw a single table.
  - I generalized the ex299 rule, found blind by Astra, to width n with n rounds.
  - For odd n, the unpaired top bit takes part in `m` and is cleared each round.
- **Result.** The unified rule in `crack/unified.py` matches ex295–ex299 with 0 mismatching bits over the full domain. Every benchmark now has an exact high-level description: 100/100, 96 blind plus 4 via this cross-benchmark step.
- **Why the blind sessions missed it.**
  - ex295 and ex297 (even widths): the sessions found the ring symmetry but never tried "many rounds of a CA plus control by the original input". ex295 settled for an exact ANF instead.
  - ex296 and ex298 (odd widths): the unpaired zero top bit broke the pair-ring symmetry the sessions relied on.
