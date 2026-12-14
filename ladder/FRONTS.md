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
| `gpu-smooth-plus` | 424 |
| `gpu-smooth-vbs` | 329 |
| `sweep3` | 248 |
| `sweep2` | 78 |
| `small` | 60 |
| `best` | 59 |
| `fpclose` | 57 |
| `structured` | 23 |
| `gpu-mulsq` | 17 |
| `gpu-fam-plus` | 14 |
| `isqrt-polish` | 10 |
| `gpu-fam-vbs6` | 5 |
| `intarith` | 5 |
| `udiv-gpu` | 4 |
| `fpunary` | 3 |
| `udiv_search` | 3 |
| `fpexp` | 2 |
| `fptrigira16` | 2 |
| `fptrigira3` | 2 |
| `d15a9039` | 1 |
| `d23a114431` | 1 |
| `fp8bin` | 1 |
| `fptrigira2` | 1 |
| `isqrt_abcsearch` | 1 |

## 逐題前緣

### ex200

score 34.04 · VBS depths 54 · covered 53 · front steps 6 · min depth 14 (6120 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 6120 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 6061 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 4605 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 4438 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 18 | 4405 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 22 | 4372 | `gpu-smooth-plus/L23/plus0_polish` | `plus0_polish.aig` |

### ex201

score 72.59 · VBS depths 32 · covered 31 · front steps 30 · min depth 13 (2572 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2572 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 2536 | `gpu-smooth-vbs/L14/d33_sweep` | `d33_sweep.aig` |
| 15 | 2535 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 17 | 2526 | `gpu-smooth-vbs/L14/d38_polish` | `d38_polish.aig` |
| 18 | 2518 | `gpu-smooth-vbs/L14/d25_polish` | `d25_polish.aig` |
| 20 | 1116 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 1010 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 989 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 23 | 980 | `gpu-smooth-plus/L21/plus2_polish` | `plus2_polish.aig` |
| 24 | 822 | `fam/sweep3/s3/dmin_polish` | `ex201_s3-dmin_polish_L24_822.aig` |
| 25 | 758 | `fam/sweep3/g1/dmin_polish` | `ex201_g1-dmin_polish_L25_758.aig` |
| 26 | 742 | `fam/sweep3/g1/d26_polish` | `ex201_g1-d26_polish_L26_742.aig` |
| 27 | 738 | `fam/sweep3/ex201_plus0_polish_T60-sweepL34_T120-sweepL27` | `ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL27.aig` |
| 28 | 732 | `fam/sweep3/ex201_plus0_polish_T60-sweepL34_T120-sweepL28` | `ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL28.aig` |
| 29 | 713 | `fam/sweep3/ex201_plus0_polish_T60-sweepL34_T120-sweepL29` | `ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL29.aig` |
| 30 | 705 | `fam/sweep3/ex201_plus0_polish_T60-sweepL34_T120-sweepL30` | `ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL30.aig` |
| 31 | 696 | `fam/sweep3/g0/d31_polish` | `ex201_g0-d31_polish_L31_696.aig` |
| 33 | 693 | `fam/sweep3/ex201_plus0_polish_T60-sweepL34_T120-sweepL33` | `ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL33.aig` |
| 34 | 691 | `fam/sweep3/ex201_plus0_polish_T60-sweepL34_T120-sweepL34` | `ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL34.aig` |
| 35 | 683 | `fam/sweep3/ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL38_T120-sweepL35` | `ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL38_T120-sweepL35.aig` |
| 36 | 678 | `fam/sweep3/ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL38_T120-sweepL36` | `ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL38_T120-sweepL36.aig` |
| 38 | 675 | `fam/sweep3/ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL38_T120-sweepL38` | `ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL38_T120-sweepL38.aig` |
| 39 | 671 | `fam/sweep3/g1/d39_polish` | `ex201_g1-d39_polish_L39_671.aig` |
| 40 | 669 | `fam/sweep3/ex201_ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL36_T120-sweepL45_T120-sweepL47_T120-sweepL40` | `ex201_ex201_ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL36_T120-sweepL45_T120-sweepL47_T120-sweepL40.aig` |
| 41 | 667 | `fam/sweep3/ex201_ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL36_T120-sweepL45_T120-sweepL45_T120-sweepL41` | `ex201_ex201_ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL36_T120-sweepL45_T120-sweepL45_T120-sweepL41.aig` |
| 42 | 665 | `fam/sweep3/g0/d43_sweep` | `ex201_g0-d43_sweep_L42_665.aig` |
| 43 | 663 | `fam/sweep3/g0/d43_polish` | `ex201_g0-d43_polish_L43_663.aig` |
| 45 | 662 | `fam/sweep3/ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL36_T120-sweepL45_T120-sweepL45` | `ex201_ex201_ex201_ex201_plus0_polish_T60-sweepL34_T120-sweepL36_T120-sweepL45_T120-sweepL45.aig` |
| 46 | 659 | `fam/sweep3/g0/d48_sweep` | `ex201_g0-d48_sweep_L46_659.aig` |
| 48 | 658 | `fam/sweep3/g0/d48_polish` | `ex201_g0-d48_polish_L48_658.aig` |

### ex202

score 25.85 · VBS depths 40 · covered 38 · front steps 7 · min depth 15 (6077 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 6077 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 4470 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 4229 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 18 | 4210 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 21 | 4177 | `gpu-smooth-plus/L21/plus0_polish` | `plus0_polish.aig` |
| 23 | 4166 | `gpu-smooth-plus/L25/plus20_polish` | `plus20_polish.aig` |
| 24 | 4164 | `gpu-smooth-plus/L25/plus5_polish` | `plus5_polish.aig` |

### ex203

score 50.54 · VBS depths 50 · covered 46 · front steps 41 · min depth 19 (4214 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 19 | 4214 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 20 | 4062 | `gpu-smooth-vbs/L25/dmin_polish` | `dmin_polish.aig` |
| 21 | 4016 | `gpu-smooth-vbs/L25/d21_polish` | `d21_polish.aig` |
| 30 | 4014 | `gpu-smooth-vbs/L25/d43_polish` | `d43_polish.aig` |
| 32 | 3334 | `fam/sweep2/ex203_logf_prefix-g3-sop+dg-sweep2L32` | `ex203_ex203_logf_prefix-g3-sop+dg-sweep2L32.aig` |
| 33 | 3091 | `gpu-smooth-vbs/L33/dmin_polish` | `dmin_polish.aig` |
| 34 | 3048 | `gpu-smooth-plus/L43/dmin_polish` | `dmin_polish.aig` |
| 35 | 2796 | `fam/fpclose/log_tab-prefix-table-g3-sopsg_T60-sweepL35` | `ex203_log_tab-prefix-table-g3-sopsg_T60-sweepL35.aig` |
| 39 | 2621 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL39` | `ex203_logf_ripple-g2-sopdg_T60-sweepL39.aig` |
| 40 | 2620 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL40` | `ex203_logf_ripple-g2-sopdg_T60-sweepL40.aig` |
| 41 | 2609 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL41` | `ex203_logf_ripple-g2-sopdg_T60-sweepL41.aig` |
| 42 | 2572 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL42` | `ex203_logf_ripple-g2-sopdg_T60-sweepL42.aig` |
| 43 | 2557 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL43` | `ex203_logf_ripple-g2-sopdg_T60-sweepL43.aig` |
| 45 | 2550 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL45` | `ex203_logf_ripple-g2-sopdg_T60-sweepL45.aig` |
| 47 | 2547 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL47` | `ex203_logf_ripple-g2-sopdg_T60-sweepL47.aig` |
| 48 | 2546 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL48` | `ex203_logf_ripple-g2-sopdg_T60-sweepL48.aig` |
| 50 | 2544 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL50` | `ex203_logf_ripple-g2-sopdg_T60-sweepL50.aig` |
| 51 | 2540 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL51` | `ex203_logf_ripple-g2-sopdg_T60-sweepL51.aig` |
| 52 | 2536 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL52` | `ex203_logf_ripple-g2-sopdg_T60-sweepL52.aig` |
| 53 | 2534 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL53` | `ex203_logf_ripple-g2-sopdg_T60-sweepL53.aig` |
| 54 | 2527 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL54` | `ex203_logf_ripple-g2-sopdg_T60-sweepL54.aig` |
| 55 | 2526 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL55` | `ex203_logf_ripple-g2-sopdg_T60-sweepL55.aig` |
| 56 | 2524 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL56` | `ex203_logf_ripple-g2-sopdg_T60-sweepL56.aig` |
| 57 | 2296 | `fam/sweep2/ex203_log_tab-ripple-arith-g3-mux-q3+sg-sweep2L57` | `ex203_ex203_log_tab-ripple-arith-g3-mux-q3+sg-sweep2L57.aig` |
| 59 | 2293 | `fam/sweep2/ex203_log_tab-ripple-arith-g3-mux-q3+sg-sweep2L66` | `ex203_ex203_log_tab-ripple-arith-g3-mux-q3+sg-sweep2L66.aig` |
| 68 | 2022 | `fam/sweep2/ex203_log_tab-ripple-arith-g2-mux-q3sg_T45-sweep2L68` | `ex203_ex203_log_tab-ripple-arith-g2-mux-q3sg_T45-sweep2L68.aig` |
| 70 | 2008 | `fam/sweep2/ex203_log_tab-ripple-arith-g2-mux-q3sg_T45-sweep2L70` | `ex203_ex203_log_tab-ripple-arith-g2-mux-q3sg_T45-sweep2L70.aig` |
| 73 | 1975 | `small/dmin_polish` | `dmin_polish.aig` |
| 75 | 1884 | `fam/sweep2/ex203_log_tab-ripple-arith-g2-mux-q3sg_T45-sweep2L75` | `ex203_ex203_log_tab-ripple-arith-g2-mux-q3sg_T45-sweep2L75.aig` |
| 82 | 1811 | `gpu-smooth-plus/L82/plus0_polish` | `plus0_polish.aig` |
| 84 | 1804 | `gpu-smooth-plus/L82/plus2_polish` | `plus2_polish.aig` |
| 87 | 1790 | `gpu-smooth-plus/L82/plus5_polish` | `plus5_polish.aig` |
| 89 | 1767 | `fam/fpclose/plus0_polish_T60-sweepL89` | `ex203_plus0_polish_T60-sweepL89.aig` |
| 90 | 1709 | `fam/fpclose/plus2_polish+dch_deepsyn_ifd_dchL90` | `ex203_plus2_polish+dch_deepsyn_ifd_dchL90.aig` |
| 113 | 1707 | `gpu-smooth-plus/L113/plus0_polish` | `plus0_polish.aig` |
| 114 | 1705 | `gpu-smooth-plus/L113/plus5_polish` | `plus5_polish.aig` |
| 117 | 1699 | `small/plus0_polish` | `plus0_polish.aig` |
| 119 | 1689 | `small/plus2_polish` | `plus2_polish.aig` |
| 120 | 1676 | `gpu-smooth-plus/L121/plus0_sweep` | `plus0_sweep.aig` |
| 121 | 1664 | `gpu-smooth-plus/L121/plus0_polish` | `plus0_polish.aig` |
| 122 | 1663 | `gpu-smooth-plus/L121/plus20_polish` | `plus20_polish.aig` |

### ex204

score 71.07 · VBS depths 29 · covered 28 · front steps 25 · min depth 14 (4304 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 4304 | `gpu-smooth-vbs/L15/d28_sweep` | `d28_sweep.aig` |
| 15 | 4280 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 4278 | `gpu-smooth-vbs/L15/d17_polish` | `d17_polish.aig` |
| 18 | 1106 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 1096 | `gpu-smooth-vbs/L18/d19_polish` | `d19_polish.aig` |
| 20 | 1079 | `gpu-smooth-vbs/L18/d20_polish` | `d20_polish.aig` |
| 21 | 1068 | `gpu-smooth-vbs/L18/d21_polish` | `d21_polish.aig` |
| 22 | 910 | `gpu-smooth-plus/L22/plus0_polish` | `plus0_polish.aig` |
| 24 | 895 | `gpu-smooth-plus/L22/plus2_polish` | `plus2_polish.aig` |
| 25 | 745 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 26 | 741 | `gpu-smooth-plus/L26/plus0_polish` | `plus0_polish.aig` |
| 28 | 737 | `gpu-smooth-plus/L26/plus2_polish` | `plus2_polish.aig` |
| 29 | 725 | `gpu-smooth-plus/L27/plus2_polish` | `plus2_polish.aig` |
| 30 | 669 | `fam/sweep3/s3/dmin_polish` | `ex204_s3-dmin_polish_L30_669.aig` |
| 31 | 666 | `fam/sweep3/s3/d31_polish` | `ex204_s3-d31_polish_L31_666.aig` |
| 33 | 643 | `fam/sweep3/s3/d34_polish` | `ex204_s3-d34_polish_L33_643.aig` |
| 37 | 634 | `fam/sweep3/s3/d38_polish` | `ex204_s3-d38_polish_L37_634.aig` |
| 39 | 626 | `fam/sweep3/g0/d39_polish` | `ex204_g0-d39_polish_L39_626.aig` |
| 44 | 625 | `fam/sweep3/s3/d47_sweep` | `ex204_s3-d47_sweep_L44_625.aig` |
| 46 | 605 | `fam/sweep3/g1/d47_polish` | `ex204_g1-d47_polish_L46_605.aig` |
| 47 | 591 | `fam/sweep3/g0/d47_polish` | `ex204_g0-d47_polish_L47_591.aig` |
| 48 | 585 | `fam/sweep3/ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL48` | `ex204_ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL48.aig` |
| 58 | 567 | `fam/sweep3/ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL59` | `ex204_ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL59.aig` |
| 59 | 563 | `fam/sweep3/g0/d60_sweep` | `ex204_g0-d60_sweep_L59_563.aig` |
| 60 | 562 | `fam/sweep3/g0/d60_polish` | `ex204_g0-d60_polish_L60_562.aig` |

### ex205

score 46.57 · VBS depths 46 · covered 42 · front steps 34 · min depth 19 (4663 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 19 | 4663 | `gpu-smooth-vbs/L28/dmin_polish` | `dmin_polish.aig` |
| 21 | 4599 | `gpu-smooth-vbs/L28/d21_polish` | `d21_polish.aig` |
| 22 | 4586 | `gpu-smooth-vbs/L28/d22_polish` | `d22_polish.aig` |
| 24 | 4580 | `gpu-smooth-vbs/L28/d24_polish` | `d24_polish.aig` |
| 26 | 4573 | `gpu-smooth-vbs/L28/d28_polish` | `d28_polish.aig` |
| 27 | 4571 | `gpu-smooth-vbs/L28/d67_polish` | `d67_polish.aig` |
| 28 | 4564 | `gpu-smooth-vbs/L28/d55_polish` | `d55_polish.aig` |
| 31 | 2893 | `best/dmin_polish` | `dmin_polish.aig` |
| 32 | 2548 | `fam/fpclose/log_tab-prefix-table-g3-sopsg_T60-sweepL32` | `ex205_log_tab-prefix-table-g3-sopsg_T60-sweepL32.aig` |
| 33 | 2527 | `fam/fpclose/log_tab-prefix-table-g3-sopsg_T60-sweepL33` | `ex205_log_tab-prefix-table-g3-sopsg_T60-sweepL33.aig` |
| 34 | 2514 | `fam/fpclose/log_tab-prefix-table-g3-sopsg_T60-sweepL34` | `ex205_log_tab-prefix-table-g3-sopsg_T60-sweepL34.aig` |
| 35 | 2507 | `fam/fpclose/log_tab-prefix-table-g3-sopsg_T60-sweepL35` | `ex205_log_tab-prefix-table-g3-sopsg_T60-sweepL35.aig` |
| 37 | 2496 | `fam/fpclose/log_tab-prefix-table-g3-sopsg_T60-sweepL37` | `ex205_log_tab-prefix-table-g3-sopsg_T60-sweepL37.aig` |
| 38 | 2414 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL38` | `ex205_logf_prefix-g3-sopdg_T60-sweepL38.aig` |
| 39 | 2408 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL39` | `ex205_logf_prefix-g3-sopdg_T60-sweepL39.aig` |
| 40 | 2404 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL40` | `ex205_logf_prefix-g3-sopdg_T60-sweepL40.aig` |
| 41 | 2403 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL41` | `ex205_logf_prefix-g3-sopdg_T60-sweepL41.aig` |
| 42 | 2367 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL42` | `ex205_logf_prefix-g3-sopdg_T60-sweepL42.aig` |
| 43 | 2354 | `fam/fpclose/logf_ripple-g2-sopdg_T60-sweepL43` | `ex205_logf_ripple-g2-sopdg_T60-sweepL43.aig` |
| 44 | 2347 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL44` | `ex205_logf_prefix-g3-sopdg_T60-sweepL44.aig` |
| 45 | 2302 | `fam/fpclose/logf_prefix-g3-sopdg_T60-sweepL45` | `ex205_logf_prefix-g3-sopdg_T60-sweepL45.aig` |
| 46 | 2292 | `fam/sweep2/ex205_log_tab-ripple-arith-g2-mux+sg-sweep2L46` | `ex205_ex205_log_tab-ripple-arith-g2-mux+sg-sweep2L46.aig` |
| 47 | 2208 | `fam/sweep2/ex205_log_tab-ripple-arith-g2-bal+sg-sweep2L48` | `ex205_ex205_log_tab-ripple-arith-g2-bal+sg-sweep2L48.aig` |
| 59 | 1967 | `fam/sweep2/ex205_log_tab-ripple-arith-g2-muxsg_T45-sweep2L59` | `ex205_ex205_log_tab-ripple-arith-g2-muxsg_T45-sweep2L59.aig` |
| 61 | 1881 | `fam/sweep2/ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L61` | `ex205_ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L61.aig` |
| 64 | 1857 | `fam/sweep2/ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L64` | `ex205_ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L64.aig` |
| 67 | 1806 | `fam/sweep2/ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L67` | `ex205_ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L67.aig` |
| 69 | 1794 | `fam/sweep2/ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L69` | `ex205_ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70-sweep2L69.aig` |
| 70 | 1788 | `fam/fpclose/log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70` | `ex205_log_tab-prefix-arith-g3-sop+syn+dch_deepsyn_ifd_dchL70.aig` |
| 109 | 1769 | `gpu-smooth-plus/L109/plus0_polish` | `plus0_polish.aig` |
| 111 | 1761 | `gpu-smooth-plus/L109/plus2_polish` | `plus2_polish.aig` |
| 114 | 1759 | `gpu-smooth-plus/L109/plus5_polish` | `plus5_polish.aig` |
| 119 | 1756 | `gpu-smooth-plus/L109/plus10_polish` | `plus10_polish.aig` |
| 121 | 1747 | `gpu-smooth-plus/L125/plus10_polish` | `plus10_polish.aig` |

### ex206

score 57.32 · VBS depths 37 · covered 36 · front steps 9 · min depth 17 (43008 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43008 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 18 | 38649 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 21 | 31271 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 22 | 30968 | `gpu-smooth-plus/L29/dmin_polish` | `dmin_polish.aig` |
| 27 | 30939 | `gpu-smooth-plus/L29/plus0_polish` | `plus0_polish.aig` |
| 31 | 30930 | `gpu-smooth-plus/L29/plus20_polish` | `plus20_polish.aig` |
| 221 | 16131 | `fam/fptrigira2:shallow` | `ex206_datapath2_shallow.aig` |
| 229 | 13703 | `fam/fptrigira3:dch` | `ex206_datapath3_dch.aig` |
| 348 | 11541 | `fam/fptrigira3:deepsyn` | `ex206_datapath3_deepsyn.aig` |

### ex207

score 26.92 · VBS depths 49 · covered 46 · front steps 5 · min depth 19 (52259 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 19 | 52259 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 21 | 34690 | `gpu-smooth-vbs/L23/dmin_polish` | `dmin_polish.aig` |
| 22 | 34263 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 29 | 34205 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 31 | 34194 | `gpu-smooth-plus/L30/plus2_polish` | `plus2_polish.aig` |

### ex208

score 50.50 · VBS depths 8 · covered 7 · front steps 7 · min depth 13 (3231 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3231 | `gpu-smooth-vbs/L18/d17_sweep` | `d17_sweep.aig` |
| 14 | 3071 | `fam/sweep2/ex208_win_sop-balsg_T45-sweep2L14` | `ex208_ex208_win_sop-balsg_T45-sweep2L14.aig` |
| 16 | 3067 | `fam/sweep2/ex208_win_sop-balsg_T45-sweep2L16` | `ex208_ex208_win_sop-balsg_T45-sweep2L16.aig` |
| 22 | 3053 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 23 | 3017 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 24 | 2953 | `gpu-smooth-plus/L34/dmin_polish` | `dmin_polish.aig` |
| 26 | 2668 | `fam/sweep2/dmin_polish_T45-sweep2L26` | `ex208_dmin_polish_T45-sweep2L26.aig` |

### ex209

score 71.87 · VBS depths 23 · covered 22 · front steps 10 · min depth 12 (957 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 957 | `fam/sweep2/ex209_win_bal-muxsg_T30-sweep2L12` | `ex209_ex209_win_bal-muxsg_T30-sweep2L12.aig` |
| 13 | 757 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 14 | 752 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 703 | `fam/sweep2/ex209_win_mux-sopsyn_T45-sweep2L15` | `ex209_ex209_win_mux-sopsyn_T45-sweep2L15.aig` |
| 17 | 699 | `fam/sweep2/ex209_win_mux-sopsyn_T45-sweep2L17` | `ex209_ex209_win_mux-sopsyn_T45-sweep2L17.aig` |
| 20 | 514 | `fam/sweep2/ex209_win_bip22m-baldch_T45-sweep2L20` | `ex209_ex209_win_bip22m-baldch_T45-sweep2L20.aig` |
| 22 | 507 | `fam/sweep2/ex209_win_bip22m-baldch_T45-sweep2L22` | `ex209_ex209_win_bip22m-baldch_T45-sweep2L22.aig` |
| 24 | 505 | `fam/sweep2/ex209_win_bip22m-baldch_T45-sweep2L24` | `ex209_ex209_win_bip22m-baldch_T45-sweep2L24.aig` |
| 26 | 503 | `fam/sweep2/ex209_win_bip22m-baldch_T45-sweep2L26` | `ex209_ex209_win_bip22m-baldch_T45-sweep2L26.aig` |
| 27 | 500 | `fam/sweep2/ex209_win_bip22m-baldch_T45-sweep2L28` | `ex209_ex209_win_bip22m-baldch_T45-sweep2L28.aig` |

### ex210

score 61.00 · VBS depths 6 · covered 5 · front steps 5 · min depth 14 (3435 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3435 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2697 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 2459 | `fam/sweep3/g0/dmin_polish` | `ex210_g0-dmin_polish_L16_2459.aig` |
| 17 | 2447 | `fam/sweep3/g0/d17_polish` | `ex210_g0-d17_polish_L17_2447.aig` |
| 18 | 2429 | `fam/sweep3/ex210_ex210_g0-d20_polish_L20_2469_T120-sweepL20_T120-sweepL20` | `ex210_ex210_ex210_g0-d20_polish_L20_2469_T120-sweepL20_T120-sweepL20.aig` |

### ex211

score 73.00 · VBS depths 12 · covered 11 · front steps 11 · min depth 9 (276 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 276 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 10 | 273 | `gpu-smooth-vbs/L12/d10_polish` | `d10_polish.aig` |
| 11 | 272 | `gpu-smooth-vbs/L12/d11_polish` | `d11_polish.aig` |
| 12 | 270 | `gpu-smooth-vbs/L12/d12_polish` | `d12_polish.aig` |
| 13 | 209 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 14 | 207 | `gpu-smooth-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 202 | `gpu-smooth-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 199 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 196 | `gpu-smooth-plus/L15/plus2_polish` | `plus2_polish.aig` |
| 18 | 195 | `gpu-smooth-plus/L16/plus2_polish` | `plus2_polish.aig` |
| 20 | 194 | `gpu-smooth-plus/L16/plus5_polish` | `plus5_polish.aig` |

### ex212

score 69.31 · VBS depths 16 · covered 15 · front steps 12 · min depth 9 (336 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 336 | `gpu-smooth-vbs/L9/d11_sweep` | `d11_sweep.aig` |
| 10 | 302 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 296 | `gpu-smooth-vbs/L10/d13_sweep` | `d13_sweep.aig` |
| 12 | 290 | `gpu-smooth-plus/L12/plus5_sweep` | `plus5_sweep.aig` |
| 14 | 289 | `gpu-smooth-plus/L14/plus20_polish` | `plus20_polish.aig` |
| 15 | 240 | `fam/sweep3/g0/dmin_polish` | `ex212_g0-dmin_polish_L15_240.aig` |
| 16 | 222 | `fam/sweep3/g0/d16_polish` | `ex212_g0-d16_polish_L16_222.aig` |
| 19 | 203 | `fam/sweep3/g0/d19_polish` | `ex212_g0-d19_polish_L19_203.aig` |
| 20 | 195 | `fam/sweep3/ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL20` | `ex212_ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL20.aig` |
| 26 | 192 | `fam/sweep3/g0/d32_sweep` | `ex212_g0-d32_sweep_L26_192.aig` |
| 27 | 181 | `fam/sweep3/ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL32` | `ex212_ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL32.aig` |
| 28 | 180 | `fam/sweep3/g0/d32_polish` | `ex212_g0-d32_polish_L28_180.aig` |

### ex213

score 67.00 · VBS depths 14 · covered 13 · front steps 12 · min depth 10 (338 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 338 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 11 | 332 | `gpu-smooth-vbs/L10/d17_sweep` | `d17_sweep.aig` |
| 12 | 331 | `gpu-smooth-vbs/L10/d12_polish` | `d12_polish.aig` |
| 13 | 241 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 237 | `fam/sweep3/s3/dmin_polish` | `ex213_s3-dmin_polish_L14_237.aig` |
| 16 | 219 | `fam/sweep3/g0/dmin_polish` | `ex213_g0-dmin_polish_L16_219.aig` |
| 17 | 211 | `fam/sweep3/s0/dmin_polish` | `ex213_s0-dmin_polish_L17_211.aig` |
| 18 | 206 | `fam/sweep3/g0/d18_polish` | `ex213_g0-d18_polish_L18_206.aig` |
| 21 | 196 | `fam/sweep3/g0/d21_polish` | `ex213_g0-d21_polish_L21_196.aig` |
| 23 | 195 | `fam/sweep3/g0/d23_polish` | `ex213_g0-d23_polish_L23_195.aig` |
| 24 | 194 | `fam/sweep3/g1/d24_polish` | `ex213_g1-d24_polish_L24_194.aig` |
| 25 | 193 | `fam/sweep3/g0/plus0_polish` | `ex213_g0-plus0_polish_L25_193.aig` |

### ex214

score 71.67 · VBS depths 15 · covered 14 · front steps 13 · min depth 9 (339 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 339 | `gpu-smooth-vbs/L9/dmin_sweep` | `dmin_sweep.aig` |
| 10 | 313 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 312 | `gpu-smooth-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 276 | `fam/sweep3/s1/dmin_polish` | `ex214_s1-dmin_polish_L13_276.aig` |
| 14 | 270 | `fam/sweep3/s1/d14_polish` | `ex214_s1-d14_polish_L14_270.aig` |
| 15 | 261 | `fam/sweep3/g0/dmin_polish` | `ex214_g0-dmin_polish_L15_261.aig` |
| 16 | 253 | `fam/sweep3/g0/d16_polish` | `ex214_g0-d16_polish_L16_253.aig` |
| 20 | 239 | `fam/sweep3/g0/d26_sweep` | `ex214_g0-d26_sweep_L20_239.aig` |
| 21 | 235 | `fam/sweep3/g1/d26_sweep` | `ex214_g1-d26_sweep_L21_235.aig` |
| 22 | 234 | `fam/sweep3/g1/d26_polish` | `ex214_g1-d26_polish_L22_234.aig` |
| 23 | 231 | `fam/sweep3/ex214_ex214_ex214_ex214_s1-d31_polish_L17_261_T120-sweepL30_T120-sweepL20_T120-sweepL26_T120-sweepL26` | `ex214_ex214_ex214_ex214_ex214_s1-d31_polish_L17_261_T120-sweepL30_T120-sweepL20_T120-sweepL26_T120-sweepL26.aig` |
| 24 | 230 | `fam/sweep3/g0/d30_sweep` | `ex214_g0-d30_sweep_L24_230.aig` |
| 25 | 229 | `fam/sweep3/g0/d30_polish` | `ex214_g0-d30_polish_L25_229.aig` |

### ex215

score 76.36 · VBS depths 22 · covered 22 · front steps 11 · min depth 9 (452 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 452 | `gpu-smooth-vbs/L9/dmin_polish` | `dmin_polish.aig` |
| 10 | 388 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 11 | 376 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 13 | 374 | `gpu-smooth-plus/L14/plus20_sweep` | `plus20_sweep.aig` |
| 14 | 371 | `gpu-smooth-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 350 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 337 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 18 | 325 | `gpu-smooth-plus/L16/plus2_polish` | `plus2_polish.aig` |
| 19 | 315 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 21 | 307 | `gpu-smooth-plus/L19/plus2_polish` | `plus2_polish.aig` |
| 23 | 235 | `fam/fpclose/plus0_polish+dch_deepsyn_ifd_dchL65` | `ex215_plus0_polish+dch_deepsyn_ifd_dchL65.aig` |

### ex216

score 63.17 · VBS depths 12 · covered 11 · front steps 13 · min depth 9 (428 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 428 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 10 | 423 | `gpu-smooth-plus/L12/dmin_polish` | `dmin_polish.aig` |
| 11 | 420 | `gpu-smooth-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 372 | `fam/sweep3/s3/dmin_polish` | `ex216_s3-dmin_polish_L13_372.aig` |
| 14 | 361 | `fam/sweep3/s3/d14_polish` | `ex216_s3-d14_polish_L14_361.aig` |
| 15 | 344 | `fam/sweep3/g1/dmin_polish` | `ex216_g1-dmin_polish_L15_344.aig` |
| 16 | 335 | `fam/sweep3/g0/dmin_polish` | `ex216_g0-dmin_polish_L16_335.aig` |
| 17 | 333 | `fam/sweep3/g0/d17_polish` | `ex216_g0-d17_polish_L17_333.aig` |
| 18 | 331 | `fam/sweep3/g1/d21_polish` | `ex216_g1-d21_polish_L18_331.aig` |
| 20 | 327 | `fam/sweep3/g0/d24_polish` | `ex216_g0-d24_polish_L20_327.aig` |
| 24 | 326 | `fam/sweep3/ex216_plus0_polish_T60-sweepL24_T120-sweepL24` | `ex216_ex216_plus0_polish_T60-sweepL24_T120-sweepL24.aig` |
| 25 | 325 | `fam/sweep3/g1/d27_polish` | `ex216_g1-d27_polish_L25_325.aig` |
| 26 | 324 | `fam/sweep3/ex216_plus0_polish_T60-sweepL24_T120-sweepL27` | `ex216_ex216_plus0_polish_T60-sweepL24_T120-sweepL27.aig` |

### ex217

score 61.14 · VBS depths 22 · covered 16 · front steps 8 · min depth 17 (691 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 691 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 619 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 21 | 496 | `best/dmin_polish` | `dmin_polish.aig` |
| 22 | 425 | `fam/sweep3/dmin_polish_T60-sweepL22` | `ex217_dmin_polish_T60-sweepL22.aig` |
| 23 | 419 | `fam/sweep3/dmin_polish_T120-sweepL23` | `ex217_dmin_polish_T120-sweepL23.aig` |
| 25 | 319 | `fam/sweep3/g0/dmin_polish` | `ex217_g0-dmin_polish_L25_319.aig` |
| 37 | 310 | `fam/sweep3/g1/d38_sweep` | `ex217_g1-d38_sweep_L37_310.aig` |
| 38 | 291 | `fam/sweep3/ex217_ex217_ex217_pow_bip24-sop-sersyn_T60-sweepL38_T120-sweepL38_T120-sweepL38` | `ex217_ex217_ex217_ex217_pow_bip24-sop-sersyn_T60-sweepL38_T120-sweepL38_T120-sweepL38.aig` |

### ex218

score 68.94 · VBS depths 18 · covered 17 · front steps 8 · min depth 9 (451 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 451 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 10 | 431 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 11 | 430 | `gpu-smooth-vbs/L11/d11_polish` | `d11_polish.aig` |
| 13 | 420 | `gpu-smooth-plus/L14/plus5_sweep` | `plus5_sweep.aig` |
| 14 | 417 | `gpu-smooth-plus/L14/plus2_polish` | `plus2_polish.aig` |
| 15 | 342 | `fam/sweep3/g0/dmin_polish` | `ex218_g0-dmin_polish_L15_342.aig` |
| 16 | 335 | `fam/sweep3/g0/d16_polish` | `ex218_g0-d16_polish_L16_335.aig` |
| 20 | 323 | `fam/sweep3/g0/d20_polish` | `ex218_g0-d20_polish_L20_323.aig` |

### ex219

score 53.27 · VBS depths 22 · covered 16 · front steps 9 · min depth 17 (650 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 650 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 463 | `fam/sweep3/g1/dmin_polish` | `ex219_g1-dmin_polish_L18_463.aig` |
| 20 | 434 | `fam/sweep3/g0/d20_polish` | `ex219_g0-d20_polish_L20_434.aig` |
| 22 | 431 | `fam/sweep3/ex219_g0-d37_sweep_L26_419_T120-sweepL22` | `ex219_ex219_g0-d37_sweep_L26_419_T120-sweepL22.aig` |
| 23 | 427 | `fam/sweep3/ex219_g0-d24_polish_L24_423_T120-sweepL23` | `ex219_ex219_g0-d24_polish_L24_423_T120-sweepL23.aig` |
| 24 | 416 | `fam/sweep3/g1/d24_polish` | `ex219_g1-d24_polish_L24_416.aig` |
| 28 | 415 | `fam/sweep3/g0/d97_polish` | `ex219_g0-d97_polish_L28_415.aig` |
| 29 | 414 | `fam/sweep3/g0/d37_polish` | `ex219_g0-d37_polish_L29_414.aig` |
| 32 | 413 | `fam/sweep3/g1/d97_polish` | `ex219_g1-d97_polish_L32_413.aig` |

### ex220

score 31.93 · VBS depths 40 · covered 39 · front steps 8 · min depth 17 (25200 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 25200 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 18 | 25172 | `gpu-smooth-vbs/L18/d18_polish` | `d18_polish.aig` |
| 19 | 25161 | `gpu-smooth-vbs/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11619 | `gpu-smooth-plus/L31/dmin_polish` | `dmin_polish.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 148 | 6829 | `fam/fpexp:ex220` | `ex220.aig` |

### ex221

score 59.37 · VBS depths 54 · covered 49 · front steps 17 · min depth 20 (6945 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 20 | 6945 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 6925 | `gpu-smooth-vbs/L21/d21_polish` | `d21_polish.aig` |
| 25 | 6031 | `gpu-smooth-vbs/L25/dmin_polish` | `dmin_polish.aig` |
| 27 | 4368 | `gpu-smooth-vbs/L27/dmin_polish` | `dmin_polish.aig` |
| 28 | 4050 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 30 | 4017 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 32 | 4004 | `gpu-smooth-plus/L30/plus2_polish` | `plus2_polish.aig` |
| 35 | 3981 | `gpu-smooth-plus/L30/plus5_polish` | `plus5_polish.aig` |
| 40 | 3965 | `gpu-smooth-plus/L30/plus10_polish` | `plus10_polish.aig` |
| 44 | 3962 | `gpu-smooth-plus/L44/plus0_polish` | `plus0_polish.aig` |
| 45 | 3949 | `gpu-smooth-plus/L45/plus0_polish` | `plus0_polish.aig` |
| 46 | 2584 | `fam/sweep2/ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L46` | `ex221_ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L46.aig` |
| 48 | 2575 | `fam/sweep2/ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L48` | `ex221_ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L48.aig` |
| 50 | 2573 | `fam/sweep2/ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L50` | `ex221_ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L50.aig` |
| 53 | 2568 | `fam/sweep2/ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L53` | `ex221_ex221_exp2_k4-prefix-bip44msyn_T45-sweep2L53.aig` |
| 56 | 2566 | `fam/sweep2/ex221_exp2_k4-ripple-bip44msyn_T45-sweep2L56` | `ex221_ex221_exp2_k4-ripple-bip44msyn_T45-sweep2L56.aig` |
| 61 | 2557 | `fam/sweep2/ex221_exp2_k4-ripple-bip44msyn_T45-sweep2L61` | `ex221_ex221_exp2_k4-ripple-bip44msyn_T45-sweep2L61.aig` |

### ex222

score 32.77 · VBS depths 43 · covered 41 · front steps 13 · min depth 18 (25246 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 25246 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 25236 | `gpu-smooth-vbs/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10615 | `gpu-smooth-plus/L31/dmin_polish` | `dmin_polish.aig` |
| 21 | 10522 | `gpu-smooth-plus/L33/dmin_polish` | `dmin_polish.aig` |
| 25 | 10509 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 26 | 10504 | `gpu-smooth-plus/L30/plus20_sweep` | `plus20_sweep.aig` |
| 27 | 10496 | `gpu-smooth-plus/L33/plus20_sweep` | `plus20_sweep.aig` |
| 28 | 10492 | `gpu-smooth-plus/L33/plus0_sweep` | `plus0_sweep.aig` |
| 29 | 10455 | `gpu-smooth-plus/L31/plus2_polish` | `plus2_polish.aig` |
| 30 | 10442 | `gpu-smooth-plus/L30/plus2_polish` | `plus2_polish.aig` |
| 31 | 10440 | `gpu-smooth-plus/L33/plus0_polish` | `plus0_polish.aig` |
| 32 | 10436 | `gpu-smooth-plus/L33/plus5_polish` | `plus5_polish.aig` |
| 154 | 10052 | `fam/fpexp:ex222` | `ex222.aig` |

### ex223

score 59.92 · VBS depths 37 · covered 33 · front steps 23 · min depth 21 (10502 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 21 | 10502 | `fam/sweep3/ex223_ex223_ex223_ex223_dmin_polish_T60-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL21` | `ex223_ex223_ex223_ex223_ex223_dmin_polish_T60-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL21.aig` |
| 22 | 10479 | `fam/sweep3/ex223_ex223_ex223_ex223_dmin_polish_T60-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL24` | `ex223_ex223_ex223_ex223_ex223_dmin_polish_T60-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL21_T120-sweepL24.aig` |
| 39 | 6027 | `gpu-smooth-vbs/L39/dmin_polish` | `dmin_polish.aig` |
| 40 | 6026 | `gpu-smooth-plus/L41/dmin_polish` | `dmin_polish.aig` |
| 41 | 5973 | `gpu-smooth-plus/L41/plus0_polish` | `plus0_polish.aig` |
| 42 | 5489 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL42` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL42.aig` |
| 45 | 5468 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL45` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL45.aig` |
| 47 | 5462 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL47` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL47.aig` |
| 49 | 5457 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL49` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL49.aig` |
| 51 | 5452 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL51` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL51.aig` |
| 53 | 4012 | `fam/sweep3/g0/dmin_polish` | `ex223_g0-dmin_polish_L53_4012.aig` |
| 54 | 3968 | `fam/sweep3/g1/dmin_polish` | `ex223_g1-dmin_polish_L54_3968.aig` |
| 57 | 3919 | `fam/sweep3/g0/d57_polish` | `ex223_g0-d57_polish_L57_3919.aig` |
| 63 | 3816 | `fam/sweep3/g1/d63_polish` | `ex223_g1-d63_polish_L63_3816.aig` |
| 66 | 3770 | `fam/sweep3/g1/dmin_polish` | `ex223_g1-dmin_polish_L66_3770.aig` |
| 69 | 3758 | `fam/sweep3/g1/dmin_polish` | `ex223_g1-dmin_polish_L69_3758.aig` |
| 71 | 3715 | `fam/sweep3/g0/dmin_polish` | `ex223_g0-dmin_polish_L71_3715.aig` |
| 74 | 3710 | `fam/sweep3/ex223_g1-plus0_polish_L88_3652_T120-sweepL74` | `ex223_ex223_g1-plus0_polish_L88_3652_T120-sweepL74.aig` |
| 76 | 3704 | `fam/sweep3/ex223_g1-plus0_polish_L88_3652_T120-sweepL76` | `ex223_ex223_g1-plus0_polish_L88_3652_T120-sweepL76.aig` |
| 77 | 3681 | `fam/sweep3/g0/d77_polish` | `ex223_g0-d77_polish_L77_3681.aig` |
| 80 | 3638 | `fam/sweep3/g0/d80_polish` | `ex223_g0-d80_polish_L80_3638.aig` |
| 88 | 3628 | `fam/sweep3/ex223_g1-plus0_polish_L88_3652_T120-sweepL88` | `ex223_ex223_g1-plus0_polish_L88_3652_T120-sweepL88.aig` |
| 89 | 3609 | `fam/sweep3/g0/d89_polish` | `ex223_g0-d89_polish_L89_3609.aig` |

### ex224

score 63.69 · VBS depths 29 · covered 29 · front steps 14 · min depth 16 (12024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 12024 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 20 | 6056 | `fam/sweep2/ex224_log_tab-prefix-arith-g2-mux+sg-sweep2L20` | `ex224_ex224_log_tab-prefix-arith-g2-mux+sg-sweep2L20.aig` |
| 22 | 5890 | `fam/sweep2/ex224_log_tab-prefix-arith-g2-muxsg_T45-sweep2L22` | `ex224_ex224_log_tab-prefix-arith-g2-muxsg_T45-sweep2L22.aig` |
| 26 | 5840 | `fam/sweep2/ex224_log_tab-prefix-arith-g2-muxsg_T45-sweep2L26` | `ex224_ex224_log_tab-prefix-arith-g2-muxsg_T45-sweep2L26.aig` |
| 27 | 5433 | `gpu-smooth-plus/L27/plus0_polish` | `plus0_polish.aig` |
| 29 | 4235 | `gpu-smooth-plus/L29/dmin_polish` | `dmin_polish.aig` |
| 30 | 4052 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 31 | 4044 | `gpu-smooth-plus/L43/dmin_polish` | `dmin_polish.aig` |
| 35 | 3287 | `fam/sweep2/plus0_polish_T45-sweep2L35` | `ex224_plus0_polish_T45-sweep2L35.aig` |
| 40 | 2935 | `fam/sweep2/ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L40` | `ex224_ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L40.aig` |
| 42 | 2926 | `fam/sweep2/ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L42` | `ex224_ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L42.aig` |
| 46 | 2922 | `fam/sweep2/ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L46` | `ex224_ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L46.aig` |
| 48 | 2920 | `fam/sweep2/ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L48` | `ex224_ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L48.aig` |
| 50 | 2917 | `fam/sweep2/ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L50` | `ex224_ex224_log_fx-prefix-arith-g0-bip55mdch_T45-sweep2L50.aig` |

### ex225

score 46.54 · VBS depths 37 · covered 36 · front steps 26 · min depth 17 (28951 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 28951 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 28947 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 20 | 17474 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 17434 | `gpu-smooth-vbs/L21/d21_polish` | `d21_polish.aig` |
| 22 | 17048 | `gpu-smooth-vbs/L30/dmin_polish` | `dmin_polish.aig` |
| 23 | 17033 | `gpu-smooth-vbs/L30/d23_polish` | `d23_polish.aig` |
| 24 | 17005 | `gpu-smooth-vbs/L30/d24_polish` | `d24_polish.aig` |
| 30 | 16996 | `gpu-smooth-vbs/L30/d49_polish` | `d49_polish.aig` |
| 34 | 9734 | `fpunary/log/tab-prefix-table-g3-sop+sg` | `ex225_log_tab-prefix-table-g3-sop+sg.aig` |
| 37 | 8473 | `fam/sweep2/ex225_log_tab-prefix-arith-g3-mux+sg-sweep2L37` | `ex225_ex225_log_tab-prefix-arith-g3-mux+sg-sweep2L37.aig` |
| 40 | 6773 | `gpu-smooth-plus/L40/plus0_polish` | `plus0_polish.aig` |
| 42 | 6748 | `gpu-smooth-plus/L47/dmin_polish` | `dmin_polish.aig` |
| 45 | 6606 | `gpu-smooth-plus/L57/dmin_polish` | `dmin_polish.aig` |
| 57 | 6541 | `gpu-smooth-plus/L57/plus0_polish` | `plus0_polish.aig` |
| 59 | 6532 | `gpu-smooth-plus/L57/plus2_polish` | `plus2_polish.aig` |
| 61 | 6341 | `gpu-smooth-plus/L112/dmin_polish` | `dmin_polish.aig` |
| 62 | 4500 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL62` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL62.aig` |
| 66 | 4446 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL66` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL66.aig` |
| 70 | 4427 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL70` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL70.aig` |
| 71 | 4421 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL71` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL71.aig` |
| 72 | 4416 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL72` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL72.aig` |
| 73 | 4414 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL73` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL73.aig` |
| 74 | 4384 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL75` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL75.aig` |
| 78 | 4352 | `fam/fpclose/log_fx-ripple-arith-g0-bip44m-q3_T60-sweepL78` | `ex225_log_fx-ripple-arith-g0-bip44m-q3_T60-sweepL78.aig` |
| 80 | 4338 | `fam/fpclose/log_fx-prefix-table-g0-bip44m-q3_T60-sweepL80` | `ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL80.aig` |
| 81 | 4322 | `fam/sweep2/ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL72_T45-sweep2L81` | `ex225_ex225_log_fx-prefix-table-g0-bip44m-q3_T60-sweepL72_T45-sweep2L81.aig` |

### ex226

score 40.99 · VBS depths 67 · covered 66 · front steps 16 · min depth 17 (51936 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 51936 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 51934 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 19 | 51931 | `gpu-smooth-vbs/L17/d19_polish` | `d19_polish.aig` |
| 20 | 40021 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 33721 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 24 | 33321 | `fam/sweep2/dmin_polish_T45-sweep2L25` | `ex226_dmin_polish_T45-sweep2L25.aig` |
| 255 | 16161 | `fam/fptrigira16:datapath_dch` | `ex226_datapath_dch.aig` |
| 290 | 15943 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L290` | `ex226_ex226_datapath_deepsyn_T45-sweep2L290.aig` |
| 300 | 15924 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L300` | `ex226_ex226_datapath_deepsyn_T45-sweep2L300.aig` |
| 304 | 15918 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L304` | `ex226_ex226_datapath_deepsyn_T45-sweep2L304.aig` |
| 313 | 15750 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L313` | `ex226_ex226_datapath_deepsyn_T45-sweep2L313.aig` |
| 315 | 15746 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L315` | `ex226_ex226_datapath_deepsyn_T45-sweep2L315.aig` |
| 342 | 15531 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L342` | `ex226_ex226_datapath_deepsyn_T45-sweep2L342.aig` |
| 351 | 15438 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L351` | `ex226_ex226_datapath_deepsyn_T45-sweep2L351.aig` |
| 370 | 15159 | `fam/sweep2/ex226_datapath_deepsyn_T45-sweep2L370` | `ex226_ex226_datapath_deepsyn_T45-sweep2L370.aig` |
| 419 | 14132 | `fam/fptrigira16:datapath_deepsyn` | `ex226_datapath_deepsyn.aig` |

### ex227

score 37.06 · VBS depths 51 · covered 50 · front steps 7 · min depth 17 (61580 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 61580 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 61574 | `gpu-smooth-vbs/L18/d18_polish` | `d18_polish.aig` |
| 20 | 52247 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 39834 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 27 | 39356 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 39346 | `gpu-smooth-plus/L28/plus10_polish` | `plus10_polish.aig` |

### ex228

score 52.29 · VBS depths 21 · covered 20 · front steps 15 · min depth 15 (13745 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 13745 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 12220 | `gpu-smooth-vbs/L21/d20_sweep` | `d20_sweep.aig` |
| 17 | 12191 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 20 | 12188 | `gpu-smooth-vbs/L21/d20_polish` | `d20_polish.aig` |
| 21 | 12175 | `gpu-smooth-vbs/L21/d23_polish` | `d23_polish.aig` |
| 23 | 7043 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 24 | 6957 | `gpu-smooth-plus/L43/dmin_polish` | `dmin_polish.aig` |
| 25 | 6936 | `gpu-smooth-plus/L37/dmin_polish` | `dmin_polish.aig` |
| 29 | 6927 | `gpu-smooth-plus/L27/plus2_polish` | `plus2_polish.aig` |
| 32 | 6915 | `gpu-smooth-plus/L32/plus0_polish` | `plus0_polish.aig` |
| 34 | 6912 | `gpu-smooth-plus/L32/plus2_polish` | `plus2_polish.aig` |
| 35 | 6890 | `gpu-smooth-plus/L35/plus0_polish` | `plus0_polish.aig` |
| 39 | 6885 | `gpu-smooth-plus/L35/plus10_polish` | `plus10_polish.aig` |
| 42 | 6880 | `gpu-smooth-plus/L43/plus5_polish` | `plus5_polish.aig` |
| 43 | 6871 | `gpu-smooth-plus/L43/plus10_polish` | `plus10_polish.aig` |

### ex229

score 70.39 · VBS depths 23 · covered 22 · front steps 14 · min depth 15 (7432 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 7432 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 7422 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 17 | 4427 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 4280 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 4251 | `gpu-smooth-vbs/L19/d19_polish` | `d19_polish.aig` |
| 21 | 2768 | `fam/sweep3/g0/dmin_polish` | `ex229_g0-dmin_polish_L21_2768.aig` |
| 22 | 2642 | `fam/sweep3/g1/dmin_polish` | `ex229_g1-dmin_polish_L22_2642.aig` |
| 23 | 2627 | `fam/sweep3/g1/d23_polish` | `ex229_g1-d23_polish_L23_2627.aig` |
| 24 | 2577 | `fam/sweep3/ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL24` | `ex229_ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL24.aig` |
| 26 | 2572 | `fam/sweep3/ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL26` | `ex229_ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL26.aig` |
| 28 | 2571 | `fam/sweep3/ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL28` | `ex229_ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL28.aig` |
| 29 | 2568 | `fam/sweep3/ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL29` | `ex229_ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL29.aig` |
| 32 | 2566 | `fam/sweep3/ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL32` | `ex229_ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL32.aig` |
| 33 | 2564 | `fam/sweep3/ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL34` | `ex229_ex229_ex229_ex229_ex229_plus5_polish_T60-sweepL34_T120-sweepL32_T120-sweepL32_T120-sweepL28_T120-sweepL34.aig` |

### ex230

score 66.29 · VBS depths 17 · covered 16 · front steps 6 · min depth 16 (14792 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 14792 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 18 | 14790 | `gpu-smooth-vbs/L16/d18_polish` | `d18_polish.aig` |
| 19 | 7343 | `fam/sweep3/s2/dmin_polish` | `ex230_s2-dmin_polish_L19_7343.aig` |
| 20 | 7088 | `fam/sweep3/g0/dmin_polish` | `ex230_g0-dmin_polish_L20_7088.aig` |
| 24 | 7015 | `fam/sweep3/ex230_ex230_g0-d30_polish_L29_7070_T120-sweepL28_T120-sweepL28` | `ex230_ex230_ex230_g0-d30_polish_L29_7070_T120-sweepL28_T120-sweepL28.aig` |
| 29 | 7008 | `fam/sweep3/g0/d43_polish` | `ex230_g0-d43_polish_L29_7008.aig` |

### ex231

score 91.11 · VBS depths 9 · covered 9 · front steps 13 · min depth 12 (1796 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1796 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1560 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 14 | 1557 | `gpu-smooth-vbs/L15/d14_polish` | `d14_polish.aig` |
| 15 | 1555 | `gpu-smooth-vbs/L15/d15_polish` | `d15_polish.aig` |
| 16 | 1554 | `gpu-smooth-vbs/L15/d24_polish` | `d24_polish.aig` |
| 17 | 888 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 18 | 878 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 844 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 21 | 837 | `gpu-smooth-plus/L19/plus2_polish` | `plus2_polish.aig` |
| 24 | 829 | `gpu-smooth-plus/L24/plus0_polish` | `plus0_polish.aig` |
| 26 | 826 | `gpu-smooth-plus/L24/plus2_polish` | `plus2_polish.aig` |
| 28 | 822 | `gpu-smooth-plus/L28/plus2_polish` | `plus2_polish.aig` |
| 29 | 698 | `fam/fpclose/plus10_polish+dch_deepsyn_ifd_dchL34` | `ex231_plus10_polish+dch_deepsyn_ifd_dchL34.aig` |

### ex232

score 71.53 · VBS depths 19 · covered 19 · front steps 19 · min depth 12 (2035 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2035 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1833 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1823 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 1807 | `fpunary/pow/mux-sop-ser+syn` | `ex232_pow_mux-sop-ser+syn.aig` |
| 17 | 958 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 936 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 916 | `gpu-smooth-vbs/L17/d19_polish` | `d19_polish.aig` |
| 20 | 910 | `gpu-smooth-vbs/L17/d20_polish` | `d20_polish.aig` |
| 21 | 902 | `gpu-smooth-vbs/L17/d21_polish` | `d21_polish.aig` |
| 24 | 582 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 575 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 26 | 541 | `gpu-smooth-plus/L38/dmin_polish` | `dmin_polish.aig` |
| 28 | 510 | `gpu-smooth-plus/L26/plus2_polish` | `plus2_polish.aig` |
| 30 | 497 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 31 | 489 | `gpu-smooth-plus/L26/plus5_polish` | `plus5_polish.aig` |
| 32 | 487 | `gpu-smooth-plus/L30/plus2_polish` | `plus2_polish.aig` |
| 34 | 475 | `gpu-smooth-plus/L34/plus0_polish` | `plus0_polish.aig` |
| 35 | 472 | `gpu-smooth-plus/L34/plus2_sweep` | `plus2_sweep.aig` |
| 36 | 467 | `gpu-smooth-plus/L34/plus2_polish` | `plus2_polish.aig` |

### ex233

score 71.43 · VBS depths 37 · covered 37 · front steps 13 · min depth 13 (2507 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2507 | `gpu-smooth-vbs/L13/d88_sweep` | `d88_sweep.aig` |
| 14 | 2283 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2182 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 1114 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 17 | 1065 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 18 | 1054 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 19 | 1046 | `gpu-smooth-plus/L31/dmin_polish` | `dmin_polish.aig` |
| 20 | 916 | `fam/fpclose/plus5_polish_T60-sweepL20` | `ex233_plus5_polish_T60-sweepL20.aig` |
| 23 | 912 | `fam/fpclose/plus5_polish_T60-sweepL23` | `ex233_plus5_polish_T60-sweepL23.aig` |
| 24 | 911 | `fam/fpclose/plus5_polish_T60-sweepL24` | `ex233_plus5_polish_T60-sweepL24.aig` |
| 25 | 910 | `fam/fpclose/plus5_polish_T60-sweepL25` | `ex233_plus5_polish_T60-sweepL25.aig` |
| 27 | 908 | `fam/fpclose/plus5_polish_T60-sweepL27` | `ex233_plus5_polish_T60-sweepL27.aig` |
| 28 | 792 | `fam/fpclose/pow_bip43m-sop-ser+dch_deepsyn_ifd_dchL128` | `ex233_pow_bip43m-sop-ser+dch_deepsyn_ifd_dchL128.aig` |

### ex234

score 71.85 · VBS depths 20 · covered 20 · front steps 15 · min depth 12 (2147 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2147 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1971 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 14 | 1969 | `gpu-smooth-vbs/L15/d14_polish` | `d14_polish.aig` |
| 17 | 1888 | `fpunary/pow/mux-sop-ser` | `ex234_pow_mux-sop-ser.aig` |
| 18 | 1247 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 1199 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 1031 | `fam/sweep3/s2/dmin_polish` | `ex234_s2-dmin_polish_L20_1031.aig` |
| 21 | 1020 | `fam/sweep3/s1/d21_polish` | `ex234_s1-d21_polish_L21_1020.aig` |
| 23 | 936 | `fam/sweep3/ex234_g0-d29_polish_L29_916_T120-sweepL23` | `ex234_ex234_g0-d29_polish_L29_916_T120-sweepL23.aig` |
| 27 | 918 | `fam/sweep3/ex234_g0-d32_polish_L32_915_T120-sweepL27` | `ex234_ex234_g0-d32_polish_L32_915_T120-sweepL27.aig` |
| 28 | 915 | `fam/sweep3/ex234_g0-d29_polish_L29_916_T120-sweepL28` | `ex234_ex234_g0-d29_polish_L29_916_T120-sweepL28.aig` |
| 29 | 913 | `fam/sweep3/g1/d29_polish` | `ex234_g1-d29_polish_L29_913.aig` |
| 31 | 911 | `fam/sweep3/ex234_g0-d29_polish_L29_916_T120-sweepL31` | `ex234_ex234_g0-d29_polish_L29_916_T120-sweepL31.aig` |
| 32 | 906 | `fam/sweep3/g0/d32_polish` | `ex234_g0-d32_polish_L32_906.aig` |
| 38 | 899 | `fam/sweep3/g0/d55_polish` | `ex234_g0-d55_polish_L38_899.aig` |

### ex235

score 76.88 · VBS depths 16 · covered 16 · front steps 11 · min depth 13 (2917 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2917 | `gpu-smooth-vbs/L13/d28_sweep` | `d28_sweep.aig` |
| 14 | 2198 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2119 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 16 | 2092 | `gpu-smooth-vbs/L17/d16_polish` | `d16_polish.aig` |
| 18 | 1247 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 1224 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 21 | 1222 | `gpu-smooth-plus/L19/plus2_polish` | `plus2_polish.aig` |
| 23 | 1203 | `gpu-smooth-plus/L18/plus5_polish` | `plus5_polish.aig` |
| 26 | 1077 | `fam/fpclose/plus0_polish_T60-sweepL27` | `ex235_plus0_polish_T60-sweepL27.aig` |
| 29 | 1073 | `fam/fpclose/plus0_polish_T60-sweepL30` | `ex235_plus0_polish_T60-sweepL30.aig` |
| 33 | 961 | `fam/fpclose/pow_bip34m-sop-ser+dch_deepsyn_ifd_dchL59` | `ex235_pow_bip34m-sop-ser+dch_deepsyn_ifd_dchL59.aig` |

### ex236

score 70.26 · VBS depths 27 · covered 27 · front steps 20 · min depth 12 (2290 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2290 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 2055 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 2046 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 17 | 2045 | `gpu-smooth-vbs/L14/d26_polish` | `d26_polish.aig` |
| 20 | 1206 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 1189 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 1139 | `gpu-smooth-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 23 | 1130 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 25 | 1030 | `fam/sweep3/g1/dmin_polish` | `ex236_g1-dmin_polish_L25_1030.aig` |
| 26 | 995 | `fam/sweep3/g0/dmin_polish` | `ex236_g0-dmin_polish_L26_995.aig` |
| 27 | 984 | `fam/sweep3/g0/d27_polish` | `ex236_g0-d27_polish_L27_984.aig` |
| 29 | 971 | `fam/sweep3/ex236_g0-d52_polish_L51_930_T120-sweepL29` | `ex236_ex236_g0-d52_polish_L51_930_T120-sweepL29.aig` |
| 32 | 956 | `fam/sweep3/ex236_g0-d52_polish_L51_930_T120-sweepL32` | `ex236_ex236_g0-d52_polish_L51_930_T120-sweepL32.aig` |
| 33 | 953 | `fam/sweep3/g0/d33_polish` | `ex236_g0-d33_polish_L33_953.aig` |
| 34 | 944 | `fam/sweep3/ex236_g0-d52_polish_L51_930_T120-sweepL35` | `ex236_ex236_g0-d52_polish_L51_930_T120-sweepL35.aig` |
| 41 | 921 | `fam/sweep3/g0/d41_polish` | `ex236_g0-d41_polish_L41_921.aig` |
| 47 | 919 | `fam/sweep3/g1/d47_polish` | `ex236_g1-d47_polish_L47_919.aig` |
| 50 | 915 | `fam/sweep3/g1/d76_sweep` | `ex236_g1-d76_sweep_L50_915.aig` |
| 51 | 914 | `fam/sweep3/g0/d60_sweep` | `ex236_g0-d60_sweep_L51_914.aig` |
| 55 | 905 | `fam/sweep3/g0/d76_polish` | `ex236_g0-d76_polish_L55_905.aig` |

### ex237

score 72.78 · VBS depths 27 · covered 26 · front steps 13 · min depth 15 (3707 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 3707 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 3651 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 18 | 3156 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 3086 | `gpu-smooth-vbs/L19/d19_polish` | `d19_polish.aig` |
| 20 | 1144 | `fam/sweep3/g1/dmin_polish` | `ex237_g1-dmin_polish_L20_1144.aig` |
| 21 | 1111 | `fam/sweep3/g1/d21_polish` | `ex237_g1-d21_polish_L21_1111.aig` |
| 22 | 1094 | `fam/sweep3/ex237_g1-plus20_polish_L34_1064_T120-sweepL22` | `ex237_ex237_g1-plus20_polish_L34_1064_T120-sweepL22.aig` |
| 23 | 1089 | `fam/sweep3/ex237_g1-plus20_polish_L34_1064_T120-sweepL23` | `ex237_ex237_g1-plus20_polish_L34_1064_T120-sweepL23.aig` |
| 24 | 1086 | `fam/sweep3/ex237_g1-plus20_polish_L34_1064_T120-sweepL24` | `ex237_ex237_g1-plus20_polish_L34_1064_T120-sweepL24.aig` |
| 25 | 1074 | `fam/sweep3/ex237_g0-d40_polish_L36_1069_T120-sweepL25` | `ex237_ex237_g0-d40_polish_L36_1069_T120-sweepL25.aig` |
| 26 | 1064 | `fam/sweep3/g1/d26_polish` | `ex237_g1-d26_polish_L26_1064.aig` |
| 33 | 1059 | `fam/sweep3/g0/d34_sweep` | `ex237_g0-d34_sweep_L33_1059.aig` |
| 34 | 1052 | `fam/sweep3/g0/d34_polish` | `ex237_g0-d34_polish_L34_1052.aig` |

### ex238

score 68.25 · VBS depths 20 · covered 20 · front steps 21 · min depth 12 (2417 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2417 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 2194 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 2189 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 15 | 2019 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 20 | 1982 | `gpu-smooth-plus/L20/plus2_polish` | `plus2_polish.aig` |
| 22 | 1473 | `gpu-smooth-plus/L22/plus0_polish` | `plus0_polish.aig` |
| 23 | 1446 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 25 | 1383 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 1197 | `fam/sweep3/s1/dmin_polish` | `ex238_s1-dmin_polish_L26_1197.aig` |
| 27 | 1184 | `fam/sweep3/s2/dmin_polish` | `ex238_s2-dmin_polish_L27_1184.aig` |
| 28 | 1127 | `fam/sweep3/g1/dmin_polish` | `ex238_g1-dmin_polish_L28_1127.aig` |
| 30 | 1118 | `fam/sweep3/g0/d30_polish` | `ex238_g0-d30_polish_L30_1118.aig` |
| 31 | 1107 | `fam/sweep3/g1/d31_polish` | `ex238_g1-d31_polish_L31_1107.aig` |
| 40 | 1084 | `fam/sweep3/g1/plus0_polish` | `ex238_g1-plus0_polish_L40_1084.aig` |
| 41 | 1068 | `fam/sweep3/g0/d41_polish` | `ex238_g0-d41_polish_L41_1068.aig` |
| 44 | 1066 | `fam/sweep3/g0/d49_polish` | `ex238_g0-d49_polish_L44_1066.aig` |
| 49 | 1062 | `fam/sweep3/g1/d49_polish` | `ex238_g1-d49_polish_L49_1062.aig` |
| 51 | 1059 | `fam/sweep3/g1/d82_sweep` | `ex238_g1-d82_sweep_L51_1059.aig` |
| 53 | 1058 | `fam/sweep3/g0/d72_sweep` | `ex238_g0-d72_sweep_L53_1058.aig` |
| 54 | 1056 | `fam/sweep3/g1/d82_polish` | `ex238_g1-d82_polish_L54_1056.aig` |
| 56 | 1055 | `fam/sweep3/g0/d72_polish` | `ex238_g0-d72_polish_L56_1055.aig` |

### ex239

score 60.07 · VBS depths 15 · covered 13 · front steps 11 · min depth 16 (3846 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 3846 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 3338 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 3213 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 3041 | `fam/sweep3/dmin_polish_T120-sweepL20` | `ex239_dmin_polish_T120-sweepL20.aig` |
| 22 | 1377 | `fam/sweep3/g1/dmin_polish` | `ex239_g1-dmin_polish_L22_1377.aig` |
| 23 | 1356 | `fam/sweep3/g0/d23_polish` | `ex239_g0-d23_polish_L23_1356.aig` |
| 24 | 1344 | `fam/sweep3/g0/d24_polish` | `ex239_g0-d24_polish_L24_1344.aig` |
| 26 | 1334 | `fam/sweep3/g1/d26_polish` | `ex239_g1-d26_polish_L26_1334.aig` |
| 27 | 1324 | `fam/sweep3/g1/d27_polish` | `ex239_g1-d27_polish_L27_1324.aig` |
| 29 | 1322 | `fam/sweep3/g0/d29_polish` | `ex239_g0-d29_polish_L29_1322.aig` |
| 30 | 1317 | `fam/sweep3/g0/d30_polish` | `ex239_g0-d30_polish_L30_1317.aig` |

### ex240

score 68.00 · VBS depths 32 · covered 32 · front steps 26 · min depth 14 (2448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2448 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2365 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 2336 | `gpu-smooth-vbs/L16/d16_polish` | `d16_polish.aig` |
| 17 | 1654 | `fam/sweep3/dmin_polish_T60-sweepL20` | `ex240_dmin_polish_T60-sweepL20.aig` |
| 20 | 1478 | `fam/sweep3/dmin_polish_T120-sweepL20` | `ex240_dmin_polish_T120-sweepL20.aig` |
| 24 | 1434 | `gpu-smooth-vbs/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 1186 | `gpu-fam-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 26 | 1102 | `gpu-smooth-plus/L26/plus0_polish` | `plus0_polish.aig` |
| 27 | 1043 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 28 | 995 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 605 | `fp8bin/add2_r+dch+syn8` | `ex240_add2_r+dch+syn8.aig` |
| 31 | 479 | `best/dmin_polish` | `dmin_polish.aig` |
| 32 | 456 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 33 | 365 | `fam/sweep3/g0/dmin_polish` | `ex240_g0-dmin_polish_L33_365.aig` |
| 34 | 355 | `fam/sweep3/ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL34` | `ex240_ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL34.aig` |
| 35 | 333 | `fam/sweep3/g0/dmin_polish` | `ex240_g0-dmin_polish_L35_333.aig` |
| 36 | 329 | `fam/sweep3/ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL36` | `ex240_ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL36.aig` |
| 37 | 320 | `fam/sweep3/ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL37` | `ex240_ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL37.aig` |
| 38 | 317 | `fam/sweep3/ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL38` | `ex240_ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL38.aig` |
| 39 | 313 | `fam/sweep3/ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL39` | `ex240_ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL39.aig` |
| 40 | 309 | `fam/sweep3/ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL40` | `ex240_ex240_ex240_ex240_plus2_polish_T60-sweepL53_T120-sweepL53_T120-sweepL53_T120-sweepL40.aig` |
| 42 | 305 | `fam/sweep3/g0/d43_polish` | `ex240_g0-d43_polish_L42_305.aig` |
| 43 | 303 | `fam/sweep3/g0/d43_polish` | `ex240_g0-d43_polish_L43_303.aig` |
| 44 | 301 | `fam/sweep3/g0/d44_polish` | `ex240_g0-d44_polish_L44_301.aig` |
| 45 | 300 | `fam/sweep3/g0/d46_polish` | `ex240_g0-d46_polish_L45_300.aig` |
| 47 | 291 | `fam/sweep3/g0/d47_polish` | `ex240_g0-d47_polish_L47_291.aig` |

### ex241

score 80.93 · VBS depths 15 · covered 15 · front steps 13 · min depth 12 (970 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 970 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 946 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 943 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 363 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 348 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 314 | `gpu-smooth-plus/L21/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 292 | `fam/sweep3/s1/dmin_polish` | `ex241_s1-dmin_polish_L18_292.aig` |
| 19 | 286 | `fam/sweep3/s0/d19_polish` | `ex241_s0-d19_polish_L19_286.aig` |
| 20 | 246 | `fam/sweep3/g1/dmin_polish` | `ex241_g1-dmin_polish_L20_246.aig` |
| 21 | 241 | `fam/sweep3/g0/d21_polish` | `ex241_g0-d21_polish_L21_241.aig` |
| 22 | 238 | `fam/sweep3/g1/d22_polish` | `ex241_g1-d22_polish_L22_238.aig` |
| 24 | 229 | `fam/sweep3/ex241_g0-d29_polish_L29_227_T120-sweepL24` | `ex241_ex241_g0-d29_polish_L29_227_T120-sweepL24.aig` |
| 26 | 221 | `fam/sweep3/g1/d27_sweep` | `ex241_g1-d27_sweep_L26_221.aig` |

### ex242

score 72.33 · VBS depths 15 · covered 15 · front steps 8 · min depth 12 (946 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 946 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 16 | 336 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 306 | `gpu-smooth-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 297 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 20 | 294 | `gpu-smooth-plus/L20/plus0_polish` | `plus0_polish.aig` |
| 22 | 291 | `gpu-smooth-plus/L20/plus2_polish` | `plus2_polish.aig` |
| 23 | 289 | `gpu-smooth-plus/L27/plus0_sweep` | `plus0_sweep.aig` |
| 26 | 285 | `gpu-smooth-plus/L27/plus10_polish` | `plus10_polish.aig` |

### ex243

score 107.17 · VBS depths 78 · covered 78 · front steps 28 · min depth 14 (2435 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2435 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2376 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 2351 | `gpu-smooth-vbs/L16/d16_polish` | `d16_polish.aig` |
| 18 | 1309 | `gpu-fam-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 20 | 1174 | `gpu-smooth-vbs/L23/dmin_polish` | `dmin_polish.aig` |
| 25 | 1166 | `gpu-smooth-vbs/L23/d25_polish` | `d25_polish.aig` |
| 28 | 1158 | `gpu-smooth-vbs/L23/d132_polish` | `d132_polish.aig` |
| 29 | 1153 | `gpu-smooth-vbs/L23/d149_polish` | `d149_polish.aig` |
| 36 | 1135 | `gpu-smooth-plus/L40/dmin_polish` | `dmin_polish.aig` |
| 40 | 1084 | `gpu-smooth-plus/L40/plus0_polish` | `plus0_polish.aig` |
| 41 | 1077 | `gpu-smooth-plus/L40/plus2_sweep` | `plus2_sweep.aig` |
| 42 | 1066 | `gpu-smooth-plus/L40/plus2_polish` | `plus2_polish.aig` |
| 43 | 1065 | `gpu-smooth-plus/L40/plus5_sweep` | `plus5_sweep.aig` |
| 44 | 1050 | `gpu-fam-plus/L39/plus5_polish` | `plus5_polish.aig` |
| 47 | 988 | `gpu-smooth-plus/L48/dmin_polish` | `dmin_polish.aig` |
| 48 | 878 | `gpu-smooth-plus/L54/dmin_polish` | `dmin_polish.aig` |
| 53 | 865 | `gpu-smooth-plus/L48/plus5_polish` | `plus5_polish.aig` |
| 54 | 809 | `gpu-smooth-plus/L54/plus0_polish` | `plus0_polish.aig` |
| 56 | 801 | `gpu-smooth-plus/L54/plus2_polish` | `plus2_polish.aig` |
| 59 | 778 | `gpu-smooth-plus/L54/plus5_polish` | `plus5_polish.aig` |
| 64 | 775 | `gpu-smooth-plus/L54/plus10_polish` | `plus10_polish.aig` |
| 67 | 771 | `gpu-smooth-plus/L68/plus0_polish` | `plus0_polish.aig` |
| 70 | 768 | `gpu-smooth-plus/L68/plus2_polish` | `plus2_polish.aig` |
| 150 | 752 | `gpu-smooth-plus/L151/plus0_polish` | `plus0_polish.aig` |
| 152 | 750 | `gpu-smooth-plus/L151/plus2_polish` | `plus2_polish.aig` |
| 154 | 747 | `gpu-smooth-plus/L151/plus5_polish` | `plus5_polish.aig` |
| 157 | 743 | `gpu-smooth-plus/L157/plus0_polish` | `plus0_polish.aig` |
| 160 | 741 | `gpu-smooth-plus/L157/plus5_polish` | `plus5_polish.aig` |

### ex244

score 71.94 · VBS depths 17 · covered 17 · front steps 14 · min depth 11 (577 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 577 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 481 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 13 | 471 | `gpu-smooth-vbs/L16/d13_polish` | `d13_polish.aig` |
| 14 | 460 | `gpu-smooth-vbs/L16/d14_polish` | `d14_polish.aig` |
| 18 | 385 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 20 | 326 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 251 | `fam/sweep3/ex244_g1-d32_polish_L32_196_T120-sweepL21` | `ex244_ex244_g1-d32_polish_L32_196_T120-sweepL21.aig` |
| 22 | 244 | `fam/sweep3/ex244_g1-d32_polish_L32_196_T120-sweepL22` | `ex244_ex244_g1-d32_polish_L32_196_T120-sweepL22.aig` |
| 23 | 237 | `fam/sweep3/ex244_g0-d36_polish_L35_193_T120-sweepL23` | `ex244_ex244_g0-d36_polish_L35_193_T120-sweepL23.aig` |
| 24 | 236 | `fam/sweep3/g1/dmin_polish` | `ex244_g1-dmin_polish_L24_236.aig` |
| 26 | 198 | `fam/sweep3/ex244_g1-d32_polish_L32_196_T120-sweepL26` | `ex244_ex244_g1-d32_polish_L32_196_T120-sweepL26.aig` |
| 29 | 197 | `fam/sweep3/g0/d30_sweep` | `ex244_g0-d30_sweep_L29_197.aig` |
| 30 | 196 | `fam/sweep3/g0/d30_polish` | `ex244_g0-d30_polish_L30_196.aig` |
| 32 | 192 | `fam/sweep3/ex244_g0-d36_polish_L35_193_T120-sweepL32` | `ex244_ex244_g0-d36_polish_L35_193_T120-sweepL32.aig` |

### ex245

score 49.80 · VBS depths 20 · covered 20 · front steps 20 · min depth 12 (1190 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1190 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1117 | `gpu-smooth-vbs/L12/d13_polish` | `d13_polish.aig` |
| 14 | 1096 | `gpu-smooth-vbs/L14/d45_sweep` | `d45_sweep.aig` |
| 15 | 1088 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 1044 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 17 | 1029 | `gpu-smooth-vbs/L17/d17_polish` | `d17_polish.aig` |
| 18 | 1013 | `gpu-smooth-vbs/L17/d45_sweep` | `d45_sweep.aig` |
| 20 | 983 | `gpu-smooth-vbs/L17/d20_polish` | `d20_polish.aig` |
| 22 | 975 | `gpu-smooth-vbs/L17/d23_polish` | `d23_polish.aig` |
| 23 | 726 | `gpu-fam-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 24 | 635 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 607 | `best/plus2_polish` | `plus2_polish.aig` |
| 26 | 589 | `best/d26_polish` | `d26_polish.aig` |
| 28 | 445 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 30 | 413 | `gpu-smooth-plus/L28/plus2_polish` | `plus2_polish.aig` |
| 31 | 412 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 33 | 365 | `gpu-smooth-plus/L28/plus5_polish` | `plus5_polish.aig` |
| 36 | 282 | `fam/sweep2/ex245_psyng_T45-sweep2L36` | `ex245_ex245_psyng_T45-sweep2L36.aig` |
| 40 | 274 | `fam/sweep2/ex245_psyng_T45-sweep2L41` | `ex245_ex245_psyng_T45-sweep2L41.aig` |
| 45 | 269 | `fam/sweep2/ex245_rdch_T45-sweep2L45` | `ex245_ex245_rdch_T45-sweep2L45.aig` |

### ex246

score 74.36 · VBS depths 11 · covered 11 · front steps 12 · min depth 11 (591 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 591 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 311 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 273 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 260 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 220 | `fam/sweep3/s1/dmin_polish` | `ex246_s1-dmin_polish_L15_220.aig` |
| 16 | 167 | `fam/sweep3/g1/dmin_polish` | `ex246_g1-dmin_polish_L16_167.aig` |
| 17 | 165 | `fam/sweep3/g1/d17_polish` | `ex246_g1-d17_polish_L17_165.aig` |
| 18 | 158 | `fam/sweep3/g0/dmin_polish` | `ex246_g0-dmin_polish_L18_158.aig` |
| 19 | 154 | `fam/sweep3/g0/d19_polish` | `ex246_g0-d19_polish_L19_154.aig` |
| 20 | 150 | `fam/sweep3/g0/d20_polish` | `ex246_g0-d20_polish_L20_150.aig` |
| 22 | 147 | `fam/sweep3/g0/plus0_sweep` | `ex246_g0-plus0_sweep_L22_147.aig` |
| 28 | 146 | `fam/sweep3/ex246_g0-d26_sweep_L25_148_T120-sweepL30` | `ex246_ex246_g0-d26_sweep_L25_148_T120-sweepL30.aig` |

### ex247

score 70.38 · VBS depths 16 · covered 16 · front steps 10 · min depth 11 (711 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 711 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 383 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 326 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 296 | `gpu-smooth-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 223 | `gpu-smooth-plus/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 207 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 18 | 199 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 20 | 195 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 191 | `gpu-smooth-plus/L16/plus5_polish` | `plus5_polish.aig` |
| 24 | 189 | `gpu-smooth-plus/L22/plus2_polish` | `plus2_polish.aig` |

### ex248

score 56.38 · VBS depths 16 · covered 16 · front steps 12 · min depth 13 (2681 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2681 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1912 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 1904 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 572 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 368 | `gpu-smooth-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 357 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 19 | 343 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 20 | 339 | `gpu-smooth-plus/L20/plus0_polish` | `plus0_polish.aig` |
| 22 | 336 | `gpu-smooth-plus/L24/plus0_polish` | `plus0_polish.aig` |
| 24 | 335 | `gpu-smooth-plus/L20/plus10_polish` | `plus10_polish.aig` |
| 27 | 232 | `fam/sweep2/ex248_abclog_pdch_T45-sweep2L27` | `ex248_ex248_abclog_pdch_T45-sweep2L27.aig` |
| 29 | 230 | `fam/sweep2/ex248_abclog_pdch_T45-sweep2L34` | `ex248_ex248_abclog_pdch_T45-sweep2L34.aig` |

### ex249

score 76.45 · VBS depths 11 · covered 11 · front steps 8 · min depth 10 (290 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 290 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 243 | `gpu-smooth-vbs/L12/d12_sweep` | `d12_sweep.aig` |
| 12 | 237 | `gpu-smooth-vbs/L12/d13_sweep` | `d13_sweep.aig` |
| 13 | 156 | `fam/sweep3/g1/dmin_polish` | `ex249_g1-dmin_polish_L13_156.aig` |
| 14 | 135 | `fam/sweep3/g0/d14_polish` | `ex249_g0-d14_polish_L14_135.aig` |
| 16 | 133 | `fam/sweep3/g0/d16_polish` | `ex249_g0-d16_polish_L16_133.aig` |
| 17 | 132 | `fam/sweep3/g0/d17_polish` | `ex249_g0-d17_polish_L17_132.aig` |
| 20 | 130 | `fam/sweep3/plus0_sweep_T60-sweepL24` | `ex249_plus0_sweep_T60-sweepL24.aig` |

### ex250

score 47.35 · VBS depths 20 · covered 20 · front steps 15 · min depth 13 (1511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1511 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1361 | `gpu-smooth-plus/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 1347 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 18 | 1340 | `gpu-smooth-vbs/L14/d18_polish` | `d18_polish.aig` |
| 22 | 472 | `gpu-smooth-plus/L22/plus0_polish` | `plus0_polish.aig` |
| 23 | 457 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 24 | 452 | `gpu-smooth-plus/L24/plus0_polish` | `plus0_polish.aig` |
| 25 | 451 | `gpu-smooth-plus/L23/plus2_polish` | `plus2_polish.aig` |
| 26 | 442 | `gpu-fam-vbs6/L22/d26_polish` | `d26_polish.aig` |
| 28 | 422 | `fam/sweep2/plus0_sweep_T60-sweep2L28` | `ex250_plus0_sweep_T60-sweep2L28.aig` |
| 29 | 418 | `fam/sweep2/plus0_sweep_T60-sweep2L29` | `ex250_plus0_sweep_T60-sweep2L29.aig` |
| 31 | 410 | `fam/sweep2/plus0_sweep_T60-sweep2L31` | `ex250_plus0_sweep_T60-sweep2L31.aig` |
| 32 | 408 | `fam/sweep2/plus0_sweep_T60-sweep2L32` | `ex250_plus0_sweep_T60-sweep2L32.aig` |
| 33 | 403 | `fam/sweep2/plus0_sweep_T60-sweep2L33` | `ex250_plus0_sweep_T60-sweep2L33.aig` |
| 36 | 391 | `fam/sweep2/plus0_sweep_T60-sweep2L36` | `ex250_plus0_sweep_T60-sweep2L36.aig` |

### ex251

score 129.83 · VBS depths 18 · covered 18 · front steps 10 · min depth 13 (2865 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2865 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 2127 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 2101 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 328 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 311 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 282 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 24 | 270 | `gpu-smooth-plus/L24/plus0_polish` | `plus0_polish.aig` |
| 26 | 258 | `gpu-smooth-plus/L21/plus5_polish` | `plus5_polish.aig` |
| 28 | 257 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 30 | 256 | `gpu-smooth-plus/L28/plus2_polish` | `plus2_polish.aig` |

### ex252

score 97.38 · VBS depths 13 · covered 13 · front steps 10 · min depth 13 (1024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1024 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 1009 | `gpu-smooth-vbs/L14/d14_polish` | `d14_polish.aig` |
| 15 | 260 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 241 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 150 | `gpu-fam-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 144 | `gpu-fam-vbs6/L17/d18_sweep` | `d18_sweep.aig` |
| 19 | 139 | `small/d19_polish` | `d19_polish.aig` |
| 20 | 136 | `gpu-smooth-plus/L18/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 134 | `gpu-smooth-plus/L18/plus5_sweep` | `plus5_sweep.aig` |
| 23 | 133 | `best/d24_polish` | `d24_polish.aig` |

### ex253

score 90.90 · VBS depths 10 · covered 10 · front steps 8 · min depth 12 (179 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 179 | `gpu-fam-plus/L12/plus0_sweep` | `plus0_sweep.aig` |
| 13 | 176 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 152 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 149 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 115 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 113 | `gpu-fam-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 45.77 · VBS depths 30 · covered 30 · front steps 25 · min depth 14 (3068 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3068 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 15 | 3056 | `gpu-smooth-vbs/L18/d15_polish` | `d15_polish.aig` |
| 17 | 3051 | `gpu-smooth-vbs/L18/d33_polish` | `d33_polish.aig` |
| 18 | 3047 | `gpu-smooth-vbs/L18/d32_polish` | `d32_polish.aig` |
| 21 | 2626 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 2550 | `gpu-smooth-vbs/L21/d22_polish` | `d22_polish.aig` |
| 23 | 2503 | `gpu-smooth-vbs/L21/d23_polish` | `d23_polish.aig` |
| 24 | 835 | `gpu-smooth-plus/L24/plus0_polish` | `plus0_polish.aig` |
| 25 | 731 | `gpu-smooth-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 26 | 713 | `gpu-smooth-plus/L40/dmin_polish` | `dmin_polish.aig` |
| 27 | 704 | `gpu-smooth-plus/L25/plus2_polish` | `plus2_polish.aig` |
| 29 | 683 | `fam/sweep2/plus0_polish-sweep2L29` | `ex254_plus0_polish-sweep2L29.aig` |
| 30 | 670 | `fam/sweep2/plus0_polish-sweep2L30` | `ex254_plus0_polish-sweep2L30.aig` |
| 31 | 666 | `fam/sweep2/plus5_sweep-sweep2L31` | `ex254_plus5_sweep-sweep2L31.aig` |
| 32 | 661 | `fam/sweep2/plus5_sweep-sweep2L32` | `ex254_plus5_sweep-sweep2L32.aig` |
| 33 | 658 | `fam/sweep2/plus5_sweep-sweep2L33` | `ex254_plus5_sweep-sweep2L33.aig` |
| 34 | 654 | `fam/sweep2/plus5_sweep-sweep2L34` | `ex254_plus5_sweep-sweep2L34.aig` |
| 35 | 632 | `fam/sweep2/plus0_polish_T60-sweep2L35` | `ex254_plus0_polish_T60-sweep2L35.aig` |
| 36 | 619 | `fam/sweep2/ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L36` | `ex254_ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L36.aig` |
| 39 | 603 | `fam/sweep2/ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L39` | `ex254_ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L39.aig` |
| 41 | 587 | `fam/sweep2/ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L41` | `ex254_ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L41.aig` |
| 45 | 567 | `fam/sweep2/ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L45` | `ex254_ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L45.aig` |
| 48 | 554 | `fam/sweep2/ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L48` | `ex254_ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L48.aig` |
| 49 | 550 | `fam/sweep2/ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L53` | `ex254_ex254_tdm-arrc0-norm-psopdrw_T45-sweep2L53.aig` |
| 59 | 543 | `fam/sweep2/ex254_tdm-sklansky-norm-psopdch2_T45-sweep2L67` | `ex254_ex254_tdm-sklansky-norm-psopdch2_T45-sweep2L67.aig` |

### ex255

score 62.00 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (234 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 234 | `gpu-smooth-vbs/L8/dmin_polish` | `dmin_polish.aig` |
| 9 | 230 | `gpu-smooth-vbs/L9/dmin_polish` | `dmin_polish.aig` |
| 10 | 228 | `gpu-smooth-vbs/L10/d10_polish` | `d10_polish.aig` |
| 11 | 92 | `gpu-mulsq/struct_and.tdm.bk.area+dch_sopb@11/dmin_polish` | `dmin_polish.aig` |
| 12 | 86 | `best/plus0_polish` | `plus0_polish.aig` |
| 13 | 84 | `best/d13_polish` | `d13_polish.aig` |
| 15 | 82 | `best/plus5_sweep` | `plus5_sweep.aig` |

### ex256

score 62.44 · VBS depths 9 · covered 9 · front steps 9 · min depth 11 (1172 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1172 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 1129 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 13 | 1126 | `gpu-smooth-vbs/L13/d13_polish` | `d13_polish.aig` |
| 14 | 164 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif@14/dmin_polish` | `dmin_polish.aig` |
| 15 | 156 | `best/plus0_polish` | `plus0_polish.aig` |
| 16 | 151 | `small/d16_sweep` | `d16_sweep.aig` |
| 17 | 148 | `fam/sweep3/s0/d17_polish` | `ex256_s0-d17_polish_L17_148.aig` |
| 18 | 143 | `fam/sweep3/g0/d18_polish` | `ex256_g0-d18_polish_L18_143.aig` |
| 20 | 137 | `fam/sweep3/g0/d20_polish` | `ex256_g0-d20_polish_L20_137.aig` |

### ex257

score 82.18 · VBS depths 11 · covered 11 · front steps 11 · min depth 13 (4739 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 4739 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 4386 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 264 | `gpu-mulsq/struct_and.dadda.arr0.area+dch_sopb@15/dmin_polish` | `dmin_polish.aig` |
| 16 | 243 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 240 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.area+dch_sopb@16/d17_sweep` | `d17_sweep.aig` |
| 18 | 234 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 228 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 20 | 225 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 224 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 222 | `best/plus5_polish` | `plus5_polish.aig` |
| 23 | 220 | `gpu-smooth-plus/L22/plus2_sweep` | `plus2_sweep.aig` |

### ex258

score 80.27 · VBS depths 15 · covered 15 · front steps 12 · min depth 15 (20204 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 20204 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 15624 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 18 | 351 | `gpu-smooth-plus/L19/dmin_sweep` | `dmin_sweep.aig` |
| 19 | 344 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d19_polish` | `d19_polish.aig` |
| 20 | 340 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 331 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d21_polish` | `d21_polish.aig` |
| 22 | 327 | `small/d22_sweep` | `d22_sweep.aig` |
| 23 | 322 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 320 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 318 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |
| 26 | 316 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 315 | `intarith/and-tdm-ripple-area` | `ex258_and-tdm-ripple-area.aig` |

### ex259

score 87.86 · VBS depths 14 · covered 14 · front steps 14 · min depth 17 (79227 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 79227 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 57009 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 494 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@19/dmin_polish` | `dmin_polish.aig` |
| 20 | 472 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@19/d20_polish` | `d20_polish.aig` |
| 21 | 459 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 453 | `gpu-smooth-plus/L22/plus0_sweep` | `plus0_sweep.aig` |
| 23 | 447 | `intarith/and-dadda-hyb4-sklansky-area+drw` | `ex259_and-dadda-hyb4-sklansky-area+drw.aig` |
| 24 | 438 | `gpu-smooth-plus/L24/plus0_sweep` | `plus0_sweep.aig` |
| 25 | 436 | `best/plus5_polish` | `plus5_polish.aig` |
| 26 | 433 | `gpu-smooth-plus/L24/plus2_sweep` | `plus2_sweep.aig` |
| 27 | 432 | `best/d27_polish` | `d27_polish.aig` |
| 29 | 428 | `gpu-smooth-plus/L24/plus5_sweep` | `plus5_sweep.aig` |
| 30 | 425 | `gpu-smooth-plus/L21/plus10_sweep` | `plus10_sweep.aig` |
| 31 | 424 | `intarith/and-tdm-ripple-area` | `ex259_and-tdm-ripple-area.aig` |

### ex260

score 49.40 · VBS depths 5 · covered 5 · front steps 8 · min depth 8 (205 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 205 | `gpu-smooth-vbs/L8/dmin_polish` | `dmin_polish.aig` |
| 9 | 197 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 10 | 195 | `gpu-smooth-vbs/L10/d10_polish` | `d10_polish.aig` |
| 11 | 96 | `gpu-mulsq/struct_and.dadda.arr0.area+dch_sopb@11/dmin_sweep` | `dmin_sweep.aig` |
| 12 | 92 | `best/dmin_sweep` | `dmin_sweep.aig` |
| 13 | 88 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 14 | 87 | `gpu-smooth-plus/L14/plus0_sweep` | `plus0_sweep.aig` |
| 15 | 84 | `best/plus2_sweep` | `plus2_sweep.aig` |

### ex261

score 68.62 · VBS depths 13 · covered 12 · front steps 11 · min depth 11 (824 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 824 | `gpu-smooth-vbs/L12/d19_sweep` | `d19_sweep.aig` |
| 12 | 821 | `gpu-smooth-vbs/L11/d12_polish` | `d12_polish.aig` |
| 13 | 819 | `gpu-smooth-vbs/L11/d13_polish` | `d13_polish.aig` |
| 14 | 164 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif8@14/dmin_sweep` | `dmin_sweep.aig` |
| 15 | 155 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 16 | 151 | `best/d16_polish` | `d16_polish.aig` |
| 17 | 149 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif8@14/d17_sweep` | `d17_sweep.aig` |
| 18 | 143 | `fam/sweep3/g1/d19_sweep` | `ex261_g1-d19_sweep_L18_143.aig` |
| 19 | 142 | `fam/sweep3/g1/d19_polish` | `ex261_g1-d19_polish_L19_142.aig` |
| 20 | 140 | `fam/sweep3/g1/d20_polish` | `ex261_g1-d20_polish_L20_140.aig` |
| 27 | 139 | `fam/sweep3/g0/d27_polish` | `ex261_g0-d27_polish_L27_139.aig` |

### ex262

score 83.33 · VBS depths 15 · covered 15 · front steps 11 · min depth 13 (3151 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3151 | `gpu-smooth-vbs/L14/d17_sweep` | `d17_sweep.aig` |
| 14 | 3138 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 3135 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 248 | `gpu-mulsq/struct_and.dadda.csel8-arr0.depth+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 239 | `gpu-smooth-vbs/L16/d17_polish` | `d17_polish.aig` |
| 18 | 237 | `small/d18_sweep` | `d18_sweep.aig` |
| 19 | 228 | `gpu-smooth-plus/L17/plus2_polish` | `plus2_polish.aig` |
| 20 | 227 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 226 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 223 | `gpu-smooth-plus/L20/plus2_sweep` | `plus2_sweep.aig` |
| 23 | 221 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |

### ex263

score 79.00 · VBS depths 17 · covered 17 · front steps 10 · min depth 15 (15079 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 15079 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 12361 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 355 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 19 | 346 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@18/d19_sweep` | `d19_sweep.aig` |
| 20 | 337 | `gpu-smooth-plus/L18/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 331 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 23 | 323 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 320 | `gpu-smooth-plus/L24/plus0_sweep` | `plus0_sweep.aig` |
| 26 | 317 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 314 | `gpu-smooth-plus/L24/plus5_sweep` | `plus5_sweep.aig` |

### ex264

score 85.05 · VBS depths 21 · covered 21 · front steps 12 · min depth 17 (61107 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 61107 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 46130 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 488 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 462 | `gpu-smooth-vbs/L19/d20_polish` | `d20_polish.aig` |
| 21 | 453 | `gpu-smooth-plus/L25/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 445 | `gpu-smooth-plus/L20/plus2_polish` | `plus2_polish.aig` |
| 23 | 444 | `gpu-smooth-vbs/L19/d23_polish` | `d23_polish.aig` |
| 24 | 437 | `gpu-smooth-plus/L22/plus2_sweep` | `plus2_sweep.aig` |
| 26 | 431 | `gpu-smooth-plus/L26/plus0_polish` | `plus0_polish.aig` |
| 28 | 429 | `gpu-smooth-plus/L26/plus2_sweep` | `plus2_sweep.aig` |
| 30 | 427 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 31 | 424 | `intarith/and-tdm-ripple-area` | `ex264_and-tdm-ripple-area.aig` |

### ex265

score 75.00 · VBS depths 6 · covered 5 · front steps 4 · min depth 7 (45 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 7 | 45 | `fam/udiv_search:front` | `s1_1486.aig` |
| 8 | 43 | `fam/udiv_search:front` | `s1_1000.aig` |
| 11 | 42 | `fam/udiv_search:front` | `s1_170.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 73.67 · VBS depths 12 · covered 11 · front steps 10 · min depth 9 (118 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 118 | `gpu-smooth-vbs/L9/dmin_sweep` | `dmin_sweep.aig` |
| 10 | 114 | `gpu-smooth-vbs/L9/d10_sweep` | `d10_sweep.aig` |
| 13 | 104 | `fam/sweep3/s1/dmin_polish` | `ex266_s1-dmin_polish_L13_104.aig` |
| 14 | 101 | `fam/sweep3/s1/d14_polish` | `ex266_s1-d14_polish_L14_101.aig` |
| 15 | 99 | `fam/sweep3/s1/d15_polish` | `ex266_s1-d15_polish_L15_99.aig` |
| 16 | 95 | `fam/sweep3/g0/dmin_polish` | `ex266_g0-dmin_polish_L16_95.aig` |
| 18 | 87 | `fam/sweep3/g0/d18_polish` | `ex266_g0-d18_polish_L18_87.aig` |
| 20 | 80 | `fam/sweep3/g0/d20_polish` | `ex266_g0-d20_polish_L20_80.aig` |
| 22 | 78 | `fam/sweep3/g0/d22_polish` | `ex266_g0-d22_polish_L22_78.aig` |
| 23 | 77 | `fam/sweep3/g0/d23_polish` | `ex266_g0-d23_polish_L23_77.aig` |

### ex267

score 76.33 · VBS depths 21 · covered 21 · front steps 18 · min depth 10 (347 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 347 | `gpu-smooth-vbs/L10/d12_sweep` | `d12_sweep.aig` |
| 11 | 303 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 12 | 286 | `gpu-smooth-vbs/L15/d13_sweep` | `d13_sweep.aig` |
| 13 | 281 | `gpu-smooth-vbs/L15/d13_polish` | `d13_polish.aig` |
| 15 | 280 | `gpu-smooth-vbs/L12/d16_polish` | `d16_polish.aig` |
| 17 | 196 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 18 | 192 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 19 | 170 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 21 | 168 | `gpu-smooth-plus/L22/plus2_polish` | `plus2_polish.aig` |
| 24 | 163 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 162 | `small/d29_polish` | `d29_polish.aig` |
| 31 | 154 | `gpu-smooth-plus/L31/plus0_sweep` | `plus0_sweep.aig` |
| 32 | 145 | `small/d33_sweep` | `d33_sweep.aig` |
| 33 | 137 | `small/d33_polish` | `d33_polish.aig` |
| 35 | 134 | `gpu-smooth-plus/L33/plus2_polish` | `plus2_polish.aig` |
| 36 | 133 | `gpu-smooth-plus/L33/plus5_sweep` | `plus5_sweep.aig` |
| 38 | 132 | `small/plus0_polish` | `plus0_polish.aig` |
| 40 | 130 | `small/plus0_polish` | `plus0_polish.aig` |

### ex268

score 74.40 · VBS depths 30 · covered 30 · front steps 17 · min depth 12 (899 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 899 | `gpu-smooth-vbs/L12/d26_sweep` | `d26_sweep.aig` |
| 13 | 740 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 14 | 696 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 663 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 408 | `gpu-smooth-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 21 | 378 | `gpu-smooth-plus/L21/plus0_polish` | `plus0_polish.aig` |
| 23 | 301 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 27 | 283 | `fam/udiv-gpu:gpu-udiv/s2/dmin_polish` | `dmin_polish.aig` |
| 31 | 261 | `gpu-smooth-plus/L32/plus0_sweep` | `plus0_sweep.aig` |
| 36 | 260 | `gpu-smooth-plus/L50/dmin_polish` | `dmin_polish.aig` |
| 44 | 213 | `gpu-smooth-plus/L44/plus0_sweep` | `plus0_sweep.aig` |
| 46 | 209 | `gpu-smooth-plus/L44/plus2_sweep` | `plus2_sweep.aig` |
| 49 | 198 | `gpu-smooth-plus/L44/plus5_sweep` | `plus5_sweep.aig` |
| 52 | 194 | `small/d52_polish` | `d52_polish.aig` |
| 53 | 191 | `gpu-smooth-plus/L50/plus5_sweep` | `plus5_sweep.aig` |
| 54 | 188 | `gpu-smooth-plus/L44/plus10_sweep` | `plus10_sweep.aig` |
| 57 | 185 | `intarith/restore-hyb6-bk-area+dch` | `ex268_restore-hyb6-bk-area+dch.aig` |

### ex269

score 87.70 · VBS depths 50 · covered 50 · front steps 24 · min depth 14 (2197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2197 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 1840 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 16 | 1788 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 1776 | `gpu-smooth-vbs/L17/d19_polish` | `d19_polish.aig` |
| 21 | 1765 | `gpu-smooth-vbs/L17/d64_polish` | `d64_polish.aig` |
| 22 | 652 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 25 | 565 | `gpu-smooth-vbs/L22/d25_polish` | `d25_polish.aig` |
| 27 | 420 | `gpu-smooth-plus/L33/dmin_polish` | `dmin_polish.aig` |
| 29 | 408 | `best/d29_polish` | `d29_polish.aig` |
| 30 | 373 | `gpu-smooth-plus/L28/plus2_polish` | `plus2_polish.aig` |
| 33 | 363 | `gpu-smooth-plus/L28/plus5_sweep` | `plus5_sweep.aig` |
| 37 | 350 | `gpu-smooth-plus/L28/plus10_sweep` | `plus10_sweep.aig` |
| 38 | 346 | `gpu-smooth-plus/L28/plus20_polish` | `plus20_polish.aig` |
| 50 | 320 | `gpu-smooth-plus/L48/plus2_polish` | `plus2_polish.aig` |
| 53 | 301 | `small/d53_sweep` | `d53_sweep.aig` |
| 54 | 295 | `small/d54_polish` | `d54_polish.aig` |
| 58 | 293 | `gpu-smooth-plus/L48/plus10_polish` | `plus10_polish.aig` |
| 59 | 275 | `gpu-smooth-plus/L59/plus0_polish` | `plus0_polish.aig` |
| 61 | 271 | `gpu-smooth-plus/L59/plus2_polish` | `plus2_polish.aig` |
| 64 | 261 | `gpu-smooth-plus/L59/plus5_polish` | `plus5_polish.aig` |
| 68 | 258 | `gpu-smooth-plus/L59/plus10_sweep` | `plus10_sweep.aig` |
| 72 | 257 | `gpu-smooth-plus/L73/plus0_polish` | `plus0_polish.aig` |
| 74 | 253 | `gpu-smooth-plus/L73/plus2_polish` | `plus2_polish.aig` |
| 75 | 251 | `gpu-smooth-plus/L73/plus5_polish` | `plus5_polish.aig` |

### ex270

score 68.77 · VBS depths 13 · covered 13 · front steps 11 · min depth 9 (409 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 409 | `gpu-smooth-vbs/L9/dmin_sweep` | `dmin_sweep.aig` |
| 10 | 394 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 389 | `gpu-smooth-vbs/L10/d11_polish` | `d11_polish.aig` |
| 13 | 233 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 206 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 15 | 198 | `gpu-smooth-vbs/L13/d15_polish` | `d15_polish.aig` |
| 16 | 191 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 187 | `gpu-smooth-plus/L18/plus0_sweep` | `plus0_sweep.aig` |
| 18 | 182 | `fam/sweep3/s1/d18_polish` | `ex270_s1-d18_polish_L18_182.aig` |
| 19 | 181 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 24 | 178 | `small/plus0_polish` | `plus0_polish.aig` |

### ex271

score 81.10 · VBS depths 30 · covered 30 · front steps 20 · min depth 11 (1768 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1768 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 1677 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 13 | 1676 | `gpu-smooth-vbs/L15/d13_polish` | `d13_polish.aig` |
| 14 | 1673 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 15 | 1671 | `gpu-smooth-vbs/L15/d17_polish` | `d17_polish.aig` |
| 16 | 405 | `gpu-mulsq/struct_fold.dadda.hyb4-sklansky.area+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 363 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 344 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 19 | 342 | `gpu-smooth-vbs/L17/d19_sweep` | `d19_sweep.aig` |
| 20 | 338 | `gpu-smooth-vbs/L17/d20_sweep` | `d20_sweep.aig` |
| 21 | 332 | `best/plus0_polish` | `plus0_polish.aig` |
| 22 | 330 | `best/d22_polish` | `d22_polish.aig` |
| 23 | 327 | `small/d23_polish` | `d23_polish.aig` |
| 24 | 324 | `gpu-smooth-plus/L24/plus0_polish` | `plus0_polish.aig` |
| 26 | 319 | `gpu-smooth-plus/L24/plus2_polish` | `plus2_polish.aig` |
| 28 | 317 | `small/d28_polish` | `d28_polish.aig` |
| 29 | 315 | `gpu-smooth-plus/L19/plus10_polish` | `plus10_polish.aig` |
| 30 | 312 | `gpu-smooth-plus/L28/plus2_sweep` | `plus2_sweep.aig` |
| 31 | 310 | `gpu-smooth-plus/L28/plus5_sweep` | `plus5_sweep.aig` |
| 32 | 306 | `small/plus0_polish` | `plus0_polish.aig` |

### ex272

score 74.82 · VBS depths 22 · covered 21 · front steps 22 · min depth 14 (5960 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 5960 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 5957 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 5954 | `gpu-smooth-vbs/L14/d16_polish` | `d16_polish.aig` |
| 17 | 4687 | `small/dmin_polish` | `dmin_polish.aig` |
| 18 | 595 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 547 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 20 | 532 | `gpu-smooth-vbs/L20/d20_polish` | `d20_polish.aig` |
| 21 | 522 | `gpu-smooth-vbs/L20/d21_polish` | `d21_polish.aig` |
| 22 | 513 | `gpu-smooth-vbs/L18/d22_polish` | `d22_polish.aig` |
| 24 | 503 | `small/d24_polish` | `d24_polish.aig` |
| 25 | 492 | `gpu-smooth-plus/L25/plus0_polish` | `plus0_polish.aig` |
| 27 | 489 | `small/d27_polish` | `d27_polish.aig` |
| 28 | 485 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 30 | 483 | `gpu-smooth-plus/L28/plus2_sweep` | `plus2_sweep.aig` |
| 31 | 481 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 32 | 480 | `gpu-smooth-plus/L31/plus2_sweep` | `plus2_sweep.aig` |
| 33 | 479 | `gpu-smooth-plus/L28/plus5_polish` | `plus5_polish.aig` |
| 35 | 475 | `gpu-smooth-plus/L25/plus10_polish` | `plus10_polish.aig` |
| 36 | 473 | `gpu-smooth-plus/L25/plus20_sweep` | `plus20_sweep.aig` |
| 37 | 472 | `small/d37_polish` | `d37_polish.aig` |
| 39 | 469 | `gpu-smooth-plus/L26/plus20_polish` | `plus20_polish.aig` |
| 40 | 466 | `small/plus0_polish` | `plus0_polish.aig` |

### ex273

score 76.70 · VBS depths 23 · covered 22 · front steps 24 · min depth 16 (23729 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 23729 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 23715 | `gpu-smooth-vbs/L16/d17_polish` | `d17_polish.aig` |
| 20 | 826 | `gpu-smooth-vbs/L20/dmin_sweep` | `dmin_sweep.aig` |
| 21 | 775 | `gpu-mulsq/struct_fold.dadda.hyb4-sklansky.depth+dch_sopb@20/d21_polish` | `d21_polish.aig` |
| 22 | 749 | `gpu-smooth-vbs/L20/d22_polish` | `d22_polish.aig` |
| 23 | 727 | `gpu-smooth-vbs/L22/d23_polish` | `d23_polish.aig` |
| 24 | 714 | `gpu-smooth-vbs/L22/d24_polish` | `d24_polish.aig` |
| 25 | 702 | `gpu-smooth-vbs/L22/d25_sweep` | `d25_sweep.aig` |
| 26 | 699 | `gpu-smooth-vbs/L22/d26_sweep` | `d26_sweep.aig` |
| 27 | 697 | `gpu-smooth-plus/L27/plus0_polish` | `plus0_polish.aig` |
| 29 | 692 | `small/d29_polish` | `d29_polish.aig` |
| 30 | 690 | `gpu-smooth-plus/L25/plus5_polish` | `plus5_polish.aig` |
| 31 | 688 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 32 | 684 | `gpu-smooth-plus/L32/plus0_polish` | `plus0_polish.aig` |
| 34 | 682 | `gpu-smooth-plus/L32/plus2_polish` | `plus2_polish.aig` |
| 36 | 679 | `gpu-smooth-plus/L31/plus5_polish` | `plus5_polish.aig` |
| 37 | 678 | `small/d37_polish` | `d37_polish.aig` |
| 38 | 676 | `gpu-smooth-vbs/L22/d39_polish` | `d39_polish.aig` |
| 39 | 675 | `small/d39_polish` | `d39_polish.aig` |
| 40 | 673 | `small/d46_polish` | `d46_polish.aig` |
| 41 | 671 | `gpu-smooth-plus/L32/plus10_polish` | `plus10_polish.aig` |
| 42 | 668 | `gpu-smooth-plus/L31/plus20_polish` | `plus20_polish.aig` |
| 44 | 666 | `gpu-smooth-plus/L25/plus20_polish` | `plus20_polish.aig` |
| 48 | 658 | `small/plus0_polish` | `plus0_polish.aig` |

### ex274

score 82.97 · VBS depths 29 · covered 28 · front steps 29 · min depth 18 (79118 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 79118 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 79069 | `gpu-smooth-vbs/L18/d19_polish` | `d19_polish.aig` |
| 20 | 79034 | `gpu-smooth-vbs/L18/d20_polish` | `d20_polish.aig` |
| 21 | 1164 | `gpu-mulsq/struct_fold.dadda.arr0.depth+dch_sopb@21/dmin_polish` | `dmin_polish.aig` |
| 22 | 1024 | `gpu-smooth-vbs/L22/dmin_sweep` | `dmin_sweep.aig` |
| 23 | 988 | `gpu-smooth-plus/L51/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 973 | `gpu-smooth-vbs/L24/d24_polish` | `d24_polish.aig` |
| 25 | 962 | `best/plus0_polish` | `plus0_polish.aig` |
| 26 | 955 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 949 | `best/plus2_polish` | `plus2_polish.aig` |
| 28 | 941 | `gpu-smooth-plus/L26/plus2_polish` | `plus2_polish.aig` |
| 30 | 932 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 32 | 930 | `gpu-smooth-plus/L30/plus2_sweep` | `plus2_sweep.aig` |
| 33 | 927 | `small/d33_sweep` | `d33_sweep.aig` |
| 34 | 926 | `small/d34_polish` | `d34_polish.aig` |
| 35 | 922 | `small/d35_sweep` | `d35_sweep.aig` |
| 37 | 919 | `gpu-smooth-plus/L35/plus2_sweep` | `plus2_sweep.aig` |
| 38 | 918 | `small/d38_polish` | `d38_polish.aig` |
| 40 | 915 | `gpu-smooth-plus/L35/plus5_polish` | `plus5_polish.aig` |
| 41 | 913 | `small/d44_polish` | `d44_polish.aig` |
| 42 | 912 | `small/d47_polish` | `d47_polish.aig` |
| 43 | 910 | `gpu-smooth-plus/L30/plus20_polish` | `plus20_polish.aig` |
| 44 | 908 | `gpu-smooth-plus/L35/plus10_sweep` | `plus10_sweep.aig` |
| 45 | 906 | `gpu-smooth-plus/L35/plus20_polish` | `plus20_polish.aig` |
| 49 | 905 | `gpu-smooth-plus/L47/plus2_polish` | `plus2_polish.aig` |
| 51 | 903 | `best/d51_polish` | `d51_polish.aig` |
| 52 | 899 | `gpu-smooth-plus/L47/plus5_sweep` | `plus5_sweep.aig` |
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

score 72.47 · VBS depths 19 · covered 19 · front steps 18 · min depth 10 (236 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 236 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 209 | `gpu-fam-plus/L11/plus0_polish` | `plus0_polish.aig` |
| 12 | 194 | `gpu-fam-vbs6/L14/d12_polish` | `d12_polish.aig` |
| 13 | 191 | `gpu-smooth-vbs/L12/d14_sweep` | `d14_sweep.aig` |
| 14 | 189 | `gpu-smooth-vbs/L12/d23_sweep` | `d23_sweep.aig` |
| 15 | 188 | `gpu-smooth-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 174 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 17 | 167 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 159 | `gpu-fam-vbs6/L17/d18_polish` | `d18_polish.aig` |
| 19 | 148 | `fam/sweep3/s3/dmin_polish` | `ex277_s3-dmin_polish_L19_148.aig` |
| 20 | 141 | `fam/sweep3/s3/d20_polish` | `ex277_s3-d20_polish_L20_141.aig` |
| 22 | 137 | `fam/isqrt-polish:base-d22-a140-deep-s7` | `isqrt-polish-base-d22-a140-deep-s7.aig` |
| 23 | 135 | `fam/sweep3/s3/d23_polish` | `ex277_s3-d23_polish_L23_135.aig` |
| 25 | 127 | `fam/sweep3/g0/d25_polish` | `ex277_g0-d25_polish_L25_127.aig` |
| 26 | 125 | `fam/sweep3/g1/d26_polish` | `ex277_g1-d26_polish_L26_125.aig` |
| 27 | 122 | `fam/sweep3/g0/d27_polish` | `ex277_g0-d27_polish_L27_122.aig` |
| 28 | 121 | `fam/sweep3/g0/d29_sweep` | `ex277_g0-d29_sweep_L28_121.aig` |
| 29 | 118 | `fam/sweep3/g0/d29_polish` | `ex277_g0-d29_polish_L29_118.aig` |

### ex278

score 74.63 · VBS depths 27 · covered 27 · front steps 19 · min depth 11 (645 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 645 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 451 | `gpu-fam-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 433 | `gpu-smooth-vbs/L13/d13_polish` | `d13_polish.aig` |
| 15 | 431 | `gpu-smooth-vbs/L13/d15_polish` | `d15_polish.aig` |
| 17 | 430 | `gpu-smooth-vbs/L13/d38_polish` | `d38_polish.aig` |
| 18 | 322 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 19 | 307 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 20 | 300 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 22 | 268 | `gpu-smooth-plus/L22/plus0_sweep` | `plus0_sweep.aig` |
| 23 | 265 | `fam/isqrt-polish:base-d23-a278-deep-s7` | `isqrt-polish-base-d23-a278-deep-s7.aig` |
| 28 | 259 | `fam/isqrt-polish:base-d18-a367-deep-s3` | `isqrt-polish-base-d18-a367-deep-s3.aig` |
| 31 | 249 | `gpu-smooth-plus/L40/dmin_sweep` | `dmin_sweep.aig` |
| 33 | 235 | `gpu-smooth-plus/L45/dmin_polish` | `dmin_polish.aig` |
| 35 | 222 | `small/d35_polish` | `d35_polish.aig` |
| 38 | 206 | `gpu-smooth-plus/L33/plus5_polish` | `plus5_polish.aig` |
| 41 | 202 | `small/d41_polish` | `d41_polish.aig` |
| 42 | 194 | `gpu-smooth-plus/L42/plus0_sweep` | `plus0_sweep.aig` |
| 43 | 190 | `small/plus0_polish` | `plus0_polish.aig` |
| 45 | 177 | `fam/isqrt-polish:base-d35-a222-deep-s16` | `isqrt-polish-base-d35-a222-deep-s16.aig` |

### ex279

score 78.85 · VBS depths 39 · covered 39 · front steps 28 · min depth 13 (930 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 930 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 895 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 892 | `gpu-smooth-vbs/L15/d15_polish` | `d15_polish.aig` |
| 16 | 889 | `gpu-fam-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 19 | 887 | `gpu-smooth-vbs/L15/d50_polish` | `d50_polish.aig` |
| 20 | 628 | `fam/isqrt-polish:base-d20-a673-dg3c8-s3` | `isqrt-polish-base-d20-a673-dg3c8-s3.aig` |
| 21 | 528 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 499 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 25 | 468 | `gpu-smooth-vbs/L21/d25_polish` | `d25_polish.aig` |
| 26 | 451 | `gpu-smooth-plus/L26/plus0_polish` | `plus0_polish.aig` |
| 28 | 442 | `fam/isqrt-polish:base-d26-a456-deep-s13` | `isqrt-polish-base-d26-a456-deep-s13.aig` |
| 29 | 417 | `gpu-smooth-plus/L30/plus5_sweep` | `plus5_sweep.aig` |
| 30 | 404 | `gpu-smooth-plus/L36/dmin_polish` | `dmin_polish.aig` |
| 32 | 390 | `best/d32_polish` | `d32_polish.aig` |
| 36 | 362 | `gpu-smooth-plus/L36/plus0_polish` | `plus0_polish.aig` |
| 40 | 336 | `fam/isqrt-polish:base-d30-a434-deep-s15` | `isqrt-polish-base-d30-a434-deep-s15.aig` |
| 45 | 294 | `small/d45_polish` | `d45_polish.aig` |
| 47 | 291 | `gpu-smooth-plus/L45/plus2_sweep` | `plus2_sweep.aig` |
| 50 | 281 | `small/d50_polish` | `d50_polish.aig` |
| 53 | 263 | `gpu-smooth-plus/L53/plus0_sweep` | `plus0_sweep.aig` |
| 54 | 262 | `gpu-smooth-plus/L53/plus2_sweep` | `plus2_sweep.aig` |
| 55 | 260 | `gpu-smooth-plus/L53/plus2_polish` | `plus2_polish.aig` |
| 57 | 257 | `gpu-smooth-plus/L53/plus5_sweep` | `plus5_sweep.aig` |
| 58 | 256 | `gpu-smooth-plus/L53/plus5_polish` | `plus5_polish.aig` |
| 60 | 251 | `gpu-smooth-plus/L53/plus10_sweep` | `plus10_sweep.aig` |
| 62 | 250 | `small/d65_sweep` | `d65_sweep.aig` |
| 63 | 243 | `fam/isqrt-polish:base-d50-a281-deep-s23` | `isqrt-polish-base-d50-a281-deep-s23.aig` |
| 65 | 238 | `gpu-smooth-plus/L65/plus0_sweep` | `plus0_sweep.aig` |

### ex280

score 60.20 · VBS depths 10 · covered 8 · front steps 12 · min depth 14 (342 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 342 | `gpu-smooth-vbs/L14/dmin_sweep` | `dmin_sweep.aig` |
| 15 | 330 | `gpu-smooth-vbs/L14/d16_polish` | `d16_polish.aig` |
| 16 | 160 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 154 | `gpu-smooth-vbs/L16/d17_sweep` | `d17_sweep.aig` |
| 18 | 145 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 19 | 139 | `gpu-smooth-plus/L21/dmin_sweep` | `dmin_sweep.aig` |
| 20 | 136 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 128 | `fam/sweep3/g0/d21_polish` | `ex280_g0-d21_polish_L21_128.aig` |
| 22 | 120 | `small/d22_sweep` | `d22_sweep.aig` |
| 23 | 118 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 112 | `structured/pp_sklansky_bk_aoi+abcds` | `ex280_pp_sklansky_bk_aoi+abcds.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 64.75 · VBS depths 12 · covered 10 · front steps 9 · min depth 14 (515 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 515 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 378 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 189 | `gpu-smooth-plus/L17/plus0_sweep` | `plus0_sweep.aig` |
| 18 | 175 | `best/d18_polish` | `d18_polish.aig` |
| 20 | 154 | `gpu-smooth-plus/L24/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 140 | `gpu-smooth-plus/L26/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 129 | `fam/sweep3/s2/d24_polish` | `ex281_s2-d24_polish_L24_129.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 65.50 · VBS depths 12 · covered 10 · front steps 13 · min depth 14 (469 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 469 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 447 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 213 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 193 | `gpu-smooth-vbs/L17/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 191 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 19 | 188 | `gpu-smooth-vbs/L17/d20_sweep` | `d20_sweep.aig` |
| 20 | 186 | `gpu-smooth-vbs/L17/d20_polish` | `d20_polish.aig` |
| 21 | 184 | `best/plus5_polish` | `plus5_polish.aig` |
| 22 | 156 | `gpu-smooth-plus/L28/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 143 | `fam/sweep3/s3/d24_polish` | `ex282_s3-d24_polish_L24_143.aig` |
| 26 | 136 | `fam/sweep3/s3/d26_polish` | `ex282_s3-d26_polish_L26_136.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 62.55 · VBS depths 11 · covered 9 · front steps 13 · min depth 15 (532 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 532 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 519 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 17 | 222 | `gpu-smooth-vbs/L18/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 215 | `best/d18_sweep` | `d18_sweep.aig` |
| 20 | 190 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 22 | 182 | `gpu-smooth-plus/L20/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 174 | `best/plus5_sweep` | `plus5_sweep.aig` |
| 25 | 169 | `small/dmin_polish` | `dmin_polish.aig` |
| 26 | 163 | `small/d26_sweep` | `d26_sweep.aig` |
| 27 | 158 | `gpu-smooth-plus/L25/plus2_polish` | `plus2_polish.aig` |
| 28 | 151 | `small/d28_sweep` | `d28_sweep.aig` |
| 30 | 144 | `gpu-smooth-plus/L26/plus5_sweep` | `plus5_sweep.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 66.00 · VBS depths 17 · covered 14 · front steps 13 · min depth 16 (731 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 731 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 696 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 18 | 235 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 19 | 228 | `gpu-smooth-plus/L20/dmin_sweep` | `dmin_sweep.aig` |
| 20 | 213 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 21 | 209 | `gpu-smooth-plus/L24/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 193 | `fam/sweep3/s2/dmin_polish` | `ex284_s2-dmin_polish_L22_193.aig` |
| 24 | 183 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 178 | `fam/sweep3/s2/d25_polish` | `ex284_s2-d25_polish_L25_178.aig` |
| 28 | 170 | `best/d28_sweep` | `d28_sweep.aig` |
| 30 | 164 | `best/d30_polish` | `d30_polish.aig` |
| 32 | 149 | `gpu-smooth-plus/L33/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 146 | `structured/pp_ripple_ripple_aoi+abca` | `ex284_pp_ripple_ripple_aoi+abca.aig` |

### ex285

score 41.50 · VBS depths 4 · covered 2 · front steps 4 · min depth 12 (189 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 189 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 13 | 186 | `small/dmin_polish` | `dmin_polish.aig` |
| 16 | 179 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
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

score 45.75 · VBS depths 4 · covered 2 · front steps 4 · min depth 13 (227 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 227 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 213 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 15 | 199 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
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

score 84.75 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (370 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 370 | `structured/bf_merged_spec2+abcg` | `ex289_bf_merged_spec2+abcg.aig` |
| 12 | 317 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 13 | 301 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 269 | `structured/bf_merged_spec1+abcds` | `ex289_bf_merged_spec1+abcds.aig` |

### ex290

score 428.75 · VBS depths 4 · covered 3 · front steps 3 · min depth 13 (505 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 505 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 502 | `gpu-smooth-vbs/L14/d17_sweep` | `d17_sweep.aig` |
| 15 | 500 | `small/plus0_polish` | `plus0_polish.aig` |

### ex291

score 812.38 · VBS depths 8 · covered 8 · front steps 4 · min depth 13 (598 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 598 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 564 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 563 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 559 | `gpu-smooth-plus/L20/plus0_sweep` | `plus0_sweep.aig` |

### ex292

score 955.50 · VBS depths 6 · covered 6 · front steps 3 · min depth 13 (645 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 645 | `small/dmin_polish` | `dmin_polish.aig` |
| 14 | 602 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 599 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex293

score 1031.50 · VBS depths 2 · covered 2 · front steps 3 · min depth 13 (702 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 702 | `best/plus0_polish` | `plus0_polish.aig` |
| 14 | 648 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 16 | 647 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |

### ex294

score 1240.55 · VBS depths 11 · covered 11 · front steps 3 · min depth 13 (745 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 745 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 692 | `structured/rot_barrel_barrel_barrel+abcds` | `ex294_rot_barrel_barrel_barrel+abcds.aig` |
| 15 | 690 | `structured/rot_barrel_barrel_barrel+abcds+abcds300` | `ex294_rot_barrel_barrel_barrel+abcds+abcds300.aig` |

### ex295

score 67.80 · VBS depths 49 · covered 48 · front steps 25 · min depth 14 (11060 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11060 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 8633 | `d15a9039/dmin_polish` | `dmin_polish.aig` |
| 16 | 8291 | `gpu-smooth-vbs/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 8256 | `gpu-smooth-vbs/L23/d17_polish` | `d17_polish.aig` |
| 18 | 8255 | `gpu-smooth-vbs/L23/d45_sweep` | `d45_sweep.aig` |
| 19 | 8254 | `gpu-smooth-vbs/L23/d102_sweep` | `d102_sweep.aig` |
| 21 | 8218 | `gpu-smooth-vbs/L23/d161_polish` | `d161_polish.aig` |
| 22 | 8215 | `gpu-smooth-vbs/L23/d102_polish` | `d102_polish.aig` |
| 60 | 4584 | `structured/ca_first3c+stage7+sopb+abcg` | `ex295_ca_first3c+stage7+sopb+abcg.aig` |
| 62 | 4233 | `gpu-smooth-plus/L62/plus0_polish` | `plus0_polish.aig` |
| 63 | 2179 | `structured/ca_first2c+stage7+sopb+abcg` | `ex295_ca_first2c+stage7+sopb+abcg.aig` |
| 65 | 1657 | `gpu-smooth-plus/L65/plus0_polish` | `plus0_polish.aig` |
| 66 | 1478 | `gpu-smooth-plus/L66/dmin_polish` | `dmin_polish.aig` |
| 67 | 1433 | `best/dmin_polish` | `dmin_polish.aig` |
| 68 | 1400 | `gpu-smooth-plus/L72/dmin_polish` | `dmin_polish.aig` |
| 69 | 1383 | `best/plus2_polish` | `plus2_polish.aig` |
| 70 | 1355 | `gpu-smooth-plus/L78/dmin_polish` | `dmin_polish.aig` |
| 72 | 1277 | `gpu-smooth-plus/L72/plus0_polish` | `plus0_polish.aig` |
| 73 | 1271 | `gpu-smooth-plus/L68/plus5_polish` | `plus5_polish.aig` |
| 74 | 1256 | `gpu-smooth-plus/L72/plus2_polish` | `plus2_polish.aig` |
| 77 | 1222 | `best/plus10_polish` | `plus10_polish.aig` |
| 78 | 1213 | `gpu-smooth-plus/L78/plus0_polish` | `plus0_polish.aig` |
| 80 | 1208 | `gpu-smooth-plus/L78/plus2_polish` | `plus2_polish.aig` |
| 81 | 1159 | `fam/sweep2/ex295_ca_stage3areagabcdsabcds300_T45-sweep2L81` | `ex295_ex295_ca_stage3areagabcdsabcds300_T45-sweep2L81.aig` |
| 84 | 1158 | `structured/ca_stage3+areag+abcds` | `ex295_ca_stage3+areag+abcds.aig` |

### ex296

score 67.00 · VBS depths 7 · covered 7 · front steps 15 · min depth 14 (11939 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11939 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 11934 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 9118 | `fam/sweep3/s2/dmin_polish` | `ex296_s2-dmin_polish_L16_9118.aig` |
| 18 | 9104 | `fam/sweep3/s0/d21_sweep` | `ex296_s0-d21_sweep_L18_9104.aig` |
| 20 | 9097 | `fam/sweep3/s2/d27_polish` | `ex296_s2-d27_polish_L20_9097.aig` |
| 21 | 9080 | `fam/sweep3/s0/d27_polish` | `ex296_s0-d27_polish_L21_9080.aig` |
| 60 | 2709 | `gpu-smooth-plus/L60/plus0_polish` | `plus0_polish.aig` |
| 62 | 2662 | `gpu-smooth-plus/L60/plus2_polish` | `plus2_polish.aig` |
| 63 | 1213 | `gpu-smooth-plus/L64/dmin_polish` | `dmin_polish.aig` |
| 64 | 1175 | `gpu-smooth-plus/L64/plus0_polish` | `plus0_polish.aig` |
| 65 | 1172 | `gpu-smooth-plus/L73/dmin_polish` | `dmin_polish.aig` |
| 66 | 1119 | `gpu-smooth-plus/L64/plus2_polish` | `plus2_polish.aig` |
| 69 | 1092 | `gpu-smooth-plus/L64/plus5_polish` | `plus5_polish.aig` |
| 73 | 1061 | `gpu-smooth-plus/L73/plus0_polish` | `plus0_polish.aig` |
| 80 | 1057 | `gpu-smooth-plus/L80/plus0_polish` | `plus0_polish.aig` |

### ex297

score 109.12 · VBS depths 34 · covered 33 · front steps 24 · min depth 16 (41938 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41938 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 41935 | `gpu-smooth-vbs/L16/d17_polish` | `d17_polish.aig` |
| 18 | 41926 | `gpu-smooth-vbs/L16/d18_polish` | `d18_polish.aig` |
| 19 | 32767 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 32437 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 32414 | `gpu-smooth-vbs/L22/d22_polish` | `d22_polish.aig` |
| 25 | 32402 | `gpu-smooth-vbs/L22/d48_polish` | `d48_polish.aig` |
| 26 | 32396 | `gpu-smooth-vbs/L22/d41_polish` | `d41_polish.aig` |
| 73 | 5275 | `structured/ca_first3c+stage7+sopb+abcg` | `ex297_ca_first3c+stage7+sopb+abcg.aig` |
| 74 | 4989 | `gpu-smooth-plus/L74/plus0_polish` | `plus0_polish.aig` |
| 75 | 2821 | `structured/ca_first2c+stage7+sopb+abcag` | `ex297_ca_first2c+stage7+sopb+abcag.aig` |
| 76 | 2504 | `gpu-smooth-plus/L76/dmin_polish` | `dmin_polish.aig` |
| 77 | 2264 | `structured/ca_first1c+stage7+areag+abcg` | `ex297_ca_first1c+stage7+areag+abcg.aig` |
| 78 | 1952 | `gpu-smooth-plus/L78/plus0_polish` | `plus0_polish.aig` |
| 80 | 1895 | `gpu-smooth-plus/L96/dmin_polish` | `dmin_polish.aig` |
| 81 | 1861 | `gpu-smooth-plus/L81/plus0_polish` | `plus0_polish.aig` |
| 83 | 1792 | `gpu-smooth-plus/L81/plus2_polish` | `plus2_polish.aig` |
| 85 | 1766 | `gpu-smooth-plus/L83/plus2_polish` | `plus2_polish.aig` |
| 86 | 1726 | `gpu-smooth-plus/L81/plus5_polish` | `plus5_polish.aig` |
| 88 | 1684 | `gpu-smooth-plus/L78/plus10_polish` | `plus10_polish.aig` |
| 91 | 1662 | `gpu-smooth-plus/L81/plus10_polish` | `plus10_polish.aig` |
| 93 | 1636 | `gpu-smooth-plus/L83/plus10_polish` | `plus10_polish.aig` |
| 94 | 1634 | `gpu-smooth-plus/L81/plus20_sweep` | `plus20_sweep.aig` |
| 98 | 1575 | `structured/ca_stage3+areag+abcds` | `ex297_ca_stage3+areag+abcds.aig` |

### ex298

score 64.38 · VBS depths 16 · covered 16 · front steps 17 · min depth 16 (42056 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 42056 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 41902 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 37310 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 36650 | `fam/sweep3/s0/dmin_polish` | `ex298_s0-dmin_polish_L20_36650.aig` |
| 21 | 36613 | `fam/sweep3/s0/d21_polish` | `ex298_s0-d21_polish_L21_36613.aig` |
| 23 | 36603 | `fam/sweep3/s0/d23_polish` | `ex298_s0-d23_polish_L23_36603.aig` |
| 26 | 36587 | `fam/sweep3/s0/d26_polish` | `ex298_s0-d26_polish_L26_36587.aig` |
| 27 | 36566 | `fam/sweep3/s0/d34_polish` | `ex298_s0-d34_polish_L27_36566.aig` |
| 70 | 3820 | `structured/ca_first3c+stage6+sopb+abcg` | `ex298_ca_first3c+stage6+sopb+abcg.aig` |
| 71 | 3467 | `gpu-smooth-plus/L71/dmin_polish` | `dmin_polish.aig` |
| 72 | 2209 | `gpu-smooth-plus/L72/dmin_polish` | `dmin_polish.aig` |
| 73 | 1708 | `best/dmin_polish` | `dmin_polish.aig` |
| 74 | 1668 | `gpu-smooth-plus/L84/dmin_polish` | `dmin_polish.aig` |
| 75 | 1615 | `gpu-smooth-plus/L87/dmin_polish` | `dmin_polish.aig` |
| 84 | 1470 | `gpu-smooth-plus/L84/plus0_polish` | `plus0_polish.aig` |
| 86 | 1469 | `gpu-smooth-plus/L87/plus2_sweep` | `plus2_sweep.aig` |
| 87 | 1466 | `gpu-smooth-plus/L87/plus0_polish` | `plus0_polish.aig` |

### ex299

score 220.33 · VBS depths 46 · covered 45 · front steps 27 · min depth 18 (161354 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 161354 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 161346 | `gpu-smooth-vbs/L18/d19_polish` | `d19_polish.aig` |
| 21 | 117364 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 112954 | `d23a114431/dmin_polish` | `dmin_polish.aig` |
| 23 | 112162 | `gpu-smooth-vbs/L24/dmin_polish` | `dmin_polish.aig` |
| 28 | 112100 | `gpu-smooth-vbs/L24/d45_polish` | `d45_polish.aig` |
| 29 | 112096 | `gpu-smooth-vbs/L24/d110_polish` | `d110_polish.aig` |
| 30 | 112026 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 84 | 3481 | `gpu-smooth-plus/L85/dmin_polish` | `dmin_polish.aig` |
| 85 | 3435 | `gpu-smooth-plus/L85/plus0_polish` | `plus0_polish.aig` |
| 87 | 2887 | `gpu-smooth-plus/L87/plus0_polish` | `plus0_polish.aig` |
| 88 | 2736 | `best/plus0_polish` | `plus0_polish.aig` |
| 89 | 2693 | `gpu-smooth-plus/L91/dmin_polish` | `dmin_polish.aig` |
| 90 | 2650 | `best/plus2_polish` | `plus2_polish.aig` |
| 91 | 2542 | `gpu-smooth-plus/L95/dmin_polish` | `dmin_polish.aig` |
| 92 | 2482 | `gpu-smooth-plus/L108/dmin_polish` | `dmin_polish.aig` |
| 95 | 2400 | `gpu-smooth-plus/L95/plus0_polish` | `plus0_polish.aig` |
| 96 | 2377 | `gpu-smooth-plus/L91/plus5_polish` | `plus5_polish.aig` |
| 97 | 2358 | `gpu-smooth-plus/L95/plus2_polish` | `plus2_polish.aig` |
| 98 | 2322 | `best/plus10_polish` | `plus10_polish.aig` |
| 100 | 2284 | `gpu-smooth-plus/L95/plus5_polish` | `plus5_polish.aig` |
| 101 | 2273 | `gpu-smooth-plus/L91/plus10_polish` | `plus10_polish.aig` |
| 103 | 2203 | `fam/sweep2/ex299_ca_stage1areagabcdsabcds300_T45-sweep2L103` | `ex299_ex299_ca_stage1areagabcdsabcds300_T45-sweep2L103.aig` |
| 105 | 2196 | `gpu-smooth-plus/L95/plus10_polish` | `plus10_polish.aig` |
| 108 | 2141 | `gpu-smooth-plus/L108/plus0_polish` | `plus0_polish.aig` |
| 110 | 2060 | `fam/sweep2/ex299_ca_stage1areagabcdsabcds300_T45-sweep2L110` | `ex299_ex299_ca_stage1areagabcdsabcds300_T45-sweep2L110.aig` |
| 112 | 2056 | `structured/ca_stage1+areag+abcds` | `ex299_ca_stage1+areag+abcds.aig` |
