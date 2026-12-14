# Dot/FMA depth families (ex250–254)

Input/output order is LSB-first. ex250 uses E2M1 and ex251 sign-magnitude half-units, in nibbles `(a,b,c,d)` with dot terms `(a,c),(b,d)`. ex252 uses four unsigned pairs of 2-bit lanes in the two bytes, scaled by 1/4. ex253 encodes `T/2`, with `T=popcount(even PIs)+2*popcount(odd PIs)` and `0<=T<=24`. ex254 uses `(FP4 a, FP4 b, FP8 c)` and an exact 1/512 grid; saturation is at `0x7e`, NaN is `0x7f`, and the negative-zero rules are preserved. All reported points go through `scripts/register.py` (`&cec` against the full 16-input truth table, ABC AND/depth).

## Before changing structure: critical paths

* Shallowest points on entry, ex250…254: 5467@14, 5018@15, 1499@13, 433@13, 7931@15 (earlier ladder points already cover ex250 L14, ex252 L14 and ex254 L15/L16/L20). These AIGs are factored truth-table circuits, not arithmetic pipelines. On one maximum path per seed, the longest late same-polarity reduction runs are AND9, AND8, OR4, AND3 and OR6 respectively; deepest POs are fraction/exponent outputs, not sign. In ex252 the path ends with cofactor + selection (OR4/AND1/OR4). Chasing the flat paths is mainly rebalancing/re-sharing reductions, not optimizing a hidden multiplier.
* Rebuilt the shallowest raw arithmetic seeds, instrumenting AIG arrival levels before ABC. ex250: product LUT 8 → add/sub 17 → select 20 → RNE 27. ex251: partial products 1 → add/sub 15 → select 18 → RNE 24. ex252: partial products 1 → carry/heap 17 → RNE 22. ex253: two popcounts 8 → combined encode 15. ex254: product 8/one-hot addend ≤5 → add/sub 17 → select 19 → RNE+saturation 42–43. Thus the late wide RNE block alone costs 23–24 levels in ex254, whereas add/sub or carry compression is the larger individual stage in ex250–252. These are measured arrival increments, not mutually independent lower bounds.

## Registered results

Scores are the uncapped frozen-VBS scores from `scripts/fam_gap.py`, not a contest joining score. `SEM` excludes the ladder; `entry` includes the earlier ladder, before this run. AND@depth uses ABC statistics. All 50 new registrations passed `&cec`; the shallowest AIG per bench was re-checked independently (5/5). No VBS depths remain uncovered.

| Bench | SEM → entry → final score | Original VBS misses | Depth moved in this run / representative ladder points | Remaining weak VBS depths (<50) |
|---|---:|---|---|---|
| ex250 | 32.10 → 32.90 → 41.05 | 14 | L14 was already covered. Matrix `dc-4-auto-product-late+dg+g7` 1832@13 improves L14–18; `+dg+deep8` 1449@19 improves L19–21; product `fx-fx-arr2-parallel+dg` 625@23 and hybrid `cap24+dg` 513@22 improve L23. | All, notably L18–21 (15–18). |
| ex251 | 46.67 → 46.67 → 109.89 | 14 | Matrix `dc-4-auto-product-late+dg+dch` 2597@14 fills L14; `sop-4-auto-product-late+dg` 3336@13 sets dmin. Product `fx-fx-arr0-parallel+dg+deep4` plus `g12` = 423@19, `g6` = 342@20; unmapped after deep4 = 266@28. | None; uncapped VBS ratio at L19/L21 is 332/411. |
| ex252 | 67.31 → 72.15 → 90.92 | 14 | L14 was already covered. Matrix `dc-4-auto-2-fused+dg+g10` 1224@13 improves L14; split-residue `cut2-fx-dc-arr0+dg` 336@15 and `cut2-fx-dc-table+dg` 312@16; hybrid `cap18+dg` 161@17 nearly matches the VBS knee (156@17). | None. |
| ex253 | 65.00 → 65.00 → 89.00 | 12 | Weighted threshold `high-thermo+dg` 183@12 fills L12; hybrid `cap12+dg` 180@12; threshold `high-thermo+dg+deep8` 151@16. | None. |
| ex254 | 27.40 → 28.67 → 40.97 | 14,15,16,20 | Only L14 still missed on entry. Matrix `fx-4-auto-product-late-full+dg+deep4` 3169@14 fills it and improves L15/L16/L20. Grid `sop-arr0-sop-cut+deep+g8` 964@24, `fx-arrc1-fx-cut+deep+g6` 844@25, `sop-arrc1-sop-cut+deep+g6` 812@26, `sop-arrc1-fx+dg+deep4` 676@37. | Every L≥15, worst L20–23 (19–23). |

## Families and reproducibility

* **F1**: original bit heap in `../iwls-sem/gen/dotfma.py`, kept as the deep area baseline.
* **F2**: `dotfma_shannon.py` was rerun, serial (`--jobs 1`) on 2–4 PI cofactors. Best post depths/ANDs by bench: ex250 16/9065 (`1,2`), ex251 15/9543 (`1,2`), ex252 17/4385 (`0,1,8,9`), ex253 14/860 (`1,3,5,7`), ex254 16/6545 (`12,13,14`). `fx` beat the requested collapse/map script on these splits. Replicated logic across raw cofactors plus a 3–5-level one-hot merge makes this dominated; plain flat ISOP likewise costs 39–120k AND. These are observed limits, not lower bounds for the functions.
* **Matrix shallow band** (`gen/families/dotfma_matrix.py`): replace raw-bit Shannon classes with semantic equivalence classes and apply RNE inside each cofactor. Equal cofactors share a selector. ex250/ex251 use each product magnitude on six raw bits; ex252 uses two partial dots; ex253 uses unweighted popcounts (optional sorting-thermometer leaves); ex254 uses the E2M1 product classes and encoded FP8 addend, with a separate comparison for sign. `--sign late` independently encodes plus/minus before the final select, and outperforms fusing the relative sign into a late-arriving table input. `--delta zero/common` in ex254 adds a late XOR to a reference row and did not improve the front (best 3665@15 versus 3440@14 without it in the corresponding post-pass). Sweep: `dotfma_matrix_sweep.py`.
* **F3 middle band**: `dotfma_product.py` uses six-input product tables and parallel `P+Q/P−Q/Q−P`, or signed product tables plus a single adder (`signed`). The separate add/RNE path bottoms out at ~22 for ex250 and ~20 for ex251 after mapping; it does not compete with the shallow matrix, but cuts area at the deeper caps. For ex252, `dotfma_half.py` (`--groups 01,23 --s1 fxb --core fxb`) instead tabulates both partial dots, then encodes their sum in one table. `dotfma_split252.py` separately sums the two high/low portions of those partial dots and lets the RNE table absorb the low carry; `--cut 2 --leaf fx --core dc` with `--method arr0/table` improves on the plain half tables. Legacy NumPy-dependent generators use `/usr/bin/python3` here; set `TMPDIR` below `iwls-ladder/run/` for their intermediates.
* **ex253 weighted thresholds** (`dotfma_pop.py`): use the two sorting thermometers to evaluate `T≥k`, then combine only the relevant intervals and parity/mod-4 bits; no binary sum followed by RNE. `--method high --modulo thermo` beats binary count+encoder and the ex253 matrix. Thermometer matrix is an intermediate baseline.
* **F4 ex254 split grid** (`dotfma_grid.py`): one-hot addend exponent, split at 1/4 so only the high grid enters the adder and a nonzero low residual is one borrow for `P−C`. RNE windows are parallel, with a separate table or speculated cofactors (`--low-mode cut`) for high part <8; the low residue feeds guard/sticky. Example raw stages: product 7 / addend 5 → subtract 16 → high/low select 18 → round 32. The mapped form bottoms out around the mid-20s in depth; it misses the ≤16 target for this structure. The product matrix, not F4, fills the shallow miss. The VBS L15–20 knee still requires a more compact decomposition, e.g. predicting rounding windows from exponent/relative magnitude before calculating the full magnitude.
* **Optional post-combination** (`dotfma_hybrid.py`): one output cone per cap from multiple sources, minimizing the structurally hashed gate union. This is post-processing, not an additional arithmetic family; limited savings where the best whole AIG already shares a large fraction of its cones.

## Verified fronts

Generated by `python3 scripts/front_report.py ex250 ex251 ex252 ex253 ex254`. Input is exactly the scorer's registered set (`common.baseline()` + `ladder_points()`), so every row already passed `&cec`. The `file` column is the basename; `fam/…` rows live in `ladder/fam/<bench>/aig/`, and `small/…`/`best/…` rows are the iwls-sem GPU arms (resolved under `../iwls-sem/run/{v6-abc,gpu-abc}/abc/<bench>-{best,small}/`). Scores below equal `fam_gap.py` to the last digit (41.05 / 109.89 / 90.92 / 89.00 / 40.97); no registered point contradicts the earlier table.

### ex250

score 41.05 · VBS depths 20 · covered 20 · front steps 9 · min depth 13 (1832 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1832 | `fam/dotfma_matrix:dc-4-auto-product-late+dg+g7` | `matrix-dc-4-auto-product-late+dg+g7.aig` |
| 19 | 1449 | `fam/dotfma_matrix:dc-4-auto-product-late+dg+deep8` | `matrix-dc-4-auto-product-late+dg+deep8.aig` |
| 22 | 513 | `fam/dotfma_hybrid:cap24+dg` | `hybrid-cap24+dg.aig` |
| 24 | 501 | `small/dmin_polish` | `dmin_polish.aig` |
| 25 | 481 | `small/d25_polish` | `d25_polish.aig` |
| 27 | 474 | `small/d27_polish` | `d27_polish.aig` |
| 30 | 457 | `small/d30_polish` | `d30_polish.aig` |
| 33 | 445 | `small/d33_polish` | `d33_polish.aig` |
| 35 | 434 | `small/plus2_polish` | `plus2_polish.aig` |

### ex251

score 109.89 · VBS depths 18 · covered 18 · front steps 6 · min depth 13 (3336 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3336 | `fam/dotfma_matrix:sop-4-auto-product-late+dg` | `matrix-sop-4-auto-product-late+dg.aig` |
| 14 | 2597 | `fam/dotfma_matrix:dc-4-auto-product-late+dg+dch` | `matrix-dc-4-auto-product-late+dg+dch.aig` |
| 15 | 2248 | `fam/dotfma_matrix:dc-4-auto-product-late+dg+deep8` | `matrix-dc-4-auto-product-late+dg+deep8.aig` |
| 19 | 423 | `fam/dotfma_product:fx-fx-arr0-parallel+dg+deep4+g12` | `product-fx-fx-arr0-parallel+dg+deep4+g12.aig` |
| 20 | 342 | `fam/dotfma_product:fx-fx-arr0-parallel+dg+deep4+g6` | `product-fx-fx-arr0-parallel+dg+deep4+g6.aig` |
| 28 | 266 | `fam/dotfma_product:fx-fx-arr0-parallel+dg+deep4` | `product-fx-fx-arr0-parallel+dg+deep4.aig` |

### ex252

score 90.92 · VBS depths 13 · covered 13 · front steps 8 · min depth 13 (1224 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1224 | `fam/dotfma_matrix:dc-4-auto-2-fused+dg+g10` | `matrix-dc-4-auto-2-fused+dg+g10.aig` |
| 15 | 336 | `fam/dotfma_split252:cut2-fx-dc-arr0+dg` | `split252-cut2-fx-dc-arr0+dg.aig` |
| 16 | 312 | `fam/dotfma_split252:cut2-fx-dc-table+dg` | `split252-cut2-fx-dc-table+dg.aig` |
| 17 | 161 | `fam/dotfma_hybrid:cap18+dg` | `hybrid-cap18+dg.aig` |
| 18 | 145 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 139 | `small/d19_polish` | `d19_polish.aig` |
| 21 | 138 | `best/d21_polish` | `d21_polish.aig` |
| 23 | 133 | `best/d24_polish` | `d24_polish.aig` |

### ex253

score 89.00 · VBS depths 10 · covered 10 · front steps 6 · min depth 12 (180 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 180 | `fam/dotfma_hybrid:cap12+dg` | `hybrid-cap12+dg.aig` |
| 16 | 151 | `fam/dotfma_pop:high-thermo+dg+deep8` | `pop-high-thermo+dg+deep8.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 116 | `small/d19_polish` | `d19_polish.aig` |
| 20 | 114 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 40.97 · VBS depths 30 · covered 30 · front steps 11 · min depth 14 (3169 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3169 | `fam/dotfma_matrix:fx-4-auto-product-late-full+dg+deep4` | `matrix-fx-4-auto-product-late-full+dg+deep4.aig` |
| 21 | 2776 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 2654 | `best/d22_polish` | `d22_polish.aig` |
| 24 | 964 | `fam/dotfma_grid:sop-arr0-sop-cut+deep+g8` | `grid-sop-arr0-sop-cut+deep+g8.aig` |
| 25 | 844 | `fam/dotfma_grid:fx-arrc1-fx-cut+deep+g6` | `grid-fx-arrc1-fx-cut+deep+g6.aig` |
| 26 | 812 | `fam/dotfma_grid:sop-arrc1-sop-cut+deep+g6` | `grid-sop-arrc1-sop-cut+deep+g6.aig` |
| 33 | 712 | `small/dmin_polish` | `dmin_polish.aig` |
| 37 | 676 | `fam/dotfma_grid:sop-arrc1-fx+dg+deep4` | `grid-sop-arrc1-fx+dg+deep4.aig` |
| 38 | 645 | `fam/dotfma_grid:fx-arrc1-sop-cut+deep` | `grid-fx-arrc1-sop-cut+deep.aig` |
| 40 | 631 | `fam/dotfma_grid:fx-arrc1-fx-cut+deep` | `grid-fx-arrc1-fx-cut+deep.aig` |
| 44 | 630 | `fam/dotfma_grid:fx-arr0-fx-cut+deep` | `grid-fx-arr0-fx-cut+deep.aig` |

## How these fronts were made

Each step is `min AND at depth ≤ L`, so a family only earns a row when it beats every tighter alternative. Read the suffix as the second half of the knob: `+dg` = `&dch -f; &if -g -K 8 -C 16; &sopb` (`+gN` = same with `-K N -C 24`), `+dch` = `&dch -f; &sopb`, `+deep4`/`+deep8` = `&deepsyn -T 4` / `-T 8 -S 7`. Family meaning and the raw (pre-postpass) numbers are in *Families and reproducibility* above.

* **ex250** — the shallow band L13–18 is the product/RNE **matrix** (`--sign late`, semantic product classes, `--leaf dc`), relaxed by `g7` once and by `deep8` for L19–21. L22–23 is **hybrid** cone mixing at cap 24 (post-processing, not a new family). L24+ is untouched iwls-sem GPU `small/*_polish` output; the ladder never beats it below ~500 AND, which is why the tail rows carry no `fam/` label.
* **ex251** — L13–15 is all **matrix**: `sop/late` sets dmin, `dc/late` in two relaxations fills L14–15. Below that the circuit switches to the **product-table F3** family (`--mode parallel`, `P+Q/P−Q/Q−P` encoded in parallel), where `deep4` collapses area to 266 AND and the `g12`/`g6` remaps recover depth 19/20 at 423/342 AND — that is the run's largest single win, because 342@20 beats the VBS 1407@19 by 4×.
* **ex252** — L13 from **matrix** on two partial dots (`-2`, `--sign fused`), L15–16 from **split-residue** (`--cut 2`: sum high and low separately, let the RNE table absorb the low carry, `--method arr0` then `table`), L17 from **hybrid** cap 18. From L18 down the iwls-sem GPU `best/*_polish` points already sit at the VBS knee (145 vs 145), so the family stops mattering.
* **ex253** — L12 is **hybrid** cap 12 built on the weighted-threshold family; L16 is that same `high/thermo` seed after `deep8` (area-first). L18+ is again iwls-sem GPU output. The threshold family is what makes L12 reachable at all: 180@12 is *below* the VBS 195@12.
* **ex254** — only L14 is a fresh family point (**matrix**, `--sign late`, `--split product`, `deep4` pulls 3169 from 3440). L21–22 stay with iwls-sem GPU points; L24–26 and L37–44 are **F4 split grid** (`--low-mode cut`, add/sub variant `arr0`/`arrc1`, residue absorbed in the RNE window) in several `g`/`deep` relaxations. The `deep` rows are area-first: they pay 37–44 levels for 630–676 AND, which is what keeps the deep half of the front at ~40 instead of ~20.

Rerun (no re-registration, read-only):

```bash
cd ~/aig-round6/iwls-ladder
python3 scripts/front_report.py ex250 ex251 ex252 ex253 ex254   # tables above
python3 scripts/front_report.py                                # all 100 -> FRONTS.md/FRONTS.tsv
python3 scripts/fam_gap.py ex250 ex251 ex252 ex253 ex254       # per-VBS-depth AND + score
```

To regenerate one row: `python3 gen/families/dotfma_matrix.py ex250 OUT.aig --leaf dc --sign late` then `abc -q 'read_aiger OUT.aig; &get; &dch -f; &if -g -K 7 -C 24; &sopb; &put; write_aiger OUT+g7.aig'`, and verify with `python3 scripts/register.py ex250 --knob fam/dotfma_matrix:<knob> OUT+g7.aig` (this *appends* to `points.tsv`, so do not rerun it just to re-read the front).

Raw artifacts and experiments: `run/dotfma-{matrix,probe,alt,hybrid,area,split252,recovery}/`. Registered AIGs: `ladder/fam/ex25[0-4]/aig/`; equivalence logs and points: `ladder/ex25[0-4]/{skeletons,points}.tsv`. No changes to other benches or to sibling repositories. `+dg` means `&get; &dch -f; &if -g -K 8 -C 16; &sopb; &put`; `+gN` uses K=N/C=24 with the same flow; `+dch` uses `&get; &dch -f; &sopb; &put`. `+deep`/`+deep4` and `+deep8` mean `&get; &deepsyn -T 4; &put` and `&get; &deepsyn -T 8 -S 7; &put`, respectively. For the hybrid caps, use `--top 10 --beam 8 --max-ands 8200 --extras run/dotfma-alt/exNNN-*+dg.aig`, then `+dg` (the input portfolio includes the ladder as of execution).

## 2026-12-14 addendum: GPU stage (the front tables above are a pre-round snapshot)

This family finished without the GPU stage because athena was wrongly treated as a host without a GPU. Each of the
five benches then had its four shallowest front points pushed through `polish_compare.py` (`--caps plus` and `vbs6`,
`AIG_BIN=$HOME/AIG/build/aig`); 936+914 candidates all passed `&cec` and were registered as `gpu-fam-plus/*` and
`gpu-fam-vbs6/*`. Average 74.37 -> **79.59** (ex251 +13.61, ex252 +5.08, ex250 +4.15, ex254 +1.80, ex253 +1.50).
For the current front use `FRONTS.md` or rerun `scripts/front_report.py`; the round is written up in
`NOTES-gpu-fam-round.md`.
