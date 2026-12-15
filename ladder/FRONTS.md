# Verified fronts：每個深度上的最小 AND 與它的來源

本表由實驗目錄的 `scripts/front_report.py` 匯出。每個點都已對原始真值表通過 ABC `&cec`。
執行 `python3 scripts/score_ladder.py` 可用固定的 2,186 個 VBS 深度重算本次分數。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
  第九輪的來源以 `seed9/` 開頭，詳見 [第九輪研究](seed9/README.md)。
  第八輪的來源以 `seed8/` 開頭，詳見 [第八輪研究](seed8/README.md)。
  第七輪的來源以 `seed7/` 開頭，詳見 [第七輪研究](seed7/README.md)。
  第六輪的來源以 `seed6/` 開頭，詳見 [候選紀錄](seed6/README.md)。
  `seed5/gpuN/…` 是第五輪第 N 批 GPU 結果，`seed5/raw/…` 是送入 GPU 前的結果。
  `gpu-*/…` 是 GPU 階段（`polish_compare.py`）的分支，`-dc2/-dg6/-rs` 等後綴是 ABC 後處理。

## 各家族／階段貢獻的前緣點數

| family / stage | front steps |
|---|---:|
| `seed9` | 313 |
| `seed8` | 224 |
| `gpu-smooth-plus` | 169 |
| `seed7` | 138 |
| `gpu4` | 122 |
| `gpu3` | 90 |
| `gpu-smooth-vbs` | 79 |
| `sweep3` | 49 |
| `sweep4` | 39 |
| `seed5` | 37 |
| `small` | 33 |
| `best` | 28 |
| `seed6` | 23 |
| `gpu2` | 21 |
| `struct2` | 14 |
| `structured` | 11 |
| `gpu-mulsq` | 6 |
| `gpu-fam-plus` | 5 |
| `intarith` | 4 |
| `isqrt-polish` | 4 |
| `udiv-gpu` | 2 |
| `d23a114431` | 1 |
| `gpu-fam-vbs6` | 1 |

## 逐題前緣

### ex200

score 77.41 · VBS depths 54 · covered 54 · front steps 16 · min depth 13 (3859 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3859 | `seed8/gpu/stripe/stripe/5bal+abc/dmin_polish` | `dmin_polish.aig` |
| 14 | 3827 | `seed8/gpu/stripe/stripe/5bal+abc/d14_polish` | `d14_polish.aig` |
| 29 | 2159 | `seed9/gpu/romcuts/romcuts/q16r5fast+abcb/dmin_polish` | `dmin_polish.aig` |
| 30 | 2107 | `seed9/gpu/romcuts/romcuts/q16r5fast+abcb/d30_polish` | `d30_polish.aig` |
| 32 | 2104 | `seed9/abc/romcuts/romcuts/q16r2+abcb` | `ex200-16-2-0-0-b.aig` |
| 34 | 1756 | `seed9/gpu/recover/recover/L34/dmin_polish` | `dmin_polish.aig` |
| 35 | 1738 | `seed9/gpu/recover/recover/L34/d35_polish` | `d35_polish.aig` |
| 37 | 1717 | `seed9/gpu/paircuts/paircuts/q15r2l3/dmin_polish` | `dmin_polish.aig` |
| 38 | 1569 | `seed9/gpu/paircuts/paircuts/q15r2l3/d38_polish` | `d38_polish.aig` |
| 41 | 1447 | `seed7/hybrid/wide/remap/L41` | `ex200_l41.aig` |
| 46 | 1437 | `seed7/hybrid/wide/remap/L46` | `ex200_l46.aig` |
| 47 | 1398 | `seed9/gpu/paircuts/paircuts/q15r2l3/d47_polish` | `d47_polish.aig` |
| 49 | 1356 | `seed5/gpu1/fit/d49_polish` | `d49_polish.aig` |
| 56 | 1334 | `seed5/gpu1/fit/d56_polish` | `d56_polish.aig` |
| 63 | 1315 | `seed5/gpu1/fit/d63_polish` | `d63_polish.aig` |
| 70 | 1301 | `seed5/gpu1/fit/d70_polish` | `d70_polish.aig` |

### ex201

score 79.50 · VBS depths 32 · covered 32 · front steps 27 · min depth 12 (1801 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1801 | `seed7/gpu/wide/remap/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1771 | `seed7/gpu/wide/remap/L12/d13_polish` | `d13_polish.aig` |
| 18 | 1768 | `seed7/gpu/wide/remap/L12/d48_polish` | `d48_polish.aig` |
| 20 | 1116 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 1010 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 901 | `seed7/hybrid/wide/remap/L22` | `ex201_l22.aig` |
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

score 78.17 · VBS depths 40 · covered 40 · front steps 18 · min depth 13 (3950 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3950 | `seed8/gpu/stripe/stripe/5bal+abc/dmin_polish` | `dmin_polish.aig` |
| 14 | 3930 | `seed8/gpu/stripe/stripe/5bal+abc/d14_polish` | `d14_polish.aig` |
| 17 | 3912 | `seed8/gpu/stripe/stripe/5bal+abc/d41_polish` | `d41_polish.aig` |
| 18 | 3909 | `seed8/gpu/stripe/stripe/5bal+abc/d56_polish` | `d56_polish.aig` |
| 29 | 2344 | `seed9/gpu/romcuts/romcuts/q16r5fast+abcb/dmin_polish` | `dmin_polish.aig` |
| 31 | 2343 | `seed9/gpu/romcuts/romcuts/q16r5fast+abcb/d57_sweep` | `d57_sweep.aig` |
| 32 | 2269 | `seed9/gpu/romcuts/romcuts/q16r5fast+abcb/d32_polish` | `d32_polish.aig` |
| 34 | 2257 | `seed9/abc/romcuts/romcuts/q17r2+abcb` | `ex202-17-2-0-0-b.aig` |
| 36 | 1799 | `seed9/gpu/recover/recover/L36/dmin_polish` | `dmin_polish.aig` |
| 38 | 1641 | `seed9/gpu/paircuts/paircuts/q14r2l4/dmin_polish` | `dmin_polish.aig` |
| 39 | 1575 | `seed9/gpu/paircuts/paircuts/q14r2l4/d39_polish` | `d39_polish.aig` |
| 47 | 1458 | `seed9/gpu/recover/recover/L36/d47_polish` | `d47_polish.aig` |
| 52 | 1454 | `seed9/gpu/recover/recover/L36/d67_sweep` | `d67_sweep.aig` |
| 53 | 1438 | `seed9/gpu/recover/recover/L36/d60_sweep` | `d60_sweep.aig` |
| 55 | 1335 | `seed5/gpu1/fit/d55_polish` | `d55_polish.aig` |
| 62 | 1332 | `seed5/gpu1/fit/d62_polish` | `d62_polish.aig` |
| 69 | 1317 | `seed5/gpu1/fit/d69_polish` | `d69_polish.aig` |
| 78 | 1309 | `seed5/gpu1/fit/d78_polish` | `d78_polish.aig` |

### ex203

score 94.04 · VBS depths 50 · covered 50 · front steps 19 · min depth 15 (5415 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5415 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 5142 | `seed8/hybrid/cone-beam/cone-beam/w20-l16` | `ex203_beam20_l16.aig` |
| 17 | 4297 | `seed9/hybrid/recover/recover/L17` | `ex203_L17.aig` |
| 18 | 4214 | `seed7/gpu/wide/remap/L17/d18_polish` | `d18_polish.aig` |
| 19 | 4001 | `seed8/gpu/critical/critical/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 3965 | `seed8/gpu/critical/critical/L19/d20_polish` | `d20_polish.aig` |
| 25 | 3518 | `seed9/hybrid/recover/recover/L25` | `ex203_L25.aig` |
| 26 | 3217 | `seed9/hybrid/recover/recover/L26` | `ex203_L26.aig` |
| 27 | 1775 | `seed9/gpu/recover/recover/L27/dmin_polish` | `dmin_polish.aig` |
| 28 | 1654 | `seed9/hybrid/recover/recover/L28` | `ex203_L28.aig` |
| 30 | 1477 | `seed8/gpu/remap/remap/L30/dmin_polish` | `dmin_polish.aig` |
| 31 | 1432 | `seed8/gpu/remap/remap/L30/d31_polish` | `d31_polish.aig` |
| 42 | 1404 | `seed9/gpu/recover/recover/L27/d42_polish` | `d42_polish.aig` |
| 44 | 1367 | `seed8/gpu/remap/remap/L30/d44_polish` | `d44_polish.aig` |
| 53 | 1355 | `seed8/gpu/remap/remap/L30/d53_polish` | `d53_polish.aig` |
| 59 | 1352 | `seed8/gpu/remap/remap/L30/d68_polish` | `d68_polish.aig` |
| 64 | 1347 | `seed8/gpu/remap/remap/L30/d90_polish` | `d90_polish.aig` |
| 84 | 1339 | `seed6/gpu/A-free-Q/A-free-Q/add-fx-mux-q16+dch/d84_polish` | `d84_polish.aig` |
| 90 | 1310 | `seed6/gpu/A-free-Q/A-free-Q/add-fx-mux-q16+dch/d90_polish` | `d90_polish.aig` |

### ex204

score 86.41 · VBS depths 29 · covered 29 · front steps 25 · min depth 13 (1328 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1328 | `seed8/gpu/remap/remap/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1319 | `seed8/gpu/remap/remap/L13/d14_polish` | `d14_polish.aig` |
| 15 | 1213 | `seed9/hybrid/recover/recover/L15` | `ex204_L15.aig` |
| 16 | 1140 | `seed8/gpu/remap/remap/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 1136 | `seed8/gpu/remap/remap/L16/d17_polish` | `d17_polish.aig` |
| 18 | 1083 | `seed8/gpu/critical/critical/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 1078 | `seed8/gpu/critical/critical/L18/d19_polish` | `d19_polish.aig` |
| 21 | 783 | `seed8/gpu/logtwo-mix/logtwo/mix-s3c2+abcdeep/dmin_polish` | `dmin_polish.aig` |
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

score 83.78 · VBS depths 46 · covered 46 · front steps 17 · min depth 15 (5309 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5309 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 4848 | `seed8/gpu/critical/critical/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 4694 | `seed8/gpu/critical/critical/L16/d17_polish` | `d17_polish.aig` |
| 18 | 4663 | `seed7/gpu/wide/remap/L17/d18_polish` | `d18_polish.aig` |
| 19 | 4646 | `seed7/hybrid/wide/remap/L20` | `ex205_l20.aig` |
| 21 | 4599 | `gpu-smooth-vbs/L28/d21_polish` | `d21_polish.aig` |
| 22 | 4586 | `gpu-smooth-vbs/L28/d22_polish` | `d22_polish.aig` |
| 24 | 4580 | `gpu-smooth-vbs/L28/d24_polish` | `d24_polish.aig` |
| 26 | 3165 | `seed8/hybrid/remap/remap/L26` | `ex205_l26.aig` |
| 28 | 1575 | `seed8/gpu/remap/remap/L28/dmin_polish` | `dmin_polish.aig` |
| 29 | 1513 | `seed8/gpu/remap/remap/L28/d29_polish` | `d29_polish.aig` |
| 30 | 1454 | `seed8/gpu/remap/remap/L29/d30_polish` | `d30_polish.aig` |
| 38 | 1362 | `seed8/gpu/remap/remap/L28/d38_polish` | `d38_polish.aig` |
| 39 | 1360 | `seed8/gpu/remap/remap/L29/d39_polish` | `d39_polish.aig` |
| 46 | 1347 | `seed8/gpu/remap/remap/L28/d46_polish` | `d46_polish.aig` |
| 50 | 1343 | `seed8/gpu/remap/remap/L29/d70_polish` | `d70_polish.aig` |
| 56 | 1340 | `seed8/gpu/remap/remap/L28/d60_polish` | `d60_polish.aig` |

### ex206

score 188.43 · VBS depths 37 · covered 37 · front steps 17 · min depth 16 (34076 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 34076 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 33480 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 31590 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 31377 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 21 | 31271 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 22 | 30968 | `gpu-smooth-plus/L29/dmin_polish` | `dmin_polish.aig` |
| 27 | 30939 | `gpu-smooth-plus/L29/plus0_polish` | `plus0_polish.aig` |
| 31 | 30930 | `gpu-smooth-plus/L29/plus20_polish` | `plus20_polish.aig` |
| 67 | 23380 | `seed6/gpu/range-table/rrtab/dmin_polish` | `dmin_polish.aig` |
| 73 | 5099 | `seed9/gpu/slidealign/slidealign/b3c5f/dmin_polish` | `dmin_polish.aig` |
| 77 | 4693 | `seed9/gpu/slidealign/slidealign/b3c5/dmin_polish` | `dmin_polish.aig` |
| 104 | 4512 | `seed9/gpu/slidealign/slidealign/b3c5f/d305_sweep` | `d305_sweep.aig` |
| 105 | 4294 | `seed9/gpu/slidealign/slidealign/b3c5/d358_sweep` | `d358_sweep.aig` |
| 106 | 4274 | `seed9/gpu/slidealign/slidealign/b3c5/d248_sweep` | `d248_sweep.aig` |
| 108 | 4266 | `seed9/gpu/slidealign/slidealign/b3c5/d305_sweep` | `d305_sweep.aig` |
| 117 | 4179 | `seed9/gpu/slidealign/slidealign/b3c5/d358_polish` | `d358_polish.aig` |
| 123 | 4145 | `seed9/gpu/slidealign/slidealign/b3c5/d327_polish` | `d327_polish.aig` |

### ex207

score 153.92 · VBS depths 49 · covered 49 · front steps 17 · min depth 16 (38361 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 38361 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 37425 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 20 | 34395 | `seed7/gpu/wide/remap/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 34274 | `seed7/gpu/wide/remap/L20/d21_polish` | `d21_polish.aig` |
| 22 | 34263 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 26 | 34219 | `seed7/gpu/wide/remap/L20/d334_polish` | `d334_polish.aig` |
| 29 | 34205 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 31 | 34194 | `gpu-smooth-plus/L30/plus2_polish` | `plus2_polish.aig` |
| 69 | 23666 | `seed6/gpu/range-table/rrtab/dmin_polish` | `dmin_polish.aig` |
| 75 | 5792 | `seed9/gpu/slidealign/slidealign/b3c5f/dmin_polish` | `dmin_polish.aig` |
| 80 | 5278 | `seed9/gpu/slidealign/slidealign/b3c5+abcdc/dmin_polish` | `dmin_polish.aig` |
| 94 | 5220 | `seed9/gpu/slidealign/slidealign/b3c5f/d95_sweep` | `d95_sweep.aig` |
| 95 | 4969 | `seed9/gpu/slidealign/slidealign/b3c5+abcdc/d95_polish` | `d95_polish.aig` |
| 119 | 4923 | `seed9/gpu/slidealign/slidealign/b3c5+abcdc/d184_sweep` | `d184_sweep.aig` |
| 120 | 4917 | `seed9/gpu/slidealign/slidealign/b3c5+abcdc/d334_sweep` | `d334_sweep.aig` |
| 128 | 4870 | `seed9/gpu/slidealign/slidealign/b3c5+abcdc/d130_polish` | `d130_polish.aig` |
| 132 | 4864 | `seed9/gpu/slidealign/slidealign/b3c5+abcdc/d334_polish` | `d334_polish.aig` |

### ex208

score 88.00 · VBS depths 8 · covered 8 · front steps 7 · min depth 12 (2118 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2118 | `seed8/gpu/cone-beam/cone-beam/w20-l12/dmin_polish` | `dmin_polish.aig` |
| 13 | 2065 | `seed9/hybrid/cone-beam/cone-beam/w20-l13` | `ex208_beam20_l13.aig` |
| 26 | 2040 | `seed8/gpu/phase/phase/q15r8staticdirectfast+abcdep/d26_polish` | `d26_polish.aig` |
| 31 | 2022 | `seed9/prior/previous/previous/seed8L31` | `ex208-dir8+abcdep.aig` |
| 34 | 1688 | `seed9/prior/previous/previous/seed8L34` | `dmin_polish.aig` |
| 67 | 1620 | `seed9/prior/previous/previous/seed8L67` | `ex208-fast+abcsyn.aig` |
| 68 | 1607 | `seed9/prior/previous/previous/seed8L68` | `ph15-9-7+abcsyn.aig` |

### ex209

score 86.78 · VBS depths 23 · covered 23 · front steps 13 · min depth 11 (645 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 645 | `seed9/gpu/recover/recover/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 636 | `seed9/gpu/recover/recover/L11/d17_sweep` | `d17_sweep.aig` |
| 15 | 629 | `seed9/gpu/recover/recover/L11/d17_polish` | `d17_polish.aig` |
| 16 | 545 | `seed8/hybrid/remap/remap/L16` | `ex209_l16.aig` |
| 17 | 524 | `seed8/hybrid/remap/remap/L17` | `ex209_l17.aig` |
| 18 | 485 | `seed8/gpu/gate/gate8/2mux+abcitr12/dmin_polish` | `dmin_polish.aig` |
| 19 | 480 | `seed8/gpu/gate/gate8/2mux+abcitr12/d19_polish` | `d19_polish.aig` |
| 23 | 461 | `seed8/gpu/gate/gate8/2mux+abcitr12/d23_polish` | `d23_polish.aig` |
| 27 | 456 | `seed9/hybrid/recover/recover/L27` | `ex209_L27.aig` |
| 29 | 455 | `seed8/gpu/gate/gate8/2mux+abcitr12/d30_polish` | `d30_polish.aig` |
| 30 | 454 | `seed8/gpu/gate/gate8/2mux+abcitr30/d30_polish` | `d30_polish.aig` |
| 31 | 452 | `seed8/gpu/gate/gate8/2mux+abcitr30/d43_polish` | `d43_polish.aig` |
| 32 | 450 | `seed8/gpu/gate/gate8/2mux+abcitr12/d43_polish` | `d43_polish.aig` |

### ex210

score 81.83 · VBS depths 6 · covered 6 · front steps 5 · min depth 13 (2427 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2427 | `seed8/gpu/stripe/stripe/5bal+abc/dmin_polish` | `dmin_polish.aig` |
| 14 | 2407 | `seed8/gpu/stripe/stripe/5bal+abc/d14_polish` | `d14_polish.aig` |
| 15 | 2397 | `seed8/gpu/stripe/stripe/5bal+abc/d15_polish` | `d15_polish.aig` |
| 23 | 2358 | `seed9/prior/previous/previous/seed8L23` | `dmin_polish.aig` |
| 47 | 2301 | `seed9/prior/previous/previous/seed8L47` | `ex210_local2mux_itr30.aig` |

### ex211

score 82.50 · VBS depths 12 · covered 12 · front steps 12 · min depth 8 (292 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 292 | `seed7/gpu/wide/remap/L8/dmin_polish` | `dmin_polish.aig` |
| 9 | 274 | `seed7/hybrid/wide/remap/L9` | `ex211_l9.aig` |
| 10 | 273 | `gpu-smooth-vbs/L12/d10_polish` | `d10_polish.aig` |
| 11 | 261 | `fam/sweep4/ex211_ex211_pow_bip25m-sop-parsg_c76383_T60-sweep4L11-sweep4L11` | `ex211_ex211_ex211_pow_bip25m-sop-parsg_c76383_T60-sweep4L11-sweep4L11.aig` |
| 12 | 226 | `seed8/hybrid/critical/critical/L12` | `ex211_l12.aig` |
| 13 | 209 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 14 | 205 | `fam/gpu4/s0/d14_polish` | `d14_polish.aig` |
| 15 | 201 | `fam/gpu4/s2/d15_sweep` | `d15_sweep.aig` |
| 16 | 194 | `fam/gpu4/s2/d16_polish` | `d16_polish.aig` |
| 19 | 190 | `fam/gpu4/s1/d19_polish` | `d19_polish.aig` |
| 21 | 189 | `fam/sweep4/ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L24` | `ex211_ex211_pow_bip23m-sop-sersyn_553d97_T60-sweep4L24.aig` |
| 23 | 186 | `fam/gpu4/s1/d24_polish` | `d24_polish.aig` |

### ex212

score 78.38 · VBS depths 16 · covered 16 · front steps 12 · min depth 8 (340 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 340 | `seed7/gpu/wide/remap/L8/dmin_polish` | `dmin_polish.aig` |
| 9 | 330 | `seed7/gpu/wide/remap/L8/d9_polish` | `d9_polish.aig` |
| 10 | 302 | `gpu-smooth-vbs/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 290 | `seed6/hybrid/output-beam/cone-beam/w5-l11` | `ex212_beam5_l11.aig` |
| 13 | 214 | `seed8/gpu/critical/critical/L13/dmin_polish` | `dmin_polish.aig` |
| 15 | 197 | `seed8/gpu/critical/critical/L13/d15_polish` | `d15_polish.aig` |
| 17 | 194 | `seed8/gpu/critical/critical/L13/d17_polish` | `d17_polish.aig` |
| 20 | 187 | `seed8/gpu/critical/critical/L13/d20_polish` | `d20_polish.aig` |
| 22 | 186 | `seed8/gpu/critical/critical/L13/d36_sweep` | `d36_sweep.aig` |
| 24 | 184 | `seed8/gpu/critical/critical/L13/d36_polish` | `d36_polish.aig` |
| 27 | 181 | `fam/sweep3/ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL32` | `ex212_ex212_ex212_g0-d36_polish_L35_185_T120-sweepL32_T120-sweepL32.aig` |
| 28 | 180 | `fam/sweep3/g0/d32_polish` | `ex212_g0-d32_polish_L28_180.aig` |

### ex213

score 73.79 · VBS depths 14 · covered 14 · front steps 12 · min depth 9 (375 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 375 | `seed7/hybrid/wide/remap/L9` | `ex213_l9.aig` |
| 10 | 338 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 11 | 332 | `gpu-smooth-vbs/L10/d17_sweep` | `d17_sweep.aig` |
| 12 | 260 | `seed7/gpu/wide/remap/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 241 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 237 | `fam/sweep3/s3/dmin_polish` | `ex213_s3-dmin_polish_L14_237.aig` |
| 15 | 233 | `seed6/gpu/pwl/pwl4s1+abcdg/d15_polish` | `d15_polish.aig` |
| 16 | 213 | `fam/gpu3/gpu3/L2/dmin_polish` | `dmin_polish.aig` |
| 17 | 207 | `fam/gpu3/gpu3/L5/d17_polish` | `d17_polish.aig` |
| 18 | 203 | `fam/gpu3/gpu3/L3/d18_sweep` | `d18_sweep.aig` |
| 21 | 196 | `fam/sweep3/g0/d21_polish` | `ex213_g0-d21_polish_L21_196.aig` |
| 23 | 192 | `fam/gpu3/gpu3/L4/d23_sweep` | `d23_sweep.aig` |

### ex214

score 72.07 · VBS depths 15 · covered 14 · front steps 13 · min depth 9 (318 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 318 | `seed8/gpu/critical/critical/L9/dmin_polish` | `dmin_polish.aig` |
| 10 | 312 | `seed8/gpu/critical/critical/L9/d10_polish` | `d10_polish.aig` |
| 12 | 308 | `seed8/gpu/critical/critical/L9/d16_sweep` | `d16_sweep.aig` |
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

score 88.91 · VBS depths 22 · covered 22 · front steps 13 · min depth 9 (452 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 452 | `gpu-smooth-vbs/L9/dmin_polish` | `dmin_polish.aig` |
| 10 | 388 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 11 | 373 | `seed7/hybrid/wide/remap/L11` | `ex215_l11.aig` |
| 12 | 290 | `seed8/gpu/critical/critical/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 274 | `seed7/gpu/wide/remap/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 252 | `fam/gpu4/s2/dmin_polish` | `dmin_polish.aig` |
| 16 | 246 | `seed7/gpu/wide/remap/L13/d20_sweep` | `d20_sweep.aig` |
| 17 | 234 | `fam/gpu4/s0/d17_polish` | `d17_polish.aig` |
| 18 | 230 | `fam/gpu4/s0/d18_polish` | `d18_polish.aig` |
| 20 | 227 | `fam/gpu4/s0/d20_polish` | `d20_polish.aig` |
| 22 | 224 | `fam/gpu4/s0/d22_polish` | `d22_polish.aig` |
| 24 | 223 | `fam/gpu4/s1/d25_polish` | `d25_polish.aig` |
| 25 | 221 | `fam/gpu4/s0/d25_polish` | `d25_polish.aig` |

### ex216

score 66.83 · VBS depths 12 · covered 11 · front steps 9 · min depth 9 (387 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 387 | `seed8/gpu/cube-rows/cube/rows3p0152346+abcT6/dmin_polish` | `dmin_polish.aig` |
| 10 | 375 | `seed8/gpu/cube-rows/cube/rows3p0152346+abcT6/d10_polish` | `d10_polish.aig` |
| 12 | 372 | `seed8/gpu/cube-rows/cube/rows3p0152346+abcT6/d12_polish` | `d12_polish.aig` |
| 13 | 370 | `seed8/gpu/cube-rows/cube/rows3p0152346+abcT6/d21_polish` | `d21_polish.aig` |
| 14 | 358 | `fam/gpu3/gpu3/L0/d14_polish` | `d14_polish.aig` |
| 15 | 325 | `seed8/gpu/cube-pool/cube/pool31+abcH/dmin_polish` | `dmin_polish.aig` |
| 21 | 321 | `seed8/gpu/cube-pool/cube/pool31+abcH/d21_polish` | `d21_polish.aig` |
| 24 | 314 | `seed8/gpu/cube-pool/cube/pool31+abcH/d24_polish` | `d24_polish.aig` |
| 27 | 313 | `seed8/gpu/cube-pool/cube/pool31+abcH/d27_polish` | `d27_polish.aig` |

### ex217

score 87.14 · VBS depths 22 · covered 22 · front steps 13 · min depth 11 (452 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 452 | `seed8/gpu/remap/remap/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 444 | `seed8/gpu/root3-fused/root3/fused372f1+abcR/d12_polish` | `d12_polish.aig` |
| 16 | 442 | `seed8/gpu/root3-fused/root3/fused372f1+abcC/d17_polish` | `d17_polish.aig` |
| 17 | 439 | `seed8/gpu/root3-fused/root3/fused372f1+abcC/d41_polish` | `d41_polish.aig` |
| 19 | 407 | `seed9/abc/deep/deep/d12s23+abca` | `d12_s23_a.aig` |
| 21 | 403 | `seed9/abc/deep/deep/d22s1+abcb` | `d22_s1_b.aig` |
| 22 | 332 | `seed9/gpu/deep/deep/d22s23+abcb/dmin_polish` | `dmin_polish.aig` |
| 23 | 329 | `seed9/gpu/deep/deep/d22s23+abcb/d23_polish` | `d23_polish.aig` |
| 25 | 319 | `fam/sweep3/g0/dmin_polish` | `ex217_g0-dmin_polish_L25_319.aig` |
| 32 | 306 | `seed9/gpu/deep/deep/d22s23+abcb/d42_sweep` | `d42_sweep.aig` |
| 33 | 296 | `seed9/abc/deep/deep/d22s1+abca` | `d22_s1_a.aig` |
| 36 | 289 | `fam/gpu3/gpu3/L2/d38_sweep` | `d38_sweep.aig` |
| 40 | 288 | `seed9/gpu/deep/deep/d25s1+abca/d42_polish` | `d42_polish.aig` |

### ex218

score 72.11 · VBS depths 18 · covered 17 · front steps 9 · min depth 9 (450 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 450 | `seed7/hybrid/wide/remap/L9` | `ex218_l9.aig` |
| 10 | 400 | `seed8/gpu/cube-rows/cube/rows3+abcT4/dmin_polish` | `dmin_polish.aig` |
| 11 | 378 | `seed8/gpu/critical/critical/L13/dmin_polish` | `dmin_polish.aig` |
| 12 | 371 | `seed8/gpu/critical/critical/L13/d12_polish` | `d12_polish.aig` |
| 14 | 349 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 15 | 332 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 16 | 326 | `fam/gpu3/gpu3/L3/d16_polish` | `d16_polish.aig` |
| 18 | 325 | `fam/gpu3/gpu3/L0/d18_polish` | `d18_polish.aig` |
| 20 | 321 | `fam/gpu3/gpu3/L3/d20_polish` | `d20_polish.aig` |

### ex219

score 78.18 · VBS depths 22 · covered 22 · front steps 13 · min depth 11 (478 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 478 | `seed8/gpu/remap/remap/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 464 | `seed8/gpu/remap/remap/L11/d12_polish` | `d12_polish.aig` |
| 14 | 461 | `seed8/gpu/root3-fused/root3/fused372f1+abcR/d24_polish` | `d24_polish.aig` |
| 15 | 458 | `seed8/gpu/root3-fused/root3/fused372f1+abcR/d97_polish` | `d97_polish.aig` |
| 17 | 455 | `seed7/gpu/wide/remap/L16/d17_polish` | `d17_polish.aig` |
| 18 | 447 | `fam/gpu3/gpu3/L1/dmin_sweep` | `dmin_sweep.aig` |
| 20 | 432 | `fam/gpu3/gpu3/L2/d20_polish` | `d20_polish.aig` |
| 21 | 429 | `fam/gpu3/gpu3/L1/d22_sweep` | `d22_sweep.aig` |
| 22 | 422 | `fam/gpu3/gpu3/L4/d22_polish` | `d22_polish.aig` |
| 23 | 420 | `fam/gpu3/gpu3/L0/d23_polish` | `d23_polish.aig` |
| 24 | 415 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 29 | 414 | `fam/sweep3/g0/d37_polish` | `ex219_g0-d37_polish_L29_414.aig` |
| 32 | 413 | `fam/sweep3/g1/d97_polish` | `ex219_g1-d97_polish_L32_413.aig` |

### ex220

score 90.58 · VBS depths 40 · covered 40 · front steps 17 · min depth 16 (13448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13448 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex220_beam20_l16.aig` |
| 18 | 12019 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 11772 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11604 | `seed7/hybrid/wide/remap/L20` | `ex220_l20.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 46 | 5184 | `seed5/gpu2/fit-tdm/dmin_polish` | `dmin_polish.aig` |
| 48 | 4978 | `seed5/gpu3/halfexp-q21_deep60/dmin_polish` | `dmin_polish.aig` |
| 56 | 3220 | `seed5/gpu6/linear-i6-p8-arrc0/dmin_polish` | `dmin_polish.aig` |
| 62 | 2982 | `seed7/hybrid/wide/remap/L63` | `ex220_l63.aig` |
| 74 | 2780 | `seed5/gpu6/linear-i6-p8-arrc0/d74_polish` | `d74_polish.aig` |
| 97 | 2759 | `seed9/hybrid/cone-beam/cone-beam/w20-l97` | `ex220_beam20_l97.aig` |
| 98 | 2744 | `seed5/gpu6/linear-i6-p8-arrc0/d98_polish` | `d98_polish.aig` |
| 122 | 2724 | `seed9/hybrid/cone-beam/cone-beam/w20-l122` | `ex220_beam20_l122.aig` |
| 123 | 2712 | `seed5/gpu6/linear-i6-p8-ripple/d203_sweep` | `d203_sweep.aig` |
| 130 | 2672 | `seed5/gpu6/linear-i6-p8-ripple/d203_polish` | `d203_polish.aig` |

### ex221

score 94.37 · VBS depths 54 · covered 54 · front steps 19 · min depth 15 (9742 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9742 | `seed9/hybrid/cone-beam/cone-beam/w20-l15` | `ex221_beam20_l15.aig` |
| 16 | 8542 | `seed8/gpu/cone-beam/cone-beam/w20-l16/dmin_polish` | `dmin_polish.aig` |
| 17 | 7332 | `seed7/gpu/wide/remap/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 7119 | `seed7/gpu/wide/remap/L17/d18_polish` | `d18_polish.aig` |
| 19 | 7072 | `seed7/hybrid/wide/remap/L19` | `ex221_l19.aig` |
| 20 | 6945 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 6925 | `gpu-smooth-vbs/L21/d21_polish` | `d21_polish.aig` |
| 25 | 6031 | `gpu-smooth-vbs/L25/dmin_polish` | `dmin_polish.aig` |
| 27 | 4368 | `gpu-smooth-vbs/L27/dmin_polish` | `dmin_polish.aig` |
| 28 | 4050 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 30 | 4017 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 32 | 2687 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 35 | 2657 | `fam/gpu2/gpu2/L4/dmin_polish` | `dmin_polish.aig` |
| 42 | 1987 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/dmin_polish` | `dmin_polish.aig` |
| 45 | 1891 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d45_polish` | `d45_polish.aig` |
| 55 | 1804 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d110_sweep` | `d110_sweep.aig` |
| 60 | 1802 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d64_sweep` | `d64_sweep.aig` |
| 61 | 1777 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d110_polish` | `d110_polish.aig` |
| 63 | 1765 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d241_polish` | `d241_polish.aig` |

### ex222

score 96.35 · VBS depths 43 · covered 43 · front steps 26 · min depth 16 (13299 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13299 | `seed8/gpu/cone-beam/cone-beam/w20-l16/dmin_polish` | `dmin_polish.aig` |
| 17 | 13262 | `seed8/gpu/cone-beam/cone-beam/w20-l16/d17_polish` | `d17_polish.aig` |
| 18 | 11156 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10791 | `seed7/hybrid/wide/remap/L19` | `ex222_l19.aig` |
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
| 47 | 5393 | `seed5/gpu2/fit-tdm/dmin_polish` | `dmin_polish.aig` |
| 50 | 5229 | `seed5/gpu3/halfexp-q21_deep60/dmin_polish` | `dmin_polish.aig` |
| 58 | 3525 | `seed5/gpu6/linear-i7-p8-ripple/dmin_polish` | `dmin_polish.aig` |
| 59 | 3433 | `seed5/gpu6/linear-i7-p8-arrc0/dmin_polish` | `dmin_polish.aig` |
| 72 | 3065 | `seed5/gpu6/linear-i7-p8-arrc0/d72_polish` | `d72_polish.aig` |
| 82 | 2995 | `seed5/gpu6/linear-i7-p8-arrc0/d82_polish` | `d82_polish.aig` |
| 92 | 2985 | `seed5/gpu6/linear-i7-p8-arrc0/d297_sweep` | `d297_sweep.aig` |
| 101 | 2955 | `seed6/hybrid/output-beam/cone-beam/w5-l101` | `ex222_beam5_l101.aig` |
| 102 | 2942 | `seed5/gpu6/linear-i7-p8-arrc0/d102_polish` | `d102_polish.aig` |
| 109 | 2928 | `seed5/gpu6/linear-i7-p8-arrc0/d297_polish` | `d297_polish.aig` |
| 124 | 2918 | `seed5/gpu6/linear-i7-p8-ripple/d297_sweep` | `d297_sweep.aig` |
| 130 | 2868 | `seed5/gpu6/linear-i7-p8-ripple/d297_polish` | `d297_polish.aig` |

### ex223

score 136.24 · VBS depths 37 · covered 37 · front steps 15 · min depth 16 (15627 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15627 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex223_beam20_l16.aig` |
| 17 | 12599 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 11086 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10697 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 3251 | `seed9/hybrid/recover/recover/L27` | `ex223_L27.aig` |
| 28 | 3195 | `seed8/hybrid/remap/remap/L28` | `ex223_l28.aig` |
| 29 | 2824 | `seed8/gpu/remap/remap/L35/dmin_polish` | `dmin_polish.aig` |
| 33 | 2709 | `seed8/gpu/log-split/interval/m1q17b3h5r0sklansky4+abcb/dmin_polish` | `dmin_polish.aig` |
| 34 | 2681 | `seed8/gpu/log-split/interval/m1q17b3h5r0sklansky4+abcb/d34_polish` | `d34_polish.aig` |
| 40 | 2622 | `seed8/gpu/log-split/interval/m1q17b3h5r0sklansky4+abcb/d40_polish` | `d40_polish.aig` |
| 53 | 2571 | `seed8/gpu/log-split/interval/m1q17b3h5r0sklansky4+abcb/d53_polish` | `d53_polish.aig` |
| 70 | 2559 | `seed8/gpu/log-split/interval/m1q17b3h5r0sklansky4+abcb/d89_polish` | `d89_polish.aig` |

### ex224

score 107.66 · VBS depths 29 · covered 29 · front steps 9 · min depth 15 (8436 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8436 | `seed8/gpu/stripe/stripe/7bal+abc/dmin_polish` | `dmin_polish.aig` |
| 16 | 5498 | `seed8/gpu/logtwo-direct/logtwo/direct-s3c2+abcsub2/dmin_polish` | `dmin_polish.aig` |
| 17 | 5468 | `seed8/gpu/logtwo-direct/logtwo/direct-s3c2+abcsub2/d17_polish` | `d17_polish.aig` |
| 19 | 3920 | `seed9/hybrid/recover/recover/L19` | `ex224_L19.aig` |
| 20 | 3890 | `seed8/hybrid/remap/remap/L20` | `ex224_l20.aig` |
| 22 | 3581 | `seed9/hybrid/recover/recover/L22` | `ex224_L22.aig` |
| 24 | 2248 | `seed8/gpu/remap/remap/L25/dmin_polish` | `dmin_polish.aig` |
| 30 | 2247 | `seed8/gpu/remap/remap/L25/d30_polish` | `d30_polish.aig` |
| 35 | 2232 | `seed8/gpu/logtwo-mix/logtwo/mix-s3c2+abcdeep/d64_polish` | `d64_polish.aig` |

### ex225

score 102.84 · VBS depths 37 · covered 37 · front steps 12 · min depth 16 (15709 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15709 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex225_beam20_l16.aig` |
| 17 | 13548 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 13546 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d18_polish` | `d18_polish.aig` |
| 22 | 13527 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d33_polish` | `d33_polish.aig` |
| 28 | 4518 | `seed8/gpu/log-full/interval/m0q19b0h4r0arr0/dmin_polish` | `dmin_polish.aig` |
| 29 | 2830 | `seed8/gpu/remap/remap/L33/dmin_polish` | `dmin_polish.aig` |
| 33 | 2682 | `seed8/gpu/remap/remap/L33/d33_polish` | `d33_polish.aig` |
| 34 | 2675 | `seed8/gpu/log-split/interval/m1q19b3h5r0sklansky4+abcb/d34_polish` | `d34_polish.aig` |
| 41 | 2661 | `seed8/gpu/log-split/interval/m1q19b3h5r0sklansky4+abcb/d42_sweep` | `d42_sweep.aig` |
| 42 | 2603 | `seed8/gpu/log-split/interval/m1q19b3h5r0sklansky4+abcb/d42_polish` | `d42_polish.aig` |
| 49 | 2584 | `seed8/gpu/log-split/interval/m1q19b3h5r0sklansky4+abcb/d49_polish` | `d49_polish.aig` |
| 65 | 2572 | `seed8/gpu/log-split/interval/m1q19b3h5r0sklansky4+abcb/d71_polish` | `d71_polish.aig` |

### ex226

score 125.94 · VBS depths 67 · covered 67 · front steps 19 · min depth 16 (35783 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 35783 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 35606 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 33566 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 33268 | `seed7/hybrid/wide/remap/L20` | `ex226_l20.aig` |
| 21 | 33076 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 25 | 32956 | `fam/gpu2/gpu2/L0/d25_polish` | `d25_polish.aig` |
| 27 | 32952 | `fam/gpu2/gpu2/L0/d300_polish` | `d300_polish.aig` |
| 28 | 32937 | `fam/gpu2/gpu2/L0/d154_polish` | `d154_polish.aig` |
| 29 | 32934 | `fam/gpu2/gpu2/L0/d283_polish` | `d283_polish.aig` |
| 67 | 15773 | `seed6/gpu/range-table/rrtab/dmin_polish` | `dmin_polish.aig` |
| 68 | 7517 | `seed9/gpu/csdtrim/csdtrim/g24d5f/dmin_polish` | `dmin_polish.aig` |
| 70 | 6531 | `seed9/gpu/csdalign/csdalign/g25c5+abcdc/dmin_polish` | `dmin_polish.aig` |
| 107 | 6126 | `seed9/abc/csdalign/csdalign/g25c5+abcdc` | `ex226-csdalign-g25c5.dc.aig` |
| 109 | 6103 | `seed9/abc/csdalign/csdalign/g25c6+abcdc` | `ex226-csdalign-g25c6.dc.aig` |
| 117 | 5916 | `seed9/gpu/csdalign/csdalign/g25c5+abcdc/d431_sweep` | `d431_sweep.aig` |
| 118 | 5909 | `seed9/gpu/csdalign/csdalign/g25c5+abcdc/d188_sweep` | `d188_sweep.aig` |
| 119 | 5907 | `seed9/gpu/csdalign/csdalign/g25c5+abcdc/d154_sweep` | `d154_sweep.aig` |
| 138 | 5810 | `seed9/gpu/csdalign/csdalign/g25c5+abcdc/d188_polish` | `d188_polish.aig` |
| 139 | 5788 | `seed9/gpu/csdalign/csdalign/g25c5+abcdc/d154_polish` | `d154_polish.aig` |

### ex227

score 137.08 · VBS depths 51 · covered 51 · front steps 15 · min depth 16 (41635 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41635 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 41377 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 39974 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 39626 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 27 | 39356 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 39346 | `gpu-smooth-plus/L28/plus10_polish` | `plus10_polish.aig` |
| 68 | 17935 | `seed6/gpu/range-table/rrtab/dmin_polish` | `dmin_polish.aig` |
| 69 | 9640 | `seed9/gpu/csdtrim/csdtrim/g24d5f/dmin_polish` | `dmin_polish.aig` |
| 71 | 7978 | `seed9/gpu/csdalign/csdalign/g25c5/dmin_polish` | `dmin_polish.aig` |
| 101 | 7430 | `seed9/gpu/csdalign/csdalign/g25c5/d124_sweep` | `d124_sweep.aig` |
| 106 | 7416 | `seed9/gpu/csdalign/csdalign/g25c5/d333_sweep` | `d333_sweep.aig` |
| 110 | 7266 | `seed9/gpu/csdalign/csdalign/g25c5/d110_polish` | `d110_polish.aig` |
| 123 | 7247 | `seed9/gpu/csdalign/csdalign/g25c5/d154_polish` | `d154_polish.aig` |
| 129 | 7184 | `seed9/gpu/csdalign/csdalign/g25c5/d236_polish` | `d236_polish.aig` |

### ex228

score 93.43 · VBS depths 21 · covered 21 · front steps 15 · min depth 14 (7782 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 7782 | `seed9/hybrid/cone-beam/cone-beam/w20-l14` | `ex228_beam20_l14.aig` |
| 15 | 7172 | `seed8/hybrid/cone-beam/cone-beam/w20-l15` | `ex228_beam20_l15.aig` |
| 16 | 7155 | `seed8/hybrid/cone-beam/cone-beam/w20-l16` | `ex228_beam20_l16.aig` |
| 19 | 7121 | `seed8/hybrid/cone-beam/cone-beam/w20-l20` | `ex228_beam20_l20.aig` |
| 22 | 7044 | `seed8/gpu/critical/critical/L22/dmin_polish` | `dmin_polish.aig` |
| 23 | 6964 | `seed8/gpu/critical/critical/L23/dmin_polish` | `dmin_polish.aig` |
| 24 | 6921 | `seed8/gpu/critical/critical/L23/d24_polish` | `d24_polish.aig` |
| 27 | 6877 | `seed8/gpu/critical/critical/L23/d27_polish` | `d27_polish.aig` |
| 30 | 3863 | `seed8/gpu/remap/remap/L30/dmin_polish` | `dmin_polish.aig` |
| 31 | 3812 | `seed8/gpu/remap/remap/L30/d31_polish` | `d31_polish.aig` |
| 32 | 3698 | `seed8/gpu/remap/remap/L39/dmin_polish` | `dmin_polish.aig` |
| 33 | 3655 | `seed8/gpu/remap/remap/L39/d33_polish` | `d33_polish.aig` |
| 34 | 3651 | `seed8/gpu/remap/remap/L39/d34_polish` | `d34_polish.aig` |
| 35 | 3643 | `seed8/gpu/remap/remap/L39/d35_polish` | `d35_polish.aig` |
| 37 | 3620 | `seed8/gpu/remap/remap/L39/d37_polish` | `d37_polish.aig` |

### ex229

score 90.13 · VBS depths 23 · covered 23 · front steps 16 · min depth 14 (4074 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 4074 | `seed8/gpu/cone-beam/cone-beam/w20-l14/dmin_polish` | `dmin_polish.aig` |
| 15 | 4032 | `seed8/gpu/cone-beam/cone-beam/w20-l14/d15_polish` | `d15_polish.aig` |
| 19 | 4030 | `seed8/gpu/cone-beam/cone-beam/w20-l14/d21_polish` | `d21_polish.aig` |
| 21 | 2761 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 22 | 2632 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 23 | 2572 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 24 | 2562 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 26 | 2508 | `seed9/hybrid/cone-beam/cone-beam/w20-l26` | `ex229_beam20_l26.aig` |
| 29 | 2495 | `seed9/hybrid/cone-beam/cone-beam/w20-l29` | `ex229_beam20_l29.aig` |
| 30 | 2449 | `seed9/hybrid/cone-beam/cone-beam/w20-l30` | `ex229_beam20_l30.aig` |
| 31 | 2062 | `seed8/gpu/remap/remap/L64/dmin_polish` | `dmin_polish.aig` |
| 32 | 2036 | `seed8/gpu/remap/remap/L64/d32_polish` | `d32_polish.aig` |
| 36 | 1989 | `seed8/gpu/remap/remap/L64/d36_polish` | `d36_polish.aig` |
| 38 | 1971 | `seed8/gpu/remap/remap/L64/d38_polish` | `d38_polish.aig` |
| 41 | 1955 | `seed8/gpu/remap/remap/L36/d41_polish` | `d41_polish.aig` |
| 45 | 1952 | `seed8/gpu/remap/remap/L36/d64_polish` | `d64_polish.aig` |

### ex230

score 99.24 · VBS depths 17 · covered 17 · front steps 15 · min depth 15 (8723 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8723 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 8678 | `seed8/gpu/cone-beam/cone-beam/w20-l15/d16_polish` | `d16_polish.aig` |
| 17 | 7562 | `seed7/gpu/wide/remap/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 7328 | `seed7/gpu/wide/remap/L17/d18_polish` | `d18_polish.aig` |
| 19 | 7143 | `fam/gpu3/gpu3/L1/dmin_polish` | `dmin_polish.aig` |
| 20 | 7068 | `fam/gpu3/gpu3/L1/d20_polish` | `d20_polish.aig` |
| 24 | 7015 | `fam/sweep3/ex230_ex230_g0-d30_polish_L29_7070_T120-sweepL28_T120-sweepL28` | `ex230_ex230_ex230_g0-d30_polish_L29_7070_T120-sweepL28_T120-sweepL28.aig` |
| 25 | 7003 | `fam/gpu3/gpu3/L5/d43_sweep` | `d43_sweep.aig` |
| 27 | 6957 | `seed8/gpu/shift/shift/3mux+abcdc2/dmin_polish` | `dmin_polish.aig` |
| 28 | 6864 | `seed8/hybrid/cone-beam/cone-beam/w20-l28` | `ex230_beam20_l28.aig` |
| 30 | 6750 | `seed8/hybrid/cone-beam/cone-beam/w20-l30` | `ex230_beam20_l30.aig` |
| 33 | 4980 | `seed8/gpu/remap/remap/L37/dmin_polish` | `dmin_polish.aig` |
| 34 | 4844 | `seed8/gpu/remap/remap/L40/dmin_polish` | `dmin_polish.aig` |
| 37 | 4791 | `seed8/gpu/remap/remap/L40/d37_polish` | `d37_polish.aig` |
| 39 | 4748 | `seed8/gpu/remap/remap/L40/d39_polish` | `d39_polish.aig` |

### ex231

score 106.33 · VBS depths 9 · covered 9 · front steps 13 · min depth 12 (1666 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1666 | `fam/sweep4/ex231_ex231_ex231_ex231_dmin_polish-sweep4L12_71b449_T30-sweep4L12-sweep4L12_c3a01e_T60-sweep4L12-sweep4L12` | `ex231_ex231_ex231_ex231_ex231_dmin_polish-sweep4L12_71b449_T30-sweep4L12-sweep4L12_c3a01e_T60-sweep4L12-sweep4L12.aig` |
| 13 | 1519 | `fam/sweep4/ex231_ex231_pow_deep-sop-sersg_d39891_T60-sweep4L14_1cffdf_T60-sweep4L14` | `ex231_ex231_ex231_pow_deep-sop-sersg_d39891_T60-sweep4L14_1cffdf_T60-sweep4L14.aig` |
| 14 | 1372 | `seed6/gpu/output-beam/beam/cone-beam/w5-l15/dmin_polish` | `dmin_polish.aig` |
| 15 | 1134 | `seed8/gpu/critical/critical/L15/dmin_polish` | `dmin_polish.aig` |
| 17 | 888 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 18 | 878 | `gpu-smooth-plus/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 844 | `gpu-smooth-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 699 | `fam/gpu4/s0/d20_polish` | `d20_polish.aig` |
| 24 | 656 | `fam/gpu4/s0/d24_polish` | `d24_polish.aig` |
| 29 | 651 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |
| 30 | 609 | `seed9/gpu/rows/rows/b5p6d3c0+abcfraig/dmin_polish` | `dmin_polish.aig` |
| 34 | 581 | `seed9/gpu/rows/rows/b5p6d3c0+abcfraig/d34_polish` | `d34_polish.aig` |
| 41 | 577 | `seed9/abc/rows/rows/b5p6d3c0+abcfraig` | `ex231_b5630z.aig` |

### ex232

score 83.95 · VBS depths 19 · covered 19 · front steps 15 · min depth 12 (1839 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1839 | `fam/sweep4/ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T60-sweep4L12-sweep4L12` | `ex232_ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T60-sweep4L12-sweep4L12.aig` |
| 13 | 1826 | `fam/sweep4/ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T_e7bb87_T90-sweep4L13` | `ex232_ex232_ex232_ex232_dmin_polish-sweep4L12_34a02c_T30_7abac1_T60-sweep4L12_0126a1_T_e7bb87_T90-sweep4L13.aig` |
| 14 | 1657 | `fam/sweep4/ex232_pow_mux-sop-sersg_729213_T60-sweep4L14` | `ex232_ex232_pow_mux-sop-sersg_729213_T60-sweep4L14.aig` |
| 16 | 1323 | `seed7/hybrid/wide/remap/L16` | `ex232_l16.aig` |
| 17 | 810 | `seed8/gpu/critical/critical/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 773 | `seed8/gpu/critical/critical/L17/d19_polish` | `d19_polish.aig` |
| 21 | 526 | `seed7/gpu/wide/remap/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 503 | `seed7/gpu/wide/remap/L21/d22_polish` | `d22_polish.aig` |
| 24 | 483 | `fam/gpu4/s2/d24_polish` | `d24_polish.aig` |
| 25 | 470 | `fam/gpu4/s0/d25_polish` | `d25_polish.aig` |
| 27 | 463 | `fam/gpu4/s0/d27_polish` | `d27_polish.aig` |
| 28 | 461 | `fam/gpu4/s0/d28_polish` | `d28_polish.aig` |
| 30 | 455 | `seed7/gpu/wide/remap/L21/d30_polish` | `d30_polish.aig` |
| 34 | 450 | `fam/gpu4/s2/d34_polish` | `d34_polish.aig` |
| 35 | 448 | `fam/gpu4/s0/d45_polish` | `d45_polish.aig` |

### ex233

score 84.22 · VBS depths 37 · covered 37 · front steps 21 · min depth 13 (2199 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2199 | `seed7/gpu/wide/remap/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 2177 | `seed7/gpu/wide/remap/L13/d14_polish` | `d14_polish.aig` |
| 15 | 2130 | `seed8/hybrid/critical/critical/L15` | `ex233_l15.aig` |
| 16 | 816 | `seed8/gpu/critical/critical/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 807 | `fam/gpu4/s2/dmin_polish` | `dmin_polish.aig` |
| 18 | 790 | `fam/gpu4/s0/dmin_polish` | `dmin_polish.aig` |
| 19 | 783 | `fam/gpu4/s0/d19_polish` | `d19_polish.aig` |
| 20 | 776 | `fam/gpu4/s0/d20_polish` | `d20_polish.aig` |
| 23 | 771 | `fam/gpu4/s1/d23_polish` | `d23_polish.aig` |
| 24 | 765 | `fam/gpu4/s0/d24_polish` | `d24_polish.aig` |
| 25 | 762 | `fam/gpu4/s1/d25_polish` | `d25_polish.aig` |
| 27 | 759 | `fam/gpu4/s2/d27_polish` | `d27_polish.aig` |
| 28 | 756 | `seed7/hybrid/wide/remap/L28` | `ex233_l28.aig` |
| 43 | 722 | `seed9/gpu/rows/rows/b5p7d3c0/d103_sweep` | `d103_sweep.aig` |
| 44 | 719 | `seed9/abc/rows/rows/b5p7d3c0+abcarea` | `ex233_b5730a.aig` |
| 45 | 700 | `seed9/gpu/rows/rows/b6p8d3c0+abcfraig/d103_sweep` | `d103_sweep.aig` |
| 50 | 693 | `seed9/gpu/rows/rows/b6p8d3c0+abcfraig/d103_polish` | `d103_polish.aig` |
| 99 | 672 | `seed6/gpu/isqrt/isqrt+abcarea/d99_polish` | `d99_polish.aig` |
| 104 | 658 | `seed6/gpu/isqrt/isqrt+abcarea/d104_polish` | `d104_polish.aig` |
| 120 | 638 | `seed6/gpu/isqrt/isqrt+abcarea/d128_sweep` | `d128_sweep.aig` |
| 125 | 612 | `seed6/gpu/isqrt/isqrt+abcarea/d128_polish` | `d128_polish.aig` |

### ex234

score 83.10 · VBS depths 20 · covered 20 · front steps 17 · min depth 12 (2147 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2147 | `gpu-smooth-vbs/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 1963 | `seed8/hybrid/critical/critical/L13` | `ex234_l13.aig` |
| 15 | 1660 | `seed7/hybrid/wide/remap/L15` | `ex234_l15.aig` |
| 16 | 1602 | `seed8/hybrid/critical/critical/L16` | `ex234_l16.aig` |
| 18 | 1247 | `gpu-smooth-plus/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 1041 | `seed8/gpu/critical/critical/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 1026 | `seed8/gpu/critical/critical/L19/d20_polish` | `d20_polish.aig` |
| 21 | 1016 | `fam/gpu3/gpu3/L0/d21_polish` | `d21_polish.aig` |
| 22 | 942 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 23 | 926 | `fam/gpu3/gpu3/L2/d23_polish` | `d23_polish.aig` |
| 27 | 912 | `fam/gpu3/gpu3/L4/d27_polish` | `d27_polish.aig` |
| 28 | 907 | `fam/gpu3/gpu3/L4/d28_polish` | `d28_polish.aig` |
| 29 | 736 | `seed9/gpu/rows/rows/b4p4d2c0+abcfraig/dmin_polish` | `dmin_polish.aig` |
| 31 | 710 | `seed9/gpu/rows/rows/b4p4d2c0+abcfraig/d31_polish` | `d31_polish.aig` |
| 39 | 684 | `seed9/gpu/rows/rows/b4p4d2c0+abcfraig/d46_sweep` | `d46_sweep.aig` |
| 41 | 681 | `seed9/gpu/rows/rows/b4p4d2c0+abcfraig/d41_polish` | `d41_polish.aig` |
| 43 | 680 | `seed9/gpu/rows/rows/b4p4d2c0+abcfraig/d55_polish` | `d55_polish.aig` |

### ex235

score 94.00 · VBS depths 16 · covered 16 · front steps 15 · min depth 13 (2119 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2119 | `seed7/gpu/wide/remap/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 2077 | `seed7/gpu/wide/remap/L13/d14_polish` | `d14_polish.aig` |
| 15 | 1780 | `seed7/hybrid/wide/remap/L15` | `ex235_l15.aig` |
| 18 | 1213 | `seed7/hybrid/wide/remap/L18` | `ex235_l18.aig` |
| 20 | 964 | `seed8/gpu/critical/critical/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 942 | `seed8/gpu/critical/critical/L20/d21_polish` | `d21_polish.aig` |
| 27 | 916 | `fam/gpu4/s0/d27_polish` | `d27_polish.aig` |
| 28 | 841 | `seed9/gpu/rows/rows/b5p6d3c0+abcarea/dmin_polish` | `dmin_polish.aig` |
| 29 | 808 | `seed9/gpu/rows/rows/b5p7d3c0+abcfraig/dmin_polish` | `dmin_polish.aig` |
| 30 | 793 | `seed9/gpu/rows/rows/b5p6d3c0+abcarea/d30_polish` | `d30_polish.aig` |
| 31 | 788 | `seed9/gpu/rows/rows/b5p7d3c0+abcfraig/d31_polish` | `d31_polish.aig` |
| 33 | 784 | `seed9/gpu/rows/rows/b5p7d3c0+abcfraig/d33_polish` | `d33_polish.aig` |
| 34 | 770 | `seed9/gpu/rows/rows/b5p7d3c0+abcfraig/d34_polish` | `d34_polish.aig` |
| 44 | 764 | `seed9/gpu/rows/rows/b5p7d3c0+abcfraig/d59_sweep` | `d59_sweep.aig` |
| 47 | 753 | `seed9/gpu/rows/rows/b5p7d3c0+abcfraig/d59_polish` | `d59_polish.aig` |

### ex236

score 86.30 · VBS depths 27 · covered 27 · front steps 11 · min depth 12 (1301 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1301 | `seed8/gpu/cone-beam/cone-beam/w20-l12/d21_sweep` | `d21_sweep.aig` |
| 13 | 1293 | `seed8/gpu/cone-beam/cone-beam/w20-l12/d13_polish` | `d13_polish.aig` |
| 16 | 1285 | `seed8/gpu/cone-beam/cone-beam/w20-l12/d47_polish` | `d47_polish.aig` |
| 18 | 965 | `seed8/gpu/remap/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 19 | 910 | `seed8/gpu/remap/remap/L25/dmin_polish` | `dmin_polish.aig` |
| 20 | 892 | `seed8/gpu/cube-pool/cube/pool31--shallow+abcN7/d20_polish` | `d20_polish.aig` |
| 27 | 866 | `seed8/gpu/cube-pool/cube/pool31--shallow+abcN7/d27_polish` | `d27_polish.aig` |
| 31 | 864 | `seed8/gpu/cube-pool/cube/pool31--shallow+abcN7/d35_sweep` | `d35_sweep.aig` |
| 35 | 858 | `seed8/gpu/cube-pool/cube/pool31--shallow+abcN7/d35_polish` | `d35_polish.aig` |
| 36 | 857 | `seed8/gpu/cube-pool/cube/pool31--shallow+abcN7/d76_polish` | `d76_polish.aig` |
| 37 | 856 | `seed8/gpu/cube-pool/cube/pool31--shallow+abcN7/d49_polish` | `d49_polish.aig` |

### ex237

score 85.04 · VBS depths 27 · covered 27 · front steps 22 · min depth 14 (3369 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3369 | `seed7/gpu/wide/remap/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 3352 | `seed7/gpu/wide/remap/L14/d15_polish` | `d15_polish.aig` |
| 16 | 3346 | `seed7/hybrid/wide/remap/L16` | `ex237_l16.aig` |
| 17 | 2204 | `seed8/gpu/critical/critical/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 1175 | `seed8/gpu/critical/critical/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 1112 | `seed8/gpu/cone-beam/cone-beam/w20-l21/dmin_polish` | `dmin_polish.aig` |
| 21 | 1089 | `seed8/gpu/cone-beam/cone-beam/w20-l21/d21_polish` | `d21_polish.aig` |
| 22 | 1076 | `fam/gpu3/gpu3/L5/d22_polish` | `d22_polish.aig` |
| 23 | 1070 | `fam/gpu3/gpu3/L5/d23_polish` | `d23_polish.aig` |
| 24 | 1067 | `fam/gpu3/gpu3/L0/d24_polish` | `d24_polish.aig` |
| 25 | 1060 | `fam/gpu3/gpu3/L1/d25_polish` | `d25_polish.aig` |
| 26 | 1053 | `seed8/gpu/cone-beam/cone-beam/w20-l21/d26_polish` | `d26_polish.aig` |
| 31 | 1050 | `fam/gpu3/gpu3/L2/d31_polish` | `d31_polish.aig` |
| 32 | 1049 | `fam/gpu3/gpu3/L2/d32_polish` | `d32_polish.aig` |
| 33 | 1013 | `seed8/gpu/remap/remap/L33/dmin_polish` | `dmin_polish.aig` |
| 34 | 1003 | `seed8/gpu/remap/remap/L33/d34_polish` | `d34_polish.aig` |
| 36 | 948 | `seed8/gpu/remap/remap/L33/d36_polish` | `d36_polish.aig` |
| 40 | 887 | `seed8/gpu/remap/remap/L33/d40_polish` | `d40_polish.aig` |
| 48 | 867 | `seed8/gpu/remap/remap/L33/d54_sweep` | `d54_sweep.aig` |
| 49 | 866 | `seed8/gpu/remap/remap/L33/d62_sweep` | `d62_sweep.aig` |
| 50 | 860 | `seed8/gpu/remap/remap/L33/d54_polish` | `d54_polish.aig` |
| 54 | 847 | `seed8/gpu/root3-pw/root3/reuse694f0+abcB/d54_polish` | `d54_polish.aig` |

### ex238

score 94.45 · VBS depths 20 · covered 20 · front steps 8 · min depth 12 (1555 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1555 | `seed8/gpu/cube-rows/cube/rows3--shallow+abcG/dmin_polish` | `dmin_polish.aig` |
| 13 | 1372 | `seed8/hybrid/remap/remap/L13` | `ex238_l13.aig` |
| 14 | 1361 | `seed8/gpu/cube-rows/cube/rows3+abcZ3/d14_polish` | `d14_polish.aig` |
| 18 | 1077 | `seed8/gpu/remap/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 1027 | `seed8/gpu/cube-pool/cube/pool31+abcN7/dmin_polish` | `dmin_polish.aig` |
| 20 | 1007 | `seed8/gpu/cube-pool/cube/pool31+abcN7/d20_polish` | `d20_polish.aig` |
| 24 | 982 | `seed8/gpu/cube-pool/cube/pool31+abcN7/d24_polish` | `d24_polish.aig` |
| 30 | 972 | `seed8/gpu/cube-pool/cube/pool31+abcN7/d30_polish` | `d30_polish.aig` |

### ex239

score 80.73 · VBS depths 15 · covered 15 · front steps 17 · min depth 14 (3531 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3531 | `seed7/hybrid/wide/remap/L14` | `ex239_l14.aig` |
| 15 | 3499 | `seed7/hybrid/wide/remap/L15` | `ex239_l15.aig` |
| 16 | 3267 | `seed8/hybrid/critical/critical/L16` | `ex239_l16.aig` |
| 17 | 3035 | `seed8/hybrid/critical/critical/L17` | `ex239_l17.aig` |
| 18 | 1896 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 1404 | `seed8/gpu/critical/critical/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 1376 | `seed8/gpu/critical/critical/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 1356 | `seed8/gpu/critical/critical/L20/d21_polish` | `d21_polish.aig` |
| 22 | 1350 | `seed7/hybrid/wide/remap/L22` | `ex239_l22.aig` |
| 23 | 1335 | `seed8/gpu/critical/critical/L20/d23_polish` | `d23_polish.aig` |
| 26 | 1324 | `fam/gpu3/gpu3/L3/d26_polish` | `d26_polish.aig` |
| 27 | 1319 | `fam/gpu3/gpu3/L5/d27_polish` | `d27_polish.aig` |
| 29 | 1318 | `fam/gpu3/gpu3/L3/d29_polish` | `d29_polish.aig` |
| 30 | 1317 | `fam/sweep3/g0/d30_polish` | `ex239_g0-d30_polish_L30_1317.aig` |
| 32 | 1081 | `seed9/prior/previous/previous/seed8L32` | `dmin_polish.aig` |
| 51 | 986 | `seed9/prior/previous/previous/seed8L51` | `ex239_reuse583f0_abcB.aig` |
| 52 | 971 | `seed9/prior/previous/previous/seed8L52` | `ex239_reuse683f0_abcB.aig` |

### ex240

score 79.22 · VBS depths 32 · covered 32 · front steps 25 · min depth 14 (1578 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1578 | `seed9/hybrid/recover/recover/L14` | `ex240_L14.aig` |
| 15 | 1515 | `seed7/gpu/wide/remap/L14/d15_polish` | `d15_polish.aig` |
| 16 | 1478 | `fam/gpu3/gpu3/L1/d16_polish` | `d16_polish.aig` |
| 17 | 1472 | `fam/gpu3/gpu3/L1/d17_polish` | `d17_polish.aig` |
| 19 | 1367 | `seed9/abc/roundmerge/roundmerge/sortfusecol+abcsyn` | `ex240sortfusecol-syn.aig` |
| 20 | 1045 | `seed9/gpu/roundmerge/roundmerge/sortfusecol+abcbal/dmin_polish` | `dmin_polish.aig` |
| 21 | 1008 | `seed9/gpu/roundmerge/roundmerge/sortfusecol+abcmfs/dmin_polish` | `dmin_polish.aig` |
| 24 | 943 | `seed9/gpu/roundmerge/roundmerge/sortfusecol+abcmfs/d24_polish` | `d24_polish.aig` |
| 27 | 668 | `seed9/hybrid/recover/recover/L27` | `ex240_L27.aig` |
| 28 | 404 | `seed9/gpu/recover/recover/L28/dmin_polish` | `dmin_polish.aig` |
| 29 | 398 | `seed9/gpu/recover/recover/L28/d29_polish` | `d29_polish.aig` |
| 30 | 363 | `seed8/gpu/critical/critical/L30/dmin_polish` | `dmin_polish.aig` |
| 31 | 356 | `seed8/gpu/critical/critical/L30/d31_polish` | `d31_polish.aig` |
| 33 | 335 | `fam/gpu3/gpu3/L3/dmin_polish` | `dmin_polish.aig` |
| 34 | 325 | `seed9/gpu/recover/recover/L28/d34_polish` | `d34_polish.aig` |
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

score 86.00 · VBS depths 15 · covered 15 · front steps 11 · min depth 12 (964 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 964 | `seed7/hybrid/wide/remap/L12` | `ex241_l12.aig` |
| 13 | 946 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 943 | `gpu-smooth-vbs/L13/d14_polish` | `d14_polish.aig` |
| 15 | 363 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 265 | `seed9/gpu/recover/recover/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 254 | `seed8/gpu/critical/critical/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 246 | `seed8/gpu/critical/critical/L17/d18_polish` | `d18_polish.aig` |
| 19 | 240 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 232 | `seed8/gpu/critical/critical/L17/d22_polish` | `d22_polish.aig` |
| 24 | 228 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 26 | 221 | `fam/sweep3/g1/d27_sweep` | `ex241_g1-d27_sweep_L26_221.aig` |

### ex242

score 84.73 · VBS depths 15 · covered 15 · front steps 13 · min depth 12 (696 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 696 | `seed7/gpu/wide/remap/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 674 | `seed7/gpu/wide/remap/L12/d13_polish` | `d13_polish.aig` |
| 15 | 673 | `fam/sweep4/ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L15` | `ex242_ex242_ex242_ex242_ex242_dmin_polish_b0e65a_T60-sweep4L13_ecd2f5_T30-sweep4L13_96_63e960_T90-sweep4L15.aig` |
| 16 | 336 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 306 | `gpu-smooth-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 297 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 19 | 287 | `seed7/hybrid/wide/remap/L19` | `ex242_l19.aig` |
| 20 | 269 | `fam/gpu4/s2/d20_sweep` | `d20_sweep.aig` |
| 22 | 261 | `fam/gpu4/s2/d22_polish` | `d22_polish.aig` |
| 23 | 249 | `fam/gpu4/s2/d23_polish` | `d23_polish.aig` |
| 24 | 246 | `fam/gpu4/s2/d24_polish` | `d24_polish.aig` |
| 25 | 243 | `fam/gpu4/s2/d25_polish` | `d25_polish.aig` |
| 36 | 240 | `fam/gpu4/s0/d38_sweep` | `d38_sweep.aig` |

### ex243

score 148.21 · VBS depths 78 · covered 78 · front steps 32 · min depth 14 (2414 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2414 | `fam/sweep4/ex243_ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14-sweep4L14-sweep4L14` | `ex243_ex243_ex243_ex243_ex243_dmin_polish-sweep4L14-sweep4L14-sweep4L14-sweep4L14-sweep4L14.aig` |
| 15 | 2088 | `seed9/gpu/matrix/matrix/pair+abcdc/dmin_polish` | `dmin_polish.aig` |
| 16 | 1459 | `seed9/gpu/arc/arc/pair-short-8+abcres/dmin_polish` | `dmin_polish.aig` |
| 17 | 1182 | `seed9/gpu/ridge/ridge/pair-short-mod+abcres/dmin_polish` | `dmin_polish.aig` |
| 18 | 1130 | `seed9/abc/orbit/orbit/pair+abcres` | `orbit-pair+res.aig` |
| 19 | 977 | `seed9/gpu/orbit/orbit/pair+abcdc/dmin_polish` | `dmin_polish.aig` |
| 20 | 969 | `seed9/gpu/orbit/orbit/pair+abcdc/d20_polish` | `d20_polish.aig` |
| 24 | 966 | `seed9/gpu/orbit/orbit/pair+abcdc/d107_polish` | `d107_polish.aig` |
| 48 | 878 | `gpu-smooth-plus/L54/dmin_polish` | `dmin_polish.aig` |
| 53 | 865 | `gpu-smooth-plus/L48/plus5_polish` | `plus5_polish.aig` |
| 54 | 809 | `gpu-smooth-plus/L54/plus0_polish` | `plus0_polish.aig` |
| 56 | 801 | `gpu-smooth-plus/L54/plus2_polish` | `plus2_polish.aig` |
| 59 | 778 | `gpu-smooth-plus/L54/plus5_polish` | `plus5_polish.aig` |
| 62 | 622 | `fam/sweep4/ex243_abclog_rsyng_2acd86_T60-sweep4L64` | `ex243_ex243_abclog_rsyng_2acd86_T60-sweep4L64.aig` |
| 63 | 591 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L63` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L63.aig` |
| 64 | 586 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L64` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L64.aig` |
| 65 | 583 | `fam/gpu4/s2/d65_polish` | `d65_polish.aig` |
| 66 | 577 | `fam/gpu4/s2/d66_polish` | `d66_polish.aig` |
| 68 | 566 | `fam/gpu4/s2/d68_polish` | `d68_polish.aig` |
| 69 | 564 | `fam/gpu4/s2/d70_polish` | `d70_polish.aig` |
| 72 | 560 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L72` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L72.aig` |
| 74 | 554 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L74` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L74.aig` |
| 75 | 552 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L75` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L75.aig` |
| 76 | 550 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L76` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L76.aig` |
| 77 | 549 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L77` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L77.aig` |
| 80 | 547 | `fam/gpu4/s0/d80_polish` | `d80_polish.aig` |
| 81 | 545 | `fam/gpu4/s1/d81_polish` | `d81_polish.aig` |
| 86 | 541 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L87` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L87.aig` |
| 90 | 537 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L91` | `ex243_ex243_ex243_log_rdch_d807c1_T60_aab2d3_T30_ff683c_T60-sweep4L96_518b93_T60-sweep4L91.aig` |
| 91 | 534 | `fam/gpu4/s2/d91_polish` | `d91_polish.aig` |
| 92 | 533 | `fam/gpu4/s2/d92_polish` | `d92_polish.aig` |
| 95 | 531 | `fam/gpu4/s1/d96_polish` | `d96_polish.aig` |

### ex244

score 76.59 · VBS depths 17 · covered 17 · front steps 13 · min depth 11 (577 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 577 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 481 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 13 | 471 | `gpu-smooth-vbs/L16/d13_polish` | `d13_polish.aig` |
| 14 | 460 | `gpu-smooth-vbs/L16/d14_polish` | `d14_polish.aig` |
| 17 | 330 | `seed9/gpu/recover/recover/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 323 | `seed9/gpu/recover/recover/L17/d18_polish` | `d18_polish.aig` |
| 20 | 245 | `seed9/hybrid/recover/recover/L20` | `ex244_L20.aig` |
| 21 | 236 | `fam/gpu3/gpu3/L4/dmin_polish` | `dmin_polish.aig` |
| 22 | 225 | `fam/gpu3/gpu3/L4/d22_polish` | `d22_polish.aig` |
| 23 | 201 | `fam/gpu3/gpu3/L0/d23_sweep` | `d23_sweep.aig` |
| 26 | 193 | `seed7/gpu/wide/remap/L20/d35_sweep` | `d35_sweep.aig` |
| 32 | 192 | `fam/sweep3/ex244_g0-d36_polish_L35_193_T120-sweepL32` | `ex244_ex244_g0-d36_polish_L35_193_T120-sweepL32.aig` |
| 33 | 191 | `seed7/gpu/wide/remap/L20/d35_polish` | `d35_polish.aig` |

### ex245

score 68.05 · VBS depths 20 · covered 20 · front steps 19 · min depth 12 (1179 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1179 | `seed9/hybrid/recover/recover/L12` | `ex245_L12.aig` |
| 13 | 1117 | `gpu-smooth-vbs/L12/d13_polish` | `d13_polish.aig` |
| 14 | 1096 | `gpu-smooth-vbs/L14/d45_sweep` | `d45_sweep.aig` |
| 15 | 804 | `seed9/gpu/rounddual/rounddual/rows+abcbal/dmin_polish` | `dmin_polish.aig` |
| 17 | 542 | `seed9/gpu/roundorder/roundorder/sort+abcbal/dmin_polish` | `dmin_polish.aig` |
| 19 | 488 | `seed9/gpu/roundorder/roundorder/sort+abcbal/d19_polish` | `d19_polish.aig` |
| 21 | 464 | `seed9/gpu/roundmerge/roundmerge/sortfuse+abcmfs/dmin_polish` | `dmin_polish.aig` |
| 22 | 455 | `seed9/gpu/roundmerge/roundmerge/sortfuse+abcmfs/d22_polish` | `d22_polish.aig` |
| 23 | 443 | `seed9/gpu/roundmerge/roundmerge/sortfuse+abcbal/d23_polish` | `d23_polish.aig` |
| 24 | 424 | `seed9/hybrid/recover/recover/L24` | `ex245_L24.aig` |
| 25 | 347 | `seed9/gpu/recover/recover/L25/dmin_polish` | `dmin_polish.aig` |
| 26 | 340 | `seed9/gpu/recover/recover/L25/d26_polish` | `d26_polish.aig` |
| 28 | 313 | `seed9/gpu/recover/recover/L25/d28_polish` | `d28_polish.aig` |
| 34 | 288 | `seed9/gpu/recover/recover/L25/d36_sweep` | `d36_sweep.aig` |
| 36 | 278 | `fam/gpu2/gpu2/L0/d36_polish` | `d36_polish.aig` |
| 37 | 276 | `fam/gpu2/gpu2/L0/d37_polish` | `d37_polish.aig` |
| 40 | 271 | `fam/gpu2/gpu2/L0/d41_sweep` | `d41_sweep.aig` |
| 41 | 268 | `fam/gpu2/gpu2/L2/d41_polish` | `d41_polish.aig` |
| 45 | 265 | `fam/gpu2/gpu2/L2/d45_polish` | `d45_polish.aig` |

### ex246

score 78.91 · VBS depths 11 · covered 11 · front steps 12 · min depth 11 (582 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 582 | `seed9/hybrid/recover/recover/L11` | `ex246_L11.aig` |
| 12 | 310 | `seed7/hybrid/wide/remap/L12` | `ex246_l12.aig` |
| 13 | 272 | `seed7/hybrid/wide/remap/L13` | `ex246_l13.aig` |
| 14 | 185 | `seed7/gpu/wide/remap/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 173 | `fam/gpu3/gpu3/L1/dmin_sweep` | `dmin_sweep.aig` |
| 16 | 167 | `fam/sweep3/g1/dmin_polish` | `ex246_g1-dmin_polish_L16_167.aig` |
| 17 | 158 | `fam/gpu3/gpu3/L3/d17_sweep` | `d17_sweep.aig` |
| 18 | 156 | `fam/gpu3/gpu3/L4/d18_sweep` | `d18_sweep.aig` |
| 19 | 152 | `fam/gpu3/gpu3/L3/d19_sweep` | `d19_sweep.aig` |
| 20 | 150 | `fam/sweep3/g0/d20_polish` | `ex246_g0-d20_polish_L20_150.aig` |
| 22 | 147 | `fam/sweep3/g0/plus0_sweep` | `ex246_g0-plus0_sweep_L22_147.aig` |
| 28 | 146 | `fam/sweep3/ex246_g0-d26_sweep_L25_148_T120-sweepL30` | `ex246_ex246_g0-d26_sweep_L25_148_T120-sweepL30.aig` |

### ex247

score 87.50 · VBS depths 16 · covered 16 · front steps 14 · min depth 11 (567 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 567 | `seed9/gpu/recover/recover/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 349 | `seed9/hybrid/recover/recover/L12` | `ex247_L12.aig` |
| 13 | 326 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 191 | `seed9/hybrid/recover/recover/L14` | `ex247_L14.aig` |
| 15 | 175 | `seed7/gpu/wide/remap/L14/d15_polish` | `d15_polish.aig` |
| 16 | 171 | `fam/sweep4/ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L16-sweep4L16` | `ex247_ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30_e53688_T60-sweep4L16_3ba730_T60-sweep4L16-sweep4L16.aig` |
| 17 | 169 | `fam/sweep4/ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30-sweep4L16_c6bf52_T60_c6b51f_T60-sweep4L17` | `ex247_ex247_ex247_abctab_rsyng_c7c2ea_T60_971d72_T30-sweep4L16_c6bf52_T60_c6b51f_T60-sweep4L17.aig` |
| 18 | 165 | `fam/gpu4/s0/d18_polish` | `d18_polish.aig` |
| 19 | 161 | `fam/gpu4/s0/d19_polish` | `d19_polish.aig` |
| 20 | 158 | `fam/gpu4/s0/d20_polish` | `d20_polish.aig` |
| 22 | 155 | `fam/gpu4/s0/d22_sweep` | `d22_sweep.aig` |
| 23 | 153 | `fam/gpu4/s2/d23_sweep` | `d23_sweep.aig` |
| 24 | 151 | `fam/gpu4/s1/d24_sweep` | `d24_sweep.aig` |
| 25 | 150 | `fam/gpu4/s0/d25_sweep` | `d25_sweep.aig` |

### ex248

score 88.62 · VBS depths 16 · covered 16 · front steps 12 · min depth 13 (405 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 405 | `seed9/hybrid/recover/recover/L13` | `ex248_L13.aig` |
| 14 | 362 | `seed9/hybrid/recover/recover/L14` | `ex248_L14.aig` |
| 15 | 323 | `seed8/gpu/fmod-residue-class/fmod/residue-class-pair-binary+abcrw/dmin_polish` | `dmin_polish.aig` |
| 16 | 302 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-pair-binary+abcdc/dmin_polish` | `dmin_polish.aig` |
| 17 | 287 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-tree-binary+abcrw/dmin_polish` | `dmin_polish.aig` |
| 18 | 279 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-tree-binary/d18_polish` | `d18_polish.aig` |
| 20 | 277 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-tree-binary+abcrw/d20_polish` | `d20_polish.aig` |
| 21 | 276 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-tree-binary+abcrw/d27_polish` | `d27_polish.aig` |
| 25 | 275 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-tree-binary-late+abcdc/d27_polish` | `d27_polish.aig` |
| 26 | 232 | `fam/gpu2/gpu2/L0/d26_polish` | `d26_polish.aig` |
| 27 | 225 | `fam/gpu2/gpu2/L0/d27_sweep` | `d27_sweep.aig` |
| 29 | 224 | `fam/gpu2/gpu2/L1/d32_sweep` | `d32_sweep.aig` |

### ex249

score 81.18 · VBS depths 11 · covered 11 · front steps 7 · min depth 10 (248 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 248 | `seed9/hybrid/recover/recover/L10` | `ex249_L10.aig` |
| 11 | 242 | `seed7/hybrid/wide/remap/L11` | `ex249_l11.aig` |
| 12 | 156 | `seed7/gpu/wide/remap/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 141 | `seed7/hybrid/wide/remap/L13` | `ex249_l13.aig` |
| 14 | 135 | `fam/sweep3/g0/d14_polish` | `ex249_g0-d14_polish_L14_135.aig` |
| 15 | 131 | `seed7/gpu/wide/remap/L12/d15_polish` | `d15_polish.aig` |
| 16 | 130 | `seed7/gpu/wide/remap/L12/d17_polish` | `d17_polish.aig` |

### ex250

score 63.75 · VBS depths 20 · covered 20 · front steps 18 · min depth 13 (1511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1511 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1137 | `seed9/hybrid/cone-beam/cone-beam/w20-l14` | `ex250_beam20_l14.aig` |
| 15 | 1127 | `seed9/hybrid/cone-beam/cone-beam/w20-l15` | `ex250_beam20_l15.aig` |
| 16 | 547 | `seed9/gpu/dpgap/dpgap/compact-late+abcw4/dmin_polish` | `dmin_polish.aig` |
| 17 | 535 | `seed9/gpu/dpgap/dpgap/compact-late+abcj/dmin_polish` | `dmin_polish.aig` |
| 18 | 529 | `seed9/gpu/dpgap/dpgap/compact-late+abcj/d18_polish` | `d18_polish.aig` |
| 19 | 525 | `seed9/abc/dpgap/dpgap/compact-fold-late+abch` | `gapcompactfoldlate-h.aig` |
| 20 | 512 | `seed9/abc/dpgap/dpgap/compact-fold-late+abcf` | `gapcompactfoldlate-f.aig` |
| 21 | 502 | `seed9/abc/dpgap/dpgap/compact-fold-late+abcw4` | `gapcompactfoldlate-w4.aig` |
| 22 | 472 | `gpu-smooth-plus/L22/plus0_polish` | `plus0_polish.aig` |
| 23 | 457 | `gpu-smooth-plus/L26/dmin_polish` | `dmin_polish.aig` |
| 24 | 413 | `seed9/hybrid/recover/recover/L24` | `ex250_L24.aig` |
| 25 | 407 | `seed7/gpu/dot-sm_win/sm_win/dmin_polish` | `dmin_polish.aig` |
| 26 | 382 | `seed7/gpu/dot-sm_win/sm_win/d26_polish` | `d26_polish.aig` |
| 27 | 378 | `seed7/gpu/dot-lza_win/lza_win_ks/dmin_polish` | `dmin_polish.aig` |
| 28 | 357 | `seed7/gpu/dot-sm_win/sm_win/d28_polish` | `d28_polish.aig` |
| 30 | 349 | `seed7/gpu/dot-sm_win/sm_win/d30_polish` | `d30_polish.aig` |
| 33 | 342 | `seed7/gpu/dot-sm_win/sm_win/d33_polish` | `d33_polish.aig` |

### ex251

score 140.67 · VBS depths 18 · covered 18 · front steps 15 · min depth 13 (2865 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2865 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 1991 | `seed9/hybrid/recover/recover/L14` | `ex251_L14.aig` |
| 15 | 1957 | `seed7/hybrid/wide/remap/L15` | `ex251_l15.aig` |
| 16 | 1948 | `seed7/hybrid/wide/remap/L16` | `ex251_l16.aig` |
| 17 | 1855 | `seed9/gpu/recover/recover/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 1713 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 318 | `seed9/hybrid/recover/recover/L19` | `ex251_L19.aig` |
| 20 | 311 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 21 | 265 | `seed7/hybrid/wide/remap/L21` | `ex251_l21.aig` |
| 22 | 252 | `fam/gpu4/s2/d22_polish` | `d22_polish.aig` |
| 23 | 246 | `fam/gpu4/s0/d23_polish` | `d23_polish.aig` |
| 24 | 241 | `fam/gpu4/s1/d24_polish` | `d24_polish.aig` |
| 26 | 239 | `fam/gpu4/s0/d26_polish` | `d26_polish.aig` |
| 29 | 237 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |
| 31 | 233 | `fam/gpu4/s1/d31_polish` | `d31_polish.aig` |

### ex252

score 104.00 · VBS depths 13 · covered 13 · front steps 10 · min depth 13 (1024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1024 | `gpu-smooth-vbs/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 1009 | `gpu-smooth-vbs/L14/d14_polish` | `d14_polish.aig` |
| 15 | 247 | `seed9/hybrid/recover/recover/L15` | `ex252_L15.aig` |
| 16 | 184 | `seed9/hybrid/recover/recover/L16` | `ex252_L16.aig` |
| 17 | 150 | `gpu-fam-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 141 | `seed9/gpu/dpheap/dpheap/base+abcd/dmin_polish` | `dmin_polish.aig` |
| 19 | 134 | `seed9/gpu/dpheap/dpheap/base+abcd/d19_polish` | `d19_polish.aig` |
| 20 | 128 | `fam/gpu4/s2/d20_polish` | `d20_polish.aig` |
| 21 | 127 | `fam/gpu4/s2/d21_sweep` | `d21_sweep.aig` |
| 28 | 124 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |

### ex253

score 97.10 · VBS depths 10 · covered 10 · front steps 9 · min depth 12 (172 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 172 | `seed9/hybrid/recover/recover/L12` | `ex253_L12.aig` |
| 13 | 144 | `seed9/hybrid/recover/recover/L13` | `ex253_L13.aig` |
| 14 | 141 | `fam/gpu4/s1/dmin_polish` | `dmin_polish.aig` |
| 15 | 138 | `fam/gpu4/s0/d15_polish` | `d15_polish.aig` |
| 16 | 137 | `fam/gpu4/s0/d16_polish` | `d16_polish.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 115 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 113 | `gpu-fam-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 64.63 · VBS depths 30 · covered 30 · front steps 28 · min depth 14 (3068 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3068 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 15 | 911 | `seed9/hybrid/recover/recover/L15` | `ex254_L15.aig` |
| 16 | 870 | `seed8/gpu/remap/remap/L15/d16_polish` | `d16_polish.aig` |
| 18 | 820 | `seed8/gpu/fma-sum/fma/sum01+abcdch/dmin_polish` | `dmin_polish.aig` |
| 20 | 775 | `seed8/gpu/fma-sum/fma/sum01+abcdch/d20_polish` | `d20_polish.aig` |
| 23 | 764 | `seed8/gpu/fma-sum/fma/sum01+abcdch/d71_sweep` | `d71_sweep.aig` |
| 25 | 731 | `gpu-smooth-plus/L25/dmin_polish` | `dmin_polish.aig` |
| 26 | 713 | `gpu-smooth-plus/L40/dmin_polish` | `dmin_polish.aig` |
| 27 | 691 | `fam/gpu2/gpu2/L4/d27_polish` | `d27_polish.aig` |
| 28 | 673 | `fam/gpu2/gpu2/L4/d28_polish` | `d28_polish.aig` |
| 29 | 663 | `fam/gpu2/gpu2/L5/d29_polish` | `d29_polish.aig` |
| 30 | 652 | `fam/gpu2/gpu2/L1/d30_polish` | `d30_polish.aig` |
| 31 | 645 | `fam/gpu2/gpu2/L1/d31_polish` | `d31_polish.aig` |
| 32 | 604 | `fam/struct2/ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL32` | `ex254_ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL32.aig` |
| 33 | 583 | `fam/struct2/ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL33` | `ex254_ex254_tdm-arrc0-abs-tab-flatb-psop-at_T45-head-sweepL33.aig` |
| 34 | 530 | `seed7/hybrid/wide/remap/L34` | `ex254_l34.aig` |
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

score 76.83 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (186 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 186 | `seed8/gpu/rescue/rescue/L9/dmin_polish` | `dmin_polish.aig` |
| 9 | 160 | `seed9/hybrid/cone-beam/cone-beam/w20-l9` | `ex255_beam20_l9.aig` |
| 10 | 90 | `seed9/hybrid/wire/wire/d10n91l10i0` | `ex255_1_10_0.aig` |
| 11 | 89 | `seed8/gpu/critical/critical/L10/d11_polish` | `d11_polish.aig` |
| 12 | 85 | `seed9/gpu/wire/wire/d13n84l13i0/dmin_polish` | `dmin_polish.aig` |
| 13 | 82 | `seed9/gpu/wire/wire/d13n84l13i0/d13_polish` | `d13_polish.aig` |
| 15 | 81 | `seed9/hybrid/wire/wire/d15n82l15i0` | `ex255_5_15_0.aig` |

### ex256

score 77.44 · VBS depths 9 · covered 9 · front steps 10 · min depth 11 (624 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 624 | `seed9/abc/tilerow/tilerow/L11+abcrepack5` | `repack11_5.aig` |
| 12 | 375 | `seed9/hybrid/cone-beam/cone-beam/w20-l12` | `ex256_beam20_l12.aig` |
| 13 | 164 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/dmin_polish` | `dmin_polish.aig` |
| 14 | 155 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d14_polish` | `d14_polish.aig` |
| 15 | 151 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d15_polish` | `d15_polish.aig` |
| 16 | 148 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d16_polish` | `d16_polish.aig` |
| 17 | 145 | `seed9/gpu/wire/wire/d17n148l17i0/d17_polish` | `d17_polish.aig` |
| 18 | 142 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d18_polish` | `d18_polish.aig` |
| 19 | 141 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d20_polish` | `d20_polish.aig` |
| 20 | 136 | `seed9/hybrid/wire/wire/d20n137l20i0` | `ex256_7_20_0.aig` |

### ex257

score 85.45 · VBS depths 11 · covered 11 · front steps 11 · min depth 13 (3687 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3687 | `seed8/gpu/critical/critical/L13/d18_sweep` | `d18_sweep.aig` |
| 14 | 2490 | `seed9/hybrid/recover/recover/L14` | `ex257_L14.aig` |
| 15 | 264 | `gpu-mulsq/struct_and.dadda.arr0.area+dch_sopb@15/dmin_polish` | `dmin_polish.aig` |
| 16 | 243 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 239 | `seed6/gpu/flatcarry/fc.dadda.depth.or.w4+dchif.d16.a268/d17_polish` | `d17_polish.aig` |
| 18 | 234 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 228 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 20 | 225 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 224 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 222 | `best/plus5_polish` | `plus5_polish.aig` |
| 23 | 220 | `gpu-smooth-plus/L22/plus2_sweep` | `plus2_sweep.aig` |

### ex258

score 91.53 · VBS depths 15 · covered 15 · front steps 13 · min depth 15 (10657 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10657 | `seed9/hybrid/recover/recover/L15` | `ex258_L15.aig` |
| 16 | 5246 | `seed9/hybrid/recover/recover/L16` | `ex258_L16.aig` |
| 17 | 368 | `seed7/gpu/sub/sub/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 351 | `gpu-smooth-plus/L19/dmin_sweep` | `dmin_sweep.aig` |
| 19 | 344 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d19_polish` | `d19_polish.aig` |
| 20 | 340 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 330 | `seed7/gpu/sub/sub/L17/d21_polish` | `d21_polish.aig` |
| 22 | 327 | `small/d22_sweep` | `d22_sweep.aig` |
| 23 | 322 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 320 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 318 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |
| 26 | 316 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 315 | `intarith/and-tdm-ripple-area` | `ex258_and-tdm-ripple-area.aig` |

### ex259

score 100.29 · VBS depths 14 · covered 14 · front steps 14 · min depth 17 (43197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43197 | `seed7/hybrid/wide/remap/L17` | `ex259_l17.aig` |
| 18 | 11236 | `seed9/gpu/recover/recover/L18/dmin_polish` | `dmin_polish.aig` |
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

score 85.80 · VBS depths 5 · covered 5 · front steps 5 · min depth 8 (104 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 104 | `seed9/hybrid/cone-beam/cone-beam/w20-l8` | `ex260_beam20_l8.aig` |
| 9 | 78 | `seed9/gpu/wire/wire/d9n81l9i0/d10_sweep` | `d10_sweep.aig` |
| 10 | 76 | `seed9/gpu/wire/wire/d9n81l9i0/d10_polish` | `d10_polish.aig` |
| 11 | 74 | `seed9/gpu/wire/wire/d9n81l9i0/d11_polish` | `d11_polish.aig` |
| 13 | 73 | `seed9/gpu/wire/wire/d9n81l9i0/d13_polish` | `d13_polish.aig` |

### ex261

score 84.77 · VBS depths 13 · covered 12 · front steps 9 · min depth 11 (343 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 343 | `seed9/gpu/recover/recover/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 222 | `seed9/hybrid/cone-beam/cone-beam/w20-l12` | `ex261_beam20_l12.aig` |
| 13 | 162 | `seed9/hybrid/wire/wire/d13n163l13i0` | `ex261_2_13_0.aig` |
| 14 | 153 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 15 | 152 | `seed9/hybrid/wire/wire/d13n163l15i0` | `ex261_2_15_0.aig` |
| 16 | 145 | `seed9/hybrid/wire/wire/d16n146l16i0` | `ex261_4_16_0.aig` |
| 17 | 143 | `seed8/gpu/critical/critical/L13/d19_sweep` | `d19_sweep.aig` |
| 19 | 137 | `seed9/gpu/wire/wire/d20n140l20i0/d19_polish` | `d19_polish.aig` |
| 20 | 136 | `seed9/gpu/wire/wire/d20n140l20i0/d20_polish` | `d20_polish.aig` |

### ex262

score 104.33 · VBS depths 15 · covered 15 · front steps 11 · min depth 13 (1078 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1078 | `seed9/gpu/tilerow/tilerow/L13+abcmixdc/dmin_polish` | `dmin_polish.aig` |
| 14 | 1058 | `seed9/gpu/tilerow/tilerow/L13+abcmixdc/d14_polish` | `d14_polish.aig` |
| 15 | 687 | `seed9/hybrid/recover/recover/L15` | `ex262_L15.aig` |
| 16 | 248 | `gpu-mulsq/struct_and.dadda.csel8-arr0.depth+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 239 | `gpu-smooth-vbs/L16/d17_polish` | `d17_polish.aig` |
| 18 | 237 | `small/d18_sweep` | `d18_sweep.aig` |
| 19 | 228 | `gpu-smooth-plus/L17/plus2_polish` | `plus2_polish.aig` |
| 20 | 227 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 226 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 223 | `gpu-smooth-plus/L20/plus2_sweep` | `plus2_sweep.aig` |
| 23 | 221 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |

### ex263

score 88.94 · VBS depths 17 · covered 17 · front steps 12 · min depth 15 (5284 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5284 | `seed9/hybrid/recover/recover/L15` | `ex263_L15.aig` |
| 16 | 2802 | `seed9/hybrid/recover/recover/L16` | `ex263_L16.aig` |
| 17 | 371 | `seed7/gpu/sub/sub/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 355 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 19 | 346 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@18/d19_sweep` | `d19_sweep.aig` |
| 20 | 337 | `gpu-smooth-plus/L18/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 331 | `best/plus0_sweep` | `plus0_sweep.aig` |
| 22 | 325 | `seed7/gpu/sub/sub/L17/d22_polish` | `d22_polish.aig` |
| 23 | 323 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 320 | `gpu-smooth-plus/L24/plus0_sweep` | `plus0_sweep.aig` |
| 26 | 317 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 314 | `gpu-smooth-plus/L24/plus5_sweep` | `plus5_sweep.aig` |

### ex264

score 87.95 · VBS depths 21 · covered 21 · front steps 12 · min depth 17 (24448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 24448 | `seed7/hybrid/wide/remap/L17` | `ex264_l17.aig` |
| 18 | 13562 | `seed7/hybrid/wide/remap/L18` | `ex264_l18.aig` |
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

score 77.67 · VBS depths 6 · covered 5 · front steps 3 · min depth 7 (42 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 7 | 42 | `seed9/gpu/wire/wire/d8n43l8i0/d10_polish` | `d10_polish.aig` |
| 12 | 40 | `seed9/hybrid/wire/wire/d11n42l13i2` | `ex265_2_13_2.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 79.33 · VBS depths 12 · covered 11 · front steps 11 · min depth 9 (111 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 111 | `seed9/hybrid/wire/wire/d9n115l9i0` | `ex266_0_9_0.aig` |
| 10 | 100 | `seed9/gpu/wire/wire/d9n115l11i1/dmin_polish` | `dmin_polish.aig` |
| 13 | 95 | `seed9/hybrid/wire/wire/d13n103l13i0` | `ex266_2_13_0.aig` |
| 14 | 93 | `seed9/hybrid/wire/wire/d13n103l15i0` | `ex266_2_15_0.aig` |
| 15 | 88 | `seed9/hybrid/wire/wire/d13n103l15i1` | `ex266_2_15_1.aig` |
| 17 | 87 | `seed9/hybrid/wire/wire/d15n95l17i0` | `ex266_4_17_0.aig` |
| 18 | 83 | `seed9/hybrid/wire/wire/d18n85l18i0` | `ex266_5_18_0.aig` |
| 19 | 82 | `seed9/hybrid/wire/wire/d18n85l20i0` | `ex266_5_20_0.aig` |
| 20 | 79 | `seed9/hybrid/wire/wire/d18n85l20i1` | `ex266_5_20_1.aig` |
| 22 | 78 | `fam/sweep3/g0/d22_polish` | `ex266_g0-d22_polish_L22_78.aig` |
| 23 | 76 | `fam/gpu3/gpu3/L5/d23_sweep` | `d23_sweep.aig` |

### ex267

score 84.19 · VBS depths 21 · covered 21 · front steps 18 · min depth 10 (347 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 347 | `gpu-smooth-vbs/L10/d12_sweep` | `d12_sweep.aig` |
| 11 | 303 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 12 | 261 | `seed9/hybrid/recover/recover/L12` | `ex267_L12.aig` |
| 13 | 233 | `seed7/hybrid/wide/remap/L13` | `ex267_l13.aig` |
| 15 | 216 | `fam/sweep4/ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L15` | `ex267_ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L15.aig` |
| 16 | 188 | `seed7/gpu/wide/remap/L17/dmin_polish` | `dmin_polish.aig` |
| 17 | 178 | `seed7/gpu/wide/remap/L17/d17_polish` | `d17_polish.aig` |
| 19 | 170 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 21 | 166 | `seed7/gpu/wide/remap/L17/d21_polish` | `d21_polish.aig` |
| 23 | 163 | `seed7/gpu/wide/remap/L17/d29_polish` | `d29_polish.aig` |
| 24 | 160 | `fam/gpu4/s0/d24_polish` | `d24_polish.aig` |
| 29 | 135 | `fam/gpu4/s1/d29_sweep` | `d29_sweep.aig` |
| 31 | 133 | `fam/gpu4/s1/d31_sweep` | `d31_sweep.aig` |
| 32 | 129 | `fam/gpu4/s2/d32_sweep` | `d32_sweep.aig` |
| 33 | 127 | `fam/gpu4/s2/d33_sweep` | `d33_sweep.aig` |
| 34 | 124 | `fam/gpu4/s0/d34_polish` | `d34_polish.aig` |
| 36 | 121 | `fam/sweep4/ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L38` | `ex267_ex267_restore-hyb4-sklansky-areadch2_e94b56_T60-sweep4L38.aig` |
| 38 | 119 | `fam/gpu4/s0/d43_polish` | `d43_polish.aig` |

### ex268

score 85.00 · VBS depths 30 · covered 30 · front steps 23 · min depth 12 (652 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 652 | `seed9/hybrid/recover/recover/L12` | `ex268_L12.aig` |
| 13 | 611 | `seed7/hybrid/wide/remap/L13` | `ex268_l13.aig` |
| 14 | 598 | `fam/sweep4/ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L14` | `ex268_ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L14.aig` |
| 15 | 389 | `seed8/gpu/critical/critical/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 380 | `seed8/gpu/critical/critical/L15/d16_polish` | `d16_polish.aig` |
| 19 | 357 | `seed7/gpu/wide/remap/L16/d19_polish` | `d19_polish.aig` |
| 20 | 354 | `seed7/gpu/wide/remap/L16/d34_polish` | `d34_polish.aig` |
| 21 | 350 | `fam/sweep4/ex268_radix16-pre-arrc2_a311a5_T30-sweep4L21` | `ex268_ex268_radix16-pre-arrc2_a311a5_T30-sweep4L21.aig` |
| 22 | 338 | `seed7/hybrid/wide/remap/L22` | `ex268_l22.aig` |
| 23 | 301 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 27 | 283 | `fam/udiv-gpu:gpu-udiv/s2/dmin_polish` | `dmin_polish.aig` |
| 31 | 261 | `gpu-smooth-plus/L32/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 258 | `fam/sweep4/ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58-sweep4L34` | `ex268_ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58-sweep4L34.aig` |
| 35 | 229 | `fam/gpu4/s1/dmin_polish` | `dmin_polish.aig` |
| 36 | 218 | `fam/gpu4/s2/dmin_polish` | `dmin_polish.aig` |
| 38 | 204 | `fam/gpu4/s2/d38_polish` | `d38_polish.aig` |
| 39 | 203 | `fam/gpu4/s2/d39_polish` | `d39_polish.aig` |
| 44 | 183 | `fam/gpu4/s2/d44_polish` | `d44_polish.aig` |
| 45 | 181 | `fam/gpu4/s2/d45_polish` | `d45_polish.aig` |
| 49 | 175 | `fam/gpu4/s2/d49_polish` | `d49_polish.aig` |
| 51 | 173 | `fam/gpu4/s1/d51_polish` | `d51_polish.aig` |
| 55 | 170 | `fam/sweep4/ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58` | `ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58.aig` |
| 56 | 169 | `fam/gpu4/s0/d58_sweep` | `d58_sweep.aig` |

### ex269

score 92.94 · VBS depths 50 · covered 50 · front steps 36 · min depth 14 (1711 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1711 | `seed9/hybrid/recover/recover/L14` | `ex269_L14.aig` |
| 15 | 1666 | `fam/sweep4/ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L15` | `ex269_ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L15.aig` |
| 16 | 1649 | `fam/sweep4/ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L19` | `ex269_ex269_ex269_dmin_polish-sweep4L14_fe7ef3_T30-sweep4L15_3723e2_T60-sweep4L19.aig` |
| 17 | 1534 | `seed8/gpu/critical/critical/L17/dmin_polish` | `dmin_polish.aig` |
| 19 | 595 | `seed9/hybrid/recover/recover/L19` | `ex269_L19.aig` |
| 22 | 519 | `seed7/gpu/wide/remap/L19/d22_polish` | `d22_polish.aig` |
| 25 | 477 | `seed9/hybrid/recover/recover/L25` | `ex269_L25.aig` |
| 27 | 416 | `seed7/hybrid/wide/remap/L27` | `ex269_l27.aig` |
| 28 | 413 | `seed7/hybrid/wide/remap/L28` | `ex269_l28.aig` |
| 29 | 408 | `best/d29_polish` | `d29_polish.aig` |
| 30 | 373 | `gpu-smooth-plus/L28/plus2_polish` | `plus2_polish.aig` |
| 33 | 363 | `gpu-smooth-plus/L28/plus5_sweep` | `plus5_sweep.aig` |
| 37 | 350 | `gpu-smooth-plus/L28/plus10_sweep` | `plus10_sweep.aig` |
| 38 | 346 | `gpu-smooth-plus/L28/plus20_polish` | `plus20_polish.aig` |
| 48 | 338 | `fam/gpu4/s2/d48_polish` | `d48_polish.aig` |
| 49 | 335 | `fam/gpu4/s2/d49_polish` | `d49_polish.aig` |
| 50 | 316 | `fam/gpu4/s1/d50_polish` | `d50_polish.aig` |
| 51 | 312 | `fam/gpu4/s1/d51_polish` | `d51_polish.aig` |
| 52 | 304 | `fam/gpu4/s1/d52_polish` | `d52_polish.aig` |
| 53 | 301 | `small/d53_sweep` | `d53_sweep.aig` |
| 54 | 295 | `small/d54_polish` | `d54_polish.aig` |
| 55 | 294 | `fam/gpu4/s1/d55_sweep` | `d55_sweep.aig` |
| 56 | 291 | `fam/gpu4/s1/d56_polish` | `d56_polish.aig` |
| 57 | 285 | `fam/gpu4/s1/d57_polish` | `d57_polish.aig` |
| 58 | 284 | `fam/gpu4/s1/d58_polish` | `d58_polish.aig` |
| 59 | 275 | `gpu-smooth-plus/L59/plus0_polish` | `plus0_polish.aig` |
| 61 | 271 | `gpu-smooth-plus/L59/plus2_polish` | `plus2_polish.aig` |
| 63 | 267 | `fam/gpu4/s0/d63_polish` | `d63_polish.aig` |
| 64 | 261 | `gpu-smooth-plus/L59/plus5_polish` | `plus5_polish.aig` |
| 66 | 260 | `fam/gpu4/s0/d66_sweep` | `d66_sweep.aig` |
| 67 | 256 | `fam/gpu4/s0/d67_polish` | `d67_polish.aig` |
| 69 | 248 | `fam/gpu4/s0/d69_polish` | `d69_polish.aig` |
| 70 | 247 | `fam/gpu4/s0/d70_polish` | `d70_polish.aig` |
| 72 | 243 | `fam/gpu4/s0/d72_polish` | `d72_polish.aig` |
| 73 | 239 | `fam/gpu4/s0/d74_polish` | `d74_polish.aig` |
| 75 | 237 | `fam/gpu4/s0/d76_sweep` | `d76_sweep.aig` |

### ex270

score 73.08 · VBS depths 13 · covered 13 · front steps 11 · min depth 9 (408 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 408 | `seed7/hybrid/wide/remap/L9` | `ex270_l9.aig` |
| 10 | 364 | `seed9/hybrid/recover/recover/L10` | `ex270_L10.aig` |
| 11 | 355 | `seed7/hybrid/wide/remap/L11` | `ex270_l11.aig` |
| 12 | 250 | `seed9/hybrid/recover/recover/L12` | `ex270_L12.aig` |
| 13 | 207 | `seed9/hybrid/recover/recover/L13` | `ex270_L13.aig` |
| 14 | 195 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 15 | 192 | `seed6/gpu/hilocsa/hilocsa/tdmarr0+abcg/dmin_polish` | `dmin_polish.aig` |
| 16 | 187 | `seed8/gpu/critical/critical/L13/d16_polish` | `d16_polish.aig` |
| 17 | 181 | `seed6/gpu/hilocsa/hilocsa/tdmarr0+abcg/d17_polish` | `d17_polish.aig` |
| 18 | 180 | `seed6/gpu/hilocsa/hilocsa/tdmarr0+abcg/d18_polish` | `d18_polish.aig` |
| 19 | 178 | `seed7/hybrid/wide/remap/L19` | `ex270_l19.aig` |

### ex271

score 84.57 · VBS depths 30 · covered 30 · front steps 20 · min depth 11 (1599 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1599 | `seed9/hybrid/recover/recover/L11` | `ex271_L11.aig` |
| 12 | 1473 | `seed9/hybrid/recover/recover/L12` | `ex271_L12.aig` |
| 13 | 1210 | `seed9/hybrid/recover/recover/L13` | `ex271_L13.aig` |
| 14 | 984 | `seed9/hybrid/recover/recover/L14` | `ex271_L14.aig` |
| 15 | 789 | `seed9/hybrid/recover/recover/L15` | `ex271_L15.aig` |
| 16 | 396 | `seed7/hybrid/wide/remap/L16` | `ex271_l16.aig` |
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

score 80.86 · VBS depths 22 · covered 21 · front steps 22 · min depth 14 (5306 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 5306 | `seed9/hybrid/recover/recover/L14` | `ex272_L14.aig` |
| 15 | 4130 | `seed9/hybrid/recover/recover/L15` | `ex272_L15.aig` |
| 16 | 4124 | `seed9/hybrid/recover/recover/L16` | `ex272_L16.aig` |
| 17 | 1601 | `seed9/hybrid/recover/recover/L17` | `ex272_L17.aig` |
| 18 | 587 | `seed8/hybrid/critical/critical/L18` | `ex272_l18.aig` |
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

score 81.35 · VBS depths 23 · covered 22 · front steps 26 · min depth 16 (19993 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 19993 | `seed9/hybrid/recover/recover/L16` | `ex273_L16.aig` |
| 17 | 17021 | `seed7/gpu/focus/focus/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 10164 | `seed9/hybrid/recover/recover/L18` | `ex273_L18.aig` |
| 19 | 1251 | `seed9/hybrid/recover/recover/L19` | `ex273_L19.aig` |
| 20 | 818 | `seed7/hybrid/wide/remap/L20` | `ex273_l20.aig` |
| 21 | 774 | `seed7/hybrid/wide/remap/L21` | `ex273_l21.aig` |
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

score 91.38 · VBS depths 29 · covered 28 · front steps 29 · min depth 18 (56174 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 56174 | `seed9/hybrid/recover/recover/L18` | `ex274_L18.aig` |
| 19 | 33213 | `seed7/gpu/focus/focus/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 1458 | `seed9/hybrid/recover/recover/L20` | `ex274_L20.aig` |
| 21 | 1133 | `seed7/hybrid/wide/remap/L21` | `ex274_l21.aig` |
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

score 94.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (35 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 35 | `seed9/gpu/wire/wire/d6n36l6i0/d7_sweep` | `d7_sweep.aig` |
| 7 | 34 | `fam/sweep4/ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7` | `ex275_ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7.aig` |

### ex276

score 80.89 · VBS depths 9 · covered 9 · front steps 6 · min depth 8 (97 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 97 | `seed9/hybrid/recover/recover/L8` | `ex276_L8.aig` |
| 9 | 76 | `seed9/gpu/wire/wire/d9n82l9i0/dmin_polish` | `dmin_polish.aig` |
| 10 | 75 | `seed9/gpu/wire/wire/d9n82l9i0/d10_polish` | `d10_polish.aig` |
| 11 | 74 | `fam/sweep4/plus2_sweep_0c93c6_T60-sweep4L11` | `ex276_plus2_sweep_0c93c6_T60-sweep4L11.aig` |
| 12 | 72 | `seed9/hybrid/wire/wire/d13n72l13i0` | `ex276_5_13_0.aig` |
| 15 | 71 | `seed9/hybrid/wire/wire/d13n72l15i0` | `ex276_5_15_0.aig` |

### ex277

score 74.47 · VBS depths 19 · covered 19 · front steps 17 · min depth 10 (234 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 234 | `seed7/hybrid/wide/remap/L10` | `ex277_l10.aig` |
| 11 | 209 | `gpu-fam-plus/L11/plus0_polish` | `plus0_polish.aig` |
| 12 | 194 | `gpu-fam-vbs6/L14/d12_polish` | `d12_polish.aig` |
| 13 | 191 | `gpu-smooth-vbs/L12/d14_sweep` | `d14_sweep.aig` |
| 14 | 189 | `gpu-smooth-vbs/L12/d23_sweep` | `d23_sweep.aig` |
| 15 | 188 | `gpu-smooth-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 174 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 17 | 165 | `seed9/gpu/wire/wire/d19n144l19i0/dmin_polish` | `dmin_polish.aig` |
| 18 | 146 | `seed9/gpu/wire/wire/d19n144l19i0/d18_polish` | `d18_polish.aig` |
| 19 | 133 | `seed9/gpu/wire/wire/d19n144l19i0/d21_sweep` | `d21_sweep.aig` |
| 21 | 131 | `seed9/hybrid/wire/wire/d21n136l21i0` | `ex277_11_21_0.aig` |
| 23 | 130 | `seed9/hybrid/wire/wire/d21n136l23i0` | `ex277_11_23_0.aig` |
| 25 | 126 | `seed9/hybrid/wire/wire/d25n127l25i0` | `ex277_14_25_0.aig` |
| 26 | 124 | `fam/gpu3/gpu3/L4/d26_sweep` | `d26_sweep.aig` |
| 27 | 120 | `seed9/hybrid/wire/wire/d25n127l27i0` | `ex277_14_27_0.aig` |
| 28 | 119 | `fam/gpu3/gpu3/L4/d28_sweep` | `d28_sweep.aig` |
| 29 | 118 | `fam/sweep3/g0/d29_polish` | `ex277_g0-d29_polish_L29_118.aig` |

### ex278

score 79.26 · VBS depths 27 · covered 27 · front steps 19 · min depth 11 (645 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 645 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 451 | `gpu-fam-plus/L12/plus0_polish` | `plus0_polish.aig` |
| 13 | 433 | `gpu-smooth-vbs/L13/d13_polish` | `d13_polish.aig` |
| 15 | 431 | `gpu-smooth-vbs/L13/d15_polish` | `d15_polish.aig` |
| 17 | 390 | `seed9/hybrid/recover/recover/L17` | `ex278_L17.aig` |
| 18 | 322 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 19 | 307 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 20 | 300 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 22 | 268 | `gpu-smooth-plus/L22/plus0_sweep` | `plus0_sweep.aig` |
| 23 | 265 | `fam/isqrt-polish:base-d23-a278-deep-s7` | `isqrt-polish-base-d23-a278-deep-s7.aig` |
| 28 | 259 | `fam/isqrt-polish:base-d18-a367-deep-s3` | `isqrt-polish-base-d18-a367-deep-s3.aig` |
| 30 | 244 | `fam/gpu4/s1/d30_polish` | `d30_polish.aig` |
| 32 | 216 | `fam/gpu4/s2/d32_polish` | `d32_polish.aig` |
| 35 | 189 | `fam/gpu4/s0/d35_polish` | `d35_polish.aig` |
| 37 | 180 | `fam/gpu4/s2/d37_polish` | `d37_polish.aig` |
| 38 | 178 | `fam/gpu4/s2/d38_polish` | `d38_polish.aig` |
| 39 | 175 | `fam/gpu4/s0/d39_polish` | `d39_polish.aig` |
| 41 | 173 | `fam/gpu4/s0/d41_polish` | `d41_polish.aig` |
| 43 | 171 | `fam/gpu4/s0/d43_sweep` | `d43_sweep.aig` |

### ex279

score 81.51 · VBS depths 39 · covered 39 · front steps 32 · min depth 13 (930 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 930 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 895 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 886 | `fam/sweep4/dmin_polish_6bd585_T60_b41b24_T30-sweep4L16` | `ex279_dmin_polish_6bd585_T60_b41b24_T30-sweep4L16.aig` |
| 16 | 873 | `seed9/hybrid/recover/recover/L16` | `ex279_L16.aig` |
| 20 | 534 | `seed9/hybrid/recover/recover/L20` | `ex279_L20.aig` |
| 21 | 505 | `seed8/gpu/critical/critical/L20/d21_polish` | `d21_polish.aig` |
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
| 46 | 282 | `fam/gpu4/s1/d46_sweep` | `d46_sweep.aig` |
| 47 | 278 | `fam/gpu4/s1/d47_sweep` | `d47_sweep.aig` |
| 48 | 272 | `fam/sweep4/isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L48` | `ex279_isqrt-polish-base-d50-a281-deep-s23_2df213_T60-sweep4L48.aig` |
| 49 | 269 | `fam/gpu4/s1/d49_polish` | `d49_polish.aig` |
| 50 | 262 | `fam/gpu4/s1/d50_polish` | `d50_polish.aig` |
| 52 | 256 | `fam/gpu4/s1/d52_polish` | `d52_polish.aig` |
| 53 | 254 | `fam/gpu4/s1/d53_polish` | `d53_polish.aig` |
| 54 | 249 | `fam/gpu4/s1/d54_polish` | `d54_polish.aig` |
| 55 | 246 | `fam/gpu4/s1/d55_polish` | `d55_polish.aig` |
| 56 | 245 | `fam/gpu4/s1/d56_polish` | `d56_polish.aig` |
| 57 | 242 | `fam/gpu4/s2/d57_polish` | `d57_polish.aig` |
| 59 | 240 | `fam/gpu4/s1/d59_polish` | `d59_polish.aig` |
| 65 | 238 | `gpu-smooth-plus/L65/plus0_sweep` | `plus0_sweep.aig` |

### ex280

score 86.20 · VBS depths 10 · covered 10 · front steps 13 · min depth 12 (227 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 227 | `seed9/gpu/recover/recover/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 188 | `seed9/hybrid/recover/recover/L13` | `ex280_L13.aig` |
| 14 | 163 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 16 | 145 | `seed5/gpu1/pr16/dmin_sweep` | `dmin_sweep.aig` |
| 17 | 143 | `seed5/gpu1/pr16/d17_sweep` | `d17_sweep.aig` |
| 18 | 141 | `seed5/gpu1/pr16/d18_polish` | `d18_polish.aig` |
| 19 | 138 | `seed5/gpu1/pr16/d19_sweep` | `d19_sweep.aig` |
| 20 | 136 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 128 | `fam/sweep3/g0/d21_polish` | `ex280_g0-d21_polish_L21_128.aig` |
| 22 | 120 | `small/d22_sweep` | `d22_sweep.aig` |
| 23 | 118 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 112 | `structured/pp_sklansky_bk_aoi+abcds` | `ex280_pp_sklansky_bk_aoi+abcds.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 71.17 · VBS depths 12 · covered 10 · front steps 9 · min depth 14 (222 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 222 | `seed9/hybrid/recover/recover/L14` | `ex281_L14.aig` |
| 16 | 182 | `seed9/hybrid/recover/recover/L16` | `ex281_L16.aig` |
| 17 | 177 | `seed5/gpu1/pr17/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 171 | `seed5/gpu1/pr17/d18_sweep` | `d18_sweep.aig` |
| 20 | 154 | `gpu-smooth-plus/L24/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 140 | `gpu-smooth-plus/L26/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 129 | `fam/sweep3/s2/d24_polish` | `ex281_s2-d24_polish_L24_129.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 74.25 · VBS depths 12 · covered 10 · front steps 12 · min depth 14 (231 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 231 | `seed8/gpu/critical/critical/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 216 | `seed5/gpu1/pr15/dmin_sweep` | `dmin_sweep.aig` |
| 16 | 194 | `seed8/gpu/critical/critical/L14/d18_sweep` | `d18_sweep.aig` |
| 17 | 193 | `gpu-smooth-vbs/L17/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 186 | `seed7/gpu/wide/remap/L14/d18_polish` | `d18_polish.aig` |
| 20 | 177 | `seed8/gpu/critical/critical/L14/d21_polish` | `d21_polish.aig` |
| 21 | 169 | `fam/gpu3/gpu3/L0/dmin_sweep` | `dmin_sweep.aig` |
| 22 | 156 | `gpu-smooth-plus/L28/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 143 | `fam/sweep3/s3/d24_polish` | `ex282_s3-d24_polish_L24_143.aig` |
| 26 | 136 | `fam/sweep3/s3/d26_polish` | `ex282_s3-d26_polish_L26_136.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 74.27 · VBS depths 11 · covered 10 · front steps 15 · min depth 14 (341 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 341 | `seed8/gpu/critical/critical/L14/dmin_polish` | `dmin_polish.aig` |
| 15 | 325 | `seed8/gpu/critical/critical/L14/d15_polish` | `d15_polish.aig` |
| 16 | 231 | `seed5/gpu1/pr16/dmin_sweep` | `dmin_sweep.aig` |
| 17 | 222 | `gpu-smooth-vbs/L18/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 215 | `best/d18_sweep` | `d18_sweep.aig` |
| 19 | 210 | `seed5/gpu1/pr16/d20_sweep` | `d20_sweep.aig` |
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

score 75.94 · VBS depths 17 · covered 15 · front steps 14 · min depth 15 (487 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 487 | `seed9/hybrid/recover/recover/L15` | `ex284_L15.aig` |
| 16 | 256 | `seed9/hybrid/recover/recover/L16` | `ex284_L16.aig` |
| 17 | 242 | `seed5/gpu1/pr17/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 226 | `seed5/raw/shallow-abc/d18_226` | `ex284_91c5b0_dmin_sweep_g3.aig` |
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

score 88.00 · VBS depths 4 · covered 4 · front steps 5 · min depth 10 (205 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 205 | `seed9/gpu/recover/recover/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 191 | `seed9/gpu/recover/recover/L10/d11_polish` | `d11_polish.aig` |
| 12 | 183 | `seed8/gpu/rescue/rescue/L10/d12_polish` | `d12_polish.aig` |
| 15 | 171 | `seed9/seed/fused/fused/00` | `ex285_fused_00.aig` |
| 17 | 167 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex286

score 88.00 · VBS depths 7 · covered 7 · front steps 4 · min depth 11 (271 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 271 | `structured/bf_push2+abcg` | `ex286_bf_push2+abcg.aig` |
| 12 | 224 | `best/d12_polish` | `d12_polish.aig` |
| 13 | 213 | `seed9/gpu/fused/fused/00/dmin_polish` | `dmin_polish.aig` |
| 14 | 188 | `structured/bf_aoi+abca` | `ex286_bf_aoi+abca.aig` |

### ex287

score 89.00 · VBS depths 4 · covered 4 · front steps 6 · min depth 11 (265 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 265 | `seed9/hybrid/recover/recover/L11` | `ex287_L11.aig` |
| 12 | 242 | `seed9/hybrid/cone-beam/cone-beam/w20-l12` | `ex287_beam20_l12.aig` |
| 13 | 227 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 213 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 15 | 198 | `seed7/hybrid/wide/remap/L15` | `ex287_l15.aig` |
| 16 | 197 | `structured/bf_maj+abcds` | `ex287_bf_maj+abcds.aig` |

### ex288

score 93.50 · VBS depths 6 · covered 6 · front steps 4 · min depth 11 (332 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 332 | `seed9/gpu/fused/fused/02+abcd/dmin_polish` | `dmin_polish.aig` |
| 12 | 275 | `seed9/gpu/pick/pick/01+abcg/dmin_polish` | `dmin_polish.aig` |
| 13 | 264 | `seed9/gpu/fused/fused/00/d14_sweep` | `d14_sweep.aig` |
| 14 | 239 | `structured/bf_aoi+abca` | `ex288_bf_aoi+abca.aig` |

### ex289

score 86.25 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (366 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 366 | `seed9/gpu/fused/fused/02+abcd/dmin_polish` | `dmin_polish.aig` |
| 12 | 306 | `seed9/gpu/pick/pick/01+abcg/d13_sweep` | `d13_sweep.aig` |
| 13 | 296 | `seed9/gpu/fused/fused/00/dmin_polish` | `dmin_polish.aig` |
| 14 | 267 | `fam/sweep4/ex289_bf_merged_spec1abcds_98d19c_T60-sweep4L14` | `ex289_ex289_bf_merged_spec1abcds_98d19c_T60-sweep4L14.aig` |

### ex290

score 559.75 · VBS depths 4 · covered 4 · front steps 3 · min depth 12 (580 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 580 | `seed9/abc/split/split/1023-1032-0132m5+abc5222` | `cap2-2.aig` |
| 13 | 499 | `fam/gpu4/s0/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 497 | `fam/gpu4/s0/d16_sweep` | `d16_sweep.aig` |

### ex291

score 813.50 · VBS depths 8 · covered 8 · front steps 5 · min depth 12 (735 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 735 | `seed9/gpu/octal/octal/1023m0+abcg/dmin_polish` | `dmin_polish.aig` |
| 13 | 594 | `fam/sweep4/ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13` | `ex291_ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13.aig` |
| 14 | 564 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 560 | `fam/sweep4/plus0_sweep_1ea775_T60-sweep4L15` | `ex291_plus0_sweep_1ea775_T60-sweep4L15.aig` |
| 16 | 559 | `gpu-smooth-plus/L20/plus0_sweep` | `plus0_sweep.aig` |

### ex292

score 956.33 · VBS depths 6 · covered 6 · front steps 4 · min depth 12 (777 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 777 | `seed9/gpu/octal/octal/0123m0+abcg/dmin_polish` | `dmin_polish.aig` |
| 13 | 642 | `seed9/gpu/phase/phase/0123m0+abcr/dmin_polish` | `dmin_polish.aig` |
| 14 | 602 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 599 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex293

score 1053.50 · VBS depths 2 · covered 2 · front steps 3 · min depth 12 (879 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 879 | `seed9/gpu/split/split/0123m0/dmin_polish` | `dmin_polish.aig` |
| 13 | 682 | `fam/gpu4/s1/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 639 | `seed6/gpu/barrel/barrelrev+abca/d14_polish` | `d14_polish.aig` |

### ex294

score 1255.73 · VBS depths 11 · covered 11 · front steps 5 · min depth 12 (940 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 940 | `seed9/gpu/split/split/0123m0/dmin_polish` | `dmin_polish.aig` |
| 13 | 737 | `seed6/gpu/barrel/barrelrev+abca/dmin_polish` | `dmin_polish.aig` |
| 14 | 685 | `fam/gpu4/s1/d14_sweep` | `d14_sweep.aig` |
| 16 | 682 | `fam/gpu4/s0/d16_polish` | `d16_polish.aig` |
| 17 | 681 | `fam/gpu4/s0/d17_polish` | `d17_polish.aig` |

### ex295

score 87.20 · VBS depths 49 · covered 49 · front steps 19 · min depth 13 (8921 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 8921 | `seed9/seed/lut4/lut4/banks` | `ex295.aig` |
| 15 | 8627 | `seed7/hybrid/wide/remap/L15` | `ex295_l15.aig` |
| 16 | 8291 | `gpu-smooth-vbs/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 8256 | `gpu-smooth-vbs/L23/d17_polish` | `d17_polish.aig` |
| 18 | 8255 | `gpu-smooth-vbs/L23/d45_sweep` | `d45_sweep.aig` |
| 19 | 8254 | `gpu-smooth-vbs/L23/d102_sweep` | `d102_sweep.aig` |
| 21 | 8218 | `gpu-smooth-vbs/L23/d161_polish` | `d161_polish.aig` |
| 22 | 8215 | `gpu-smooth-vbs/L23/d102_polish` | `d102_polish.aig` |
| 51 | 1611 | `seed9/gpu/torus-skip/torus/skip+abceight/dmin_polish` | `dmin_polish.aig` |
| 52 | 1588 | `seed9/gpu/torus-skip/torus/skip+abceight/d52_polish` | `d52_polish.aig` |
| 53 | 1570 | `seed9/gpu/torus-skip/torus/skip+abck6c8/d53_polish` | `d53_polish.aig` |
| 57 | 1523 | `seed9/abc/torus-skip/torus/skip+abcd` | `ex295_skip+abcd.aig` |
| 60 | 1465 | `seed9/abc/torus-axis/torus/axis+abcs` | `ex295_axis+abcs.aig` |
| 61 | 1380 | `seed9/abc/torus-bridge/torus/bridge+abcs` | `ex295_bridge+abcs.aig` |
| 62 | 1292 | `seed9/gpu/torus-skip/torus/skip+abck6c8/d62_polish` | `d62_polish.aig` |
| 63 | 1262 | `seed9/gpu/torus-axis/torus/axis/d63_polish` | `d63_polish.aig` |
| 70 | 1249 | `seed9/gpu/torus-skip/torus/skip+abck6c8/d73_sweep` | `d73_sweep.aig` |
| 72 | 1176 | `seed7/gpu/ca-smdom/smdom/K1+abc2/dmin_polish` | `dmin_polish.aig` |
| 73 | 1158 | `seed7/gpu/ca-smdom/smdom/K1+abc2/d102_sweep` | `d102_sweep.aig` |

### ex296

score 69.86 · VBS depths 7 · covered 7 · front steps 14 · min depth 14 (11511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11511 | `seed9/hybrid/cone-beam/cone-beam/w20-l14` | `ex296_beam20_l14.aig` |
| 15 | 9164 | `seed7/gpu/wide/remap/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 9084 | `seed7/gpu/wide/remap/L15/d16_polish` | `d16_polish.aig` |
| 18 | 9071 | `fam/gpu3/gpu3/L3/d21_sweep` | `d21_sweep.aig` |
| 20 | 9051 | `seed7/gpu/wide/remap/L15/d27_polish` | `d27_polish.aig` |
| 21 | 9047 | `fam/gpu3/gpu3/L3/d27_polish` | `d27_polish.aig` |
| 49 | 1327 | `seed9/gpu/torus-skip/torus/skip+abck6c24/dmin_polish` | `dmin_polish.aig` |
| 50 | 1209 | `seed9/gpu/torus-skip/torus/skip+abcd/dmin_polish` | `dmin_polish.aig` |
| 64 | 1175 | `gpu-smooth-plus/L64/plus0_polish` | `plus0_polish.aig` |
| 65 | 1172 | `gpu-smooth-plus/L73/dmin_polish` | `dmin_polish.aig` |
| 66 | 1119 | `gpu-smooth-plus/L64/plus2_polish` | `plus2_polish.aig` |
| 69 | 1092 | `gpu-smooth-plus/L64/plus5_polish` | `plus5_polish.aig` |
| 73 | 1061 | `gpu-smooth-plus/L73/plus0_polish` | `plus0_polish.aig` |
| 80 | 1057 | `gpu-smooth-plus/L80/plus0_polish` | `plus0_polish.aig` |

### ex297

score 129.29 · VBS depths 34 · covered 33 · front steps 23 · min depth 16 (33340 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 33340 | `seed9/seed/lut4/lut4/banks` | `ex297.aig` |
| 19 | 32767 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 32437 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 32414 | `gpu-smooth-vbs/L22/d22_polish` | `d22_polish.aig` |
| 25 | 32381 | `seed7/hybrid/choices/choices/L36` | `ex297_36.aig` |
| 67 | 2742 | `seed9/gpu/recover/recover/L67/dmin_polish` | `dmin_polish.aig` |
| 71 | 2414 | `seed7/gpu/ca-smdom/smdom/K3+abc1/dmin_polish` | `dmin_polish.aig` |
| 73 | 2336 | `seed7/gpu/ca-smdom/smdom/K3+abc1/d73_polish` | `d73_polish.aig` |
| 74 | 2310 | `seed6/gpu/majunroll/majunroll/abcDD+abc/d74_polish` | `d74_polish.aig` |
| 75 | 2240 | `seed7/abc/ca-swin/swin/K3+abc3` | `ex297_swin_K3+abc3.aig` |
| 76 | 2146 | `seed7/hybrid/wide/remap/L77` | `ex297_l77.aig` |
| 77 | 2115 | `seed7/gpu/ca-smdom/smdom/K3+abc1/d77_polish` | `d77_polish.aig` |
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

score 67.31 · VBS depths 16 · covered 16 · front steps 10 · min depth 16 (42056 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 42056 | `gpu-smooth-vbs/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 35620 | `seed9/seed/lut4/lut4/banks` | `ex298.aig` |
| 57 | 1844 | `seed9/gpu/torus-skip/torus/skip+abck6c24/dmin_polish` | `dmin_polish.aig` |
| 61 | 1765 | `seed9/abc/torus-skip/torus/skip+abcd` | `ex298_skip+abcd.aig` |
| 62 | 1635 | `seed9/gpu/torus-axis/torus/axis+abcd/dmin_polish` | `dmin_polish.aig` |
| 75 | 1615 | `gpu-smooth-plus/L87/dmin_polish` | `dmin_polish.aig` |
| 78 | 1591 | `seed9/seed/torus-axis/torus/axis` | `ex298_axis.aig` |
| 84 | 1470 | `gpu-smooth-plus/L84/plus0_polish` | `plus0_polish.aig` |
| 86 | 1469 | `gpu-smooth-plus/L87/plus2_sweep` | `plus2_sweep.aig` |
| 87 | 1466 | `gpu-smooth-plus/L87/plus0_polish` | `plus0_polish.aig` |

### ex299

score 280.22 · VBS depths 46 · covered 45 · front steps 20 · min depth 18 (161354 AND)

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
| 73 | 8591 | `seed7/hybrid/wide/remap/L73` | `ex299_l73.aig` |
| 74 | 4660 | `seed7/hybrid/wide/remap/L75` | `ex299_l75.aig` |
| 81 | 3274 | `seed7/gpu/ca-smdom/smdom/K3+abc1/dmin_polish` | `dmin_polish.aig` |
| 82 | 3250 | `seed7/gpu/ca-smdom/smdom/K3+abc1/d82_polish` | `d82_polish.aig` |
| 85 | 2845 | `seed6/gpu/majunroll/majunroll/abcDD+abc/dmin_polish` | `dmin_polish.aig` |
| 86 | 2826 | `seed6/gpu/majunroll/majunroll/abcDD+abc/d86_polish` | `d86_polish.aig` |
| 88 | 2648 | `seed9/hybrid/recover/recover/L88` | `ex299_L88.aig` |
| 91 | 2542 | `gpu-smooth-plus/L95/dmin_polish` | `dmin_polish.aig` |
| 92 | 2482 | `gpu-smooth-plus/L108/dmin_polish` | `dmin_polish.aig` |
| 95 | 2265 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 96 | 2080 | `seed7/gpu/ca-smdom/smdom/K1+abc2/dmin_polish` | `dmin_polish.aig` |
| 97 | 2056 | `seed7/gpu/ca-smdom/smdom/K1+abc2/d103_sweep` | `d103_sweep.aig` |
