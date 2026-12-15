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
| `gpu-smooth-plus` | 307 |
| `gpu-smooth-vbs` | 252 |
| `sweep4` | 209 |
| `gpu3` | 194 |
| `gpu2` | 163 |
| `sweep3` | 90 |
| `best` | 50 |
| `small` | 43 |
| `fpclose` | 35 |
| `struct2` | 31 |
| `gpu-fp2` | 28 |
| `structured` | 18 |
| `gpu-mulsq` | 15 |
| `struct3` | 15 |
| `gpu-fam-plus` | 11 |
| `isqrt-polish` | 7 |
| `intarith` | 4 |
| `udiv_search` | 3 |
| `fpexp` | 2 |
| `fptrigira3` | 2 |
| `fpunary` | 2 |
| `udiv-gpu` | 2 |
| `d15a9039` | 1 |
| `d23a114431` | 1 |
| `fp8bin` | 1 |
| `fptrigira2` | 1 |
| `gpu-fam-vbs6` | 1 |
| `sweep2` | 1 |

## 逐題前緣

### ex200

score 42.33 · VBS depths 54 · covered 53 · front steps 20 · min depth 14 (6120 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 6120 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 6061 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 4605 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 4438 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 18 | 4405 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 22 | 4372 | `gpu-smooth-plus/L23/plus0_polish` | `plus0_polish.aig` |
| 51 | 2465 | `fam/gpu-fp2/L64/dmin_polish` | `dmin_polish.aig` |
| 52 | 2452 | `fam/gpu-fp2/L64/d52_polish` | `d52_polish.aig` |
| 53 | 2434 | `fam/gpu-fp2/L64/d53_polish` | `d53_polish.aig` |
| 54 | 2428 | `fam/gpu-fp2/L64/d54_polish` | `d54_polish.aig` |
| 55 | 2403 | `fam/gpu-fp2/L64/d55_polish` | `d55_polish.aig` |
| 56 | 2328 | `fam/gpu-fp2/L64/d56_polish` | `d56_polish.aig` |
| 58 | 2235 | `fam/gpu-fp2/L64/d58_polish` | `d58_polish.aig` |
| 59 | 2224 | `fam/gpu-fp2/L64/d59_polish` | `d59_polish.aig` |
| 60 | 2151 | `fam/gpu-fp2/L64/d60_polish` | `d60_polish.aig` |
| 61 | 2146 | `fam/gpu-fp2/L64/d61_polish` | `d61_polish.aig` |
| 62 | 2132 | `fam/gpu-fp2/L64/d62_polish` | `d62_polish.aig` |
| 63 | 2128 | `fam/gpu-fp2/L64/d63_polish` | `d63_polish.aig` |
| 64 | 2085 | `fam/gpu-fp2/L64/d64_polish` | `d64_polish.aig` |
| 67 | 2078 | `fam/gpu-fp2/L64/d67_polish` | `d67_polish.aig` |

### ex201

score 72.91 · VBS depths 32 · covered 31 · front steps 30 · min depth 13 (2572 AND)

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
| 24 | 790 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 25 | 756 | `fam/gpu3/gpu3/L1/d25_polish` | `d25_polish.aig` |
| 26 | 736 | `fam/gpu3/gpu3/L2/d26_polish` | `d26_polish.aig` |
| 27 | 726 | `fam/gpu3/gpu3/L3/d27_polish` | `d27_polish.aig` |
| 28 | 711 | `fam/gpu3/gpu3/L1/d28_polish` | `d28_polish.aig` |
| 29 | 704 | `fam/gpu3/gpu3/L1/d29_polish` | `d29_polish.aig` |
| 30 | 697 | `fam/gpu3/gpu3/L1/d30_polish` | `d30_polish.aig` |
| 31 | 695 | `fam/gpu3/gpu3/L1/d31_polish` | `d31_polish.aig` |
| 33 | 690 | `fam/gpu3/gpu3/L3/d33_polish` | `d33_polish.aig` |
| 34 | 687 | `fam/gpu3/gpu3/L4/d34_polish` | `d34_polish.aig` |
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

score 36.05 · VBS depths 40 · covered 38 · front steps 21 · min depth 15 (6077 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 6077 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 4470 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 4229 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 18 | 4210 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 21 | 4177 | `gpu-smooth-plus/L21/plus0_polish` | `plus0_polish.aig` |
| 23 | 4166 | `gpu-smooth-plus/L25/plus20_polish` | `plus20_polish.aig` |
| 24 | 4164 | `gpu-smooth-plus/L25/plus5_polish` | `plus5_polish.aig` |
| 51 | 2665 | `fam/gpu-fp2/L68/dmin_polish` | `dmin_polish.aig` |
| 55 | 2496 | `fam/gpu-fp2/L68/d55_polish` | `d55_polish.aig` |
| 56 | 2456 | `fam/gpu-fp2/L68/d56_polish` | `d56_polish.aig` |
| 57 | 2435 | `fam/gpu-fp2/L68/d57_polish` | `d57_polish.aig` |
| 58 | 2413 | `fam/gpu-fp2/L68/d58_polish` | `d58_polish.aig` |
| 59 | 2380 | `fam/gpu-fp2/L68/d59_polish` | `d59_polish.aig` |
| 60 | 2361 | `fam/gpu-fp2/L68/d60_polish` | `d60_polish.aig` |
| 64 | 2337 | `fam/gpu-fp2/L68/d64_polish` | `d64_polish.aig` |
| 65 | 2333 | `fam/gpu-fp2/L68/d65_polish` | `d65_polish.aig` |
| 67 | 2332 | `fam/gpu-fp2/L68/d67_polish` | `d67_polish.aig` |
| 68 | 2317 | `fam/gpu-fp2/L68/plus0_polish` | `plus0_polish.aig` |
| 69 | 2305 | `fam/gpu-fp2/L68/d69_polish` | `d69_polish.aig` |
| 71 | 2304 | `fam/gpu-fp2/L68/d71_polish` | `d71_polish.aig` |
| 73 | 2286 | `fam/gpu-fp2/L68/plus5_polish` | `plus5_polish.aig` |

### ex203

score 54.65 · VBS depths 50 · covered 56 · front steps 47 · min depth 16 (10661 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 10661 | `fam/struct3/sop-k9-remap` | `ex203_sop-k9-remap.aig` |
| 19 | 4214 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 20 | 4062 | `gpu-smooth-vbs/L25/dmin_polish` | `dmin_polish.aig` |
| 21 | 4016 | `gpu-smooth-vbs/L25/d21_polish` | `d21_polish.aig` |
| 30 | 4014 | `gpu-smooth-vbs/L25/d43_polish` | `d43_polish.aig` |
| 32 | 3195 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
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
| 56 | 2159 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 57 | 2114 | `fam/gpu2/gpu2/L1/d57_polish` | `d57_polish.aig` |
| 59 | 2102 | `fam/gpu2/gpu2/L2/d59_polish` | `d59_polish.aig` |
| 61 | 1987 | `fam/gpu2/gpu2/L3/dmin_polish` | `dmin_polish.aig` |
| 62 | 1904 | `fam/gpu2/gpu2/L4/dmin_polish` | `dmin_polish.aig` |
| 66 | 1877 | `fam/gpu2/gpu2/L4/d66_polish` | `d66_polish.aig` |
| 67 | 1863 | `fam/gpu2/gpu2/L4/d67_polish` | `d67_polish.aig` |
| 68 | 1853 | `fam/gpu2/gpu2/L3/d68_polish` | `d68_polish.aig` |
| 69 | 1839 | `fam/gpu2/gpu2/L3/d69_polish` | `d69_polish.aig` |
| 70 | 1826 | `fam/gpu2/gpu2/L5/d70_polish` | `d70_polish.aig` |
| 72 | 1823 | `fam/gpu2/gpu2/L3/d73_polish` | `d73_polish.aig` |
| 73 | 1806 | `fam/gpu2/gpu2/L5/d73_polish` | `d73_polish.aig` |
| 82 | 1790 | `fam/gpu2/gpu2/L5/d82_polish` | `d82_polish.aig` |
| 84 | 1786 | `fam/gpu2/gpu2/L5/d84_polish` | `d84_polish.aig` |
| 87 | 1783 | `fam/gpu2/gpu2/L4/d87_polish` | `d87_polish.aig` |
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

score 72.00 · VBS depths 29 · covered 28 · front steps 26 · min depth 14 (4304 AND)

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
| 29 | 656 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 31 | 639 | `fam/gpu3/gpu3/L2/d31_polish` | `d31_polish.aig` |
| 33 | 632 | `fam/gpu3/gpu3/L4/d33_polish` | `d33_polish.aig` |
| 35 | 630 | `fam/gpu3/gpu3/L4/d35_polish` | `d35_polish.aig` |
| 37 | 624 | `fam/gpu3/gpu3/L3/d37_polish` | `d37_polish.aig` |
| 38 | 619 | `fam/gpu3/gpu3/L3/d38_polish` | `d38_polish.aig` |
| 39 | 618 | `fam/gpu3/gpu3/L3/d39_polish` | `d39_polish.aig` |
| 40 | 616 | `fam/gpu3/gpu3/L3/d40_polish` | `d40_polish.aig` |
| 46 | 605 | `fam/sweep3/g1/d47_polish` | `ex204_g1-d47_polish_L46_605.aig` |
| 47 | 591 | `fam/sweep3/g0/d47_polish` | `ex204_g0-d47_polish_L47_591.aig` |
| 48 | 585 | `fam/sweep3/ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL48` | `ex204_ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL48.aig` |
| 58 | 567 | `fam/sweep3/ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL59` | `ex204_ex204_ex204_ex204_ex204_log_fx-prefix-arith-g0-sopsyndch_deepsyn_ifd_dchL60_T60-sweepL59_T120-sweepL48_T120-sweepL60_T120-sweepL59.aig` |
| 59 | 563 | `fam/sweep3/g0/d60_sweep` | `ex204_g0-d60_sweep_L59_563.aig` |
| 60 | 562 | `fam/sweep3/g0/d60_polish` | `ex204_g0-d60_polish_L60_562.aig` |

### ex205

score 50.26 · VBS depths 46 · covered 45 · front steps 36 · min depth 16 (11166 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 11166 | `fam/struct3/sop-k9-remap` | `ex205_sop-k9-remap.aig` |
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
| 46 | 2079 | `fam/gpu2/gpu2/L2/dmin_polish` | `dmin_polish.aig` |
| 47 | 2065 | `fam/gpu2/gpu2/L2/d47_polish` | `d47_polish.aig` |
| 48 | 2024 | `fam/gpu2/gpu2/L2/d48_polish` | `d48_polish.aig` |
| 49 | 1994 | `fam/gpu2/gpu2/L2/d49_polish` | `d49_polish.aig` |
| 51 | 1964 | `fam/gpu2/gpu2/L2/d51_polish` | `d51_polish.aig` |
| 52 | 1921 | `fam/gpu2/gpu2/L2/d52_polish` | `d52_polish.aig` |
| 55 | 1864 | `fam/gpu2/gpu2/L4/dmin_polish` | `dmin_polish.aig` |
| 59 | 1803 | `fam/gpu2/gpu2/L4/d59_polish` | `d59_polish.aig` |
| 60 | 1800 | `fam/gpu2/gpu2/L4/d60_polish` | `d60_polish.aig` |
| 61 | 1774 | `fam/gpu2/gpu2/L4/d61_polish` | `d61_polish.aig` |
| 65 | 1769 | `fam/gpu2/gpu2/L5/d65_polish` | `d65_polish.aig` |
| 67 | 1755 | `fam/gpu2/gpu2/L3/d67_polish` | `d67_polish.aig` |
| 68 | 1745 | `fam/gpu2/gpu2/L3/d68_polish` | `d68_polish.aig` |
| 70 | 1744 | `fam/gpu2/gpu2/L3/d70_polish` | `d70_polish.aig` |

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

score 51.12 · VBS depths 8 · covered 7 · front steps 4 · min depth 13 (3231 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3231 | `gpu-smooth-vbs/L18/d17_sweep` | `d17_sweep.aig` |
| 14 | 3041 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 23 | 2647 | `fam/gpu2/gpu2/L2/dmin_polish` | `dmin_polish.aig` |
| 26 | 2629 | `fam/gpu2/gpu2/L2/d26_polish` | `d26_polish.aig` |

### ex209

score 75.43 · VBS depths 23 · covered 22 · front steps 13 · min depth 12 (938 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 938 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 13 | 699 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 14 | 688 | `fam/gpu2/gpu2/L2/dmin_polish` | `dmin_polish.aig` |
| 15 | 683 | `fam/gpu2/gpu2/L1/d15_polish` | `d15_polish.aig` |
| 16 | 682 | `fam/gpu2/gpu2/L1/d16_polish` | `d16_polish.aig` |
| 17 | 538 | `fam/gpu2/gpu2/L3/dmin_polish` | `dmin_polish.aig` |
| 19 | 511 | `fam/gpu2/gpu2/L4/d19_polish` | `d19_polish.aig` |
| 20 | 504 | `fam/gpu2/gpu2/L3/d20_polish` | `d20_polish.aig` |
| 21 | 501 | `fam/gpu2/gpu2/L3/d21_polish` | `d21_polish.aig` |
| 22 | 498 | `fam/gpu2/gpu2/L5/d22_polish` | `d22_polish.aig` |
| 23 | 496 | `fam/gpu2/gpu2/L5/d23_polish` | `d23_polish.aig` |
| 25 | 495 | `fam/gpu2/gpu2/L5/d26_polish` | `d26_polish.aig` |
| 27 | 492 | `fam/gpu2/gpu2/L5/d42_polish` | `d42_polish.aig` |

### ex210

score 61.33 · VBS depths 6 · covered 5 · front steps 6 · min depth 14 (3435 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3435 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2697 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 2440 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 17 | 2430 | `fam/gpu3/gpu3/L2/d17_polish` | `d17_polish.aig` |
| 18 | 2424 | `fam/gpu3/gpu3/L2/d20_sweep` | `d20_sweep.aig` |
| 20 | 2420 | `fam/gpu3/gpu3/L2/d20_polish` | `d20_polish.aig` |

### ex211

score 74.50 · VBS depths 12 · covered 11 · front steps 12 · min depth 9 (275 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 275 | `fam/sweep4/dmin_polish-sweep4L9` | `ex211_dmin_polish-sweep4L9.aig` |
| 10 | 273 | `gpu-smooth-vbs/L12/d10_polish` | `d10_polish.aig` |
| 11 | 261 | `fam/sweep4/ex211_ex211_pow_bip25m-sop-parsg_c76383_T60-sweep4L11-sweep4L11` | `ex211_ex211_ex211_pow_bip25m-sop-parsg_c76383_T60-sweep4L11-sweep4L11.aig` |
| 12 | 241 | `fam/sweep4/ex211_ex211_pow_bip25m-sop-sersg_875ef1_T60-sweep4L12_f4a934_T60-sweep4L12` | `ex211_ex211_ex211_pow_bip25m-sop-sersg_875ef1_T60-sweep4L12_f4a934_T60-sweep4L12.aig` |
| 13 | 209 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 14 | 207 | `gpu-smooth-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 202 | `gpu-smooth-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 197 | `fam/sweep4/ex211_ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L24_7be6f4_T30-sweep4L16` | `ex211_ex211_ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L24_7be6f4_T30-sweep4L16.aig` |
| 17 | 196 | `gpu-smooth-plus/L15/plus2_polish` | `plus2_polish.aig` |
| 18 | 195 | `gpu-smooth-plus/L16/plus2_polish` | `plus2_polish.aig` |
| 19 | 192 | `fam/sweep4/ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L19` | `ex211_ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L19.aig` |
| 21 | 189 | `fam/sweep4/ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L24` | `ex211_ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L24.aig` |

### ex212

score 70.38 · VBS depths 16 · covered 15 · front steps 13 · min depth 9 (336 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 336 | `gpu-smooth-vbs/L9/d11_sweep` | `d11_sweep.aig` |
| 10 | 302 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 296 | `gpu-smooth-vbs/L10/d13_sweep` | `d13_sweep.aig` |
| 12 | 290 | `gpu-smooth-plus/L12/plus5_sweep` | `plus5_sweep.aig` |
| 14 | 289 | `gpu-smooth-plus/L14/plus20_polish` | `plus20_polish.aig` |
| 15 | 218 | `fam/gpu3/gpu3/L4/d15_polish` | `d15_polish.aig` |
| 16 | 214 | `fam/gpu3/gpu3/L4/d16_polish` | `d16_polish.aig` |
| 17 | 212 | `fam/gpu3/gpu3/L4/d17_polish` | `d17_polish.aig` |
| 19 | 195 | `fam/gpu3/gpu3/L4/d19_polish` | `d19_polish.aig` |
| 20 | 193 | `fam/gpu3/gpu3/L4/d20_sweep` | `d20_sweep.aig` |
| 26 | 192 | `fam/sweep3/g0/d32_sweep` | `ex212_g0-d32_sweep_L26_192.aig` |
| 27 | 181 | `fam/sweep3/ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL32` | `ex212_ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL32.aig` |
| 28 | 180 | `fam/sweep3/g0/d32_polish` | `ex212_g0-d32_polish_L28_180.aig` |

### ex213

score 67.64 · VBS depths 14 · covered 13 · front steps 11 · min depth 10 (338 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 338 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 11 | 332 | `gpu-smooth-vbs/L10/d17_sweep` | `d17_sweep.aig` |
| 12 | 331 | `gpu-smooth-vbs/L10/d12_polish` | `d12_polish.aig` |
| 13 | 241 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 237 | `fam/sweep3/s3/dmin_polish` | `ex213_s3-dmin_polish_L14_237.aig` |
| 15 | 236 | `fam/gpu3/gpu3/L0/d15_sweep` | `d15_sweep.aig` |
| 16 | 213 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 17 | 207 | `fam/gpu3/gpu3/L5/d17_polish` | `d17_polish.aig` |
| 18 | 203 | `fam/gpu3/gpu3/L3/d18_sweep` | `d18_sweep.aig` |
| 21 | 196 | `fam/sweep3/g0/d21_polish` | `ex213_g0-d21_polish_L21_196.aig` |
| 23 | 192 | `fam/gpu3/gpu3/L4/d23_sweep` | `d23_sweep.aig` |

### ex214

score 71.67 · VBS depths 15 · covered 14 · front steps 13 · min depth 9 (339 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 339 | `gpu-smooth-vbs/L9/dmin_sweep` | `dmin_sweep.aig` |
| 10 | 313 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 312 | `gpu-smooth-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 276 | `fam/sweep3/s1/dmin_polish` | `ex214_s1-dmin_polish_L13_276.aig` |
| 14 | 269 | `fam/gpu3/gpu3/L0/d14_polish` | `d14_polish.aig` |
| 15 | 261 | `fam/sweep3/g0/dmin_polish` | `ex214_g0-dmin_polish_L15_261.aig` |
| 16 | 252 | `fam/gpu3/gpu3/L3/d16_sweep` | `d16_sweep.aig` |
| 20 | 239 | `fam/sweep3/g0/d26_sweep` | `ex214_g0-d26_sweep_L20_239.aig` |
| 21 | 235 | `fam/sweep3/g1/d26_sweep` | `ex214_g1-d26_sweep_L21_235.aig` |
| 22 | 234 | `fam/sweep3/g1/d26_polish` | `ex214_g1-d26_polish_L22_234.aig` |
| 23 | 231 | `fam/sweep3/ex214_ex214_ex214_ex214_s1-d31_polish_L17_261_T120-sweepL30_T120-sweepL20_T120-sweepL26_T120-sweepL26` | `ex214_ex214_ex214_ex214_ex214_s1-d31_polish_L17_261_T120-sweepL30_T120-sweepL20_T120-sweepL26_T120-sweepL26.aig` |
| 24 | 230 | `fam/sweep3/g0/d30_sweep` | `ex214_g0-d30_sweep_L24_230.aig` |
| 25 | 229 | `fam/sweep3/g0/d30_polish` | `ex214_g0-d30_polish_L25_229.aig` |

### ex215

score 85.59 · VBS depths 22 · covered 22 · front steps 11 · min depth 9 (452 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 452 | `gpu-smooth-vbs/L9/dmin_polish` | `dmin_polish.aig` |
| 10 | 388 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 11 | 376 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 13 | 374 | `gpu-smooth-plus/L14/plus20_sweep` | `plus20_sweep.aig` |
| 14 | 263 | `fam/sweep4/ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17-sweep4L14-sweep4L14-sweep4L14` | `ex215_ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17-sweep4L14-sweep4L14-sweep4L14.aig` |
| 17 | 237 | `fam/sweep4/ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L17` | `ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L17.aig` |
| 18 | 233 | `fam/sweep4/ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L18` | `ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L18.aig` |
| 19 | 232 | `fam/sweep4/ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L19` | `ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L19.aig` |
| 20 | 231 | `fam/sweep4/ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L20` | `ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L20.aig` |
| 22 | 229 | `fam/sweep4/ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L22` | `ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L22.aig` |
| 25 | 225 | `fam/sweep4/ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L25` | `ex215_ex215_ex215_ex215_plus0_polishdch_deepsyn_ifd_dchL65_2e07af_T60-sweep4L17_bdf2f5_39caf4_T90-sweep4L25.aig` |

### ex216

score 63.33 · VBS depths 12 · covered 11 · front steps 12 · min depth 9 (428 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 428 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 10 | 423 | `gpu-smooth-plus/L12/dmin_polish` | `dmin_polish.aig` |
| 11 | 420 | `gpu-smooth-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 371 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 14 | 358 | `fam/gpu3/gpu3/L0/d14_polish` | `d14_polish.aig` |
| 15 | 344 | `fam/sweep3/g1/dmin_polish` | `ex216_g1-dmin_polish_L15_344.aig` |
| 16 | 335 | `fam/sweep3/g0/dmin_polish` | `ex216_g0-dmin_polish_L16_335.aig` |
| 17 | 331 | `fam/gpu3/gpu3/L5/d17_sweep` | `d17_sweep.aig` |
| 20 | 327 | `fam/sweep3/g0/d24_polish` | `ex216_g0-d24_polish_L20_327.aig` |
| 21 | 326 | `fam/gpu3/gpu3/L4/d21_sweep` | `d21_sweep.aig` |
| 25 | 325 | `fam/sweep3/g1/d27_polish` | `ex216_g1-d27_polish_L25_325.aig` |
| 26 | 324 | `fam/sweep3/ex216_plus0_polish_T60-sweepL24_T120-sweepL27` | `ex216_ex216_plus0_polish_T60-sweepL24_T120-sweepL27.aig` |

### ex217

score 73.09 · VBS depths 22 · covered 20 · front steps 7 · min depth 13 (651 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 651 | `fam/struct3/pow-syn9-iter48` | `ex217_pow-syn9-iter48.aig` |
| 17 | 451 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 18 | 440 | `fam/gpu3/gpu3/L0/d18_polish` | `d18_polish.aig` |
| 22 | 414 | `fam/gpu3/gpu3/L0/d22_sweep` | `d22_sweep.aig` |
| 23 | 354 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 25 | 319 | `fam/sweep3/g0/dmin_polish` | `ex217_g0-dmin_polish_L25_319.aig` |
| 36 | 289 | `fam/gpu3/gpu3/L2/d38_sweep` | `d38_sweep.aig` |

### ex218

score 70.28 · VBS depths 18 · covered 17 · front steps 9 · min depth 9 (451 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 451 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 10 | 431 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 11 | 430 | `gpu-smooth-vbs/L11/d11_polish` | `d11_polish.aig` |
| 13 | 420 | `gpu-smooth-plus/L14/plus5_sweep` | `plus5_sweep.aig` |
| 14 | 349 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 15 | 332 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 16 | 326 | `fam/gpu3/gpu3/L3/d16_polish` | `d16_polish.aig` |
| 18 | 325 | `fam/gpu3/gpu3/L0/d18_polish` | `d18_polish.aig` |
| 20 | 321 | `fam/gpu3/gpu3/L3/d20_polish` | `d20_polish.aig` |

### ex219

score 65.05 · VBS depths 22 · covered 20 · front steps 11 · min depth 13 (694 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 694 | `fam/struct3/pow-syn9-iter46` | `ex219_pow-syn9-iter46.aig` |
| 14 | 635 | `fam/struct3/pow-syn9-iter55` | `ex219_pow-syn9-iter55.aig` |
| 17 | 460 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 18 | 447 | `fam/gpu3/gpu3/L1/dmin_sweep` | `dmin_sweep.aig` |
| 20 | 432 | `fam/gpu3/gpu3/L2/d20_polish` | `d20_polish.aig` |
| 21 | 429 | `fam/gpu3/gpu3/L1/d22_sweep` | `d22_sweep.aig` |
| 22 | 422 | `fam/gpu3/gpu3/L4/d22_polish` | `d22_polish.aig` |
| 23 | 420 | `fam/gpu3/gpu3/L0/d23_polish` | `d23_polish.aig` |
| 24 | 415 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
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

score 63.93 · VBS depths 54 · covered 53 · front steps 22 · min depth 16 (17336 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 17336 | `fam/struct3/sop-k9-remap` | `ex221_sop-k9-remap.aig` |
| 20 | 6945 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 6925 | `gpu-smooth-vbs/L21/d21_polish` | `d21_polish.aig` |
| 25 | 6031 | `gpu-smooth-vbs/L25/dmin_polish` | `dmin_polish.aig` |
| 27 | 4368 | `gpu-smooth-vbs/L27/dmin_polish` | `dmin_polish.aig` |
| 28 | 4050 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 30 | 4017 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 32 | 2687 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 35 | 2657 | `fam/gpu2/gpu2/L4/dmin_polish` | `dmin_polish.aig` |
| 44 | 2568 | `fam/gpu2/gpu2/L0/d45_sweep` | `d45_sweep.aig` |
| 45 | 2541 | `fam/gpu2/gpu2/L0/d45_polish` | `d45_polish.aig` |
| 46 | 2526 | `fam/gpu2/gpu2/L3/d46_polish` | `d46_polish.aig` |
| 47 | 2524 | `fam/gpu2/gpu2/L0/d47_polish` | `d47_polish.aig` |
| 48 | 2523 | `fam/gpu2/gpu2/L1/d48_polish` | `d48_polish.aig` |
| 50 | 2518 | `fam/gpu2/gpu2/L1/d50_polish` | `d50_polish.aig` |
| 52 | 2517 | `fam/gpu2/gpu2/L1/d53_polish` | `d53_polish.aig` |
| 55 | 2516 | `fam/gpu2/gpu2/L3/d56_polish` | `d56_polish.aig` |
| 56 | 2513 | `fam/gpu2/gpu2/L3/d104_polish` | `d104_polish.aig` |
| 58 | 2512 | `fam/gpu2/gpu2/L2/d92_polish` | `d92_polish.aig` |
| 60 | 2510 | `fam/gpu2/gpu2/L3/d113_polish` | `d113_polish.aig` |
| 61 | 2508 | `fam/gpu2/gpu2/L5/d61_polish` | `d61_polish.aig` |
| 64 | 2499 | `fam/gpu2/gpu2/L5/d68_polish` | `d68_polish.aig` |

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

score 63.41 · VBS depths 37 · covered 36 · front steps 28 · min depth 17 (27718 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 27718 | `fam/struct3/sop-k9-remap` | `ex223_sop-k9-remap.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 10433 | `fam/gpu3/gpu3/L1/d27_polish` | `d27_polish.aig` |
| 39 | 6027 | `gpu-smooth-vbs/L39/dmin_polish` | `dmin_polish.aig` |
| 40 | 6026 | `gpu-smooth-plus/L41/dmin_polish` | `dmin_polish.aig` |
| 41 | 5973 | `gpu-smooth-plus/L41/plus0_polish` | `plus0_polish.aig` |
| 42 | 5489 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL42` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL42.aig` |
| 45 | 5468 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL45` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL45.aig` |
| 47 | 5462 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL47` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL47.aig` |
| 49 | 5457 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL49` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL49.aig` |
| 51 | 5452 | `fam/fpclose/log_fx-prefix-table-g1-sopdg_T60-sweepL51` | `ex223_log_fx-prefix-table-g1-sopdg_T60-sweepL51.aig` |
| 53 | 3966 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 54 | 3947 | `fam/gpu3/gpu3/L4/d54_polish` | `d54_polish.aig` |
| 55 | 3944 | `fam/gpu3/gpu3/L4/d55_polish` | `d55_polish.aig` |
| 56 | 3936 | `fam/gpu3/gpu3/L4/d56_polish` | `d56_polish.aig` |
| 57 | 3883 | `fam/gpu3/gpu3/L3/d57_polish` | `d57_polish.aig` |
| 63 | 3776 | `fam/gpu3/gpu3/L4/d63_polish` | `d63_polish.aig` |
| 64 | 3767 | `fam/gpu3/gpu3/L4/d64_polish` | `d64_polish.aig` |
| 69 | 3758 | `fam/sweep3/g1/dmin_polish` | `ex223_g1-dmin_polish_L69_3758.aig` |
| 71 | 3715 | `fam/sweep3/g0/dmin_polish` | `ex223_g0-dmin_polish_L71_3715.aig` |
| 74 | 3710 | `fam/sweep3/ex223_g1-plus0_polish_L88_3652_T120-sweepL74` | `ex223_ex223_g1-plus0_polish_L88_3652_T120-sweepL74.aig` |
| 76 | 3704 | `fam/sweep3/ex223_g1-plus0_polish_L88_3652_T120-sweepL76` | `ex223_ex223_g1-plus0_polish_L88_3652_T120-sweepL76.aig` |
| 77 | 3681 | `fam/sweep3/g0/d77_polish` | `ex223_g0-d77_polish_L77_3681.aig` |
| 80 | 3638 | `fam/sweep3/g0/d80_polish` | `ex223_g0-d80_polish_L80_3638.aig` |
| 88 | 3628 | `fam/sweep3/ex223_g1-plus0_polish_L88_3652_T120-sweepL88` | `ex223_ex223_g1-plus0_polish_L88_3652_T120-sweepL88.aig` |
| 89 | 3609 | `fam/sweep3/g0/d89_polish` | `ex223_g0-d89_polish_L89_3609.aig` |

### ex224

score 66.93 · VBS depths 29 · covered 29 · front steps 20 · min depth 16 (12024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 12024 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 20 | 5884 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 5795 | `fam/gpu2/gpu2/L2/dmin_polish` | `dmin_polish.aig` |
| 22 | 5753 | `fam/gpu2/gpu2/L2/d22_polish` | `d22_polish.aig` |
| 25 | 5710 | `fam/gpu2/gpu2/L1/d25_polish` | `d25_polish.aig` |
| 26 | 5701 | `fam/gpu2/gpu2/L2/d26_polish` | `d26_polish.aig` |
| 27 | 5433 | `gpu-smooth-plus/L27/plus0_polish` | `plus0_polish.aig` |
| 29 | 4235 | `gpu-smooth-plus/L29/dmin_polish` | `dmin_polish.aig` |
| 30 | 4052 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 31 | 3227 | `fam/gpu2/gpu2/L3/dmin_polish` | `dmin_polish.aig` |
| 33 | 2898 | `fam/gpu2/gpu2/L5/dmin_polish` | `dmin_polish.aig` |
| 34 | 2895 | `fam/gpu2/gpu2/L4/d34_polish` | `d34_polish.aig` |
| 35 | 2877 | `fam/gpu2/gpu2/L5/d35_polish` | `d35_polish.aig` |
| 39 | 2871 | `fam/gpu2/gpu2/L5/d39_polish` | `d39_polish.aig` |
| 40 | 2866 | `fam/gpu2/gpu2/L5/d40_polish` | `d40_polish.aig` |
| 42 | 2864 | `fam/gpu2/gpu2/L4/d42_polish` | `d42_polish.aig` |
| 46 | 2860 | `fam/gpu2/gpu2/L4/d46_polish` | `d46_polish.aig` |
| 47 | 2859 | `fam/gpu2/gpu2/L5/d47_polish` | `d47_polish.aig` |
| 50 | 2858 | `fam/gpu2/gpu2/L4/d50_polish` | `d50_polish.aig` |
| 52 | 2853 | `fam/gpu2/gpu2/L4/d64_polish` | `d64_polish.aig` |

### ex225

score 48.68 · VBS depths 37 · covered 37 · front steps 27 · min depth 16 (40097 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 40097 | `fam/struct3/balsop` | `ex225_balsop.aig` |
| 17 | 28951 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 28947 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 20 | 17474 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 17434 | `gpu-smooth-vbs/L21/d21_polish` | `d21_polish.aig` |
| 22 | 17048 | `gpu-smooth-vbs/L30/dmin_polish` | `dmin_polish.aig` |
| 23 | 17033 | `gpu-smooth-vbs/L30/d23_polish` | `d23_polish.aig` |
| 24 | 17005 | `gpu-smooth-vbs/L30/d24_polish` | `d24_polish.aig` |
| 30 | 16996 | `gpu-smooth-vbs/L30/d49_polish` | `d49_polish.aig` |
| 34 | 9734 | `fpunary/log/tab-prefix-table-g3-sop+sg` | `ex225_log_tab-prefix-table-g3-sop+sg.aig` |
| 35 | 8195 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 37 | 8145 | `fam/gpu2/gpu2/L0/d37_polish` | `d37_polish.aig` |
| 38 | 8137 | `fam/gpu2/gpu2/L0/d38_polish` | `d38_polish.aig` |
| 39 | 8085 | `fam/gpu2/gpu2/L0/d39_polish` | `d39_polish.aig` |
| 40 | 6773 | `gpu-smooth-plus/L40/plus0_polish` | `plus0_polish.aig` |
| 42 | 6748 | `gpu-smooth-plus/L47/dmin_polish` | `dmin_polish.aig` |
| 45 | 6606 | `gpu-smooth-plus/L57/dmin_polish` | `dmin_polish.aig` |
| 57 | 6541 | `gpu-smooth-plus/L57/plus0_polish` | `plus0_polish.aig` |
| 59 | 6532 | `gpu-smooth-plus/L57/plus2_polish` | `plus2_polish.aig` |
| 60 | 4346 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 62 | 4338 | `fam/gpu2/gpu2/L1/d62_polish` | `d62_polish.aig` |
| 66 | 4306 | `fam/gpu2/gpu2/L1/d66_polish` | `d66_polish.aig` |
| 70 | 4262 | `fam/gpu2/gpu2/L1/d70_polish` | `d70_polish.aig` |
| 72 | 4251 | `fam/gpu2/gpu2/L1/d72_polish` | `d72_polish.aig` |
| 73 | 4244 | `fam/gpu2/gpu2/L1/d73_polish` | `d73_polish.aig` |
| 75 | 4235 | `fam/gpu2/gpu2/L1/d75_polish` | `d75_polish.aig` |
| 80 | 4223 | `fam/gpu2/gpu2/L1/d80_polish` | `d80_polish.aig` |

### ex226

score 48.21 · VBS depths 67 · covered 66 · front steps 51 · min depth 17 (51936 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 51936 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 51934 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 19 | 51931 | `gpu-smooth-vbs/L17/d19_polish` | `d19_polish.aig` |
| 20 | 40021 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 33076 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 25 | 32956 | `fam/gpu2/gpu2/L0/d25_polish` | `d25_polish.aig` |
| 27 | 32952 | `fam/gpu2/gpu2/L0/d300_polish` | `d300_polish.aig` |
| 28 | 32937 | `fam/gpu2/gpu2/L0/d154_polish` | `d154_polish.aig` |
| 29 | 32934 | `fam/gpu2/gpu2/L0/d283_polish` | `d283_polish.aig` |
| 193 | 16776 | `fam/gpu2/gpu2/L5/dmin_polish` | `dmin_polish.aig` |
| 194 | 16539 | `fam/gpu2/gpu2/L2/dmin_polish` | `dmin_polish.aig` |
| 195 | 16235 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 198 | 16177 | `fam/gpu2/gpu2/L2/d198_polish` | `d198_polish.aig` |
| 201 | 16026 | `fam/gpu2/gpu2/L5/d201_polish` | `d201_polish.aig` |
| 204 | 15683 | `fam/gpu2/gpu2/L4/d204_polish` | `d204_polish.aig` |
| 208 | 15369 | `fam/gpu2/gpu2/L5/d208_polish` | `d208_polish.aig` |
| 209 | 15294 | `fam/gpu2/gpu2/L4/d209_polish` | `d209_polish.aig` |
| 211 | 15130 | `fam/gpu2/gpu2/L2/d211_polish` | `d211_polish.aig` |
| 216 | 14869 | `fam/gpu2/gpu2/L2/d216_polish` | `d216_polish.aig` |
| 223 | 14645 | `fam/gpu2/gpu2/L1/d223_polish` | `d223_polish.aig` |
| 234 | 14474 | `fam/gpu2/gpu2/L4/d234_polish` | `d234_polish.aig` |
| 236 | 14452 | `fam/gpu2/gpu2/L1/d236_polish` | `d236_polish.aig` |
| 244 | 14409 | `fam/gpu2/gpu2/L2/d245_polish` | `d245_polish.aig` |
| 245 | 14373 | `fam/gpu2/gpu2/L4/d245_polish` | `d245_polish.aig` |
| 252 | 14350 | `fam/gpu2/gpu2/L1/d252_polish` | `d252_polish.aig` |
| 254 | 14344 | `fam/gpu2/gpu2/L5/d254_polish` | `d254_polish.aig` |
| 255 | 14328 | `fam/gpu2/gpu2/L4/d255_polish` | `d255_polish.aig` |
| 268 | 14290 | `fam/gpu2/gpu2/L1/d268_polish` | `d268_polish.aig` |
| 280 | 14263 | `fam/gpu2/gpu2/L1/d280_polish` | `d280_polish.aig` |
| 281 | 14255 | `fam/gpu2/gpu2/L3/d282_polish` | `d282_polish.aig` |
| 283 | 14250 | `fam/gpu2/gpu2/L1/d283_polish` | `d283_polish.aig` |
| 290 | 14241 | `fam/gpu2/gpu2/L4/d290_polish` | `d290_polish.aig` |
| 300 | 14235 | `fam/gpu2/gpu2/L3/d300_polish` | `d300_polish.aig` |
| 302 | 14209 | `fam/gpu2/gpu2/L4/d302_polish` | `d302_polish.aig` |
| 306 | 14195 | `fam/gpu2/gpu2/L4/d306_polish` | `d306_polish.aig` |
| 312 | 14190 | `fam/gpu2/gpu2/L1/d314_sweep` | `d314_sweep.aig` |
| 314 | 14154 | `fam/gpu2/gpu2/L1/d314_polish` | `d314_polish.aig` |
| 315 | 14148 | `fam/gpu2/gpu2/L1/d315_polish` | `d315_polish.aig` |
| 328 | 14121 | `fam/gpu2/gpu2/L2/d328_polish` | `d328_polish.aig` |
| 341 | 14115 | `fam/gpu2/gpu2/L4/d342_sweep` | `d342_sweep.aig` |
| 342 | 14088 | `fam/gpu2/gpu2/L3/d342_polish` | `d342_polish.aig` |
| 347 | 14086 | `fam/gpu2/gpu2/L5/d347_polish` | `d347_polish.aig` |
| 351 | 14075 | `fam/gpu2/gpu2/L4/d351_polish` | `d351_polish.aig` |
| 356 | 14064 | `fam/gpu2/gpu2/L1/d356_polish` | `d356_polish.aig` |
| 369 | 14063 | `fam/gpu2/gpu2/L2/d370_sweep` | `d370_sweep.aig` |
| 370 | 14035 | `fam/gpu2/gpu2/L2/d370_polish` | `d370_polish.aig` |
| 372 | 14031 | `fam/gpu2/gpu2/L4/d372_polish` | `d372_polish.aig` |
| 389 | 14029 | `fam/gpu2/gpu2/L4/d431_sweep` | `d431_sweep.aig` |
| 399 | 14021 | `fam/gpu2/gpu2/L1/d431_polish` | `d431_polish.aig` |
| 400 | 14016 | `fam/gpu2/gpu2/L2/d431_polish` | `d431_polish.aig` |
| 404 | 14003 | `fam/gpu2/gpu2/L4/d431_polish` | `d431_polish.aig` |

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

score 52.78 · VBS depths 21 · covered 22 · front steps 15 · min depth 15 (13745 AND)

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

score 70.87 · VBS depths 23 · covered 22 · front steps 15 · min depth 15 (7432 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 7432 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 7422 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 17 | 4427 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 4280 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 4251 | `gpu-smooth-vbs/L19/d19_polish` | `d19_polish.aig` |
| 21 | 2761 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 22 | 2632 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 23 | 2572 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 24 | 2562 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 26 | 2558 | `fam/gpu3/gpu3/L3/d26_polish` | `d26_polish.aig` |
| 27 | 2557 | `fam/gpu3/gpu3/L3/d27_polish` | `d27_polish.aig` |
| 29 | 2553 | `fam/gpu3/gpu3/L3/d29_polish` | `d29_polish.aig` |
| 32 | 2551 | `fam/gpu3/gpu3/L4/d32_polish` | `d32_polish.aig` |
| 33 | 2548 | `fam/gpu3/gpu3/L3/d44_polish` | `d44_polish.aig` |
| 35 | 2547 | `fam/gpu3/gpu3/L4/d64_polish` | `d64_polish.aig` |

### ex230

score 66.53 · VBS depths 17 · covered 16 · front steps 10 · min depth 16 (14792 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 14792 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 18 | 14790 | `gpu-smooth-vbs/L16/d18_polish` | `d18_polish.aig` |
| 19 | 7143 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 20 | 7068 | `fam/gpu3/gpu3/L1/d20_polish` | `d20_polish.aig` |
| 24 | 7015 | `fam/sweep3/ex230_ex230_g0-d30_polish_L29_7070_T120-sweepL28_T120-sweepL28` | `ex230_ex230_ex230_g0-d30_polish_L29_7070_T120-sweepL28_T120-sweepL28.aig` |
| 25 | 7003 | `fam/gpu3/gpu3/L5/d43_sweep` | `d43_sweep.aig` |
| 27 | 6997 | `fam/gpu3/gpu3/L5/d28_polish` | `d28_polish.aig` |
| 28 | 6995 | `fam/gpu3/gpu3/L5/d37_polish` | `d37_polish.aig` |
| 29 | 6993 | `fam/gpu3/gpu3/L5/d38_polish` | `d38_polish.aig` |
| 30 | 6991 | `fam/gpu3/gpu3/L5/d39_polish` | `d39_polish.aig` |

### ex231

score 99.33 · VBS depths 9 · covered 9 · front steps 8 · min depth 12 (1666 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1666 | `fam/sweep4/ex231_ex231_ex231_ex231_dmin_polish-sweep4L12_71b449_T30-sweep4L12-sweep4L12_c3a01e_T60-sweep4L12-sweep4L12` | `ex231_ex231_ex231_ex231_ex231_dmin_polish-sweep4L12_71b449_T30-sweep4L12-sweep4L12_c3a01e_T60-sweep4L12-sweep4L12.aig` |
| 13 | 1519 | `fam/sweep4/ex231_ex231_pow_deep-sop-sersg_d39891_T60-sweep4L14_1cffdf_T60-sweep4L14` | `ex231_ex231_ex231_pow_deep-sop-sersg_d39891_T60-sweep4L14_1cffdf_T60-sweep4L14.aig` |
| 17 | 888 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 18 | 878 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 844 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 724 | `fam/sweep4/ex231_plus10_polish+dch_deepsyn_ifd_dchL34-sweep4L20` | `ex231_ex231_plus10_polish+dch_deepsyn_ifd_dchL34-sweep4L20.aig` |
| 24 | 667 | `fam/sweep4/ex231_ex231_ex231_pow_bip25mr-sop-sersyn_b557ae_T60-sweep4L30_3e87e5_T30-sweep4L_557623_T60-sweep4L24` | `ex231_ex231_ex231_ex231_pow_bip25mr-sop-sersyn_b557ae_T60-sweep4L30_3e87e5_T30-sweep4L_557623_T60-sweep4L24.aig` |
| 29 | 659 | `fam/sweep4/ex231_ex231_ex231_pow_bip25mr-sop-sersyn_b557ae_T60-sweep4L30_3e87e5_T30-sweep4L_455865_T60-sweep4L29` | `ex231_ex231_ex231_ex231_pow_bip25mr-sop-sersyn_b557ae_T60-sweep4L30_3e87e5_T30-sweep4L_455865_T60-sweep4L29.aig` |

### ex232

score 75.00 · VBS depths 19 · covered 19 · front steps 18 · min depth 12 (1839 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1839 | `fam/sweep4/ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T60-sweep4L12-sweep4L12` | `ex232_ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T60-sweep4L12-sweep4L12.aig` |
| 13 | 1826 | `fam/sweep4/ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T_e7bb87_T90-sweep4L13` | `ex232_ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T_e7bb87_T90-sweep4L13.aig` |
| 14 | 1657 | `fam/sweep4/ex232_pow_mux-sop-sersg_729213_T60-sweep4L14` | `ex232_ex232_pow_mux-sop-sersg_729213_T60-sweep4L14.aig` |
| 16 | 1530 | `fam/sweep4/ex232_pow_bip45-sop-ser+sg-sweep4L16` | `ex232_ex232_pow_bip45-sop-ser+sg-sweep4L16.aig` |
| 17 | 921 | `fam/sweep4/ex232_pow_bip43m-sop-par+sg-sweep4L17` | `ex232_ex232_pow_bip43m-sop-par+sg-sweep4L17.aig` |
| 18 | 911 | `fam/sweep4/ex232_pow_bip43m-sop-par+sg-sweep4L19` | `ex232_ex232_pow_bip43m-sop-par+sg-sweep4L19.aig` |
| 20 | 781 | `fam/sweep4/ex232_pow_bip43m-sop-parsg_76da83_T60-sweep4L20` | `ex232_ex232_pow_bip43m-sop-parsg_76da83_T60-sweep4L20.aig` |
| 21 | 761 | `fam/sweep4/ex232_pow_bip43m-sop-parsg_76da83_T60-sweep4L21` | `ex232_ex232_pow_bip43m-sop-parsg_76da83_T60-sweep4L21.aig` |
| 22 | 760 | `fam/sweep4/ex232_pow_bip43m-sop-parsg_76da83_T60-sweep4L22` | `ex232_ex232_pow_bip43m-sop-parsg_76da83_T60-sweep4L22.aig` |
| 24 | 582 | `gpu-smooth-plus/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 563 | `fam/sweep4/plus2_sweep-sweep4L25` | `ex232_plus2_sweep-sweep4L25.aig` |
| 26 | 541 | `gpu-smooth-plus/L38/dmin_polish` | `dmin_polish.aig` |
| 27 | 510 | `fam/sweep4/plus2_sweep_adc796_T60_cd419d_T60-sweep4L27` | `ex232_plus2_sweep_adc796_T60_cd419d_T60-sweep4L27.aig` |
| 28 | 493 | `fam/sweep4/plus2_sweep_adc796_T60_cd419d_T60-sweep4L28` | `ex232_plus2_sweep_adc796_T60_cd419d_T60-sweep4L28.aig` |
| 30 | 483 | `fam/sweep4/plus2_sweep_adc796_T60_cd419d_T60-sweep4L30` | `ex232_plus2_sweep_adc796_T60_cd419d_T60-sweep4L30.aig` |
| 34 | 475 | `gpu-smooth-plus/L34/plus0_polish` | `plus0_polish.aig` |
| 35 | 472 | `gpu-smooth-plus/L34/plus2_sweep` | `plus2_sweep.aig` |
| 36 | 467 | `gpu-smooth-plus/L34/plus2_polish` | `plus2_polish.aig` |

### ex233

score 76.14 · VBS depths 37 · covered 37 · front steps 12 · min depth 13 (2319 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2319 | `fam/sweep4/d88_sweep_b1b85c_T60-sweep4L13` | `ex233_d88_sweep_b1b85c_T60-sweep4L13.aig` |
| 14 | 2178 | `fam/sweep4/d88_sweep_b1b85c_T60_a6f680_T60_62697c_T60_600a3a_T90-sweep4L14` | `ex233_d88_sweep_b1b85c_T60_a6f680_T60_62697c_T60_600a3a_T90-sweep4L14.aig` |
| 15 | 2145 | `fam/sweep4/ex233_ex233_d88_sweep_b1b85c_T60_a6f680_T60-sweep4L14_f8e977_T60-sweep4L14_16db61_T90-sweep4L15` | `ex233_ex233_ex233_d88_sweep_b1b85c_T60_a6f680_T60-sweep4L14_f8e977_T60-sweep4L14_16db61_T90-sweep4L15.aig` |
| 16 | 1114 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 17 | 1065 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 18 | 921 | `fam/sweep4/ex233_plus5_polish_T60-sweepL27_9b76f1_T60-sweep4L18` | `ex233_ex233_plus5_polish_T60-sweepL27_9b76f1_T60-sweep4L18.aig` |
| 19 | 786 | `fam/sweep4/ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L19` | `ex233_ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L19.aig` |
| 20 | 784 | `fam/sweep4/ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_dcb2b8_T90-sweep4L20` | `ex233_ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_dcb2b8_T90-sweep4L20.aig` |
| 23 | 773 | `fam/sweep4/ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L23` | `ex233_ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L23.aig` |
| 25 | 771 | `fam/sweep4/ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L25` | `ex233_ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L25.aig` |
| 27 | 768 | `fam/sweep4/ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L27` | `ex233_ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L27.aig` |
| 29 | 767 | `fam/sweep4/ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L70` | `ex233_ex233_ex233_pow_bip43m-sop-serdch_deepsyn_ifd_dchL128_4a4c17_T60_56a599_T30-swee_ef049e_T60-sweep4L70.aig` |

### ex234

score 72.35 · VBS depths 20 · covered 20 · front steps 15 · min depth 12 (2147 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2147 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1971 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 14 | 1969 | `gpu-smooth-vbs/L15/d14_polish` | `d14_polish.aig` |
| 17 | 1888 | `fpunary/pow/mux-sop-ser` | `ex234_pow_mux-sop-ser.aig` |
| 18 | 1247 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 1199 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 1029 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 1016 | `fam/gpu3/gpu3/L0/d21_polish` | `d21_polish.aig` |
| 22 | 942 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 23 | 926 | `fam/gpu3/gpu3/L2/d23_polish` | `d23_polish.aig` |
| 27 | 912 | `fam/gpu3/gpu3/L4/d27_polish` | `d27_polish.aig` |
| 28 | 907 | `fam/gpu3/gpu3/L4/d28_polish` | `d28_polish.aig` |
| 29 | 904 | `fam/gpu3/gpu3/L4/d32_sweep` | `d32_sweep.aig` |
| 30 | 903 | `fam/gpu3/gpu3/L4/d32_polish` | `d32_polish.aig` |
| 38 | 899 | `fam/sweep3/g0/d55_polish` | `ex234_g0-d55_polish_L38_899.aig` |

### ex235

score 83.25 · VBS depths 16 · covered 16 · front steps 12 · min depth 13 (2619 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2619 | `fam/sweep4/ex235_ex235_d28_sweep_b1a247_T60_9a818e_T60-sweep4L13_4b8880_T60-sweep4L13_461aae_T90-sweep4L13` | `ex235_ex235_ex235_d28_sweep_b1a247_T60_9a818e_T60-sweep4L13_4b8880_T60-sweep4L13_461aae_T90-sweep4L13.aig` |
| 14 | 2198 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 2025 | `fam/sweep4/ex235_ex235_pow_mux-sop-sersg_41a3ad_T60-sweep4L15_6a58aa_T60-sweep4L15` | `ex235_ex235_ex235_pow_mux-sop-sersg_41a3ad_T60-sweep4L15_6a58aa_T60-sweep4L15.aig` |
| 16 | 2009 | `fam/sweep4/ex235_ex235_pow_mux-sop-sersg_41a3ad_T60-sweep4L15_6a58aa_T60-sweep4L16` | `ex235_ex235_ex235_pow_mux-sop-sersg_41a3ad_T60-sweep4L15_6a58aa_T60-sweep4L16.aig` |
| 18 | 1247 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 1224 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 21 | 1099 | `fam/sweep4/ex235_pow_bip34-sop-parsyn_d98153_T60-sweep4L21` | `ex235_ex235_pow_bip34-sop-parsyn_d98153_T60-sweep4L21.aig` |
| 22 | 978 | `fam/sweep4/ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__586f14_T60-sweep4L22` | `ex235_ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__586f14_T60-sweep4L22.aig` |
| 27 | 936 | `fam/sweep4/ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L27` | `ex235_ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L27.aig` |
| 28 | 933 | `fam/sweep4/ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L28` | `ex235_ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L28.aig` |
| 30 | 927 | `fam/sweep4/ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L30` | `ex235_ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L30.aig` |
| 33 | 920 | `fam/sweep4/ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L33` | `ex235_ex235_ex235_ex235_pow_bip34m-sop-serdch_deepsyn_ifd_dchL59_da124c_T60-sweep4L33__6fa2f4_T90-sweep4L33.aig` |

### ex236

score 70.74 · VBS depths 27 · covered 27 · front steps 22 · min depth 12 (2290 AND)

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
| 24 | 1020 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 25 | 1011 | `fam/gpu3/gpu3/L3/d25_polish` | `d25_polish.aig` |
| 26 | 991 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 27 | 980 | `fam/gpu3/gpu3/L2/d27_polish` | `d27_polish.aig` |
| 28 | 959 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 29 | 950 | `fam/gpu3/gpu3/L4/d29_polish` | `d29_polish.aig` |
| 32 | 942 | `fam/gpu3/gpu3/L4/d32_polish` | `d32_polish.aig` |
| 33 | 936 | `fam/gpu3/gpu3/L4/d33_polish` | `d33_polish.aig` |
| 35 | 928 | `fam/gpu3/gpu3/L4/d35_polish` | `d35_polish.aig` |
| 41 | 917 | `fam/gpu3/gpu3/L4/d41_polish` | `d41_polish.aig` |
| 42 | 916 | `fam/gpu3/gpu3/L4/d42_polish` | `d42_polish.aig` |
| 50 | 915 | `fam/sweep3/g1/d76_sweep` | `ex236_g1-d76_sweep_L50_915.aig` |
| 51 | 914 | `fam/sweep3/g0/d60_sweep` | `ex236_g0-d60_sweep_L51_914.aig` |
| 55 | 905 | `fam/sweep3/g0/d76_polish` | `ex236_g0-d76_polish_L55_905.aig` |

### ex237

score 73.30 · VBS depths 27 · covered 26 · front steps 15 · min depth 15 (3707 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 3707 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 3651 | `gpu-smooth-vbs/L15/d16_polish` | `d16_polish.aig` |
| 18 | 3156 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 3086 | `gpu-smooth-vbs/L19/d19_polish` | `d19_polish.aig` |
| 20 | 1139 | `fam/gpu3/gpu3/L5/dmin_polish` | `dmin_polish.aig` |
| 21 | 1107 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 22 | 1076 | `fam/gpu3/gpu3/L5/d22_polish` | `d22_polish.aig` |
| 23 | 1070 | `fam/gpu3/gpu3/L5/d23_polish` | `d23_polish.aig` |
| 24 | 1067 | `fam/gpu3/gpu3/L0/d24_polish` | `d24_polish.aig` |
| 25 | 1060 | `fam/gpu3/gpu3/L1/d25_polish` | `d25_polish.aig` |
| 26 | 1059 | `fam/gpu3/gpu3/L2/d26_polish` | `d26_polish.aig` |
| 29 | 1054 | `fam/gpu3/gpu3/L3/d29_polish` | `d29_polish.aig` |
| 31 | 1050 | `fam/gpu3/gpu3/L2/d31_polish` | `d31_polish.aig` |
| 32 | 1049 | `fam/gpu3/gpu3/L2/d32_polish` | `d32_polish.aig` |
| 33 | 1048 | `fam/gpu3/gpu3/L2/d33_polish` | `d33_polish.aig` |

### ex238

score 68.40 · VBS depths 20 · covered 20 · front steps 22 · min depth 12 (2417 AND)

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
| 28 | 1125 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 29 | 1113 | `fam/gpu3/gpu3/L2/d29_polish` | `d29_polish.aig` |
| 30 | 1107 | `fam/gpu3/gpu3/L2/d30_polish` | `d30_polish.aig` |
| 31 | 1099 | `fam/gpu3/gpu3/L3/d31_polish` | `d31_polish.aig` |
| 40 | 1084 | `fam/sweep3/g1/plus0_polish` | `ex238_g1-plus0_polish_L40_1084.aig` |
| 41 | 1068 | `fam/sweep3/g0/d41_polish` | `ex238_g0-d41_polish_L41_1068.aig` |
| 44 | 1066 | `fam/sweep3/g0/d49_polish` | `ex238_g0-d49_polish_L44_1066.aig` |
| 49 | 1062 | `fam/sweep3/g1/d49_polish` | `ex238_g1-d49_polish_L49_1062.aig` |
| 51 | 1059 | `fam/sweep3/g1/d82_sweep` | `ex238_g1-d82_sweep_L51_1059.aig` |
| 53 | 1058 | `fam/sweep3/g0/d72_sweep` | `ex238_g0-d72_sweep_L53_1058.aig` |
| 54 | 1056 | `fam/sweep3/g1/d82_polish` | `ex238_g1-d82_polish_L54_1056.aig` |
| 56 | 1055 | `fam/sweep3/g0/d72_polish` | `ex238_g0-d72_polish_L56_1055.aig` |

### ex239

score 60.73 · VBS depths 15 · covered 13 · front steps 13 · min depth 16 (3846 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 3846 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 3078 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 18 | 3046 | `fam/gpu3/gpu3/L0/d18_polish` | `d18_polish.aig` |
| 19 | 3032 | `fam/gpu3/gpu3/L0/d29_sweep` | `d29_sweep.aig` |
| 20 | 3030 | `fam/gpu3/gpu3/L0/d20_polish` | `d20_polish.aig` |
| 21 | 3028 | `fam/gpu3/gpu3/L0/d21_polish` | `d21_polish.aig` |
| 22 | 1362 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 23 | 1342 | `fam/gpu3/gpu3/L2/d23_polish` | `d23_polish.aig` |
| 24 | 1338 | `fam/gpu3/gpu3/L3/d24_sweep` | `d24_sweep.aig` |
| 26 | 1324 | `fam/gpu3/gpu3/L3/d26_polish` | `d26_polish.aig` |
| 27 | 1319 | `fam/gpu3/gpu3/L5/d27_polish` | `d27_polish.aig` |
| 29 | 1318 | `fam/gpu3/gpu3/L3/d29_polish` | `d29_polish.aig` |
| 30 | 1317 | `fam/sweep3/g0/d30_polish` | `ex239_g0-d30_polish_L30_1317.aig` |

### ex240

score 71.09 · VBS depths 32 · covered 32 · front steps 25 · min depth 14 (2448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2448 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 1519 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 16 | 1478 | `fam/gpu3/gpu3/L1/d16_polish` | `d16_polish.aig` |
| 17 | 1472 | `fam/gpu3/gpu3/L1/d17_polish` | `d17_polish.aig` |
| 20 | 1450 | `fam/gpu3/gpu3/L1/d20_polish` | `d20_polish.aig` |
| 24 | 1434 | `gpu-smooth-vbs/L24/dmin_polish` | `dmin_polish.aig` |
| 25 | 1186 | `gpu-fam-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 26 | 1102 | `gpu-smooth-plus/L26/plus0_polish` | `plus0_polish.aig` |
| 27 | 1043 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 28 | 995 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 605 | `fp8bin/add2_r+dch+syn8` | `ex240_add2_r+dch+syn8.aig` |
| 31 | 479 | `best/dmin_polish` | `dmin_polish.aig` |
| 32 | 382 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 33 | 335 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 34 | 330 | `fam/gpu3/gpu3/L3/d34_polish` | `d34_polish.aig` |
| 35 | 321 | `fam/gpu3/gpu3/L2/d35_polish` | `d35_polish.aig` |
| 36 | 314 | `fam/gpu3/gpu3/L2/d36_polish` | `d36_polish.aig` |
| 37 | 311 | `fam/gpu3/gpu3/L5/d37_sweep` | `d37_sweep.aig` |
| 38 | 308 | `fam/gpu3/gpu3/L5/d38_sweep` | `d38_sweep.aig` |
| 39 | 307 | `fam/gpu3/gpu3/L2/d40_polish` | `d40_polish.aig` |
| 40 | 303 | `fam/gpu3/gpu3/L5/d40_sweep` | `d40_sweep.aig` |
| 42 | 300 | `fam/gpu3/gpu3/L5/d42_sweep` | `d42_sweep.aig` |
| 43 | 299 | `fam/gpu3/gpu3/L5/d43_sweep` | `d43_sweep.aig` |
| 44 | 298 | `fam/gpu3/gpu3/L3/d44_sweep` | `d44_sweep.aig` |
| 47 | 291 | `fam/sweep3/g0/d47_polish` | `ex240_g0-d47_polish_L47_291.aig` |

### ex241

score 81.93 · VBS depths 15 · covered 15 · front steps 13 · min depth 12 (970 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 970 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 946 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 943 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 363 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 348 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 296 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 18 | 288 | `fam/gpu3/gpu3/L1/d18_polish` | `d18_polish.aig` |
| 19 | 255 | `fam/gpu3/gpu3/L2/dmin_sweep` | `dmin_sweep.aig` |
| 20 | 244 | `fam/gpu3/gpu3/L2/d20_polish` | `d20_polish.aig` |
| 21 | 240 | `fam/gpu3/gpu3/L4/d21_polish` | `d21_polish.aig` |
| 22 | 237 | `fam/gpu3/gpu3/L4/d22_sweep` | `d22_sweep.aig` |
| 24 | 228 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 26 | 221 | `fam/sweep3/g1/d27_sweep` | `ex241_g1-d27_sweep_L26_221.aig` |

### ex242

score 81.53 · VBS depths 15 · covered 15 · front steps 15 · min depth 12 (946 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 946 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 13 | 683 | `fam/sweep4/ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L13` | `ex242_ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L13.aig` |
| 14 | 674 | `fam/sweep4/ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L14` | `ex242_ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L14.aig` |
| 15 | 673 | `fam/sweep4/ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L15` | `ex242_ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L15.aig` |
| 16 | 336 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 306 | `gpu-smooth-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 297 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 20 | 294 | `gpu-smooth-plus/L20/plus0_polish` | `plus0_polish.aig` |
| 22 | 264 | `fam/sweep4/plus10_polish_b9cf39_T60-sweep4L22` | `ex242_plus10_polish_b9cf39_T60-sweep4L22.aig` |
| 23 | 262 | `fam/sweep4/plus10_polish_b9cf39_T60-sweep4L23` | `ex242_plus10_polish_b9cf39_T60-sweep4L23.aig` |
| 24 | 259 | `fam/sweep4/plus10_polish_b9cf39_T60-sweep4L24` | `ex242_plus10_polish_b9cf39_T60-sweep4L24.aig` |
| 25 | 248 | `fam/sweep4/plus10_polish_b9cf39_T60-sweep4L25` | `ex242_plus10_polish_b9cf39_T60-sweep4L25.aig` |
| 26 | 245 | `fam/sweep4/plus10_polish_b9cf39_T60-sweep4L26` | `ex242_plus10_polish_b9cf39_T60-sweep4L26.aig` |
| 28 | 244 | `fam/sweep4/plus10_polish_b9cf39_T60-sweep4L31` | `ex242_plus10_polish_b9cf39_T60-sweep4L31.aig` |
| 36 | 241 | `fam/sweep4/ex242_abctab_rdch_80d88c_T60-sweep4L38` | `ex242_ex242_abctab_rdch_80d88c_T60-sweep4L38.aig` |

### ex243

score 144.26 · VBS depths 78 · covered 78 · front steps 39 · min depth 14 (2414 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2414 | `fam/sweep4/ex243_ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14-sweep4L14-sweep4L14` | `ex243_ex243_ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14-sweep4L14-sweep4L14.aig` |
| 15 | 2376 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 16 | 2069 | `fam/sweep4/ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14_68626c_T60-sweep4L16` | `ex243_ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14_68626c_T60-sweep4L16.aig` |
| 17 | 2056 | `fam/sweep4/ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14_68626c_T60-sweep4L17` | `ex243_ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14_68626c_T60-sweep4L17.aig` |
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
| 62 | 622 | `fam/sweep4/ex243_abclog_rsyng_2acd86_T60-sweep4L64` | `ex243_ex243_abclog_rsyng_2acd86_T60-sweep4L64.aig` |
| 63 | 591 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L63` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L63.aig` |
| 64 | 586 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L64` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L64.aig` |
| 65 | 585 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L65` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L65.aig` |
| 68 | 572 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L68` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L68.aig` |
| 70 | 568 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L70` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L70.aig` |
| 71 | 564 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L71` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L71.aig` |
| 72 | 560 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L72` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L72.aig` |
| 74 | 554 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L74` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L74.aig` |
| 75 | 552 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L75` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L75.aig` |
| 76 | 550 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L76` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L76.aig` |
| 77 | 549 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L77` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L77.aig` |
| 84 | 548 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60_b8495a_T90-sweep4L85` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60_b8495a_T90-sweep4L85.aig` |
| 86 | 541 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L87` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L87.aig` |
| 90 | 537 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L91` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L91.aig` |
| 91 | 535 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L92` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L92.aig` |
| 95 | 533 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L95` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L95.aig` |
| 96 | 532 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L96` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L96.aig` |

### ex244

score 73.59 · VBS depths 17 · covered 17 · front steps 13 · min depth 11 (577 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 577 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 481 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 13 | 471 | `gpu-smooth-vbs/L16/d13_polish` | `d13_polish.aig` |
| 14 | 460 | `gpu-smooth-vbs/L16/d14_polish` | `d14_polish.aig` |
| 18 | 385 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 20 | 326 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 236 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 22 | 225 | `fam/gpu3/gpu3/L4/d22_polish` | `d22_polish.aig` |
| 23 | 201 | `fam/gpu3/gpu3/L0/d23_sweep` | `d23_sweep.aig` |
| 26 | 195 | `fam/gpu3/gpu3/L0/d26_sweep` | `d26_sweep.aig` |
| 27 | 194 | `fam/gpu3/gpu3/L0/d30_sweep` | `d30_sweep.aig` |
| 29 | 193 | `fam/gpu3/gpu3/L4/d30_sweep` | `d30_sweep.aig` |
| 32 | 192 | `fam/sweep3/ex244_g0-d36_polish_L35_193_T120-sweepL32` | `ex244_ex244_g0-d36_polish_L35_193_T120-sweepL32.aig` |

### ex245

score 50.10 · VBS depths 20 · covered 20 · front steps 22 · min depth 12 (1190 AND)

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
| 36 | 278 | `fam/gpu2/gpu2/L0/d36_polish` | `d36_polish.aig` |
| 37 | 276 | `fam/gpu2/gpu2/L0/d37_polish` | `d37_polish.aig` |
| 40 | 271 | `fam/gpu2/gpu2/L0/d41_sweep` | `d41_sweep.aig` |
| 41 | 268 | `fam/gpu2/gpu2/L2/d41_polish` | `d41_polish.aig` |
| 45 | 265 | `fam/gpu2/gpu2/L2/d45_polish` | `d45_polish.aig` |

### ex246

score 76.64 · VBS depths 11 · covered 11 · front steps 12 · min depth 11 (591 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 591 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 311 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 273 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 260 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 173 | `fam/gpu3/gpu3/L1/dmin_sweep` | `dmin_sweep.aig` |
| 16 | 167 | `fam/sweep3/g1/dmin_polish` | `ex246_g1-dmin_polish_L16_167.aig` |
| 17 | 158 | `fam/gpu3/gpu3/L3/d17_sweep` | `d17_sweep.aig` |
| 18 | 156 | `fam/gpu3/gpu3/L4/d18_sweep` | `d18_sweep.aig` |
| 19 | 152 | `fam/gpu3/gpu3/L3/d19_sweep` | `d19_sweep.aig` |
| 20 | 150 | `fam/sweep3/g0/d20_polish` | `ex246_g0-d20_polish_L20_150.aig` |
| 22 | 147 | `fam/sweep3/g0/plus0_sweep` | `ex246_g0-plus0_sweep_L22_147.aig` |
| 28 | 146 | `fam/sweep3/ex246_g0-d26_sweep_L25_148_T120-sweepL30` | `ex246_ex246_g0-d26_sweep_L25_148_T120-sweepL30.aig` |

### ex247

score 82.12 · VBS depths 16 · covered 16 · front steps 14 · min depth 11 (705 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 705 | `fam/sweep4/ex247_dmin_polish-sweep4L11-sweep4L11` | `ex247_ex247_dmin_polish-sweep4L11-sweep4L11.aig` |
| 12 | 383 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 326 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 296 | `gpu-smooth-plus/L14/plus0_polish` | `plus0_polish.aig` |
| 15 | 223 | `gpu-smooth-plus/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 171 | `fam/sweep4/ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L16-sweep4L16` | `ex247_ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L16-sweep4L16.aig` |
| 17 | 169 | `fam/sweep4/ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30-sweep4L16_c6bf52_T60_c6b51f_T60-sweep4L17` | `ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30-sweep4L16_c6bf52_T60_c6b51f_T60-sweep4L17.aig` |
| 18 | 166 | `fam/sweep4/ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30-sweep4L16_c6bf52_T60_c6b51f_T60-sweep4L18` | `ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30-sweep4L16_c6bf52_T60_c6b51f_T60-sweep4L18.aig` |
| 19 | 163 | `fam/sweep4/ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L19` | `ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L19.aig` |
| 20 | 160 | `fam/sweep4/ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L20` | `ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L20.aig` |
| 22 | 158 | `fam/sweep4/ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L22` | `ex247_ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L22.aig` |
| 23 | 156 | `fam/sweep4/ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L23` | `ex247_ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L23.aig` |
| 24 | 154 | `fam/sweep4/ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L24` | `ex247_ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L24.aig` |
| 25 | 153 | `fam/sweep4/ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L25` | `ex247_ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_971c3e_T90-sweep4L25.aig` |

### ex248

score 59.38 · VBS depths 16 · covered 16 · front steps 13 · min depth 13 (2681 AND)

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
| 21 | 297 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 22 | 281 | `fam/gpu2/gpu2/L1/d22_polish` | `d22_polish.aig` |
| 26 | 232 | `fam/gpu2/gpu2/L0/d26_polish` | `d26_polish.aig` |
| 27 | 225 | `fam/gpu2/gpu2/L0/d27_sweep` | `d27_sweep.aig` |
| 29 | 224 | `fam/gpu2/gpu2/L1/d32_sweep` | `d32_sweep.aig` |

### ex249

score 77.00 · VBS depths 11 · covered 11 · front steps 9 · min depth 10 (290 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 290 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 243 | `gpu-smooth-vbs/L12/d12_sweep` | `d12_sweep.aig` |
| 12 | 237 | `gpu-smooth-vbs/L12/d13_sweep` | `d13_sweep.aig` |
| 13 | 146 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 14 | 135 | `fam/sweep3/g0/d14_polish` | `ex249_g0-d14_polish_L14_135.aig` |
| 15 | 134 | `fam/gpu3/gpu3/L1/d15_sweep` | `d15_sweep.aig` |
| 16 | 133 | `fam/sweep3/g0/d16_polish` | `ex249_g0-d16_polish_L16_133.aig` |
| 17 | 132 | `fam/sweep3/g0/d17_polish` | `ex249_g0-d17_polish_L17_132.aig` |
| 20 | 130 | `fam/sweep3/plus0_sweep_T60-sweepL24` | `ex249_plus0_sweep_T60-sweepL24.aig` |

### ex250

score 50.20 · VBS depths 20 · covered 20 · front steps 16 · min depth 13 (1511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1511 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1361 | `gpu-smooth-plus/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 1347 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 18 | 1340 | `gpu-smooth-vbs/L14/d18_polish` | `d18_polish.aig` |
| 22 | 472 | `gpu-smooth-plus/L22/plus0_polish` | `plus0_polish.aig` |
| 23 | 457 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 24 | 430 | `fam/gpu2/gpu2/L4/dmin_polish` | `dmin_polish.aig` |
| 25 | 409 | `fam/struct2/ex250_dadda-sklansky-abs-tab-bdd-psop_T45-head-sweepL25` | `ex250_ex250_dadda-sklansky-abs-tab-bdd-psop_T45-head-sweepL25.aig` |
| 26 | 389 | `fam/struct2/ex250_dadda-sklansky-abs-tab-bdd-psop_T45-head-sweepL26` | `ex250_ex250_dadda-sklansky-abs-tab-bdd-psop_T45-head-sweepL26.aig` |
| 29 | 387 | `fam/struct2/deep_ex250_S1_T45-head-sweepL29` | `ex250_deep_ex250_S1_T45-head-sweepL29.aig` |
| 30 | 381 | `fam/struct2/deep_ex250_S3-raw-sweepL30` | `ex250_deep_ex250_S3-raw-sweepL30.aig` |
| 31 | 376 | `fam/struct2/ex250_dadda-sklansky-abs-tab-bdd-pbdd_T45-head-sweepL32` | `ex250_ex250_dadda-sklansky-abs-tab-bdd-pbdd_T45-head-sweepL32.aig` |
| 32 | 371 | `fam/struct2/deep_ex250_S1_T45-head-sweepL32` | `ex250_deep_ex250_S1_T45-head-sweepL32.aig` |
| 35 | 370 | `fam/struct2/ex250_dadda-sklansky-abs-tab-bdd-pbdd_T45-head-sweepL36` | `ex250_ex250_dadda-sklansky-abs-tab-bdd-pbdd_T45-head-sweepL36.aig` |
| 36 | 368 | `fam/struct2/deep_ex250_S3_T45-head-sweepL36` | `ex250_deep_ex250_S3_T45-head-sweepL36.aig` |
| 38 | 359 | `fam/struct2/deep_ex250_S3_T45-head-sweepL40` | `ex250_deep_ex250_S3_T45-head-sweepL40.aig` |

### ex251

score 134.33 · VBS depths 18 · covered 18 · front steps 15 · min depth 13 (2865 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2865 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 2007 | `fam/sweep4/ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_5af19f_T90-sweep4L14` | `ex251_ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_5af19f_T90-sweep4L14.aig` |
| 15 | 1963 | `fam/sweep4/ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_d8fe9b_T90-sweep4L15` | `ex251_ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_d8fe9b_T90-sweep4L15.aig` |
| 16 | 1951 | `fam/sweep4/ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_d8fe9b_T90-sweep4L16` | `ex251_ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_d8fe9b_T90-sweep4L16.aig` |
| 17 | 1939 | `fam/sweep4/ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_d8fe9b_T90-sweep4L18` | `ex251_ex251_ex251_ex251_dmin_polish_c8d937_T60_2286bf_T30-sweep4L16_55b087_T60-sweep4L_d8fe9b_T90-sweep4L18.aig` |
| 19 | 328 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 311 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 282 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 22 | 268 | `fam/sweep4/ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2_996891_T90-sweep4L22` | `ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2_996891_T90-sweep4L22.aig` |
| 23 | 259 | `fam/sweep4/ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L29-sweep4L23` | `ex251_ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L29-sweep4L23.aig` |
| 24 | 257 | `fam/sweep4/ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L29-sweep4L24` | `ex251_ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L29-sweep4L24.aig` |
| 25 | 254 | `fam/sweep4/ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2_996891_T90-sweep4L25` | `ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2_996891_T90-sweep4L25.aig` |
| 26 | 250 | `fam/sweep4/ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L26` | `ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L26.aig` |
| 27 | 249 | `fam/sweep4/ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L27` | `ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L27.aig` |
| 29 | 245 | `fam/sweep4/ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L29` | `ex251_ex251_ex251_plus0_polish_8428e3_T60-sweep4L29_daf5a2_T30-sweep4L29_3e24c1_T60_b2058b_T60-sweep4L29.aig` |

### ex252

score 97.85 · VBS depths 13 · covered 13 · front steps 11 · min depth 13 (1024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1024 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 1009 | `gpu-smooth-vbs/L14/d14_polish` | `d14_polish.aig` |
| 15 | 260 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 241 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 150 | `gpu-fam-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 143 | `fam/sweep4/ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L22-sweep4L18` | `ex252_ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L22-sweep4L18.aig` |
| 19 | 136 | `fam/sweep4/ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L21_c37373_T60-sweep4L19` | `ex252_ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L21_c37373_T60-sweep4L19.aig` |
| 20 | 135 | `fam/sweep4/ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L21_c37373_T60-sweep4L20` | `ex252_ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L21_c37373_T60-sweep4L20.aig` |
| 21 | 134 | `fam/sweep4/ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L21_c37373_T60-sweep4L21` | `ex252_ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L21_c37373_T60-sweep4L21.aig` |
| 22 | 133 | `fam/sweep4/ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L22` | `ex252_ex252_tdm-ripple-tab-bdddc2_346aa3_T60_6a83cb_T30-sweep4L22.aig` |
| 29 | 130 | `fam/sweep4/ex252_dadda-ripple-tab-bdd_d4ea61_T30-sweep4L29` | `ex252_ex252_dadda-ripple-tab-bdd_d4ea61_T30-sweep4L29.aig` |

### ex253

score 93.80 · VBS depths 10 · covered 10 · front steps 8 · min depth 12 (179 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 179 | `gpu-fam-plus/L12/plus0_sweep` | `plus0_sweep.aig` |
| 13 | 176 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 142 | `fam/sweep4/ex253_ex253_ex253_plus0_sweep_3021f3_T60-sweep4L14-sweep4L14-sweep4L15-sweep4L14` | `ex253_ex253_ex253_ex253_plus0_sweep_3021f3_T60-sweep4L14-sweep4L14-sweep4L15-sweep4L14.aig` |
| 15 | 140 | `fam/sweep4/ex253_ex253_plus0_sweep_3021f3_T60-sweep4L14-sweep4L14-sweep4L15` | `ex253_ex253_ex253_plus0_sweep_3021f3_T60-sweep4L14-sweep4L14-sweep4L15.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 115 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 113 | `gpu-fam-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 52.23 · VBS depths 30 · covered 30 · front steps 31 · min depth 14 (3068 AND)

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
| 27 | 691 | `fam/gpu2/gpu2/L4/d27_polish` | `d27_polish.aig` |
| 28 | 673 | `fam/gpu2/gpu2/L4/d28_polish` | `d28_polish.aig` |
| 29 | 663 | `fam/gpu2/gpu2/L5/d29_polish` | `d29_polish.aig` |
| 30 | 652 | `fam/gpu2/gpu2/L1/d30_polish` | `d30_polish.aig` |
| 31 | 645 | `fam/gpu2/gpu2/L1/d31_polish` | `d31_polish.aig` |
| 32 | 604 | `fam/struct2/ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL32` | `ex254_ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL32.aig` |
| 33 | 583 | `fam/struct2/ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL33` | `ex254_ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL33.aig` |
| 34 | 537 | `fam/struct2/ex254_dadda-ripple-abs-tab-flat-psop-at_T45-head-sweepL34` | `ex254_ex254_dadda-ripple-abs-tab-flat-psop-at_T45-head-sweepL34.aig` |
| 35 | 530 | `fam/struct2/ex254_dadda-ripple-abs-tab-flat-psop-at_T45-head-sweepL35` | `ex254_ex254_dadda-ripple-abs-tab-flat-psop-at_T45-head-sweepL35.aig` |
| 36 | 505 | `fam/struct2/deep_ex254_S2_T45-head-sweepL36` | `ex254_deep_ex254_S2_T45-head-sweepL36.aig` |
| 37 | 487 | `fam/struct2/deep_ex254_S2_T45-head-sweepL37` | `ex254_deep_ex254_S2_T45-head-sweepL37.aig` |
| 39 | 472 | `fam/struct2/deep_ex254_S2_T45-head-sweepL39` | `ex254_deep_ex254_S2_T45-head-sweepL39.aig` |
| 40 | 470 | `fam/struct2/deep_ex254_S2_T45-head-sweepL40` | `ex254_deep_ex254_S2_T45-head-sweepL40.aig` |
| 41 | 464 | `fam/struct2/deep_ex254_S2_T45-head-sweepL41` | `ex254_deep_ex254_S2_T45-head-sweepL41.aig` |
| 44 | 463 | `fam/struct2/deep_ex254_S2-raw-sweepL44` | `ex254_deep_ex254_S2-raw-sweepL44.aig` |
| 45 | 462 | `fam/struct2/deep_ex254_S2_T45-head-sweepL45` | `ex254_deep_ex254_S2_T45-head-sweepL45.aig` |
| 47 | 458 | `fam/struct2/deep_ex254_S2_T45-head-sweepL47` | `ex254_deep_ex254_S2_T45-head-sweepL47.aig` |
| 50 | 455 | `fam/struct2/deep_ex254_S2-raw-sweepL50` | `ex254_deep_ex254_S2-raw-sweepL50.aig` |
| 53 | 448 | `fam/struct2/deep_ex254_S1_T45-head-sweepL53` | `ex254_deep_ex254_S1_T45-head-sweepL53.aig` |
| 61 | 445 | `fam/struct2/ex254_ex254_tdm-ripple-abs-tab-sop-psop-at_S1_T300_T45-head-sweepL66` | `ex254_ex254_ex254_tdm-ripple-abs-tab-sop-psop-at_S1_T300_T45-head-sweepL66.aig` |
| 71 | 442 | `fam/struct2/ex254_ex254_tdm-ripple-abs-tab-flatb-psop-at_S3_T300_T45-head-sweepL71` | `ex254_ex254_ex254_tdm-ripple-abs-tab-flatb-psop-at_S3_T300_T45-head-sweepL71.aig` |

### ex255

score 65.14 · VBS depths 6 · covered 7 · front steps 7 · min depth 8 (234 AND)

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

score 82.45 · VBS depths 11 · covered 11 · front steps 11 · min depth 13 (4679 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 4679 | `fam/sweep4/ex257_ex257_ex257_ex257_dmin_polish-sweep4L13-sweep4L13-sweep4L13-sweep4L13-sweep4L13` | `ex257_ex257_ex257_ex257_ex257_dmin_polish-sweep4L13-sweep4L13-sweep4L13-sweep4L13-sweep4L13.aig` |
| 14 | 4154 | `fam/sweep4/ex257_dmin_polish_2ab070_T60-sweep4L14_fd80a7_T60-sweep4L14` | `ex257_ex257_dmin_polish_2ab070_T60-sweep4L14_fd80a7_T60-sweep4L14.aig` |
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

score 80.47 · VBS depths 15 · covered 15 · front steps 12 · min depth 15 (19433 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 19433 | `fam/sweep4/ex258_ex258_ex258_ex258_dmin_polish_246253_T60-sweep4L15_675663_T30-sweep4L15_94a2bd_T60-sweep4L15-sweep4L15-sweep4L15` | `ex258_ex258_ex258_ex258_ex258_dmin_polish_246253_T60-sweep4L15_675663_T30-sweep4L15_94a2bd_T60-sweep4L15-sweep4L15-sweep4L15.aig` |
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

score 88.07 · VBS depths 14 · covered 14 · front steps 14 · min depth 17 (76059 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 76059 | `fam/sweep4/ex259_ex259_ex259_ex259_dmin_polish_a4d41d_T60-sweep4L17_14b23c_T30-sweep4L17_ea_50c748_T90-sweep4L17` | `ex259_ex259_ex259_ex259_ex259_dmin_polish_a4d41d_T60-sweep4L17_14b23c_T30-sweep4L17_ea_50c748_T90-sweep4L17.aig` |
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

score 65.40 · VBS depths 5 · covered 5 · front steps 6 · min depth 8 (203 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 203 | `fam/struct2/f8-dch_sopb_dch_batt260` | `ex260_f8-dch_sopb_dch_batt260.aig` |
| 9 | 195 | `fam/struct2/f10-if8_batt260` | `ex260_f10-if8_batt260.aig` |
| 10 | 81 | `fam/struct2/r89ds300-ifD10-dch-mfs` | `ex260_r89ds300-ifD10-dch-mfs.aig` |
| 11 | 77 | `fam/struct2/r89ds300-ifD11-dch-mfs` | `ex260_r89ds300-ifD11-dch-mfs.aig` |
| 12 | 75 | `fam/struct2/r89ds300-ifD12-dch-mfs2` | `ex260_r89ds300-ifD12-dch-mfs2.aig` |
| 13 | 74 | `fam/struct2/r89ds300-ifD13-mfs` | `ex260_r89ds300-ifD13-mfs.aig` |

### ex261

score 68.69 · VBS depths 13 · covered 12 · front steps 11 · min depth 11 (824 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 824 | `gpu-smooth-vbs/L12/d19_sweep` | `d19_sweep.aig` |
| 12 | 821 | `gpu-smooth-vbs/L11/d12_polish` | `d12_polish.aig` |
| 13 | 819 | `gpu-smooth-vbs/L11/d13_polish` | `d13_polish.aig` |
| 14 | 164 | `gpu-mulsq/struct_and.dadda.arr0.depth+dchif8@14/dmin_sweep` | `dmin_sweep.aig` |
| 15 | 155 | `small/dmin_sweep` | `dmin_sweep.aig` |
| 16 | 151 | `best/d16_polish` | `d16_polish.aig` |
| 17 | 148 | `fam/gpu3/gpu3/L0/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 143 | `fam/sweep3/g1/d19_sweep` | `ex261_g1-d19_sweep_L18_143.aig` |
| 19 | 141 | `fam/gpu3/gpu3/L2/d19_sweep` | `d19_sweep.aig` |
| 20 | 140 | `fam/sweep3/g1/d20_polish` | `ex261_g1-d20_polish_L20_140.aig` |
| 27 | 139 | `fam/sweep3/g0/d27_polish` | `ex261_g0-d27_polish_L27_139.aig` |

### ex262

score 84.40 · VBS depths 15 · covered 15 · front steps 11 · min depth 13 (3131 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3131 | `fam/sweep4/ex262_ex262_d17_sweep-sweep4L13-sweep4L13-sweep4L13` | `ex262_ex262_ex262_d17_sweep-sweep4L13-sweep4L13-sweep4L13.aig` |
| 14 | 2601 | `fam/sweep4/ex262_d17_sweep_fdc2c7_T60-sweep4L14_1e6d54_T60-sweep4L14` | `ex262_ex262_d17_sweep_fdc2c7_T60-sweep4L14_1e6d54_T60-sweep4L14.aig` |
| 15 | 2590 | `fam/sweep4/ex262_d17_sweep_fdc2c7_T60-sweep4L14_1e6d54_T60-sweep4L15` | `ex262_ex262_d17_sweep_fdc2c7_T60-sweep4L14_1e6d54_T60-sweep4L15.aig` |
| 16 | 248 | `gpu-mulsq/struct_and.dadda.csel8-arr0.depth+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 239 | `gpu-smooth-vbs/L16/d17_polish` | `d17_polish.aig` |
| 18 | 237 | `small/d18_sweep` | `d18_sweep.aig` |
| 19 | 228 | `gpu-smooth-plus/L17/plus2_polish` | `plus2_polish.aig` |
| 20 | 227 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 226 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 223 | `gpu-smooth-plus/L20/plus2_sweep` | `plus2_sweep.aig` |
| 23 | 221 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |

### ex263

score 79.12 · VBS depths 17 · covered 17 · front steps 10 · min depth 15 (14429 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 14429 | `fam/sweep4/ex263_ex263_ex263_ex263_dmin_polish_5d3259_T60-sweep4L15_71f936_T30-sweep4L15-sweep4L15-sweep4L15-sweep4L15` | `ex263_ex263_ex263_ex263_ex263_dmin_polish_5d3259_T60-sweep4L15_71f936_T30-sweep4L15-sweep4L15-sweep4L15-sweep4L15.aig` |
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

score 85.10 · VBS depths 21 · covered 21 · front steps 12 · min depth 17 (58991 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 58991 | `fam/sweep4/ex264_ex264_dmin_polish_9f873e_T60-sweep4L17_ecea26_T30_5d13e4_T60_968168_T60-sw_7cf9e8_T90-sweep4L17` | `ex264_ex264_ex264_dmin_polish_9f873e_T60-sweep4L17_ecea26_T30_5d13e4_T60_968168_T60-sw_7cf9e8_T90-sweep4L17.aig` |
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

score 77.71 · VBS depths 6 · covered 6 · front steps 4 · min depth 7 (45 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 7 | 45 | `fam/udiv_search:front` | `s1_1486.aig` |
| 8 | 43 | `fam/udiv_search:front` | `s1_1000.aig` |
| 11 | 42 | `fam/udiv_search:front` | `s1_170.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 74.50 · VBS depths 12 · covered 11 · front steps 9 · min depth 9 (118 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 118 | `gpu-smooth-vbs/L9/dmin_sweep` | `dmin_sweep.aig` |
| 10 | 114 | `gpu-smooth-vbs/L9/d10_sweep` | `d10_sweep.aig` |
| 13 | 103 | `fam/gpu3/gpu3/L0/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 98 | `fam/gpu3/gpu3/L0/d14_sweep` | `d14_sweep.aig` |
| 15 | 95 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 18 | 85 | `fam/gpu3/gpu3/L3/d18_polish` | `d18_polish.aig` |
| 20 | 80 | `fam/sweep3/g0/d20_polish` | `ex266_g0-d20_polish_L20_80.aig` |
| 22 | 78 | `fam/sweep3/g0/d22_polish` | `ex266_g0-d22_polish_L22_78.aig` |
| 23 | 76 | `fam/gpu3/gpu3/L5/d23_sweep` | `d23_sweep.aig` |

### ex267

score 81.62 · VBS depths 21 · covered 21 · front steps 20 · min depth 10 (347 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 347 | `gpu-smooth-vbs/L10/d12_sweep` | `d12_sweep.aig` |
| 11 | 303 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 12 | 286 | `gpu-smooth-vbs/L15/d13_sweep` | `d13_sweep.aig` |
| 13 | 234 | `fam/sweep4/ex267_ex267_radix16-pre-arrc2dch_cb2710_T60-sweep4L13-sweep4L13` | `ex267_ex267_ex267_radix16-pre-arrc2dch_cb2710_T60-sweep4L13-sweep4L13.aig` |
| 15 | 216 | `fam/sweep4/ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L15` | `ex267_ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L15.aig` |
| 16 | 213 | `fam/sweep4/ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L16` | `ex267_ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L16.aig` |
| 17 | 196 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 18 | 192 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 19 | 170 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 21 | 168 | `gpu-smooth-plus/L22/plus2_polish` | `plus2_polish.aig` |
| 24 | 163 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 139 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L29` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L29.aig` |
| 31 | 136 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30-sweep4L31` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30-sweep4L31.aig` |
| 32 | 134 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L32` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L32.aig` |
| 33 | 131 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L33` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L33.aig` |
| 34 | 129 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L34` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L34.aig` |
| 35 | 127 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L35` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30_a5fc2b_T60-sweep4L35.aig` |
| 36 | 121 | `fam/sweep4/ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L38` | `ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L38.aig` |
| 38 | 120 | `fam/sweep4/ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30-sweep4L38` | `ex267_ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43_d9bb09_T30-sweep4L38.aig` |
| 40 | 119 | `fam/sweep4/ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43` | `ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L43.aig` |

### ex268

score 79.87 · VBS depths 30 · covered 30 · front steps 19 · min depth 12 (899 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 899 | `gpu-smooth-vbs/L12/d26_sweep` | `d26_sweep.aig` |
| 13 | 613 | `fam/sweep4/ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L13` | `ex268_ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L13.aig` |
| 14 | 598 | `fam/sweep4/ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L14` | `ex268_ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L14.aig` |
| 19 | 387 | `fam/sweep4/ex268_radix16-pre-arrc2_a311a5_T30-sweep4L19` | `ex268_ex268_radix16-pre-arrc2_a311a5_T30-sweep4L19.aig` |
| 21 | 350 | `fam/sweep4/ex268_radix16-pre-arrc2_a311a5_T30-sweep4L21` | `ex268_ex268_radix16-pre-arrc2_a311a5_T30-sweep4L21.aig` |
| 23 | 301 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 27 | 283 | `fam/udiv-gpu:gpu-udiv/s2/dmin_polish` | `dmin_polish.aig` |
| 31 | 261 | `gpu-smooth-plus/L32/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 258 | `fam/sweep4/ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58-sweep4L34` | `ex268_ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58-sweep4L34.aig` |
| 36 | 230 | `fam/sweep4/ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58-sweep4L36` | `ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58-sweep4L36.aig` |
| 38 | 222 | `fam/sweep4/ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58-sweep4L38` | `ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58-sweep4L38.aig` |
| 39 | 210 | `fam/sweep4/ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30-sweep4L39` | `ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30-sweep4L39.aig` |
| 44 | 197 | `fam/sweep4/ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L44` | `ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L44.aig` |
| 45 | 194 | `fam/sweep4/ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L45` | `ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L45.aig` |
| 46 | 192 | `fam/sweep4/ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L46` | `ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L46.aig` |
| 49 | 184 | `fam/sweep4/ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L49` | `ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L49.aig` |
| 51 | 177 | `fam/sweep4/ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L51` | `ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L51.aig` |
| 52 | 176 | `fam/sweep4/ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L52` | `ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L52.aig` |
| 55 | 170 | `fam/sweep4/ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58` | `ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58.aig` |

### ex269

score 89.14 · VBS depths 50 · covered 50 · front steps 24 · min depth 14 (2174 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2174 | `fam/sweep4/ex269_ex269_dmin_polish-sweep4L14-sweep4L14-sweep4L14` | `ex269_ex269_ex269_dmin_polish-sweep4L14-sweep4L14-sweep4L14.aig` |
| 15 | 1666 | `fam/sweep4/ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L15` | `ex269_ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L15.aig` |
| 16 | 1649 | `fam/sweep4/ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L19` | `ex269_ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L19.aig` |
| 22 | 553 | `fam/sweep4/ex269_radix16-pre-arrc2dch_459c10_T60-sweep4L22` | `ex269_ex269_radix16-pre-arrc2dch_459c10_T60-sweep4L22.aig` |
| 25 | 532 | `fam/sweep4/ex269_radix16-pre-arrc2dch_459c10_T60-sweep4L25` | `ex269_ex269_radix16-pre-arrc2dch_459c10_T60-sweep4L25.aig` |
| 27 | 420 | `gpu-smooth-plus/L33/dmin_polish` | `dmin_polish.aig` |
| 29 | 408 | `best/d29_polish` | `d29_polish.aig` |
| 30 | 373 | `gpu-smooth-plus/L28/plus2_polish` | `plus2_polish.aig` |
| 33 | 363 | `gpu-smooth-plus/L28/plus5_sweep` | `plus5_sweep.aig` |
| 37 | 350 | `gpu-smooth-plus/L28/plus10_sweep` | `plus10_sweep.aig` |
| 38 | 346 | `gpu-smooth-plus/L28/plus20_polish` | `plus20_polish.aig` |
| 49 | 336 | `fam/sweep4/ex269_restore-hyb6-bk-area+dch2-sweep4L49` | `ex269_ex269_restore-hyb6-bk-area+dch2-sweep4L49.aig` |
| 50 | 320 | `gpu-smooth-plus/L48/plus2_polish` | `plus2_polish.aig` |
| 52 | 309 | `fam/sweep4/ex269_restore-hyb6-bk-area+dch2-sweep4L52` | `ex269_ex269_restore-hyb6-bk-area+dch2-sweep4L52.aig` |
| 53 | 301 | `small/d53_sweep` | `d53_sweep.aig` |
| 54 | 295 | `small/d54_polish` | `d54_polish.aig` |
| 57 | 290 | `fam/sweep4/ex269_restore-hyb4-sklansky-area+dch2-sweep4L57` | `ex269_ex269_restore-hyb4-sklansky-area+dch2-sweep4L57.aig` |
| 59 | 275 | `gpu-smooth-plus/L59/plus0_polish` | `plus0_polish.aig` |
| 61 | 271 | `gpu-smooth-plus/L59/plus2_polish` | `plus2_polish.aig` |
| 64 | 261 | `gpu-smooth-plus/L59/plus5_polish` | `plus5_polish.aig` |
| 68 | 258 | `gpu-smooth-plus/L59/plus10_sweep` | `plus10_sweep.aig` |
| 70 | 255 | `fam/sweep4/plus2_polish-sweep4L72` | `ex269_plus2_polish-sweep4L72.aig` |
| 74 | 252 | `fam/sweep4/plus5_polish-sweep4L74` | `ex269_plus5_polish-sweep4L74.aig` |
| 75 | 239 | `fam/sweep4/plus5_polish_f2dde7_T60-sweep4L76` | `ex269_plus5_polish_f2dde7_T60-sweep4L76.aig` |

### ex270

score 69.08 · VBS depths 13 · covered 13 · front steps 11 · min depth 9 (409 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 409 | `gpu-smooth-vbs/L9/dmin_sweep` | `dmin_sweep.aig` |
| 10 | 394 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 389 | `gpu-smooth-vbs/L10/d11_polish` | `d11_polish.aig` |
| 13 | 233 | `gpu-mulsq/struct_fold.array.hyb6-bk.area+dch_sopb@13/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 206 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 15 | 196 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 16 | 191 | `gpu-smooth-plus/L16/plus0_polish` | `plus0_polish.aig` |
| 17 | 183 | `fam/gpu3/gpu3/L0/d17_sweep` | `d17_sweep.aig` |
| 18 | 181 | `fam/gpu3/gpu3/L0/d18_sweep` | `d18_sweep.aig` |
| 19 | 179 | `fam/gpu3/gpu3/L0/d19_sweep` | `d19_sweep.aig` |
| 24 | 178 | `small/plus0_polish` | `plus0_polish.aig` |

### ex271

score 81.67 · VBS depths 30 · covered 30 · front steps 18 · min depth 11 (1751 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1751 | `fam/sweep4/ex271_ex271_dmin_polish-sweep4L11-sweep4L11-sweep4L11` | `ex271_ex271_ex271_dmin_polish-sweep4L11-sweep4L11-sweep4L11.aig` |
| 12 | 1531 | `fam/sweep4/ex271_ex271_ex271_dmin_polish-sweep4L11-sweep4L11-sweep4L11_59b203_T60-sweep4L12` | `ex271_ex271_ex271_ex271_dmin_polish-sweep4L11-sweep4L11-sweep4L11_59b203_T60-sweep4L12.aig` |
| 13 | 1530 | `fam/sweep4/ex271_ex271_ex271_dmin_polish-sweep4L11-sweep4L11-sweep4L11_59b203_T60-sweep4L13` | `ex271_ex271_ex271_ex271_dmin_polish-sweep4L11-sweep4L11-sweep4L11_59b203_T60-sweep4L13.aig` |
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

score 75.32 · VBS depths 22 · covered 21 · front steps 21 · min depth 14 (5560 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 5560 | `fam/sweep4/ex272_ex272_ex272_dmin_polish_9a9668_T60_f2485a_T30-sweep4L15_86986e_T60-sweep4L_1ca518_T90-sweep4L14` | `ex272_ex272_ex272_ex272_dmin_polish_9a9668_T60_f2485a_T30-sweep4L15_86986e_T60-sweep4L_1ca518_T90-sweep4L14.aig` |
| 15 | 5552 | `fam/sweep4/ex272_ex272_ex272_dmin_polish_9a9668_T60_f2485a_T30-sweep4L15_86986e_T60-sweep4L_1ca518_T90-sweep4L15` | `ex272_ex272_ex272_ex272_dmin_polish_9a9668_T60_f2485a_T30-sweep4L15_86986e_T60-sweep4L_1ca518_T90-sweep4L15.aig` |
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

score 76.83 · VBS depths 23 · covered 22 · front steps 24 · min depth 16 (22996 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 22996 | `fam/sweep4/ex273_dmin_polish_8cc322_T60-sweep4L16_18136f_T30_ef989a_T60_2da4ca_T60_0dba3a_T90-sweep4L16` | `ex273_ex273_dmin_polish_8cc322_T60-sweep4L16_18136f_T30_ef989a_T60_2da4ca_T60_0dba3a_T90-sweep4L16.aig` |
| 17 | 22961 | `fam/sweep4/ex273_dmin_polish_8cc322_T60-sweep4L16_18136f_T30_ef989a_T60_2da4ca_T60_0dba3a_T90-sweep4L17` | `ex273_ex273_dmin_polish_8cc322_T60-sweep4L16_18136f_T30_ef989a_T60_2da4ca_T60_0dba3a_T90-sweep4L17.aig` |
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

score 83.00 · VBS depths 29 · covered 28 · front steps 28 · min depth 18 (77544 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 77544 | `fam/sweep4/ex274_ex274_ex274_ex274_dmin_polish_58a328_T60-sweep4L18_0fc18e_T30-sweep4L20_55_b9181c_T90-sweep4L18` | `ex274_ex274_ex274_ex274_ex274_dmin_polish_58a328_T60-sweep4L18_0fc18e_T30-sweep4L20_55_b9181c_T90-sweep4L18.aig` |
| 19 | 77374 | `fam/sweep4/ex274_ex274_ex274_ex274_dmin_polish_58a328_T60-sweep4L18_0fc18e_T30-sweep4L20_55_b9181c_T90-sweep4L20` | `ex274_ex274_ex274_ex274_ex274_dmin_polish_58a328_T60-sweep4L18_0fc18e_T30-sweep4L20_55_b9181c_T90-sweep4L20.aig` |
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

score 92.50 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (36 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 36 | `fam/isqrt-polish:base-d6-a38-dg10-s0` | `isqrt-polish-base-d6-a38-dg10-s0.aig` |
| 7 | 34 | `fam/sweep4/ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7` | `ex275_ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7.aig` |

### ex276

score 78.89 · VBS depths 9 · covered 9 · front steps 6 · min depth 8 (100 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 100 | `gpu-fam-plus/L8/plus0_sweep` | `plus0_sweep.aig` |
| 9 | 86 | `fam/isqrt-polish:base-d11-a81-resub6-s6` | `isqrt-polish-base-d11-a81-resub6-s6.aig` |
| 10 | 77 | `fam/sweep4/plus2_sweep_0c93c6_T60-sweep4L10` | `ex276_plus2_sweep_0c93c6_T60-sweep4L10.aig` |
| 11 | 74 | `fam/sweep4/plus2_sweep_0c93c6_T60-sweep4L11` | `ex276_plus2_sweep_0c93c6_T60-sweep4L11.aig` |
| 12 | 73 | `fam/sweep4/plus2_sweep_0c93c6_T60-sweep4L12` | `ex276_plus2_sweep_0c93c6_T60-sweep4L12.aig` |
| 13 | 72 | `fam/sweep4/plus2_sweep_0c93c6_T60-sweep4L13` | `ex276_plus2_sweep_0c93c6_T60-sweep4L13.aig` |

### ex277

score 73.11 · VBS depths 19 · covered 19 · front steps 19 · min depth 10 (236 AND)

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
| 18 | 154 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 19 | 144 | `fam/gpu3/gpu3/L1/d19_polish` | `d19_polish.aig` |
| 20 | 141 | `fam/sweep3/s3/d20_polish` | `ex277_s3-d20_polish_L20_141.aig` |
| 21 | 136 | `fam/gpu3/gpu3/L0/d21_sweep` | `d21_sweep.aig` |
| 22 | 135 | `fam/gpu3/gpu3/L0/d22_sweep` | `d22_sweep.aig` |
| 24 | 131 | `fam/gpu3/gpu3/L5/d24_polish` | `d24_polish.aig` |
| 25 | 127 | `fam/sweep3/g0/d25_polish` | `ex277_g0-d25_polish_L25_127.aig` |
| 26 | 124 | `fam/gpu3/gpu3/L4/d26_sweep` | `d26_sweep.aig` |
| 27 | 122 | `fam/sweep3/g0/d27_polish` | `ex277_g0-d27_polish_L27_122.aig` |
| 28 | 119 | `fam/gpu3/gpu3/L4/d28_sweep` | `d28_sweep.aig` |
| 29 | 118 | `fam/sweep3/g0/d29_polish` | `ex277_g0-d29_polish_L29_118.aig` |

### ex278

score 76.96 · VBS depths 27 · covered 27 · front steps 21 · min depth 11 (645 AND)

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
| 32 | 244 | `fam/sweep4/plus0_polish_91f531_T60-sweep4L32` | `ex278_plus0_polish_91f531_T60-sweep4L32.aig` |
| 33 | 235 | `gpu-smooth-plus/L45/dmin_polish` | `dmin_polish.aig` |
| 35 | 201 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L35` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L35.aig` |
| 37 | 195 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L37` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L37.aig` |
| 38 | 192 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L38` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L38.aig` |
| 39 | 188 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L39` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L39.aig` |
| 40 | 186 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L40` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L40.aig` |
| 41 | 185 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L41` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L41.aig` |
| 43 | 173 | `fam/sweep4/isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L43` | `ex278_isqrt-polish-base-d35-a222-deep-s16_d912f5_T60_6e07b0_T60_a762b4_T60_0a90d0_T90-sweep4L43.aig` |

### ex279

score 80.56 · VBS depths 39 · covered 39 · front steps 33 · min depth 13 (930 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 930 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 895 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 886 | `fam/sweep4/dmin_polish_6bd585_T60_b41b24_T30-sweep4L16` | `ex279_dmin_polish_6bd585_T60_b41b24_T30-sweep4L16.aig` |
| 16 | 874 | `fam/sweep4/ex279_ex279_dmin_polish_6bd585_T60_b41b24_T30-sweep4L16_f40c3d_T60_1a6bbf_T60-sw_9ba0d8_T90-sweep4L16` | `ex279_ex279_ex279_dmin_polish_6bd585_T60_b41b24_T30-sweep4L16_f40c3d_T60_1a6bbf_T60-sw_9ba0d8_T90-sweep4L16.aig` |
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
| 42 | 313 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L42` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L42.aig` |
| 43 | 310 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L43` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L43.aig` |
| 44 | 301 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L44` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L44.aig` |
| 45 | 294 | `small/d45_polish` | `d45_polish.aig` |
| 46 | 290 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L46` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L46.aig` |
| 47 | 279 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L47` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L47.aig` |
| 48 | 272 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L48` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L48.aig` |
| 49 | 271 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L49` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L49.aig` |
| 50 | 268 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L50` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L50.aig` |
| 52 | 260 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L52` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L52.aig` |
| 53 | 258 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L53` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L53.aig` |
| 54 | 257 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L54` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L54.aig` |
| 55 | 252 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L55` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L55.aig` |
| 56 | 250 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L56` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L56.aig` |
| 57 | 247 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L57` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L57.aig` |
| 59 | 245 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L59` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L59.aig` |
| 63 | 242 | `fam/sweep4/plus0_sweep_290e1c_T60-sweep4L63` | `ex279_plus0_sweep_290e1c_T60-sweep4L63.aig` |
| 65 | 238 | `gpu-smooth-plus/L65/plus0_sweep` | `plus0_sweep.aig` |

### ex280

score 68.69 · VBS depths 10 · covered 11 · front steps 12 · min depth 14 (342 AND)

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

score 66.08 · VBS depths 12 · covered 10 · front steps 13 · min depth 14 (469 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 469 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 447 | `gpu-smooth-vbs/L14/d15_polish` | `d15_polish.aig` |
| 16 | 213 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 193 | `gpu-smooth-vbs/L17/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 191 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 19 | 188 | `gpu-smooth-vbs/L17/d20_sweep` | `d20_sweep.aig` |
| 20 | 186 | `gpu-smooth-vbs/L17/d20_polish` | `d20_polish.aig` |
| 21 | 169 | `fam/gpu3/gpu3/L0/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 156 | `gpu-smooth-plus/L28/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 143 | `fam/sweep3/s3/d24_polish` | `ex282_s3-d24_polish_L24_143.aig` |
| 26 | 136 | `fam/sweep3/s3/d26_polish` | `ex282_s3-d26_polish_L26_136.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 68.69 · VBS depths 11 · covered 11 · front steps 13 · min depth 15 (532 AND)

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

score 69.95 · VBS depths 17 · covered 16 · front steps 14 · min depth 16 (731 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 731 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 696 | `gpu-smooth-vbs/L17/d18_polish` | `d18_polish.aig` |
| 18 | 235 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 19 | 228 | `gpu-smooth-plus/L20/dmin_sweep` | `dmin_sweep.aig` |
| 20 | 213 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 21 | 208 | `fam/gpu3/gpu3/L0/d21_sweep` | `d21_sweep.aig` |
| 22 | 193 | `fam/sweep3/s2/dmin_polish` | `ex284_s2-dmin_polish_L22_193.aig` |
| 24 | 183 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 175 | `fam/gpu3/gpu3/L1/d25_polish` | `d25_polish.aig` |
| 26 | 173 | `fam/gpu3/gpu3/L1/d26_polish` | `d26_polish.aig` |
| 28 | 170 | `best/d28_sweep` | `d28_sweep.aig` |
| 30 | 164 | `best/d30_polish` | `d30_polish.aig` |
| 32 | 149 | `gpu-smooth-plus/L33/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 146 | `structured/pp_ripple_ripple_aoi+abca` | `ex284_pp_ripple_ripple_aoi+abca.aig` |

### ex285

score 57.33 · VBS depths 4 · covered 4 · front steps 4 · min depth 12 (189 AND)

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

score 56.20 · VBS depths 4 · covered 3 · front steps 4 · min depth 13 (227 AND)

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

score 85.00 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (370 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 370 | `structured/bf_merged_spec2+abcg` | `ex289_bf_merged_spec2+abcg.aig` |
| 12 | 315 | `fam/sweep4/dmin_sweep-sweep4L12` | `ex289_dmin_sweep-sweep4L12.aig` |
| 13 | 299 | `fam/sweep4/dmin_sweep-sweep4L13` | `ex289_dmin_sweep-sweep4L13.aig` |
| 14 | 267 | `fam/sweep4/ex289_bf_merged_spec1abcds_98d19c_T60-sweep4L14` | `ex289_ex289_bf_merged_spec1abcds_98d19c_T60-sweep4L14.aig` |

### ex290

score 430.75 · VBS depths 4 · covered 3 · front steps 2 · min depth 13 (500 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 500 | `fam/sweep4/ex290_dmin_polish_c3c7b2_T60-sweep4L13_10095f_T30-sweep4L13` | `ex290_ex290_dmin_polish_c3c7b2_T60-sweep4L13_10095f_T30-sweep4L13.aig` |
| 14 | 499 | `fam/sweep4/ex290_dmin_polish_c3c7b2_T60-sweep4L13_10095f_T30-sweep4L16` | `ex290_ex290_dmin_polish_c3c7b2_T60-sweep4L13_10095f_T30-sweep4L16.aig` |

### ex291

score 813.50 · VBS depths 8 · covered 8 · front steps 4 · min depth 13 (594 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 594 | `fam/sweep4/ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13` | `ex291_ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13.aig` |
| 14 | 564 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 560 | `fam/sweep4/plus0_sweep_1ea775_T60-sweep4L15` | `ex291_plus0_sweep_1ea775_T60-sweep4L15.aig` |
| 16 | 559 | `gpu-smooth-plus/L20/plus0_sweep` | `plus0_sweep.aig` |

### ex292

score 956.00 · VBS depths 6 · covered 6 · front steps 3 · min depth 13 (643 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 643 | `fam/sweep4/ex292_rot_barrel_rev_barrel_rev_barrel_revabcg_758c99_T60-sweep4L13` | `ex292_ex292_rot_barrel_rev_barrel_rev_barrel_revabcg_758c99_T60-sweep4L13.aig` |
| 14 | 602 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 599 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex293

score 1049.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 13 (684 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 684 | `fam/sweep4/ex293_ex293_ex293_ex293_rot_barrel_rev_barrel_rev_barrel_rev_425942_T60-sweep4L1_6c38c3_T60-sweep4L13` | `ex293_ex293_ex293_ex293_ex293_rot_barrel_rev_barrel_rev_barrel_rev_425942_T60-sweep4L1_6c38c3_T60-sweep4L13.aig` |
| 14 | 643 | `fam/sweep4/ex293_rot_barrel_rev_barrel_rev_barrel_rev_425942_T60-sweep4L14` | `ex293_ex293_rot_barrel_rev_barrel_rev_barrel_rev_425942_T60-sweep4L14.aig` |

### ex294

score 1249.64 · VBS depths 11 · covered 11 · front steps 3 · min depth 13 (745 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 745 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 686 | `fam/sweep4/ex294_ex294_rot_barrel_rev_barrel_rev_barrel_rev_89d0a0_T60_d3b1d6_T30-sweep4L16_261380_T60-sweep4L14` | `ex294_ex294_ex294_rot_barrel_rev_barrel_rev_barrel_rev_89d0a0_T60_d3b1d6_T30-sweep4L16_261380_T60-sweep4L14.aig` |
| 16 | 685 | `fam/sweep4/ex294_rot_barrel_rev_barrel_rev_barrel_rev_89d0a0_T60_d3b1d6_T30-sweep4L16` | `ex294_ex294_rot_barrel_rev_barrel_rev_barrel_rev_89d0a0_T60_d3b1d6_T30-sweep4L16.aig` |

### ex295

score 74.33 · VBS depths 49 · covered 49 · front steps 26 · min depth 13 (14708 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 14708 | `fam/struct3/balsop` | `ex295_balsop.aig` |
| 14 | 11060 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 8633 | `d15a9039/dmin_polish` | `dmin_polish.aig` |
| 16 | 8291 | `gpu-smooth-vbs/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 8256 | `gpu-smooth-vbs/L23/d17_polish` | `d17_polish.aig` |
| 18 | 8255 | `gpu-smooth-vbs/L23/d45_sweep` | `d45_sweep.aig` |
| 19 | 8254 | `gpu-smooth-vbs/L23/d102_sweep` | `d102_sweep.aig` |
| 21 | 8218 | `gpu-smooth-vbs/L23/d161_polish` | `d161_polish.aig` |
| 22 | 8215 | `gpu-smooth-vbs/L23/d102_polish` | `d102_polish.aig` |
| 54 | 3046 | `fam/struct3/ca-remap-54` | `ex295_ca-remap-54.aig` |
| 55 | 2492 | `fam/struct3/ca-remap-55` | `ex295_ca-remap-55.aig` |
| 56 | 2406 | `fam/struct3/ca-remap-56` | `ex295_ca-remap-56.aig` |
| 57 | 2312 | `fam/struct3/ca-remap-57` | `ex295_ca-remap-57.aig` |
| 63 | 2179 | `structured/ca_first2c+stage7+sopb+abcg` | `ex295_ca_first2c+stage7+sopb+abcg.aig` |
| 65 | 1657 | `gpu-smooth-plus/L65/plus0_polish` | `plus0_polish.aig` |
| 66 | 1478 | `gpu-smooth-plus/L66/dmin_polish` | `dmin_polish.aig` |
| 67 | 1433 | `best/dmin_polish` | `dmin_polish.aig` |
| 68 | 1400 | `gpu-smooth-plus/L72/dmin_polish` | `dmin_polish.aig` |
| 69 | 1383 | `best/plus2_polish` | `plus2_polish.aig` |
| 70 | 1355 | `gpu-smooth-plus/L78/dmin_polish` | `dmin_polish.aig` |
| 72 | 1231 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 73 | 1220 | `fam/gpu2/gpu2/L0/d73_polish` | `d73_polish.aig` |
| 78 | 1182 | `fam/gpu2/gpu2/L0/d78_sweep` | `d78_sweep.aig` |
| 79 | 1176 | `fam/gpu2/gpu2/L0/d79_sweep` | `d79_sweep.aig` |
| 81 | 1159 | `fam/sweep2/ex295_ca_stage3areagabcdsabcds300_T45-sweep2L81` | `ex295_ex295_ca_stage3areagabcdsabcds300_T45-sweep2L81.aig` |
| 84 | 1158 | `structured/ca_stage3+areag+abcds` | `ex295_ca_stage3+areag+abcds.aig` |

### ex296

score 299.94 · VBS depths 7 · covered 16 · front steps 15 · min depth 14 (11939 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11939 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 11934 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 9095 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 18 | 9071 | `fam/gpu3/gpu3/L3/d21_sweep` | `d21_sweep.aig` |
| 20 | 9059 | `fam/gpu3/gpu3/L3/d22_polish` | `d22_polish.aig` |
| 21 | 9047 | `fam/gpu3/gpu3/L3/d27_polish` | `d27_polish.aig` |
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

score 459.40 · VBS depths 16 · covered 25 · front steps 17 · min depth 16 (42056 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 42056 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 41902 | `gpu-smooth-vbs/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 37310 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 36558 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 21 | 36525 | `fam/gpu3/gpu3/L3/d21_polish` | `d21_polish.aig` |
| 22 | 36505 | `fam/gpu3/gpu3/L4/d22_polish` | `d22_polish.aig` |
| 24 | 36500 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 27 | 36486 | `fam/gpu3/gpu3/L4/d34_polish` | `d34_polish.aig` |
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

score 263.11 · VBS depths 46 · covered 45 · front steps 25 · min depth 18 (161354 AND)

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
| 73 | 8760 | `fam/struct3/ca-remap-73` | `ex299_ca-remap-73.aig` |
| 74 | 4736 | `fam/struct3/ca-remap-74` | `ex299_ca-remap-74.aig` |
| 84 | 3481 | `gpu-smooth-plus/L85/dmin_polish` | `dmin_polish.aig` |
| 85 | 3435 | `gpu-smooth-plus/L85/plus0_polish` | `plus0_polish.aig` |
| 87 | 2887 | `gpu-smooth-plus/L87/plus0_polish` | `plus0_polish.aig` |
| 88 | 2736 | `best/plus0_polish` | `plus0_polish.aig` |
| 89 | 2693 | `gpu-smooth-plus/L91/dmin_polish` | `dmin_polish.aig` |
| 90 | 2650 | `best/plus2_polish` | `plus2_polish.aig` |
| 91 | 2542 | `gpu-smooth-plus/L95/dmin_polish` | `dmin_polish.aig` |
| 92 | 2482 | `gpu-smooth-plus/L108/dmin_polish` | `dmin_polish.aig` |
| 95 | 2265 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 96 | 2185 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 97 | 2176 | `fam/gpu2/gpu2/L1/d97_polish` | `d97_polish.aig` |
| 101 | 2122 | `fam/gpu2/gpu2/L1/d101_sweep` | `d101_sweep.aig` |
| 103 | 2098 | `fam/gpu2/gpu2/L1/d103_sweep` | `d103_sweep.aig` |
| 107 | 2062 | `fam/gpu2/gpu2/L0/d107_polish` | `d107_polish.aig` |
| 108 | 2056 | `fam/gpu2/gpu2/L0/d110_sweep` | `d110_sweep.aig` |
