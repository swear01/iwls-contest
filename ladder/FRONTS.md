# Verified fronts：每個深度上的最小 AND 與它的來源

由 `scripts/front_report.py` 產生，輸入是 scorer 用的同一組已登記點（`common.baseline()` + 
`ladder_points()`），全部對原始真值表 `&cec` 通過。重跑：`python3 scripts/front_report.py`。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均（跟 `fam_gap.py` 同一個算法）。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
  `gpu-*/…` 是 GPU 階段（`polish_compare.py`）的分支，`-dc2/-dg6/-rs` 等後綴是 ABC 後處理。

## 各家族／階段貢獻的前緣點數

| family / stage | front steps |
|---|---:|
| `best` | 383 |
| `small` | 312 |
| `gpu-fam-plus` | 80 |
| `structured` | 60 |
| `gpu-mulsq` | 57 |
| `gpu-fam-vbs6` | 53 |
| `fpunary` | 50 |
| `udiv-gpu` | 29 |
| `isqrt-polish` | 21 |
| `intarith` | 13 |
| `fp8bin` | 7 |
| `udiv_search` | 5 |
| `d20a37703` | 4 |
| `d29a113988` | 4 |
| `dotfma_grid` | 4 |
| `mulsq` | 4 |
| `d16a8576` | 3 |
| `d14a12048` | 2 |
| `d17a42053` | 2 |
| `d17a42063` | 2 |
| `d17a9290` | 2 |
| `d19a161614` | 2 |
| `d25a33313` | 2 |
| `udiv-radix` | 2 |
| `d14a11153` | 1 |
| `d15a9039` | 1 |
| `d19a33760` | 1 |
| `d21a37696` | 1 |
| `d23a114431` | 1 |
| `d26a114354` | 1 |
| `dotfma_product` | 1 |
| `generic` | 1 |
| `isqrt_abcsearch` | 1 |

## 逐題前緣

### ex200

score 33.30 · VBS depths 54 · covered 53 · front steps 8 · min depth 14 (6164 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 6164 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 6121 | `best/dmin_polish` | `dmin_polish.aig` |
| 16 | 4653 | `best/dmin_polish` | `dmin_polish.aig` |
| 17 | 4548 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 4514 | `small/d18_polish` | `d18_polish.aig` |
| 22 | 4487 | `small/d70_polish` | `d70_polish.aig` |
| 23 | 4464 | `best/d57_polish` | `d57_polish.aig` |
| 24 | 4457 | `small/plus2_polish` | `plus2_polish.aig` |

### ex201

score 65.97 · VBS depths 32 · covered 31 · front steps 13 · min depth 13 (2592 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2592 | `best/dmin_polish` | `dmin_polish.aig` |
| 14 | 2566 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 2556 | `best/d40_polish` | `d40_polish.aig` |
| 20 | 1185 | `fpunary/exp2/k2-prefix-sop+sg` | `ex201_exp2_k2-prefix-sop+sg.aig` |
| 21 | 1018 | `best/plus0_polish` | `plus0_polish.aig` |
| 22 | 993 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 981 | `best/plus2_polish` | `plus2_polish.aig` |
| 24 | 832 | `small/dmin_polish` | `dmin_polish.aig` |
| 25 | 823 | `small/d25_polish` | `d25_polish.aig` |
| 30 | 777 | `small/d30_polish` | `d30_polish.aig` |
| 35 | 772 | `small/plus0_polish` | `plus0_polish.aig` |
| 37 | 769 | `small/plus2_polish` | `plus2_polish.aig` |
| 41 | 764 | `small/d42_polish` | `d42_polish.aig` |

### ex202

score 25.62 · VBS depths 40 · covered 38 · front steps 7 · min depth 15 (6121 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 6121 | `best/dmin_polish` | `dmin_polish.aig` |
| 16 | 4643 | `fpunary/win/mux-sop+sg` | `ex202_win_mux-sop+sg.aig` |
| 18 | 4273 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 4222 | `best/plus0_polish` | `plus0_polish.aig` |
| 23 | 4219 | `best/plus2_polish` | `plus2_polish.aig` |
| 24 | 4218 | `best/d57_polish` | `d57_polish.aig` |
| 25 | 4211 | `best/d32_polish` | `d32_polish.aig` |

### ex203

score 43.72 · VBS depths 50 · covered 45 · front steps 27 · min depth 20 (4257 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 20 | 4257 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 4215 | `best/d21_polish` | `d21_polish.aig` |
| 24 | 4177 | `best/d49_sweep` | `d49_sweep.aig` |
| 25 | 4164 | `best/plus5_sweep` | `plus5_sweep.aig` |
| 27 | 4061 | `best/d66_polish` | `d66_polish.aig` |
| 29 | 4040 | `best/plus5_polish` | `plus5_polish.aig` |
| 33 | 3131 | `best/dmin_polish` | `dmin_polish.aig` |
| 35 | 3116 | `best/plus2_polish` | `plus2_polish.aig` |
| 38 | 3091 | `best/plus5_polish` | `plus5_polish.aig` |
| 43 | 3048 | `best/plus10_polish` | `plus10_polish.aig` |
| 49 | 3047 | `best/plus2_polish` | `plus2_polish.aig` |
| 50 | 3042 | `best/d90_polish` | `d90_polish.aig` |
| 51 | 2940 | `fpunary/log/fx-prefix-table-g1-sop+syn` | `ex203_log_fx-prefix-table-g1-sop+syn.aig` |
| 64 | 2616 | `fpunary/log/tab-prefix-arith-g3-sop+sg` | `ex203_log_tab-prefix-arith-g3-sop+sg.aig` |
| 71 | 2508 | `fpunary/log/tab-prefix-arith-g3-sop+dg` | `ex203_log_tab-prefix-arith-g3-sop+dg.aig` |
| 72 | 2361 | `fpunary/log/fx-prefix-arith-g1-sop+sg` | `ex203_log_fx-prefix-arith-g1-sop+sg.aig` |
| 73 | 1975 | `small/dmin_polish` | `dmin_polish.aig` |
| 82 | 1849 | `small/d82_polish` | `d82_polish.aig` |
| 84 | 1831 | `small/d84_polish` | `d84_polish.aig` |
| 89 | 1799 | `small/d89_polish` | `d89_polish.aig` |
| 90 | 1784 | `small/d90_polish` | `d90_polish.aig` |
| 94 | 1767 | `small/plus0_polish` | `plus0_polish.aig` |
| 99 | 1747 | `small/plus5_polish` | `plus5_polish.aig` |
| 113 | 1738 | `small/plus20_polish` | `plus20_polish.aig` |
| 117 | 1699 | `small/plus0_polish` | `plus0_polish.aig` |
| 119 | 1689 | `small/plus2_polish` | `plus2_polish.aig` |
| 121 | 1687 | `small/plus5_polish` | `plus5_polish.aig` |

### ex204

score 62.72 · VBS depths 29 · covered 27 · front steps 11 · min depth 15 (4323 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 4323 | `best/dmin_polish` | `dmin_polish.aig` |
| 16 | 4322 | `best/d16_polish` | `d16_polish.aig` |
| 18 | 1119 | `best/dmin_polish` | `dmin_polish.aig` |
| 20 | 1109 | `best/plus2_polish` | `plus2_polish.aig` |
| 22 | 970 | `fpunary/log/fx-ripple-arith-g0-sop+sg` | `ex204_log_fx-ripple-arith-g0-sop+sg.aig` |
| 25 | 860 | `fpunary/log/fx-prefix-arith-g0-bal+dg` | `ex204_log_fx-prefix-arith-g0-bal+dg.aig` |
| 26 | 754 | `small/dmin_polish` | `dmin_polish.aig` |
| 27 | 746 | `small/d27_polish` | `d27_polish.aig` |
| 32 | 737 | `small/d32_polish` | `d32_polish.aig` |
| 35 | 732 | `small/plus0_polish` | `plus0_polish.aig` |
| 37 | 728 | `small/plus2_polish` | `plus2_polish.aig` |

### ex205

score 40.35 · VBS depths 46 · covered 42 · front steps 21 · min depth 20 (4911 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 20 | 4911 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 4863 | `best/d21_polish` | `d21_polish.aig` |
| 23 | 4811 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 27 | 4674 | `best/plus2_polish` | `plus2_polish.aig` |
| 28 | 4652 | `best/d55_polish` | `d55_polish.aig` |
| 31 | 2893 | `best/dmin_polish` | `dmin_polish.aig` |
| 32 | 2871 | `best/d32_polish` | `d32_polish.aig` |
| 33 | 2855 | `best/plus2_polish` | `plus2_polish.aig` |
| 36 | 2812 | `best/plus5_polish` | `plus5_polish.aig` |
| 41 | 2773 | `best/d41_polish` | `d41_polish.aig` |
| 55 | 2432 | `fpunary/log/tab-prefix-arith-g3-sop+sg` | `ex205_log_tab-prefix-arith-g3-sop+sg.aig` |
| 60 | 2314 | `fpunary/log/tab-prefix-arith-g3-sop+dg` | `ex205_log_tab-prefix-arith-g3-sop+dg.aig` |
| 75 | 2283 | `fpunary/log/fx-prefix-arith-g1-sop+dg` | `ex205_log_fx-prefix-arith-g1-sop+dg.aig` |
| 77 | 2070 | `small/dmin_polish` | `dmin_polish.aig` |
| 87 | 1994 | `small/dmin_polish` | `dmin_polish.aig` |
| 107 | 1788 | `small/plus0_polish` | `plus0_polish.aig` |
| 109 | 1787 | `small/plus2_polish` | `plus2_polish.aig` |
| 112 | 1777 | `small/plus5_polish` | `plus5_polish.aig` |
| 125 | 1776 | `small/plus20_polish` | `plus20_polish.aig` |
| 127 | 1770 | `small/plus10_polish` | `plus10_polish.aig` |
| 131 | 1759 | `small/plus20_polish` | `plus20_polish.aig` |

### ex206

score 30.19 · VBS depths 37 · covered 35 · front steps 6 · min depth 18 (38887 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 38887 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 38684 | `best/dmin_polish` | `dmin_polish.aig` |
| 23 | 38683 | `small/plus5_polish` | `plus5_polish.aig` |
| 24 | 31795 | `best/dmin_polish` | `dmin_polish.aig` |
| 28 | 31243 | `best/d248_polish` | `d248_polish.aig` |
| 29 | 31198 | `best/plus10_polish` | `plus10_polish.aig` |

### ex207

score 25.47 · VBS depths 49 · covered 46 · front steps 5 · min depth 19 (52441 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 19 | 52441 | `small/dmin_polish` | `dmin_polish.aig` |
| 20 | 52424 | `small/d20_polish` | `d20_polish.aig` |
| 23 | 34959 | `best/dmin_polish` | `dmin_polish.aig` |
| 29 | 34681 | `best/d130_polish` | `d130_polish.aig` |
| 30 | 34617 | `best/plus0_polish` | `plus0_polish.aig` |

### ex208

score 47.50 · VBS depths 8 · covered 7 · front steps 13 · min depth 13 (3276 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3276 | `best/dmin_polish` | `dmin_polish.aig` |
| 14 | 3263 | `best/d14_polish` | `d14_polish.aig` |
| 17 | 3246 | `best/plus0_polish` | `plus0_polish.aig` |
| 18 | 3244 | `best/plus20_polish` | `plus20_polish.aig` |
| 21 | 3210 | `fpunary/win/bip33-sop+sg` | `ex208_win_bip33-sop+sg.aig` |
| 23 | 3041 | `small/dmin_polish` | `dmin_polish.aig` |
| 24 | 3026 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 3022 | `small/d26_polish` | `d26_polish.aig` |
| 32 | 2984 | `small/plus0_polish` | `plus0_polish.aig` |
| 34 | 2971 | `small/plus2_polish` | `plus2_polish.aig` |
| 37 | 2969 | `small/plus5_polish` | `plus5_polish.aig` |
| 39 | 2958 | `small/plus10_polish` | `plus10_polish.aig` |
| 40 | 2956 | `small/plus20_polish` | `plus20_polish.aig` |

### ex209

score 53.22 · VBS depths 23 · covered 22 · front steps 4 · min depth 12 (983 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 983 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 770 | `small/dmin_polish` | `dmin_polish.aig` |
| 14 | 761 | `small/d14_polish` | `d14_polish.aig` |
| 17 | 756 | `small/plus2_polish` | `plus2_polish.aig` |

### ex210

score 58.00 · VBS depths 6 · covered 5 · front steps 6 · min depth 14 (3460 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3460 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 2728 | `best/dmin_polish` | `dmin_polish.aig` |
| 16 | 2671 | `small/dmin_polish` | `dmin_polish.aig` |
| 17 | 2655 | `small/d17_polish` | `d17_polish.aig` |
| 18 | 2649 | `small/plus0_polish` | `plus0_polish.aig` |
| 20 | 2646 | `small/plus10_polish` | `plus10_polish.aig` |

### ex211

score 68.92 · VBS depths 12 · covered 11 · front steps 8 · min depth 9 (287 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 287 | `best/dmin_polish` | `dmin_polish.aig` |
| 11 | 280 | `best/plus2_polish` | `plus2_polish.aig` |
| 12 | 276 | `best/d12_polish` | `d12_polish.aig` |
| 13 | 262 | `fpunary/pow/bip23-sop-ser+sg` | `ex211_pow_bip23-sop-ser+sg.aig` |
| 14 | 218 | `small/dmin_polish` | `dmin_polish.aig` |
| 15 | 209 | `small/d15_polish` | `d15_polish.aig` |
| 16 | 207 | `small/d16_polish` | `d16_polish.aig` |
| 19 | 203 | `small/d19_polish` | `d19_polish.aig` |

### ex212

score 61.19 · VBS depths 16 · covered 15 · front steps 9 · min depth 9 (340 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 340 | `best/dmin_polish` | `dmin_polish.aig` |
| 10 | 305 | `best/dmin_polish` | `dmin_polish.aig` |
| 11 | 302 | `best/d11_polish` | `d11_polish.aig` |
| 12 | 294 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 291 | `best/plus20_polish` | `plus20_polish.aig` |
| 15 | 281 | `small/dmin_polish` | `dmin_polish.aig` |
| 16 | 259 | `small/d16_polish` | `d16_polish.aig` |
| 19 | 240 | `small/d19_polish` | `d19_polish.aig` |
| 26 | 217 | `small/plus0_polish` | `plus0_polish.aig` |

### ex213

score 59.86 · VBS depths 14 · covered 13 · front steps 7 · min depth 10 (342 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 342 | `best/dmin_polish` | `dmin_polish.aig` |
| 11 | 339 | `best/plus10_sweep` | `plus10_sweep.aig` |
| 13 | 285 | `fpunary/pow/bip23-sop-ser+sg` | `ex213_pow_bip23-sop-ser+sg.aig` |
| 14 | 241 | `small/dmin_polish` | `dmin_polish.aig` |
| 17 | 233 | `small/d17_polish` | `d17_polish.aig` |
| 19 | 232 | `small/plus0_polish` | `plus0_polish.aig` |
| 20 | 231 | `small/plus2_polish` | `plus2_polish.aig` |

### ex214

score 61.73 · VBS depths 15 · covered 14 · front steps 8 · min depth 9 (340 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 340 | `best/plus0_polish` | `plus0_polish.aig` |
| 10 | 320 | `best/dmin_polish` | `dmin_polish.aig` |
| 11 | 316 | `best/d11_polish` | `d11_polish.aig` |
| 15 | 312 | `best/plus0_polish` | `plus0_polish.aig` |
| 20 | 299 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 281 | `small/d26_polish` | `d26_polish.aig` |
| 31 | 273 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 33 | 272 | `small/plus2_polish` | `plus2_polish.aig` |

### ex215

score 63.27 · VBS depths 22 · covered 22 · front steps 10 · min depth 9 (480 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 480 | `fpunary/pow/bal-bal-par+sg` | `ex215_pow_bal-bal-par+sg.aig` |
| 10 | 393 | `best/dmin_polish` | `dmin_polish.aig` |
| 11 | 390 | `best/d11_polish` | `d11_polish.aig` |
| 13 | 380 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 376 | `best/d40_polish` | `d40_polish.aig` |
| 16 | 356 | `fpunary/pow/deep-deep-ser+dg` | `ex215_pow_deep-deep-ser+dg.aig` |
| 19 | 351 | `fpunary/pow/bip23-sop-ser+dg` | `ex215_pow_bip23-sop-ser+dg.aig` |
| 22 | 341 | `fpunary/pow/bip23-sop-ser+syn` | `ex215_pow_bip23-sop-ser+syn.aig` |
| 23 | 332 | `small/d23_polish` | `d23_polish.aig` |
| 32 | 316 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex216

score 58.75 · VBS depths 12 · covered 11 · front steps 10 · min depth 9 (450 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 450 | `best/dmin_polish` | `dmin_polish.aig` |
| 10 | 440 | `best/d10_polish` | `d10_polish.aig` |
| 11 | 437 | `best/plus2_polish` | `plus2_polish.aig` |
| 12 | 432 | `best/d12_polish` | `d12_polish.aig` |
| 13 | 431 | `best/d14_polish` | `d14_polish.aig` |
| 15 | 378 | `fpunary/pow/deep-deep-ser+sg` | `ex216_pow_deep-deep-ser+sg.aig` |
| 16 | 365 | `small/dmin_polish` | `dmin_polish.aig` |
| 17 | 360 | `small/d17_polish` | `d17_polish.aig` |
| 21 | 345 | `small/d21_polish` | `d21_polish.aig` |
| 33 | 337 | `small/plus0_polish` | `plus0_polish.aig` |

### ex217

score 43.45 · VBS depths 22 · covered 16 · front steps 12 · min depth 17 (832 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 832 | `fpunary/pow/bal-bal-par+sg` | `ex217_pow_bal-bal-par+sg.aig` |
| 18 | 745 | `fpunary/pow/sop-sop-ser+sg` | `ex217_pow_sop-sop-ser+sg.aig` |
| 19 | 691 | `fpunary/pow/sopr-sopr-ser+dg` | `ex217_pow_sopr-sopr-ser+dg.aig` |
| 21 | 496 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 480 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 469 | `best/plus2_polish` | `plus2_polish.aig` |
| 26 | 457 | `best/plus5_polish` | `plus5_polish.aig` |
| 29 | 453 | `best/d41_polish` | `d41_polish.aig` |
| 30 | 449 | `best/plus10_polish` | `plus10_polish.aig` |
| 35 | 438 | `small/d38_sweep` | `d38_sweep.aig` |
| 37 | 430 | `small/plus5_sweep` | `plus5_sweep.aig` |
| 39 | 428 | `small/plus0_polish` | `plus0_polish.aig` |

### ex218

score 60.83 · VBS depths 18 · covered 17 · front steps 10 · min depth 9 (479 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 479 | `best/plus0_polish` | `plus0_polish.aig` |
| 10 | 452 | `best/d10_polish` | `d10_polish.aig` |
| 11 | 439 | `best/plus2_polish` | `plus2_polish.aig` |
| 14 | 425 | `best/plus5_polish` | `plus5_polish.aig` |
| 23 | 384 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 372 | `small/d26_polish` | `d26_polish.aig` |
| 30 | 362 | `small/d30_polish` | `d30_polish.aig` |
| 34 | 351 | `small/d35_sweep` | `d35_sweep.aig` |
| 35 | 347 | `fpunary/pow/deep-deep-ser+syn` | `ex218_pow_deep-deep-ser+syn.aig` |
| 43 | 343 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex219

score 42.05 · VBS depths 22 · covered 16 · front steps 9 · min depth 17 (670 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 670 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 661 | `best/plus2_polish` | `plus2_polish.aig` |
| 20 | 649 | `best/plus10_polish` | `plus10_polish.aig` |
| 22 | 622 | `fpunary/pow/deep-deep-ser+sg` | `ex219_pow_deep-deep-ser+sg.aig` |
| 26 | 580 | `small/dmin_polish` | `dmin_polish.aig` |
| 31 | 539 | `fpunary/deep-deep-ser+dch` | `ex219_deep-deep-ser+dch.aig` |
| 33 | 492 | `small/d33_polish` | `d33_polish.aig` |
| 34 | 483 | `small/plus5_sweep` | `plus5_sweep.aig` |
| 38 | 481 | `best/d44_polish` | `d44_polish.aig` |

### ex220

score 29.45 · VBS depths 40 · covered 38 · front steps 9 · min depth 18 (25397 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 25397 | `fpunary/win/sop-sop+sg` | `ex220_win_sop-sop+sg.aig` |
| 20 | 12071 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 11904 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 11835 | `best/d22_polish` | `d22_polish.aig` |
| 24 | 11815 | `small/plus0_polish` | `plus0_polish.aig` |
| 29 | 11814 | `small/plus5_polish` | `plus5_polish.aig` |
| 30 | 11592 | `best/plus0_polish` | `plus0_polish.aig` |
| 31 | 11574 | `best/d116_polish` | `d116_polish.aig` |
| 32 | 11573 | `best/plus10_polish` | `plus10_polish.aig` |

### ex221

score 38.15 · VBS depths 54 · covered 48 · front steps 8 · min depth 21 (7004 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 21 | 7004 | `best/dmin_polish` | `dmin_polish.aig` |
| 25 | 6332 | `fpunary/exp2/k3-ripple-bal+dg` | `ex221_exp2_k3-ripple-bal+dg.aig` |
| 27 | 4568 | `fpunary/exp2/k3-prefix-bip44+sg` | `ex221_exp2_k3-prefix-bip44+sg.aig` |
| 30 | 4076 | `best/dmin_polish` | `dmin_polish.aig` |
| 44 | 3995 | `best/plus0_polish` | `plus0_polish.aig` |
| 45 | 3980 | `best/d45_polish` | `d45_polish.aig` |
| 49 | 3970 | `best/plus5_polish` | `plus5_polish.aig` |
| 52 | 3961 | `best/plus10_polish` | `plus10_polish.aig` |

### ex222

score 31.86 · VBS depths 43 · covered 41 · front steps 11 · min depth 18 (25477 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 25477 | `fpunary/win/sop-sop+sg` | `ex222_win_sop-sop+sg.aig` |
| 19 | 25451 | `fpunary/win/bal-sop+syn` | `ex222_win_bal-sop+syn.aig` |
| 20 | 12165 | `best/plus0_polish` | `plus0_polish.aig` |
| 21 | 10914 | `best/dmin_polish` | `dmin_polish.aig` |
| 23 | 10857 | `best/d23_polish` | `d23_polish.aig` |
| 24 | 10826 | `best/d297_sweep` | `d297_sweep.aig` |
| 26 | 10821 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 27 | 10795 | `best/d80_sweep` | `d80_sweep.aig` |
| 30 | 10592 | `best/plus10_polish` | `plus10_polish.aig` |
| 31 | 10585 | `best/plus20_polish` | `plus20_polish.aig` |
| 33 | 10556 | `best/d80_polish` | `d80_polish.aig` |

### ex223

score 47.57 · VBS depths 37 · covered 32 · front steps 17 · min depth 22 (11017 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 22 | 11017 | `best/dmin_polish` | `dmin_polish.aig` |
| 24 | 10954 | `best/d24_polish` | `d24_polish.aig` |
| 30 | 10887 | `best/plus0_polish` | `plus0_polish.aig` |
| 32 | 10857 | `best/d89_polish` | `d89_polish.aig` |
| 39 | 6075 | `best/dmin_polish` | `dmin_polish.aig` |
| 41 | 6039 | `best/plus2_polish` | `plus2_polish.aig` |
| 43 | 5982 | `best/dmin_polish` | `dmin_polish.aig` |
| 45 | 5962 | `best/d45_polish` | `d45_polish.aig` |
| 53 | 5837 | `best/d53_polish` | `d53_polish.aig` |
| 56 | 5516 | `small/dmin_polish` | `dmin_polish.aig` |
| 57 | 5495 | `small/d57_polish` | `d57_polish.aig` |
| 64 | 5419 | `small/d64_polish` | `d64_polish.aig` |
| 76 | 5384 | `small/d76_polish` | `d76_polish.aig` |
| 81 | 5345 | `small/d81_polish` | `d81_polish.aig` |
| 89 | 5301 | `small/d89_polish` | `d89_polish.aig` |
| 104 | 5285 | `small/plus0_polish` | `plus0_polish.aig` |
| 106 | 5283 | `small/plus5_polish` | `plus5_polish.aig` |

### ex224

score 51.66 · VBS depths 29 · covered 29 · front steps 10 · min depth 16 (12093 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 12093 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 7028 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 7017 | `best/d22_polish` | `d22_polish.aig` |
| 27 | 5504 | `fpunary/log/fx-prefix-arith-g0-bal+sg` | `ex224_log_fx-prefix-arith-g0-bal+sg.aig` |
| 29 | 4272 | `best/dmin_polish` | `dmin_polish.aig` |
| 30 | 4091 | `small/dmin_polish` | `dmin_polish.aig` |
| 39 | 4076 | `small/d39_polish` | `d39_polish.aig` |
| 43 | 4074 | `small/d44_polish` | `d44_polish.aig` |
| 46 | 4072 | `small/plus5_polish` | `plus5_polish.aig` |
| 50 | 4069 | `small/d64_polish` | `d64_polish.aig` |

### ex225

score 40.22 · VBS depths 37 · covered 36 · front steps 21 · min depth 17 (29024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 29024 | `best/dmin_polish` | `dmin_polish.aig` |
| 20 | 29015 | `best/plus20_polish` | `plus20_polish.aig` |
| 21 | 17640 | `small/dmin_polish` | `dmin_polish.aig` |
| 29 | 17267 | `small/d81_polish` | `d81_polish.aig` |
| 30 | 17245 | `small/plus0_polish` | `plus0_polish.aig` |
| 31 | 17242 | `small/d47_polish` | `d47_polish.aig` |
| 34 | 9734 | `fpunary/log/tab-prefix-table-g3-sop+sg` | `ex225_log_tab-prefix-table-g3-sop+sg.aig` |
| 40 | 6815 | `best/dmin_polish` | `dmin_polish.aig` |
| 45 | 6786 | `best/plus5_polish` | `plus5_polish.aig` |
| 47 | 6758 | `best/d47_polish` | `d47_polish.aig` |
| 48 | 6667 | `best/dmin_polish` | `dmin_polish.aig` |
| 57 | 6577 | `best/plus0_polish` | `plus0_polish.aig` |
| 58 | 6553 | `best/d58_polish` | `d58_polish.aig` |
| 62 | 6485 | `small/dmin_polish` | `dmin_polish.aig` |
| 66 | 6446 | `small/d66_polish` | `d66_polish.aig` |
| 71 | 6382 | `small/d71_polish` | `d71_polish.aig` |
| 78 | 6358 | `small/d78_polish` | `d78_polish.aig` |
| 81 | 6323 | `small/d81_polish` | `d81_polish.aig` |
| 100 | 6278 | `small/plus0_polish` | `plus0_polish.aig` |
| 105 | 6270 | `small/plus5_polish` | `plus5_polish.aig` |
| 112 | 6268 | `small/plus20_polish` | `plus20_polish.aig` |

### ex226

score 31.46 · VBS depths 67 · covered 66 · front steps 6 · min depth 17 (52017 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 52017 | `best/dmin_polish` | `dmin_polish.aig` |
| 20 | 40216 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 40068 | `best/d21_polish` | `d21_polish.aig` |
| 22 | 34520 | `small/dmin_polish` | `dmin_polish.aig` |
| 25 | 34402 | `small/d25_polish` | `d25_polish.aig` |
| 28 | 33821 | `small/plus0_polish` | `plus0_polish.aig` |

### ex227

score 36.27 · VBS depths 51 · covered 50 · front steps 7 · min depth 17 (61707 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 61707 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 61705 | `best/d18_polish` | `d18_polish.aig` |
| 20 | 52527 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 52402 | `best/d21_polish` | `d21_polish.aig` |
| 22 | 40136 | `small/dmin_polish` | `dmin_polish.aig` |
| 27 | 39756 | `small/d119_polish` | `d119_polish.aig` |
| 28 | 39705 | `small/d144_polish` | `d144_polish.aig` |

### ex228

score 51.43 · VBS depths 21 · covered 20 · front steps 16 · min depth 15 (13854 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 13854 | `best/plus20_sweep` | `plus20_sweep.aig` |
| 16 | 13762 | `best/dmin_polish` | `dmin_polish.aig` |
| 17 | 12260 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 12248 | `best/plus10_polish` | `plus10_polish.aig` |
| 22 | 12242 | `best/plus2_polish` | `plus2_polish.aig` |
| 23 | 7099 | `best/dmin_polish` | `dmin_polish.aig` |
| 24 | 7020 | `small/dmin_polish` | `dmin_polish.aig` |
| 25 | 6998 | `small/d25_polish` | `d25_polish.aig` |
| 27 | 6995 | `small/d27_polish` | `d27_polish.aig` |
| 31 | 6975 | `small/d31_polish` | `d31_polish.aig` |
| 32 | 6963 | `small/d32_polish` | `d32_polish.aig` |
| 33 | 6961 | `small/plus0_polish` | `plus0_polish.aig` |
| 35 | 6944 | `small/plus2_polish` | `plus2_polish.aig` |
| 37 | 6941 | `small/plus2_polish` | `plus2_polish.aig` |
| 39 | 6936 | `small/plus20_polish` | `plus20_polish.aig` |
| 43 | 6931 | `small/plus20_polish` | `plus20_polish.aig` |

### ex229

score 61.09 · VBS depths 23 · covered 22 · front steps 10 · min depth 15 (7470 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 7470 | `best/dmin_polish` | `dmin_polish.aig` |
| 17 | 4620 | `fpunary/win/mux-sop+sg` | `ex229_win_mux-sop+sg.aig` |
| 19 | 4305 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 3144 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 3118 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 3092 | `best/plus2_polish` | `plus2_polish.aig` |
| 26 | 3079 | `best/plus5_polish` | `plus5_polish.aig` |
| 27 | 3062 | `best/d27_polish` | `d27_polish.aig` |
| 32 | 3061 | `small/d32_polish` | `d32_polish.aig` |
| 33 | 3047 | `small/plus2_polish` | `plus2_polish.aig` |

### ex230

score 63.53 · VBS depths 17 · covered 16 · front steps 8 · min depth 16 (14846 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 14846 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 7907 | `best/plus0_polish` | `plus0_polish.aig` |
| 20 | 7483 | `best/dmin_polish` | `dmin_polish.aig` |
| 25 | 7448 | `small/plus5_sweep` | `plus5_sweep.aig` |
| 26 | 7447 | `small/d28_sweep` | `d28_sweep.aig` |
| 27 | 7358 | `best/plus0_polish` | `plus0_polish.aig` |
| 28 | 7344 | `small/d28_polish` | `d28_polish.aig` |
| 30 | 7338 | `small/plus5_polish` | `plus5_polish.aig` |

### ex231

score 83.67 · VBS depths 9 · covered 9 · front steps 9 · min depth 12 (1819 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1819 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 1566 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 1562 | `best/d20_polish` | `d20_polish.aig` |
| 17 | 952 | `fpunary/pow/bip34-sop-par+sg` | `ex231_pow_bip34-sop-par+sg.aig` |
| 18 | 935 | `fpunary/pow/bip34-sop-ser+sg` | `ex231_pow_bip34-sop-ser+sg.aig` |
| 19 | 863 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 858 | `best/plus2_polish` | `plus2_polish.aig` |
| 24 | 840 | `small/d24_polish` | `d24_polish.aig` |
| 28 | 834 | `best/plus10_polish` | `plus10_polish.aig` |

### ex232

score 69.26 · VBS depths 19 · covered 19 · front steps 14 · min depth 12 (2050 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2050 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 1908 | `fpunary/pow/mux-sop-ser+sg` | `ex232_pow_mux-sop-ser+sg.aig` |
| 15 | 1807 | `fpunary/pow/mux-sop-ser+syn` | `ex232_pow_mux-sop-ser+syn.aig` |
| 17 | 977 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 932 | `best/d19_polish` | `d19_polish.aig` |
| 22 | 904 | `best/plus5_polish` | `plus5_polish.aig` |
| 24 | 663 | `fpunary/pow/arith-sop-par+dg` | `ex232_pow_arith-sop-par+dg.aig` |
| 26 | 561 | `small/dmin_polish` | `dmin_polish.aig` |
| 27 | 553 | `small/d27_polish` | `d27_polish.aig` |
| 30 | 499 | `small/d30_polish` | `d30_polish.aig` |
| 34 | 483 | `small/d35_polish` | `d35_polish.aig` |
| 36 | 479 | `small/plus2_sweep` | `plus2_sweep.aig` |
| 37 | 478 | `small/plus10_polish` | `plus10_polish.aig` |
| 38 | 477 | `small/plus2_polish` | `plus2_polish.aig` |

### ex233

score 56.73 · VBS depths 37 · covered 37 · front steps 10 · min depth 13 (2522 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2522 | `best/dmin_polish` | `dmin_polish.aig` |
| 14 | 2404 | `fpunary/pow/mux-sop-ser+sg` | `ex233_pow_mux-sop-ser+sg.aig` |
| 16 | 2285 | `fpunary/pow/mux-sop-ser+syn` | `ex233_pow_mux-sop-ser+syn.aig` |
| 17 | 1098 | `small/dmin_polish` | `dmin_polish.aig` |
| 18 | 1087 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 1068 | `best/plus2_polish` | `plus2_polish.aig` |
| 20 | 1066 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 1054 | `best/plus5_polish` | `plus5_polish.aig` |
| 26 | 1033 | `best/plus0_polish` | `plus0_polish.aig` |
| 31 | 1029 | `best/d91_polish` | `d91_polish.aig` |

### ex234

score 62.95 · VBS depths 20 · covered 20 · front steps 12 · min depth 12 (2159 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2159 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 1986 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 1976 | `best/plus0_polish` | `plus0_polish.aig` |
| 17 | 1888 | `fpunary/pow/mux-sop-ser` | `ex234_pow_mux-sop-ser.aig` |
| 19 | 1214 | `best/dmin_polish` | `dmin_polish.aig` |
| 20 | 1202 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 1143 | `small/dmin_polish` | `dmin_polish.aig` |
| 22 | 1140 | `small/d22_polish` | `d22_polish.aig` |
| 27 | 1125 | `small/d28_sweep` | `d28_sweep.aig` |
| 28 | 1108 | `small/d28_polish` | `d28_polish.aig` |
| 31 | 1103 | `small/plus2_polish` | `plus2_polish.aig` |
| 32 | 1095 | `small/d46_polish` | `d46_polish.aig` |

### ex235

score 70.19 · VBS depths 16 · covered 16 · front steps 11 · min depth 13 (2937 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2937 | `best/dmin_polish` | `dmin_polish.aig` |
| 14 | 2273 | `fpunary/pow/mux-sop-ser+sg` | `ex235_pow_mux-sop-ser+sg.aig` |
| 17 | 2198 | `fpunary/pow/mux-sop-ser+syn` | `ex235_pow_mux-sop-ser+syn.aig` |
| 18 | 1267 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 1256 | `best/d19_polish` | `d19_polish.aig` |
| 20 | 1243 | `best/plus2_polish` | `plus2_polish.aig` |
| 21 | 1240 | `best/d21_polish` | `d21_polish.aig` |
| 23 | 1228 | `best/plus5_polish` | `plus5_polish.aig` |
| 26 | 1226 | `small/plus0_polish` | `plus0_polish.aig` |
| 27 | 1218 | `small/d27_polish` | `d27_polish.aig` |
| 28 | 1211 | `best/plus10_polish` | `plus10_polish.aig` |

### ex236

score 62.00 · VBS depths 27 · covered 27 · front steps 15 · min depth 12 (2308 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2308 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 2095 | `fpunary/pow/deep-sop-ser+sg` | `ex236_pow_deep-sop-ser+sg.aig` |
| 14 | 2057 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 2056 | `best/d15_polish` | `d15_polish.aig` |
| 17 | 2054 | `best/plus5_polish` | `plus5_polish.aig` |
| 18 | 2053 | `best/plus20_polish` | `plus20_polish.aig` |
| 20 | 1215 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 1192 | `best/d21_polish` | `d21_polish.aig` |
| 22 | 1181 | `best/plus2_polish` | `plus2_polish.aig` |
| 25 | 1140 | `best/plus5_polish` | `plus5_polish.aig` |
| 28 | 1136 | `best/d28_polish` | `d28_polish.aig` |
| 30 | 1130 | `best/plus10_polish` | `plus10_polish.aig` |
| 34 | 1123 | `best/d76_polish` | `d76_polish.aig` |
| 37 | 1111 | `small/plus2_polish` | `plus2_polish.aig` |
| 41 | 1108 | `small/plus20_polish` | `plus20_polish.aig` |

### ex237

score 59.15 · VBS depths 27 · covered 26 · front steps 16 · min depth 15 (3749 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 3749 | `best/dmin_polish` | `dmin_polish.aig` |
| 16 | 3697 | `best/d16_polish` | `d16_polish.aig` |
| 18 | 3292 | `fpunary/pow/deep-sop-ser+sg` | `ex237_pow_deep-sop-ser+sg.aig` |
| 19 | 3244 | `fpunary/pow/deep-sop-ser+dg` | `ex237_pow_deep-sop-ser+dg.aig` |
| 20 | 1424 | `best/dmin_polish` | `dmin_polish.aig` |
| 21 | 1413 | `best/d21_polish` | `d21_polish.aig` |
| 22 | 1387 | `best/plus2_polish` | `plus2_polish.aig` |
| 23 | 1374 | `small/dmin_polish` | `dmin_polish.aig` |
| 25 | 1365 | `best/plus5_polish` | `plus5_polish.aig` |
| 26 | 1363 | `best/d26_polish` | `d26_polish.aig` |
| 30 | 1352 | `best/plus10_polish` | `plus10_polish.aig` |
| 31 | 1323 | `small/d31_polish` | `d31_polish.aig` |
| 33 | 1322 | `small/plus0_polish` | `plus0_polish.aig` |
| 35 | 1314 | `small/plus5_polish` | `plus5_polish.aig` |
| 38 | 1312 | `small/d41_polish` | `d41_polish.aig` |
| 40 | 1310 | `small/plus20_polish` | `plus20_polish.aig` |

### ex238

score 59.70 · VBS depths 20 · covered 20 · front steps 12 · min depth 12 (2438 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2438 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 2211 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 2199 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 2198 | `best/d15_polish` | `d15_polish.aig` |
| 17 | 2195 | `best/plus10_polish` | `plus10_polish.aig` |
| 20 | 2108 | `fpunary/pow/mux-sop-ser` | `ex238_pow_mux-sop-ser.aig` |
| 22 | 1556 | `fpunary/pow/bip34-sop-par+dg` | `ex238_pow_bip34-sop-par+dg.aig` |
| 23 | 1489 | `fpunary/pow/bip34-sop-ser+sg` | `ex238_pow_bip34-sop-ser+sg.aig` |
| 25 | 1383 | `small/dmin_polish` | `dmin_polish.aig` |
| 29 | 1356 | `small/d29_polish` | `d29_polish.aig` |
| 37 | 1353 | `small/plus5_polish` | `plus5_polish.aig` |
| 40 | 1350 | `small/d42_polish` | `d42_polish.aig` |

### ex239

score 48.80 · VBS depths 15 · covered 13 · front steps 12 · min depth 16 (3914 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 3914 | `best/dmin_polish` | `dmin_polish.aig` |
| 17 | 3355 | `best/plus0_polish` | `plus0_polish.aig` |
| 18 | 3236 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 3205 | `best/d19_polish` | `d19_polish.aig` |
| 21 | 3203 | `best/d21_polish` | `d21_polish.aig` |
| 22 | 1904 | `fpunary/pow/bip44-sop-par+sg` | `ex239_pow_bip44-sop-par+sg.aig` |
| 24 | 1780 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 1767 | `small/d26_polish` | `d26_polish.aig` |
| 27 | 1737 | `small/d27_polish` | `d27_polish.aig` |
| 29 | 1711 | `small/d29_polish` | `d29_polish.aig` |
| 34 | 1709 | `small/plus0_polish` | `plus0_polish.aig` |
| 36 | 1698 | `small/plus20_polish` | `plus20_polish.aig` |

### ex240

score 57.38 · VBS depths 32 · covered 32 · front steps 20 · min depth 14 (2539 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2539 | `gpu-fam-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 2460 | `gpu-fam-vbs6/L14/d15_polish` | `d15_polish.aig` |
| 16 | 2454 | `gpu-fam-plus/L14/plus2_polish` | `plus2_polish.aig` |
| 19 | 2396 | `gpu-fam-plus/L14/plus20_polish` | `plus20_polish.aig` |
| 24 | 1473 | `gpu-fam-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 1186 | `gpu-fam-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 26 | 1117 | `gpu-fam-vbs6/L25/d26_polish` | `d26_polish.aig` |
| 27 | 1055 | `gpu-fam-plus/L25/plus2_polish` | `plus2_polish.aig` |
| 28 | 1012 | `gpu-fam-plus/L26/plus2_polish` | `plus2_polish.aig` |
| 29 | 605 | `fp8bin/add2_r+dch+syn8` | `ex240_add2_r+dch+syn8.aig` |
| 31 | 479 | `best/dmin_polish` | `dmin_polish.aig` |
| 32 | 459 | `best/d32_polish` | `d32_polish.aig` |
| 33 | 451 | `best/plus2_polish` | `plus2_polish.aig` |
| 36 | 404 | `best/plus5_polish` | `plus5_polish.aig` |
| 41 | 401 | `small/dmin_polish` | `dmin_polish.aig` |
| 44 | 357 | `small/d44_polish` | `d44_polish.aig` |
| 46 | 343 | `small/d46_polish` | `d46_polish.aig` |
| 51 | 338 | `small/d53_sweep` | `d53_sweep.aig` |
| 53 | 329 | `small/d53_polish` | `d53_polish.aig` |
| 55 | 326 | `small/plus5_polish` | `plus5_polish.aig` |

### ex241

score 70.80 · VBS depths 15 · covered 15 · front steps 11 · min depth 12 (993 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 993 | `gpu-fam-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 972 | `gpu-fam-vbs6/L12/d13_polish` | `d13_polish.aig` |
| 15 | 371 | `gpu-fam-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 357 | `gpu-fam-vbs6/L15/d16_polish` | `d16_polish.aig` |
| 17 | 326 | `gpu-fam-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 324 | `gpu-fam-vbs6/L17/d18_sweep` | `d18_sweep.aig` |
| 19 | 308 | `gpu-fam-vbs6/L16/d19_polish` | `d19_polish.aig` |
| 21 | 292 | `gpu-fam-plus/L16/plus5_polish` | `plus5_polish.aig` |
| 23 | 291 | `gpu-fam-vbs6/L16/d26_polish` | `d26_polish.aig` |
| 26 | 290 | `gpu-fam-plus/L16/plus10_polish` | `plus10_polish.aig` |
| 40 | 288 | `best/plus20_polish` | `plus20_polish.aig` |

### ex242

score 70.40 · VBS depths 15 · covered 15 · front steps 8 · min depth 12 (991 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 991 | `gpu-fam-plus/L12/dmin_polish` | `dmin_polish.aig` |
| 14 | 986 | `gpu-fam-plus/L12/plus2_polish` | `plus2_polish.aig` |
| 16 | 337 | `gpu-fam-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 310 | `gpu-fam-vbs6/L18/dmin_polish` | `dmin_polish.aig` |
| 18 | 306 | `gpu-fam-vbs6/L17/d18_polish` | `d18_polish.aig` |
| 20 | 298 | `gpu-fam-vbs6/L17/d20_polish` | `d20_polish.aig` |
| 22 | 296 | `gpu-fam-plus/L17/plus5_polish` | `plus5_polish.aig` |
| 27 | 292 | `best/plus20_polish` | `plus20_polish.aig` |

### ex243

score 105.01 · VBS depths 78 · covered 78 · front steps 23 · min depth 14 (2487 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2487 | `gpu-fam-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 2445 | `gpu-fam-vbs6/L14/d15_polish` | `d15_polish.aig` |
| 16 | 2421 | `gpu-fam-plus/L14/plus2_polish` | `plus2_polish.aig` |
| 18 | 1309 | `gpu-fam-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 20 | 1245 | `gpu-fam-vbs6/L18/d20_polish` | `d20_polish.aig` |
| 23 | 1217 | `gpu-fam-plus/L18/plus5_polish` | `plus5_polish.aig` |
| 27 | 1209 | `gpu-fam-vbs6/L18/d147_polish` | `d147_polish.aig` |
| 28 | 1206 | `gpu-fam-plus/L18/plus20_polish` | `plus20_polish.aig` |
| 37 | 1178 | `gpu-fam-plus/L35/plus2_polish` | `plus2_polish.aig` |
| 39 | 1143 | `gpu-fam-plus/L39/plus0_polish` | `plus0_polish.aig` |
| 40 | 1090 | `gpu-fam-plus/L35/plus5_polish` | `plus5_polish.aig` |
| 44 | 1050 | `gpu-fam-plus/L39/plus5_polish` | `plus5_polish.aig` |
| 48 | 972 | `best/dmin_polish` | `dmin_polish.aig` |
| 49 | 944 | `best/plus0_polish` | `plus0_polish.aig` |
| 51 | 901 | `best/plus2_polish` | `plus2_polish.aig` |
| 54 | 819 | `best/plus5_polish` | `plus5_polish.aig` |
| 62 | 788 | `best/d63_polish` | `d63_polish.aig` |
| 68 | 787 | `best/plus20_polish` | `plus20_polish.aig` |
| 69 | 786 | `best/d113_polish` | `d113_polish.aig` |
| 70 | 782 | `best/d186_polish` | `d186_polish.aig` |
| 151 | 768 | `small/d157_sweep` | `d157_sweep.aig` |
| 156 | 760 | `small/plus10_sweep` | `plus10_sweep.aig` |
| 157 | 747 | `small/d157_polish` | `d157_polish.aig` |

### ex244

score 60.88 · VBS depths 17 · covered 17 · front steps 17 · min depth 11 (592 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 592 | `gpu-fam-vbs6/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 541 | `gpu-fam-vbs6/L11/d12_polish` | `d12_polish.aig` |
| 13 | 524 | `gpu-fam-plus/L11/plus2_polish` | `plus2_polish.aig` |
| 15 | 512 | `gpu-fam-plus/L11/plus5_polish` | `plus5_polish.aig` |
| 16 | 510 | `gpu-fam-vbs6/L11/d21_polish` | `d21_polish.aig` |
| 18 | 386 | `gpu-fam-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 20 | 341 | `gpu-fam-vbs6/L18/d20_polish` | `d20_polish.aig` |
| 21 | 329 | `best/plus0_polish` | `plus0_polish.aig` |
| 22 | 322 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 299 | `best/plus2_polish` | `plus2_polish.aig` |
| 24 | 281 | `fp8bin/abctab_r+dch+dchg` | `ex244_abctab_r+dch+dchg.aig` |
| 25 | 252 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 250 | `small/d26_polish` | `d26_polish.aig` |
| 29 | 238 | `small/d30_sweep` | `d30_sweep.aig` |
| 30 | 234 | `small/d30_polish` | `d30_polish.aig` |
| 32 | 231 | `small/d32_polish` | `d32_polish.aig` |
| 36 | 227 | `small/plus10_polish` | `plus10_polish.aig` |

### ex245

score 44.45 · VBS depths 20 · covered 20 · front steps 20 · min depth 12 (1223 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1223 | `gpu-fam-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 1170 | `gpu-fam-vbs6/L12/d13_polish` | `d13_polish.aig` |
| 14 | 1142 | `gpu-fam-plus/L12/plus2_polish` | `plus2_polish.aig` |
| 15 | 1110 | `gpu-fam-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 17 | 1062 | `gpu-fam-vbs6/L15/d17_polish` | `d17_polish.aig` |
| 20 | 1029 | `gpu-fam-plus/L15/plus5_polish` | `plus5_polish.aig` |
| 21 | 1027 | `gpu-fam-vbs6/L15/d22_polish` | `d22_polish.aig` |
| 23 | 726 | `gpu-fam-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 24 | 652 | `best/d24_polish` | `d24_polish.aig` |
| 25 | 607 | `best/plus2_polish` | `plus2_polish.aig` |
| 26 | 589 | `best/d26_polish` | `d26_polish.aig` |
| 28 | 505 | `fp8bin/add2_r+dch+syn8` | `ex245_add2_r+dch+syn8.aig` |
| 30 | 489 | `fp8bin/add2_r+dch+k10` | `ex245_add2_r+dch+k10.aig` |
| 31 | 459 | `fp8bin/add2_r+dch+g8` | `ex245_add2_r+dch+g8.aig` |
| 34 | 397 | `fp8bin/add2_p+dch+dchg` | `ex245_add2_p+dch+dchg.aig` |
| 37 | 395 | `fp8bin/r+dch+dchg` | `ex245_r+dch+dchg.aig` |
| 41 | 349 | `small/d41_polish` | `d41_polish.aig` |
| 45 | 321 | `small/d45_polish` | `d45_polish.aig` |
| 54 | 307 | `small/plus2_polish` | `plus2_polish.aig` |
| 55 | 306 | `small/plus0_polish` | `plus0_polish.aig` |

### ex246

score 61.55 · VBS depths 11 · covered 11 · front steps 11 · min depth 11 (617 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 617 | `gpu-fam-plus/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 321 | `gpu-fam-plus/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 282 | `gpu-fam-plus/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 271 | `gpu-fam-vbs6/L13/d14_polish` | `d14_polish.aig` |
| 15 | 225 | `gpu-fam-plus/L15/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 207 | `best/d17_polish` | `d17_polish.aig` |
| 18 | 206 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 203 | `best/d19_polish` | `d19_polish.aig` |
| 20 | 202 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 199 | `best/plus10_polish` | `plus10_polish.aig` |
| 26 | 196 | `small/d26_polish` | `d26_polish.aig` |

### ex247

score 68.00 · VBS depths 16 · covered 16 · front steps 10 · min depth 11 (738 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 738 | `gpu-fam-plus/L11/plus0_polish` | `plus0_polish.aig` |
| 12 | 389 | `gpu-fam-plus/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 348 | `gpu-fam-vbs6/L12/d13_polish` | `d13_polish.aig` |
| 14 | 311 | `gpu-fam-vbs6/L13/d14_polish` | `d14_polish.aig` |
| 15 | 236 | `gpu-fam-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 212 | `gpu-fam-vbs6/L15/d16_polish` | `d16_polish.aig` |
| 18 | 204 | `gpu-fam-vbs6/L15/d18_polish` | `d18_polish.aig` |
| 22 | 198 | `best/d22_polish` | `d22_polish.aig` |
| 24 | 197 | `best/d32_polish` | `d32_polish.aig` |
| 31 | 196 | `small/d32_polish` | `d32_polish.aig` |

### ex248

score 46.62 · VBS depths 16 · covered 16 · front steps 11 · min depth 13 (2739 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2739 | `gpu-fam-vbs6/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1927 | `gpu-fam-vbs6/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 1921 | `gpu-fam-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 579 | `gpu-fam-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 370 | `best/plus0_polish` | `plus0_polish.aig` |
| 18 | 363 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 355 | `best/plus2_polish` | `plus2_polish.aig` |
| 20 | 351 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 340 | `best/plus5_polish` | `plus5_polish.aig` |
| 24 | 339 | `best/plus10_polish` | `plus10_polish.aig` |
| 50 | 328 | `small/plus0_polish` | `plus0_polish.aig` |

### ex249

score 62.00 · VBS depths 11 · covered 11 · front steps 12 · min depth 10 (295 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 295 | `gpu-fam-plus/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 273 | `gpu-fam-vbs6/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 252 | `gpu-fam-plus/L10/plus2_polish` | `plus2_polish.aig` |
| 13 | 242 | `gpu-fam-vbs6/L10/d13_polish` | `d13_polish.aig` |
| 14 | 194 | `best/plus0_polish` | `plus0_polish.aig` |
| 15 | 168 | `best/d15_polish` | `d15_polish.aig` |
| 16 | 167 | `best/plus2_polish` | `plus2_polish.aig` |
| 17 | 162 | `best/d17_polish` | `d17_polish.aig` |
| 21 | 159 | `best/d24_polish` | `d24_polish.aig` |
| 24 | 156 | `small/d24_polish` | `d24_polish.aig` |
| 26 | 154 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 153 | `small/plus0_polish` | `plus0_polish.aig` |

### ex250

score 45.20 · VBS depths 20 · covered 20 · front steps 9 · min depth 13 (1583 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1583 | `gpu-fam-vbs6/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1385 | `gpu-fam-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 1374 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 21 | 1368 | `gpu-fam-vbs6/L19/d31_polish` | `d31_polish.aig` |
| 22 | 474 | `gpu-fam-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 23 | 466 | `gpu-fam-vbs6/L22/d23_polish` | `d23_polish.aig` |
| 24 | 460 | `gpu-fam-plus/L22/plus2_polish` | `plus2_polish.aig` |
| 26 | 442 | `gpu-fam-vbs6/L22/d26_polish` | `d26_polish.aig` |
| 35 | 434 | `small/plus2_polish` | `plus2_polish.aig` |

### ex251

score 123.50 · VBS depths 18 · covered 18 · front steps 10 · min depth 13 (2920 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2920 | `gpu-fam-plus/L13/plus0_polish` | `plus0_polish.aig` |
| 14 | 2186 | `gpu-fam-plus/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 2159 | `gpu-fam-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 17 | 2156 | `gpu-fam-plus/L15/plus2_polish` | `plus2_polish.aig` |
| 19 | 335 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 21 | 307 | `gpu-fam-vbs6/L19/d21_polish` | `d21_polish.aig` |
| 23 | 294 | `gpu-fam-plus/L19/plus5_sweep` | `plus5_sweep.aig` |
| 24 | 287 | `gpu-fam-vbs6/L19/d24_polish` | `d24_polish.aig` |
| 27 | 278 | `gpu-fam-vbs6/L19/d27_polish` | `d27_polish.aig` |
| 28 | 266 | `fam/dotfma_product:fx-fx-arr0-parallel+dg+deep4` | `product-fx-fx-arr0-parallel+dg+deep4.aig` |

### ex252

score 96.00 · VBS depths 13 · covered 13 · front steps 10 · min depth 13 (1069 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1069 | `gpu-fam-plus/L13/plus0_polish` | `plus0_polish.aig` |
| 14 | 1053 | `gpu-fam-vbs6/L13/d14_polish` | `d14_polish.aig` |
| 15 | 272 | `gpu-fam-vbs6/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 247 | `gpu-fam-vbs6/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 150 | `gpu-fam-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 144 | `gpu-fam-vbs6/L17/d18_sweep` | `d18_sweep.aig` |
| 19 | 139 | `small/d19_polish` | `d19_polish.aig` |
| 20 | 138 | `gpu-fam-vbs6/L17/d20_sweep` | `d20_sweep.aig` |
| 22 | 136 | `gpu-fam-plus/L17/plus5_sweep` | `plus5_sweep.aig` |
| 23 | 133 | `best/d24_polish` | `d24_polish.aig` |

### ex253

score 90.50 · VBS depths 10 · covered 10 · front steps 7 · min depth 12 (179 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 179 | `gpu-fam-plus/L12/plus0_sweep` | `plus0_sweep.aig` |
| 15 | 154 | `gpu-fam-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 150 | `gpu-fam-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 115 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 113 | `gpu-fam-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 42.77 · VBS depths 30 · covered 30 · front steps 14 · min depth 14 (3100 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3100 | `gpu-fam-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 18 | 3095 | `gpu-fam-plus/L14/plus5_polish` | `plus5_polish.aig` |
| 19 | 3089 | `gpu-fam-vbs6/L14/d71_polish` | `d71_polish.aig` |
| 21 | 2660 | `gpu-fam-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 2601 | `gpu-fam-vbs6/L22/d22_polish` | `d22_polish.aig` |
| 23 | 2549 | `gpu-fam-plus/L21/plus2_polish` | `plus2_polish.aig` |
| 24 | 854 | `gpu-fam-vbs6/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 844 | `fam/dotfma_grid:fx-arrc1-fx-cut+deep+g6` | `grid-fx-arrc1-fx-cut+deep+g6.aig` |
| 26 | 767 | `gpu-fam-plus/L24/plus2_polish` | `plus2_polish.aig` |
| 29 | 703 | `gpu-fam-plus/L24/plus5_polish` | `plus5_polish.aig` |
| 32 | 667 | `gpu-fam-vbs6/L24/d32_polish` | `d32_polish.aig` |
| 38 | 645 | `fam/dotfma_grid:fx-arrc1-sop-cut+deep` | `grid-fx-arrc1-sop-cut+deep.aig` |
| 40 | 631 | `fam/dotfma_grid:fx-arrc1-fx-cut+deep` | `grid-fx-arrc1-fx-cut+deep.aig` |
| 44 | 630 | `fam/dotfma_grid:fx-arr0-fx-cut+deep` | `grid-fx-arr0-fx-cut+deep.aig` |

### ex255

score 61.83 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (236 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 236 | `gpu-mulsq/flat_sop.fxM8+dchif@8/dmin_polish` | `dmin_polish.aig` |
| 9 | 233 | `gpu-mulsq/flat_sop.fxs+dchif8@8/d9_polish` | `d9_polish.aig` |
| 10 | 231 | `gpu-mulsq/flat_sop.fxs+dchif8@8/d10_polish` | `d10_polish.aig` |
| 11 | 92 | `gpu-mulsq/struct_and.tdm.bk.area+dch_sopb@11/dmin_polish` | `dmin_polish.aig` |
| 12 | 86 | `best/plus0_polish` | `plus0_polish.aig` |
| 13 | 84 | `best/d13_polish` | `d13_polish.aig` |
| 15 | 82 | `best/plus5_sweep` | `plus5_sweep.aig` |

### ex256

score 61.56 · VBS depths 9 · covered 9 · front steps 9 · min depth 11 (1201 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1201 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@11/dmin_polish` | `dmin_polish.aig` |
| 12 | 1144 | `gpu-mulsq/flat_sop.nofx+dch_sopb@12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1136 | `gpu-mulsq/flat_sop.nofx+dchif8@12/d20_polish` | `d20_polish.aig` |
| 14 | 164 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif@14/dmin_polish` | `dmin_polish.aig` |
| 15 | 156 | `best/plus0_polish` | `plus0_polish.aig` |
| 16 | 151 | `small/d16_sweep` | `d16_sweep.aig` |
| 17 | 149 | `best/plus2_polish` | `plus2_polish.aig` |
| 18 | 146 | `small/d18_polish` | `d18_polish.aig` |
| 19 | 145 | `intarith/and-tdm-ripple-area` | `ex256_and-tdm-ripple-area.aig` |

### ex257

score 81.91 · VBS depths 11 · covered 11 · front steps 10 · min depth 13 (4789 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 4789 | `gpu-mulsq/flat_sop.fxM2+dch_sopb@13/dmin_polish` | `dmin_polish.aig` |
| 14 | 4440 | `gpu-mulsq/flat_sop.fxs+dch_sopb@14/dmin_polish` | `dmin_polish.aig` |
| 15 | 264 | `gpu-mulsq/struct_and.dadda.arr0.area+dch_sopb@15/dmin_polish` | `dmin_polish.aig` |
| 16 | 246 | `gpu-mulsq/struct_and.dadda.arr0.area+dch_sopb@15/d16_polish` | `d16_polish.aig` |
| 17 | 240 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.area+dch_sopb@16/d17_sweep` | `d17_sweep.aig` |
| 18 | 234 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 228 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 20 | 226 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 222 | `best/plus5_polish` | `plus5_polish.aig` |
| 23 | 221 | `best/plus10_polish` | `plus10_polish.aig` |

### ex258

score 79.93 · VBS depths 15 · covered 15 · front steps 10 · min depth 15 (20545 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 20545 | `gpu-mulsq/flat_isop.msb.auto+dch_sopb@15/dmin_polish` | `dmin_polish.aig` |
| 16 | 15740 | `gpu-mulsq/flat_sop.fxs+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 18 | 355 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/dmin_polish` | `dmin_polish.aig` |
| 19 | 344 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d19_polish` | `d19_polish.aig` |
| 20 | 340 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 331 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d21_polish` | `d21_polish.aig` |
| 22 | 327 | `small/d22_sweep` | `d22_sweep.aig` |
| 24 | 320 | `best/plus5_polish` | `plus5_polish.aig` |
| 26 | 317 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d27_polish` | `d27_polish.aig` |
| 27 | 315 | `intarith/and-tdm-ripple-area` | `ex258_and-tdm-ripple-area.aig` |

### ex259

score 87.57 · VBS depths 14 · covered 14 · front steps 13 · min depth 17 (80748 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 80748 | `mulsq/flat:isop.lsb.auto+dch_sopb` | `p_flat_isop.lsb.auto+dch_sopb.aig` |
| 18 | 57895 | `mulsq/flat:sop.fx+dch_sopb` | `p_flat_sop.fx+dch_sopb.aig` |
| 19 | 494 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@19/dmin_polish` | `dmin_polish.aig` |
| 20 | 472 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@19/d20_polish` | `d20_polish.aig` |
| 21 | 461 | `small/dmin_polish` | `dmin_polish.aig` |
| 22 | 454 | `small/d22_polish` | `d22_polish.aig` |
| 23 | 447 | `intarith/and-dadda-hyb4-sklansky-area+drw` | `ex259_and-dadda-hyb4-sklansky-area+drw.aig` |
| 24 | 439 | `small/d24_polish` | `d24_polish.aig` |
| 25 | 436 | `best/plus5_polish` | `plus5_polish.aig` |
| 26 | 435 | `best/d27_sweep` | `d27_sweep.aig` |
| 27 | 432 | `best/d27_polish` | `d27_polish.aig` |
| 29 | 429 | `small/d29_sweep` | `d29_sweep.aig` |
| 31 | 424 | `intarith/and-tdm-ripple-area` | `ex259_and-tdm-ripple-area.aig` |

### ex260

score 48.80 · VBS depths 5 · covered 5 · front steps 7 · min depth 8 (210 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 210 | `gpu-mulsq/flat_sop.fxs+dchif8@8/d11_sweep` | `d11_sweep.aig` |
| 9 | 203 | `best/d11_sweep` | `d11_sweep.aig` |
| 10 | 200 | `best/d10_polish` | `d10_polish.aig` |
| 11 | 96 | `gpu-mulsq/struct_and.dadda.arr0.area+dch_sopb@11/dmin_sweep` | `dmin_sweep.aig` |
| 12 | 92 | `best/dmin_sweep` | `dmin_sweep.aig` |
| 13 | 88 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 15 | 84 | `best/plus2_sweep` | `plus2_sweep.aig` |

### ex261

score 67.38 · VBS depths 13 · covered 12 · front steps 7 · min depth 11 (839 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 839 | `gpu-mulsq/flat_sop.fxs+dch_sopb@11/dmin_polish` | `dmin_polish.aig` |
| 12 | 831 | `gpu-mulsq/flat_sop.fxs+dch_sopb@11/d12_polish` | `d12_polish.aig` |
| 14 | 164 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif8@14/dmin_sweep` | `dmin_sweep.aig` |
| 15 | 155 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 16 | 151 | `best/d16_polish` | `d16_polish.aig` |
| 17 | 149 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif8@14/d17_sweep` | `d17_sweep.aig` |
| 19 | 145 | `intarith/and-tdm-ripple-area` | `ex261_and-tdm-ripple-area.aig` |

### ex262

score 83.00 · VBS depths 15 · covered 15 · front steps 9 · min depth 13 (3199 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3199 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@13/dmin_polish` | `dmin_polish.aig` |
| 14 | 3184 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@13/d14_polish` | `d14_polish.aig` |
| 16 | 248 | `gpu-mulsq/struct_and.dadda.csel8-arr0.depth+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 241 | `small/dmin_polish` | `dmin_polish.aig` |
| 18 | 237 | `small/d18_sweep` | `d18_sweep.aig` |
| 19 | 229 | `best/plus2_polish` | `plus2_polish.aig` |
| 20 | 227 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 224 | `best/plus5_polish` | `plus5_polish.aig` |
| 23 | 222 | `intarith/and-tdm-ripple-area` | `ex262_and-tdm-ripple-area.aig` |

### ex263

score 78.82 · VBS depths 17 · covered 17 · front steps 10 · min depth 15 (15371 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 15371 | `gpu-mulsq/flat_isop.msb.auto+dch_sopb@15/dmin_polish` | `dmin_polish.aig` |
| 16 | 12470 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 12469 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@16/d17_polish` | `d17_polish.aig` |
| 18 | 357 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@18/dmin_polish` | `dmin_polish.aig` |
| 19 | 346 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@18/d19_sweep` | `d19_sweep.aig` |
| 21 | 331 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 23 | 324 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 322 | `small/d24_polish` | `d24_polish.aig` |
| 26 | 318 | `best/plus5_polish` | `plus5_polish.aig` |
| 27 | 315 | `intarith/and-tdm-ripple-area` | `ex263_and-tdm-ripple-area.aig` |

### ex264

score 84.67 · VBS depths 21 · covered 21 · front steps 11 · min depth 17 (62345 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 62345 | `mulsq/flat:isop.msb.auto+dch_sopb` | `p_flat_isop.msb.auto+dch_sopb.aig` |
| 18 | 46352 | `gpu-mulsq/flat_sop.fxM2+dch_sopb@18/dmin_polish` | `dmin_polish.aig` |
| 19 | 489 | `gpu-mulsq/struct_and.dadda.arr1.area+dch_sopb@19/dmin_polish` | `dmin_polish.aig` |
| 20 | 466 | `gpu-mulsq/struct_and.dadda.arr1.area+dch_sopb@19/d20_polish` | `d20_polish.aig` |
| 22 | 447 | `small/d22_sweep` | `d22_sweep.aig` |
| 24 | 445 | `best/plus2_polish` | `plus2_polish.aig` |
| 25 | 438 | `gpu-mulsq/struct_and.dadda.arr1.area+dch_sopb@19/d25_polish` | `d25_polish.aig` |
| 26 | 433 | `small/d26_polish` | `d26_polish.aig` |
| 29 | 430 | `best/plus10_sweep` | `plus10_sweep.aig` |
| 30 | 429 | `best/plus10_sweep` | `plus10_sweep.aig` |
| 31 | 424 | `intarith/and-tdm-ripple-area` | `ex264_and-tdm-ripple-area.aig` |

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

### ex270

score 67.38 · VBS depths 13 · covered 13 · front steps 9 · min depth 9 (411 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 411 | `gpu-mulsq/flat_sop.nofx+dchif8@9/dmin_polish` | `dmin_polish.aig` |
| 10 | 398 | `gpu-mulsq/flat_sop.nofx+dchif8@9/d10_polish` | `d10_polish.aig` |
| 13 | 233 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 218 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/d14_polish` | `d14_polish.aig` |
| 15 | 209 | `gpu-mulsq/struct_fold.tdm.arr0.depth+dch_sopb@14/d15_polish` | `d15_polish.aig` |
| 16 | 193 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/d16_polish` | `d16_polish.aig` |
| 18 | 188 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/d18_polish` | `d18_polish.aig` |
| 19 | 184 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/d19_polish` | `d19_polish.aig` |
| 24 | 178 | `small/plus0_polish` | `plus0_polish.aig` |

### ex271

score 80.73 · VBS depths 30 · covered 30 · front steps 20 · min depth 11 (1789 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1789 | `gpu-mulsq/flat_sop.fxM8+dchif8@11/dmin_polish` | `dmin_polish.aig` |
| 12 | 1708 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 1697 | `best/plus2_polish` | `plus2_polish.aig` |
| 16 | 405 | `gpu-mulsq/struct_fold.dadda.hyb4-sklansky.area+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 363 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 354 | `best/d18_sweep` | `d18_sweep.aig` |
| 19 | 349 | `small/d19_sweep` | `d19_sweep.aig` |
| 20 | 340 | `small/d20_sweep` | `d20_sweep.aig` |
| 21 | 332 | `best/plus0_polish` | `plus0_polish.aig` |
| 22 | 330 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 327 | `small/d23_polish` | `d23_polish.aig` |
| 24 | 325 | `small/d24_polish` | `d24_polish.aig` |
| 25 | 324 | `small/d25_polish` | `d25_polish.aig` |
| 26 | 323 | `best/plus5_polish` | `plus5_polish.aig` |
| 27 | 321 | `best/d27_polish` | `d27_polish.aig` |
| 28 | 317 | `small/d28_polish` | `d28_polish.aig` |
| 29 | 316 | `small/d29_polish` | `d29_polish.aig` |
| 30 | 315 | `small/d30_polish` | `d30_polish.aig` |
| 31 | 311 | `small/d31_polish` | `d31_polish.aig` |
| 32 | 306 | `small/plus0_polish` | `plus0_polish.aig` |

### ex272

score 74.50 · VBS depths 22 · covered 21 · front steps 18 · min depth 14 (5995 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 5995 | `best/dmin_polish` | `dmin_polish.aig` |
| 17 | 4687 | `small/dmin_polish` | `dmin_polish.aig` |
| 18 | 599 | `gpu-mulsq/struct_fold.dadda.arr1.depth+synif@18/dmin_polish` | `dmin_polish.aig` |
| 19 | 554 | `gpu-mulsq/struct_fold.dadda.arr1.depth+synif@18/d19_polish` | `d19_polish.aig` |
| 20 | 537 | `gpu-mulsq/struct_fold.dadda.hyb6-bk.depth+dch_sopb@19/d20_polish` | `d20_polish.aig` |
| 21 | 529 | `small/d21_polish` | `d21_polish.aig` |
| 22 | 516 | `small/d22_polish` | `d22_polish.aig` |
| 24 | 503 | `small/d24_polish` | `d24_polish.aig` |
| 25 | 496 | `small/d25_polish` | `d25_polish.aig` |
| 26 | 494 | `small/d26_polish` | `d26_polish.aig` |
| 27 | 489 | `small/d27_polish` | `d27_polish.aig` |
| 28 | 486 | `small/d28_polish` | `d28_polish.aig` |
| 29 | 485 | `small/d29_polish` | `d29_polish.aig` |
| 31 | 482 | `small/d31_polish` | `d31_polish.aig` |
| 35 | 476 | `small/d35_polish` | `d35_polish.aig` |
| 36 | 474 | `small/d36_polish` | `d36_polish.aig` |
| 37 | 472 | `small/d37_polish` | `d37_polish.aig` |
| 40 | 466 | `small/plus0_polish` | `plus0_polish.aig` |

### ex273

score 76.48 · VBS depths 23 · covered 22 · front steps 17 · min depth 16 (23886 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 23886 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 23863 | `gpu-mulsq/flat_sop.fxM8+dch_sopb@16/d17_polish` | `d17_polish.aig` |
| 20 | 829 | `gpu-mulsq/struct_fold.dadda.hyb4-sklansky.depth+dch_sopb@20/dmin_polish` | `dmin_polish.aig` |
| 21 | 775 | `gpu-mulsq/struct_fold.dadda.hyb4-sklansky.depth+dch_sopb@20/d21_polish` | `d21_polish.aig` |
| 22 | 761 | `small/dmin_polish` | `dmin_polish.aig` |
| 23 | 735 | `best/d23_polish` | `d23_polish.aig` |
| 24 | 717 | `small/d24_polish` | `d24_polish.aig` |
| 25 | 709 | `small/d25_polish` | `d25_polish.aig` |
| 26 | 704 | `small/d26_polish` | `d26_polish.aig` |
| 27 | 698 | `small/d27_polish` | `d27_polish.aig` |
| 29 | 692 | `small/d29_polish` | `d29_polish.aig` |
| 31 | 690 | `small/d31_polish` | `d31_polish.aig` |
| 32 | 686 | `small/d32_polish` | `d32_polish.aig` |
| 37 | 678 | `small/d37_polish` | `d37_polish.aig` |
| 39 | 675 | `small/d39_polish` | `d39_polish.aig` |
| 40 | 673 | `small/d46_polish` | `d46_polish.aig` |
| 48 | 658 | `small/plus0_polish` | `plus0_polish.aig` |

### ex274

score 82.83 · VBS depths 29 · covered 28 · front steps 20 · min depth 18 (80185 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 80185 | `mulsq/flat:sop.fx+dch_sopb` | `p_flat_sop.fx+dch_sopb.aig` |
| 21 | 1164 | `gpu-mulsq/struct_fold.dadda.arr0.depth+dch_sopb@21/dmin_polish` | `dmin_polish.aig` |
| 22 | 1026 | `best/dmin_polish` | `dmin_polish.aig` |
| 23 | 994 | `best/d23_polish` | `d23_polish.aig` |
| 24 | 975 | `best/d24_polish` | `d24_polish.aig` |
| 25 | 962 | `best/plus0_polish` | `plus0_polish.aig` |
| 26 | 957 | `best/d26_polish` | `d26_polish.aig` |
| 27 | 949 | `best/plus2_polish` | `plus2_polish.aig` |
| 30 | 933 | `small/d30_sweep` | `d30_sweep.aig` |
| 33 | 927 | `small/d33_sweep` | `d33_sweep.aig` |
| 34 | 926 | `small/d34_polish` | `d34_polish.aig` |
| 35 | 922 | `small/d35_sweep` | `d35_sweep.aig` |
| 38 | 918 | `small/d38_polish` | `d38_polish.aig` |
| 41 | 913 | `small/d44_polish` | `d44_polish.aig` |
| 42 | 912 | `small/d47_polish` | `d47_polish.aig` |
| 47 | 910 | `best/d47_polish` | `d47_polish.aig` |
| 50 | 905 | `best/plus20_polish` | `plus20_polish.aig` |
| 51 | 903 | `best/d51_polish` | `d51_polish.aig` |
| 54 | 897 | `best/d54_polish` | `d54_polish.aig` |
| 56 | 882 | `small/plus0_polish` | `plus0_polish.aig` |

### ex275

score 91.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (36 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 36 | `fam/isqrt-polish:base-d6-a38-dg10-s0` | `isqrt-polish-base-d6-a38-dg10-s0.aig` |
| 7 | 35 | `fam/isqrt_abcsearch:rand` | `s2_L7.aig` |

### ex276

score 75.00 · VBS depths 9 · covered 9 · front steps 5 · min depth 8 (100 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 100 | `gpu-fam-plus/L8/plus0_sweep` | `plus0_sweep.aig` |
| 9 | 86 | `fam/isqrt-polish:base-d11-a81-resub6-s6` | `isqrt-polish-base-d11-a81-resub6-s6.aig` |
| 10 | 82 | `gpu-fam-plus/L11/dmin_sweep` | `dmin_sweep.aig` |
| 11 | 79 | `gpu-fam-vbs6/L10/d11_sweep` | `d11_sweep.aig` |
| 12 | 77 | `gpu-fam-plus/L10/plus2_sweep` | `plus2_sweep.aig` |

### ex277

score 69.58 · VBS depths 19 · covered 19 · front steps 12 · min depth 10 (241 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 241 | `gpu-fam-plus/L10/plus0_polish` | `plus0_polish.aig` |
| 11 | 209 | `gpu-fam-plus/L11/plus0_polish` | `plus0_polish.aig` |
| 12 | 194 | `gpu-fam-vbs6/L14/d12_polish` | `d12_polish.aig` |
| 14 | 192 | `gpu-fam-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 191 | `gpu-fam-vbs6/L14/d27_polish` | `d27_polish.aig` |
| 17 | 167 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 159 | `gpu-fam-vbs6/L17/d18_polish` | `d18_polish.aig` |
| 20 | 143 | `fam/isqrt-polish:base-d21-a164-deep-s8` | `isqrt-polish-base-d21-a164-deep-s8.aig` |
| 22 | 137 | `fam/isqrt-polish:base-d22-a140-deep-s7` | `isqrt-polish-base-d22-a140-deep-s7.aig` |
| 29 | 126 | `fam/isqrt-polish:base-d31-a146-deep-s15` | `isqrt-polish-base-d31-a146-deep-s15.aig` |
| 30 | 125 | `fam/isqrt-polish:base-d29-a126-deep-s10` | `isqrt-polish-base-d29-a126-deep-s10.aig` |
| 33 | 124 | `fam/isqrt-polish:base-d34-a125-deep-s11` | `isqrt-polish-base-d34-a125-deep-s11.aig` |

### ex278

score 73.78 · VBS depths 27 · covered 27 · front steps 20 · min depth 11 (657 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 657 | `gpu-fam-plus/L11/plus0_polish` | `plus0_polish.aig` |
| 12 | 451 | `gpu-fam-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 442 | `gpu-fam-vbs6/L12/d13_polish` | `d13_polish.aig` |
| 14 | 435 | `gpu-fam-plus/L14/plus0_sweep` | `plus0_sweep.aig` |
| 15 | 434 | `gpu-fam-vbs6/L14/d15_polish` | `d15_polish.aig` |
| 17 | 433 | `gpu-fam-plus/L14/plus5_polish` | `plus5_polish.aig` |
| 18 | 367 | `fam/isqrt-polish:base-d18-a399-dg3c8-s2` | `isqrt-polish-base-d18-a399-dg3c8-s2.aig` |
| 19 | 309 | `fam/isqrt-polish:base-d23-a278-deepg-s7` | `isqrt-polish-base-d23-a278-deepg-s7.aig` |
| 22 | 272 | `fam/isqrt-polish:base-d25-a273-deep-s8` | `isqrt-polish-base-d25-a273-deep-s8.aig` |
| 23 | 265 | `fam/isqrt-polish:base-d23-a278-deep-s7` | `isqrt-polish-base-d23-a278-deep-s7.aig` |
| 28 | 259 | `fam/isqrt-polish:base-d18-a367-deep-s3` | `isqrt-polish-base-d18-a367-deep-s3.aig` |
| 33 | 255 | `small/dmin_polish` | `dmin_polish.aig` |
| 35 | 222 | `small/d35_polish` | `d35_polish.aig` |
| 38 | 215 | `small/d38_polish` | `d38_polish.aig` |
| 39 | 214 | `small/d40_sweep` | `d40_sweep.aig` |
| 40 | 207 | `small/d40_polish` | `d40_polish.aig` |
| 41 | 202 | `small/d41_polish` | `d41_polish.aig` |
| 42 | 200 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 43 | 190 | `small/plus0_polish` | `plus0_polish.aig` |
| 45 | 177 | `fam/isqrt-polish:base-d35-a222-deep-s16` | `isqrt-polish-base-d35-a222-deep-s16.aig` |

### ex279

score 78.26 · VBS depths 39 · covered 39 · front steps 23 · min depth 13 (935 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 935 | `gpu-fam-plus/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 910 | `gpu-fam-vbs6/L13/d14_polish` | `d14_polish.aig` |
| 15 | 896 | `gpu-fam-vbs6/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 889 | `gpu-fam-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 20 | 628 | `fam/isqrt-polish:base-d20-a673-dg3c8-s3` | `isqrt-polish-base-d20-a673-dg3c8-s3.aig` |
| 21 | 544 | `fam/isqrt-polish:base-d21-a547-dg3c8-s4` | `isqrt-polish-base-d21-a547-dg3c8-s4.aig` |
| 25 | 470 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 26 | 456 | `best/plus0_polish` | `plus0_polish.aig` |
| 28 | 442 | `fam/isqrt-polish:base-d26-a456-deep-s13` | `isqrt-polish-base-d26-a456-deep-s13.aig` |
| 29 | 441 | `fam/isqrt-polish:base-d28-a453-deep-s14` | `isqrt-polish-base-d28-a453-deep-s14.aig` |
| 30 | 423 | `fam/isqrt-polish:base-d29-a441-deep-s12` | `isqrt-polish-base-d29-a441-deep-s12.aig` |
| 32 | 390 | `best/d32_polish` | `d32_polish.aig` |
| 36 | 387 | `intarith/radix4-tdm-arrc0+dc2b` | `ex279_radix4-tdm-arrc0+dc2b.aig` |
| 39 | 364 | `best/plus0_polish` | `plus0_polish.aig` |
| 40 | 336 | `fam/isqrt-polish:base-d30-a434-deep-s15` | `isqrt-polish-base-d30-a434-deep-s15.aig` |
| 45 | 294 | `small/d45_polish` | `d45_polish.aig` |
| 50 | 281 | `small/d50_polish` | `d50_polish.aig` |
| 53 | 264 | `small/d53_polish` | `d53_polish.aig` |
| 56 | 261 | `small/d56_polish` | `d56_polish.aig` |
| 61 | 253 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 62 | 250 | `small/d65_sweep` | `d65_sweep.aig` |
| 63 | 243 | `fam/isqrt-polish:base-d50-a281-deep-s23` | `isqrt-polish-base-d50-a281-deep-s23.aig` |
| 65 | 239 | `fam/isqrt-polish:base-d62-a250-deep-s26` | `isqrt-polish-base-d62-a250-deep-s26.aig` |

### ex280

score 58.30 · VBS depths 10 · covered 8 · front steps 9 · min depth 14 (390 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 390 | `structured/pq_bk+abcag` | `ex280_pq_bk+abcag.aig` |
| 16 | 160 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 155 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 18 | 145 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 20 | 136 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 133 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 120 | `small/d22_sweep` | `d22_sweep.aig` |
| 24 | 112 | `structured/pp_sklansky_bk_aoi+abcds` | `ex280_pp_sklansky_bk_aoi+abcds.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 62.17 · VBS depths 12 · covered 10 · front steps 11 · min depth 14 (568 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 568 | `structured/pq_bk+abcg` | `ex281_pq_bk+abcg.aig` |
| 15 | 403 | `structured/pq_bk+abcag` | `ex281_pq_bk+abcag.aig` |
| 16 | 190 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 189 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 175 | `best/d18_polish` | `d18_polish.aig` |
| 20 | 169 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 163 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 148 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 132 | `structured/pp_sklansky_direct_aoi+abca` | `ex281_pp_sklansky_direct_aoi+abca.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 62.00 · VBS depths 12 · covered 10 · front steps 10 · min depth 14 (541 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 541 | `structured/pq_bk+abcag` | `ex282_pq_bk+abcag.aig` |
| 16 | 213 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 208 | `structured/pp_sklansky_bk_aoi+abcg` | `ex282_pp_sklansky_bk_aoi+abcg.aig` |
| 18 | 192 | `best/plus2_polish` | `plus2_polish.aig` |
| 21 | 184 | `best/plus5_polish` | `plus5_polish.aig` |
| 22 | 179 | `best/d22_polish` | `d22_polish.aig` |
| 24 | 156 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 148 | `small/d26_polish` | `d26_polish.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 61.45 · VBS depths 11 · covered 9 · front steps 11 · min depth 15 (601 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 601 | `structured/pq_bk+abcag` | `ex283_pq_bk+abcag.aig` |
| 17 | 226 | `best/plus0_polish` | `plus0_polish.aig` |
| 18 | 215 | `best/d18_sweep` | `d18_sweep.aig` |
| 20 | 190 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 22 | 185 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 174 | `best/plus5_sweep` | `plus5_sweep.aig` |
| 25 | 169 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 163 | `small/d26_sweep` | `d26_sweep.aig` |
| 28 | 151 | `small/d28_sweep` | `d28_sweep.aig` |
| 30 | 150 | `best/plus10_sweep` | `plus10_sweep.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 64.53 · VBS depths 17 · covered 14 · front steps 10 · min depth 16 (839 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 839 | `structured/pq_bk+abcg` | `ex284_pq_bk+abcg.aig` |
| 17 | 803 | `structured/pq_bk+abcag` | `ex284_pq_bk+abcag.aig` |
| 18 | 235 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 20 | 213 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 22 | 199 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 183 | `best/plus5_polish` | `plus5_polish.aig` |
| 28 | 170 | `best/d28_sweep` | `d28_sweep.aig` |
| 30 | 164 | `best/d30_polish` | `d30_polish.aig` |
| 33 | 149 | `structured/pp_sklansky_sklansky_aoi+abcds` | `ex284_pp_sklansky_sklansky_aoi+abcds.aig` |
| 34 | 146 | `structured/pp_ripple_ripple_aoi+abca` | `ex284_pp_ripple_ripple_aoi+abca.aig` |

### ex285

score 20.50 · VBS depths 4 · covered 1 · front steps 2 · min depth 13 (186 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 186 | `small/dmin_polish` | `dmin_polish.aig` |
| 17 | 167 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex286

score 87.71 · VBS depths 7 · covered 7 · front steps 4 · min depth 11 (271 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 271 | `structured/bf_push2+abcg` | `ex286_bf_push2+abcg.aig` |
| 12 | 224 | `best/d12_polish` | `d12_polish.aig` |
| 13 | 216 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 188 | `structured/bf_aoi+abca` | `ex286_bf_aoi+abca.aig` |

### ex287

score 44.75 · VBS depths 4 · covered 2 · front steps 4 · min depth 13 (233 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 233 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 220 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 15 | 204 | `small/dmin_polish` | `dmin_polish.aig` |
| 16 | 197 | `structured/bf_maj+abcds` | `ex287_bf_maj+abcds.aig` |

### ex288

score 92.17 · VBS depths 6 · covered 6 · front steps 4 · min depth 11 (336 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 336 | `best/dmin_sweep` | `dmin_sweep.aig` |
| 12 | 287 | `best/d12_polish` | `d12_polish.aig` |
| 13 | 271 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 239 | `structured/bf_aoi+abca` | `ex288_bf_aoi+abca.aig` |

### ex289

score 84.50 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (370 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 370 | `structured/bf_merged_spec2+abcg` | `ex289_bf_merged_spec2+abcg.aig` |
| 12 | 320 | `structured/bf_merged_spec2+abcag` | `ex289_bf_merged_spec2+abcag.aig` |
| 13 | 301 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 269 | `structured/bf_merged_spec1+abcds` | `ex289_bf_merged_spec1+abcds.aig` |

### ex290

score 419.25 · VBS depths 4 · covered 3 · front steps 3 · min depth 13 (541 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 541 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 504 | `structured/rot_barrel_rev_barrel_rev_barrel_rev+abcds+abcds300` | `ex290_rot_barrel_rev_barrel_rev_barrel_rev+abcds+abcds300.aig` |
| 15 | 500 | `small/plus0_polish` | `plus0_polish.aig` |

### ex291

score 810.50 · VBS depths 8 · covered 8 · front steps 4 · min depth 13 (599 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 599 | `small/dmin_polish` | `dmin_polish.aig` |
| 14 | 566 | `structured/rot_barrel_rev_barrel_rev_barrel_rev+abca` | `ex291_rot_barrel_rev_barrel_rev_barrel_rev+abca.aig` |
| 15 | 565 | `structured/rot_barrel_rev_barrel_rev_barrel_rev+abca+abcds300` | `ex291_rot_barrel_rev_barrel_rev_barrel_rev+abca+abcds300.aig` |
| 16 | 560 | `small/plus0_polish` | `plus0_polish.aig` |

### ex292

score 955.00 · VBS depths 6 · covered 6 · front steps 3 · min depth 13 (645 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 645 | `small/dmin_polish` | `dmin_polish.aig` |
| 14 | 604 | `structured/rot_barrel_rev_barrel_rev_barrel_rev+abca` | `ex292_rot_barrel_rev_barrel_rev_barrel_rev+abca.aig` |
| 15 | 599 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex293

score 1031.50 · VBS depths 2 · covered 2 · front steps 2 · min depth 13 (702 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 702 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 648 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex294

score 1240.55 · VBS depths 11 · covered 11 · front steps 3 · min depth 13 (750 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 750 | `structured/rot_barrel_barrel_barrel+abcg` | `ex294_rot_barrel_barrel_barrel+abcg.aig` |
| 14 | 692 | `structured/rot_barrel_barrel_barrel+abcds` | `ex294_rot_barrel_barrel_barrel+abcds.aig` |
| 15 | 690 | `structured/rot_barrel_barrel_barrel+abcds+abcds300` | `ex294_rot_barrel_barrel_barrel+abcds+abcds300.aig` |

### ex295

score 67.18 · VBS depths 49 · covered 48 · front steps 18 · min depth 14 (11086 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11086 | `d14a11153/dmin_polish` | `dmin_polish.aig` |
| 15 | 8633 | `d15a9039/dmin_polish` | `dmin_polish.aig` |
| 16 | 8353 | `d16a8576/dmin_polish` | `dmin_polish.aig` |
| 17 | 8311 | `d16a8576/d17_polish` | `d17_polish.aig` |
| 23 | 8280 | `d16a8576/d58_polish` | `d58_polish.aig` |
| 60 | 4584 | `structured/ca_first3c+stage7+sopb+abcg` | `ex295_ca_first3c+stage7+sopb+abcg.aig` |
| 62 | 4385 | `structured/ca_first3c+stage6+areag+abcag` | `ex295_ca_first3c+stage6+areag+abcag.aig` |
| 63 | 2179 | `structured/ca_first2c+stage7+sopb+abcg` | `ex295_ca_first2c+stage7+sopb+abcg.aig` |
| 65 | 1744 | `structured/ca_first1c+stage7+sopb+abcg` | `ex295_ca_first1c+stage7+sopb+abcg.aig` |
| 66 | 1607 | `structured/ca_stage3+areag+abcag` | `ex295_ca_stage3+areag+abcag.aig` |
| 67 | 1433 | `best/dmin_polish` | `dmin_polish.aig` |
| 68 | 1409 | `best/d68_polish` | `d68_polish.aig` |
| 69 | 1383 | `best/plus2_polish` | `plus2_polish.aig` |
| 72 | 1283 | `best/plus5_polish` | `plus5_polish.aig` |
| 77 | 1222 | `best/plus10_polish` | `plus10_polish.aig` |
| 78 | 1217 | `best/d78_polish` | `d78_polish.aig` |
| 81 | 1198 | `small/d81_polish` | `d81_polish.aig` |
| 84 | 1158 | `structured/ca_stage3+areag+abcds` | `ex295_ca_stage3+areag+abcds.aig` |

### ex296

score 66.14 · VBS depths 7 · covered 7 · front steps 10 · min depth 14 (11980 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11980 | `d14a12048/dmin_polish` | `dmin_polish.aig` |
| 15 | 11969 | `d14a12048/d15_polish` | `d15_polish.aig` |
| 16 | 9212 | `d17a9290/dmin_polish` | `dmin_polish.aig` |
| 21 | 9174 | `d17a9290/d21_polish` | `d21_polish.aig` |
| 60 | 2828 | `structured/ca_first3c+stage7+areag+abcag` | `ex296_ca_first3c+stage7+areag+abcag.aig` |
| 63 | 1403 | `structured/ca_stage7+sopb+abcg` | `ex296_ca_stage7+sopb+abcg.aig` |
| 64 | 1194 | `best/dmin_polish` | `dmin_polish.aig` |
| 73 | 1070 | `best/plus0_polish` | `plus0_polish.aig` |
| 78 | 1069 | `best/plus5_polish` | `plus5_polish.aig` |
| 80 | 1068 | `best/plus20_polish` | `plus20_polish.aig` |

### ex297

score 108.09 · VBS depths 34 · covered 33 · front steps 19 · min depth 16 (41985 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41985 | `d17a42053/dmin_polish` | `dmin_polish.aig` |
| 17 | 41982 | `d17a42053/d17_polish` | `d17_polish.aig` |
| 19 | 32907 | `d19a33760/dmin_polish` | `dmin_polish.aig` |
| 21 | 32630 | `d25a33313/dmin_polish` | `dmin_polish.aig` |
| 22 | 32580 | `d25a33313/d22_polish` | `d22_polish.aig` |
| 73 | 5275 | `structured/ca_first3c+stage7+sopb+abcg` | `ex297_ca_first3c+stage7+sopb+abcg.aig` |
| 74 | 5204 | `structured/ca_first3c+stage7+dchg+abcag` | `ex297_ca_first3c+stage7+dchg+abcag.aig` |
| 75 | 2821 | `structured/ca_first2c+stage7+sopb+abcag` | `ex297_ca_first2c+stage7+sopb+abcag.aig` |
| 76 | 2731 | `structured/ca_first2c+stage6+sopb+abcag` | `ex297_ca_first2c+stage6+sopb+abcag.aig` |
| 77 | 2264 | `structured/ca_first1c+stage7+areag+abcg` | `ex297_ca_first1c+stage7+areag+abcg.aig` |
| 78 | 2150 | `structured/ca_first1c+stage7+areag+abcag` | `ex297_ca_first1c+stage7+areag+abcag.aig` |
| 79 | 2029 | `structured/ca_stage7+area+abcag` | `ex297_ca_stage7+area+abcag.aig` |
| 81 | 1997 | `structured/ca_first1c+stage7+areag` | `ex297_ca_first1c+stage7+areag.aig` |
| 82 | 1964 | `structured/ca_stage7+areag` | `ex297_ca_stage7+areag.aig` |
| 83 | 1880 | `structured/ca_first1c+stage3+areag` | `ex297_ca_first1c+stage3+areag.aig` |
| 84 | 1873 | `structured/ca_stage3+areag` | `ex297_ca_stage3+areag.aig` |
| 96 | 1682 | `structured/ca_first1c+stage3+areag+abca` | `ex297_ca_first1c+stage3+areag+abca.aig` |
| 97 | 1655 | `structured/ca_first1c+stage7+areag+abca` | `ex297_ca_first1c+stage7+areag+abca.aig` |
| 98 | 1575 | `structured/ca_stage3+areag+abcds` | `ex297_ca_stage3+areag+abcds.aig` |

### ex298

score 63.94 · VBS depths 16 · covered 16 · front steps 14 · min depth 16 (42166 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 42166 | `best/plus5_sweep` | `plus5_sweep.aig` |
| 17 | 41968 | `d17a42063/dmin_polish` | `dmin_polish.aig` |
| 18 | 41955 | `d17a42063/d18_polish` | `d18_polish.aig` |
| 19 | 37449 | `d21a37696/dmin_polish` | `dmin_polish.aig` |
| 20 | 37024 | `d20a37703/dmin_polish` | `dmin_polish.aig` |
| 21 | 36975 | `d20a37703/d21_polish` | `d21_polish.aig` |
| 23 | 36952 | `d20a37703/d23_polish` | `d23_polish.aig` |
| 26 | 36943 | `d20a37703/d26_polish` | `d26_polish.aig` |
| 70 | 3820 | `structured/ca_first3c+stage6+sopb+abcg` | `ex298_ca_first3c+stage6+sopb+abcg.aig` |
| 71 | 3616 | `structured/ca_first3c+stage7+areag+abcag` | `ex298_ca_first3c+stage7+areag+abcag.aig` |
| 72 | 2416 | `structured/ca_first2c+stage7+sopb+abcg` | `ex298_ca_first2c+stage7+sopb+abcg.aig` |
| 73 | 1708 | `best/dmin_polish` | `dmin_polish.aig` |
| 84 | 1474 | `best/plus20_sweep` | `plus20_sweep.aig` |
| 87 | 1470 | `best/plus2_polish` | `plus2_polish.aig` |

### ex299

score 212.93 · VBS depths 46 · covered 45 · front steps 23 · min depth 18 (161476 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 161476 | `d19a161614/dmin_polish` | `dmin_polish.aig` |
| 19 | 161389 | `d19a161614/d19_polish` | `d19_polish.aig` |
| 21 | 120940 | `generic/mux+sopb` | `ex299_g_mux_sopb.aig` |
| 22 | 112954 | `d23a114431/dmin_polish` | `dmin_polish.aig` |
| 23 | 112674 | `d29a113988/dmin_polish` | `dmin_polish.aig` |
| 24 | 112563 | `d26a114354/dmin_polish` | `dmin_polish.aig` |
| 29 | 112408 | `d29a113988/d49_polish` | `d49_polish.aig` |
| 30 | 112391 | `d29a113988/d91_polish` | `d91_polish.aig` |
| 31 | 112387 | `d29a113988/d116_polish` | `d116_polish.aig` |
| 84 | 6351 | `structured/ca_first3c+stage7+sopb+abcg` | `ex299_ca_first3c+stage7+sopb+abcg.aig` |
| 85 | 3682 | `structured/ca_first2c+stage7+sopb+abcg` | `ex299_ca_first2c+stage7+sopb+abcg.aig` |
| 86 | 3632 | `structured/ca_first2c+stage7+sopb+abcag` | `ex299_ca_first2c+stage7+sopb+abcag.aig` |
| 87 | 3097 | `structured/ca_first1c+stage7+sopb+abcg` | `ex299_ca_first1c+stage7+sopb+abcg.aig` |
| 88 | 2736 | `best/plus0_polish` | `plus0_polish.aig` |
| 90 | 2650 | `best/plus2_polish` | `plus2_polish.aig` |
| 91 | 2613 | `best/d91_polish` | `d91_polish.aig` |
| 93 | 2503 | `best/plus5_polish` | `plus5_polish.aig` |
| 95 | 2409 | `best/d95_polish` | `d95_polish.aig` |
| 98 | 2322 | `best/plus10_polish` | `plus10_polish.aig` |
| 103 | 2221 | `best/d103_polish` | `d103_polish.aig` |
| 108 | 2159 | `best/plus20_polish` | `plus20_polish.aig` |
| 110 | 2106 | `small/d110_polish` | `d110_polish.aig` |
| 112 | 2056 | `structured/ca_stage1+areag+abcds` | `ex299_ca_stage1+areag+abcds.aig` |
