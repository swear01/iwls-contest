# iwls-contest

Work on the IWLS Programming Contest benchmarks ex200–ex299 (the same 100 truth tables are used
in 2026 and 2027).  The repo is separate from the [AIG](https://github.com/swear01/AIG) GPU
optimizer: that repo stays a general tool, and this repo calls its `aig` binary as one stage.

| Year | Submit | Area | Delay | Score |
|---|---|---|---|---|
| 2026 | AIG | AND nodes | AIG levels | delay by delay against the VBS Pareto set |
| 2027 | BLIF mapped on `iwls27.genlib` (AOI/OAI) | transistors | gate delay D + (fanout − 1), static timing | same as 2026 |

The scoring rule is the same in both years.  At each delay L in the virtual-best (VBS) Pareto set,
a team gets `floor(100 · VBS_area(L) / own best area at delay ≤ L)`, or 0 if it has no point that
fast.  A bench scores the mean over the VBS delays, and the final score is the mean over the
100 benches.  The VBS includes every team, so no score exceeds 100.

## Layout

| Path | What |
|---|---|
| `ref/exNNN.py` | Exact executable model `f(x)` of every benchmark, from blind identification (`blindid/`); `ref/unified_ca.py` for ex295–299 |
| `gen/` | Hand-written, width-parameterized semantic seed generators.  They output AIGs and are shared by both years.  `gen/BRIEF.md` is the contract; `gen/<family>.md` holds the notes |
| `scripts/` | 2026 pipeline (details below) |
| `y2027/` | 2027 cost model and baseline mapping (see `y2027/README.md`) |
| `llm/` | LLM-driven experiments (DeepSeek explorer, DeepSeek seeds) |
| `blindid/` | Blind function identification harness and its results |
| `experiments/` | Reports and score tables of each experiment.  Large AIG/BLIF artifacts are not tracked |
| `tools/fetch_data.sh` | Fetches the contest data into `data/` (untracked) |

The 2026 pipeline in `scripts/`:

| Script | Role |
|---|---|
| `verify_seed.py` | Equivalence gate: ABC `&cec` against the truth table |
| `baseline.py` | Generic ABC seeds |
| `select_seeds.py` | Picks the seeds that go to the GPU stage |
| `polish_compare.py` | GPU stage, using the AIG binary from `$AIG_BIN` |
| `score_all.py`, `joined_score.py` | Scoring against the frozen VBS, and as if we had entered |

## Quick start

```sh
tools/fetch_data.sh                       # data/truth, data/official, data/iwls27.genlib
python3 gen/intarith.py --out seeds/intarith         # regenerate + verify one family
python3 scripts/baseline.py ...                      # generic ABC seeds (see --help)
AIG_BIN=/path/to/aig python3 scripts/polish_compare.py run/sel.tsv run/gpu-x   # GPU stage
python3 scripts/score_all.py && python3 scripts/joined_score.py
python3 y2027/baseline_map.py run/y27 ex257 --aig-dir some/aigs                # 2027 mapping
```

Requirements: Python ≥ 3.10, [ABC](https://github.com/berkeley-abc/abc) on `PATH`, and a CUDA
build of `aig` for the GPU stage.  LLM scripts read `DEEPSEEK_API_KEY` from the environment;
never commit keys.

## 2026 results

The [round 15 experiment](experiments/2026-seed15/README.md) improves 153 depth
targets across 19 benchmarks. Its [verified front](experiments/2026-seed15/final.tsv)
scores 94.792004 on fixed targets and 95.090881 in the 13-team simulation.

### Round 14 baseline

[Round 14](ladder/seed14/README.md) covers all 2,186 frozen depth limits and scores
94.721356 with fixed targets. Rebuilding the common front with our circuits and the
12 published teams gives 95.018585 in a post-contest simulation. We did not submit.

[Wiki](https://github.com/swear01/iwls-contest/wiki) · [Methods for all 100 benchmarks](ladder/METHODS.md) · [ex285–289 study](experiments/2026-butterfly/README.md)

## Early semantic seed comparison (historical)

Scored as if we had entered 2026, with the VBS rebuilt from the frozen VBS plus our points
(`experiments/2026-semantic-seeds/REPORT.md`):

| Arm | Score |
|---|---|
| Generic ABC seeds + GPU | 24.6 |
| Semantic seeds + GPU | 52.8 |
| Union of both | 57.3 |

The early comparison identified two gaps
* depths shallower than our seeds reach (integer, structured logic, ring CA);
* table-core area in the fp16/bf16 unary functions.

First 2027 check: ex257 (6×6 multiplier) mapped on `iwls27.genlib`.

| Mapped from | Transistors | Delay |
|---|---|---|
| Truth table (ABC map) | 18,574 | 174 |
| 2026 semantic seeds | 866 | 83 |
| 2026 semantic seeds | 1,468 | 54 |

So the 2026 structures carry over directly.
