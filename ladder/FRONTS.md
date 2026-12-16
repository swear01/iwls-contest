# Verified fronts：每個深度上的最小 AND 與它的來源

本表由實驗目錄的 `scripts/front_report.py` 匯出。每個點都已對原始真值表通過 ABC `&cec`。
執行 `python3 scripts/score_ladder.py` 可用固定的 2,186 個 VBS 深度重算本次分數。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
  第十三輪的來源以 `seed13/` 開頭，詳見 [第十三輪研究](seed13/README.md)。
  第十二輪的來源以 `seed12/` 開頭，詳見 [第十二輪研究](seed12/README.md)。
  第十一輪的來源以 `seed11/` 開頭，詳見 [第十一輪研究](seed11/README.md)。
  第十輪的來源以 `seed10/` 開頭，詳見 [第十輪研究](seed10/README.md)。
  第九輪的來源以 `seed9/` 開頭，詳見 [第九輪研究](seed9/README.md)。
  第八輪的來源以 `seed8/` 開頭，詳見 [第八輪研究](seed8/README.md)。
  第七輪的來源以 `seed7/` 開頭，詳見 [第七輪研究](seed7/README.md)。
  第六輪的來源以 `seed6/` 開頭，詳見 [候選紀錄](seed6/README.md)。
  `seed5/gpuN/…` 是第五輪第 N 批 GPU 結果，`seed5/raw/…` 是送入 GPU 前的結果。
  `gpu-*/…` 是 GPU 階段（`polish_compare.py`）的分支，`-dc2/-dg6/-rs` 等後綴是 ABC 後處理。

## 各家族／階段貢獻的前緣點數

| family / stage | front steps |
|---|---:|
| `seed13` | 1304 |
| `seed12` | 170 |
| `seed11` | 48 |
| `seed10` | 36 |
| `gpu-smooth-plus` | 25 |
| `seed9` | 22 |
| `seed7` | 19 |
| `seed8` | 9 |
| `gpu-smooth-vbs` | 7 |
| `structured` | 5 |
| `gpu3` | 4 |
| `gpu4` | 3 |
| `small` | 3 |
| `sweep4` | 3 |
| `d23a114431` | 1 |
| `gpu2` | 1 |

## 逐題前緣

### ex200

score 94.31 · VBS depths 54 · covered 54 · front steps 24 · min depth 13 (3681 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3681 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex200d13p1.aig` |
| 14 | 3657 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex200d14p1.aig` |
| 25 | 2615 | `seed13/hybrid/finalmix/finalmix/area25` | `ex200_area25.aig` |
| 26 | 1994 | `seed13/hybrid/finalmix/finalmix/area26` | `ex200_area26.aig` |
| 27 | 1796 | `seed13/hybrid/divisors/divisors/area27` | `ex200_area27.aig` |
| 28 | 1576 | `seed13/hybrid/finalmix/finalmix/area28` | `ex200_area28.aig` |
| 29 | 1553 | `seed13/hybrid/finalmix/finalmix/area29` | `ex200_area29.aig` |
| 30 | 1543 | `seed13/hybrid/local/local/area30` | `ex200_area30.aig` |
| 31 | 1439 | `seed13/hybrid/finalmix/finalmix/area31` | `ex200_area31.aig` |
| 32 | 1435 | `seed13/hybrid/finalmix/finalmix/area32` | `ex200_area32.aig` |
| 35 | 1382 | `seed13/hybrid/finalmix/finalmix/depth36` | `ex200_depth36.aig` |
| 36 | 1365 | `seed13/hybrid/finalmix/finalmix/area36` | `ex200_area36.aig` |
| 37 | 1238 | `seed13/hybrid/finalmix/finalmix/depth38` | `ex200_depth38.aig` |
| 38 | 1224 | `seed13/hybrid/finalmix/finalmix/area38` | `ex200_area38.aig` |
| 41 | 1222 | `seed13/hybrid/finalmix/finalmix/depth42` | `ex200_depth42.aig` |
| 42 | 1217 | `seed13/hybrid/finalmix/finalmix/area42` | `ex200_area42.aig` |
| 43 | 1189 | `seed13/hybrid/finalmix/finalmix/area43` | `ex200_area43.aig` |
| 44 | 1181 | `seed13/hybrid/refine/refine/p2c14` | `ex200_care14.aig` |
| 46 | 1171 | `seed13/hybrid/finalmix/finalmix/area46` | `ex200_area46.aig` |
| 48 | 1160 | `seed13/hybrid/refine/refine/p2c16` | `ex200_care16.aig` |
| 51 | 1146 | `seed13/hybrid/finalmix/finalmix/area51` | `ex200_area51.aig` |
| 56 | 1138 | `seed13/hybrid/finalmix/finalmix/area56` | `ex200_area56.aig` |
| 60 | 1128 | `seed13/hybrid/repeat/repeat/d52c60r2` | `ex200_d52c60r2.aig` |
| 76 | 1117 | `seed13/hybrid/repeat/repeat/d68c76r2` | `ex200_d68c76r2.aig` |

### ex201

score 87.69 · VBS depths 32 · covered 32 · front steps 24 · min depth 12 (1665 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1665 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex201d12p3.aig` |
| 13 | 1624 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex201d13p3.aig` |
| 14 | 1609 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex201d14p3.aig` |
| 18 | 1249 | `seed13/hybrid/refine/refine/p1c2` | `ex201_care2.aig` |
| 19 | 1097 | `seed13/hybrid/repeat/repeat/d19c19r2` | `ex201_d19c19r2.aig` |
| 20 | 901 | `seed13/hybrid/finalmix/finalmix/area20` | `ex201_area20.aig` |
| 21 | 763 | `seed13/hybrid/refine/refine/p1c5` | `ex201_care5.aig` |
| 22 | 750 | `seed13/hybrid/repeat/repeat/d22c22r2` | `ex201_d22c22r2.aig` |
| 23 | 712 | `seed13/hybrid/finalmix/finalmix/area23` | `ex201_area23.aig` |
| 24 | 706 | `seed13/hybrid/repeat/repeat/d24c24r1` | `ex201_d24c24r1.aig` |
| 25 | 694 | `seed13/hybrid/xorcare/xorcare/d25p2` | `ex201_d25p2.aig` |
| 26 | 685 | `seed13/hybrid/repeat/repeat/d26c26r2` | `ex201_d26c26r2.aig` |
| 27 | 672 | `seed13/hybrid/refine/refine/p1slack27` | `ex201_slack27.aig` |
| 28 | 670 | `seed13/hybrid/repeat/repeat/d27c28r0` | `ex201_d27c28r0.aig` |
| 29 | 658 | `seed13/hybrid/refine/refine/p2c11` | `ex201_care11.aig` |
| 30 | 651 | `seed13/hybrid/refine/refine/p0c12` | `ex201_care12.aig` |
| 31 | 649 | `seed13/hybrid/xorcare/xorcare/d31p2` | `ex201_d31p2.aig` |
| 33 | 643 | `seed13/hybrid/repeat/repeat/d31c33r2` | `ex201_d31c33r2.aig` |
| 34 | 639 | `seed13/hybrid/xorcare/xorcare/d34p3` | `ex201_d34p3.aig` |
| 36 | 635 | `seed13/hybrid/local/local/area38` | `ex201_area38.aig` |
| 37 | 632 | `seed13/hybrid/local/local/area39` | `ex201_area39.aig` |
| 42 | 631 | `seed13/hybrid/repeat/repeat/d34c42r2` | `ex201_d34c42r2.aig` |
| 46 | 627 | `seed13/hybrid/xorcare/xorcare/d46p3` | `ex201_d46p3.aig` |
| 50 | 625 | `seed13/hybrid/local/local/area51` | `ex201_area51.aig` |

### ex202

score 96.50 · VBS depths 40 · covered 40 · front steps 17 · min depth 13 (3723 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3723 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex202d13p1.aig` |
| 14 | 3683 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex202d14p1.aig` |
| 27 | 1980 | `seed13/hybrid/local/local/area27` | `ex202_area27.aig` |
| 28 | 1735 | `seed13/hybrid/divisors/divisors/area28` | `ex202_area28.aig` |
| 31 | 1713 | `seed13/hybrid/extend/extend/d28c31r0` | `ex202_d28c31r0.aig` |
| 32 | 1437 | `seed13/hybrid/refine/refine/p2c4` | `ex202_care4.aig` |
| 34 | 1344 | `seed13/hybrid/finalmix/finalmix/area34` | `ex202_area34.aig` |
| 35 | 1322 | `seed13/hybrid/finalmix/finalmix/area35` | `ex202_area35.aig` |
| 36 | 1312 | `seed13/hybrid/finalmix/finalmix/area36` | `ex202_area36.aig` |
| 37 | 1282 | `seed13/hybrid/refine/refine/p2c7` | `ex202_care7.aig` |
| 38 | 1260 | `seed13/hybrid/refine/refine/p2c8` | `ex202_care8.aig` |
| 42 | 1250 | `seed13/hybrid/local/local/area43` | `ex202_area43.aig` |
| 46 | 1197 | `seed13/hybrid/finalmix/finalmix/depth46` | `ex202_depth46.aig` |
| 48 | 1159 | `seed13/hybrid/finalmix/finalmix/area48` | `ex202_area48.aig` |
| 50 | 1145 | `seed13/hybrid/refine/refine/p2c12` | `ex202_care12.aig` |
| 52 | 1136 | `seed13/hybrid/repeat/repeat/d48c52r2` | `ex202_d48c52r2.aig` |
| 58 | 1118 | `seed13/hybrid/repeat/repeat/d50c58r2` | `ex202_d50c58r2.aig` |

### ex203

score 120.50 · VBS depths 50 · covered 50 · front steps 31 · min depth 15 (5304 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5304 | `seed13/hybrid/local/local/area15` | `ex203_area15.aig` |
| 16 | 5066 | `seed13/hybrid/local/local/area16` | `ex203_area16.aig` |
| 17 | 4237 | `seed13/hybrid/local/local/area17` | `ex203_area17.aig` |
| 18 | 4141 | `seed13/hybrid/divisors/divisors/area18` | `ex203_area18.aig` |
| 19 | 3889 | `seed12/hybrid/fuse/fuse/area19` | `ex203_area19.aig` |
| 20 | 3863 | `seed12/hybrid/refine/refine/p1slack20` | `ex203_slack20.aig` |
| 25 | 2861 | `seed13/hybrid/finalmix/finalmix/depth25` | `ex203_depth25.aig` |
| 26 | 2758 | `seed13/hybrid/widecare/widecare/d26p0` | `ex203_d26p0.aig` |
| 27 | 1569 | `seed13/hybrid/refine/refine/p0c8` | `ex203_care8.aig` |
| 28 | 1408 | `seed13/hybrid/finalmix/finalmix/area28` | `ex203_area28.aig` |
| 29 | 1387 | `seed13/hybrid/finalmix/finalmix/area29` | `ex203_area29.aig` |
| 30 | 1309 | `seed13/hybrid/refine/refine/p2c10` | `ex203_care10.aig` |
| 31 | 1275 | `seed13/hybrid/refine/refine/p2c11` | `ex203_care11.aig` |
| 32 | 1260 | `seed13/hybrid/finalmix/finalmix/area32` | `ex203_area32.aig` |
| 35 | 1258 | `seed13/hybrid/finalmix/finalmix/area35` | `ex203_area35.aig` |
| 40 | 1039 | `seed13/hybrid/refine/refine/p2c13` | `ex203_care13.aig` |
| 41 | 1035 | `seed13/hybrid/refine/refine/p2c14` | `ex203_care14.aig` |
| 43 | 1007 | `seed13/hybrid/finalmix/finalmix/area43` | `ex203_area43.aig` |
| 44 | 988 | `seed13/hybrid/finalmix/finalmix/area44` | `ex203_area44.aig` |
| 46 | 987 | `seed13/hybrid/refine/refine/p0c16` | `ex203_care16.aig` |
| 47 | 972 | `seed13/hybrid/finalmix/finalmix/area47` | `ex203_area47.aig` |
| 50 | 966 | `seed13/hybrid/refine/refine/p1c18` | `ex203_care18.aig` |
| 52 | 960 | `seed13/hybrid/finalmix/finalmix/depth54` | `ex203_depth54.aig` |
| 53 | 952 | `seed13/hybrid/finalmix/finalmix/area54` | `ex203_area54.aig` |
| 55 | 951 | `seed13/hybrid/refine/refine/p1c19` | `ex203_care19.aig` |
| 62 | 942 | `seed13/hybrid/finalmix/finalmix/area62` | `ex203_area62.aig` |
| 63 | 935 | `seed13/hybrid/finalmix/finalmix/area63` | `ex203_area63.aig` |
| 68 | 930 | `seed13/hybrid/finalmix/finalmix/area68` | `ex203_area68.aig` |
| 72 | 929 | `seed13/hybrid/finalmix/finalmix/depth76` | `ex203_depth76.aig` |
| 74 | 923 | `seed13/hybrid/finalmix/finalmix/area75` | `ex203_area75.aig` |
| 75 | 918 | `seed13/hybrid/finalmix/finalmix/area76` | `ex203_area76.aig` |

### ex204

score 98.21 · VBS depths 29 · covered 29 · front steps 26 · min depth 13 (1284 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1284 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex204d13p3.aig` |
| 14 | 1217 | `seed13/hybrid/tightcare/tightcare/d14p2` | `ex204d14p2.aig` |
| 15 | 1138 | `seed13/hybrid/tightcare/tightcare/d15p0` | `ex204d15p0.aig` |
| 16 | 1109 | `seed13/hybrid/finalmix/finalmix/area16` | `ex204_area16.aig` |
| 17 | 1100 | `seed13/hybrid/finalmix/finalmix/area17` | `ex204_area17.aig` |
| 18 | 760 | `seed13/hybrid/finalmix/finalmix/area18` | `ex204_area18.aig` |
| 19 | 735 | `seed13/hybrid/finalmix/finalmix/area19` | `ex204_area19.aig` |
| 21 | 730 | `seed13/hybrid/finalmix/finalmix/depth22` | `ex204_depth22.aig` |
| 22 | 727 | `seed13/hybrid/finalmix/finalmix/depth23` | `ex204_depth23.aig` |
| 23 | 724 | `seed13/hybrid/local/local/area24` | `ex204_area24.aig` |
| 24 | 717 | `seed13/hybrid/finalmix/finalmix/area24` | `ex204_area24.aig` |
| 25 | 647 | `seed13/hybrid/refine/refine/p2c6` | `ex204_care6.aig` |
| 27 | 635 | `seed13/hybrid/repeat/repeat/d27c27r2` | `ex204_d27c27r2.aig` |
| 28 | 585 | `seed13/hybrid/repeat/repeat/d28c28r5` | `ex204_d28c28r5.aig` |
| 29 | 569 | `seed13/hybrid/refine/refine/p2c8` | `ex204_care8.aig` |
| 30 | 561 | `seed13/hybrid/finalmix/finalmix/area30` | `ex204_area30.aig` |
| 37 | 559 | `seed13/hybrid/finalmix/finalmix/area37` | `ex204_area37.aig` |
| 38 | 558 | `seed13/hybrid/repeat/repeat/d30c38r5` | `ex204_d30c38r5.aig` |
| 39 | 553 | `seed13/hybrid/finalmix/finalmix/area39` | `ex204_area39.aig` |
| 43 | 546 | `seed13/hybrid/repeat/repeat/d40c43r4` | `ex204_d40c43r4.aig` |
| 44 | 540 | `seed13/hybrid/refine/refine/p2c12` | `ex204_care12.aig` |
| 46 | 536 | `seed13/hybrid/refine/refine/p0c13` | `ex204_care13.aig` |
| 47 | 534 | `seed13/hybrid/refine/refine/p1c14` | `ex204_care14.aig` |
| 51 | 533 | `seed13/hybrid/repeat/repeat/d44c52r5` | `ex204_d44c52r5.aig` |
| 52 | 527 | `seed13/hybrid/finalmix/finalmix/area54` | `ex204_area54.aig` |
| 55 | 519 | `seed13/hybrid/repeat/repeat/d47c55r5` | `ex204_d47c55r5.aig` |

### ex205

score 109.28 · VBS depths 46 · covered 46 · front steps 26 · min depth 15 (5204 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5204 | `seed12/hybrid/share/share/area15` | `ex205_area15.aig` |
| 16 | 4656 | `seed13/hybrid/local/local/area16` | `ex205_area16.aig` |
| 17 | 4559 | `seed13/hybrid/finalmix/finalmix/area17` | `ex205_area17.aig` |
| 18 | 4451 | `seed13/hybrid/local/local/area18` | `ex205_area18.aig` |
| 21 | 4414 | `seed13/hybrid/finalmix/finalmix/area21` | `ex205_area21.aig` |
| 22 | 4389 | `seed13/hybrid/divisors/divisors/area22` | `ex205_area22.aig` |
| 26 | 2714 | `seed13/hybrid/divisors/divisors/area26` | `ex205_area26.aig` |
| 27 | 1621 | `seed13/hybrid/divisors/divisors/area27` | `ex205_area27.aig` |
| 28 | 1407 | `seed13/hybrid/refine/refine/p1c8` | `ex205_care8.aig` |
| 29 | 1334 | `seed13/hybrid/refine/refine/p2c9` | `ex205_care9.aig` |
| 30 | 1310 | `seed13/hybrid/finalmix/finalmix/area30` | `ex205_area30.aig` |
| 34 | 1303 | `seed13/hybrid/finalmix/finalmix/depth34` | `ex205_depth34.aig` |
| 35 | 1220 | `seed13/hybrid/finalmix/finalmix/area35` | `ex205_area35.aig` |
| 39 | 956 | `seed13/hybrid/refine/refine/p2c12` | `ex205_care12.aig` |
| 41 | 950 | `seed13/hybrid/refine/refine/p2c13` | `ex205_care13.aig` |
| 44 | 944 | `seed13/hybrid/finalmix/finalmix/depth45` | `ex205_depth45.aig` |
| 45 | 929 | `seed13/hybrid/finalmix/finalmix/area45` | `ex205_area45.aig` |
| 46 | 921 | `seed13/hybrid/finalmix/finalmix/area46` | `ex205_area46.aig` |
| 47 | 909 | `seed13/hybrid/finalmix/finalmix/area47` | `ex205_area47.aig` |
| 48 | 908 | `seed13/hybrid/repeat/repeat/d46c48r2` | `ex205_d46c48r2.aig` |
| 49 | 897 | `seed13/hybrid/finalmix/finalmix/area49` | `ex205_area49.aig` |
| 57 | 888 | `seed13/hybrid/repeat/repeat/d49c57r2` | `ex205_d49c57r2.aig` |
| 58 | 877 | `seed13/hybrid/refine/refine/p1c17` | `ex205_care17.aig` |
| 59 | 871 | `seed13/hybrid/refine/refine/p1c18` | `ex205_care18.aig` |
| 63 | 868 | `seed13/hybrid/finalmix/finalmix/depth67` | `ex205_depth67.aig` |
| 65 | 856 | `seed13/hybrid/finalmix/finalmix/area67` | `ex205_area67.aig` |

### ex206

score 207.35 · VBS depths 37 · covered 37 · front steps 25 · min depth 16 (34076 AND)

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
| 43 | 11467 | `seed10/seed/direct/direct/one` | `ex206-direct-one.aig` |
| 44 | 11188 | `seed10/seed/direct/direct/two` | `ex206-direct-two.aig` |
| 53 | 10674 | `seed10/abc/steps/steps/two+abc` | `ex206-steps-two.abc.aig` |
| 60 | 10109 | `seed10/seed/steer/steer/flat` | `ex206-steer-flat.aig` |
| 65 | 9307 | `seed10/abc/steer/steer/flat+abc` | `ex206-steer-flat.abc.aig` |
| 67 | 5647 | `seed13/hybrid/finalmix/finalmix/area67` | `ex206_area67.aig` |
| 70 | 5175 | `seed13/hybrid/finalmix/finalmix/depth70` | `ex206_depth70.aig` |
| 73 | 4146 | `seed13/hybrid/finalmix/finalmix/area73` | `ex206_area73.aig` |
| 90 | 3848 | `seed13/hybrid/local/local/area90` | `ex206_area90.aig` |
| 91 | 3841 | `seed13/hybrid/local/local/area91` | `ex206_area91.aig` |
| 103 | 3836 | `seed13/hybrid/finalmix/finalmix/area103` | `ex206_area103.aig` |
| 104 | 3832 | `seed12/hybrid/refine/refine/p1slack104` | `ex206_slack104.aig` |
| 107 | 3813 | `seed12/hybrid/fuse/fuse/area107` | `ex206_area107.aig` |
| 112 | 3773 | `seed13/hybrid/local/local/area112` | `ex206_area112.aig` |
| 114 | 3751 | `seed13/hybrid/local/local/depth118` | `ex206_depth118.aig` |
| 115 | 3748 | `seed12/hybrid/finalmix/finalmix/area115` | `ex206_area115.aig` |
| 118 | 3732 | `seed12/hybrid/fuse/fuse/area118` | `ex206_area118.aig` |

### ex207

score 167.18 · VBS depths 49 · covered 49 · front steps 28 · min depth 16 (38361 AND)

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
| 43 | 13621 | `seed10/seed/direct/direct/one` | `ex207-direct-one.aig` |
| 44 | 12792 | `seed10/seed/direct/direct/two` | `ex207-direct-two.aig` |
| 52 | 12100 | `seed10/abc/steps/steps/two+abc` | `ex207-steps-two.abc.aig` |
| 59 | 10589 | `seed10/seed/steer/steer/flat` | `ex207-steer-flat.aig` |
| 64 | 9732 | `seed10/abc/steer/steer/flat+abc` | `ex207-steer-flat.abc.aig` |
| 66 | 5255 | `seed13/hybrid/finalmix/finalmix/area66` | `ex207_area66.aig` |
| 67 | 5243 | `seed13/hybrid/finalmix/finalmix/area67` | `ex207_area67.aig` |
| 70 | 5164 | `seed13/hybrid/finalmix/finalmix/area70` | `ex207_area70.aig` |
| 72 | 5151 | `seed13/hybrid/finalmix/finalmix/area72` | `ex207_area72.aig` |
| 80 | 5116 | `seed13/hybrid/finalmix/finalmix/area80` | `ex207_area80.aig` |
| 85 | 4921 | `seed13/hybrid/finalmix/finalmix/area85` | `ex207_area85.aig` |
| 86 | 4909 | `seed13/hybrid/finalmix/finalmix/area86` | `ex207_area86.aig` |
| 88 | 4896 | `seed13/hybrid/finalmix/finalmix/area88` | `ex207_area88.aig` |
| 89 | 4871 | `seed13/hybrid/finalmix/finalmix/area89` | `ex207_area89.aig` |
| 94 | 4525 | `seed13/hybrid/local/local/area94` | `ex207_area94.aig` |
| 95 | 4521 | `seed13/hybrid/divisors/divisors/area95` | `ex207_area95.aig` |
| 110 | 4484 | `seed13/hybrid/finalmix/finalmix/area110` | `ex207_area110.aig` |
| 111 | 4475 | `seed13/hybrid/local/local/area111` | `ex207_area111.aig` |
| 112 | 4444 | `seed13/hybrid/local/local/area112` | `ex207_area112.aig` |
| 117 | 4430 | `seed13/hybrid/local/local/area117` | `ex207_area117.aig` |

### ex208

score 91.75 · VBS depths 8 · covered 8 · front steps 15 · min depth 12 (2037 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2037 | `seed13/hybrid/tightcare/tightcare/d12p1` | `ex208d12p1.aig` |
| 13 | 2003 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex208d13p1.aig` |
| 26 | 1829 | `seed13/hybrid/finalmix/finalmix/area26` | `ex208_area26.aig` |
| 30 | 1811 | `seed13/hybrid/extend/extend/d26c30r0` | `ex208_d26c30r0.aig` |
| 31 | 1619 | `seed13/hybrid/finalmix/finalmix/depth31` | `ex208_depth31.aig` |
| 33 | 1603 | `seed13/hybrid/finalmix/finalmix/area33` | `ex208_area33.aig` |
| 34 | 1464 | `seed13/hybrid/refine/refine/p2c4` | `ex208_care4.aig` |
| 39 | 1415 | `seed13/hybrid/refine/refine/p2c5` | `ex208_care5.aig` |
| 41 | 1397 | `seed13/hybrid/finalmix/finalmix/area41` | `ex208_area41.aig` |
| 42 | 1394 | `seed13/hybrid/refine/refine/p2c7` | `ex208_care7.aig` |
| 44 | 1392 | `seed13/hybrid/finalmix/finalmix/depth45` | `ex208_depth45.aig` |
| 45 | 1382 | `seed13/hybrid/finalmix/finalmix/area45` | `ex208_area45.aig` |
| 47 | 1379 | `seed13/hybrid/finalmix/finalmix/area47` | `ex208_area47.aig` |
| 50 | 1369 | `seed13/hybrid/refine/refine/p2c11` | `ex208_care11.aig` |
| 59 | 1360 | `seed13/hybrid/refine/refine/p2c12` | `ex208_care12.aig` |

### ex209

score 93.30 · VBS depths 23 · covered 23 · front steps 12 · min depth 11 (627 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 627 | `seed13/hybrid/tightcare/tightcare/d11p3` | `ex209d11p3.aig` |
| 12 | 613 | `seed13/hybrid/xorcare/xorcare/d12p0` | `ex209_d12p0.aig` |
| 13 | 606 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex209d13p1.aig` |
| 16 | 484 | `seed13/hybrid/repeat/repeat/d16c16r5` | `ex209_d16c16r5.aig` |
| 17 | 475 | `seed13/hybrid/repeat/repeat/d17c17r5` | `ex209_d17c17r5.aig` |
| 18 | 452 | `seed13/hybrid/repeat/repeat/d18c18r5` | `ex209_d18c18r5.aig` |
| 19 | 444 | `seed13/hybrid/xorcare/xorcare/d19p2` | `ex209_d19p2.aig` |
| 20 | 438 | `seed12/hybrid/products/products/d20p3` | `ex209_d20p3.aig` |
| 21 | 435 | `seed13/hybrid/repeat/repeat/d20c21r3` | `ex209_d20c21r3.aig` |
| 22 | 431 | `seed12/hybrid/products/products/d22p5` | `ex209_d22p5.aig` |
| 24 | 427 | `seed13/hybrid/finalmix/finalmix/area24` | `ex209_area24.aig` |
| 26 | 423 | `seed13/hybrid/repeat/repeat/d21c26r4` | `ex209_d21c26r4.aig` |

### ex210

score 87.00 · VBS depths 6 · covered 6 · front steps 12 · min depth 13 (2294 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2294 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex210d13p1.aig` |
| 14 | 2278 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex210d14p1.aig` |
| 15 | 2251 | `seed13/hybrid/tightcare/tightcare/d15p1` | `ex210d15p1.aig` |
| 23 | 2208 | `seed13/hybrid/divisors/divisors/area23` | `ex210_area23.aig` |
| 28 | 2192 | `seed13/hybrid/extend/extend/d23c28r0` | `ex210_d23c28r0.aig` |
| 36 | 2139 | `seed13/hybrid/divisors/divisors/area36` | `ex210_area36.aig` |
| 38 | 2135 | `seed13/hybrid/widecare/widecare/d38p0` | `ex210_d38p0.aig` |
| 40 | 2119 | `seed13/hybrid/local/local/area40` | `ex210_area40.aig` |
| 42 | 2114 | `seed13/hybrid/refine/refine/p2slack42` | `ex210_slack42.aig` |
| 43 | 2112 | `seed13/hybrid/local/local/area43` | `ex210_area43.aig` |
| 45 | 2111 | `seed13/hybrid/extend/extend/d40c45r0` | `ex210_d40c45r0.aig` |
| 47 | 2104 | `seed13/hybrid/extend/extend/d42c47r0` | `ex210_d42c47r0.aig` |

### ex211

score 89.92 · VBS depths 12 · covered 12 · front steps 12 · min depth 8 (264 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 264 | `seed13/hybrid/repeat/repeat/d8c8r8` | `ex211_d8c8r8.aig` |
| 9 | 231 | `seed12/hybrid/extract/extract/d9r2` | `ex211-9.aig` |
| 10 | 228 | `seed13/hybrid/tightcare/tightcare/d10p4` | `ex211d10p4.aig` |
| 11 | 225 | `seed13/hybrid/finalmix/finalmix/area11` | `ex211_area11.aig` |
| 12 | 205 | `seed13/hybrid/repeat/repeat/d12c12r2` | `ex211_d12c12r2.aig` |
| 13 | 197 | `seed13/hybrid/xorcare/xorcare/d13p10` | `ex211_d13p10.aig` |
| 14 | 193 | `seed13/hybrid/repeat/repeat/d13c14r3` | `ex211_d13c14r3.aig` |
| 15 | 189 | `seed13/hybrid/xorcare/xorcare/d15p9` | `ex211_d15p9.aig` |
| 17 | 183 | `seed13/hybrid/repeat/repeat/d15c17r11` | `ex211_d15c17r11.aig` |
| 19 | 181 | `seed13/hybrid/repeat/repeat/d19c20r11` | `ex211_d19c20r11.aig` |
| 20 | 180 | `seed13/hybrid/repeat/repeat/d19c20r12` | `ex211_d19c20r12.aig` |
| 27 | 179 | `seed13/hybrid/finalmix/finalmix/area28` | `ex211_area28.aig` |

### ex212

score 90.12 · VBS depths 16 · covered 16 · front steps 9 · min depth 8 (312 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 312 | `seed13/hybrid/tightcare/tightcare/d8p1` | `ex212d8p1.aig` |
| 9 | 249 | `seed11/gpu/FracBias/FracBias/k0+abcG/dmin_polish` | `dmin_polish.aig` |
| 10 | 245 | `seed13/hybrid/finalmix/finalmix/area10` | `ex212_area10.aig` |
| 11 | 197 | `seed13/hybrid/repeat/repeat/d11c11r6` | `ex212_d11c11r6.aig` |
| 12 | 187 | `seed13/hybrid/xorcare/xorcare/d12p7` | `ex212_d12p7.aig` |
| 16 | 176 | `seed13/hybrid/repeat/repeat/d12c16r10` | `ex212_d12c16r10.aig` |
| 18 | 174 | `seed13/hybrid/repeat/repeat/d17c18r8` | `ex212_d17c18r8.aig` |
| 24 | 173 | `seed13/hybrid/finalmix/finalmix/area25` | `ex212_area25.aig` |
| 26 | 172 | `seed13/hybrid/finalmix/finalmix/area29` | `ex212_area29.aig` |

### ex213

score 84.64 · VBS depths 14 · covered 14 · front steps 11 · min depth 9 (333 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 333 | `seed13/hybrid/tightcare/tightcare/d9p2` | `ex213d9p2.aig` |
| 10 | 297 | `seed13/hybrid/tightcare/tightcare/d10p3` | `ex213d10p3.aig` |
| 11 | 213 | `seed13/hybrid/repeat/repeat/d11c11r9` | `ex213_d11c11r9.aig` |
| 12 | 202 | `seed13/hybrid/refine/refine/p0c3` | `ex213_care3.aig` |
| 13 | 196 | `seed13/hybrid/repeat/repeat/d12c13r12` | `ex213_d12c13r12.aig` |
| 14 | 194 | `seed12/hybrid/products/products/d14p12` | `ex213_d14p12.aig` |
| 15 | 190 | `seed12/hybrid/flex/flex/d15p0` | `ex213_d15p0.aig` |
| 17 | 187 | `seed13/hybrid/finalmix/finalmix/depth19` | `ex213_depth19.aig` |
| 19 | 186 | `seed13/hybrid/repeat/repeat/d15c19r0` | `ex213_d15c19r0.aig` |
| 20 | 184 | `seed13/hybrid/relax/relax/d15c20r3` | `ex213_d15c20r3.aig` |
| 26 | 178 | `seed13/hybrid/finalmix/finalmix/area27` | `ex213_area27.aig` |

### ex214

score 86.07 · VBS depths 15 · covered 15 · front steps 11 · min depth 8 (307 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 307 | `seed13/hybrid/tightcare/tightcare/d8p2` | `ex214d8p2.aig` |
| 9 | 268 | `seed13/hybrid/xorcare/xorcare/d9p2` | `ex214_d9p2.aig` |
| 10 | 262 | `seed13/hybrid/xorcare/xorcare/d10p0` | `ex214_d10p0.aig` |
| 11 | 261 | `seed13/hybrid/repeat/repeat/d10c11r9` | `ex214_d10c11r9.aig` |
| 12 | 237 | `seed12/hybrid/products/products/d12p0` | `ex214_d12p0.aig` |
| 13 | 228 | `seed13/hybrid/refine/refine/p0c4` | `ex214_care4.aig` |
| 15 | 227 | `seed13/hybrid/local/local/area16` | `ex214_area16.aig` |
| 16 | 222 | `seed13/hybrid/finalmix/finalmix/depth17` | `ex214_depth17.aig` |
| 20 | 221 | `seed13/hybrid/local/local/area23` | `ex214_area23.aig` |
| 21 | 220 | `seed13/hybrid/finalmix/finalmix/area26` | `ex214_area26.aig` |
| 24 | 215 | `seed13/hybrid/finalmix/finalmix/area28` | `ex214_area28.aig` |

### ex215

score 95.05 · VBS depths 22 · covered 22 · front steps 13 · min depth 9 (397 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 397 | `seed13/hybrid/tightcare/tightcare/d9p5` | `ex215d9p5.aig` |
| 10 | 333 | `seed12/hybrid/refine/refine/p0c1` | `ex215_care1.aig` |
| 11 | 321 | `seed13/hybrid/tightcare/tightcare/d11p5` | `ex215d11p5.aig` |
| 12 | 255 | `seed13/hybrid/repeat/repeat/d12c12r11` | `ex215_d12c12r11.aig` |
| 13 | 237 | `seed13/hybrid/divisors/divisors/area13` | `ex215_area13.aig` |
| 14 | 230 | `seed13/hybrid/repeat/repeat/d13c14r4` | `ex215_d13c14r4.aig` |
| 15 | 228 | `seed13/hybrid/repeat/repeat/d15c15r11` | `ex215_d15c15r11.aig` |
| 16 | 223 | `seed13/hybrid/xorcare/xorcare/d16p8` | `ex215_d16p8.aig` |
| 18 | 221 | `seed13/hybrid/xorcare/xorcare/d18p1` | `ex215_d18p1.aig` |
| 19 | 219 | `seed13/hybrid/repeat/repeat/d16c19r10` | `ex215_d16c19r10.aig` |
| 20 | 214 | `seed13/hybrid/finalmix/finalmix/area20` | `ex215_area20.aig` |
| 23 | 213 | `seed13/hybrid/refine/refine/p0c10` | `ex215_care10.aig` |
| 27 | 211 | `seed13/hybrid/finalmix/finalmix/area28` | `ex215_area28.aig` |

### ex216

score 87.08 · VBS depths 12 · covered 12 · front steps 11 · min depth 8 (443 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 443 | `seed13/hybrid/tightcare/tightcare/d8p5` | `ex216d8p5.aig` |
| 9 | 351 | `seed13/hybrid/repeat/repeat/d9c9r3` | `ex216_d9c9r3.aig` |
| 10 | 342 | `seed13/hybrid/tightcare/tightcare/d10p1` | `ex216d10p1.aig` |
| 12 | 337 | `seed13/hybrid/local/local/area12` | `ex216_area12.aig` |
| 13 | 305 | `seed13/hybrid/repeat/repeat/d13c13r4` | `ex216_d13c13r4.aig` |
| 14 | 290 | `seed12/hybrid/finalmix/finalmix/area14` | `ex216_area14.aig` |
| 15 | 279 | `seed13/hybrid/refine/refine/p0c5` | `ex216_care5.aig` |
| 17 | 277 | `seed13/hybrid/xorcare/xorcare/d17p3` | `ex216_d17p3.aig` |
| 18 | 268 | `seed13/hybrid/repeat/repeat/d15c18r10` | `ex216_d15c18r10.aig` |
| 23 | 267 | `seed13/hybrid/repeat/repeat/d19c23r10` | `ex216_d19c23r10.aig` |
| 28 | 261 | `seed13/hybrid/repeat/repeat/d20c28r12` | `ex216_d20c28r12.aig` |

### ex217

score 98.64 · VBS depths 22 · covered 22 · front steps 21 · min depth 11 (432 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 432 | `seed13/hybrid/tightcare/tightcare/d11p3` | `ex217d11p3.aig` |
| 12 | 395 | `seed13/hybrid/finalmix/finalmix/area12` | `ex217_area12.aig` |
| 13 | 388 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex217d13p3.aig` |
| 15 | 385 | `seed13/hybrid/finalmix/finalmix/area15` | `ex217_area15.aig` |
| 16 | 380 | `seed13/hybrid/finalmix/finalmix/area16` | `ex217_area16.aig` |
| 17 | 308 | `seed13/hybrid/finalmix/finalmix/area17` | `ex217_area17.aig` |
| 18 | 303 | `seed13/hybrid/repeat/repeat/d18c18r3` | `ex217_d18c18r3.aig` |
| 19 | 295 | `seed13/hybrid/ctrl/ctrl/bothd19` | `ex217d19both1.aig` |
| 20 | 289 | `seed13/hybrid/finalmix/finalmix/depth21` | `ex217_depth21.aig` |
| 21 | 288 | `seed13/hybrid/finalmix/finalmix/area21` | `ex217_area21.aig` |
| 22 | 286 | `seed13/hybrid/relax/relax/d19c22r4` | `ex217_d19c22r4.aig` |
| 23 | 283 | `seed13/hybrid/repeat/repeat/d22c23r3` | `ex217_d22c23r3.aig` |
| 24 | 281 | `seed12/hybrid/finalmix/finalmix/area24` | `ex217_area24.aig` |
| 27 | 279 | `seed13/hybrid/local/local/depth28` | `ex217_depth28.aig` |
| 28 | 273 | `seed13/hybrid/finalmix/finalmix/area28` | `ex217_area28.aig` |
| 34 | 272 | `seed13/hybrid/finalmix/finalmix/area34` | `ex217_area34.aig` |
| 35 | 268 | `seed13/hybrid/finalmix/finalmix/area36` | `ex217_area36.aig` |
| 39 | 267 | `seed13/hybrid/finalmix/finalmix/area40` | `ex217_area40.aig` |
| 41 | 266 | `seed13/hybrid/repeat/repeat/d36c44r9` | `ex217_d36c44r9.aig` |
| 42 | 265 | `seed13/hybrid/repeat/repeat/d36c44r10` | `ex217_d36c44r10.aig` |
| 43 | 263 | `seed13/hybrid/repeat/repeat/d36c44r11` | `ex217_d36c44r11.aig` |

### ex218

score 84.50 · VBS depths 18 · covered 18 · front steps 11 · min depth 8 (498 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 498 | `seed13/hybrid/tightcare/tightcare/d8p6` | `ex218d8p6.aig` |
| 9 | 378 | `seed13/hybrid/tightcare/tightcare/d9p6` | `ex218d9p6.aig` |
| 10 | 338 | `seed13/hybrid/tightcare/tightcare/d10p4` | `ex218d10p4.aig` |
| 11 | 335 | `seed13/hybrid/finalmix/finalmix/area11` | `ex218_area11.aig` |
| 12 | 323 | `seed13/hybrid/finalmix/finalmix/area12` | `ex218_area12.aig` |
| 13 | 317 | `seed13/hybrid/refine/refine/p0c4` | `ex218_care4.aig` |
| 14 | 313 | `seed13/hybrid/xorcare/xorcare/d14p4` | `ex218_d14p4.aig` |
| 15 | 307 | `seed13/hybrid/ctrl/ctrl/plaind15` | `ex218d15plain1.aig` |
| 20 | 303 | `seed13/hybrid/relax/relax/d15c20r4` | `ex218_d15c20r4.aig` |
| 22 | 300 | `seed13/hybrid/finalmix/finalmix/area23` | `ex218_area23.aig` |
| 24 | 299 | `seed13/hybrid/finalmix/finalmix/area26` | `ex218_area26.aig` |

### ex219

score 85.95 · VBS depths 22 · covered 22 · front steps 17 · min depth 11 (454 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 454 | `seed13/hybrid/repeat/repeat/d11c11r3` | `ex219_d11c11r3.aig` |
| 12 | 427 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex219d12p3.aig` |
| 13 | 425 | `seed13/hybrid/repeat/repeat/d12c13r3` | `ex219_d12c13r3.aig` |
| 14 | 422 | `seed13/hybrid/xorcare/xorcare/d14p6` | `ex219_d14p6.aig` |
| 16 | 418 | `seed13/hybrid/local/local/area17` | `ex219_area17.aig` |
| 18 | 415 | `seed13/hybrid/finalmix/finalmix/area18` | `ex219_area18.aig` |
| 19 | 412 | `seed13/hybrid/repeat/repeat/d17c19r5` | `ex219_d17c19r5.aig` |
| 20 | 409 | `seed13/hybrid/repeat/repeat/d18c20r4` | `ex219_d18c20r4.aig` |
| 21 | 405 | `seed13/hybrid/ctrl/ctrl/bothd21` | `ex219d21both2.aig` |
| 22 | 401 | `seed13/hybrid/xorcare/xorcare/d22p1` | `ex219_d22p1.aig` |
| 24 | 399 | `seed13/hybrid/local/local/area26` | `ex219_area26.aig` |
| 27 | 395 | `seed13/hybrid/finalmix/finalmix/area30` | `ex219_area30.aig` |
| 36 | 371 | `seed13/hybrid/repeat/repeat/d36c36r5` | `ex219_d36c36r5.aig` |
| 37 | 367 | `seed13/hybrid/finalmix/finalmix/area37` | `ex219_area37.aig` |
| 41 | 362 | `seed13/hybrid/finalmix/finalmix/area41` | `ex219_area41.aig` |
| 42 | 357 | `seed13/hybrid/finalmix/finalmix/area45` | `ex219_area45.aig` |
| 48 | 353 | `seed13/hybrid/finalmix/finalmix/area49` | `ex219_area49.aig` |

### ex220

score 107.47 · VBS depths 40 · covered 40 · front steps 32 · min depth 16 (13448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13448 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex220_beam20_l16.aig` |
| 18 | 12019 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 11772 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11604 | `seed7/hybrid/wide/remap/L20` | `ex220_l20.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 42 | 6553 | `seed13/hybrid/finalmix/finalmix/area42` | `ex220_area42.aig` |
| 46 | 4914 | `seed13/hybrid/finalmix/finalmix/area46` | `ex220_area46.aig` |
| 47 | 4892 | `seed13/hybrid/finalmix/finalmix/area47` | `ex220_area47.aig` |
| 48 | 4872 | `seed13/hybrid/local/local/area48` | `ex220_area48.aig` |
| 49 | 2903 | `seed13/hybrid/local/local/area49` | `ex220_area49.aig` |
| 53 | 2799 | `seed13/hybrid/extend/extend/d49c53r0` | `ex220_d49c53r0.aig` |
| 54 | 2669 | `seed13/hybrid/local/local/area54` | `ex220_area54.aig` |
| 58 | 2641 | `seed13/hybrid/finalmix/finalmix/area58` | `ex220_area58.aig` |
| 59 | 2601 | `seed13/hybrid/extend/extend/d54c59r0` | `ex220_d54c59r0.aig` |
| 61 | 2558 | `seed13/hybrid/extend/extend/d59c61r0` | `ex220_d59c61r0.aig` |
| 62 | 2417 | `seed13/hybrid/widecare/widecare/d62p0` | `ex220_d62p0.aig` |
| 67 | 2391 | `seed13/hybrid/extend/extend/d62c67r0` | `ex220_d62c67r0.aig` |
| 69 | 2360 | `seed13/hybrid/divisors/divisors/area69` | `ex220_area69.aig` |
| 70 | 2354 | `seed13/hybrid/local/local/area70` | `ex220_area70.aig` |
| 72 | 2327 | `seed13/hybrid/divisors/divisors/area72` | `ex220_area72.aig` |
| 76 | 2302 | `seed13/hybrid/extend/extend/d72c76r0` | `ex220_d72c76r0.aig` |
| 77 | 2279 | `seed13/hybrid/refine/refine/p1slack77` | `ex220_slack77.aig` |
| 78 | 2269 | `seed13/hybrid/refine/refine/p1fast83` | `ex220_fast83.aig` |
| 82 | 2256 | `seed13/hybrid/extend/extend/d77c82r0` | `ex220_d77c82r0.aig` |
| 83 | 2247 | `seed13/hybrid/extend/extend/d78c83r0` | `ex220_d78c83r0.aig` |
| 86 | 2235 | `seed13/hybrid/extend/extend/d83c88r0` | `ex220_d83c88r0.aig` |
| 87 | 2232 | `seed13/hybrid/divisors/divisors/area87` | `ex220_area87.aig` |
| 92 | 2222 | `seed13/hybrid/extend/extend/d87c92r0` | `ex220_d87c92r0.aig` |
| 113 | 2214 | `seed13/hybrid/divisors/divisors/area113` | `ex220_area113.aig` |
| 117 | 2202 | `seed13/hybrid/extend/extend/d113c118r0` | `ex220_d113c118r0.aig` |

### ex221

score 103.61 · VBS depths 54 · covered 54 · front steps 25 · min depth 15 (9595 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9595 | `seed13/hybrid/remap/remap/L15` | `ex221_l15.aig` |
| 16 | 8534 | `seed13/hybrid/local/local/area16` | `ex221_area16.aig` |
| 17 | 7218 | `seed13/hybrid/finalmix/finalmix/area17` | `ex221_area17.aig` |
| 18 | 6990 | `seed13/hybrid/local/local/area18` | `ex221_area18.aig` |
| 19 | 6965 | `seed13/hybrid/finalmix/finalmix/area19` | `ex221_area19.aig` |
| 20 | 6874 | `seed13/hybrid/local/local/area20` | `ex221_area20.aig` |
| 21 | 6869 | `seed13/hybrid/local/local/area21` | `ex221_area21.aig` |
| 25 | 5980 | `seed13/hybrid/local/local/area25` | `ex221_area25.aig` |
| 27 | 3798 | `seed13/hybrid/local/local/area27` | `ex221_area27.aig` |
| 28 | 3564 | `seed13/hybrid/divisors/divisors/area28` | `ex221_area28.aig` |
| 30 | 3508 | `seed13/hybrid/local/local/area30` | `ex221_area30.aig` |
| 31 | 3471 | `seed13/hybrid/extend/extend/d30c31r0` | `ex221_d30c31r0.aig` |
| 32 | 2519 | `seed13/hybrid/widecare/widecare/d32p0` | `ex221_d32p0.aig` |
| 35 | 2475 | `seed13/hybrid/extend/extend/d32c35r0` | `ex221_d32c35r0.aig` |
| 36 | 1987 | `seed13/hybrid/local/local/area36` | `ex221_area36.aig` |
| 40 | 1918 | `seed13/hybrid/extend/extend/d36c40r0` | `ex221_d36c40r0.aig` |
| 41 | 1747 | `seed13/hybrid/widecare/widecare/d41p0` | `ex221_d41p0.aig` |
| 43 | 1726 | `seed13/hybrid/extend/extend/d41c43r0` | `ex221_d41c43r0.aig` |
| 44 | 1677 | `seed13/hybrid/local/local/area44` | `ex221_area44.aig` |
| 47 | 1673 | `seed13/hybrid/finalmix/finalmix/depth48` | `ex221_depth48.aig` |
| 48 | 1621 | `seed13/hybrid/finalmix/finalmix/depth49` | `ex221_depth49.aig` |
| 49 | 1619 | `seed13/hybrid/finalmix/finalmix/area49` | `ex221_area49.aig` |
| 52 | 1613 | `seed13/hybrid/finalmix/finalmix/depth53` | `ex221_depth53.aig` |
| 53 | 1610 | `seed13/hybrid/finalmix/finalmix/area53` | `ex221_area53.aig` |
| 55 | 1609 | `seed13/hybrid/finalmix/finalmix/area56` | `ex221_area56.aig` |

### ex222

score 118.98 · VBS depths 43 · covered 43 · front steps 44 · min depth 16 (13299 AND)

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
| 41 | 6851 | `seed13/hybrid/finalmix/finalmix/area41` | `ex222_area41.aig` |
| 47 | 5311 | `seed13/hybrid/finalmix/finalmix/area47` | `ex222_area47.aig` |
| 49 | 5174 | `seed13/hybrid/local/local/area49` | `ex222_area49.aig` |
| 50 | 2957 | `seed13/hybrid/finalmix/finalmix/area50` | `ex222_area50.aig` |
| 52 | 2928 | `seed13/hybrid/extend/extend/d50c52r0` | `ex222_d50c52r0.aig` |
| 53 | 2845 | `seed13/hybrid/local/local/area53` | `ex222_area53.aig` |
| 54 | 2832 | `seed13/hybrid/local/local/area54` | `ex222_area54.aig` |
| 57 | 2765 | `seed13/hybrid/extend/extend/d53c58r0` | `ex222_d53c58r0.aig` |
| 59 | 2760 | `seed13/hybrid/extend/extend/d54c59r0` | `ex222_d54c59r0.aig` |
| 65 | 2568 | `seed13/hybrid/divisors/divisors/area65` | `ex222_area65.aig` |
| 66 | 2561 | `seed13/hybrid/local/local/area66` | `ex222_area66.aig` |
| 68 | 2496 | `seed13/hybrid/extend/extend/d66c68r0` | `ex222_d66c68r0.aig` |
| 69 | 2456 | `seed13/hybrid/local/local/area69` | `ex222_area69.aig` |
| 70 | 2445 | `seed13/hybrid/finalmix/finalmix/area70` | `ex222_area70.aig` |
| 71 | 2408 | `seed13/hybrid/extend/extend/d70c71r0` | `ex222_d70c71r0.aig` |
| 72 | 2396 | `seed13/hybrid/finalmix/finalmix/area72` | `ex222_area72.aig` |
| 73 | 2389 | `seed13/hybrid/local/local/area73` | `ex222_area73.aig` |
| 74 | 2372 | `seed13/hybrid/local/local/area74` | `ex222_area74.aig` |
| 77 | 2342 | `seed13/hybrid/extend/extend/d72c77r0` | `ex222_d72c77r0.aig` |
| 79 | 2333 | `seed13/hybrid/extend/extend/d74c79r0` | `ex222_d74c79r0.aig` |
| 85 | 2330 | `seed13/hybrid/extend/extend/d80c85r0` | `ex222_d80c85r0.aig` |
| 96 | 2323 | `seed13/hybrid/finalmix/finalmix/area96` | `ex222_area96.aig` |
| 98 | 2310 | `seed13/hybrid/divisors/divisors/area98` | `ex222_area98.aig` |
| 99 | 2300 | `seed13/hybrid/finalmix/finalmix/area99` | `ex222_area99.aig` |
| 100 | 2298 | `seed13/hybrid/local/local/area100` | `ex222_area100.aig` |
| 102 | 2292 | `seed13/hybrid/extend/extend/d97c102r0` | `ex222_d97c102r0.aig` |
| 103 | 2290 | `seed13/hybrid/extend/extend/d98c103r0` | `ex222_d98c103r0.aig` |
| 104 | 2281 | `seed13/hybrid/extend/extend/d99c104r0` | `ex222_d99c104r0.aig` |
| 105 | 2268 | `seed13/hybrid/extend/extend/d100c105r0` | `ex222_d100c105r0.aig` |
| 109 | 2267 | `seed13/hybrid/extend/extend/d104c109r0` | `ex222_d104c109r0.aig` |

### ex223

score 182.59 · VBS depths 37 · covered 37 · front steps 35 · min depth 16 (15597 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15597 | `seed10/hybrid/remap/remap/L16` | `ex223_l16.aig` |
| 17 | 12599 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 11086 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10697 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 2777 | `seed13/hybrid/local/local/area27` | `ex223_area27.aig` |
| 28 | 2659 | `seed13/hybrid/divisors/divisors/area28` | `ex223_area28.aig` |
| 32 | 2640 | `seed13/hybrid/extend/extend/d28c32r0` | `ex223_d28c32r0.aig` |
| 33 | 2554 | `seed13/hybrid/divisors/divisors/area33` | `ex223_area33.aig` |
| 34 | 2220 | `seed13/hybrid/finalmix/finalmix/depth34` | `ex223_depth34.aig` |
| 35 | 2189 | `seed13/hybrid/extend/extend/d34c35r0` | `ex223_d34c35r0.aig` |
| 36 | 2124 | `seed13/hybrid/divisors/divisors/area36` | `ex223_area36.aig` |
| 37 | 2001 | `seed13/hybrid/local/local/area37` | `ex223_area37.aig` |
| 40 | 1965 | `seed13/hybrid/extend/extend/d37c40r0` | `ex223_d37c40r0.aig` |
| 41 | 1920 | `seed13/hybrid/local/local/area41` | `ex223_area41.aig` |
| 42 | 1898 | `seed13/hybrid/local/local/area42` | `ex223_area42.aig` |
| 43 | 1883 | `seed13/hybrid/local/local/area43` | `ex223_area43.aig` |
| 44 | 1870 | `seed13/hybrid/extend/extend/d43c44r0` | `ex223_d43c44r0.aig` |
| 45 | 1740 | `seed13/hybrid/widecare/widecare/d45p0` | `ex223_d45p0.aig` |
| 48 | 1720 | `seed13/hybrid/extend/extend/d45c48r0` | `ex223_d45c48r0.aig` |
| 49 | 1671 | `seed13/hybrid/local/local/area49` | `ex223_area49.aig` |
| 50 | 1666 | `seed13/hybrid/divisors/divisors/area50` | `ex223_area50.aig` |
| 51 | 1649 | `seed13/hybrid/finalmix/finalmix/depth51` | `ex223_depth51.aig` |
| 53 | 1620 | `seed13/hybrid/divisors/divisors/area53` | `ex223_area53.aig` |
| 54 | 1616 | `seed13/hybrid/finalmix/finalmix/depth56` | `ex223_depth56.aig` |
| 57 | 1609 | `seed13/hybrid/local/local/area58` | `ex223_area58.aig` |
| 60 | 1604 | `seed13/hybrid/finalmix/finalmix/depth62` | `ex223_depth62.aig` |
| 62 | 1603 | `seed13/hybrid/finalmix/finalmix/area62` | `ex223_area62.aig` |
| 66 | 1601 | `seed13/hybrid/finalmix/finalmix/area66` | `ex223_area66.aig` |
| 75 | 1600 | `seed13/hybrid/local/local/area75` | `ex223_area75.aig` |
| 77 | 1568 | `seed13/hybrid/finalmix/finalmix/depth81` | `ex223_depth81.aig` |
| 78 | 1555 | `seed13/hybrid/finalmix/finalmix/area78` | `ex223_area78.aig` |
| 81 | 1554 | `seed13/hybrid/finalmix/finalmix/area81` | `ex223_area81.aig` |

### ex224

score 112.41 · VBS depths 29 · covered 29 · front steps 10 · min depth 15 (8405 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8405 | `seed13/hybrid/local/local/area15` | `ex224_area15.aig` |
| 16 | 5464 | `seed13/hybrid/remap/remap/L16` | `ex224_l16.aig` |
| 17 | 5416 | `seed13/hybrid/local/local/area17` | `ex224_area17.aig` |
| 19 | 3837 | `seed13/hybrid/local/local/area19` | `ex224_area19.aig` |
| 20 | 3816 | `seed13/hybrid/finalmix/finalmix/area20` | `ex224_area20.aig` |
| 22 | 3066 | `seed13/hybrid/local/local/area22` | `ex224_area22.aig` |
| 23 | 3042 | `seed13/hybrid/extend/extend/d22c23r0` | `ex224_d22c23r0.aig` |
| 24 | 2176 | `seed13/hybrid/divisors/divisors/area24` | `ex224_area24.aig` |
| 26 | 2148 | `seed13/hybrid/local/local/area26` | `ex224_area26.aig` |
| 31 | 2132 | `seed13/hybrid/extend/extend/d26c31r0` | `ex224_d26c31r0.aig` |

### ex225

score 143.73 · VBS depths 37 · covered 37 · front steps 33 · min depth 16 (15709 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15709 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex225_beam20_l16.aig` |
| 17 | 13548 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 13546 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d18_polish` | `d18_polish.aig` |
| 22 | 13527 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d33_polish` | `d33_polish.aig` |
| 28 | 4420 | `seed13/hybrid/local/local/area28` | `ex225_area28.aig` |
| 29 | 2618 | `seed13/hybrid/divisors/divisors/area29` | `ex225_area29.aig` |
| 31 | 2594 | `seed13/hybrid/extend/extend/d29c31r0` | `ex225_d29c31r0.aig` |
| 32 | 2521 | `seed13/hybrid/local/local/area32` | `ex225_area32.aig` |
| 33 | 2482 | `seed13/hybrid/divisors/divisors/area33` | `ex225_area33.aig` |
| 34 | 2463 | `seed13/hybrid/widecare/widecare/d34p0` | `ex225_d34p0.aig` |
| 35 | 2452 | `seed13/hybrid/extend/extend/d34c35r0` | `ex225_d34c35r0.aig` |
| 36 | 2017 | `seed13/hybrid/local/local/area36` | `ex225_area36.aig` |
| 39 | 1979 | `seed13/hybrid/extend/extend/d36c39r0` | `ex225_d36c39r0.aig` |
| 40 | 1875 | `seed13/hybrid/divisors/divisors/area40` | `ex225_area40.aig` |
| 41 | 1848 | `seed13/hybrid/extend/extend/d40c41r0` | `ex225_d40c41r0.aig` |
| 42 | 1765 | `seed13/hybrid/finalmix/finalmix/area42` | `ex225_area42.aig` |
| 43 | 1738 | `seed13/hybrid/divisors/divisors/area43` | `ex225_area43.aig` |
| 44 | 1736 | `seed13/hybrid/extend/extend/d42c44r0` | `ex225_d42c44r0.aig` |
| 45 | 1713 | `seed13/hybrid/local/local/area45` | `ex225_area45.aig` |
| 46 | 1697 | `seed13/hybrid/extend/extend/d45c46r0` | `ex225_d45c46r0.aig` |
| 47 | 1632 | `seed13/hybrid/widecare/widecare/d47p0` | `ex225_d47p0.aig` |
| 48 | 1622 | `seed13/hybrid/divisors/divisors/area48` | `ex225_area48.aig` |
| 49 | 1601 | `seed13/hybrid/widecare/widecare/d49p0` | `ex225_d49p0.aig` |
| 52 | 1590 | `seed13/hybrid/finalmix/finalmix/depth53` | `ex225_depth53.aig` |
| 53 | 1587 | `seed13/hybrid/local/local/area54` | `ex225_area54.aig` |
| 57 | 1557 | `seed13/hybrid/finalmix/finalmix/area57` | `ex225_area57.aig` |
| 69 | 1539 | `seed13/hybrid/finalmix/finalmix/area69` | `ex225_area69.aig` |
| 74 | 1532 | `seed13/hybrid/finalmix/finalmix/depth75` | `ex225_depth75.aig` |
| 75 | 1525 | `seed13/hybrid/finalmix/finalmix/area75` | `ex225_area75.aig` |
| 78 | 1524 | `seed13/hybrid/refine/refine/p2c22` | `ex225_care22.aig` |
| 83 | 1521 | `seed13/hybrid/relax/relax/d78c83r0` | `ex225_d78c83r0.aig` |
| 84 | 1516 | `seed13/hybrid/finalmix/finalmix/area84` | `ex225_area84.aig` |
| 85 | 1506 | `seed13/hybrid/finalmix/finalmix/area85` | `ex225_area85.aig` |

### ex226

score 150.46 · VBS depths 67 · covered 67 · front steps 26 · min depth 16 (35783 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 35783 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 35606 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 33566 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 33268 | `seed7/hybrid/wide/remap/L20` | `ex226_l20.aig` |
| 21 | 33076 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 25 | 32762 | `seed13/hybrid/remap/remap/L25` | `ex226_l25.aig` |
| 28 | 32666 | `seed13/hybrid/remap/remap/L28` | `ex226_l28.aig` |
| 29 | 32653 | `seed13/hybrid/remap/remap/L29` | `ex226_l29.aig` |
| 30 | 32649 | `seed13/hybrid/remap/remap/L30` | `ex226_l30.aig` |
| 48 | 21313 | `seed10/seed/direct/direct/three` | `ex226-direct-three.aig` |
| 56 | 17436 | `seed10/abc/steps/steps/four+abc` | `ex226-steps-four.abc.aig` |
| 59 | 11139 | `seed10/seed/steer/steer/fast` | `ex226-steer-fast.aig` |
| 61 | 10585 | `seed10/seed/steer/steer/flat` | `ex226-steer-flat.aig` |
| 65 | 5456 | `seed13/hybrid/finalmix/finalmix/area65` | `ex226_area65.aig` |
| 76 | 5249 | `seed13/hybrid/finalmix/finalmix/area76` | `ex226_area76.aig` |
| 77 | 5199 | `seed13/hybrid/finalmix/finalmix/area77` | `ex226_area77.aig` |
| 78 | 5189 | `seed13/hybrid/finalmix/finalmix/area78` | `ex226_area78.aig` |
| 80 | 5179 | `seed13/hybrid/finalmix/finalmix/area80` | `ex226_area80.aig` |
| 82 | 5165 | `seed13/hybrid/finalmix/finalmix/area82` | `ex226_area82.aig` |
| 83 | 5146 | `seed13/hybrid/finalmix/finalmix/area83` | `ex226_area83.aig` |
| 87 | 4797 | `seed13/hybrid/finalmix/finalmix/area87` | `ex226_area87.aig` |
| 88 | 4780 | `seed13/hybrid/finalmix/finalmix/depth89` | `ex226_depth89.aig` |
| 89 | 4773 | `seed13/hybrid/finalmix/finalmix/area89` | `ex226_area89.aig` |
| 90 | 4747 | `seed13/hybrid/local/local/area90` | `ex226_area90.aig` |
| 94 | 4732 | `seed13/hybrid/divisors/divisors/area94` | `ex226_area94.aig` |
| 98 | 4723 | `seed13/hybrid/divisors/divisors/area99` | `ex226_area99.aig` |

### ex227

score 157.49 · VBS depths 51 · covered 51 · front steps 27 · min depth 16 (41635 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41635 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 41377 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 39974 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 39626 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 24 | 39219 | `seed13/hybrid/remap/remap/L24` | `ex227_l24.aig` |
| 25 | 39187 | `seed12/hybrid/remap/remap/L25` | `ex227_l25.aig` |
| 48 | 29478 | `seed10/seed/direct/direct/three` | `ex227-direct-three.aig` |
| 53 | 27702 | `seed10/seed/steps/steps/four` | `ex227-steps-four.aig` |
| 55 | 22552 | `seed10/abc/steps/steps/four+abc` | `ex227-steps-four.abc.aig` |
| 59 | 13000 | `seed10/seed/steer/steer/fast` | `ex227-steer-fast.aig` |
| 62 | 11885 | `seed10/seed/steer/steer/flat` | `ex227-steer-flat.aig` |
| 66 | 10301 | `seed10/abc/steer/steer/flat+abc` | `ex227-steer-flat.abc.aig` |
| 67 | 6535 | `seed13/hybrid/finalmix/finalmix/area67` | `ex227_area67.aig` |
| 72 | 6508 | `seed13/hybrid/finalmix/finalmix/area72` | `ex227_area72.aig` |
| 73 | 6488 | `seed13/hybrid/finalmix/finalmix/area73` | `ex227_area73.aig` |
| 74 | 6464 | `seed13/hybrid/finalmix/finalmix/area74` | `ex227_area74.aig` |
| 75 | 6449 | `seed13/hybrid/finalmix/finalmix/area75` | `ex227_area75.aig` |
| 79 | 6295 | `seed13/hybrid/finalmix/finalmix/depth80` | `ex227_depth80.aig` |
| 80 | 6273 | `seed13/hybrid/finalmix/finalmix/area80` | `ex227_area80.aig` |
| 81 | 6264 | `seed13/hybrid/finalmix/finalmix/area81` | `ex227_area81.aig` |
| 82 | 6253 | `seed13/hybrid/finalmix/finalmix/area82` | `ex227_area82.aig` |
| 85 | 6251 | `seed13/hybrid/finalmix/finalmix/area85` | `ex227_area85.aig` |
| 86 | 6230 | `seed13/hybrid/finalmix/finalmix/area86` | `ex227_area86.aig` |
| 92 | 6186 | `seed13/hybrid/local/local/area92` | `ex227_area92.aig` |
| 108 | 6159 | `seed13/hybrid/local/local/area108` | `ex227_area108.aig` |
| 109 | 6133 | `seed13/hybrid/local/local/area109` | `ex227_area109.aig` |

### ex228

score 108.05 · VBS depths 21 · covered 21 · front steps 20 · min depth 14 (7156 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 7156 | `seed13/hybrid/finalmix/finalmix/area14` | `ex228_area14.aig` |
| 15 | 7079 | `seed13/hybrid/local/local/area15` | `ex228_area15.aig` |
| 16 | 7053 | `seed13/hybrid/finalmix/finalmix/area16` | `ex228_area16.aig` |
| 17 | 7036 | `seed13/hybrid/local/local/depth17` | `ex228_depth17.aig` |
| 21 | 5523 | `seed13/hybrid/remap/remap/L21` | `ex228_l21.aig` |
| 22 | 5213 | `seed13/hybrid/remap/remap/L22` | `ex228_l22.aig` |
| 23 | 5029 | `seed13/hybrid/finalmix/finalmix/area23` | `ex228_area23.aig` |
| 24 | 4683 | `seed13/hybrid/finalmix/finalmix/depth24` | `ex228_depth24.aig` |
| 25 | 4489 | `seed13/hybrid/finalmix/finalmix/area25` | `ex228_area25.aig` |
| 26 | 4485 | `seed13/hybrid/finalmix/finalmix/area26` | `ex228_area26.aig` |
| 27 | 4438 | `seed13/hybrid/finalmix/finalmix/area27` | `ex228_area27.aig` |
| 28 | 4425 | `seed13/hybrid/finalmix/finalmix/area28` | `ex228_area28.aig` |
| 30 | 3564 | `seed13/hybrid/local/local/area30` | `ex228_area30.aig` |
| 31 | 3492 | `seed13/hybrid/divisors/divisors/area31` | `ex228_area31.aig` |
| 32 | 3422 | `seed13/hybrid/divisors/divisors/area32` | `ex228_area32.aig` |
| 33 | 3352 | `seed13/hybrid/divisors/divisors/area33` | `ex228_area33.aig` |
| 34 | 3341 | `seed13/hybrid/local/local/area34` | `ex228_area34.aig` |
| 35 | 3336 | `seed13/hybrid/local/local/area35` | `ex228_area35.aig` |
| 37 | 3307 | `seed13/hybrid/widecare/widecare/d37p0` | `ex228_d37p0.aig` |
| 42 | 3282 | `seed13/hybrid/extend/extend/d37c42r0` | `ex228_d37c42r0.aig` |

### ex229

score 103.43 · VBS depths 23 · covered 23 · front steps 20 · min depth 14 (3913 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3913 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex229d14p1.aig` |
| 15 | 3860 | `seed13/hybrid/tightcare/tightcare/d15p1` | `ex229d15p1.aig` |
| 21 | 2545 | `seed13/hybrid/divisors/divisors/area21` | `ex229_area21.aig` |
| 22 | 2527 | `seed13/hybrid/extend/extend/d21c22r0` | `ex229_d21c22r0.aig` |
| 23 | 2479 | `seed13/hybrid/divisors/divisors/area23` | `ex229_area23.aig` |
| 24 | 2474 | `seed13/hybrid/divisors/divisors/area24` | `ex229_area24.aig` |
| 25 | 2466 | `seed13/hybrid/extend/extend/d23c25r0` | `ex229_d23c25r0.aig` |
| 26 | 2366 | `seed13/hybrid/local/local/area26` | `ex229_area26.aig` |
| 27 | 2024 | `seed13/hybrid/finalmix/finalmix/depth27` | `ex229_depth27.aig` |
| 28 | 1952 | `seed13/hybrid/local/local/area28` | `ex229_area28.aig` |
| 29 | 1916 | `seed13/hybrid/local/local/area29` | `ex229_area29.aig` |
| 30 | 1873 | `seed13/hybrid/extend/extend/d29c30r0` | `ex229_d29c30r0.aig` |
| 31 | 1814 | `seed13/hybrid/finalmix/finalmix/area31` | `ex229_area31.aig` |
| 32 | 1810 | `seed13/hybrid/local/local/area32` | `ex229_area32.aig` |
| 33 | 1790 | `seed13/hybrid/extend/extend/d31c33r0` | `ex229_d31c33r0.aig` |
| 34 | 1662 | `seed13/hybrid/local/local/area34` | `ex229_area34.aig` |
| 35 | 1648 | `seed13/hybrid/local/local/area35` | `ex229_area35.aig` |
| 36 | 1574 | `seed13/hybrid/finalmix/finalmix/area36` | `ex229_area36.aig` |
| 37 | 1570 | `seed13/hybrid/finalmix/finalmix/area37` | `ex229_area37.aig` |
| 41 | 1542 | `seed13/hybrid/refine/refine/p2c15` | `ex229_care15.aig` |

### ex230

score 123.65 · VBS depths 17 · covered 17 · front steps 23 · min depth 15 (8723 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8723 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 8659 | `seed13/hybrid/local/local/area16` | `ex230_area16.aig` |
| 17 | 7434 | `seed13/hybrid/local/local/area17` | `ex230_area17.aig` |
| 18 | 7192 | `seed13/hybrid/finalmix/finalmix/area18` | `ex230_area18.aig` |
| 19 | 7080 | `seed12/hybrid/finalmix/finalmix/area19` | `ex230_area19.aig` |
| 20 | 7027 | `seed12/hybrid/finalmix/finalmix/area20` | `ex230_area20.aig` |
| 24 | 6971 | `seed12/hybrid/fuse/fuse/area24` | `ex230_area24.aig` |
| 25 | 5888 | `seed12/gpu/OddStep/OddStep/d2h2+abc/dmin_polish` | `dmin_polish.aig` |
| 26 | 5663 | `seed13/hybrid/finalmix/finalmix/area26` | `ex230_area26.aig` |
| 27 | 5615 | `seed13/hybrid/finalmix/finalmix/area27` | `ex230_area27.aig` |
| 28 | 5599 | `seed13/hybrid/finalmix/finalmix/area28` | `ex230_area28.aig` |
| 29 | 5277 | `seed13/hybrid/finalmix/finalmix/area29` | `ex230_area29.aig` |
| 30 | 5249 | `seed13/hybrid/finalmix/finalmix/area30` | `ex230_area30.aig` |
| 33 | 4488 | `seed13/hybrid/divisors/divisors/area33` | `ex230_area33.aig` |
| 34 | 4396 | `seed13/hybrid/local/local/area34` | `ex230_area34.aig` |
| 36 | 3987 | `seed13/hybrid/finalmix/finalmix/area36` | `ex230_area36.aig` |
| 37 | 3421 | `seed13/hybrid/divisors/divisors/area37` | `ex230_area37.aig` |
| 39 | 3385 | `seed13/hybrid/divisors/divisors/area39` | `ex230_area39.aig` |
| 40 | 3353 | `seed13/hybrid/local/local/area40` | `ex230_area40.aig` |
| 41 | 3345 | `seed13/hybrid/extend/extend/d39c41r0` | `ex230_d39c41r0.aig` |
| 42 | 3315 | `seed13/hybrid/local/local/area42` | `ex230_area42.aig` |
| 45 | 3298 | `seed13/hybrid/extend/extend/d40c45r0` | `ex230_d40c45r0.aig` |
| 47 | 3257 | `seed13/hybrid/extend/extend/d42c47r0` | `ex230_d42c47r0.aig` |

### ex231

score 123.89 · VBS depths 9 · covered 9 · front steps 20 · min depth 12 (1072 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1072 | `seed13/hybrid/shallowmix/shallowmix/area12` | `ex231_area12.aig` |
| 13 | 1058 | `seed13/hybrid/shallowmix/shallowmix/area13` | `ex231_area13.aig` |
| 15 | 880 | `seed13/hybrid/refine/refine/p1c3` | `ex231_care3.aig` |
| 16 | 864 | `seed13/hybrid/shallowmix/shallowmix/area16` | `ex231_area16.aig` |
| 17 | 773 | `seed13/hybrid/repeat/repeat/d17c17r2` | `ex231_d17c17r2.aig` |
| 18 | 683 | `seed13/hybrid/finalmix/finalmix/area18` | `ex231_area18.aig` |
| 19 | 656 | `seed13/hybrid/xorcare/xorcare/d19p2` | `ex231_d19p2.aig` |
| 20 | 645 | `seed13/hybrid/finalmix/finalmix/area20` | `ex231_area20.aig` |
| 21 | 619 | `seed13/hybrid/finalmix/finalmix/area21` | `ex231_area21.aig` |
| 26 | 616 | `seed13/hybrid/finalmix/finalmix/area26` | `ex231_area26.aig` |
| 27 | 614 | `seed13/hybrid/finalmix/finalmix/depth28` | `ex231_depth28.aig` |
| 28 | 609 | `seed13/hybrid/repeat/repeat/d26c28r2` | `ex231_d26c28r2.aig` |
| 29 | 578 | `seed13/hybrid/repeat/repeat/d29c29r2` | `ex231_d29c29r2.aig` |
| 30 | 569 | `seed13/hybrid/finalmix/finalmix/depth32` | `ex231_depth32.aig` |
| 31 | 567 | `seed13/hybrid/finalmix/finalmix/area31` | `ex231_area31.aig` |
| 32 | 564 | `seed13/hybrid/finalmix/finalmix/area32` | `ex231_area32.aig` |
| 33 | 562 | `seed13/hybrid/finalmix/finalmix/depth37` | `ex231_depth37.aig` |
| 36 | 560 | `seed13/hybrid/refine/refine/p2slack36` | `ex231_slack36.aig` |
| 37 | 554 | `seed13/hybrid/finalmix/finalmix/area39` | `ex231_area39.aig` |
| 44 | 551 | `seed13/hybrid/finalmix/finalmix/area45` | `ex231_area45.aig` |

### ex232

score 101.89 · VBS depths 19 · covered 19 · front steps 15 · min depth 12 (1779 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1779 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex232d12p3.aig` |
| 13 | 1578 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex232d13p3.aig` |
| 14 | 1552 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex232d14p3.aig` |
| 16 | 757 | `seed13/hybrid/refine/refine/p1c3` | `ex232_care3.aig` |
| 17 | 747 | `seed13/hybrid/repeat/repeat/d17c17r2` | `ex232_d17c17r2.aig` |
| 18 | 716 | `seed13/hybrid/local/local/area18` | `ex232_area18.aig` |
| 19 | 706 | `seed13/hybrid/finalmix/finalmix/area19` | `ex232_area19.aig` |
| 20 | 469 | `seed13/hybrid/finalmix/finalmix/area20` | `ex232_area20.aig` |
| 21 | 460 | `seed13/hybrid/relax/relax/d20c21r2` | `ex232_d20c21r2.aig` |
| 22 | 398 | `seed13/hybrid/finalmix/finalmix/area22` | `ex232_area22.aig` |
| 24 | 392 | `seed13/hybrid/finalmix/finalmix/depth26` | `ex232_depth26.aig` |
| 25 | 388 | `seed13/hybrid/repeat/repeat/d22c26r4` | `ex232_d22c26r4.aig` |
| 26 | 387 | `seed13/hybrid/repeat/repeat/d22c26r5` | `ex232_d22c26r5.aig` |
| 29 | 385 | `seed13/hybrid/finalmix/finalmix/depth33` | `ex232_depth33.aig` |
| 31 | 379 | `seed13/hybrid/finalmix/finalmix/area33` | `ex232_area33.aig` |

### ex233

score 102.81 · VBS depths 37 · covered 37 · front steps 36 · min depth 13 (1374 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1374 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex233d13p3.aig` |
| 14 | 1352 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex233d14p3.aig` |
| 16 | 773 | `seed13/hybrid/shallowmix/shallowmix/area16` | `ex233_area16.aig` |
| 17 | 763 | `seed13/hybrid/finalmix/finalmix/area17` | `ex233_area17.aig` |
| 18 | 752 | `seed13/hybrid/repeat/repeat/d17c18r2` | `ex233_d17c18r2.aig` |
| 19 | 741 | `seed13/hybrid/repeat/repeat/d19c19r2` | `ex233_d19c19r2.aig` |
| 20 | 732 | `seed13/hybrid/refine/refine/p2c7` | `ex233_care7.aig` |
| 21 | 731 | `seed13/hybrid/repeat/repeat/d20c21r2` | `ex233_d20c21r2.aig` |
| 22 | 720 | `seed13/hybrid/refine/refine/p2c9` | `ex233_care9.aig` |
| 26 | 718 | `seed13/hybrid/local/local/area27` | `ex233_area27.aig` |
| 29 | 709 | `seed13/hybrid/finalmix/finalmix/area30` | `ex233_area30.aig` |
| 35 | 707 | `seed13/hybrid/repeat/repeat/d27c35r2` | `ex233_d27c35r2.aig` |
| 37 | 671 | `seed13/hybrid/finalmix/finalmix/area37` | `ex233_area37.aig` |
| 38 | 669 | `seed12/hybrid/finalmix/finalmix/area38` | `ex233_area38.aig` |
| 41 | 665 | `seed13/hybrid/finalmix/finalmix/area46` | `ex233_area46.aig` |
| 76 | 572 | `seed13/hybrid/repeat/repeat/d76c76r3` | `ex233_d76c76r3.aig` |
| 77 | 570 | `seed13/hybrid/divisors/divisors/area77` | `ex233_area77.aig` |
| 81 | 567 | `seed13/hybrid/relax/relax/d76c81r1` | `ex233_d76c81r1.aig` |
| 82 | 559 | `seed13/hybrid/local/local/area82` | `ex233_area82.aig` |
| 85 | 553 | `seed13/hybrid/repeat/repeat/d77c85r3` | `ex233_d77c85r3.aig` |
| 88 | 550 | `seed13/hybrid/finalmix/finalmix/depth89` | `ex233_depth89.aig` |
| 89 | 533 | `seed13/hybrid/finalmix/finalmix/depth90` | `ex233_depth90.aig` |
| 90 | 532 | `seed13/hybrid/repeat/repeat/d82c90r4` | `ex233_d82c90r4.aig` |
| 93 | 528 | `seed13/hybrid/refine/refine/p1c15` | `ex233_care15.aig` |
| 94 | 521 | `seed13/hybrid/finalmix/finalmix/depth97` | `ex233_depth97.aig` |
| 97 | 516 | `seed13/hybrid/repeat/repeat/d93c97r5` | `ex233_d93c97r5.aig` |
| 100 | 512 | `seed13/hybrid/repeat/repeat/d98c100r5` | `ex233_d98c100r5.aig` |
| 101 | 507 | `seed13/hybrid/refine/refine/p2c16` | `ex233_care16.aig` |
| 104 | 503 | `seed13/hybrid/xorcare/xorcare/d104p2` | `ex233_d104p2.aig` |
| 106 | 502 | `seed13/hybrid/relax/relax/d101c106r1` | `ex233_d101c106r1.aig` |
| 108 | 493 | `seed13/hybrid/repeat/repeat/d101c108r3` | `ex233_d101c108r3.aig` |
| 111 | 491 | `seed13/hybrid/repeat/repeat/d109c111r4` | `ex233_d109c111r4.aig` |
| 112 | 488 | `seed12/hybrid/finalmix/finalmix/depth115` | `ex233_depth115.aig` |
| 114 | 486 | `seed13/hybrid/finalmix/finalmix/area118` | `ex233_area118.aig` |
| 123 | 484 | `seed13/hybrid/repeat/repeat/d115c123r5` | `ex233_d115c123r5.aig` |
| 124 | 481 | `seed13/hybrid/finalmix/finalmix/area125` | `ex233_area125.aig` |

### ex234

score 96.45 · VBS depths 20 · covered 20 · front steps 20 · min depth 12 (1221 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1221 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex234d12p3.aig` |
| 13 | 1199 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex234d13p3.aig` |
| 18 | 1048 | `seed13/hybrid/repeat/repeat/d18c18r2` | `ex234_d18c18r2.aig` |
| 19 | 960 | `seed13/hybrid/finalmix/finalmix/area19` | `ex234_area19.aig` |
| 21 | 942 | `seed13/hybrid/finalmix/finalmix/area21` | `ex234_area21.aig` |
| 22 | 887 | `seed13/hybrid/refine/refine/p2c6` | `ex234_care6.aig` |
| 23 | 877 | `seed13/hybrid/refine/refine/p2c7` | `ex234_care7.aig` |
| 24 | 869 | `seed13/hybrid/finalmix/finalmix/area24` | `ex234_area24.aig` |
| 25 | 771 | `seed13/hybrid/finalmix/finalmix/area25` | `ex234_area25.aig` |
| 26 | 748 | `seed13/hybrid/repeat/repeat/d26c26r2` | `ex234_d26c26r2.aig` |
| 27 | 734 | `seed13/hybrid/divisors/divisors/area27` | `ex234_area27.aig` |
| 28 | 712 | `seed13/hybrid/divisors/divisors/area28` | `ex234_area28.aig` |
| 29 | 694 | `seed12/hybrid/products/products/d29p1` | `ex234_d29p1.aig` |
| 30 | 688 | `seed13/hybrid/repeat/repeat/d29c30r2` | `ex234_d29c30r2.aig` |
| 31 | 677 | `seed13/hybrid/refine/refine/p1slack31` | `ex234_slack31.aig` |
| 32 | 676 | `seed13/hybrid/divisors/divisors/area32` | `ex234_area32.aig` |
| 34 | 674 | `seed13/hybrid/local/local/area34` | `ex234_area34.aig` |
| 35 | 666 | `seed13/hybrid/refine/refine/p1slack35` | `ex234_slack35.aig` |
| 38 | 662 | `seed13/hybrid/divisors/divisors/area38` | `ex234_area38.aig` |
| 42 | 661 | `seed13/hybrid/finalmix/finalmix/area46` | `ex234_area46.aig` |

### ex235

score 106.75 · VBS depths 16 · covered 16 · front steps 22 · min depth 13 (1513 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1513 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex235d13p3.aig` |
| 14 | 1498 | `seed13/hybrid/tightcare/tightcare/d14p2` | `ex235d14p2.aig` |
| 17 | 1470 | `seed13/hybrid/finalmix/finalmix/area17` | `ex235_area17.aig` |
| 18 | 974 | `seed13/hybrid/repeat/repeat/d18c18r2` | `ex235_d18c18r2.aig` |
| 19 | 926 | `seed13/hybrid/repeat/repeat/d19c19r2` | `ex235_d19c19r2.aig` |
| 20 | 912 | `seed13/hybrid/finalmix/finalmix/area20` | `ex235_area20.aig` |
| 21 | 902 | `seed13/hybrid/refine/refine/p1c8` | `ex235_care8.aig` |
| 22 | 895 | `seed13/hybrid/refine/refine/p1c9` | `ex235_care9.aig` |
| 23 | 887 | `seed13/hybrid/finalmix/finalmix/area23` | `ex235_area23.aig` |
| 24 | 879 | `seed13/hybrid/finalmix/finalmix/area24` | `ex235_area24.aig` |
| 25 | 820 | `seed13/hybrid/local/local/area25` | `ex235_area25.aig` |
| 26 | 809 | `seed13/hybrid/finalmix/finalmix/area26` | `ex235_area26.aig` |
| 27 | 794 | `seed13/hybrid/refine/refine/p2c11` | `ex235_care11.aig` |
| 28 | 788 | `seed13/hybrid/finalmix/finalmix/area28` | `ex235_area28.aig` |
| 29 | 754 | `seed13/hybrid/finalmix/finalmix/area29` | `ex235_area29.aig` |
| 30 | 748 | `seed13/hybrid/finalmix/finalmix/area30` | `ex235_area30.aig` |
| 31 | 739 | `seed13/hybrid/refine/refine/p0c13` | `ex235_care13.aig` |
| 33 | 734 | `seed13/hybrid/divisors/divisors/area33` | `ex235_area33.aig` |
| 35 | 725 | `seed13/hybrid/refine/refine/p0c15` | `ex235_care15.aig` |
| 38 | 722 | `seed13/hybrid/finalmix/finalmix/depth53` | `ex235_depth53.aig` |
| 39 | 721 | `seed13/hybrid/finalmix/finalmix/area43` | `ex235_area43.aig` |
| 47 | 716 | `seed13/hybrid/finalmix/finalmix/area53` | `ex235_area53.aig` |

### ex236

score 99.70 · VBS depths 27 · covered 27 · front steps 17 · min depth 12 (1267 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1267 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex236d12p3.aig` |
| 13 | 1250 | `seed13/hybrid/tightcare/tightcare/d13p2` | `ex236d13p2.aig` |
| 17 | 886 | `seed13/hybrid/finalmix/finalmix/area17` | `ex236_area17.aig` |
| 18 | 877 | `seed13/hybrid/finalmix/finalmix/area18` | `ex236_area18.aig` |
| 19 | 833 | `seed13/hybrid/finalmix/finalmix/area19` | `ex236_area19.aig` |
| 20 | 815 | `seed13/hybrid/refine/refine/p2c4` | `ex236_care4.aig` |
| 22 | 804 | `seed13/hybrid/refine/refine/p1c5` | `ex236_care5.aig` |
| 26 | 801 | `seed13/hybrid/finalmix/finalmix/depth30` | `ex236_depth30.aig` |
| 28 | 790 | `seed13/hybrid/finalmix/finalmix/area30` | `ex236_area30.aig` |
| 32 | 756 | `seed13/hybrid/local/local/area32` | `ex236_area32.aig` |
| 33 | 752 | `seed13/hybrid/refine/refine/p0c9` | `ex236_care9.aig` |
| 34 | 743 | `seed13/hybrid/refine/refine/p2c8` | `ex236_care8.aig` |
| 35 | 736 | `seed13/hybrid/finalmix/finalmix/depth39` | `ex236_depth39.aig` |
| 36 | 733 | `seed13/hybrid/refine/refine/p0c11` | `ex236_care11.aig` |
| 39 | 726 | `seed13/hybrid/finalmix/finalmix/area39` | `ex236_area39.aig` |
| 40 | 697 | `seed13/hybrid/finalmix/finalmix/depth48` | `ex236_depth48.aig` |
| 41 | 692 | `seed13/hybrid/finalmix/finalmix/area48` | `ex236_area48.aig` |

### ex237

score 99.85 · VBS depths 27 · covered 27 · front steps 23 · min depth 14 (1687 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1687 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex237d14p3.aig` |
| 15 | 1661 | `seed13/hybrid/tightcare/tightcare/d15p3` | `ex237d15p3.aig` |
| 19 | 1084 | `seed13/hybrid/shallowmix/shallowmix/area19` | `ex237_area19.aig` |
| 20 | 1051 | `seed13/hybrid/repeat/repeat/d20c20r2` | `ex237_d20c20r2.aig` |
| 21 | 1032 | `seed13/hybrid/finalmix/finalmix/area21` | `ex237_area21.aig` |
| 22 | 1012 | `seed13/hybrid/refine/refine/p2c6` | `ex237_care6.aig` |
| 24 | 1004 | `seed13/hybrid/refine/refine/p2c7` | `ex237_care7.aig` |
| 25 | 999 | `seed13/hybrid/finalmix/finalmix/area25` | `ex237_area25.aig` |
| 26 | 988 | `seed13/hybrid/finalmix/finalmix/area26` | `ex237_area26.aig` |
| 27 | 901 | `seed13/hybrid/finalmix/finalmix/area27` | `ex237_area27.aig` |
| 28 | 895 | `seed13/hybrid/finalmix/finalmix/area28` | `ex237_area28.aig` |
| 30 | 893 | `seed13/hybrid/finalmix/finalmix/area30` | `ex237_area30.aig` |
| 31 | 888 | `seed13/hybrid/finalmix/finalmix/area31` | `ex237_area31.aig` |
| 32 | 872 | `seed13/hybrid/finalmix/finalmix/area33` | `ex237_area33.aig` |
| 34 | 854 | `seed13/hybrid/repeat/repeat/d34c34r2` | `ex237_d34c34r2.aig` |
| 35 | 833 | `seed13/hybrid/refine/refine/p2c12` | `ex237_care12.aig` |
| 37 | 823 | `seed12/hybrid/finalmix/finalmix/area37` | `ex237_area37.aig` |
| 40 | 815 | `seed13/hybrid/repeat/repeat/d37c40r1` | `ex237_d37c40r1.aig` |
| 41 | 807 | `seed13/hybrid/xorcare/xorcare/d41p0` | `ex237_d41p0.aig` |
| 44 | 796 | `seed13/hybrid/finalmix/finalmix/area44` | `ex237_area44.aig` |
| 49 | 794 | `seed13/hybrid/finalmix/finalmix/area49` | `ex237_area49.aig` |
| 50 | 790 | `seed13/hybrid/refine/refine/p1c17` | `ex237_care17.aig` |
| 57 | 789 | `seed13/hybrid/finalmix/finalmix/area58` | `ex237_area58.aig` |

### ex238

score 109.50 · VBS depths 20 · covered 20 · front steps 17 · min depth 12 (1490 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1490 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex238d12p3.aig` |
| 13 | 1326 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex238d13p3.aig` |
| 18 | 962 | `seed13/hybrid/finalmix/finalmix/area18` | `ex238_area18.aig` |
| 19 | 952 | `seed13/hybrid/repeat/repeat/d19c19r2` | `ex238_d19c19r2.aig` |
| 20 | 923 | `seed13/hybrid/finalmix/finalmix/area20` | `ex238_area20.aig` |
| 21 | 917 | `seed13/hybrid/finalmix/finalmix/area21` | `ex238_area21.aig` |
| 25 | 907 | `seed13/hybrid/finalmix/finalmix/area26` | `ex238_area26.aig` |
| 27 | 818 | `seed13/hybrid/finalmix/finalmix/area27` | `ex238_area27.aig` |
| 28 | 802 | `seed13/hybrid/finalmix/finalmix/area28` | `ex238_area28.aig` |
| 29 | 780 | `seed13/hybrid/repeat/repeat/d29c29r2` | `ex238_d29c29r2.aig` |
| 30 | 771 | `seed13/hybrid/finalmix/finalmix/area30` | `ex238_area30.aig` |
| 31 | 769 | `seed13/hybrid/finalmix/finalmix/area31` | `ex238_area31.aig` |
| 36 | 763 | `seed13/hybrid/finalmix/finalmix/area36` | `ex238_area36.aig` |
| 38 | 761 | `seed13/hybrid/finalmix/finalmix/area38` | `ex238_area38.aig` |
| 39 | 758 | `seed13/hybrid/finalmix/finalmix/area39` | `ex238_area39.aig` |
| 40 | 755 | `seed13/hybrid/finalmix/finalmix/depth45` | `ex238_depth45.aig` |
| 43 | 751 | `seed13/hybrid/finalmix/finalmix/area45` | `ex238_area45.aig` |

### ex239

score 104.13 · VBS depths 15 · covered 15 · front steps 24 · min depth 14 (1818 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1818 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex239d14p3.aig` |
| 18 | 1354 | `seed13/hybrid/refine/refine/p1c4` | `ex239_care4.aig` |
| 19 | 1310 | `seed13/hybrid/shallowmix/shallowmix/area19` | `ex239_area19.aig` |
| 21 | 1292 | `seed13/hybrid/finalmix/finalmix/area21` | `ex239_area21.aig` |
| 23 | 1280 | `seed13/hybrid/finalmix/finalmix/area23` | `ex239_area23.aig` |
| 26 | 1022 | `seed13/hybrid/finalmix/finalmix/area26` | `ex239_area26.aig` |
| 28 | 1009 | `seed13/hybrid/finalmix/finalmix/area28` | `ex239_area28.aig` |
| 29 | 993 | `seed13/hybrid/repeat/repeat/d29c29r2` | `ex239_d29c29r2.aig` |
| 30 | 988 | `seed13/hybrid/refine/refine/p2c11` | `ex239_care11.aig` |
| 31 | 977 | `seed13/hybrid/finalmix/finalmix/area31` | `ex239_area31.aig` |
| 32 | 950 | `seed13/hybrid/finalmix/finalmix/area32` | `ex239_area32.aig` |
| 33 | 939 | `seed13/hybrid/finalmix/finalmix/area33` | `ex239_area33.aig` |
| 34 | 937 | `seed13/hybrid/finalmix/finalmix/area34` | `ex239_area34.aig` |
| 35 | 923 | `seed13/hybrid/finalmix/finalmix/area35` | `ex239_area35.aig` |
| 36 | 920 | `seed13/hybrid/finalmix/finalmix/area36` | `ex239_area36.aig` |
| 37 | 909 | `seed13/hybrid/finalmix/finalmix/depth38` | `ex239_depth38.aig` |
| 41 | 899 | `seed13/hybrid/finalmix/finalmix/depth46` | `ex239_depth46.aig` |
| 42 | 894 | `seed13/hybrid/finalmix/finalmix/depth44` | `ex239_depth44.aig` |
| 43 | 885 | `seed13/hybrid/finalmix/finalmix/area44` | `ex239_area44.aig` |
| 45 | 880 | `seed13/hybrid/finalmix/finalmix/area46` | `ex239_area46.aig` |
| 47 | 852 | `seed13/hybrid/finalmix/finalmix/area47` | `ex239_area47.aig` |
| 48 | 844 | `seed13/hybrid/finalmix/finalmix/depth55` | `ex239_depth55.aig` |
| 49 | 838 | `seed13/hybrid/finalmix/finalmix/area49` | `ex239_area49.aig` |
| 50 | 836 | `seed13/hybrid/finalmix/finalmix/area57` | `ex239_area57.aig` |

### ex240

score 101.25 · VBS depths 32 · covered 32 · front steps 23 · min depth 14 (1447 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1447 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex240d14p3.aig` |
| 15 | 1398 | `seed13/hybrid/tightcare/tightcare/d15p3` | `ex240d15p3.aig` |
| 16 | 1370 | `seed13/hybrid/tightcare/tightcare/d16p2` | `ex240d16p2.aig` |
| 17 | 1366 | `seed13/hybrid/finalmix/finalmix/area17` | `ex240_area17.aig` |
| 18 | 1038 | `seed13/hybrid/repeat/repeat/d18c18r2` | `ex240_d18c18r2.aig` |
| 19 | 990 | `seed13/hybrid/finalmix/finalmix/area19` | `ex240_area19.aig` |
| 20 | 420 | `seed13/hybrid/local/local/area20` | `ex240_area20.aig` |
| 21 | 414 | `seed13/hybrid/repeat/repeat/d21c21r3` | `ex240_d21c21r3.aig` |
| 22 | 395 | `seed13/hybrid/repeat/repeat/d22c22r4` | `ex240_d22c22r4.aig` |
| 23 | 385 | `seed13/hybrid/xorcare/xorcare/d23p6` | `ex240_d23p6.aig` |
| 26 | 371 | `seed13/hybrid/repeat/repeat/d23c26r5` | `ex240_d23c26r5.aig` |
| 27 | 328 | `seed13/hybrid/finalmix/finalmix/depth28` | `ex240_depth28.aig` |
| 28 | 326 | `seed13/hybrid/repeat/repeat/d27c28r5` | `ex240_d27c28r5.aig` |
| 29 | 315 | `seed13/hybrid/finalmix/finalmix/area29` | `ex240_area29.aig` |
| 30 | 303 | `seed13/hybrid/refine/refine/p2c9` | `ex240_care9.aig` |
| 31 | 299 | `seed13/hybrid/finalmix/finalmix/depth32` | `ex240_depth32.aig` |
| 32 | 297 | `seed13/hybrid/repeat/repeat/d30c32r2` | `ex240_d30c32r2.aig` |
| 33 | 293 | `seed13/hybrid/relax/relax/d30c33r3` | `ex240_d30c33r3.aig` |
| 37 | 291 | `seed13/hybrid/finalmix/finalmix/area38` | `ex240_area38.aig` |
| 39 | 288 | `seed13/hybrid/repeat/repeat/d39c39r2` | `ex240_d39c39r2.aig` |
| 40 | 283 | `seed13/hybrid/divisors/divisors/area40` | `ex240_area40.aig` |
| 44 | 279 | `seed13/hybrid/ctrl/ctrl/bothd44` | `ex240d44both0.aig` |
| 46 | 276 | `seed13/hybrid/finalmix/finalmix/area47` | `ex240_area47.aig` |

### ex241

score 93.93 · VBS depths 15 · covered 15 · front steps 13 · min depth 12 (808 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 808 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex241d12p3.aig` |
| 13 | 782 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex241d13p3.aig` |
| 14 | 780 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex241d14p3.aig` |
| 15 | 314 | `seed13/hybrid/repeat/repeat/d15c15r3` | `ex241_d15c15r3.aig` |
| 16 | 254 | `seed12/hybrid/finalmix/finalmix/area16` | `ex241_area16.aig` |
| 17 | 245 | `seed13/hybrid/local/local/area17` | `ex241_area17.aig` |
| 18 | 237 | `seed11/hybrid/fuse/fuse/tight18` | `ex241_tight18.aig` |
| 19 | 219 | `seed13/hybrid/divisors/divisors/area19` | `ex241_area19.aig` |
| 21 | 217 | `seed12/hybrid/products/products/d21p8` | `ex241_d21p8.aig` |
| 23 | 214 | `seed13/hybrid/finalmix/finalmix/area24` | `ex241_area24.aig` |
| 25 | 211 | `seed13/hybrid/divisors/divisors/area25` | `ex241_area25.aig` |
| 26 | 210 | `seed13/hybrid/finalmix/finalmix/area29` | `ex241_area29.aig` |
| 27 | 209 | `seed13/hybrid/finalmix/finalmix/area30` | `ex241_area30.aig` |

### ex242

score 92.40 · VBS depths 15 · covered 15 · front steps 14 · min depth 12 (658 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 658 | `seed13/hybrid/tightcare/tightcare/d12p2` | `ex242d12p2.aig` |
| 13 | 642 | `seed13/hybrid/tightcare/tightcare/d13p6` | `ex242d13p6.aig` |
| 16 | 298 | `seed13/hybrid/refine/refine/p2c2` | `ex242_care2.aig` |
| 17 | 264 | `seed13/hybrid/repeat/repeat/d17c17r12` | `ex242_d17c17r12.aig` |
| 18 | 252 | `seed13/hybrid/finalmix/finalmix/area18` | `ex242_area18.aig` |
| 19 | 244 | `seed13/hybrid/repeat/repeat/d19c19r11` | `ex242_d19c19r11.aig` |
| 21 | 238 | `seed13/hybrid/repeat/repeat/d20c21r12` | `ex242_d20c21r12.aig` |
| 22 | 237 | `seed13/hybrid/repeat/repeat/d22c22r10` | `ex242_d22c22r10.aig` |
| 23 | 234 | `seed13/hybrid/finalmix/finalmix/area23` | `ex242_area23.aig` |
| 24 | 232 | `seed12/hybrid/extract/extract/d24r2` | `ex242-24.aig` |
| 26 | 229 | `seed13/hybrid/local/local/area27` | `ex242_area27.aig` |
| 28 | 226 | `seed13/hybrid/repeat/repeat/d24c28r9` | `ex242_d24c28r9.aig` |
| 36 | 224 | `seed13/hybrid/finalmix/finalmix/area37` | `ex242_area37.aig` |
| 38 | 222 | `seed13/hybrid/finalmix/finalmix/area39` | `ex242_area39.aig` |

### ex243

score 169.58 · VBS depths 78 · covered 78 · front steps 27 · min depth 14 (2282 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2282 | `seed12/hybrid/follow/follow/d14p0` | `ex243_d14p0.aig` |
| 15 | 2043 | `seed13/hybrid/tightcare/tightcare/d15p1` | `ex243d15p1.aig` |
| 16 | 1417 | `seed13/hybrid/tightcare/tightcare/d16p3` | `ex243d16p3.aig` |
| 17 | 953 | `seed12/hybrid/refine/refine/p1c3` | `ex243_care3.aig` |
| 18 | 928 | `seed13/hybrid/finalmix/finalmix/area18` | `ex243_area18.aig` |
| 20 | 924 | `seed13/hybrid/finalmix/finalmix/area20` | `ex243_area20.aig` |
| 21 | 919 | `seed13/hybrid/finalmix/finalmix/depth21` | `ex243_depth21.aig` |
| 25 | 911 | `seed13/hybrid/finalmix/finalmix/depth28` | `ex243_depth28.aig` |
| 28 | 910 | `seed13/hybrid/finalmix/finalmix/area28` | `ex243_area28.aig` |
| 47 | 602 | `seed13/hybrid/local/local/area47` | `ex243_area47.aig` |
| 50 | 556 | `seed13/hybrid/local/local/depth51` | `ex243_depth51.aig` |
| 51 | 553 | `seed13/hybrid/xorcare/xorcare/d51p3` | `ex243_d51p3.aig` |
| 53 | 541 | `seed13/hybrid/finalmix/finalmix/depth54` | `ex243_depth54.aig` |
| 54 | 534 | `seed13/hybrid/repeat/repeat/d54c54r5` | `ex243_d54c54r5.aig` |
| 55 | 506 | `seed13/hybrid/refine/refine/p2c9` | `ex243_care9.aig` |
| 56 | 505 | `seed13/hybrid/refine/refine/p1c10` | `ex243_care10.aig` |
| 57 | 504 | `seed12/hybrid/extract/extract/d57r2` | `ex243-57.aig` |
| 58 | 500 | `seed13/hybrid/finalmix/finalmix/depth59` | `ex243_depth59.aig` |
| 59 | 498 | `seed13/hybrid/repeat/repeat/d55c59r5` | `ex243_d55c59r5.aig` |
| 60 | 492 | `seed13/hybrid/repeat/repeat/d60c60r4` | `ex243_d60c60r4.aig` |
| 61 | 489 | `seed13/hybrid/refine/refine/p2c12` | `ex243_care12.aig` |
| 62 | 484 | `seed13/hybrid/refine/refine/p2c13` | `ex243_care13.aig` |
| 63 | 481 | `seed13/hybrid/xorcare/xorcare/d63p3` | `ex243_d63p3.aig` |
| 68 | 479 | `seed13/hybrid/relax/relax/d63c68r2` | `ex243_d63c68r2.aig` |
| 69 | 473 | `seed13/hybrid/repeat/repeat/d62c69r5` | `ex243_d62c69r5.aig` |
| 71 | 470 | `seed13/hybrid/repeat/repeat/d63c71r5` | `ex243_d63c71r5.aig` |
| 76 | 468 | `seed13/hybrid/repeat/repeat/d68c76r5` | `ex243_d68c76r5.aig` |

### ex244

score 90.24 · VBS depths 17 · covered 17 · front steps 19 · min depth 11 (473 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 473 | `seed13/hybrid/tightcare/tightcare/d11p6` | `ex244d11p6.aig` |
| 12 | 424 | `seed13/hybrid/tightcare/tightcare/d12p6` | `ex244d12p6.aig` |
| 13 | 317 | `seed13/hybrid/repeat/repeat/d13c13r4` | `ex244_d13c13r4.aig` |
| 14 | 307 | `seed13/hybrid/repeat/repeat/d14c14r2` | `ex244_d14c14r2.aig` |
| 15 | 293 | `seed13/hybrid/refine/refine/p1c4` | `ex244_care4.aig` |
| 16 | 258 | `seed13/hybrid/repeat/repeat/d16c16r4` | `ex244_d16c16r4.aig` |
| 17 | 253 | `seed13/hybrid/xorcare/xorcare/d17p0` | `ex244_d17p0.aig` |
| 18 | 247 | `seed13/hybrid/finalmix/finalmix/depth19` | `ex244_depth19.aig` |
| 19 | 241 | `seed13/hybrid/repeat/repeat/d19c19r7` | `ex244_d19c19r7.aig` |
| 20 | 213 | `seed13/hybrid/xorcare/xorcare/d20p5` | `ex244_d20p5.aig` |
| 21 | 208 | `seed13/hybrid/repeat/repeat/d20c21r3` | `ex244_d20c21r3.aig` |
| 22 | 205 | `seed13/hybrid/repeat/repeat/d22c22r12` | `ex244_d22c22r12.aig` |
| 23 | 194 | `seed13/hybrid/xorcare/xorcare/d23p11` | `ex244_d23p11.aig` |
| 25 | 189 | `seed12/hybrid/flex/flex/d25p2` | `ex244_d25p2.aig` |
| 29 | 186 | `seed13/hybrid/finalmix/finalmix/area30` | `ex244_area30.aig` |
| 30 | 184 | `seed13/hybrid/finalmix/finalmix/area31` | `ex244_area31.aig` |
| 32 | 180 | `seed13/hybrid/local/local/area32` | `ex244_area32.aig` |
| 37 | 179 | `seed13/hybrid/finalmix/finalmix/area38` | `ex244_area38.aig` |
| 41 | 176 | `seed13/hybrid/repeat/repeat/d36c44r11` | `ex244_d36c44r11.aig` |

### ex245

score 83.30 · VBS depths 20 · covered 20 · front steps 19 · min depth 12 (1027 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1027 | `seed13/hybrid/tightcare/tightcare/d12p0` | `ex245d12p0.aig` |
| 13 | 964 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex245d13p3.aig` |
| 14 | 732 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex245d14p1.aig` |
| 15 | 681 | `seed13/hybrid/finalmix/finalmix/area15` | `ex245_area15.aig` |
| 16 | 555 | `seed13/hybrid/repeat/repeat/d16c16r4` | `ex245_d16c16r4.aig` |
| 17 | 458 | `seed13/hybrid/finalmix/finalmix/area17` | `ex245_area17.aig` |
| 18 | 437 | `seed13/hybrid/repeat/repeat/d18c18r5` | `ex245_d18c18r5.aig` |
| 19 | 416 | `seed13/hybrid/repeat/repeat/d19c19r4` | `ex245_d19c19r4.aig` |
| 20 | 346 | `seed13/hybrid/repeat/repeat/d20c20r5` | `ex245_d20c20r5.aig` |
| 21 | 332 | `seed13/hybrid/finalmix/finalmix/area21` | `ex245_area21.aig` |
| 22 | 326 | `seed13/hybrid/repeat/repeat/d22c22r5` | `ex245_d22c22r5.aig` |
| 23 | 297 | `seed13/hybrid/refine/refine/p0c11` | `ex245_care11.aig` |
| 26 | 288 | `seed13/hybrid/repeat/repeat/d23c26r5` | `ex245_d23c26r5.aig` |
| 27 | 279 | `seed13/hybrid/repeat/repeat/d27c27r2` | `ex245_d27c27r2.aig` |
| 28 | 263 | `seed13/hybrid/finalmix/finalmix/depth29` | `ex245_depth29.aig` |
| 29 | 256 | `seed13/hybrid/repeat/repeat/d29c29r12` | `ex245_d29c29r12.aig` |
| 36 | 251 | `seed13/hybrid/finalmix/finalmix/area36` | `ex245_area36.aig` |
| 38 | 247 | `seed13/hybrid/repeat/repeat/d34c38r10` | `ex245_d34c38r10.aig` |
| 47 | 244 | `seed13/hybrid/finalmix/finalmix/area47` | `ex245_area47.aig` |

### ex246

score 88.45 · VBS depths 11 · covered 11 · front steps 11 · min depth 11 (350 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 350 | `seed13/hybrid/tightcare/tightcare/d11p5` | `ex246d11p5.aig` |
| 12 | 209 | `seed13/hybrid/tightcare/tightcare/d12p5` | `ex246d12p5.aig` |
| 13 | 208 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex246d13p1.aig` |
| 14 | 170 | `seed13/hybrid/finalmix/finalmix/area14` | `ex246_area14.aig` |
| 15 | 164 | `seed13/hybrid/finalmix/finalmix/area15` | `ex246_area15.aig` |
| 16 | 158 | `seed13/hybrid/repeat/repeat/d16c16r2` | `ex246_d16c16r2.aig` |
| 17 | 153 | `seed12/hybrid/extract/extract/d17r2` | `ex246-17.aig` |
| 18 | 149 | `seed12/hybrid/extract/extract/d18r2` | `ex246-18.aig` |
| 19 | 144 | `seed12/hybrid/extract/extract/d19r2` | `ex246-19.aig` |
| 20 | 143 | `seed12/hybrid/flex/flex/d20p4` | `ex246_d20p4.aig` |
| 21 | 142 | `seed12/hybrid/flex/flex/d21p0` | `ex246_d21p0.aig` |

### ex247

score 94.31 · VBS depths 16 · covered 16 · front steps 11 · min depth 11 (404 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 404 | `seed13/hybrid/tightcare/tightcare/d11p6` | `ex247d11p6.aig` |
| 12 | 304 | `seed13/hybrid/tightcare/tightcare/d12p6` | `ex247d12p6.aig` |
| 13 | 289 | `seed13/hybrid/xorcare/xorcare/d13p2` | `ex247_d13p2.aig` |
| 14 | 171 | `seed13/hybrid/repeat/repeat/d14c14r3` | `ex247_d14c14r3.aig` |
| 15 | 163 | `seed13/hybrid/repeat/repeat/d15c15r4` | `ex247_d15c15r4.aig` |
| 16 | 162 | `seed12/hybrid/refine/refine/p0slack16` | `ex247_slack16.aig` |
| 17 | 159 | `seed12/hybrid/flex/flex/d17p0` | `ex247_d17p0.aig` |
| 18 | 153 | `seed13/hybrid/refine/refine/p1c7` | `ex247_care7.aig` |
| 20 | 150 | `seed13/hybrid/repeat/repeat/d18c21r3` | `ex247_d18c21r3.aig` |
| 22 | 148 | `seed12/hybrid/flex/flex/d22p0` | `ex247_d22p0.aig` |
| 23 | 147 | `seed13/hybrid/relax/relax/d20c25r1` | `ex247_d20c25r1.aig` |

### ex248

score 100.94 · VBS depths 16 · covered 16 · front steps 14 · min depth 13 (366 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 366 | `seed13/hybrid/tightcare/tightcare/d13p4` | `ex248d13p4.aig` |
| 14 | 320 | `seed13/hybrid/repeat/repeat/d14c14r4` | `ex248_d14c14r4.aig` |
| 15 | 287 | `seed13/hybrid/repeat/repeat/d15c15r4` | `ex248_d15c15r4.aig` |
| 16 | 259 | `seed13/hybrid/repeat/repeat/d16c16r9` | `ex248_d16c16r9.aig` |
| 17 | 245 | `seed13/hybrid/repeat/repeat/d17c17r8` | `ex248_d17c17r8.aig` |
| 18 | 241 | `seed13/hybrid/xorcare/xorcare/d18p4` | `ex248_d18p4.aig` |
| 19 | 237 | `seed13/hybrid/repeat/repeat/d18c19r8` | `ex248_d18c19r8.aig` |
| 20 | 221 | `seed13/hybrid/local/local/area21` | `ex248_area21.aig` |
| 21 | 213 | `seed13/hybrid/repeat/repeat/d20c21r6` | `ex248_d20c21r6.aig` |
| 22 | 210 | `seed13/hybrid/xorcare/xorcare/d22p1` | `ex248_d22p1.aig` |
| 23 | 209 | `seed13/hybrid/relax/relax/d22c27r0` | `ex248_d22c27r0.aig` |
| 24 | 208 | `seed13/hybrid/relax/relax/d22c27r2` | `ex248_d22c27r2.aig` |
| 25 | 204 | `seed13/hybrid/repeat/repeat/d22c25r6` | `ex248_d22c25r6.aig` |
| 31 | 203 | `seed13/hybrid/finalmix/finalmix/area32` | `ex248_area32.aig` |

### ex249

score 87.91 · VBS depths 11 · covered 11 · front steps 8 · min depth 10 (229 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 229 | `seed13/hybrid/tightcare/tightcare/d10p6` | `ex249d10p6.aig` |
| 11 | 196 | `seed13/hybrid/repeat/repeat/d11c11r7` | `ex249_d11c11r7.aig` |
| 12 | 144 | `seed12/hybrid/products/products/d12p2` | `ex249_d12p2.aig` |
| 13 | 130 | `seed13/hybrid/repeat/repeat/d13c13r7` | `ex249_d13c13r7.aig` |
| 14 | 126 | `seed13/hybrid/local/local/depth16` | `ex249_depth16.aig` |
| 15 | 124 | `seed13/hybrid/local/local/area16` | `ex249_area16.aig` |
| 18 | 121 | `seed13/hybrid/repeat/repeat/d15c18r7` | `ex249_d15c18r7.aig` |
| 22 | 120 | `seed13/hybrid/finalmix/finalmix/area23` | `ex249_area23.aig` |

### ex250

score 81.45 · VBS depths 20 · covered 20 · front steps 16 · min depth 13 (1246 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1246 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex250d13p3.aig` |
| 14 | 624 | `seed13/hybrid/tightcare/tightcare/d14p6` | `ex250d14p6.aig` |
| 16 | 468 | `seed13/hybrid/tightcare/tightcare/d16p5` | `ex250d16p5.aig` |
| 17 | 391 | `seed13/hybrid/repeat/repeat/d17c17r5` | `ex250_d17c17r5.aig` |
| 18 | 370 | `seed13/hybrid/repeat/repeat/d18c18r5` | `ex250_d18c18r5.aig` |
| 19 | 360 | `seed13/hybrid/xorcare/xorcare/d19p3` | `ex250_d19p3.aig` |
| 20 | 359 | `seed13/hybrid/local/local/area23` | `ex250_area23.aig` |
| 25 | 348 | `seed13/hybrid/repeat/repeat/d19c25r5` | `ex250_d19c25r5.aig` |
| 26 | 345 | `seed13/hybrid/repeat/repeat/d26c26r5` | `ex250_d26c26r5.aig` |
| 27 | 333 | `seed13/hybrid/local/local/area27` | `ex250_area27.aig` |
| 29 | 324 | `seed13/hybrid/repeat/repeat/d27c29r5` | `ex250_d27c29r5.aig` |
| 31 | 322 | `seed13/hybrid/local/local/area31` | `ex250_area31.aig` |
| 32 | 313 | `seed13/hybrid/repeat/repeat/d30c32r4` | `ex250_d30c32r4.aig` |
| 36 | 309 | `seed13/hybrid/local/local/area36` | `ex250_area36.aig` |
| 39 | 301 | `seed13/hybrid/local/local/area41` | `ex250_area41.aig` |
| 45 | 298 | `seed13/hybrid/finalmix/finalmix/area46` | `ex250_area46.aig` |

### ex251

score 165.94 · VBS depths 18 · covered 18 · front steps 17 · min depth 13 (2125 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2125 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex251d13p1.aig` |
| 14 | 1748 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex251d14p3.aig` |
| 15 | 1612 | `seed13/hybrid/tightcare/tightcare/d15p3` | `ex251d15p3.aig` |
| 16 | 877 | `seed13/hybrid/tightcare/tightcare/d16p3` | `ex251d16p3.aig` |
| 17 | 789 | `seed13/hybrid/finalmix/finalmix/area17` | `ex251_area17.aig` |
| 18 | 765 | `seed13/hybrid/finalmix/finalmix/area18` | `ex251_area18.aig` |
| 19 | 281 | `seed13/hybrid/finalmix/finalmix/area19` | `ex251_area19.aig` |
| 20 | 264 | `seed13/hybrid/repeat/repeat/d20c20r2` | `ex251_d20c20r2.aig` |
| 21 | 252 | `seed13/hybrid/repeat/repeat/d21c21r10` | `ex251_d21c21r10.aig` |
| 22 | 248 | `seed12/hybrid/products/products/d22p3` | `ex251_d22p3.aig` |
| 23 | 240 | `seed12/hybrid/flex/flex/d23p0` | `ex251_d23p0.aig` |
| 24 | 237 | `seed12/hybrid/fuse/fuse/depth28` | `ex251_depth28.aig` |
| 25 | 233 | `seed13/hybrid/repeat/repeat/d24c25r4` | `ex251_d24c25r4.aig` |
| 28 | 230 | `seed13/hybrid/ctrl/ctrl/xord28` | `ex251d28xor2.aig` |
| 30 | 229 | `seed13/hybrid/local/local/area33` | `ex251_area33.aig` |
| 35 | 228 | `seed13/hybrid/finalmix/finalmix/area36` | `ex251_area36.aig` |
| 41 | 227 | `seed13/hybrid/repeat/repeat/d33c41r3` | `ex251_d33c41r3.aig` |

### ex252

score 114.15 · VBS depths 13 · covered 13 · front steps 11 · min depth 13 (682 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 682 | `seed13/hybrid/tightcare/tightcare/d13p2` | `ex252d13p2.aig` |
| 14 | 568 | `seed13/hybrid/tightcare/tightcare/d14p6` | `ex252d14p6.aig` |
| 15 | 205 | `seed13/hybrid/divisors/divisors/area15` | `ex252_area15.aig` |
| 16 | 147 | `seed13/hybrid/local/local/area16` | `ex252_area16.aig` |
| 17 | 143 | `seed13/hybrid/relax/relax/d16c17r5` | `ex252_d16c17r5.aig` |
| 18 | 138 | `seed13/hybrid/repeat/repeat/d17c18r1` | `ex252_d17c18r1.aig` |
| 19 | 129 | `seed11/hybrid/fuse/fuse/slack19` | `ex252_slack19.aig` |
| 20 | 128 | `fam/gpu4/s2/d20_polish` | `d20_polish.aig` |
| 21 | 127 | `fam/gpu4/s2/d21_sweep` | `d21_sweep.aig` |
| 27 | 126 | `seed13/hybrid/repeat/repeat/d20c27r8` | `ex252_d20c27r8.aig` |
| 28 | 124 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |

### ex253

score 102.00 · VBS depths 10 · covered 10 · front steps 7 · min depth 12 (156 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 156 | `seed12/hybrid/flex/flex/d12p0` | `ex253_d12p0.aig` |
| 13 | 130 | `seed13/hybrid/tightcare/tightcare/d13p0` | `ex253d13p0.aig` |
| 16 | 127 | `seed13/hybrid/repeat/repeat/d16c16r8` | `ex253_d16c16r8.aig` |
| 17 | 116 | `seed12/hybrid/refine/refine/p0fast18` | `ex253_fast18.aig` |
| 18 | 114 | `seed12/hybrid/extract/extract/d18r2` | `ex253-18.aig` |
| 19 | 113 | `seed11/hybrid/care/care/d20i6n5` | `ex253_d20i6n5.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 91.10 · VBS depths 30 · covered 30 · front steps 33 · min depth 14 (2703 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2703 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex254d14p1.aig` |
| 15 | 847 | `seed13/hybrid/tightcare/tightcare/d15p3` | `ex254d15p3.aig` |
| 16 | 810 | `seed13/hybrid/tightcare/tightcare/d16p3` | `ex254d16p3.aig` |
| 17 | 797 | `seed13/hybrid/finalmix/finalmix/area17` | `ex254_area17.aig` |
| 18 | 740 | `seed13/hybrid/finalmix/finalmix/area18` | `ex254_area18.aig` |
| 19 | 724 | `seed13/hybrid/finalmix/finalmix/area19` | `ex254_area19.aig` |
| 20 | 720 | `seed13/hybrid/finalmix/finalmix/depth21` | `ex254_depth21.aig` |
| 21 | 704 | `seed13/hybrid/finalmix/finalmix/area21` | `ex254_area21.aig` |
| 22 | 693 | `seed13/hybrid/finalmix/finalmix/area22` | `ex254_area22.aig` |
| 24 | 683 | `seed13/hybrid/repeat/repeat/d24c24r2` | `ex254_d24c24r2.aig` |
| 25 | 543 | `seed13/hybrid/finalmix/finalmix/area25` | `ex254_area25.aig` |
| 26 | 408 | `seed13/hybrid/finalmix/finalmix/area26` | `ex254_area26.aig` |
| 27 | 397 | `seed13/hybrid/finalmix/finalmix/area27` | `ex254_area27.aig` |
| 28 | 392 | `seed13/hybrid/repeat/repeat/d28c28r1` | `ex254_d28c28r1.aig` |
| 29 | 384 | `seed11/hybrid/refine/refine/p0slack29` | `ex254_slack29.aig` |
| 30 | 377 | `seed13/hybrid/local/local/area30` | `ex254_area30.aig` |
| 31 | 369 | `seed13/hybrid/repeat/repeat/d30c31r5` | `ex254_d30c31r5.aig` |
| 32 | 364 | `seed12/hybrid/products/products/d32p5` | `ex254_d32p5.aig` |
| 33 | 362 | `seed13/hybrid/local/local/area34` | `ex254_area34.aig` |
| 34 | 358 | `seed13/hybrid/repeat/repeat/d32c34r3` | `ex254_d32c34r3.aig` |
| 35 | 341 | `seed13/hybrid/local/local/area35` | `ex254_area35.aig` |
| 37 | 337 | `seed13/hybrid/repeat/repeat/d35c37r3` | `ex254_d35c37r3.aig` |
| 38 | 335 | `seed13/hybrid/refine/refine/p1c15` | `ex254_care15.aig` |
| 39 | 331 | `seed13/hybrid/repeat/repeat/d39c39r5` | `ex254_d39c39r5.aig` |
| 40 | 316 | `seed13/hybrid/refine/refine/p1slack40` | `ex254_slack40.aig` |
| 41 | 315 | `seed12/hybrid/products/products/d41p6` | `ex254_d41p6.aig` |
| 44 | 308 | `seed13/hybrid/repeat/repeat/d40c44r5` | `ex254_d40c44r5.aig` |
| 46 | 307 | `seed13/hybrid/relax/relax/d41c46r1` | `ex254_d41c46r1.aig` |
| 47 | 305 | `seed13/hybrid/xorcare/xorcare/d47p4` | `ex254_d47p4.aig` |
| 48 | 304 | `seed13/hybrid/relax/relax/d47c52r0` | `ex254_d47c52r0.aig` |
| 50 | 301 | `seed13/hybrid/finalmix/finalmix/area51` | `ex254_area51.aig` |
| 53 | 297 | `seed12/hybrid/flex/flex/d53p0` | `ex254_d53p0.aig` |
| 55 | 295 | `seed13/hybrid/finalmix/finalmix/area58` | `ex254_area58.aig` |

### ex255

score 84.00 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (163 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 163 | `seed13/hybrid/xorcare/xorcare/d8p8` | `ex255_d8p8.aig` |
| 9 | 116 | `seed13/hybrid/repeat/repeat/d9c9r2` | `ex255_d9c9r2.aig` |
| 10 | 90 | `seed9/hybrid/wire/wire/d10n91l10i0` | `ex255_1_10_0.aig` |
| 11 | 83 | `seed12/gpu/fapair/fapair/s96care/dmin_polish` | `dmin_polish.aig` |
| 12 | 81 | `seed12/gpu/fapair/fapair/s96care/d12_polish` | `d12_polish.aig` |
| 13 | 79 | `seed12/gpu/fapair/fapair/s96care/d13_polish` | `d13_polish.aig` |
| 14 | 74 | `seed13/hybrid/finalmix/finalmix/depth15` | `ex255_depth15.aig` |

### ex256

score 85.78 · VBS depths 9 · covered 9 · front steps 12 · min depth 10 (706 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 706 | `seed13/hybrid/tightcare/tightcare/d10p3` | `ex256d10p3.aig` |
| 11 | 374 | `seed13/hybrid/tightcare/tightcare/d11p5` | `ex256d11p5.aig` |
| 12 | 280 | `seed13/hybrid/tightcare/tightcare/d12p6` | `ex256d12p6.aig` |
| 13 | 159 | `seed12/hybrid/products/products/d13p4` | `ex256_d13p4.aig` |
| 14 | 147 | `seed13/hybrid/repeat/repeat/d14c14r6` | `ex256_d14c14r6.aig` |
| 15 | 144 | `seed12/hybrid/extract/extract/d15r2` | `ex256-15.aig` |
| 16 | 140 | `seed12/hybrid/extract/extract/d16r2` | `ex256-16.aig` |
| 17 | 139 | `seed13/hybrid/relax/relax/d16c19r0` | `ex256_d16c19r0.aig` |
| 18 | 137 | `seed12/hybrid/extract/extract/d18r2` | `ex256-18.aig` |
| 19 | 136 | `seed13/hybrid/relax/relax/d18c23r0` | `ex256_d18c23r0.aig` |
| 21 | 135 | `seed13/hybrid/relax/relax/d20c25r0` | `ex256_d20c25r0.aig` |
| 22 | 134 | `seed13/hybrid/repeat/repeat/d21c29r0` | `ex256_d21c29r0.aig` |

### ex257

score 90.64 · VBS depths 11 · covered 11 · front steps 12 · min depth 13 (3410 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3410 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex257d13p1.aig` |
| 14 | 1367 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex257d14p3.aig` |
| 15 | 258 | `seed13/hybrid/repeat/repeat/d15c15r1` | `ex257_d15c15r1.aig` |
| 16 | 242 | `seed12/hybrid/extract/extract/d16r2` | `ex257-16.aig` |
| 17 | 233 | `seed13/hybrid/refine/refine/p0c4` | `ex257_care4.aig` |
| 18 | 229 | `seed13/hybrid/xorcare/xorcare/d18p1` | `ex257_d18p1.aig` |
| 19 | 226 | `seed12/hybrid/extract/extract/d19r2` | `ex257-19.aig` |
| 20 | 225 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 223 | `seed13/hybrid/relax/relax/d19c21r1` | `ex257_d19c21r1.aig` |
| 22 | 220 | `seed12/hybrid/flex/flex/d22p4` | `ex257_d22p4.aig` |
| 23 | 218 | `seed12/seed/faroute/faroute/s1797` | `ex257-L23.aig` |
| 24 | 216 | `seed12/gpu/faroute/faroute/s357/d24_polish` | `d24_polish.aig` |

### ex258

score 93.40 · VBS depths 15 · covered 15 · front steps 12 · min depth 15 (10433 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10433 | `seed13/hybrid/shallowmix/shallowmix/depth15` | `ex258_depth15.aig` |
| 16 | 2220 | `seed13/hybrid/tightcare/tightcare/d16p1` | `ex258d16p1.aig` |
| 17 | 365 | `seed13/hybrid/repeat/repeat/d17c17r0` | `ex258_d17c17r0.aig` |
| 18 | 349 | `seed12/hybrid/extract/extract/d18r2` | `ex258-18.aig` |
| 19 | 339 | `seed12/hybrid/extract/extract/d19r2` | `ex258-19.aig` |
| 20 | 333 | `seed13/hybrid/relax/relax/d19c20r4` | `ex258_d19c20r4.aig` |
| 21 | 329 | `seed12/hybrid/extract/extract/d21r2` | `ex258-21.aig` |
| 22 | 323 | `seed13/hybrid/relax/relax/d21c23r0` | `ex258_d21c23r0.aig` |
| 23 | 321 | `seed11/hybrid/care/care/d23i8n2` | `ex258_d23i8n2.aig` |
| 24 | 316 | `seed12/hybrid/products/products/d24p6` | `ex258_d24p6.aig` |
| 26 | 312 | `seed13/hybrid/repeat/repeat/d24c26r2` | `ex258_d24c26r2.aig` |
| 27 | 311 | `seed12/gpu/faroute/faroute/s147/d27_polish` | `d27_polish.aig` |

### ex259

score 137.71 · VBS depths 14 · covered 14 · front steps 15 · min depth 17 (43197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43197 | `seed7/hybrid/wide/remap/L17` | `ex259_l17.aig` |
| 18 | 2585 | `seed13/hybrid/tightcare/tightcare/d18p1` | `ex259d18p1.aig` |
| 19 | 478 | `seed13/hybrid/extract/extract/d19r3` | `ex259-19.aig` |
| 20 | 465 | `seed13/hybrid/repeat/repeat/d20c20r4` | `ex259_d20c20r4.aig` |
| 21 | 457 | `seed12/hybrid/extract/extract/d21r2` | `ex259-21.aig` |
| 22 | 449 | `seed12/hybrid/extract/extract/d22r2` | `ex259-22.aig` |
| 23 | 438 | `seed12/hybrid/extract/extract/d23r2` | `ex259-23.aig` |
| 25 | 435 | `seed10/hybrid/splice/splice/tight25` | `ex259_tight25.aig` |
| 26 | 432 | `seed11/hybrid/finalcare/finalcare/d26i9n1` | `ex259d26i9n1.aig` |
| 27 | 431 | `seed10/hybrid/splice/splice/tight27` | `ex259_tight27.aig` |
| 28 | 428 | `seed13/hybrid/repeat/repeat/d26c28r0` | `ex259_d26c28r0.aig` |
| 29 | 425 | `seed12/hybrid/flex/flex/d29p3` | `ex259_d29p3.aig` |
| 30 | 424 | `seed11/hybrid/care/care/d30i12n1` | `ex259_d30i12n1.aig` |
| 31 | 423 | `seed11/hybrid/exchange/exchange/slack31` | `ex259_slack31.aig` |
| 32 | 420 | `seed12/gpu/faroute/faroute/s357/d32_polish` | `d32_polish.aig` |

### ex260

score 87.40 · VBS depths 5 · covered 5 · front steps 4 · min depth 8 (99 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 99 | `seed11/hybrid/finalcare/finalcare/d8i0n3` | `ex260d8i0n3.aig` |
| 9 | 75 | `seed10/hybrid/splice/splice/fast10` | `ex260_fast10.aig` |
| 10 | 74 | `seed10/hybrid/splice/splice/slack10` | `ex260_slack10.aig` |
| 12 | 73 | `seed10/hybrid/splice/splice/tight13` | `ex260_tight13.aig` |

### ex261

score 106.54 · VBS depths 13 · covered 13 · front steps 12 · min depth 10 (435 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 435 | `seed13/hybrid/tightcare/tightcare/d10p2` | `ex261d10p2.aig` |
| 11 | 295 | `seed13/hybrid/tightcare/tightcare/d11p3` | `ex261d11p3.aig` |
| 12 | 187 | `seed13/hybrid/finalmix/finalmix/area12` | `ex261_area12.aig` |
| 13 | 162 | `seed9/hybrid/wire/wire/d13n163l13i0` | `ex261_2_13_0.aig` |
| 14 | 153 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 15 | 148 | `seed12/hybrid/extract/extract/d15r2` | `ex261-15.aig` |
| 16 | 145 | `seed9/hybrid/wire/wire/d16n146l16i0` | `ex261_4_16_0.aig` |
| 17 | 143 | `seed8/gpu/critical/critical/L13/d19_sweep` | `d19_sweep.aig` |
| 18 | 138 | `seed12/hybrid/refine/refine/p0c8` | `ex261_care8.aig` |
| 19 | 137 | `seed9/gpu/wire/wire/d20n140l20i0/d19_polish` | `d19_polish.aig` |
| 20 | 136 | `seed9/gpu/wire/wire/d20n140l20i0/d20_polish` | `d20_polish.aig` |
| 26 | 135 | `seed12/hybrid/fuse/fuse/depth29` | `ex261_depth29.aig` |

### ex262

score 110.53 · VBS depths 15 · covered 15 · front steps 12 · min depth 13 (974 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 974 | `seed13/hybrid/tightcare/tightcare/d13p3` | `ex262d13p3.aig` |
| 14 | 932 | `seed13/hybrid/tightcare/tightcare/d14p2` | `ex262d14p2.aig` |
| 15 | 558 | `seed13/hybrid/tightcare/tightcare/d15p6` | `ex262d15p6.aig` |
| 16 | 236 | `seed13/hybrid/repeat/repeat/d16c16r7` | `ex262_d16c16r7.aig` |
| 17 | 232 | `seed13/hybrid/finalmix/finalmix/depth17` | `ex262_depth17.aig` |
| 18 | 231 | `seed13/hybrid/relax/relax/d17c18r1` | `ex262_d17c18r1.aig` |
| 19 | 225 | `seed12/hybrid/refine/refine/p1c6` | `ex262_care6.aig` |
| 20 | 223 | `seed12/hybrid/extract/extract/d20r2` | `ex262-20.aig` |
| 21 | 222 | `seed12/hybrid/extract/extract/d21r2` | `ex262-21.aig` |
| 22 | 221 | `seed12/hybrid/flex/flex/d22p4` | `ex262_d22p4.aig` |
| 23 | 220 | `seed11/hybrid/care/care/d23i10n1` | `ex262_d23i10n1.aig` |
| 28 | 215 | `seed12/hybrid/refine/refine/p0c11` | `ex262_care11.aig` |

### ex263

score 94.29 · VBS depths 17 · covered 17 · front steps 13 · min depth 15 (5049 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5049 | `seed12/hybrid/finalmix/finalmix/area15` | `ex263_area15.aig` |
| 16 | 983 | `seed13/hybrid/tightcare/tightcare/d16p3` | `ex263d16p3.aig` |
| 17 | 353 | `seed13/hybrid/repeat/repeat/d17c17r3` | `ex263_d17c17r3.aig` |
| 18 | 342 | `seed13/hybrid/refine/refine/p1c3` | `ex263_care3.aig` |
| 19 | 335 | `seed13/hybrid/xorcare/xorcare/d19p5` | `ex263_d19p5.aig` |
| 20 | 329 | `seed13/hybrid/relax/relax/d19c20r1` | `ex263_d19c20r1.aig` |
| 21 | 320 | `seed12/hybrid/extract/extract/d21r2` | `ex263-21.aig` |
| 23 | 316 | `seed13/hybrid/repeat/repeat/d21c23r4` | `ex263_d21c23r4.aig` |
| 24 | 315 | `seed12/hybrid/products/products/d25p5` | `ex263_d25p5.aig` |
| 26 | 312 | `seed13/hybrid/local/local/area26` | `ex263_area26.aig` |
| 28 | 310 | `seed13/hybrid/repeat/repeat/d26c34r0` | `ex263_d26c34r0.aig` |
| 74 | 308 | `seed13/hybrid/extract/extract/d75r3` | `ex263-75.aig` |
| 75 | 307 | `seed13/hybrid/repeat/repeat/d74c82r4` | `ex263_d74c82r4.aig` |

### ex264

score 107.14 · VBS depths 21 · covered 21 · front steps 16 · min depth 17 (24448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 24448 | `seed7/hybrid/wide/remap/L17` | `ex264_l17.aig` |
| 18 | 1016 | `seed13/hybrid/tightcare/tightcare/d18p3` | `ex264d18p3.aig` |
| 19 | 469 | `seed13/hybrid/refine/refine/p1c2` | `ex264_care2.aig` |
| 20 | 449 | `seed13/hybrid/repeat/repeat/d20c20r3` | `ex264_d20c20r3.aig` |
| 21 | 443 | `seed12/hybrid/refine/refine/p0c4` | `ex264_care4.aig` |
| 22 | 441 | `seed12/hybrid/flex/flex/d22p0` | `ex264_d22p0.aig` |
| 23 | 437 | `seed12/hybrid/products/products/d23p7` | `ex264_d23p7.aig` |
| 24 | 432 | `seed12/hybrid/flex/flex/d24p2` | `ex264_d24p2.aig` |
| 25 | 430 | `seed12/hybrid/refine/refine/p0c8` | `ex264_care8.aig` |
| 26 | 429 | `seed11/hybrid/care/care/d26i9n1` | `ex264_d26i9n1.aig` |
| 28 | 425 | `seed12/hybrid/extract/extract/d28r2` | `ex264-28.aig` |
| 29 | 424 | `seed13/hybrid/repeat/repeat/d25c29r2` | `ex264_d25c29r2.aig` |
| 30 | 423 | `seed12/hybrid/flex/flex/d30p0` | `ex264_d30p0.aig` |
| 31 | 422 | `seed11/hybrid/care/care/d31i12n1` | `ex264_d31i12n1.aig` |
| 52 | 419 | `seed12/hybrid/refine/refine/p0c13` | `ex264_care13.aig` |
| 54 | 417 | `seed12/hybrid/refine/refine/p0c14` | `ex264_care14.aig` |

### ex265

score 91.67 · VBS depths 6 · covered 6 · front steps 4 · min depth 6 (57 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 57 | `seed12/hybrid/flex/flex/d6p0` | `ex265_d6p0.aig` |
| 7 | 42 | `seed9/gpu/wire/wire/d8n43l8i0/d10_polish` | `d10_polish.aig` |
| 12 | 40 | `seed9/hybrid/wire/wire/d11n42l13i2` | `ex265_2_13_2.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 87.67 · VBS depths 12 · covered 12 · front steps 11 · min depth 8 (145 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 145 | `seed13/hybrid/tightcare/tightcare/d8p3` | `ex266d8p3.aig` |
| 9 | 99 | `seed13/hybrid/tightcare/tightcare/d9p3` | `ex266d9p3.aig` |
| 12 | 91 | `seed13/hybrid/xorcare/xorcare/d12p11` | `ex266_d12p11.aig` |
| 13 | 87 | `seed13/hybrid/repeat/repeat/d12c13r9` | `ex266_d12c13r9.aig` |
| 17 | 82 | `seed12/hybrid/finalmix/finalmix/depth18` | `ex266_depth18.aig` |
| 18 | 80 | `seed12/hybrid/extract/extract/d18r2` | `ex266-18.aig` |
| 20 | 79 | `seed9/hybrid/wire/wire/d18n85l20i1` | `ex266_5_20_1.aig` |
| 21 | 78 | `seed10/hybrid/splice/splice/fast22` | `ex266_fast22.aig` |
| 22 | 77 | `seed13/hybrid/repeat/repeat/d21c22r1` | `ex266_d21c22r1.aig` |
| 23 | 76 | `fam/gpu3/gpu3/L5/d23_sweep` | `d23_sweep.aig` |
| 24 | 75 | `seed13/hybrid/relax/relax/d23c28r0` | `ex266_d23c28r0.aig` |

### ex267

score 92.24 · VBS depths 21 · covered 21 · front steps 24 · min depth 10 (321 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 321 | `seed13/hybrid/tightcare/tightcare/d10p4` | `ex267d10p4.aig` |
| 11 | 268 | `seed13/hybrid/tightcare/tightcare/d11p6` | `ex267d11p6.aig` |
| 12 | 214 | `seed13/hybrid/repeat/repeat/d12c12r12` | `ex267_d12c12r12.aig` |
| 13 | 206 | `seed13/hybrid/xorcare/xorcare/d13p0` | `ex267_d13p0.aig` |
| 14 | 202 | `seed13/hybrid/repeat/repeat/d13c14r8` | `ex267_d13c14r8.aig` |
| 15 | 174 | `seed13/hybrid/repeat/repeat/d15c15r4` | `ex267_d15c15r4.aig` |
| 16 | 160 | `seed13/hybrid/repeat/repeat/d16c16r11` | `ex267_d16c16r11.aig` |
| 17 | 158 | `seed13/hybrid/refine/refine/p0c6` | `ex267_care6.aig` |
| 18 | 155 | `seed13/hybrid/repeat/repeat/d17c18r3` | `ex267_d17c18r3.aig` |
| 19 | 150 | `seed13/hybrid/repeat/repeat/d19c19r5` | `ex267_d19c19r5.aig` |
| 21 | 148 | `seed13/hybrid/ctrl/ctrl/plaind21` | `ex267d21plain0.aig` |
| 22 | 147 | `seed13/hybrid/finalmix/finalmix/area23` | `ex267_area23.aig` |
| 26 | 138 | `seed13/hybrid/local/local/area26` | `ex267_area26.aig` |
| 27 | 134 | `seed13/hybrid/local/local/depth29` | `ex267_depth29.aig` |
| 28 | 133 | `seed12/hybrid/extract/extract/d28r2` | `ex267-28.aig` |
| 29 | 129 | `seed13/hybrid/divisors/divisors/depth30` | `ex267_depth30.aig` |
| 30 | 127 | `seed13/hybrid/repeat/repeat/d29c30r3` | `ex267_d29c30r3.aig` |
| 31 | 126 | `seed12/hybrid/refine/refine/p1c15` | `ex267_care15.aig` |
| 32 | 124 | `seed13/hybrid/relax/relax/d31c32r3` | `ex267_d31c32r3.aig` |
| 33 | 122 | `seed13/hybrid/xorcare/xorcare/d33p2` | `ex267_d33p2.aig` |
| 35 | 121 | `seed10/hybrid/splice/splice/fast36` | `ex267_fast36.aig` |
| 36 | 120 | `seed10/hybrid/splice/splice/tight36` | `ex267_tight36.aig` |
| 37 | 119 | `seed13/hybrid/repeat/repeat/d35c37r10` | `ex267_d35c37r10.aig` |
| 39 | 118 | `seed13/hybrid/repeat/repeat/d36c39r12` | `ex267_d36c39r12.aig` |

### ex268

score 96.67 · VBS depths 30 · covered 30 · front steps 30 · min depth 12 (570 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 570 | `seed13/hybrid/tightcare/tightcare/d12p6` | `ex268d12p6.aig` |
| 13 | 551 | `seed13/hybrid/tightcare/tightcare/d13p5` | `ex268d13p5.aig` |
| 14 | 371 | `seed13/hybrid/repeat/repeat/d14c14r3` | `ex268_d14c14r3.aig` |
| 15 | 348 | `seed13/hybrid/repeat/repeat/d15c15r1` | `ex268_d15c15r1.aig` |
| 16 | 335 | `seed13/hybrid/repeat/repeat/d16c16r1` | `ex268_d16c16r1.aig` |
| 17 | 331 | `seed13/hybrid/xorcare/xorcare/d17p5` | `ex268_d17p5.aig` |
| 18 | 324 | `seed13/hybrid/repeat/repeat/d17c18r5` | `ex268_d17c18r5.aig` |
| 19 | 322 | `seed13/hybrid/finalmix/finalmix/area19` | `ex268_area19.aig` |
| 20 | 318 | `seed13/hybrid/repeat/repeat/d20c20r5` | `ex268_d20c20r5.aig` |
| 21 | 274 | `seed13/hybrid/repeat/repeat/d21c21r4` | `ex268_d21c21r4.aig` |
| 22 | 259 | `seed13/hybrid/repeat/repeat/d22c22r10` | `ex268_d22c22r10.aig` |
| 23 | 244 | `seed13/hybrid/finalmix/finalmix/depth23` | `ex268_depth23.aig` |
| 25 | 235 | `seed13/hybrid/repeat/repeat/d25c25r6` | `ex268_d25c25r6.aig` |
| 26 | 234 | `seed12/hybrid/products/products/d26p10` | `ex268_d26p10.aig` |
| 27 | 225 | `seed13/hybrid/refine/refine/p0c13` | `ex268_care13.aig` |
| 29 | 223 | `seed12/hybrid/products/products/d29p3` | `ex268_d29p3.aig` |
| 35 | 221 | `seed13/hybrid/repeat/repeat/d35c35r8` | `ex268_d35c35r8.aig` |
| 36 | 197 | `seed13/hybrid/finalmix/finalmix/area36` | `ex268_area36.aig` |
| 37 | 196 | `seed13/hybrid/repeat/repeat/d36c37r0` | `ex268_d36c37r0.aig` |
| 38 | 191 | `seed13/hybrid/xorcare/xorcare/d38p4` | `ex268_d38p4.aig` |
| 39 | 184 | `seed13/hybrid/xorcare/xorcare/d39p10` | `ex268_d39p10.aig` |
| 43 | 179 | `seed13/hybrid/finalmix/finalmix/area43` | `ex268_area43.aig` |
| 45 | 177 | `seed13/hybrid/finalmix/finalmix/area46` | `ex268_area46.aig` |
| 47 | 175 | `seed13/hybrid/repeat/repeat/d47c47r4` | `ex268_d47c47r4.aig` |
| 48 | 174 | `seed12/hybrid/flex/flex/d48p5` | `ex268_d48p5.aig` |
| 49 | 173 | `seed12/hybrid/flex/flex/d49p0` | `ex268_d49p0.aig` |
| 50 | 171 | `seed12/hybrid/flex/flex/d50p1` | `ex268_d50p1.aig` |
| 51 | 170 | `seed12/hybrid/flex/flex/d51p2` | `ex268_d51p2.aig` |
| 53 | 169 | `seed13/hybrid/local/local/area54` | `ex268_area54.aig` |
| 56 | 168 | `seed11/hybrid/paircare/paircare/d56i27n0` | `ex268d56i27n0.aig` |

### ex269

score 106.54 · VBS depths 50 · covered 50 · front steps 35 · min depth 14 (1385 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1385 | `seed13/hybrid/tightcare/tightcare/d14p3` | `ex269d14p3.aig` |
| 15 | 1228 | `seed13/hybrid/tightcare/tightcare/d15p3` | `ex269d15p3.aig` |
| 19 | 531 | `seed13/hybrid/repeat/repeat/d19c19r3` | `ex269_d19c19r3.aig` |
| 20 | 501 | `seed13/hybrid/divisors/divisors/area20` | `ex269_area20.aig` |
| 21 | 486 | `seed13/hybrid/finalmix/finalmix/area21` | `ex269_area21.aig` |
| 24 | 483 | `seed13/hybrid/finalmix/finalmix/area24` | `ex269_area24.aig` |
| 25 | 357 | `seed13/hybrid/xorcare/xorcare/d25p5` | `ex269_d25p5.aig` |
| 26 | 349 | `seed13/hybrid/finalmix/finalmix/area26` | `ex269_area26.aig` |
| 27 | 346 | `seed13/hybrid/finalmix/finalmix/depth28` | `ex269_depth28.aig` |
| 28 | 338 | `seed13/hybrid/local/local/area28` | `ex269_area28.aig` |
| 29 | 335 | `seed13/hybrid/finalmix/finalmix/area30` | `ex269_area30.aig` |
| 31 | 326 | `seed13/hybrid/finalmix/finalmix/area31` | `ex269_area31.aig` |
| 32 | 321 | `seed13/hybrid/repeat/repeat/d32c33r1` | `ex269_d32c33r1.aig` |
| 33 | 316 | `seed13/hybrid/finalmix/finalmix/area33` | `ex269_area33.aig` |
| 34 | 312 | `seed13/hybrid/xorcare/xorcare/d34p0` | `ex269_d34p0.aig` |
| 36 | 309 | `seed12/hybrid/flex/flex/d36p3` | `ex269_d36p3.aig` |
| 37 | 304 | `seed13/hybrid/finalmix/finalmix/area38` | `ex269_area38.aig` |
| 46 | 281 | `seed13/hybrid/finalmix/finalmix/area46` | `ex269_area46.aig` |
| 47 | 273 | `seed13/hybrid/extract/extract/d47r3` | `ex269-47.aig` |
| 50 | 271 | `seed13/hybrid/extract/extract/d50r3` | `ex269-50.aig` |
| 51 | 258 | `seed13/hybrid/finalmix/finalmix/area51` | `ex269_area51.aig` |
| 55 | 256 | `seed13/hybrid/finalmix/finalmix/area55` | `ex269_area55.aig` |
| 59 | 251 | `seed13/hybrid/finalmix/finalmix/area59` | `ex269_area59.aig` |
| 61 | 249 | `seed13/hybrid/xorcare/xorcare/d61p6` | `ex269_d61p6.aig` |
| 62 | 247 | `seed13/hybrid/repeat/repeat/d60c62r9` | `ex269_d60c62r9.aig` |
| 63 | 243 | `seed13/hybrid/repeat/repeat/d61c63r10` | `ex269_d61c63r10.aig` |
| 67 | 242 | `seed13/hybrid/repeat/repeat/d64c67r4` | `ex269_d64c67r4.aig` |
| 68 | 241 | `seed12/hybrid/extract/extract/d68r2` | `ex269-68.aig` |
| 69 | 238 | `seed13/hybrid/repeat/repeat/d68c69r8` | `ex269_d68c69r8.aig` |
| 70 | 237 | `seed12/hybrid/extract/extract/d70r2` | `ex269-70.aig` |
| 71 | 236 | `seed13/hybrid/repeat/repeat/d70c71r0` | `ex269_d70c71r0.aig` |
| 72 | 233 | `seed12/hybrid/extract/extract/d72r2` | `ex269-72.aig` |
| 74 | 231 | `seed13/hybrid/relax/relax/d72c77r0` | `ex269_d72c77r0.aig` |
| 77 | 229 | `seed12/abc/Glide/Glide/j5+abcarea` | `ex269-Glide-j5-area.aig` |
| 79 | 228 | `seed13/hybrid/finalmix/finalmix/area81` | `ex269_area81.aig` |

### ex270

score 98.38 · VBS depths 13 · covered 13 · front steps 9 · min depth 8 (352 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 352 | `seed13/hybrid/tightcare/tightcare/d8p2` | `ex270d8p2.aig` |
| 9 | 277 | `seed13/hybrid/tightcare/tightcare/d9p1` | `ex270d9p1.aig` |
| 10 | 219 | `seed13/hybrid/repeat/repeat/d10c10r10` | `ex270_d10c10r10.aig` |
| 11 | 177 | `seed13/hybrid/tightcare/tightcare/d11p1` | `ex270d11p1.aig` |
| 12 | 170 | `seed13/hybrid/repeat/repeat/d12c12r7` | `ex270_d12c12r7.aig` |
| 13 | 157 | `seed13/hybrid/repeat/repeat/d13c13r3` | `ex270_d13c13r3.aig` |
| 16 | 151 | `seed13/hybrid/finalmix/finalmix/depth24` | `ex270_depth24.aig` |
| 18 | 147 | `seed13/hybrid/repeat/repeat/d14c18r7` | `ex270_d14c18r7.aig` |
| 23 | 143 | `seed13/hybrid/finalmix/finalmix/area24` | `ex270_area24.aig` |

### ex271

score 110.83 · VBS depths 30 · covered 30 · front steps 11 · min depth 11 (1024 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1024 | `seed13/hybrid/tightcare/tightcare/d11p2` | `ex271d11p2.aig` |
| 12 | 844 | `seed13/hybrid/tightcare/tightcare/d12p1` | `ex271d12p1.aig` |
| 13 | 694 | `seed13/hybrid/tightcare/tightcare/d13p2` | `ex271d13p2.aig` |
| 14 | 556 | `seed13/hybrid/repeat/repeat/d14c14r5` | `ex271_d14c14r5.aig` |
| 15 | 309 | `seed13/hybrid/refine/refine/p1c4` | `ex271_care4.aig` |
| 16 | 289 | `seed13/hybrid/finalmix/finalmix/area16` | `ex271_area16.aig` |
| 18 | 286 | `seed13/hybrid/local/local/depth21` | `ex271_depth21.aig` |
| 19 | 277 | `seed13/hybrid/finalmix/finalmix/depth21` | `ex271_depth21.aig` |
| 20 | 274 | `seed13/hybrid/finalmix/finalmix/area20` | `ex271_area20.aig` |
| 21 | 268 | `seed13/hybrid/local/local/area21` | `ex271_area21.aig` |
| 29 | 255 | `seed13/hybrid/repeat/repeat/d21c29r5` | `ex271_d21c29r5.aig` |

### ex272

score 121.36 · VBS depths 22 · covered 22 · front steps 11 · min depth 13 (3095 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3095 | `seed13/hybrid/tightcare/tightcare/d13p1` | `ex272d13p1.aig` |
| 14 | 2626 | `seed13/hybrid/tightcare/tightcare/d14p1` | `ex272d14p1.aig` |
| 15 | 2085 | `seed13/hybrid/tightcare/tightcare/d15p1` | `ex272d15p1.aig` |
| 16 | 1627 | `seed13/hybrid/local/local/area16` | `ex272_area16.aig` |
| 17 | 494 | `seed12/hybrid/products/products/d17p1` | `ex272_d17p1.aig` |
| 20 | 470 | `seed13/hybrid/finalmix/finalmix/depth21` | `ex272_depth21.aig` |
| 21 | 450 | `seed13/hybrid/finalmix/finalmix/area21` | `ex272_area21.aig` |
| 22 | 445 | `seed13/hybrid/finalmix/finalmix/area22` | `ex272_area22.aig` |
| 25 | 436 | `seed13/hybrid/finalmix/finalmix/depth30` | `ex272_depth30.aig` |
| 29 | 427 | `seed13/hybrid/finalmix/finalmix/area29` | `ex272_area29.aig` |
| 30 | 417 | `seed13/hybrid/finalmix/finalmix/area30` | `ex272_area30.aig` |

### ex273

score 112.00 · VBS depths 23 · covered 23 · front steps 10 · min depth 15 (9964 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9964 | `seed11/hybrid/remap/remap/L15` | `ex273_l15.aig` |
| 16 | 8474 | `seed13/hybrid/finalmix/finalmix/area16` | `ex273_area16.aig` |
| 17 | 6855 | `seed13/hybrid/finalmix/finalmix/area17` | `ex273_area17.aig` |
| 18 | 3817 | `seed13/hybrid/local/local/area18` | `ex273_area18.aig` |
| 19 | 721 | `seed13/hybrid/refine/refine/p0c4` | `ex273_care4.aig` |
| 20 | 690 | `seed13/hybrid/refine/refine/p0c5` | `ex273_care5.aig` |
| 23 | 685 | `seed13/hybrid/finalmix/finalmix/depth24` | `ex273_depth24.aig` |
| 24 | 638 | `seed13/hybrid/repeat/repeat/d20c24r2` | `ex273_d20c24r2.aig` |
| 25 | 633 | `seed13/hybrid/finalmix/finalmix/area25` | `ex273_area25.aig` |
| 33 | 604 | `seed13/hybrid/finalmix/finalmix/area33` | `ex273_area33.aig` |

### ex274

score 114.34 · VBS depths 29 · covered 29 · front steps 10 · min depth 17 (32983 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 32983 | `seed10/gpu/sqmix/sqmix/L17+abc/dmin_polish` | `dmin_polish.aig` |
| 18 | 25852 | `seed13/hybrid/remap/remap/L18` | `ex274_l18.aig` |
| 19 | 17517 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex274_beam20_l19.aig` |
| 20 | 999 | `seed13/hybrid/finalmix/finalmix/area20` | `ex274_area20.aig` |
| 21 | 978 | `seed13/hybrid/finalmix/finalmix/depth22` | `ex274_depth22.aig` |
| 22 | 964 | `seed13/hybrid/finalmix/finalmix/area22` | `ex274_area22.aig` |
| 23 | 927 | `seed13/hybrid/finalmix/finalmix/area23` | `ex274_area23.aig` |
| 24 | 905 | `seed13/hybrid/finalmix/finalmix/area24` | `ex274_area24.aig` |
| 30 | 857 | `seed13/hybrid/finalmix/finalmix/depth32` | `ex274_depth32.aig` |
| 32 | 840 | `seed13/hybrid/finalmix/finalmix/area32` | `ex274_area32.aig` |

### ex275

score 94.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (35 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 35 | `seed9/gpu/wire/wire/d6n36l6i0/d7_sweep` | `d7_sweep.aig` |
| 7 | 34 | `fam/sweep4/ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7` | `ex275_ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7.aig` |

### ex276

score 83.33 · VBS depths 9 · covered 9 · front steps 7 · min depth 8 (82 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 82 | `seed13/hybrid/tightcare/tightcare/d8p6` | `ex276d8p6.aig` |
| 9 | 76 | `seed9/gpu/wire/wire/d9n82l9i0/dmin_polish` | `dmin_polish.aig` |
| 10 | 74 | `seed12/hybrid/products/products/d10p3` | `ex276_d10p3.aig` |
| 11 | 72 | `seed12/hybrid/extract/extract/d11r3` | `ex276-11.aig` |
| 12 | 71 | `seed11/hybrid/care/care/d15i5n3` | `ex276_d15i5n3.aig` |
| 18 | 70 | `seed12/hybrid/fuse/fuse/area19` | `ex276_area19.aig` |
| 20 | 65 | `seed12/hybrid/refine/refine/p0c6` | `ex276_care6.aig` |

### ex277

score 80.47 · VBS depths 19 · covered 19 · front steps 11 · min depth 10 (201 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 201 | `seed13/hybrid/tightcare/tightcare/d10p4` | `ex277d10p4.aig` |
| 11 | 187 | `seed13/hybrid/repeat/repeat/d11c11r10` | `ex277_d11c11r10.aig` |
| 12 | 175 | `seed13/hybrid/tightcare/tightcare/d12p1` | `ex277d12p1.aig` |
| 15 | 173 | `seed13/hybrid/repeat/repeat/d15c15r10` | `ex277_d15c15r10.aig` |
| 16 | 159 | `seed13/hybrid/repeat/repeat/d16c16r12` | `ex277_d16c16r12.aig` |
| 17 | 151 | `seed13/hybrid/repeat/repeat/d17c17r7` | `ex277_d17c17r7.aig` |
| 18 | 134 | `seed12/hybrid/flex/flex/d18p0` | `ex277_d18p0.aig` |
| 19 | 130 | `seed11/hybrid/finalcare/finalcare/d19i8n1` | `ex277d19i8n1.aig` |
| 20 | 128 | `seed12/hybrid/TwinRel/TwinRel/td19h21+abcdrw` | `ex277_19_21+abcdrw.aig` |
| 22 | 116 | `seed12/hybrid/fuse/fuse/depth25` | `ex277_depth25.aig` |
| 31 | 108 | `seed13/hybrid/divisors/divisors/area31` | `ex277_area31.aig` |

### ex278

score 88.41 · VBS depths 27 · covered 27 · front steps 26 · min depth 11 (543 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 543 | `seed13/hybrid/tightcare/tightcare/d11p6` | `ex278d11p6.aig` |
| 12 | 421 | `seed13/hybrid/finalmix/finalmix/area12` | `ex278_area12.aig` |
| 13 | 412 | `seed13/hybrid/xorcare/xorcare/d13p4` | `ex278_d13p4.aig` |
| 16 | 406 | `seed13/hybrid/repeat/repeat/d13c16r3` | `ex278_d13c16r3.aig` |
| 17 | 302 | `seed13/hybrid/finalmix/finalmix/area17` | `ex278_area17.aig` |
| 18 | 297 | `seed13/hybrid/repeat/repeat/d18c18r0` | `ex278_d18c18r0.aig` |
| 19 | 288 | `seed13/hybrid/repeat/repeat/d19c19r1` | `ex278_d19c19r1.aig` |
| 20 | 279 | `seed13/hybrid/repeat/repeat/d20c20r4` | `ex278_d20c20r4.aig` |
| 21 | 254 | `seed12/hybrid/extract/extract/d21r2` | `ex278-21.aig` |
| 22 | 248 | `seed13/hybrid/finalmix/finalmix/area22` | `ex278_area22.aig` |
| 23 | 242 | `seed13/hybrid/repeat/repeat/d21c23r12` | `ex278_d21c23r12.aig` |
| 25 | 205 | `seed13/hybrid/finalmix/finalmix/depth28` | `ex278_depth28.aig` |
| 26 | 198 | `seed13/hybrid/xorcare/xorcare/d26p0` | `ex278_d26p0.aig` |
| 27 | 195 | `seed13/hybrid/refine/refine/p0c10` | `ex278_care10.aig` |
| 28 | 193 | `seed13/hybrid/local/local/area28` | `ex278_area28.aig` |
| 29 | 192 | `seed12/hybrid/finalmix/finalmix/area29` | `ex278_area29.aig` |
| 31 | 190 | `seed12/hybrid/finalmix/finalmix/area32` | `ex278_area32.aig` |
| 32 | 187 | `seed13/hybrid/repeat/repeat/d31c34r7` | `ex278_d31c34r7.aig` |
| 35 | 182 | `seed13/hybrid/repeat/repeat/d35c35r4` | `ex278_d35c35r4.aig` |
| 36 | 179 | `seed12/hybrid/fuse/fuse/area36` | `ex278_area36.aig` |
| 37 | 176 | `seed13/hybrid/repeat/repeat/d36c37r4` | `ex278_d36c37r4.aig` |
| 38 | 173 | `seed12/hybrid/products/products/d38p7` | `ex278_d38p7.aig` |
| 39 | 172 | `seed12/hybrid/fuse/fuse/area39` | `ex278_area39.aig` |
| 41 | 170 | `seed13/hybrid/local/local/area42` | `ex278_area42.aig` |
| 44 | 169 | `seed13/hybrid/relax/relax/d43c44r1` | `ex278_d43c44r1.aig` |
| 45 | 164 | `seed13/hybrid/xorcare/xorcare/d45p3` | `ex278_d45p3.aig` |

### ex279

score 91.41 · VBS depths 39 · covered 39 · front steps 38 · min depth 13 (898 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 898 | `seed13/hybrid/tightcare/tightcare/d13p0` | `ex279d13p0.aig` |
| 14 | 868 | `seed13/hybrid/tightcare/tightcare/d14p0` | `ex279d14p0.aig` |
| 15 | 846 | `seed13/hybrid/tightcare/tightcare/d15p2` | `ex279d15p2.aig` |
| 16 | 839 | `seed13/hybrid/repeat/repeat/d16c16r1` | `ex279_d16c16r1.aig` |
| 17 | 827 | `seed13/hybrid/refine/refine/p2c4` | `ex279_care4.aig` |
| 18 | 825 | `seed13/hybrid/finalmix/finalmix/area19` | `ex279_area19.aig` |
| 20 | 474 | `seed13/hybrid/repeat/repeat/d20c20r2` | `ex279_d20c20r2.aig` |
| 21 | 439 | `seed13/hybrid/xorcare/xorcare/d21p5` | `ex279_d21p5.aig` |
| 22 | 430 | `seed13/hybrid/finalmix/finalmix/area22` | `ex279_area22.aig` |
| 23 | 417 | `seed13/hybrid/finalmix/finalmix/area23` | `ex279_area23.aig` |
| 24 | 414 | `seed13/hybrid/finalmix/finalmix/area24` | `ex279_area24.aig` |
| 25 | 406 | `seed13/hybrid/finalmix/finalmix/area25` | `ex279_area25.aig` |
| 26 | 405 | `seed13/hybrid/repeat/repeat/d26c26r1` | `ex279_d26c26r1.aig` |
| 27 | 347 | `seed13/hybrid/finalmix/finalmix/area27` | `ex279_area27.aig` |
| 28 | 341 | `seed13/hybrid/finalmix/finalmix/area28` | `ex279_area28.aig` |
| 29 | 334 | `seed13/hybrid/repeat/repeat/d29c29r3` | `ex279_d29c29r3.aig` |
| 30 | 310 | `seed13/hybrid/repeat/repeat/d30c30r2` | `ex279_d30c30r2.aig` |
| 31 | 304 | `seed13/hybrid/divisors/divisors/area31` | `ex279_area31.aig` |
| 32 | 299 | `seed13/hybrid/repeat/repeat/d31c32r1` | `ex279_d31c32r1.aig` |
| 33 | 291 | `seed13/hybrid/refine/refine/p2c15` | `ex279_care15.aig` |
| 35 | 289 | `seed13/hybrid/repeat/repeat/d33c36r4` | `ex279_d33c36r4.aig` |
| 36 | 287 | `seed13/hybrid/xorcare/xorcare/d36p2` | `ex279_d36p2.aig` |
| 37 | 284 | `seed13/hybrid/xorcare/xorcare/d37p1` | `ex279_d37p1.aig` |
| 41 | 282 | `seed13/hybrid/local/local/area41` | `ex279_area41.aig` |
| 42 | 277 | `seed13/hybrid/finalmix/finalmix/area42` | `ex279_area42.aig` |
| 43 | 272 | `seed13/hybrid/relax/relax/d41c43r4` | `ex279_d41c43r4.aig` |
| 45 | 270 | `seed13/hybrid/xorcare/xorcare/d45p0` | `ex279_d45p0.aig` |
| 46 | 265 | `seed13/hybrid/finalmix/finalmix/area46` | `ex279_area46.aig` |
| 47 | 259 | `seed12/hybrid/products/products/d47p6` | `ex279_d47p6.aig` |
| 49 | 252 | `seed13/hybrid/repeat/repeat/d47c49r2` | `ex279_d47c49r2.aig` |
| 51 | 251 | `seed13/hybrid/relax/relax/d47c51r0` | `ex279_d47c51r0.aig` |
| 52 | 248 | `seed13/hybrid/repeat/repeat/d50c52r10` | `ex279_d50c52r10.aig` |
| 54 | 244 | `seed12/hybrid/finalmix/finalmix/area54` | `ex279_area54.aig` |
| 55 | 241 | `seed13/hybrid/xorcare/xorcare/d55p0` | `ex279_d55p0.aig` |
| 56 | 236 | `seed12/hybrid/products/products/d56p7` | `ex279_d56p7.aig` |
| 58 | 233 | `seed13/hybrid/local/local/area59` | `ex279_area59.aig` |
| 63 | 232 | `seed13/hybrid/repeat/repeat/d56c63r11` | `ex279_d56c63r11.aig` |
| 64 | 231 | `seed12/hybrid/products/products/d64p9` | `ex279_d64p9.aig` |

### ex280

score 93.80 · VBS depths 10 · covered 10 · front steps 10 · min depth 12 (213 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 213 | `seed12/hybrid/refine/refine/p0c0` | `ex280_care0.aig` |
| 13 | 167 | `seed12/hybrid/extract/extract/d13r2` | `ex280-13.aig` |
| 14 | 147 | `seed12/hybrid/flex/flex/d14p2` | `ex280_d14p2.aig` |
| 15 | 146 | `seed13/hybrid/repeat/repeat/d14c15r0` | `ex280_d14c15r0.aig` |
| 16 | 133 | `seed13/hybrid/local/local/area16` | `ex280_area16.aig` |
| 18 | 128 | `seed13/hybrid/repeat/repeat/d16c18r0` | `ex280_d16c18r0.aig` |
| 19 | 125 | `seed12/hybrid/flex/flex/d19p0` | `ex280_d19p0.aig` |
| 22 | 113 | `seed11/hybrid/fuse/fuse/tight22` | `ex280_tight22.aig` |
| 24 | 110 | `seed11/hybrid/fuse/fuse/tight24` | `ex280_tight24.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 91.58 · VBS depths 12 · covered 12 · front steps 14 · min depth 12 (252 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 252 | `seed12/hybrid/products/products/d12p0` | `ex281_d12p0.aig` |
| 13 | 218 | `seed13/hybrid/finalmix/finalmix/area13` | `ex281_area13.aig` |
| 14 | 188 | `seed12/hybrid/flex/flex/d14p0` | `ex281_d14p0.aig` |
| 15 | 187 | `seed13/hybrid/repeat/repeat/d14c15r2` | `ex281_d14c15r2.aig` |
| 16 | 161 | `seed12/hybrid/extract/extract/d16r2` | `ex281-16.aig` |
| 17 | 159 | `seed12/hybrid/flex/flex/d17p2` | `ex281_d17p2.aig` |
| 18 | 147 | `seed13/hybrid/xorcare/xorcare/d18p0` | `ex281_d18p0.aig` |
| 19 | 146 | `seed12/hybrid/extract/extract/d19r2` | `ex281-19.aig` |
| 20 | 142 | `seed12/hybrid/extract/extract/d20r2` | `ex281-20.aig` |
| 21 | 135 | `seed13/hybrid/xorcare/xorcare/d22p6` | `ex281_d22p6.aig` |
| 23 | 131 | `seed11/hybrid/fuse/fuse/tight23` | `ex281_tight23.aig` |
| 24 | 125 | `seed11/hybrid/exchange/exchange/slack24` | `ex281_slack24.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 93.83 · VBS depths 12 · covered 12 · front steps 14 · min depth 12 (307 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 307 | `seed13/hybrid/tightcare/tightcare/d12p3` | `ex282d12p3.aig` |
| 13 | 288 | `seed13/hybrid/xorcare/xorcare/d13p3` | `ex282_d13p3.aig` |
| 14 | 212 | `seed13/hybrid/finalmix/finalmix/area14` | `ex282_area14.aig` |
| 15 | 197 | `seed12/hybrid/refine/refine/p1c3` | `ex282_care3.aig` |
| 16 | 179 | `seed12/hybrid/extract/extract/d16r2` | `ex282-16.aig` |
| 17 | 178 | `seed13/hybrid/repeat/repeat/d16c17r4` | `ex282_d16c17r4.aig` |
| 18 | 169 | `seed12/hybrid/products/products/d18p2` | `ex282_d18p2.aig` |
| 20 | 167 | `seed12/hybrid/flex/flex/d20p1` | `ex282_d20p1.aig` |
| 21 | 153 | `seed12/hybrid/extract/extract/d21r2` | `ex282-21.aig` |
| 22 | 146 | `seed11/hybrid/exchange/exchange/slack22` | `ex282_slack22.aig` |
| 24 | 138 | `seed10/hybrid/splice/splice/slack24` | `ex282_slack24.aig` |
| 26 | 132 | `seed10/hybrid/splice/splice/slack26` | `ex282_slack26.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 90.82 · VBS depths 11 · covered 11 · front steps 16 · min depth 13 (306 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 306 | `seed13/hybrid/refine/refine/p0c0` | `ex283_care0.aig` |
| 14 | 247 | `seed13/hybrid/finalmix/finalmix/depth15` | `ex283_depth15.aig` |
| 15 | 244 | `seed13/hybrid/finalmix/finalmix/area15` | `ex283_area15.aig` |
| 16 | 212 | `seed13/hybrid/extract/extract/d16r3` | `ex283-16.aig` |
| 17 | 209 | `seed11/hybrid/fuse/fuse/tight17` | `ex283_tight17.aig` |
| 18 | 189 | `seed13/hybrid/local/local/area18` | `ex283_area18.aig` |
| 19 | 183 | `seed13/hybrid/local/local/area19` | `ex283_area19.aig` |
| 20 | 175 | `seed12/hybrid/fuse/fuse/area20` | `ex283_area20.aig` |
| 22 | 168 | `seed12/hybrid/flex/flex/d22p0` | `ex283_d22p0.aig` |
| 24 | 160 | `seed12/hybrid/fuse/fuse/depth27` | `ex283_depth27.aig` |
| 25 | 159 | `seed13/hybrid/relax/relax/d24c25r2` | `ex283_d24c25r2.aig` |
| 26 | 154 | `seed12/hybrid/flex/flex/d26p2` | `ex283_d26p2.aig` |
| 27 | 151 | `seed12/hybrid/flex/flex/d27p0` | `ex283_d27p0.aig` |
| 28 | 149 | `seed12/hybrid/extract/extract/d28r2` | `ex283-28.aig` |
| 30 | 141 | `seed12/hybrid/extract/extract/d30r2` | `ex283-30.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 92.65 · VBS depths 17 · covered 17 · front steps 15 · min depth 13 (403 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 403 | `seed12/hybrid/flex/flex/d13p1` | `ex284_d13p1.aig` |
| 14 | 331 | `seed12/hybrid/extract/extract/d14r2` | `ex284-14.aig` |
| 16 | 236 | `seed13/hybrid/xorcare/xorcare/d16p3` | `ex284_d16p3.aig` |
| 17 | 230 | `seed13/hybrid/finalmix/finalmix/area17` | `ex284_area17.aig` |
| 18 | 197 | `seed12/hybrid/flex/flex/d18p0` | `ex284_d18p0.aig` |
| 19 | 196 | `seed13/hybrid/repeat/repeat/d18c19r10` | `ex284_d18c19r10.aig` |
| 20 | 184 | `seed12/hybrid/extract/extract/d20r2` | `ex284-20.aig` |
| 22 | 180 | `seed12/hybrid/extract/extract/d22r2` | `ex284-22.aig` |
| 24 | 174 | `seed12/hybrid/extract/extract/d24r2` | `ex284-24.aig` |
| 25 | 172 | `seed11/hybrid/exchange/exchange/slack25` | `ex284_slack25.aig` |
| 26 | 170 | `seed11/hybrid/exchange/exchange/slack26` | `ex284_slack26.aig` |
| 28 | 164 | `seed12/hybrid/flex/flex/d28p0` | `ex284_d28p0.aig` |
| 30 | 152 | `seed11/hybrid/exchange/exchange/slack30` | `ex284_slack30.aig` |
| 32 | 149 | `gpu-smooth-plus/L33/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 146 | `structured/pp_ripple_ripple_aoi+abca` | `ex284_pp_ripple_ripple_aoi+abca.aig` |

### ex285

score 90.25 · VBS depths 4 · covered 4 · front steps 7 · min depth 10 (205 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 205 | `seed9/gpu/recover/recover/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 187 | `seed11/hybrid/paircare/paircare/d11i1n0` | `ex285d11i1n0.aig` |
| 12 | 181 | `seed12/hybrid/extract/extract/d12r2` | `ex285-12.aig` |
| 13 | 170 | `seed12/hybrid/refine/refine/p0c3` | `ex285_care3.aig` |
| 14 | 168 | `seed11/seed/wing/wing/d14` | `ex285_wing14.aig` |
| 16 | 166 | `seed11/hybrid/paircare/paircare/d16i4n2` | `ex285d16i4n2.aig` |
| 21 | 165 | `seed13/hybrid/repeat/repeat/d16c24r6` | `ex285_d16c24r6.aig` |

### ex286

score 90.00 · VBS depths 7 · covered 7 · front steps 4 · min depth 11 (270 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 270 | `seed11/abc/wing/wing/d12+abcg` | `ex286_wing12+abcg.aig` |
| 12 | 210 | `seed11/seed/wing/wing/d12` | `ex286_wing12.aig` |
| 13 | 202 | `seed11/hybrid/fuse/fuse/fast13` | `ex286_fast13.aig` |
| 14 | 186 | `seed11/seed/wing/wing/d14` | `ex286_wing14.aig` |

### ex287

score 94.25 · VBS depths 4 · covered 4 · front steps 5 · min depth 11 (248 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 248 | `seed12/hybrid/products/products/d11p4` | `ex287_d11p4.aig` |
| 12 | 225 | `seed13/hybrid/repeat/repeat/d12c12r10` | `ex287_d12c12r10.aig` |
| 13 | 210 | `seed12/hybrid/products/products/d13p8` | `ex287_d13p8.aig` |
| 14 | 209 | `seed13/hybrid/relax/relax/d13c14r0` | `ex287_d13c14r0.aig` |
| 15 | 197 | `seed11/hybrid/exchange/exchange/slack15` | `ex287_slack15.aig` |

### ex288

score 95.67 · VBS depths 6 · covered 6 · front steps 4 · min depth 11 (328 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 328 | `seed11/abc/pola/pola/d11+abcr` | `ex288_pola11+abcr.aig` |
| 12 | 260 | `seed11/gpu/wing/wing/d12/d12_polish` | `d12_polish.aig` |
| 13 | 256 | `seed12/hybrid/flex/flex/d13p0` | `ex288_d13p0.aig` |
| 14 | 236 | `seed12/hybrid/flex/flex/d14p0` | `ex288_d14p0.aig` |

### ex289

score 88.75 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (361 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 361 | `seed13/hybrid/extract/extract/d11r3` | `ex289-11.aig` |
| 12 | 292 | `seed11/seed/wing/wing/d12` | `ex289_wing12.aig` |
| 13 | 282 | `seed12/hybrid/flex/flex/d13p0` | `ex289_d13p0.aig` |
| 14 | 263 | `seed13/hybrid/extract/extract/d14r3` | `ex289-14.aig` |

### ex290

score 562.50 · VBS depths 4 · covered 4 · front steps 3 · min depth 12 (571 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 571 | `seed13/hybrid/extract/extract/d12r3` | `ex290-12.aig` |
| 13 | 498 | `seed11/hybrid/paircare/paircare/d13i1n0` | `ex290d13i1n0.aig` |
| 14 | 496 | `seed11/hybrid/paircare/paircare/d14i2n0` | `ex290d14i2n0.aig` |

### ex291

score 814.62 · VBS depths 8 · covered 8 · front steps 6 · min depth 12 (731 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 731 | `seed11/hybrid/care/care/d12i0n0` | `ex291_d12i0n0.aig` |
| 13 | 594 | `fam/sweep4/ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13` | `ex291_ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13.aig` |
| 14 | 562 | `seed13/hybrid/tightcare/tightcare/d14p4` | `ex291d14p4.aig` |
| 15 | 560 | `fam/sweep4/plus0_sweep_1ea775_T60-sweep4L15` | `ex291_plus0_sweep_1ea775_T60-sweep4L15.aig` |
| 16 | 559 | `gpu-smooth-plus/L20/plus0_sweep` | `plus0_sweep.aig` |
| 17 | 558 | `seed13/hybrid/finalmix/finalmix/area22` | `ex291_area22.aig` |

### ex292

score 958.33 · VBS depths 6 · covered 6 · front steps 4 · min depth 12 (774 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 774 | `seed13/hybrid/tightcare/tightcare/d12p0` | `ex292d12p0.aig` |
| 13 | 641 | `seed13/hybrid/tightcare/tightcare/d13p4` | `ex292d13p4.aig` |
| 14 | 600 | `seed12/hybrid/refine/refine/p0c2` | `ex292_care2.aig` |
| 15 | 598 | `seed13/hybrid/tightcare/tightcare/d15p5` | `ex292d15p5.aig` |

### ex293

score 1055.50 · VBS depths 2 · covered 2 · front steps 3 · min depth 12 (869 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 869 | `seed13/hybrid/repeat/repeat/d12c12r1` | `ex293_d12c12r1.aig` |
| 13 | 681 | `seed12/hybrid/flexmid/flexmid/d13p0` | `ex293_d13p0.aig` |
| 14 | 638 | `seed12/hybrid/products/products/d14p1` | `ex293_d14p1.aig` |

### ex294

score 1256.27 · VBS depths 11 · covered 11 · front steps 4 · min depth 12 (932 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 932 | `seed13/hybrid/repeat/repeat/d12c12r2` | `ex294_d12c12r2.aig` |
| 13 | 736 | `seed11/hybrid/care/care/d13i1n1` | `ex294_d13i1n1.aig` |
| 14 | 684 | `seed13/hybrid/tightcare/tightcare/d14p0` | `ex294d14p0.aig` |
| 16 | 681 | `seed11/hybrid/exchange/exchange/slack16` | `ex294_slack16.aig` |

### ex295

score 114.20 · VBS depths 49 · covered 49 · front steps 30 · min depth 13 (8738 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 8738 | `seed13/hybrid/shallowmix/shallowmix/depth13` | `ex295_depth13.aig` |
| 15 | 8535 | `seed13/hybrid/shallowmix/shallowmix/area15` | `ex295_area15.aig` |
| 16 | 8215 | `seed13/hybrid/finalmix/finalmix/area16` | `ex295_area16.aig` |
| 17 | 8176 | `seed13/hybrid/shallowmix/shallowmix/area17` | `ex295_area17.aig` |
| 18 | 8163 | `seed13/hybrid/shallowmix/shallowmix/area18` | `ex295_area18.aig` |
| 23 | 2543 | `seed12/hybrid/follow/follow/d23p0` | `ex295_d23p0.aig` |
| 24 | 2144 | `seed13/hybrid/local/local/area24` | `ex295_area24.aig` |
| 25 | 2113 | `seed13/hybrid/local/local/area25` | `ex295_area25.aig` |
| 29 | 2111 | `seed13/hybrid/local/local/depth30` | `ex295_depth30.aig` |
| 30 | 2107 | `seed13/hybrid/divisors/divisors/area30` | `ex295_area30.aig` |
| 35 | 2103 | `seed13/hybrid/extend/extend/d30c35r0` | `ex295_d30c35r0.aig` |
| 49 | 1710 | `seed12/hybrid/fuse/fuse/area49` | `ex295_area49.aig` |
| 50 | 1656 | `seed13/hybrid/divisors/divisors/area50` | `ex295_area50.aig` |
| 51 | 1596 | `seed13/hybrid/refine/refine/p2c11` | `ex295_care11.aig` |
| 52 | 1556 | `seed13/hybrid/refine/refine/p1c12` | `ex295_care12.aig` |
| 53 | 1551 | `seed13/hybrid/refine/refine/p1c13` | `ex295_care13.aig` |
| 54 | 1517 | `seed13/hybrid/finalmix/finalmix/area54` | `ex295_area54.aig` |
| 55 | 1405 | `seed13/hybrid/refine/refine/p1c14` | `ex295_care14.aig` |
| 56 | 1373 | `seed13/hybrid/refine/refine/p2c15` | `ex295_care15.aig` |
| 59 | 1342 | `seed13/hybrid/finalmix/finalmix/area59` | `ex295_area59.aig` |
| 60 | 1324 | `seed13/hybrid/finalmix/finalmix/area60` | `ex295_area60.aig` |
| 61 | 1298 | `seed13/hybrid/refine/refine/p2c18` | `ex295_care18.aig` |
| 62 | 1274 | `seed13/hybrid/refine/refine/p1c19` | `ex295_care19.aig` |
| 63 | 1250 | `seed12/hybrid/flexmid/flexmid/d63p0` | `ex295_d63p0.aig` |
| 68 | 1244 | `seed13/hybrid/local/local/area68` | `ex295_area68.aig` |
| 69 | 1229 | `seed13/hybrid/refine/refine/p0c21` | `ex295_care21.aig` |
| 70 | 1221 | `seed13/hybrid/widecare/widecare/d70p0` | `ex295_d70p0.aig` |
| 71 | 1133 | `seed13/hybrid/repeat/repeat/d71c71r1` | `ex295_d71c71r1.aig` |
| 72 | 1110 | `seed13/hybrid/repeat/repeat/d72c72r0` | `ex295_d72c72r0.aig` |
| 73 | 1092 | `seed13/hybrid/refine/refine/p1c25` | `ex295_care25.aig` |

### ex296

score 94.29 · VBS depths 7 · covered 7 · front steps 19 · min depth 14 (11391 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11391 | `seed13/hybrid/shallowmix/shallowmix/area14` | `ex296_area14.aig` |
| 15 | 6506 | `seed13/hybrid/local/local/area15` | `ex296_area15.aig` |
| 16 | 6488 | `seed13/hybrid/local/local/depth16` | `ex296_depth16.aig` |
| 17 | 6475 | `seed13/hybrid/finalmix/finalmix/area17` | `ex296_area17.aig` |
| 48 | 1285 | `seed13/hybrid/refine/refine/p1c4` | `ex296_care4.aig` |
| 49 | 1224 | `seed13/hybrid/widecare/widecare/d49p0` | `ex296_d49p0.aig` |
| 50 | 1172 | `seed13/hybrid/refine/refine/p1c6` | `ex296_care6.aig` |
| 53 | 1137 | `seed13/hybrid/finalmix/finalmix/depth54` | `ex296_depth54.aig` |
| 54 | 1120 | `seed13/hybrid/finalmix/finalmix/area54` | `ex296_area54.aig` |
| 62 | 1116 | `seed13/hybrid/finalmix/finalmix/depth63` | `ex296_depth63.aig` |
| 63 | 1092 | `seed13/hybrid/finalmix/finalmix/area63` | `ex296_area63.aig` |
| 65 | 1087 | `seed13/hybrid/finalmix/finalmix/area65` | `ex296_area65.aig` |
| 66 | 1076 | `seed13/hybrid/refine/refine/p1c9` | `ex296_care9.aig` |
| 67 | 1064 | `seed13/hybrid/finalmix/finalmix/area67` | `ex296_area67.aig` |
| 68 | 1057 | `seed13/hybrid/refine/refine/p1c10` | `ex296_care10.aig` |
| 69 | 1048 | `seed12/hybrid/refine/refine/p0c11` | `ex296_care11.aig` |
| 71 | 1044 | `seed12/hybrid/flexmid/flexmid/d71p0` | `ex296_d71p0.aig` |
| 72 | 1035 | `seed13/hybrid/refine/refine/p2c13` | `ex296_care13.aig` |
| 78 | 1030 | `seed13/hybrid/finalmix/finalmix/area80` | `ex296_area80.aig` |

### ex297

score 182.68 · VBS depths 34 · covered 34 · front steps 17 · min depth 15 (35750 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 35750 | `seed11/seed/bank5/bank5/a1` | `ex297_1.aig` |
| 16 | 33340 | `seed9/seed/lut4/lut4/banks` | `ex297.aig` |
| 19 | 32767 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 32437 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 32414 | `gpu-smooth-vbs/L22/d22_polish` | `d22_polish.aig` |
| 25 | 32381 | `seed7/hybrid/choices/choices/L36` | `ex297_36.aig` |
| 26 | 6501 | `seed13/hybrid/finalmix/finalmix/area26` | `ex297_area26.aig` |
| 28 | 5699 | `seed13/hybrid/finalmix/finalmix/area28` | `ex297_area28.aig` |
| 29 | 5349 | `seed13/hybrid/finalmix/finalmix/area29` | `ex297_area29.aig` |
| 30 | 5274 | `seed13/hybrid/finalmix/finalmix/area30` | `ex297_area30.aig` |
| 57 | 2327 | `seed13/hybrid/widecare/widecare/d57p0` | `ex297_d57p0.aig` |
| 62 | 2204 | `seed13/hybrid/extend/extend/d57c62r0` | `ex297_d57c62r0.aig` |
| 66 | 1904 | `seed13/hybrid/local/local/area66` | `ex297_area66.aig` |
| 71 | 1789 | `seed13/hybrid/extend/extend/d66c71r0` | `ex297_d66c71r0.aig` |
| 83 | 1640 | `seed13/hybrid/divisors/divisors/area83` | `ex297_area83.aig` |
| 87 | 1580 | `seed13/hybrid/refine/refine/p2slack87` | `ex297_slack87.aig` |
| 89 | 1544 | `seed13/hybrid/finalmix/finalmix/area89` | `ex297_area89.aig` |

### ex298

score 105.50 · VBS depths 16 · covered 16 · front steps 20 · min depth 16 (39779 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 39779 | `seed10/hybrid/remap/remap/L16` | `ex298_l16.aig` |
| 17 | 22136 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/dmin_polish` | `dmin_polish.aig` |
| 18 | 22130 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d18_polish` | `d18_polish.aig` |
| 21 | 22108 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d21_polish` | `d21_polish.aig` |
| 22 | 22097 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d34_polish` | `d34_polish.aig` |
| 56 | 1773 | `seed13/hybrid/finalmix/finalmix/area56` | `ex298_area56.aig` |
| 57 | 1736 | `seed13/hybrid/finalmix/finalmix/area57` | `ex298_area57.aig` |
| 59 | 1718 | `seed13/hybrid/extend/extend/d56c59r0` | `ex298_d56c59r0.aig` |
| 60 | 1632 | `seed13/hybrid/finalmix/finalmix/area60` | `ex298_area60.aig` |
| 61 | 1621 | `seed13/hybrid/finalmix/finalmix/area61` | `ex298_area61.aig` |
| 62 | 1583 | `seed13/hybrid/finalmix/finalmix/area62` | `ex298_area62.aig` |
| 64 | 1524 | `seed13/hybrid/finalmix/finalmix/area64` | `ex298_area64.aig` |
| 65 | 1520 | `seed13/hybrid/refine/refine/p2c10` | `ex298_care10.aig` |
| 67 | 1507 | `seed13/hybrid/refine/refine/p2c11` | `ex298_care11.aig` |
| 68 | 1498 | `seed13/hybrid/refine/refine/p2slack68` | `ex298_slack68.aig` |
| 70 | 1478 | `seed13/hybrid/finalmix/finalmix/area70` | `ex298_area70.aig` |
| 72 | 1469 | `seed13/hybrid/finalmix/finalmix/area73` | `ex298_area73.aig` |
| 75 | 1465 | `seed13/hybrid/refine/refine/p2c14` | `ex298_care14.aig` |
| 80 | 1442 | `seed13/hybrid/finalmix/finalmix/area80` | `ex298_area80.aig` |
| 83 | 1430 | `seed13/hybrid/refine/refine/p1c16` | `ex298_care16.aig` |

### ex299

score 382.28 · VBS depths 46 · covered 46 · front steps 19 · min depth 17 (141703 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 141703 | `seed11/seed/bank5/bank5/a1` | `ex299_1.aig` |
| 21 | 117364 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 112954 | `d23a114431/dmin_polish` | `dmin_polish.aig` |
| 23 | 112162 | `gpu-smooth-vbs/L24/dmin_polish` | `dmin_polish.aig` |
| 28 | 112100 | `gpu-smooth-vbs/L24/d45_polish` | `d45_polish.aig` |
| 29 | 112096 | `gpu-smooth-vbs/L24/d110_polish` | `d110_polish.aig` |
| 30 | 19542 | `seed10/gpu/orbit/orbit/p0m3s1/dmin_polish` | `dmin_polish.aig` |
| 32 | 16049 | `seed10/gpu/cluster/cluster/foldm3t0/dmin_polish` | `dmin_polish.aig` |
| 65 | 3014 | `seed13/hybrid/widecare/widecare/d65p0` | `ex299_d65p0.aig` |
| 70 | 2877 | `seed13/hybrid/extend/extend/d65c70r0` | `ex299_d65c70r0.aig` |
| 75 | 2479 | `seed13/hybrid/local/local/area75` | `ex299_area75.aig` |
| 80 | 2382 | `seed13/hybrid/extend/extend/d75c80r0` | `ex299_d75c80r0.aig` |
| 92 | 2351 | `seed13/hybrid/finalmix/finalmix/area92` | `ex299_area92.aig` |
| 93 | 2316 | `seed13/hybrid/extend/extend/d92c93r0` | `ex299_d92c93r0.aig` |
| 94 | 2274 | `seed13/hybrid/divisors/divisors/area94` | `ex299_area94.aig` |
| 95 | 2093 | `seed13/hybrid/divisors/divisors/area95` | `ex299_area95.aig` |
| 96 | 2057 | `seed13/hybrid/divisors/divisors/area96` | `ex299_area96.aig` |
| 97 | 2040 | `seed13/hybrid/divisors/divisors/area97` | `ex299_area97.aig` |
| 101 | 2029 | `seed13/hybrid/extend/extend/d96c101r0` | `ex299_d96c101r0.aig` |
