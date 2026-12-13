# iwls-sem — semantic seeds for the 100 IWLS 2026 benchmarks vs the frozen VBS

All 100 truth tables have a known exact function (blind identification, `ref/exNNN.py`).  This
experiment turns that knowledge into hand-written, width-parameterized AIG seed generators, runs
them through our GPU flow, and scores everything against the frozen VBS with the official scorer.

## Method

* **Generators (no LLM, CPU only)**, one per family, written by four Claude workers following
  `BRIEF.md`.
  * `gen/fpunary.py`: bf16/fp16 unary functions, ex200–239.
  * `gen/fp8bin.py`: FP8 binary ops, ex240–249.
  * `gen/intarith.py` and `gen/dotfma.py`: integer arithmetic and dot/FMA, ex250–279.
  * `gen/structured.py`: structured logic, ex280–299.
  * Design notes per family are in `gen/<family>.md`.
  * The shared AIG builder is `gen/aiglib.py`.
* **Equivalence gate.** Every seed passed through `scripts/verify_seed.py`, which runs ABC
  `read_truth; &cec` against the original table and takes AND/level from ABC `print_stats`.
  * All attempts are logged in `seeds/attempts.tsv`; only equivalent seeds are in `seeds/points.tsv`.
  * Result: 2,875 seeds registered, 0 inequivalent.
  * The workers also simulated every seed on the full input domain against `ref/` before submitting.

  | Family | Registered | of which ABC post-pass `+…` |
  |---|---|---|
  | fpunary | 1,775 | 1,417 |
  | fp8bin | 457 | 313 |
  | intarith | 312 | 150 |
  | structured | 282 | 202 |
  | dotfma | 49 | 24 |
* **ABC post-passes.** These may only polish a semantic structure, and they are kept as separate
  variants (src containing `+`).  So "semantic structure only" (sem) and "semantic + ABC polish"
  (semx) are reported separately.
* **GPU stage.** `scripts/polish_compare.py`, using AIG c6bc226 (CUDA-only build) and the GPU lock.
  * Each seed gets six branches (default `--caps vbs6`): a dmin branch
    (`balance; rewrite -d --rounds 0; balance`), plus 5 caps spread evenly over that bench's
    frozen-VBS depths above dmin.  Caps below the seed depth start from the dmin graph.
  * The first run used caps D+{0,2,5,10,20} plus dmin (`--caps plus`, `run/gpu-*`,
    `run/scores*-plus.tsv`).  After the Q2 control, the final run uses `vbs6` (`run/v6-*`).
    The same seeds were used for both.
  * Each branch runs `resyn2rs --max-depth cap` and then `polish --max-depth cap`.
  * Every GPU candidate is re-verified with ABC `&cec`.
* **Budget rule (same for every arm).** Per bench and per arm, the GPU stage gets the best
  raw-score seed plus the smallest-AND seed, if different (`scripts/select_seeds.py`).
  * Caveat: iwls-seed gave 1 seed per arm, so this is 2× its per-arm budget.
* **Scoring.** `scripts/score_all.py` uses the official `per_delay_scores` and `pareto_filter` with
  the frozen `virtual_best_solver.tar.gz`.
  * Per bench: the mean over VBS depths L of `floor(100·VBS_AND(L) / our min AND at depth ≤ L)`.
  * The score is **uncapped**, so a point smaller than VBS scores above 100.
* **Arms.**
  * `abc_raw`: generic ABC seeds (collapse/strash, sop/fx, muxes; `&ttopt` asserts on every table
    in this ABC build).
  * `sem` / `semx`: as defined above.
  * `*_gpu`: the arm's own points plus its GPU branches.
  * `union_gpu`: abc_gpu ∪ semx_gpu.
  * `ds_old` / `ds_gpu`: the iwls-seed DeepSeek frontier (5 benches).

## Headline: score as if we had entered the contest

In the real contest, STEP 3 of the official scorer builds the VBS from the Pareto front of *every*
team's points, including ours.  So no team can score above 100 at any depth, and our own
shallow or small points add new VBS depths.

`scripts/joined_score.py` rebuilds each bench's VBS as `pareto(frozen VBS ∪ our points)` and
then applies the official per-delay rule.  This is the number to quote.

| Category | abc_gpu | semx_gpu | union_gpu |
|---|---|---|---|
| bf16 unary | 35.74 | 47.23 | 50.04 |
| fp16 unary | 32.60 | 47.76 | 52.32 |
| FP8 E4M3 | 10.97 | 55.40 | 57.74 |
| FP8 E5M2 | 15.00 | 41.81 | 44.83 |
| dot/FMA | 12.43 | 42.16 | 47.64 |
| umul | 9.91 | 56.25 | 60.44 |
| smul | 12.25 | 58.59 | 63.09 |
| udiv | 25.69 | 52.10 | 59.14 |
| square | 16.03 | 62.77 | 70.30 |
| isqrt | 33.98 | 51.22 | 54.26 |
| prefix-parity | 4.77 | 63.27 | 63.27 |
| butterfly | 2.93 | 65.84 | 65.84 |
| rot+chi | 39.88 | 96.00 | 96.00 |
| ring CA | 33.98 | 30.50 | 54.64 |
| **ALL (100)** | **24.56** | **52.79** | **57.33** |

The tables below score against the *frozen* VBS without adding our points.  That is why they can
exceed 100.  They are kept for the arm comparisons.

## Results (100 benches, official scorer, frozen VBS)

| Category | abc_raw | abc_gpu | sem_raw | sem_gpu | semx_raw | semx_gpu | union_gpu |
|---|---|---|---|---|---|---|---|
| bf16 unary (ex200–219) | 20.97 | 35.76 | 27.25 | 39.33 | 44.35 | 47.26 | 50.07 |
| fp16 unary (ex220–239) | 20.80 | 32.60 | 30.90 | 40.55 | 45.89 | 48.11 | 52.58 |
| FP8 E4M3 (ex240–244) | 5.04 | 10.97 | 11.90 | 25.07 | 50.74 | 57.90 | 60.00 |
| FP8 E5M2 (ex245–249) | 4.13 | 15.00 | 0.96 | 13.41 | 37.47 | 41.81 | 44.83 |
| dot/FMA (ex250–254) | 4.40 | 12.43 | 26.19 | 37.23 | 32.31 | 42.16 | 47.64 |
| umul (ex255–259) | 4.78 | 9.91 | 52.53 | 56.19 | 53.15 | 56.25 | 60.44 |
| smul (ex260–264) | 7.36 | 12.25 | 56.33 | 58.58 | 56.74 | 58.59 | 63.09 |
| udiv (ex265–269) | 13.58 | 25.69 | 17.85 | 36.15 | 38.40 | 52.27 | 59.28 |
| square (ex270–274) | 10.68 | 16.03 | 56.59 | 62.21 | 59.51 | 62.77 | 70.30 |
| isqrt (ex275–279) | 15.04 | 33.98 | 27.20 | 38.27 | 39.44 | 51.22 | 54.26 |
| prefix-parity (ex280–284) | 1.61 | 4.77 | 40.85 | 54.05 | 55.84 | 61.46 | 61.46 |
| butterfly (ex285–289) | 0.14 | 2.93 | 43.67 | 58.20 | 62.65 | 65.88 | 65.88 |
| rot+chi (ex290–294) | 7.10 | 39.88 | 845.39 | 881.49 | 888.17 | 891.23 | 891.23 |
| ring CA (ex295–299) | 19.43 | 33.98 | 22.33 | 27.78 | 66.58 | 68.76 | 99.40 |
| **ALL (uncapped)** | 13.02 | 24.56 | 71.72 | 83.41 | 90.10 | 94.59 | **99.42** |
| ALL, each bench capped at 100 | 13.02 | 24.56 | 34.45 | 44.33 | 49.80 | 54.04 | **58.71** |
| ALL excluding rot+chi (95 benches) | 13.33 | 23.76 | 31.00 | 41.40 | 48.09 | 52.66 | **57.75** |
| benches ≥ 100 / benches at 0 | 0 / 7 | 0 / 3 | 5 / 9 | 5 / 4 | 6 / 3 | 6 / 2 | 7 / 0 |

Per bench: `run/scores.tsv`; per category: `run/scores-category.tsv` (final, `vbs6` caps).

**`vbs6` vs the old `plus` caps** (same seeds, capped mean):

| Arm | plus | vbs6 | Benches better / worse |
|---|---|---|---|
| abc_gpu | 24.52 | 24.56 | 44 / 24 |
| semx_gpu | 53.74 | 54.04 | 59 / 16 |
| union_gpu | 58.33 | 58.71 | 62 / 24 |

GPU time is the same.

**DeepSeek control** (ex249, 255, 260, 269, 277):

| Arm | Score |
|---|---|
| ds_old | 14.08 |
| ds_gpu | 16.15 |
| abc_gpu | 26.86 |
| semx_gpu | 42.62 |
| union_gpu | 52.38 |

The DeepSeek seed frontier is the weakest arm on every one of the five benches.

**Above-VBS benches (real, not a scoring bug).**
* rot+chi ex290–294 score 419–1241.  The semantic structure is 553–750 AND at depth 13, while
  VBS needs 2,900–9,000 AND at that depth.
* Ring CA: ex299 scores 207 (2,056 AND @112 vs VBS 15,410 @116) and ex297 scores 106.
* The uncapped total is therefore dominated by rot+chi.  Use the capped or "excluding rot+chi"
  rows for a fair comparison.

**GPU cost** (sum of `gpu_seconds`, including engine start and file I/O; `run/*/jobs.tsv`):

| Arm | Seeds | plus, all on RTX 4090 | vbs6 final |
|---|---|---|---|
| ABC | 116 | 204 s | 201 s (4090) |
| Semantic unary | 142 | 214 s | 232 s (4090) |
| Semantic int + fp8 + struct | 216 | 168 s | 160 s (RTX 4070 Ti) |
| DeepSeek | 5 | 4 s | 3 s (4070 Ti) |

The whole GPU stage costs about 10 GPU-minutes.  ABC `&cec` verification of the candidates takes
much longer than the GPU itself.

## Per category: win / tie / loss, and why

**Semantic wins (semx_gpu ≥ 2× abc_gpu):**
* FP8 E4M3 / E5M2, dot/FMA, umul, smul, square, prefix-parity, butterfly, rot+chi.
* Where both arms have a point at the same VBS depth, the semantic point is smaller in 100% of
  pairs in all of these categories (`run/gap-by-category.txt`).
* The structure is the win:
  * multipliers: Dadda/Wallace compression with a prefix final adder;
  * squarers: folded partial products;
  * FP8: normal and underflow paths computed in parallel, which cut the raw depth from about 70 to 33;
  * rot+chi: barrel rotation plus a direct chi;
  * prefix XOR and butterfly networks: a log-depth structure.
* ABC generic seeds start from a flat collapse, so neither ABC nor our GPU can recover these
  structures.

**Semantic wins, but smaller (udiv, isqrt, bf16/fp16 unary):** semx_gpu beats abc_gpu by 1.3–2×.
* Division and isqrt still use 1.3–2× the VBS area.
* The float unary functions are limited by their table cores (see Q1).

**Benches where abc_gpu > semx_gpu (11 of 100):**

| Bench(es) | abc_gpu | semx_gpu | Cause |
|---|---|---|---|
| ex296, ex298 (odd-width CA) | 61, 58 | 0 | VBS stops at depth 27/34; the shallowest semantic seed is at 60/70 |
| ex260 (smul) | 27 | 15 | |
| ex208, ex203, ex223, ex226, ex227, ex207 (fp unary windows / log) | | | Generic collapse is about as good as our window table |
| ex276, ex270 | | | Shallow VBS depths not covered by the semantic seed |

* union_gpu recovers all of these, and no bench scores 0 in the union.

**Semantic vs ABC post-pass.** On the 100-bench mean, sem_raw → semx_raw goes 71.7 → 90.1
(capped 34.5 → 49.8).
* Most of the gain is depth.  The `+dg/+sg/+syn8/+g8` delay passes turn deep but small semantic
  structures into shallower points.
* FP8 is the extreme case: sem_raw 0.96 → semx_raw 37.47 on E5M2.

**GPU stage.** The GPU stage adds +8 to +16 per category on generic ABC seeds.  On semantic
seeds it adds:
* 0–13 on structure-only seeds (sem);
* 1–14 on semx.

Semantic seeds are already near a local optimum, so the GPU mostly fills in nearby depths.

## Research questions (small controls only)

### Q1 — Where does the semantic loss come from?

**The fp16-unary premise is outdated.**
* The early number (semantic 16→21 vs ABC 20.8→32.5) was measured before the fpunary seeds were
  registered.
* With them, fp16 unary is semx_raw 45.9 → semx_gpu 48.0 vs abc_gpu 32.5.
* Ring CA is now 68.5 (semx_gpu), not 0.

Loss decomposition over all (bench, VBS depth) pairs: "miss" means there is no point at depth ≤ L,
and "ratio" is the mean of min(1, VBS/ours) over pairs that do have a point
(`scripts/gap_by_category.py`).

| Category | sem miss | sem ratio | abc miss | abc ratio | sem smaller at same L |
|---|---|---|---|---|---|
| bf16 unary | 13.7% | 0.48 | 9.7% | 0.35 | 362/445 |
| fp16 unary | 10.8% | 0.48 | 5.1% | 0.33 | 351/537 |
| E4M3 | 17.2% | 0.79 | 5.7% | 0.13 | 130/130 |
| E5M2 | 32.4% | 0.59 | 13.5% | 0.16 | 49/50 |
| dot/FMA | 38.5% | 0.59 | 8.8% | 0.13 | 56/56 |
| umul | 32.7% | 0.91 | 32.7% | 0.11 | 31/31 |
| smul | 26.8% | 0.92 | 28.2% | 0.13 | 47/47 |
| udiv | 19.3% | 0.72 | 7.6% | 0.22 | 96/96 |
| square | 24.8% | 0.88 | 10.3% | 0.16 | 88/88 |
| isqrt | 9.4% | 0.63 | 5.2% | 0.32 | 80/87 |
| prefix | 17.7% | 0.75 | 45.2% | 0.09 | 34/34 |
| butterfly | 20.0% | 0.89 | 56.0% | 0.08 | 11/11 |
| rot+chi | 3.2% | 1.00 | 29.0% | 0.69 | 22/22 |
| ring CA | 67.1% | 0.96 | 4.6% | 0.25 | 50/50 |

* **Integer, FP8 and structured lose on depth coverage, not area.**
  * Where a semantic point exists, it is at 0.6–1.0 of VBS area.
  * 17–39% of the VBS depths are shallower than our shallowest point.
* **Float unary loses on area.**
  * The miss rate is only 11–14%, but at the depths we cover we are at about 0.48 of VBS
    (roughly 2× the area).
  * Example ex220 (fp16 sin): VBS goes 9.7k @24 → 2.2k @203.  Our best is 12.0k at every depth
    (ABC 11.6k), so the VBS uses depth to buy 4–5× less area, and we have no deep, small structure.
* **AND breakdown of the fp unary seeds** (`gen/fpunary-breakdown.md`): the area is in the core,
  not in normalization, rounding or special-value muxes.

  | Bench | Seed | Total AND | Core |
  |---|---|---|---|
  | ex220 | window | 12,566 | 12,504 table (99.5%) |
  | ex226 | window | 38,044 | 37,974 table |
  | ex231 (1/x) | small | 997 | T1 377 + T2 83 + corr 308 + adder 171 |
  | ex232 (x²) | small | 784 | squarer 536 + round 149 |
  | ex239 | small | 1,873 | corr 858 + T1 552 + T2 186 + adder 171 |

  * In every case the front-end decode is 0–29 AND, the special-value/exponent table (Fe) 12–69,
    and the final sel-mux 8–56.
  * In the bipartite seeds the largest block is the exact-correction table corr (33–49%), which
    is where VBS saves area.
  * Window tables (sin/tan/exp) are effectively the generic collapse of a smaller domain.
    `+syn` changes their area by ≤ 2% and only lowers depth.
  * What is missing is real range reduction or a polynomial or iterative datapath (deep, small).
* **Ring CA.**
  * ex295/297/299 score 51/106/207 (semx).  Where we have a point we are at 0.96 of VBS area or
    better.
  * The loss is the 67% of VBS depths shallower than our shallowest unrolling.  ex299: VBS has
    points from depth 17; ours start at 84.  ex297: VBS from 15, ours from 73.
  * ex296/298: the deepest VBS point is 27/34, and our shallowest seed is 60/70, so we score 0
    (ABC gets 61/58).
  * VBS has middle and shallow points at 30k → 15k AND, so the VBS front is not the limit.
  * The GPU dmin branch cannot get there: it shortens paths, but it cannot change the round
    structure.
  * **Folding K rounds into one neighbourhood function does not work (follow-up control,
    `seeds/ca2/tmp/blk.py`).**  The block for one interior pair after K rounds, collapsed and
    mapped with ABC delay scripts (best of `sop; fx; dch; if -g` and others):

    | K | Inputs | Best AND | Depth | Levels per round |
    |---|---|---|---|---|
    | 1 | 6 | 41 | 6 | 6 |
    | 2 | 12 | 329 | 11 | 5.5 |
    | 3 | 18 | 3,056 | 16 | 5.3 |

    * The cone grows by about 4 cells per round.  At n = 12–16, K = 3 already covers almost the
      whole ring, and the area grows about 10× per extra round.
    * Levels per round barely move.  The VBS mid-depth points are about 2.4 levels per round
      (ex299: depth 38 for 16 rounds).
    * So VBS does not use a round-unrolled structure.  Its points are whole-function
      decompositions (SOP/BDD-like at depth 14–19).
    * The open question is how to get from those to the middle of the front.  Not pursued here.

### Q2 — Depth coverage: 5 caps vs every VBS depth

Control on square (ex270–274) and rot+chi (ex290–294), using the same 38 seeds as the main run.
* Run on GPU host B (RTX 4070 Ti), so all three modes are timed on the same box.
* `polish_compare.py --caps plus|vbs6|vbs`; scores from `scripts/depthcov_score.py`, saved in
  `run/depthcov-scores.tsv`.
* Each mode is scored as semx_raw + that mode's GPU points.

| Mode | GPU s | Verified points | square mean | rot+chi mean | 10-bench mean (capped) |
|---|---|---|---|---|---|
| none (raw seeds) | 0 | 0 | 59.5 | 888.2 | 77.25 |
| plus: D+{0,2,5,10,20} + dmin | 26 | 456 | 62.3 | 891.2 | 78.64 |
| vbs6: dmin + 5 VBS depths | 26 | 400 | 62.8 | 891.1 | 78.89 |
| vbs: dmin + every VBS depth > dmin | 40 | 890 | 63.2 | 891.2 | 79.10 |

* The full sweep gains **+0.46 capped (+0.9 on square) for 1.5× the GPU time**.  An even spread
  of the same 6 caps over the VBS depths gets half of that gain for free.
* So cap density is **not** the main structural problem.
* The missing depths are *below* the seed's dmin, which no cap above dmin can reach.  Examples:
  * ex270: VBS 9–14, our min 15.
  * ex272: VBS 13–18, our min 19.
  * CA: VBS 15–83, our min 73–84.
* Done: `vbs6` is now the default and the final scores use it (+0.38 capped on union_gpu, same cost).
  The real gain requires shallower seeds, or a GPU pass that trades area for depth below the
  balance limit (depth-constrained restructuring or SAT).

### Q3 — Which representation should the known semantics take?

**Measured here.**
* Structure choice matters more than the script:

  | Measure | fpunary | fp8bin | intarith | structured |
  |---|---|---|---|---|
  | AND spread across structures, same bench (median structure / best) | 1.38 | 1.17 | 1.15 | 1.23 |
  | AND spread across ABC post-scripts, same structure (median worst / best) | 1.09 | 1.54 | 1.10 | 1.10 |

  * Post-scripts mostly move depth.  For FP8, the raw median depth of 70 becomes 24–47.
* RTL → Yosys in one shot loses.  No worker used Yosys; this is a small control, `&cec`-verified,
  in `seeds/yosys/tmp`, not registered:

  | Function | Yosys `synth` | Yosys `-booth` | + ABC `dch; if` or `&deepsyn` | Semantic seed |
  |---|---|---|---|---|
  | 12-bit square (ex272) | 811 @43 | 1,007 @55 | ≥ 669 @47 | 484 @43 |
  | 6×6 umul (ex257) | 242 @27 | 315 @29 | 227 @28 | 222 @23 |

  * Scripts cannot recover the folded squarer that Yosys never emitted.

**Opinion.**
1. **Try (4) first: semantics → depth-oriented skeleton → fixed-depth area minimization with our
   tools.**  It is option (1) used as the skeleton generator, and this experiment already did it
   implicitly: semx + GPU.  Two concrete changes:
   * The generators should expose depth knobs and emit a *ladder* of skeletons spanning
     [VBS min depth, VBS max depth], rather than 2–5 hand-picked variants.  Examples of knobs:
     compressor tree depth, prefix-adder sparsity, CA rounds per stage, mux-tree fan-in.
   * The GPU then minimizes area at each skeleton's depth.
   * Q2 shows this is where the missing points are.
2. **(1) Parameterized structure DSL.**  It is worth it only for families with many benches and a
   clear area/depth knob: multipliers, squarers, dividers, CA unrolling, prefix networks,
   butterflies.  It wins on integer, structured and CA.
3. **(3) Exact decomposition of the table + fixed-depth minimization.**  This is the right tool for
   the float unary *cores*: the core is where 76–99% of the area is, and it is a small derived
   table.  Semantics should choose the decomposition: range reduction, bipartite or multipartite
   splits, which input bits go to which table.
   * Measured: bipartite gives about half the area of a flat table, at twice the depth.
   * `&ttopt` asserts in our ABC build, so this needs a working exact decomposer first.
4. **(2) RTL + synth scripts** should not be the main path (measured loss above).  It is fine for
   quick prototypes.

## Which heuristics worked / did not (from `gen/*.md`)

**Worked:**
* Dadda/Wallace with a prefix adder.
* Folded squarers.
* Parallel normal/underflow paths in FP8.
* Bipartite table cores for 1/x, √x, powers, tanh and sigmoid; exp2/log2 as shift + table.
* Barrel rot + direct chi.
* Log-depth prefix/butterfly networks.
* CA cone sharing.
* Delay-oriented ABC post-passes (`+dg/+sg/+syn8/+g8`), which raised FP8 scores 2–4×.

**Did not work:**
* Large flat tables (same as collapse).
* Window tables for sin/tan/exp/exp10 (≈ generic).
* Arithmetic exponent paths for pow.
* `logf`.
* `&deepsyn` on fp16 cores (too slow).
* Restoring division at the VBS area (it still uses 1.3–2× the VBS area).

**Open weak spots:**
* ex275 isqrt (ABC 0 / sem low).
* ex245 FP8 add.
* ex243: no point at depth ≤ 28.
* Hypot don't-cares are unused.
* Shallow CA unrolling (ex296/298).
* Range reduction for fp sin/tan/exp.

## Files

* `gen/`: generators and notes.  `seeds/<family>/`: seed AIGs.  `seeds/attempts.tsv`,
  `seeds/points.tsv`: equivalence records.
* `run/abc/`: ABC baseline.  `run/sel-*.tsv`: GPU selections.  `run/gpu-*/`: GPU frontiers
  (`jobs.tsv`, `checks.tsv`, `<arm>/points.tsv`).
* `run/depthcov-*`: the Q2 control.
* `run/scores.tsv`, `run/scores-category.tsv`, `run/gap-by-category.txt`, `run/depthcov-scores.tsv`.
* `scripts/`: verify_seed, select_seeds, polish_compare (with `--caps`), score_all,
  gap_by_category, depthcov_score.
