# Unsigned division families (ex265–269)

Inputs: A in the low n bits, B in the high n. Outputs are quotient bits, LSB first; B=0 gives all ones.
For B>0, `q[j] = floor((A >> j)/B) & 1`, and the comparison `A >> j < B` frees every lower output.
Every point below is `scripts/register.py`-verified (`&cec -t` against the full truth table, size from
ABC `print_stats`). "Before" is the live `fam_gap.py` baseline at task entry: it already contained the
`fam/isop` and `fam/udiv_search` points (ex265 d=7, ex269 d=14), so scores start higher than `gaps.tsv`.

| bench | n | score before → after | dmin before → after | depth coverage | filled / improved |
|---|---|---|---|---|---|
| ex265 | 4 | 75.00 → 75.00 | 7 → 7 | 5/6 → 5/6 | nothing on the front (it is all pre-existing `udiv_search`); L=6 still missing (floor) |
| ex266 | 5 | 55.25 → 65.00 | 9 → 9 | 11/12 → 11/12 | L=9 341→119, L=10..15 173→118 (all ≥50 now) |
| ex267 | 6 | 64.95 → 73.81 | 11 → 10 | 20/21 → 21/21 | **new L=10 (351)**; L=11..16 954→291 (all ≥50 now) |
| ex268 | 7 | 61.97 → 69.97 | 13 → 12 | 29/30 → 30/30 | **new L=12 (919)**; L=13..19 2498→688 |
| ex269 | 8 | 76.60 → 83.74 | 14 → 14 | 50/50 → 50/50 | L=14 6331→2241, L=15..21 2718→1823, L=22 933→790 |

Five-bench mean 66.75 → 73.50 (CPU-only round ended at 72.21: 75.00/63.42/72.48/67.67/82.46; the GPU
round added 63.42→65.00, 72.48→73.81, 67.67→69.97, 82.46→83.74). 523 points registered in total
(`fam/udiv-*` in `ladder/ex26{5..9}/points.tsv`): 203 from the CPU round and 320 GPU candidates, all
`&cec`-equivalent. ~420 generated variants × 8 ABC recipes were screened. Every *covered* VBS depth now
scores ≥50 (ex267 min 55, ex268 51, ex269 52; ex268 L=12 went 41→51); the only zeros left are the two
depths no family reaches, ex265 L=6 and ex266 L=8.

## Families (`gen/families/`)

* `udiv_digit.py` — serial digit recurrence: restoring, sign-driven non-restoring, and a restoring
  variant that updates `r_i ^= take & (b_i ^ borrow_i)` instead of a mux; ripple/prefix/flat borrow
  chains and adder choice. Also parallel radix 2^k (k=2..4, first-digit width, precomputed multiples or
  per-digit bit heaps). Compact and deep: best 93 AND @7 (n=4), 315 @9 (n=5), 192 @43 (n=6). Fills the
  small-area tail of the front (e.g. ex268 195 AND @60, ex267 138 @45) but never the shallow band.
* `udiv_table.py` — shallow cofactor tables: one-hot leading-one split on B (or on A), quotient-parity
  ISOP per cofactor with polarity and variable-order choice, direct (flat) or factored products,
  arrival-balanced AND/OR trees. This is the workhorse of the shallow end: 73 AND @7 (n=4), 208 @9
  (n=5), 3819 @16 (n=8).
* `udiv_rect.py` — multi-valued cube covers: products over pairs of inputs (cross-bit compare pairs,
  shifted pairs, adjacent same-word pairs), expanded greedily by coverage per timing weight, then
  irredundant pruning. Beats the plain ISOP on n=4/5 (74 @7, 204 @9) but loses above n=6.
* `udiv_patch.py` — comparator with exception tables, `q[j] = GE(A>>j,B) & !even_nonzero_quotient`,
  exceptions excluding B=0. `guard` gates the exception by `GE(A>>(j+1),B)` so all smaller dividends
  become unobservable (this is what reaches d=10/12); `micro` tries exact depth-3 formulas for the
  ≤6-input exception cofactors; `coopt` lets the first comparator reject some even quotients and
  re-minimizes the exception. All care sets are internal to the generated circuit; the primary I/O
  truth stays fully specified.
* `udiv_bucket.py` — the guard refined into power-of-two quotient ranges ([1,2), (2,4), (4,8), ...), each
  with its own shifted-A comparison and small exception table; range selectors are shared across
  outputs. `mul3` replaces the (2,4) table with the sign of `A-B-2B` from a carry-save bit heap.
* `udiv_interval.py` — parallel interval control: for large B, `OR_d [d*B*2^j <= A < (d+1)*B*2^j]` over odd
  d, with exact fixed-B tables for small B (cutoff, constant-product overflow test, comparator,
  emission shape). Roughly logarithmic depth with a shared threshold tree; useful at mid depth (ex269
  1985 @22, ex268 964 @18) but not at the shallow end.
* `udiv_resub.py` — depth-constrained resubstitution from already registered seeds with node
  observability care, and two-operand (then three-operand for n≤5) replacement.
* `udiv_micro.py` — support of `micro`: enumerates depth-1/2/3 formulas once per input count.
* `udiv_sweep.py` — the driver: raw grids, optional shortlist by raw depth/area, batched ABC polish
  (`g4/g6/g8/dg10/cg8/rs/sop32/rw/dch/syn8/dc2`), family-frontier selection and registration.
  `tune` re-polishes the current registered frontier (`fam/udiv-tune:*`).
* `udiv_gpu_import.py` — collects a GPU run: re-`&cec`s every candidate of a `polish_compare` output
  directory and appends the equivalent ones as `fam/udiv-gpu:<run>/<tag>/<branch>`.

## What moved depth

* The shallow band is one comparator plus a small care-table. `collapse; strash; &get; &if -g -K K -C 100;
  &sopb; &put` on the whole function (knob `fam/udiv-table:collapse-ifgK`) already gives 48/89/89 AND at
  d=7 for n=4 and 295 at d=9 for n=5; the structured comparator+exception versions are 2.4–3x smaller at
  the same depth.
* Two extra levels of the front came from *moving the care set into the comparator*: `guard` and
  `bucket` push one output's exception logic below another output's comparison, which is legal because
  the quotient is monotone in A. That bought ex267 d=10 (381 AND) and ex268 d=12 (1014 AND); the naive
  versions were 402 @10 and 1143 @12, and ABC polish (`cg8`, `rs`, `sop32`) then took 10–20% more.
* GPU polish takes another 5–15% of area at the same depth on these seeds, and one extra level on the
  deep side of the seed (`resyn2rs --max-depth` + `polish`). See the GPU section below.

## Failures and measured floors

* **ex265 L=6 and ex266 L=8 are still missing.** This is the two-level floor, not a knob: the
  Minato–Morreale ISOP Kraft bound is 2^7 / 2^9 for the critical output, and *every* family above (≈420
  generated variants plus 8 ABC recipes each, all `&cec`-checked) bottoms out at d=7 / d=9. The VBS AIGs
  at these depths (48/95 AND) have no pure-A, pure-B or level-uniform structure, and BDD factoring of
  those outputs is 8/10 levels deep, so neither mux-BDD nor Shannon-style factoring helps.
* The `micro` (exact depth-3 formula) and `coopt` knobs gave nothing: for n=4/5 the exception cofactors
  are already at their formula bound once the comparator guard is applied.
* `udiv_interval` degrades above the cutoff: the shared-threshold tree is 2–4 levels deeper than the
  per-output comparator at the same area for n≥6, so it only contributes mid-depth points.
* `udiv_rect` does not scale: at n=7/8 the pair-expanded covers are 1623–5400 AND, worse than the plain
  ISOP at the same depth.
* Serial/radix families cannot approach the shallow band at all (best 10–25 levels above VBS dmin); they
  do supply the small-area tail (`fam/udiv-radix:k2-first2-ripple-pre-dc2` 412 AND @43 for n=8).
* `udiv_search` (pre-existing ABC random walk) already sat at the 45 AND @7 / 335-search frontier for
  n=4; re-polishing it through `tune` did not move it, and the GPU round did not move it either (VBS@7
  is 41 AND, so ex265 L=7 stays at 91). ex265 is the one bench where none of my families reaches the
  front: the pre-existing front (45@7 … 39@15) is smaller than my best shallow point (48 AND @7).

## GPU round (corrected)

The first round of this task reported "GPU polish not run: this host has no GPU". That was **wrong**:
athena has an RTX 4090 (24564 MiB, driver 620.70.10, CUDA 13.5) and a CUDA build of the engine at
`$HOME/AIG/build/aig` (`ldd` shows `libcudart.so.13`), it is just not on `PATH`. `polish_compare.py`
uses `DEFAULT_AIG = $AIG_BIN or "aig"`, so without `AIG_BIN` it dies with `[Errno 2] ... PosixPath('aig')`
and `jobs.tsv` records `gpu_error`; there is no "non-GPU host" check in the script (that message came
from the copy under `iwls-sem/scripts/`, which does have a hostname guard).

Correct invocation (the script takes the `/tmp/aig-ge-gpu.lock` itself):

```bash
cd ~/aig-round6/iwls-ladder
export AIG_BIN=$HOME/AIG/build/aig
python3 ~/iwls-contest/scripts/polish_compare.py run/gpu-udiv/seeds.tsv run/gpu-udiv/plus --caps plus
python3 ~/iwls-contest/scripts/polish_compare.py run/gpu-udiv/seeds.tsv run/gpu-udiv/vbs6 --caps vbs6
python3 gen/families/udiv_gpu_import.py run/gpu-udiv/plus run/gpu-udiv/vbs6
```

Seeds: 14 (2–4 per bench) taken from the CPU-round front — shallow pair plus one mid-depth point, e.g.
ex266 `udiv_tune_tune_resub_guard_s1-msb-fact-mux0-dg10-dc2-rs-cg8` (119@9) and
`udiv_restore_restorez-ripple-dc2` (90@32). Both cap sets: `plus` (seed depth + {0,2,5,10,20} and dmin)
and `vbs6` (dmin + 5 VBS depths). Cost: 44 s wall for both runs (GPU 14.3 s + 13.7 s, ABC re-check 8 s),
168 + 152 candidates, all `ok` in `checks.tsv` and 320/320 re-verified `&cec` by `udiv_gpu_import.py`. Gains: ex269 2424→2241 @14,
ex267 381→351 @10 (and 350@11, 339@15 in the parent's probe), ex268 1014→919 @12, ex266 123→119 @9; the
mid/deep tails moved 5–15% too (ex269 2057→1840 @15, ex268 826→740 @13). `plus` and `vbs6` produce
different cap sets, so both are kept; the union is what is registered.

## Frontier (registered points only)

Generated with `python3 ~/aig-round6/iwls-ladder/scripts/front_report.py ex265 ex266 ex267 ex268 ex269`
(read-only over `ladder/ex26{5..9}/points.tsv`, plus the verified iwls-sem seeds it already included).

### ex265

score 75.00 · VBS depths 6 · covered 5 · front steps 5 · min depth 7 (45 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 7 | 45 | `fam/udiv_search:front` | `s1_1486.aig` |
| 8 | 43 | `fam/udiv_search:front` | `s1_1000.aig` |
| 11 | 42 | `fam/udiv_search:front` | `s1_170.aig` |
| 14 | 40 | `fam/udiv_search:front` | `s1_109.aig` |
| 15 | 39 | `fam/udiv_search:front` | `s1_85.aig` |

### ex266

score 65.00 · VBS depths 12 · covered 11 · front steps 5 · min depth 9 (119 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 119 | `fam/udiv-gpu:gpu-udiv/s0/dmin_polish` | `dmin_polish.aig` |
| 10 | 118 | `fam/udiv-gpu:gpu-udiv/s0/d12_polish` | `d12_polish.aig` |
| 16 | 100 | `small/dmin_polish` | `dmin_polish.aig` |
| 19 | 97 | `small/plus0_polish` | `plus0_polish.aig` |
| 30 | 87 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |

### ex267

score 73.81 · VBS depths 21 · covered 21 · front steps 18 · min depth 10 (351 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 351 | `fam/udiv-gpu:gpu-udiv/s0/plus0_polish` | `plus0_polish.aig` |
| 11 | 303 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 12 | 298 | `fam/udiv-gpu:gpu-udiv/s1/d12_polish` | `d12_polish.aig` |
| 13 | 295 | `fam/udiv-gpu:gpu-udiv/s1/plus2_polish` | `plus2_polish.aig` |
| 15 | 291 | `fam/udiv-gpu:gpu-udiv/s1/plus10_polish` | `plus10_polish.aig` |
| 17 | 210 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 197 | `best/d18_polish` | `d18_polish.aig` |
| 21 | 180 | `fam/udiv-gpu:gpu-udiv/s2/dmin_polish` | `dmin_polish.aig` |
| 22 | 177 | `fam/udiv-gpu:gpu-udiv/s2/plus0_polish` | `plus0_polish.aig` |
| 23 | 173 | `best/plus0_polish` | `plus0_polish.aig` |
| 24 | 170 | `best/d29_polish` | `d29_polish.aig` |
| 28 | 165 | `best/plus0_polish` | `plus0_polish.aig` |
| 29 | 162 | `small/d29_polish` | `d29_polish.aig` |
| 31 | 155 | `small/d31_polish` | `d31_polish.aig` |
| 32 | 145 | `small/d33_sweep` | `d33_sweep.aig` |
| 33 | 137 | `small/d33_polish` | `d33_polish.aig` |
| 38 | 132 | `small/plus0_polish` | `plus0_polish.aig` |
| 40 | 130 | `small/plus0_polish` | `plus0_polish.aig` |

### ex268

score 69.97 · VBS depths 30 · covered 30 · front steps 17 · min depth 12 (919 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 919 | `fam/udiv-gpu:gpu-udiv/s0/plus0_polish` | `plus0_polish.aig` |
| 13 | 740 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 14 | 714 | `fam/udiv-gpu:gpu-udiv/s1/d14_polish` | `d14_polish.aig` |
| 15 | 713 | `fam/udiv-gpu:gpu-udiv/s1/plus2_polish` | `plus2_polish.aig` |
| 18 | 701 | `fam/udiv-gpu:gpu-udiv/s1/plus5_polish` | `plus5_polish.aig` |
| 19 | 688 | `fam/udiv-gpu:gpu-udiv/s1/d24_polish` | `d24_polish.aig` |
| 20 | 603 | `intarith/radix16-pre-arrc2+dch2` | `ex268_radix16-pre-arrc2+dch2.aig` |
| 21 | 417 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 407 | `best/d22_polish` | `d22_polish.aig` |
| 25 | 385 | `best/plus0_polish` | `plus0_polish.aig` |
| 27 | 283 | `fam/udiv-gpu:gpu-udiv/s2/dmin_polish` | `dmin_polish.aig` |
| 32 | 262 | `fam/udiv-gpu:gpu-udiv/s2/d32_polish` | `d32_polish.aig` |
| 44 | 214 | `small/d44_polish` | `d44_polish.aig` |
| 49 | 201 | `small/d49_polish` | `d49_polish.aig` |
| 50 | 200 | `small/d52_sweep` | `d52_sweep.aig` |
| 52 | 194 | `small/d52_polish` | `d52_polish.aig` |
| 57 | 185 | `intarith/restore-hyb6-bk-area+dch` | `ex268_restore-hyb6-bk-area+dch.aig` |

### ex269

score 83.74 · VBS depths 50 · covered 50 · front steps 29 · min depth 14 (2241 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2241 | `fam/udiv-gpu:gpu-udiv/s0/dmin_polish` | `dmin_polish.aig` |
| 15 | 1840 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 16 | 1836 | `fam/udiv-gpu:gpu-udiv/s1/d16_polish` | `d16_polish.aig` |
| 17 | 1833 | `fam/udiv-gpu:gpu-udiv/s1/plus2_polish` | `plus2_polish.aig` |
| 20 | 1824 | `fam/udiv-gpu:gpu-udiv/s1/plus5_polish` | `plus5_polish.aig` |
| 21 | 1823 | `fam/udiv-gpu:gpu-udiv/s1/plus10_polish` | `plus10_polish.aig` |
| 22 | 790 | `fam/udiv-radix:k3-first2-arrc0-pre-cg8` | `udiv_radix_k3-first2-arrc0-pre-cg8.aig` |
| 26 | 696 | `fam/udiv-radix:k2-first2-sklansky-pre-cg8` | `udiv_radix_k2-first2-sklansky-pre-cg8.aig` |
| 27 | 460 | `fam/udiv-gpu:gpu-udiv/s2/dmin_polish` | `dmin_polish.aig` |
| 28 | 427 | `best/dmin_polish` | `dmin_polish.aig` |
| 29 | 408 | `best/d29_polish` | `d29_polish.aig` |
| 32 | 400 | `fam/udiv-gpu:gpu-udiv/s2/plus5_polish` | `plus5_polish.aig` |
| 33 | 393 | `best/d33_polish` | `d33_polish.aig` |
| 36 | 392 | `fam/udiv-gpu:gpu-udiv/s2/d76_sweep` | `d76_sweep.aig` |
| 37 | 360 | `fam/udiv-gpu:gpu-udiv/s2/plus10_polish` | `plus10_polish.aig` |
| 38 | 357 | `fam/udiv-gpu:gpu-udiv/s2/plus20_polish` | `plus20_polish.aig` |
| 39 | 355 | `best/d39_polish` | `d39_polish.aig` |
| 40 | 353 | `best/plus0_polish` | `plus0_polish.aig` |
| 41 | 349 | `best/d76_polish` | `d76_polish.aig` |
| 48 | 348 | `small/d48_polish` | `d48_polish.aig` |
| 53 | 301 | `small/d53_sweep` | `d53_sweep.aig` |
| 54 | 295 | `small/d54_polish` | `d54_polish.aig` |
| 59 | 276 | `small/d59_polish` | `d59_polish.aig` |
| 66 | 265 | `small/d66_polish` | `d66_polish.aig` |
| 71 | 260 | `small/plus5_sweep` | `plus5_sweep.aig` |
| 73 | 258 | `intarith/restore-hyb6-bk-area+dch2` | `ex269_restore-hyb6-bk-area+dch2.aig` |
| 74 | 255 | `intarith/restore-hyb4-sklansky-area+dch2` | `ex269_restore-hyb4-sklansky-area+dch2.aig` |
| 75 | 253 | `small/plus2_sweep` | `plus2_sweep.aig` |
| 76 | 251 | `small/d76_sweep` | `d76_sweep.aig` |

`src` labels: `fam/udiv-*` are this task's generators; `best/`, `small/` are the parent's GPU arms
(`best` = the probe on three seeds, `small` = the iwls-sem seed arms); `intarith/*` are the pre-existing
iwls-sem semantic seeds. Because `run/gpu-udiv/seeds.tsv` deliberately seeds both the shallow pair and
one mid-depth point per bench, the GPU round shows up on both ends of each front.

### Where this front comes from

* **ex265 (n=4)** — nothing new: the whole front is the pre-existing `fam/udiv_search` ABC random walk
  (45/43/42/40/39 AND at d=7/8/11/14/15). My shallow families bottom out at 48 AND @7 (`udiv_table`,
  `udiv_guard`), 51 @7 (`udiv_bucket`), 53 @7 (`udiv_micro`); neither ABC `tune` nor the GPU moved that
  seed. L=6 is the missing VBS depth (48 AND) and stays unreachable.
* **ex266 (n=5)** — d=9/10 is the comparator+exception seed (`udiv_resub` 127@9 → `udiv_bucket` 125@10)
  after GPU polish (119@9, 118@10); d=16/19 are pre-existing iwls-sem `small/` seeds; d=30 is the serial
  restoring tail (`udiv_restore:restorez-ripple-dc2` 90@32) polished to 87@30.
* **ex267 (n=6)** — d=10..16 come from `udiv_guard` (`s2`/`s5` splits, `blsb` order, `dc2`/`rs`/`cg8`
  polish: 381@10, 345@11) plus GPU polish (351@10, 303@11, 298@12, 295@13, 291@15); d≥17 is the mixed
  `best/` + `udiv_radix` + `small/` tail (210@17 … 130@40).
* **ex268 (n=7)** — d=12..19 is `udiv_bucket` (`h2,3,4,5,6-int-positive`, 1014@12) and `udiv_guard`
  (`s6-blsb-fact`, 826@13) after GPU polish (919@12, 740@13, 714@14, 713@15, 701@18, 688@19); d=20 is
  the pre-existing radix-16 semantic seed; d≥21 is the `best/` GPU tail plus `udiv_radix` (417@21 …
  262@32) and the iwls-sem `small/` seeds below that.
* **ex269 (n=8)** — d=14..21 is the `udiv_bucket`+`mul3` seed (`A-B-2B` carry-save sign test, 2424@14) and
  `udiv_guard s7` (2057@15) after GPU polish (2241@14, 1840@15 … 1823@21); d=22/26 is where `udiv_radix`
  takes over (790@22, 696@26) — the radix-2^k restoring structure is the only family that beats the
  comparator tree in the mid band; d≥27 is the GPU-polished serially-structured tail.

Full rerun (CPU round, `--shortlist` keeps it to minutes; outputs are new files only):

```bash
cd ~/aig-round6/iwls-ladder
export PYTHONDONTWRITEBYTECODE=1 S=gen/families/udiv_sweep.py
python3 $S table  4 5 6 7 8 --shortlist 24 --post raw g6 g8 dg10 rw dc2
python3 $S guard  4 5 6 7 8 --shortlist 24 --post raw g6 g8 dg10 rw dc2
python3 $S bucket 4 5 6 7 8 --shortlist 14 --post raw cg8 dg10 dc2
python3 $S micro  4 5           --post raw rw dc2 dg10
python3 $S tune   4 5 6 7 8     --post cg8 rs sop32 dc2
python3 $S radix  5 6 7 8 --shortlist 10 --post raw cg8 rw dc2
python3 scripts/fam_gap.py ex265 ex266 ex267 ex268 ex269
python3 scripts/front_report.py ex265 ex266 ex267 ex268 ex269
```

## Files

* Generators: `gen/families/udiv_{digit,table,rect,patch,bucket,interval,resub,micro,sweep,gpu_import}.py`.
* AIGs: `ladder/fam/ex26{5..9}/aig/udiv_*.aig`; GPU candidates under `run/gpu-udiv/{plus,vbs6}/`.
  Registered points and every CEC attempt are in `ladder/ex26{5..9}/{points,skeletons}.tsv`
  (source prefixes `fam/udiv-*`, `fam/udiv-gpu:*`).
