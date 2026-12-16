# Verified fronts：每個深度上的最小 AND 與它的來源

本表由實驗目錄的 `scripts/front_report.py` 匯出。每個點都已對原始真值表通過 ABC `&cec`。
執行 `python3 scripts/score_ladder.py` 可用固定的 2,186 個 VBS 深度重算本次分數。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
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
| `seed11` | 1223 |
| `seed10` | 72 |
| `seed9` | 36 |
| `gpu-smooth-plus` | 33 |
| `seed7` | 23 |
| `seed8` | 12 |
| `gpu-smooth-vbs` | 9 |
| `gpu4` | 7 |
| `structured` | 5 |
| `gpu3` | 4 |
| `small` | 4 |
| `sweep4` | 3 |
| `best` | 1 |
| `d23a114431` | 1 |
| `gpu-mulsq` | 1 |
| `gpu2` | 1 |
| `seed6` | 1 |

## 逐題前緣

### ex200

score 89.17 · VBS depths 54 · covered 54 · front steps 19 · min depth 13 (3755 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3755 | `seed11/hybrid/refine/refine/p1slack13` | `ex200_slack13.aig` |
| 14 | 3743 | `seed11/hybrid/fuse/fuse/slack14` | `ex200_slack14.aig` |
| 27 | 1930 | `seed11/hybrid/refine/refine/p1slack27` | `ex200_slack27.aig` |
| 28 | 1626 | `seed11/hybrid/refine/refine/p0slack28` | `ex200_slack28.aig` |
| 29 | 1607 | `seed11/hybrid/refine/refine/p0slack29` | `ex200_slack29.aig` |
| 31 | 1500 | `seed11/hybrid/finalcare/finalcare/d31i5n0` | `ex200d31i5n0.aig` |
| 32 | 1499 | `seed11/hybrid/refine/refine/p0slack31` | `ex200_slack31.aig` |
| 36 | 1415 | `seed11/hybrid/refine/refine/p0slack36` | `ex200_slack36.aig` |
| 37 | 1303 | `seed11/hybrid/refine/refine/p0slack37` | `ex200_slack37.aig` |
| 39 | 1280 | `seed11/hybrid/refine/refine/p1slack39` | `ex200_slack39.aig` |
| 40 | 1276 | `seed11/hybrid/refine/refine/p0slack40` | `ex200_slack40.aig` |
| 42 | 1253 | `seed11/hybrid/refine/refine/p0slack42` | `ex200_slack42.aig` |
| 45 | 1252 | `seed11/hybrid/refine/refine/p1fast46` | `ex200_fast46.aig` |
| 46 | 1225 | `seed11/hybrid/refine/refine/p1slack46` | `ex200_slack46.aig` |
| 47 | 1221 | `seed11/hybrid/refine/refine/p0slack47` | `ex200_slack47.aig` |
| 48 | 1204 | `seed11/hybrid/refine/refine/p0slack48` | `ex200_slack48.aig` |
| 49 | 1202 | `seed11/hybrid/refine/refine/p0slack49` | `ex200_slack49.aig` |
| 52 | 1185 | `seed11/hybrid/refine/refine/p0slack52` | `ex200_slack52.aig` |
| 68 | 1168 | `seed11/hybrid/finalcare/finalcare/d69i16n0` | `ex200d69i16n0.aig` |

### ex201

score 84.62 · VBS depths 32 · covered 32 · front steps 19 · min depth 12 (1686 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1686 | `seed11/hybrid/refine/refine/p0slack12` | `ex201_slack12.aig` |
| 13 | 1667 | `seed11/hybrid/refine/refine/p0slack13` | `ex201_slack13.aig` |
| 19 | 1183 | `seed11/hybrid/refine/refine/p0fast19` | `ex201_fast19.aig` |
| 20 | 924 | `seed11/hybrid/refine/refine/p1c3` | `ex201_care3.aig` |
| 21 | 794 | `seed11/hybrid/refine/refine/p1c4` | `ex201_care4.aig` |
| 22 | 784 | `seed11/hybrid/refine/refine/p1c5` | `ex201_care5.aig` |
| 23 | 752 | `seed11/hybrid/refine/refine/p1fast23` | `ex201_fast23.aig` |
| 24 | 728 | `seed11/hybrid/finalcare/finalcare/d24i7n0` | `ex201d24i7n0.aig` |
| 25 | 707 | `seed11/hybrid/refine/refine/p0fast25` | `ex201_fast25.aig` |
| 26 | 704 | `seed11/hybrid/paircare/paircare/d26i9n0` | `ex201d26i9n0.aig` |
| 27 | 693 | `seed11/hybrid/finalcare/finalcare/d27i10n0` | `ex201d27i10n0.aig` |
| 28 | 689 | `seed11/hybrid/fuse/fuse/tight28` | `ex201_tight28.aig` |
| 29 | 672 | `seed11/hybrid/refine/refine/p0slack29` | `ex201_slack29.aig` |
| 30 | 663 | `seed11/hybrid/refine/refine/p1slack30` | `ex201_slack30.aig` |
| 31 | 658 | `seed11/hybrid/refine/refine/p1c14` | `ex201_care14.aig` |
| 34 | 657 | `seed11/hybrid/refine/refine/p1slack34` | `ex201_slack34.aig` |
| 35 | 652 | `seed11/hybrid/refine/refine/p0slack35` | `ex201_slack35.aig` |
| 41 | 645 | `seed11/hybrid/refine/refine/p1c17` | `ex201_care17.aig` |
| 46 | 641 | `seed11/hybrid/refine/refine/p0c18` | `ex201_care18.aig` |

### ex202

score 92.42 · VBS depths 40 · covered 40 · front steps 15 · min depth 13 (3810 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3810 | `seed11/hybrid/refine/refine/p0slack13` | `ex202_slack13.aig` |
| 14 | 3776 | `seed11/hybrid/fuse/fuse/slack14` | `ex202_slack14.aig` |
| 28 | 2001 | `seed11/hybrid/refine/refine/p0slack28` | `ex202_slack28.aig` |
| 29 | 1873 | `seed11/hybrid/fuse/fuse/slack29` | `ex202_slack29.aig` |
| 31 | 1826 | `seed11/hybrid/refine/refine/p0slack31` | `ex202_slack31.aig` |
| 32 | 1496 | `seed11/hybrid/refine/refine/p0slack32` | `ex202_slack32.aig` |
| 34 | 1434 | `seed11/hybrid/refine/refine/p1slack34` | `ex202_slack34.aig` |
| 35 | 1419 | `seed11/hybrid/refine/refine/p0slack35` | `ex202_slack35.aig` |
| 37 | 1351 | `seed11/hybrid/refine/refine/p0slack37` | `ex202_slack37.aig` |
| 38 | 1324 | `seed11/hybrid/refine/refine/p0slack38` | `ex202_slack38.aig` |
| 46 | 1273 | `seed11/hybrid/refine/refine/p0slack46` | `ex202_slack46.aig` |
| 47 | 1241 | `seed11/hybrid/finalcare/finalcare/d47i11n0` | `ex202d47i11n0.aig` |
| 51 | 1196 | `seed11/hybrid/refine/refine/p0slack51` | `ex202_slack51.aig` |
| 53 | 1180 | `seed11/hybrid/finalcare/finalcare/d54i14n0` | `ex202d54i14n0.aig` |
| 59 | 1160 | `seed11/hybrid/refine/refine/p0slack59` | `ex202_slack59.aig` |

### ex203

score 116.66 · VBS depths 50 · covered 50 · front steps 27 · min depth 15 (5305 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5305 | `seed11/hybrid/fuse/fuse/tight15` | `ex203_tight15.aig` |
| 16 | 5076 | `seed11/hybrid/fuse/fuse/tight16` | `ex203_tight16.aig` |
| 17 | 4262 | `seed11/hybrid/refine/refine/p0slack17` | `ex203_slack17.aig` |
| 18 | 4150 | `seed11/hybrid/refine/refine/p0slack18` | `ex203_slack18.aig` |
| 19 | 3958 | `seed11/hybrid/refine/refine/p0slack19` | `ex203_slack19.aig` |
| 20 | 3916 | `seed11/hybrid/refine/refine/p0slack20` | `ex203_slack20.aig` |
| 25 | 2940 | `seed11/hybrid/refine/refine/p0slack25` | `ex203_slack25.aig` |
| 26 | 2820 | `seed11/hybrid/refine/refine/p1slack26` | `ex203_slack26.aig` |
| 27 | 1598 | `seed11/hybrid/refine/refine/p0slack27` | `ex203_slack27.aig` |
| 28 | 1452 | `seed11/hybrid/refine/refine/p0slack28` | `ex203_slack28.aig` |
| 30 | 1337 | `seed11/hybrid/refine/refine/p0slack30` | `ex203_slack30.aig` |
| 31 | 1313 | `seed11/hybrid/finalcare/finalcare/d31i11n0` | `ex203d31i11n0.aig` |
| 32 | 1309 | `seed11/hybrid/refine/refine/p0slack31` | `ex203_slack31.aig` |
| 40 | 1068 | `seed11/hybrid/refine/refine/p1c13` | `ex203_care13.aig` |
| 41 | 1060 | `seed11/hybrid/refine/refine/p1slack41` | `ex203_slack41.aig` |
| 46 | 1022 | `seed11/hybrid/refine/refine/p1c15` | `ex203_care15.aig` |
| 47 | 1010 | `seed11/hybrid/refine/refine/p1c16` | `ex203_care16.aig` |
| 48 | 1003 | `seed11/hybrid/refine/refine/p1slack48` | `ex203_slack48.aig` |
| 52 | 996 | `seed11/hybrid/refine/refine/p1c18` | `ex203_care18.aig` |
| 53 | 991 | `seed11/hybrid/refine/refine/p1c19` | `ex203_care19.aig` |
| 55 | 985 | `seed11/hybrid/refine/refine/p1c20` | `ex203_care20.aig` |
| 59 | 983 | `seed11/hybrid/refine/refine/p1c21` | `ex203_care21.aig` |
| 63 | 976 | `seed11/hybrid/refine/refine/p1c22` | `ex203_care22.aig` |
| 64 | 970 | `seed11/hybrid/refine/refine/p1slack64` | `ex203_slack64.aig` |
| 69 | 969 | `seed11/hybrid/refine/refine/p0c25` | `ex203_care25.aig` |
| 73 | 967 | `seed11/hybrid/refine/refine/p0slack73` | `ex203_slack73.aig` |
| 74 | 960 | `seed11/hybrid/refine/refine/p1c26` | `ex203_care26.aig` |

### ex204

score 93.76 · VBS depths 29 · covered 29 · front steps 18 · min depth 13 (1315 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1315 | `seed11/hybrid/finalcare/finalcare/d13i0n0` | `ex204d13i0n0.aig` |
| 14 | 1308 | `seed11/hybrid/finalcare/finalcare/d14i1n0` | `ex204d14i1n0.aig` |
| 15 | 1164 | `seed11/hybrid/refine/refine/p0slack15` | `ex204_slack15.aig` |
| 16 | 1119 | `seed11/hybrid/finalcare/finalcare/d16i3n0` | `ex204d16i3n0.aig` |
| 18 | 1035 | `seed11/hybrid/refine/refine/p1c4` | `ex204_care4.aig` |
| 19 | 755 | `seed11/hybrid/refine/refine/p0c5` | `ex204_care5.aig` |
| 20 | 753 | `seed11/hybrid/refine/refine/p0slack20` | `ex204_slack20.aig` |
| 25 | 662 | `seed11/hybrid/finalcare/finalcare/d25i8n1` | `ex204d25i8n1.aig` |
| 28 | 604 | `seed11/hybrid/refine/refine/p1c8` | `ex204_care8.aig` |
| 31 | 585 | `seed11/hybrid/refine/refine/p1c9` | `ex204_care9.aig` |
| 32 | 584 | `seed11/hybrid/refine/refine/p1slack32` | `ex204_slack32.aig` |
| 34 | 582 | `seed11/hybrid/refine/refine/p1slack33` | `ex204_slack33.aig` |
| 37 | 581 | `seed11/hybrid/refine/refine/p0slack37` | `ex204_slack37.aig` |
| 38 | 580 | `seed11/hybrid/refine/refine/p0slack38` | `ex204_slack38.aig` |
| 40 | 571 | `seed11/hybrid/finalcare/finalcare/d41i14n1` | `ex204d41i14n1.aig` |
| 45 | 561 | `seed11/hybrid/refine/refine/p1c15` | `ex204_care15.aig` |
| 47 | 556 | `seed11/hybrid/refine/refine/p1c16` | `ex204_care16.aig` |
| 57 | 551 | `seed11/hybrid/refine/refine/p0c16` | `ex204_care16.aig` |

### ex205

score 105.20 · VBS depths 46 · covered 46 · front steps 19 · min depth 15 (5207 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5207 | `seed11/hybrid/fuse/fuse/slack15` | `ex205_slack15.aig` |
| 16 | 4775 | `seed11/hybrid/fuse/fuse/tight16` | `ex205_tight16.aig` |
| 17 | 4617 | `seed11/hybrid/fuse/fuse/tight17` | `ex205_tight17.aig` |
| 18 | 4533 | `seed11/hybrid/fuse/fuse/slack18` | `ex205_slack18.aig` |
| 21 | 4504 | `seed11/hybrid/fuse/fuse/tight21` | `ex205_tight21.aig` |
| 22 | 4476 | `seed11/hybrid/fuse/fuse/slack22` | `ex205_slack22.aig` |
| 26 | 2799 | `seed11/hybrid/refine/refine/p0slack26` | `ex205_slack26.aig` |
| 28 | 1443 | `seed11/hybrid/refine/refine/p0slack28` | `ex205_slack28.aig` |
| 29 | 1365 | `seed11/hybrid/refine/refine/p0slack29` | `ex205_slack29.aig` |
| 30 | 1339 | `seed11/hybrid/refine/refine/p0slack30` | `ex205_slack30.aig` |
| 35 | 1260 | `seed11/hybrid/refine/refine/p0slack35` | `ex205_slack35.aig` |
| 36 | 1259 | `seed11/hybrid/refine/refine/p0slack36` | `ex205_slack36.aig` |
| 39 | 988 | `seed11/hybrid/refine/refine/p1c12` | `ex205_care12.aig` |
| 41 | 971 | `seed11/hybrid/refine/refine/p1c13` | `ex205_care13.aig` |
| 47 | 954 | `seed11/hybrid/refine/refine/p1c14` | `ex205_care14.aig` |
| 48 | 927 | `seed11/hybrid/refine/refine/p1c15` | `ex205_care15.aig` |
| 49 | 919 | `seed11/hybrid/refine/refine/p1c16` | `ex205_care16.aig` |
| 59 | 908 | `seed11/hybrid/refine/refine/p1c17` | `ex205_care17.aig` |
| 60 | 904 | `seed11/hybrid/refine/refine/p1c18` | `ex205_care18.aig` |

### ex206

score 203.59 · VBS depths 37 · covered 37 · front steps 27 · min depth 16 (34076 AND)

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
| 67 | 5740 | `seed11/hybrid/fuse/fuse/tight67` | `ex206_tight67.aig` |
| 70 | 5290 | `seed11/hybrid/fuse/fuse/tight70` | `ex206_tight70.aig` |
| 73 | 4579 | `seed11/hybrid/exchange/exchange/slack73` | `ex206_slack73.aig` |
| 77 | 4558 | `seed11/hybrid/fuse/fuse/tight77` | `ex206_tight77.aig` |
| 91 | 4177 | `seed11/hybrid/refine/refine/p1slack91` | `ex206_slack91.aig` |
| 92 | 4151 | `seed11/hybrid/refine/refine/p0slack92` | `ex206_slack92.aig` |
| 99 | 4143 | `seed11/hybrid/refine/refine/p0slack99` | `ex206_slack99.aig` |
| 101 | 3887 | `seed11/hybrid/refine/refine/p1slack101` | `ex206_slack101.aig` |
| 102 | 3866 | `seed11/hybrid/refine/refine/p1slack102` | `ex206_slack102.aig` |
| 104 | 3850 | `seed11/hybrid/refine/refine/p1slack104` | `ex206_slack104.aig` |
| 107 | 3829 | `seed11/hybrid/refine/refine/p0slack107` | `ex206_slack107.aig` |
| 111 | 3825 | `seed11/hybrid/refine/refine/p1slack111` | `ex206_slack111.aig` |
| 114 | 3814 | `seed11/hybrid/fuse/fuse/slack114` | `ex206_slack114.aig` |
| 118 | 3807 | `seed11/hybrid/refine/refine/p0slack118` | `ex206_slack118.aig` |

### ex207

score 162.96 · VBS depths 49 · covered 49 · front steps 28 · min depth 16 (38361 AND)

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
| 66 | 5282 | `seed11/hybrid/fuse/fuse/slack66` | `ex207_slack66.aig` |
| 68 | 5278 | `seed11/hybrid/fuse/fuse/tight68` | `ex207_tight68.aig` |
| 72 | 5273 | `seed11/hybrid/fuse/fuse/fast74` | `ex207_fast74.aig` |
| 73 | 5243 | `seed11/hybrid/fuse/fuse/tight74` | `ex207_tight74.aig` |
| 74 | 5217 | `seed11/hybrid/fuse/fuse/slack74` | `ex207_slack74.aig` |
| 80 | 5159 | `seed11/hybrid/fuse/fuse/tight80` | `ex207_tight80.aig` |
| 86 | 5032 | `seed11/hybrid/fuse/fuse/fast88` | `ex207_fast88.aig` |
| 87 | 5019 | `seed11/hybrid/fuse/fuse/fast89` | `ex207_fast89.aig` |
| 88 | 4948 | `seed11/hybrid/fuse/fuse/slack88` | `ex207_slack88.aig` |
| 89 | 4928 | `seed11/hybrid/fuse/fuse/slack89` | `ex207_slack89.aig` |
| 94 | 4668 | `seed11/hybrid/fuse/fuse/fast95` | `ex207_fast95.aig` |
| 95 | 4656 | `seed11/hybrid/fuse/fuse/tight95` | `ex207_tight95.aig` |
| 110 | 4613 | `seed11/hybrid/fuse/fuse/fast115` | `ex207_fast115.aig` |
| 112 | 4581 | `seed11/hybrid/fuse/fuse/fast117` | `ex207_fast117.aig` |
| 117 | 4558 | `seed11/hybrid/fuse/fuse/slack117` | `ex207_slack117.aig` |

### ex208

score 90.12 · VBS depths 8 · covered 8 · front steps 16 · min depth 12 (2075 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2075 | `seed11/hybrid/refine/refine/p0slack12` | `ex208_slack12.aig` |
| 13 | 2036 | `seed11/hybrid/refine/refine/p0slack13` | `ex208_slack13.aig` |
| 26 | 1892 | `seed11/hybrid/fuse/fuse/tight26` | `ex208_tight26.aig` |
| 31 | 1710 | `seed11/hybrid/refine/refine/p0slack31` | `ex208_slack31.aig` |
| 34 | 1560 | `seed11/hybrid/refine/refine/p0slack34` | `ex208_slack34.aig` |
| 39 | 1519 | `seed11/hybrid/refine/refine/p1fast40` | `ex208_fast40.aig` |
| 40 | 1515 | `seed11/hybrid/refine/refine/p0fast48` | `ex208_fast48.aig` |
| 43 | 1499 | `seed11/hybrid/refine/refine/p1fast47` | `ex208_fast47.aig` |
| 45 | 1495 | `seed11/hybrid/refine/refine/p0slack45` | `ex208_slack45.aig` |
| 47 | 1488 | `seed11/hybrid/refine/refine/p1slack47` | `ex208_slack47.aig` |
| 49 | 1482 | `seed11/hybrid/refine/refine/p1slack49` | `ex208_slack49.aig` |
| 51 | 1476 | `seed11/hybrid/refine/refine/p0slack51` | `ex208_slack51.aig` |
| 52 | 1473 | `seed11/hybrid/refine/refine/p0slack52` | `ex208_slack52.aig` |
| 57 | 1471 | `seed11/hybrid/refine/refine/p0slack57` | `ex208_slack57.aig` |
| 60 | 1469 | `seed11/hybrid/refine/refine/p0slack60` | `ex208_slack60.aig` |
| 61 | 1465 | `seed11/hybrid/refine/refine/p1slack61` | `ex208_slack61.aig` |

### ex209

score 90.57 · VBS depths 23 · covered 23 · front steps 10 · min depth 11 (632 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 632 | `seed11/hybrid/fuse/fuse/slack11` | `ex209_slack11.aig` |
| 12 | 618 | `seed11/hybrid/finalcare/finalcare/d12i1n0` | `ex209d12i1n0.aig` |
| 13 | 616 | `seed11/hybrid/finalcare/finalcare/d13i2n0` | `ex209d13i2n0.aig` |
| 16 | 506 | `seed11/hybrid/refine/refine/p0c3` | `ex209_care3.aig` |
| 17 | 499 | `seed11/hybrid/refine/refine/p0c4` | `ex209_care4.aig` |
| 18 | 465 | `seed11/hybrid/paircare/paircare/d18i5n0` | `ex209d18i5n0.aig` |
| 19 | 461 | `seed11/hybrid/paircare/paircare/d19i6n0` | `ex209d19i6n0.aig` |
| 21 | 444 | `seed11/hybrid/refine/refine/p1slack21` | `ex209_slack21.aig` |
| 22 | 440 | `seed11/hybrid/refine/refine/p0slack22` | `ex209_slack22.aig` |
| 29 | 437 | `seed11/hybrid/finalcare/finalcare/d29i9n1` | `ex209d29i9n1.aig` |

### ex210

score 84.33 · VBS depths 6 · covered 6 · front steps 10 · min depth 13 (2348 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2348 | `seed11/hybrid/fuse/fuse/slack13` | `ex210_slack13.aig` |
| 14 | 2340 | `seed11/hybrid/refine/refine/p0slack14` | `ex210_slack14.aig` |
| 15 | 2329 | `seed11/hybrid/fuse/fuse/slack15` | `ex210_slack15.aig` |
| 23 | 2263 | `seed11/hybrid/fuse/fuse/slack23` | `ex210_slack23.aig` |
| 36 | 2243 | `seed11/hybrid/refine/refine/p1slack36` | `ex210_slack36.aig` |
| 37 | 2236 | `seed11/hybrid/refine/refine/p1slack37` | `ex210_slack37.aig` |
| 38 | 2234 | `seed11/hybrid/refine/refine/p1slack38` | `ex210_slack38.aig` |
| 41 | 2203 | `seed11/hybrid/refine/refine/p1slack41` | `ex210_slack41.aig` |
| 42 | 2195 | `seed11/hybrid/fuse/fuse/slack42` | `ex210_slack42.aig` |
| 43 | 2193 | `seed11/hybrid/fuse/fuse/slack43` | `ex210_slack43.aig` |

### ex211

score 86.92 · VBS depths 12 · covered 12 · front steps 11 · min depth 8 (280 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 280 | `seed11/hybrid/paircare/paircare/d8i0n2` | `ex211d8i0n2.aig` |
| 9 | 240 | `seed11/hybrid/fuse/fuse/tight9` | `ex211_tight9.aig` |
| 10 | 235 | `seed11/hybrid/fuse/fuse/tight10` | `ex211_tight10.aig` |
| 12 | 210 | `seed11/hybrid/fuse/fuse/slack12` | `ex211_slack12.aig` |
| 13 | 204 | `seed11/hybrid/care/care/d13i5n0` | `ex211_d13i5n0.aig` |
| 14 | 200 | `seed11/hybrid/fuse/fuse/slack14` | `ex211_slack14.aig` |
| 15 | 194 | `seed11/hybrid/fuse/fuse/slack15` | `ex211_slack15.aig` |
| 16 | 192 | `seed11/hybrid/care/care/d16i8n2` | `ex211_d16i8n2.aig` |
| 18 | 190 | `seed11/hybrid/fuse/fuse/slack18` | `ex211_slack18.aig` |
| 19 | 188 | `seed11/hybrid/care/care/d19i10n2` | `ex211_d19i10n2.aig` |
| 21 | 184 | `seed11/hybrid/finalcare/finalcare/d21i10n1` | `ex211d21i10n1.aig` |

### ex212

score 85.44 · VBS depths 16 · covered 16 · front steps 12 · min depth 8 (324 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 324 | `seed11/hybrid/finalcare/finalcare/d8i0n1` | `ex212d8i0n1.aig` |
| 9 | 249 | `seed11/gpu/FracBias/FracBias/k0+abcG/dmin_polish` | `dmin_polish.aig` |
| 11 | 246 | `seed11/gpu/FracBias/FracBias/k0+abcN7/d11_polish` | `d11_polish.aig` |
| 12 | 199 | `seed11/hybrid/paircare/paircare/d12i2n3` | `ex212d12i2n3.aig` |
| 13 | 198 | `seed11/hybrid/paircare/paircare/d13i3n2` | `ex212d13i3n2.aig` |
| 15 | 190 | `seed11/hybrid/refine/refine/p0slack15` | `ex212_slack15.aig` |
| 17 | 187 | `seed11/hybrid/refine/refine/p0fast22` | `ex212_fast22.aig` |
| 19 | 185 | `seed11/hybrid/finalcare/finalcare/d19i7n2` | `ex212d19i7n2.aig` |
| 20 | 183 | `seed11/hybrid/refine/refine/p0slack20` | `ex212_slack20.aig` |
| 22 | 180 | `seed11/hybrid/finalcare/finalcare/d22i9n3` | `ex212d22i9n3.aig` |
| 25 | 179 | `seed11/hybrid/fuse/fuse/tight25` | `ex212_tight25.aig` |
| 26 | 178 | `seed11/hybrid/care/care/d27i13n2` | `ex212_d27i13n2.aig` |

### ex213

score 80.50 · VBS depths 14 · covered 14 · front steps 9 · min depth 9 (347 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 347 | `seed11/hybrid/fuse/fuse/tight9` | `ex213_tight9.aig` |
| 10 | 300 | `seed11/hybrid/finalcare/finalcare/d10i1n1` | `ex213d10i1n1.aig` |
| 11 | 295 | `seed11/hybrid/paircare/paircare/d11i2n2` | `ex213d11i2n2.aig` |
| 12 | 207 | `seed11/hybrid/refine/refine/p0c3` | `ex213_care3.aig` |
| 13 | 202 | `seed11/hybrid/fuse/fuse/tight13` | `ex213_tight13.aig` |
| 14 | 196 | `seed11/hybrid/paircare/paircare/d14i5n1` | `ex213d14i5n1.aig` |
| 15 | 193 | `seed11/hybrid/fuse/fuse/slack15` | `ex213_slack15.aig` |
| 21 | 192 | `seed11/hybrid/fuse/fuse/tight21` | `ex213_tight21.aig` |
| 23 | 188 | `seed11/hybrid/cone-beam/cone-beam/w10-l23` | `ex213_beam10_l23.aig` |

### ex214

score 81.07 · VBS depths 15 · covered 15 · front steps 7 · min depth 8 (323 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 323 | `seed11/hybrid/paircare/paircare/d8i0n3` | `ex214d8i0n3.aig` |
| 9 | 275 | `seed11/hybrid/refine/refine/p0slack9` | `ex214_slack9.aig` |
| 10 | 268 | `seed11/hybrid/finalcare/finalcare/d10i2n0` | `ex214d10i2n0.aig` |
| 15 | 241 | `seed11/hybrid/finalcare/finalcare/d15i4n0` | `ex214d15i4n0.aig` |
| 18 | 235 | `seed11/hybrid/finalcare/finalcare/d18i5n1` | `ex214d18i5n1.aig` |
| 20 | 231 | `seed10/hybrid/splice/splice/fast23` | `ex214_fast23.aig` |
| 23 | 229 | `seed10/hybrid/splice/splice/tight23` | `ex214_tight23.aig` |

### ex215

score 91.59 · VBS depths 22 · covered 22 · front steps 12 · min depth 9 (412 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 412 | `seed11/hybrid/refine/refine/p0c0` | `ex215_care0.aig` |
| 10 | 343 | `seed11/hybrid/refine/refine/p0c1` | `ex215_care1.aig` |
| 11 | 337 | `seed11/hybrid/refine/refine/p1slack11` | `ex215_slack11.aig` |
| 12 | 269 | `seed11/hybrid/fuse/fuse/tight12` | `ex215_tight12.aig` |
| 13 | 252 | `seed11/hybrid/finalcare/finalcare/d13i4n2` | `ex215d13i4n2.aig` |
| 14 | 241 | `seed11/hybrid/fuse/fuse/tight14` | `ex215_tight14.aig` |
| 15 | 235 | `seed11/hybrid/paircare/paircare/d15i6n0` | `ex215d15i6n0.aig` |
| 16 | 231 | `seed11/hybrid/care/care/d17i8n0` | `ex215_d17i8n0.aig` |
| 18 | 226 | `seed11/hybrid/care/care/d18i9n1` | `ex215_d18i9n1.aig` |
| 20 | 225 | `seed11/hybrid/care/care/d20i10n2` | `ex215_d20i10n2.aig` |
| 21 | 222 | `seed11/hybrid/refine/refine/p0c10` | `ex215_care10.aig` |
| 24 | 219 | `seed11/hybrid/refine/refine/p0c11` | `ex215_care11.aig` |

### ex216

score 80.92 · VBS depths 12 · covered 12 · front steps 5 · min depth 8 (462 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 462 | `seed11/hybrid/finalcare/finalcare/d8i0n1` | `ex216d8i0n1.aig` |
| 9 | 358 | `seed11/hybrid/finalcare/finalcare/d9i1n0` | `ex216d9i1n0.aig` |
| 10 | 345 | `seed11/hybrid/refine/refine/p0slack10` | `ex216_slack10.aig` |
| 15 | 305 | `seed11/hybrid/fuse/fuse/tight15` | `ex216_tight15.aig` |
| 21 | 298 | `seed11/hybrid/fuse/fuse/tight21` | `ex216_tight21.aig` |

### ex217

score 91.68 · VBS depths 22 · covered 22 · front steps 13 · min depth 11 (440 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 440 | `seed11/hybrid/finalcare/finalcare/d11i0n1` | `ex217d11i0n1.aig` |
| 12 | 412 | `seed11/hybrid/refine/refine/p1fast16` | `ex217_fast16.aig` |
| 13 | 409 | `seed11/hybrid/fuse/fuse/fast17` | `ex217_fast17.aig` |
| 15 | 406 | `seed11/hybrid/fuse/fuse/tight15` | `ex217_tight15.aig` |
| 16 | 400 | `seed11/hybrid/refine/refine/p1slack16` | `ex217_slack16.aig` |
| 19 | 397 | `seed11/hybrid/finalcare/finalcare/d19i5n3` | `ex217d19i5n3.aig` |
| 20 | 315 | `seed11/hybrid/finalcare/finalcare/d20i6n0` | `ex217d20i6n0.aig` |
| 21 | 307 | `seed11/hybrid/refine/refine/p1slack21` | `ex217_slack21.aig` |
| 23 | 295 | `seed11/hybrid/refine/refine/p0slack23` | `ex217_slack23.aig` |
| 24 | 289 | `seed11/hybrid/fuse/fuse/slack24` | `ex217_slack24.aig` |
| 30 | 286 | `seed11/hybrid/fuse/fuse/slack30` | `ex217_slack30.aig` |
| 34 | 283 | `seed11/hybrid/fuse/fuse/slack34` | `ex217_slack34.aig` |
| 35 | 280 | `seed11/hybrid/fuse/fuse/tight36` | `ex217_tight36.aig` |

### ex218

score 80.33 · VBS depths 18 · covered 18 · front steps 10 · min depth 8 (526 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 526 | `seed11/hybrid/finalcare/finalcare/d8i0n0` | `ex218d8i0n0.aig` |
| 9 | 407 | `seed11/hybrid/refine/refine/p1slack9` | `ex218_slack9.aig` |
| 10 | 371 | `seed11/hybrid/finalcare/finalcare/d10i2n0` | `ex218d10i2n0.aig` |
| 11 | 365 | `seed11/hybrid/refine/refine/p0slack11` | `ex218_slack11.aig` |
| 12 | 357 | `seed11/hybrid/fuse/fuse/slack12` | `ex218_slack12.aig` |
| 13 | 330 | `seed11/hybrid/refine/refine/p0slack13` | `ex218_slack13.aig` |
| 14 | 327 | `seed11/hybrid/paircare/paircare/d14i5n3` | `ex218d14i5n3.aig` |
| 15 | 321 | `seed11/hybrid/care/care/d15i6n2` | `ex218_d15i6n2.aig` |
| 16 | 316 | `seed11/hybrid/care/care/d16i7n3` | `ex218_d16i7n3.aig` |
| 18 | 312 | `seed11/hybrid/fuse/fuse/tight19` | `ex218_tight19.aig` |

### ex219

score 81.82 · VBS depths 22 · covered 22 · front steps 15 · min depth 11 (467 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 467 | `seed11/hybrid/refine/refine/p0slack11` | `ex219_slack11.aig` |
| 12 | 448 | `seed11/hybrid/refine/refine/p1slack12` | `ex219_slack12.aig` |
| 13 | 442 | `seed11/hybrid/finalcare/finalcare/d13i2n1` | `ex219d13i2n1.aig` |
| 14 | 439 | `seed11/hybrid/fuse/fuse/slack14` | `ex219_slack14.aig` |
| 18 | 434 | `seed11/hybrid/refine/refine/p0slack18` | `ex219_slack18.aig` |
| 19 | 431 | `seed11/hybrid/refine/refine/p1c5` | `ex219_care5.aig` |
| 20 | 423 | `seed11/hybrid/fuse/fuse/slack20` | `ex219_slack20.aig` |
| 21 | 418 | `seed11/hybrid/finalcare/finalcare/d21i7n0` | `ex219d21i7n0.aig` |
| 22 | 411 | `seed11/hybrid/finalcare/finalcare/d22i8n1` | `ex219d22i8n1.aig` |
| 24 | 408 | `seed11/hybrid/refine/refine/p0c9` | `ex219_care9.aig` |
| 36 | 403 | `seed11/hybrid/refine/refine/p1fast37` | `ex219_fast37.aig` |
| 37 | 393 | `seed11/hybrid/refine/refine/p1slack37` | `ex219_slack37.aig` |
| 39 | 392 | `seed11/hybrid/refine/refine/p1fast42` | `ex219_fast42.aig` |
| 42 | 383 | `seed11/hybrid/refine/refine/p0slack42` | `ex219_slack42.aig` |
| 45 | 382 | `seed11/hybrid/refine/refine/p0slack45` | `ex219_slack45.aig` |

### ex220

score 104.17 · VBS depths 40 · covered 40 · front steps 24 · min depth 16 (13448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13448 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex220_beam20_l16.aig` |
| 18 | 12019 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 11772 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11604 | `seed7/hybrid/wide/remap/L20` | `ex220_l20.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 42 | 6594 | `seed11/hybrid/fuse/fuse/tight42` | `ex220_tight42.aig` |
| 46 | 4969 | `seed11/hybrid/fuse/fuse/slack46` | `ex220_slack46.aig` |
| 47 | 4947 | `seed11/hybrid/fuse/fuse/tight47` | `ex220_tight47.aig` |
| 48 | 4900 | `seed11/hybrid/fuse/fuse/tight48` | `ex220_tight48.aig` |
| 56 | 3033 | `seed11/hybrid/refine/refine/p0slack56` | `ex220_slack56.aig` |
| 61 | 2940 | `seed11/hybrid/refine/refine/p1slack61` | `ex220_slack61.aig` |
| 62 | 2531 | `seed11/hybrid/fuse/fuse/slack62` | `ex220_slack62.aig` |
| 69 | 2430 | `seed11/hybrid/refine/refine/p1slack69` | `ex220_slack69.aig` |
| 71 | 2417 | `seed11/hybrid/refine/refine/p0slack71` | `ex220_slack71.aig` |
| 72 | 2386 | `seed11/hybrid/fuse/fuse/slack72` | `ex220_slack72.aig` |
| 83 | 2372 | `seed11/hybrid/refine/refine/p1fast87` | `ex220_fast87.aig` |
| 84 | 2359 | `seed11/hybrid/refine/refine/p1slack84` | `ex220_slack84.aig` |
| 87 | 2336 | `seed11/hybrid/refine/refine/p1slack87` | `ex220_slack87.aig` |
| 97 | 2325 | `seed11/hybrid/fuse/fuse/slack94` | `ex220_slack94.aig` |
| 102 | 2314 | `seed11/hybrid/refine/refine/p1slack102` | `ex220_slack102.aig` |
| 104 | 2306 | `seed11/hybrid/refine/refine/p0slack104` | `ex220_slack104.aig` |
| 113 | 2277 | `seed11/hybrid/fuse/fuse/slack114` | `ex220_slack114.aig` |

### ex221

score 100.98 · VBS depths 54 · covered 54 · front steps 17 · min depth 15 (9599 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9599 | `seed11/hybrid/remap/remap/L15` | `ex221_l15.aig` |
| 16 | 8542 | `seed8/gpu/cone-beam/cone-beam/w20-l16/dmin_polish` | `dmin_polish.aig` |
| 17 | 7231 | `seed11/hybrid/fuse/fuse/tight17` | `ex221_tight17.aig` |
| 18 | 7001 | `seed11/hybrid/fuse/fuse/tight18` | `ex221_tight18.aig` |
| 19 | 6981 | `seed11/hybrid/fuse/fuse/tight19` | `ex221_tight19.aig` |
| 20 | 6890 | `seed11/hybrid/fuse/fuse/tight20` | `ex221_tight20.aig` |
| 21 | 6886 | `seed11/hybrid/fuse/fuse/tight21` | `ex221_tight21.aig` |
| 25 | 6005 | `seed11/hybrid/fuse/fuse/tight25` | `ex221_tight25.aig` |
| 27 | 4265 | `seed11/hybrid/refine/refine/p1fast27` | `ex221_fast27.aig` |
| 28 | 3697 | `seed11/hybrid/refine/refine/p1slack28` | `ex221_slack28.aig` |
| 30 | 3675 | `seed11/hybrid/refine/refine/p0slack30` | `ex221_slack30.aig` |
| 32 | 2578 | `seed11/hybrid/fuse/fuse/tight32` | `ex221_tight32.aig` |
| 35 | 2534 | `seed11/hybrid/fuse/fuse/slack35` | `ex221_slack35.aig` |
| 41 | 1829 | `seed11/hybrid/refine/refine/p1slack41` | `ex221_slack41.aig` |
| 42 | 1824 | `seed11/hybrid/refine/refine/p0slack42` | `ex221_slack42.aig` |
| 44 | 1711 | `seed11/hybrid/refine/refine/p0slack44` | `ex221_slack44.aig` |
| 51 | 1653 | `seed11/hybrid/refine/refine/p0slack51` | `ex221_slack51.aig` |

### ex222

score 113.21 · VBS depths 43 · covered 43 · front steps 34 · min depth 16 (13299 AND)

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
| 41 | 7046 | `seed11/hybrid/fuse/fuse/tight41` | `ex222_tight41.aig` |
| 47 | 5320 | `seed11/hybrid/fuse/fuse/tight47` | `ex222_tight47.aig` |
| 50 | 5177 | `seed11/hybrid/exchange/exchange/slack50` | `ex222_slack50.aig` |
| 58 | 3360 | `seed11/hybrid/refine/refine/p1slack58` | `ex222_slack58.aig` |
| 59 | 3310 | `seed11/hybrid/refine/refine/p1slack59` | `ex222_slack59.aig` |
| 65 | 3118 | `seed11/hybrid/refine/refine/p1slack65` | `ex222_slack65.aig` |
| 66 | 3082 | `seed11/hybrid/refine/refine/p1fast68` | `ex222_fast68.aig` |
| 67 | 3076 | `seed11/hybrid/refine/refine/p1slack67` | `ex222_slack67.aig` |
| 68 | 3062 | `seed11/hybrid/refine/refine/p1slack68` | `ex222_slack68.aig` |
| 70 | 3032 | `seed11/hybrid/fuse/fuse/slack70` | `ex222_slack70.aig` |
| 71 | 2542 | `seed11/hybrid/fuse/fuse/tight71` | `ex222_tight71.aig` |
| 75 | 2503 | `seed11/hybrid/refine/refine/p0slack75` | `ex222_slack75.aig` |
| 80 | 2484 | `seed11/hybrid/fuse/fuse/slack80` | `ex222_slack80.aig` |
| 92 | 2480 | `seed11/hybrid/refine/refine/p1fast93` | `ex222_fast93.aig` |
| 93 | 2473 | `seed11/hybrid/refine/refine/p1slack93` | `ex222_slack93.aig` |
| 99 | 2458 | `seed11/hybrid/fuse/fuse/slack99` | `ex222_slack99.aig` |
| 107 | 2412 | `seed11/hybrid/refine/refine/p1slack107` | `ex222_slack107.aig` |
| 108 | 2411 | `seed11/hybrid/refine/refine/p1fast109` | `ex222_fast109.aig` |
| 109 | 2403 | `seed11/hybrid/refine/refine/p1slack109` | `ex222_slack109.aig` |
| 114 | 2384 | `seed11/hybrid/fuse/fuse/tight114` | `ex222_tight114.aig` |

### ex223

score 173.84 · VBS depths 37 · covered 37 · front steps 31 · min depth 16 (15597 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15597 | `seed10/hybrid/remap/remap/L16` | `ex223_l16.aig` |
| 17 | 12599 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 11086 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10697 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 2876 | `seed11/hybrid/fuse/fuse/slack27` | `ex223_slack27.aig` |
| 28 | 2742 | `seed11/hybrid/refine/refine/p1slack28` | `ex223_slack28.aig` |
| 33 | 2597 | `seed11/hybrid/fuse/fuse/tight33` | `ex223_tight33.aig` |
| 34 | 2562 | `seed11/hybrid/refine/refine/p0slack34` | `ex223_slack34.aig` |
| 35 | 2533 | `seed11/hybrid/remap/remap/L35` | `ex223_l35.aig` |
| 36 | 2324 | `seed11/hybrid/refine/refine/p1slack36` | `ex223_slack36.aig` |
| 37 | 2188 | `seed11/hybrid/refine/refine/p0slack37` | `ex223_slack37.aig` |
| 40 | 2131 | `seed11/hybrid/refine/refine/p1slack40` | `ex223_slack40.aig` |
| 41 | 2091 | `seed11/hybrid/refine/refine/p1slack41` | `ex223_slack41.aig` |
| 42 | 2018 | `seed11/hybrid/refine/refine/p1slack42` | `ex223_slack42.aig` |
| 43 | 2007 | `seed11/hybrid/refine/refine/p1slack43` | `ex223_slack43.aig` |
| 45 | 1765 | `seed11/hybrid/refine/refine/p1slack45` | `ex223_slack45.aig` |
| 49 | 1754 | `seed11/hybrid/refine/refine/p1slack49` | `ex223_slack49.aig` |
| 50 | 1741 | `seed11/hybrid/refine/refine/p1slack50` | `ex223_slack50.aig` |
| 52 | 1701 | `seed11/hybrid/refine/refine/p0slack52` | `ex223_slack52.aig` |
| 53 | 1677 | `seed11/hybrid/refine/refine/p1fast54` | `ex223_fast54.aig` |
| 54 | 1664 | `seed11/hybrid/refine/refine/p0slack54` | `ex223_slack54.aig` |
| 59 | 1659 | `seed11/hybrid/refine/refine/p1slack59` | `ex223_slack59.aig` |
| 61 | 1654 | `seed11/hybrid/refine/refine/p0slack61` | `ex223_slack61.aig` |
| 71 | 1644 | `seed11/hybrid/refine/refine/p1slack71` | `ex223_slack71.aig` |
| 73 | 1637 | `seed11/hybrid/refine/refine/p1slack73` | `ex223_slack73.aig` |
| 78 | 1615 | `seed11/hybrid/refine/refine/p1fast79` | `ex223_fast79.aig` |
| 79 | 1613 | `seed11/hybrid/refine/refine/p1slack79` | `ex223_slack79.aig` |
| 87 | 1608 | `seed11/hybrid/refine/refine/p0slack87` | `ex223_slack87.aig` |

### ex224

score 110.17 · VBS depths 29 · covered 29 · front steps 10 · min depth 15 (8408 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8408 | `seed11/hybrid/exchange/exchange/slack15` | `ex224_slack15.aig` |
| 16 | 5471 | `seed11/hybrid/fuse/fuse/tight16` | `ex224_tight16.aig` |
| 17 | 5421 | `seed11/hybrid/fuse/fuse/slack17` | `ex224_slack17.aig` |
| 19 | 3857 | `seed11/hybrid/refine/refine/p0slack19` | `ex224_slack19.aig` |
| 20 | 3849 | `seed11/hybrid/refine/refine/p1slack20` | `ex224_slack20.aig` |
| 22 | 3173 | `seed11/hybrid/fuse/fuse/slack22` | `ex224_slack22.aig` |
| 24 | 2204 | `seed11/hybrid/fuse/fuse/slack24` | `ex224_slack24.aig` |
| 27 | 2194 | `seed11/hybrid/refine/refine/p0slack27` | `ex224_slack27.aig` |
| 29 | 2192 | `seed11/hybrid/refine/refine/p0slack29` | `ex224_slack29.aig` |
| 31 | 2188 | `seed11/hybrid/fuse/fuse/slack32` | `ex224_slack32.aig` |

### ex225

score 138.97 · VBS depths 37 · covered 37 · front steps 24 · min depth 16 (15709 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15709 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex225_beam20_l16.aig` |
| 17 | 13548 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 13546 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d18_polish` | `d18_polish.aig` |
| 22 | 13527 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d33_polish` | `d33_polish.aig` |
| 28 | 4447 | `seed11/hybrid/fuse/fuse/tight28` | `ex225_tight28.aig` |
| 29 | 2664 | `seed11/hybrid/refine/refine/p0slack29` | `ex225_slack29.aig` |
| 32 | 2577 | `seed11/hybrid/refine/refine/p0slack32` | `ex225_slack32.aig` |
| 33 | 2549 | `seed11/hybrid/refine/refine/p0slack33` | `ex225_slack33.aig` |
| 34 | 2511 | `seed11/hybrid/fuse/fuse/tight34` | `ex225_tight34.aig` |
| 36 | 2126 | `seed11/hybrid/refine/refine/p0slack36` | `ex225_slack36.aig` |
| 40 | 1991 | `seed11/hybrid/refine/refine/p1slack40` | `ex225_slack40.aig` |
| 42 | 1890 | `seed11/hybrid/refine/refine/p0slack42` | `ex225_slack42.aig` |
| 43 | 1793 | `seed11/hybrid/refine/refine/p1slack43` | `ex225_slack43.aig` |
| 45 | 1767 | `seed11/hybrid/refine/refine/p1slack45` | `ex225_slack45.aig` |
| 47 | 1726 | `seed11/hybrid/refine/refine/p1slack47` | `ex225_slack47.aig` |
| 48 | 1665 | `seed11/hybrid/refine/refine/p0slack48` | `ex225_slack48.aig` |
| 49 | 1652 | `seed11/hybrid/refine/refine/p0slack49` | `ex225_slack49.aig` |
| 50 | 1640 | `seed11/hybrid/refine/refine/p1slack50` | `ex225_slack50.aig` |
| 61 | 1629 | `seed11/hybrid/refine/refine/p1slack61` | `ex225_slack61.aig` |
| 63 | 1608 | `seed11/hybrid/refine/refine/p1slack63` | `ex225_slack63.aig` |
| 69 | 1598 | `seed11/hybrid/refine/refine/p0slack69` | `ex225_slack69.aig` |
| 78 | 1569 | `seed11/hybrid/refine/refine/p0slack78` | `ex225_slack78.aig` |
| 84 | 1561 | `seed11/hybrid/refine/refine/p0slack84` | `ex225_slack84.aig` |
| 85 | 1559 | `seed11/hybrid/refine/refine/p1slack85` | `ex225_slack85.aig` |

### ex226

score 146.78 · VBS depths 67 · covered 67 · front steps 18 · min depth 16 (35783 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 35783 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 35606 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 33566 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 33268 | `seed7/hybrid/wide/remap/L20` | `ex226_l20.aig` |
| 21 | 33076 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 25 | 32913 | `seed11/hybrid/remap/remap/L25` | `ex226_l25.aig` |
| 28 | 32865 | `seed11/hybrid/remap/remap/L28` | `ex226_l28.aig` |
| 29 | 32856 | `seed11/hybrid/remap/remap/L29` | `ex226_l29.aig` |
| 48 | 21313 | `seed10/seed/direct/direct/three` | `ex226-direct-three.aig` |
| 56 | 17436 | `seed10/abc/steps/steps/four+abc` | `ex226-steps-four.abc.aig` |
| 59 | 11139 | `seed10/seed/steer/steer/fast` | `ex226-steer-fast.aig` |
| 61 | 10585 | `seed10/seed/steer/steer/flat` | `ex226-steer-flat.aig` |
| 65 | 5568 | `seed11/hybrid/fuse/fuse/tight65` | `ex226_tight65.aig` |
| 83 | 5273 | `seed11/hybrid/fuse/fuse/slack85` | `ex226_slack85.aig` |
| 88 | 5238 | `seed11/hybrid/fuse/fuse/fast97` | `ex226_fast97.aig` |
| 93 | 5209 | `seed11/hybrid/fuse/fuse/slack93` | `ex226_slack93.aig` |
| 94 | 4861 | `seed11/hybrid/fuse/fuse/tight107` | `ex226_tight107.aig` |
| 100 | 4856 | `seed11/hybrid/fuse/fuse/slack107` | `ex226_slack107.aig` |

### ex227

score 157.25 · VBS depths 51 · covered 51 · front steps 22 · min depth 16 (41635 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41635 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 41377 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 39974 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 39626 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 24 | 39233 | `seed11/hybrid/remap/remap/L24` | `ex227_l24.aig` |
| 48 | 29478 | `seed10/seed/direct/direct/three` | `ex227-direct-three.aig` |
| 53 | 27702 | `seed10/seed/steps/steps/four` | `ex227-steps-four.aig` |
| 55 | 22552 | `seed10/abc/steps/steps/four+abc` | `ex227-steps-four.abc.aig` |
| 59 | 13000 | `seed10/seed/steer/steer/fast` | `ex227-steer-fast.aig` |
| 62 | 11885 | `seed10/seed/steer/steer/flat` | `ex227-steer-flat.aig` |
| 66 | 10301 | `seed10/abc/steer/steer/flat+abc` | `ex227-steer-flat.abc.aig` |
| 67 | 6592 | `seed11/hybrid/fuse/fuse/tight67` | `ex227_tight67.aig` |
| 74 | 6575 | `seed11/hybrid/fuse/fuse/fast77` | `ex227_fast77.aig` |
| 77 | 6500 | `seed11/hybrid/fuse/fuse/slack77` | `ex227_slack77.aig` |
| 86 | 6301 | `seed11/hybrid/fuse/fuse/fast90` | `ex227_fast90.aig` |
| 88 | 6294 | `seed11/hybrid/fuse/fuse/tight90` | `ex227_tight90.aig` |
| 89 | 6274 | `seed11/hybrid/fuse/fuse/slack90` | `ex227_slack90.aig` |
| 92 | 6215 | `seed11/hybrid/fuse/fuse/fast114` | `ex227_fast114.aig` |
| 93 | 6212 | `seed11/hybrid/fuse/fuse/slack93` | `ex227_slack93.aig` |
| 108 | 6185 | `seed11/hybrid/fuse/fuse/tight109` | `ex227_tight109.aig` |
| 110 | 6142 | `seed11/hybrid/fuse/fuse/tight114` | `ex227_tight114.aig` |

### ex228

score 95.81 · VBS depths 21 · covered 21 · front steps 15 · min depth 14 (7725 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 7725 | `seed11/hybrid/fuse/fuse/tight14` | `ex228_tight14.aig` |
| 15 | 7112 | `seed11/hybrid/fuse/fuse/tight15` | `ex228_tight15.aig` |
| 16 | 7090 | `seed11/hybrid/fuse/fuse/tight16` | `ex228_tight16.aig` |
| 17 | 7076 | `seed11/hybrid/fuse/fuse/fast18` | `ex228_fast18.aig` |
| 22 | 7016 | `seed11/hybrid/fuse/fuse/tight22` | `ex228_tight22.aig` |
| 23 | 6924 | `seed11/hybrid/fuse/fuse/tight23` | `ex228_tight23.aig` |
| 24 | 6888 | `seed11/hybrid/fuse/fuse/tight24` | `ex228_tight24.aig` |
| 27 | 6844 | `seed11/hybrid/fuse/fuse/tight27` | `ex228_tight27.aig` |
| 30 | 3790 | `seed11/hybrid/refine/refine/p0slack30` | `ex228_slack30.aig` |
| 31 | 3728 | `seed11/hybrid/refine/refine/p0slack31` | `ex228_slack31.aig` |
| 32 | 3657 | `seed11/hybrid/refine/refine/p0slack32` | `ex228_slack32.aig` |
| 33 | 3443 | `seed11/hybrid/refine/refine/p0slack33` | `ex228_slack33.aig` |
| 34 | 3425 | `seed11/hybrid/refine/refine/p0slack34` | `ex228_slack34.aig` |
| 35 | 3423 | `seed11/hybrid/refine/refine/p0slack35` | `ex228_slack35.aig` |
| 37 | 3406 | `seed11/hybrid/refine/refine/p0slack37` | `ex228_slack37.aig` |

### ex229

score 99.13 · VBS depths 23 · covered 23 · front steps 18 · min depth 14 (3980 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3980 | `seed11/hybrid/fuse/fuse/slack14` | `ex229_slack14.aig` |
| 15 | 3935 | `seed11/hybrid/fuse/fuse/tight15` | `ex229_tight15.aig` |
| 21 | 2592 | `seed11/hybrid/fuse/fuse/slack21` | `ex229_slack21.aig` |
| 22 | 2584 | `seed11/hybrid/refine/refine/p0slack22` | `ex229_slack22.aig` |
| 23 | 2523 | `seed11/hybrid/fuse/fuse/tight23` | `ex229_tight23.aig` |
| 24 | 2515 | `seed11/hybrid/fuse/fuse/tight24` | `ex229_tight24.aig` |
| 26 | 2432 | `seed11/hybrid/refine/refine/p0slack26` | `ex229_slack26.aig` |
| 27 | 2431 | `seed11/hybrid/fuse/fuse/tight26` | `ex229_tight26.aig` |
| 28 | 2056 | `seed11/hybrid/refine/refine/p0slack28` | `ex229_slack28.aig` |
| 29 | 2024 | `seed11/hybrid/fuse/fuse/slack29` | `ex229_slack29.aig` |
| 31 | 1896 | `seed11/hybrid/fuse/fuse/slack31` | `ex229_slack31.aig` |
| 32 | 1883 | `seed11/hybrid/refine/refine/p0slack32` | `ex229_slack32.aig` |
| 34 | 1807 | `seed11/hybrid/refine/refine/p1slack34` | `ex229_slack34.aig` |
| 35 | 1788 | `seed11/hybrid/refine/refine/p0slack35` | `ex229_slack35.aig` |
| 36 | 1763 | `seed11/hybrid/refine/refine/p0slack36` | `ex229_slack36.aig` |
| 37 | 1647 | `seed11/hybrid/refine/refine/p1fast37` | `ex229_fast37.aig` |
| 38 | 1625 | `seed11/hybrid/refine/refine/p0slack38` | `ex229_slack38.aig` |
| 41 | 1604 | `seed11/hybrid/refine/refine/p0slack41` | `ex229_slack41.aig` |

### ex230

score 112.18 · VBS depths 17 · covered 17 · front steps 19 · min depth 15 (8723 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8723 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 8678 | `seed8/gpu/cone-beam/cone-beam/w20-l15/d16_polish` | `d16_polish.aig` |
| 17 | 7448 | `seed11/hybrid/fuse/fuse/tight17` | `ex230_tight17.aig` |
| 18 | 7215 | `seed11/hybrid/fuse/fuse/slack18` | `ex230_slack18.aig` |
| 19 | 7092 | `seed11/hybrid/fuse/fuse/tight19` | `ex230_tight19.aig` |
| 20 | 7032 | `seed11/hybrid/fuse/fuse/tight20` | `ex230_tight20.aig` |
| 24 | 6975 | `seed11/hybrid/fuse/fuse/tight24` | `ex230_tight24.aig` |
| 27 | 6714 | `seed11/hybrid/fuse/fuse/slack27` | `ex230_slack27.aig` |
| 28 | 6690 | `seed11/hybrid/fuse/fuse/fast29` | `ex230_fast29.aig` |
| 29 | 6667 | `seed11/hybrid/fuse/fuse/tight29` | `ex230_tight29.aig` |
| 30 | 6593 | `seed11/hybrid/fuse/fuse/tight30` | `ex230_tight30.aig` |
| 33 | 4503 | `seed11/hybrid/fuse/fuse/tight33` | `ex230_tight33.aig` |
| 34 | 4411 | `seed11/hybrid/fuse/fuse/tight34` | `ex230_tight34.aig` |
| 36 | 4003 | `seed11/hybrid/refine/refine/p0slack36` | `ex230_slack36.aig` |
| 37 | 3815 | `seed11/hybrid/refine/refine/p1slack37` | `ex230_slack37.aig` |
| 39 | 3790 | `seed11/hybrid/refine/refine/p1slack39` | `ex230_slack39.aig` |
| 40 | 3747 | `seed11/hybrid/refine/refine/p0slack40` | `ex230_slack40.aig` |
| 41 | 3731 | `seed11/hybrid/refine/refine/p1slack41` | `ex230_slack41.aig` |
| 42 | 3713 | `seed11/hybrid/refine/refine/p1slack42` | `ex230_slack42.aig` |

### ex231

score 112.44 · VBS depths 9 · covered 9 · front steps 16 · min depth 12 (1631 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1631 | `seed11/hybrid/refine/refine/p0slack12` | `ex231_slack12.aig` |
| 13 | 1499 | `seed11/hybrid/refine/refine/p0slack13` | `ex231_slack13.aig` |
| 14 | 1305 | `seed11/hybrid/refine/refine/p1slack14` | `ex231_slack14.aig` |
| 15 | 920 | `seed11/hybrid/refine/refine/p1c3` | `ex231_care3.aig` |
| 17 | 801 | `seed11/hybrid/refine/refine/p1c4` | `ex231_care4.aig` |
| 18 | 790 | `seed11/hybrid/refine/refine/p1c5` | `ex231_care5.aig` |
| 19 | 774 | `seed11/hybrid/cone-beam/cone-beam/w10-l19` | `ex231_beam10_l19.aig` |
| 20 | 673 | `seed11/hybrid/refine/refine/p0slack20` | `ex231_slack20.aig` |
| 21 | 645 | `seed11/hybrid/refine/refine/p1c7` | `ex231_care7.aig` |
| 24 | 638 | `seed11/hybrid/finalcare/finalcare/d24i11n0` | `ex231d24i11n0.aig` |
| 29 | 597 | `seed11/hybrid/finalcare/finalcare/d29i12n1` | `ex231d29i12n1.aig` |
| 30 | 587 | `seed11/hybrid/finalcare/finalcare/d30i13n1` | `ex231d30i13n1.aig` |
| 31 | 575 | `seed11/hybrid/refine/refine/p1slack31` | `ex231_slack31.aig` |
| 32 | 571 | `seed11/hybrid/refine/refine/p0slack32` | `ex231_slack32.aig` |
| 36 | 565 | `seed11/hybrid/refine/refine/p0slack36` | `ex231_slack36.aig` |
| 37 | 564 | `seed11/hybrid/refine/refine/p0slack37` | `ex231_slack37.aig` |

### ex232

score 97.11 · VBS depths 19 · covered 19 · front steps 14 · min depth 12 (1811 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1811 | `seed11/hybrid/fuse/fuse/tight12` | `ex232_tight12.aig` |
| 13 | 1803 | `seed11/hybrid/refine/refine/p0slack13` | `ex232_slack13.aig` |
| 14 | 1615 | `seed11/hybrid/refine/refine/p1fast14` | `ex232_fast14.aig` |
| 16 | 771 | `seed11/hybrid/refine/refine/p1c3` | `ex232_care3.aig` |
| 17 | 769 | `seed11/hybrid/refine/refine/p0c4` | `ex232_care4.aig` |
| 18 | 751 | `seed11/hybrid/refine/refine/p1c5` | `ex232_care5.aig` |
| 19 | 744 | `seed11/hybrid/refine/refine/p0c6` | `ex232_care6.aig` |
| 20 | 488 | `seed11/hybrid/refine/refine/p0c7` | `ex232_care7.aig` |
| 21 | 478 | `seed11/hybrid/refine/refine/p1c8` | `ex232_care8.aig` |
| 22 | 415 | `seed11/hybrid/refine/refine/p1c9` | `ex232_care9.aig` |
| 25 | 413 | `seed11/hybrid/refine/refine/p1slack25` | `ex232_slack25.aig` |
| 26 | 408 | `seed11/hybrid/refine/refine/p1slack26` | `ex232_slack26.aig` |
| 29 | 404 | `seed11/hybrid/cone-beam/cone-beam/w10-l29` | `ex232_beam10_l29.aig` |
| 32 | 398 | `seed11/hybrid/refine/refine/p0c15` | `ex232_care15.aig` |

### ex233

score 95.08 · VBS depths 37 · covered 37 · front steps 22 · min depth 13 (2171 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2171 | `seed11/hybrid/fuse/fuse/tight13` | `ex233_tight13.aig` |
| 14 | 2160 | `seed11/hybrid/refine/refine/p0slack14` | `ex233_slack14.aig` |
| 15 | 2031 | `seed11/hybrid/refine/refine/p0fast15` | `ex233_fast15.aig` |
| 16 | 788 | `seed11/hybrid/refine/refine/p1c3` | `ex233_care3.aig` |
| 17 | 782 | `seed11/hybrid/refine/refine/p0c4` | `ex233_care4.aig` |
| 18 | 763 | `seed11/hybrid/refine/refine/p0c5` | `ex233_care5.aig` |
| 19 | 754 | `seed11/hybrid/fuse/fuse/slack19` | `ex233_slack19.aig` |
| 20 | 750 | `seed11/hybrid/fuse/fuse/slack20` | `ex233_slack20.aig` |
| 22 | 743 | `seed11/hybrid/refine/refine/p1c8` | `ex233_care8.aig` |
| 23 | 740 | `seed11/hybrid/refine/refine/p1c9` | `ex233_care9.aig` |
| 26 | 738 | `seed11/hybrid/finalcare/finalcare/d26i10n0` | `ex233d26i10n0.aig` |
| 37 | 684 | `seed11/hybrid/finalcare/finalcare/d37i11n1` | `ex233d37i11n1.aig` |
| 38 | 679 | `seed11/hybrid/refine/refine/p0slack38` | `ex233_slack38.aig` |
| 42 | 671 | `seed11/hybrid/care/care/d44i15n2` | `ex233_d44i15n2.aig` |
| 78 | 613 | `seed11/hybrid/refine/refine/p1c14` | `ex233_care14.aig` |
| 80 | 611 | `seed11/hybrid/refine/refine/p1c15` | `ex233_care15.aig` |
| 84 | 596 | `seed11/hybrid/refine/refine/p1c16` | `ex233_care16.aig` |
| 94 | 588 | `seed11/hybrid/refine/refine/p1c18` | `ex233_care18.aig` |
| 96 | 556 | `seed11/hybrid/refine/refine/p1c19` | `ex233_care19.aig` |
| 103 | 537 | `seed11/hybrid/refine/refine/p1c20` | `ex233_care20.aig` |
| 104 | 519 | `seed11/hybrid/refine/refine/p1c21` | `ex233_care21.aig` |
| 115 | 499 | `seed11/hybrid/refine/refine/p1c22` | `ex233_care22.aig` |

### ex234

score 87.25 · VBS depths 20 · covered 20 · front steps 17 · min depth 12 (2102 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2102 | `seed11/hybrid/care/care/d12i0n0` | `ex234_d12i0n0.aig` |
| 13 | 1918 | `seed11/hybrid/fuse/fuse/slack13` | `ex234_slack13.aig` |
| 15 | 1632 | `seed11/hybrid/refine/refine/p0slack15` | `ex234_slack15.aig` |
| 16 | 1526 | `seed11/hybrid/refine/refine/p0slack16` | `ex234_slack16.aig` |
| 18 | 1085 | `seed11/hybrid/refine/refine/p1c4` | `ex234_care4.aig` |
| 19 | 979 | `seed11/hybrid/refine/refine/p1c5` | `ex234_care5.aig` |
| 22 | 905 | `seed11/hybrid/refine/refine/p1slack22` | `ex234_slack22.aig` |
| 24 | 903 | `seed11/hybrid/refine/refine/p1c8` | `ex234_care8.aig` |
| 25 | 900 | `seed11/hybrid/refine/refine/p0c9` | `ex234_care9.aig` |
| 26 | 895 | `seed11/hybrid/refine/refine/p0c10` | `ex234_care10.aig` |
| 27 | 739 | `seed11/hybrid/refine/refine/p0c11` | `ex234_care11.aig` |
| 28 | 716 | `seed11/hybrid/fuse/fuse/slack28` | `ex234_slack28.aig` |
| 29 | 699 | `seed11/hybrid/refine/refine/p0slack29` | `ex234_slack29.aig` |
| 31 | 695 | `seed11/hybrid/refine/refine/p1c14` | `ex234_care14.aig` |
| 32 | 688 | `seed11/hybrid/refine/refine/p0slack32` | `ex234_slack32.aig` |
| 35 | 673 | `seed11/hybrid/fuse/fuse/slack35` | `ex234_slack35.aig` |
| 38 | 672 | `seed11/hybrid/fuse/fuse/tight38` | `ex234_tight38.aig` |

### ex235

score 99.12 · VBS depths 16 · covered 16 · front steps 18 · min depth 13 (2032 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2032 | `seed11/hybrid/refine/refine/p0slack13` | `ex235_slack13.aig` |
| 14 | 1999 | `seed11/hybrid/refine/refine/p0slack14` | `ex235_slack14.aig` |
| 15 | 1665 | `seed11/hybrid/refine/refine/p0slack15` | `ex235_slack15.aig` |
| 16 | 1661 | `seed11/hybrid/finalcare/finalcare/d16i3n0` | `ex235d16i3n0.aig` |
| 17 | 1659 | `seed11/hybrid/refine/refine/p0slack16` | `ex235_slack16.aig` |
| 18 | 1023 | `seed11/hybrid/refine/refine/p1c5` | `ex235_care5.aig` |
| 20 | 933 | `seed11/hybrid/refine/refine/p1c6` | `ex235_care6.aig` |
| 21 | 921 | `seed11/hybrid/refine/refine/p1slack21` | `ex235_slack21.aig` |
| 25 | 905 | `seed11/hybrid/refine/refine/p1c8` | `ex235_care8.aig` |
| 26 | 900 | `seed11/hybrid/refine/refine/p1c9` | `ex235_care9.aig` |
| 28 | 813 | `seed11/hybrid/refine/refine/p0slack28` | `ex235_slack28.aig` |
| 29 | 771 | `seed11/hybrid/refine/refine/p0c11` | `ex235_care11.aig` |
| 31 | 756 | `seed11/hybrid/refine/refine/p0slack31` | `ex235_slack31.aig` |
| 33 | 752 | `seed11/hybrid/refine/refine/p1c13` | `ex235_care13.aig` |
| 34 | 751 | `seed11/hybrid/refine/refine/p0slack34` | `ex235_slack34.aig` |
| 39 | 744 | `seed11/hybrid/refine/refine/p1slack39` | `ex235_slack39.aig` |
| 40 | 738 | `seed11/hybrid/cone-beam/cone-beam/w10-l40` | `ex235_beam10_l40.aig` |
| 41 | 734 | `seed11/hybrid/refine/refine/p0slack41` | `ex235_slack41.aig` |

### ex236

score 91.52 · VBS depths 27 · covered 27 · front steps 8 · min depth 12 (1283 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1283 | `seed11/hybrid/finalcare/finalcare/d12i0n0` | `ex236d12i0n0.aig` |
| 13 | 1276 | `seed11/hybrid/refine/refine/p0slack13` | `ex236_slack13.aig` |
| 14 | 1274 | `seed11/hybrid/refine/refine/p1slack14` | `ex236_slack14.aig` |
| 17 | 903 | `seed11/hybrid/refine/refine/p1c3` | `ex236_care3.aig` |
| 19 | 849 | `seed11/hybrid/refine/refine/p1c4` | `ex236_care4.aig` |
| 20 | 834 | `seed11/hybrid/refine/refine/p1c5` | `ex236_care5.aig` |
| 22 | 830 | `seed11/hybrid/refine/refine/p0c6` | `ex236_care6.aig` |
| 25 | 821 | `seed11/hybrid/refine/refine/p1c7` | `ex236_care7.aig` |

### ex237

score 90.81 · VBS depths 27 · covered 27 · front steps 19 · min depth 14 (3241 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3241 | `seed11/hybrid/refine/refine/p0slack14` | `ex237_slack14.aig` |
| 16 | 3212 | `seed11/hybrid/refine/refine/p0slack16` | `ex237_slack16.aig` |
| 17 | 2103 | `seed11/hybrid/refine/refine/p0fast17` | `ex237_fast17.aig` |
| 19 | 1115 | `seed11/hybrid/refine/refine/p1slack19` | `ex237_slack19.aig` |
| 20 | 1073 | `seed11/hybrid/refine/refine/p1c4` | `ex237_care4.aig` |
| 21 | 1048 | `seed11/hybrid/refine/refine/p1c5` | `ex237_care5.aig` |
| 22 | 1034 | `seed11/hybrid/refine/refine/p1c6` | `ex237_care6.aig` |
| 23 | 1031 | `seed11/hybrid/refine/refine/p1c7` | `ex237_care7.aig` |
| 24 | 1023 | `seed11/hybrid/refine/refine/p1c8` | `ex237_care8.aig` |
| 26 | 1019 | `seed11/hybrid/refine/refine/p0c9` | `ex237_care9.aig` |
| 33 | 929 | `seed11/hybrid/refine/refine/p1c10` | `ex237_care10.aig` |
| 34 | 870 | `seed11/hybrid/refine/refine/p1c11` | `ex237_care11.aig` |
| 35 | 845 | `seed11/hybrid/refine/refine/p1c12` | `ex237_care12.aig` |
| 37 | 834 | `seed11/hybrid/refine/refine/p1c13` | `ex237_care13.aig` |
| 40 | 829 | `seed11/hybrid/refine/refine/p0slack40` | `ex237_slack40.aig` |
| 44 | 817 | `seed11/hybrid/refine/refine/p1c15` | `ex237_care15.aig` |
| 45 | 809 | `seed11/hybrid/refine/refine/p1c16` | `ex237_care16.aig` |
| 47 | 807 | `seed11/hybrid/refine/refine/p0c16` | `ex237_care16.aig` |
| 50 | 795 | `seed11/hybrid/refine/refine/p0slack51` | `ex237_slack51.aig` |

### ex238

score 98.45 · VBS depths 20 · covered 20 · front steps 10 · min depth 12 (1518 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1518 | `seed11/hybrid/refine/refine/p0slack12` | `ex238_slack12.aig` |
| 13 | 1350 | `seed11/hybrid/finalcare/finalcare/d13i1n0` | `ex238d13i1n0.aig` |
| 14 | 1346 | `seed11/hybrid/finalcare/finalcare/d14i2n0` | `ex238d14i2n0.aig` |
| 18 | 1026 | `seed11/hybrid/refine/refine/p1c3` | `ex238_care3.aig` |
| 19 | 973 | `seed11/hybrid/refine/refine/p1c4` | `ex238_care4.aig` |
| 20 | 962 | `seed11/hybrid/refine/refine/p1slack20` | `ex238_slack20.aig` |
| 21 | 950 | `seed11/hybrid/refine/refine/p1c6` | `ex238_care6.aig` |
| 22 | 944 | `seed11/hybrid/refine/refine/p1c7` | `ex238_care7.aig` |
| 23 | 941 | `seed11/hybrid/refine/refine/p1slack23` | `ex238_slack23.aig` |
| 24 | 933 | `seed11/hybrid/refine/refine/p1c9` | `ex238_care9.aig` |

### ex239

score 83.33 · VBS depths 15 · covered 15 · front steps 18 · min depth 14 (3359 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3359 | `seed11/hybrid/refine/refine/p0slack14` | `ex239_slack14.aig` |
| 15 | 3350 | `seed11/hybrid/refine/refine/p0slack15` | `ex239_slack15.aig` |
| 16 | 3031 | `seed11/hybrid/care/care/d16i2n0` | `ex239_d16i2n0.aig` |
| 17 | 2880 | `seed11/hybrid/refine/refine/p0slack17` | `ex239_slack17.aig` |
| 18 | 1826 | `seed11/hybrid/fuse/fuse/slack18` | `ex239_slack18.aig` |
| 19 | 1344 | `seed11/hybrid/refine/refine/p0slack19` | `ex239_slack19.aig` |
| 20 | 1343 | `seed11/hybrid/finalcare/finalcare/d20i6n0` | `ex239d20i6n0.aig` |
| 21 | 1330 | `seed11/hybrid/refine/refine/p0slack21` | `ex239_slack21.aig` |
| 22 | 1318 | `seed11/hybrid/refine/refine/p0slack22` | `ex239_slack22.aig` |
| 23 | 1307 | `seed11/hybrid/refine/refine/p0slack23` | `ex239_slack23.aig` |
| 26 | 1287 | `seed11/hybrid/refine/refine/p0slack26` | `ex239_slack26.aig` |
| 29 | 1284 | `seed11/hybrid/finalcare/finalcare/d29i11n0` | `ex239d29i11n0.aig` |
| 32 | 982 | `seed11/hybrid/refine/refine/p1c12` | `ex239_care12.aig` |
| 33 | 974 | `seed11/hybrid/refine/refine/p1c13` | `ex239_care13.aig` |
| 36 | 929 | `seed11/hybrid/refine/refine/p1c14` | `ex239_care14.aig` |
| 49 | 869 | `seed11/hybrid/refine/refine/p1fast50` | `ex239_fast50.aig` |
| 50 | 860 | `seed11/hybrid/refine/refine/p0c16` | `ex239_care16.aig` |
| 53 | 857 | `seed11/hybrid/refine/refine/p0slack53` | `ex239_slack53.aig` |

### ex240

score 93.94 · VBS depths 32 · covered 32 · front steps 17 · min depth 14 (1508 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1508 | `seed11/hybrid/refine/refine/p1slack14` | `ex240_slack14.aig` |
| 15 | 1464 | `seed11/hybrid/refine/refine/p1slack15` | `ex240_slack15.aig` |
| 16 | 1418 | `seed11/hybrid/refine/refine/p0slack16` | `ex240_slack16.aig` |
| 19 | 1153 | `seed11/hybrid/refine/refine/p0slack19` | `ex240_slack19.aig` |
| 20 | 926 | `seed11/hybrid/refine/refine/p1c4` | `ex240_care4.aig` |
| 21 | 439 | `seed11/hybrid/refine/refine/p1c5` | `ex240_care5.aig` |
| 22 | 420 | `seed11/hybrid/refine/refine/p1c6` | `ex240_care6.aig` |
| 23 | 396 | `seed11/hybrid/refine/refine/p0c7` | `ex240_care7.aig` |
| 27 | 354 | `seed11/hybrid/finalcare/finalcare/d27i9n1` | `ex240d27i9n1.aig` |
| 30 | 319 | `seed11/hybrid/refine/refine/p1c9` | `ex240_care9.aig` |
| 32 | 312 | `seed11/hybrid/finalcare/finalcare/d32i13n2` | `ex240d32i13n2.aig` |
| 34 | 307 | `seed11/hybrid/fuse/fuse/slack34` | `ex240_slack34.aig` |
| 35 | 302 | `seed11/hybrid/paircare/paircare/d35i13n0` | `ex240d35i13n0.aig` |
| 38 | 300 | `seed11/hybrid/care/care/d39i21n1` | `ex240_d39i21n1.aig` |
| 39 | 298 | `seed11/hybrid/care/care/d40i22n1` | `ex240_d40i22n1.aig` |
| 40 | 293 | `seed11/hybrid/refine/refine/p1c15` | `ex240_care15.aig` |
| 44 | 288 | `seed11/hybrid/care/care/d46i27n3` | `ex240_d46i27n3.aig` |

### ex241

score 90.67 · VBS depths 15 · covered 15 · front steps 11 · min depth 12 (856 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 856 | `seed11/hybrid/refine/refine/p1c0` | `ex241_care0.aig` |
| 13 | 835 | `seed11/hybrid/refine/refine/p1c1` | `ex241_care1.aig` |
| 15 | 328 | `seed11/hybrid/fuse/fuse/slack15` | `ex241_slack15.aig` |
| 16 | 260 | `seed11/hybrid/care/care/d16i3n2` | `ex241_d16i3n2.aig` |
| 17 | 252 | `seed11/hybrid/care/care/d17i4n2` | `ex241_d17i4n2.aig` |
| 18 | 237 | `seed11/hybrid/fuse/fuse/tight18` | `ex241_tight18.aig` |
| 19 | 232 | `seed11/hybrid/refine/refine/p0slack19` | `ex241_slack19.aig` |
| 20 | 227 | `seed11/hybrid/fuse/fuse/tight20` | `ex241_tight20.aig` |
| 21 | 222 | `seed11/hybrid/finalcare/finalcare/d22i8n2` | `ex241d22i8n2.aig` |
| 24 | 220 | `seed11/hybrid/finalcare/finalcare/d24i9n1` | `ex241d24i9n1.aig` |
| 25 | 216 | `seed11/hybrid/finalcare/finalcare/d25i10n0` | `ex241d25i10n0.aig` |

### ex242

score 88.20 · VBS depths 15 · covered 15 · front steps 12 · min depth 12 (673 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 673 | `seed11/hybrid/finalcare/finalcare/d12i0n1` | `ex242d12i0n1.aig` |
| 13 | 658 | `seed11/hybrid/finalcare/finalcare/d13i1n1` | `ex242d13i1n1.aig` |
| 16 | 315 | `seed11/hybrid/finalcare/finalcare/d16i2n2` | `ex242d16i2n2.aig` |
| 17 | 290 | `seed11/hybrid/finalcare/finalcare/d17i3n1` | `ex242d17i3n1.aig` |
| 18 | 283 | `seed11/hybrid/finalcare/finalcare/d18i4n0` | `ex242d18i4n0.aig` |
| 19 | 260 | `seed11/hybrid/finalcare/finalcare/d19i5n4` | `ex242d19i5n4.aig` |
| 20 | 256 | `seed11/hybrid/fuse/fuse/slack20` | `ex242_slack20.aig` |
| 22 | 248 | `seed11/hybrid/fuse/fuse/slack22` | `ex242_slack22.aig` |
| 23 | 243 | `seed11/hybrid/fuse/fuse/tight23` | `ex242_tight23.aig` |
| 24 | 239 | `seed11/hybrid/fuse/fuse/slack24` | `ex242_slack24.aig` |
| 25 | 237 | `seed11/hybrid/fuse/fuse/slack25` | `ex242_slack25.aig` |
| 29 | 231 | `seed11/hybrid/finalcare/finalcare/d31i11n1` | `ex242d31i11n1.aig` |

### ex243

score 163.59 · VBS depths 78 · covered 78 · front steps 15 · min depth 14 (2325 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2325 | `seed11/hybrid/fuse/fuse/slack14` | `ex243_slack14.aig` |
| 15 | 2066 | `seed11/hybrid/fuse/fuse/tight15` | `ex243_tight15.aig` |
| 16 | 1449 | `seed11/hybrid/refine/refine/p0slack16` | `ex243_slack16.aig` |
| 17 | 1130 | `seed11/hybrid/refine/refine/p0c3` | `ex243_care3.aig` |
| 18 | 964 | `seed11/hybrid/refine/refine/p1fast18` | `ex243_fast18.aig` |
| 19 | 952 | `seed11/hybrid/refine/refine/p1c5` | `ex243_care5.aig` |
| 20 | 949 | `seed11/hybrid/refine/refine/p0c6` | `ex243_care6.aig` |
| 47 | 626 | `seed11/hybrid/refine/refine/p0slack47` | `ex243_slack47.aig` |
| 51 | 576 | `seed11/hybrid/refine/refine/p1c8` | `ex243_care8.aig` |
| 57 | 515 | `seed11/hybrid/refine/refine/p1fast58` | `ex243_fast58.aig` |
| 58 | 509 | `seed11/hybrid/refine/refine/p1c11` | `ex243_care11.aig` |
| 63 | 494 | `seed11/hybrid/refine/refine/p1c12` | `ex243_care12.aig` |
| 66 | 492 | `seed11/hybrid/refine/refine/p0c14` | `ex243_care14.aig` |
| 68 | 490 | `seed11/hybrid/finalcare/finalcare/d68i16n0` | `ex243d68i16n0.aig` |
| 72 | 485 | `seed11/hybrid/refine/refine/p0slack72` | `ex243_slack72.aig` |

### ex244

score 86.24 · VBS depths 17 · covered 17 · front steps 13 · min depth 11 (509 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 509 | `seed11/hybrid/refine/refine/p0c0` | `ex244_care0.aig` |
| 12 | 466 | `seed11/hybrid/finalcare/finalcare/d12i1n0` | `ex244d12i1n0.aig` |
| 13 | 330 | `seed11/hybrid/refine/refine/p1slack13` | `ex244_slack13.aig` |
| 14 | 316 | `seed11/hybrid/refine/refine/p0c3` | `ex244_care3.aig` |
| 15 | 308 | `seed11/hybrid/finalcare/finalcare/d15i4n2` | `ex244d15i4n2.aig` |
| 16 | 264 | `seed11/hybrid/finalcare/finalcare/d16i5n2` | `ex244d16i5n2.aig` |
| 17 | 261 | `seed11/hybrid/refine/refine/p0slack17` | `ex244_slack17.aig` |
| 20 | 224 | `seed11/hybrid/paircare/paircare/d20i7n2` | `ex244d20i7n2.aig` |
| 22 | 220 | `seed11/hybrid/fuse/fuse/tight22` | `ex244_tight22.aig` |
| 23 | 197 | `seed11/hybrid/care/care/d23i10n3` | `ex244_d23i10n3.aig` |
| 25 | 190 | `seed11/hybrid/care/care/d26i11n3` | `ex244_d26i11n3.aig` |
| 31 | 189 | `seed11/hybrid/care/care/d31i12n2` | `ex244_d31i12n2.aig` |
| 32 | 188 | `seed11/hybrid/care/care/d32i13n4` | `ex244_d32i13n4.aig` |

### ex245

score 77.70 · VBS depths 20 · covered 20 · front steps 16 · min depth 12 (1068 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1068 | `seed11/hybrid/refine/refine/p1c0` | `ex245_care0.aig` |
| 13 | 1005 | `seed11/hybrid/refine/refine/p1c1` | `ex245_care1.aig` |
| 15 | 721 | `seed11/hybrid/refine/refine/p1slack15` | `ex245_slack15.aig` |
| 17 | 476 | `seed11/hybrid/finalcare/finalcare/d17i4n0` | `ex245d17i4n0.aig` |
| 18 | 457 | `seed11/hybrid/refine/refine/p0slack18` | `ex245_slack18.aig` |
| 19 | 438 | `seed11/hybrid/refine/refine/p1c5` | `ex245_care5.aig` |
| 20 | 371 | `seed11/hybrid/refine/refine/p0slack20` | `ex245_slack20.aig` |
| 21 | 356 | `seed11/hybrid/finalcare/finalcare/d21i8n1` | `ex245d21i8n1.aig` |
| 22 | 339 | `seed11/hybrid/finalcare/finalcare/d22i9n1` | `ex245d22i9n1.aig` |
| 24 | 318 | `seed11/hybrid/finalcare/finalcare/d24i10n3` | `ex245d24i10n3.aig` |
| 27 | 293 | `seed11/hybrid/refine/refine/p1slack27` | `ex245_slack27.aig` |
| 28 | 280 | `seed11/hybrid/refine/refine/p1slack28` | `ex245_slack28.aig` |
| 29 | 278 | `seed11/hybrid/finalcare/finalcare/d29i15n2` | `ex245d29i15n2.aig` |
| 30 | 270 | `seed11/hybrid/refine/refine/p1slack30` | `ex245_slack30.aig` |
| 34 | 264 | `seed11/hybrid/refine/refine/p1slack34` | `ex245_slack34.aig` |
| 37 | 259 | `seed11/hybrid/finalcare/finalcare/d38i19n0` | `ex245d38i19n0.aig` |

### ex246

score 81.36 · VBS depths 11 · covered 11 · front steps 11 · min depth 11 (510 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 510 | `seed11/hybrid/finalcare/finalcare/d11i0n1` | `ex246d11i0n1.aig` |
| 12 | 281 | `seed11/hybrid/paircare/paircare/d12i1n3` | `ex246d12i1n3.aig` |
| 13 | 256 | `seed11/hybrid/finalcare/finalcare/d13i2n3` | `ex246d13i2n3.aig` |
| 14 | 178 | `seed11/hybrid/refine/refine/p0slack14` | `ex246_slack14.aig` |
| 15 | 169 | `seed11/hybrid/refine/refine/p1c4` | `ex246_care4.aig` |
| 16 | 164 | `seed11/hybrid/exchange/exchange/slack16` | `ex246_slack16.aig` |
| 17 | 157 | `seed10/hybrid/splice/splice/tight17` | `ex246_tight17.aig` |
| 18 | 151 | `seed11/hybrid/refine/refine/p1c7` | `ex246_care7.aig` |
| 19 | 148 | `seed11/hybrid/paircare/paircare/d19i8n0` | `ex246d19i8n0.aig` |
| 20 | 147 | `seed11/hybrid/exchange/exchange/slack20` | `ex246_slack20.aig` |
| 21 | 145 | `seed11/hybrid/fuse/fuse/slack21` | `ex246_slack21.aig` |

### ex247

score 91.12 · VBS depths 16 · covered 16 · front steps 10 · min depth 11 (461 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 461 | `seed11/hybrid/finalcare/finalcare/d11i0n0` | `ex247d11i0n0.aig` |
| 12 | 316 | `seed11/hybrid/refine/refine/p0slack12` | `ex247_slack12.aig` |
| 13 | 298 | `seed11/hybrid/finalcare/finalcare/d13i2n4` | `ex247d13i2n4.aig` |
| 14 | 177 | `seed11/hybrid/care/care/d14i3n2` | `ex247_d14i3n2.aig` |
| 15 | 171 | `seed11/hybrid/care/care/d15i4n1` | `ex247_d15i4n1.aig` |
| 16 | 167 | `seed11/hybrid/care/care/d16i5n0` | `ex247_d16i5n0.aig` |
| 17 | 161 | `seed11/hybrid/refine/refine/p0slack17` | `ex247_slack17.aig` |
| 19 | 160 | `seed11/hybrid/paircare/paircare/d19i7n3` | `ex247d19i7n3.aig` |
| 20 | 155 | `seed11/hybrid/refine/refine/p0c8` | `ex247_care8.aig` |
| 22 | 150 | `seed11/hybrid/fuse/fuse/tight23` | `ex247_tight23.aig` |

### ex248

score 95.69 · VBS depths 16 · covered 16 · front steps 12 · min depth 13 (393 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 393 | `seed11/hybrid/finalcare/finalcare/d13i0n0` | `ex248d13i0n0.aig` |
| 14 | 334 | `seed11/hybrid/paircare/paircare/d14i1n0` | `ex248d14i1n0.aig` |
| 15 | 308 | `seed11/hybrid/fuse/fuse/slack15` | `ex248_slack15.aig` |
| 16 | 290 | `seed11/hybrid/refine/refine/p0slack16` | `ex248_slack16.aig` |
| 17 | 255 | `seed11/hybrid/refine/refine/p1c4` | `ex248_care4.aig` |
| 18 | 249 | `seed11/hybrid/finalcare/finalcare/d18i5n2` | `ex248d18i5n2.aig` |
| 19 | 246 | `seed11/hybrid/refine/refine/p0c6` | `ex248_care6.aig` |
| 20 | 228 | `seed11/hybrid/refine/refine/p0slack20` | `ex248_slack20.aig` |
| 22 | 217 | `seed11/hybrid/refine/refine/p0slack22` | `ex248_slack22.aig` |
| 23 | 216 | `seed11/hybrid/refine/refine/p0slack23` | `ex248_slack23.aig` |
| 24 | 214 | `seed11/hybrid/finalcare/finalcare/d24i10n0` | `ex248d24i10n0.aig` |
| 26 | 213 | `seed11/hybrid/finalcare/finalcare/d26i11n0` | `ex248d26i11n0.aig` |

### ex249

score 84.00 · VBS depths 11 · covered 11 · front steps 7 · min depth 10 (240 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 240 | `seed11/hybrid/care/care/d10i0n2` | `ex249_d10i0n2.aig` |
| 11 | 219 | `seed11/hybrid/paircare/paircare/d11i1n1` | `ex249d11i1n1.aig` |
| 12 | 150 | `seed11/hybrid/finalcare/finalcare/d12i2n1` | `ex249d12i2n1.aig` |
| 13 | 139 | `seed11/hybrid/care/care/d13i3n4` | `ex249_d13i3n4.aig` |
| 14 | 132 | `seed11/hybrid/exchange/exchange/slack14` | `ex249_slack14.aig` |
| 15 | 130 | `seed11/hybrid/exchange/exchange/slack15` | `ex249_slack15.aig` |
| 16 | 126 | `seed11/hybrid/fuse/fuse/slack16` | `ex249_slack16.aig` |

### ex250

score 76.95 · VBS depths 20 · covered 20 · front steps 13 · min depth 13 (1337 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1337 | `seed11/hybrid/refine/refine/p0fast13` | `ex250_fast13.aig` |
| 14 | 658 | `seed11/hybrid/finalcare/finalcare/d14i1n1` | `ex250d14i1n1.aig` |
| 16 | 515 | `seed11/hybrid/finalcare/finalcare/d16i2n0` | `ex250d16i2n0.aig` |
| 17 | 433 | `seed11/hybrid/refine/refine/p1slack17` | `ex250_slack17.aig` |
| 18 | 389 | `seed11/hybrid/finalcare/finalcare/d18i4n4` | `ex250d18i4n4.aig` |
| 19 | 381 | `seed11/hybrid/finalcare/finalcare/d19i5n2` | `ex250d19i5n2.aig` |
| 24 | 370 | `seed11/hybrid/refine/refine/p0slack24` | `ex250_slack24.aig` |
| 25 | 365 | `seed11/hybrid/finalcare/finalcare/d25i7n4` | `ex250d25i7n4.aig` |
| 26 | 354 | `seed11/hybrid/paircare/paircare/d26i10n3` | `ex250d26i10n3.aig` |
| 28 | 342 | `seed11/hybrid/fuse/fuse/tight28` | `ex250_tight28.aig` |
| 29 | 336 | `seed11/hybrid/fuse/fuse/tight29` | `ex250_tight29.aig` |
| 30 | 334 | `seed11/hybrid/fuse/fuse/tight30` | `ex250_tight30.aig` |
| 33 | 330 | `seed11/hybrid/fuse/fuse/slack33` | `ex250_slack33.aig` |

### ex251

score 160.22 · VBS depths 18 · covered 18 · front steps 14 · min depth 13 (2413 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2413 | `seed11/hybrid/refine/refine/p1slack13` | `ex251_slack13.aig` |
| 14 | 1864 | `seed11/hybrid/fuse/fuse/slack14` | `ex251_slack14.aig` |
| 15 | 1668 | `seed11/hybrid/refine/refine/p0slack15` | `ex251_slack15.aig` |
| 16 | 905 | `seed11/hybrid/finalcare/finalcare/d16i3n0` | `ex251d16i3n0.aig` |
| 17 | 839 | `seed11/hybrid/refine/refine/p1c4` | `ex251_care4.aig` |
| 18 | 824 | `seed11/hybrid/finalcare/finalcare/d18i5n0` | `ex251d18i5n0.aig` |
| 19 | 297 | `seed11/hybrid/fuse/fuse/tight19` | `ex251_tight19.aig` |
| 20 | 270 | `seed11/hybrid/finalcare/finalcare/d20i7n0` | `ex251d20i7n0.aig` |
| 21 | 258 | `seed11/hybrid/paircare/paircare/d21i8n3` | `ex251d21i8n3.aig` |
| 22 | 250 | `seed11/hybrid/care/care/d22i9n0` | `ex251_d22i9n0.aig` |
| 23 | 241 | `seed10/hybrid/graft/graft/tight24` | `ex251_tight24.aig` |
| 25 | 238 | `seed11/hybrid/exchange/exchange/slack25` | `ex251_slack25.aig` |
| 26 | 237 | `seed11/hybrid/exchange/exchange/slack26` | `ex251_slack26.aig` |
| 28 | 232 | `seed11/hybrid/fuse/fuse/slack28` | `ex251_slack28.aig` |

### ex252

score 110.15 · VBS depths 13 · covered 13 · front steps 10 · min depth 13 (814 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 814 | `seed11/hybrid/refine/refine/p1c0` | `ex252_care0.aig` |
| 14 | 813 | `seed11/hybrid/refine/refine/p1c1` | `ex252_care1.aig` |
| 15 | 213 | `seed11/hybrid/fuse/fuse/slack15` | `ex252_slack15.aig` |
| 16 | 150 | `seed11/hybrid/refine/refine/p0slack16` | `ex252_slack16.aig` |
| 17 | 147 | `seed11/hybrid/care/care/d17i4n3` | `ex252_d17i4n3.aig` |
| 18 | 141 | `seed9/gpu/dpheap/dpheap/base+abcd/dmin_polish` | `dmin_polish.aig` |
| 19 | 129 | `seed11/hybrid/fuse/fuse/slack19` | `ex252_slack19.aig` |
| 20 | 128 | `fam/gpu4/s2/d20_polish` | `d20_polish.aig` |
| 21 | 127 | `fam/gpu4/s2/d21_sweep` | `d21_sweep.aig` |
| 28 | 124 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |

### ex253

score 98.90 · VBS depths 10 · covered 10 · front steps 7 · min depth 12 (161 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 161 | `seed11/hybrid/fuse/fuse/slack12` | `ex253_slack12.aig` |
| 13 | 140 | `seed11/hybrid/care/care/d13i1n3` | `ex253_d13i1n3.aig` |
| 14 | 136 | `seed11/hybrid/care/care/d14i2n1` | `ex253_d14i2n1.aig` |
| 17 | 119 | `seed11/hybrid/finalcare/finalcare/d17i3n0` | `ex253d17i3n0.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 113 | `seed11/hybrid/care/care/d20i6n5` | `ex253_d20i6n5.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 88.47 · VBS depths 30 · covered 30 · front steps 22 · min depth 14 (2969 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2969 | `seed11/hybrid/fuse/fuse/tight14` | `ex254_tight14.aig` |
| 15 | 865 | `seed11/hybrid/refine/refine/p0c1` | `ex254_care1.aig` |
| 16 | 832 | `seed11/hybrid/finalcare/finalcare/d16i2n0` | `ex254d16i2n0.aig` |
| 18 | 752 | `seed11/hybrid/refine/refine/p1fast18` | `ex254_fast18.aig` |
| 19 | 741 | `seed11/hybrid/refine/refine/p0slack19` | `ex254_slack19.aig` |
| 20 | 728 | `seed11/hybrid/refine/refine/p1slack20` | `ex254_slack20.aig` |
| 22 | 706 | `seed11/hybrid/refine/refine/p0slack22` | `ex254_slack22.aig` |
| 25 | 562 | `seed11/hybrid/refine/refine/p0slack25` | `ex254_slack25.aig` |
| 26 | 420 | `seed11/hybrid/refine/refine/p0slack26` | `ex254_slack26.aig` |
| 27 | 415 | `seed11/hybrid/fuse/fuse/slack27` | `ex254_slack27.aig` |
| 28 | 410 | `seed11/hybrid/fuse/fuse/tight28` | `ex254_tight28.aig` |
| 29 | 384 | `seed11/hybrid/refine/refine/p0slack29` | `ex254_slack29.aig` |
| 31 | 381 | `seed11/hybrid/finalcare/finalcare/d31i14n1` | `ex254d31i14n1.aig` |
| 32 | 371 | `seed11/hybrid/refine/refine/p0slack32` | `ex254_slack32.aig` |
| 35 | 350 | `seed11/hybrid/fuse/fuse/tight35` | `ex254_tight35.aig` |
| 38 | 342 | `seed11/hybrid/care/care/d41i15n5` | `ex254_d41i15n5.aig` |
| 41 | 324 | `seed11/hybrid/refine/refine/p1c17` | `ex254_care17.aig` |
| 43 | 321 | `seed11/hybrid/finalcare/finalcare/d43i19n3` | `ex254d43i19n3.aig` |
| 45 | 315 | `seed11/hybrid/refine/refine/p0c18` | `ex254_care18.aig` |
| 47 | 313 | `seed11/hybrid/finalcare/finalcare/d47i21n1` | `ex254d47i21n1.aig` |
| 52 | 304 | `seed11/hybrid/fuse/fuse/tight52` | `ex254_tight52.aig` |
| 53 | 301 | `seed11/hybrid/finalcare/finalcare/d53i23n0` | `ex254d53i23n0.aig` |

### ex255

score 80.33 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (174 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 174 | `seed11/hybrid/fuse/fuse/slack8` | `ex255_slack8.aig` |
| 9 | 128 | `seed11/hybrid/paircare/paircare/d9i1n1` | `ex255d9i1n1.aig` |
| 10 | 90 | `seed9/hybrid/wire/wire/d10n91l10i0` | `ex255_1_10_0.aig` |
| 11 | 86 | `seed11/hybrid/care/care/d11i3n4` | `ex255_d11i3n4.aig` |
| 12 | 85 | `seed9/gpu/wire/wire/d13n84l13i0/dmin_polish` | `dmin_polish.aig` |
| 13 | 82 | `seed9/gpu/wire/wire/d13n84l13i0/d13_polish` | `d13_polish.aig` |
| 15 | 81 | `seed9/hybrid/wire/wire/d15n82l15i0` | `ex255_5_15_0.aig` |

### ex256

score 83.78 · VBS depths 9 · covered 9 · front steps 10 · min depth 10 (732 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 732 | `seed11/hybrid/refine/refine/p0fast10` | `ex256_fast10.aig` |
| 11 | 394 | `seed11/hybrid/finalcare/finalcare/d11i1n0` | `ex256d11i1n0.aig` |
| 12 | 309 | `seed11/hybrid/refine/refine/p1c2` | `ex256_care2.aig` |
| 13 | 162 | `seed11/hybrid/paircare/paircare/d13i3n2` | `ex256d13i3n2.aig` |
| 14 | 150 | `seed11/hybrid/paircare/paircare/d14i4n2` | `ex256d14i4n2.aig` |
| 15 | 146 | `seed11/hybrid/paircare/paircare/d15i5n3` | `ex256d15i5n3.aig` |
| 16 | 142 | `seed11/hybrid/paircare/paircare/d16i6n2` | `ex256d16i6n2.aig` |
| 18 | 140 | `seed11/hybrid/fuse/fuse/slack18` | `ex256_slack18.aig` |
| 19 | 137 | `seed11/hybrid/fuse/fuse/tight19` | `ex256_tight19.aig` |
| 20 | 136 | `seed9/hybrid/wire/wire/d20n137l20i0` | `ex256_7_20_0.aig` |

### ex257

score 88.73 · VBS depths 11 · covered 11 · front steps 11 · min depth 13 (3551 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3551 | `seed11/hybrid/fuse/fuse/slack13` | `ex257_slack13.aig` |
| 14 | 1491 | `seed11/hybrid/finalcare/finalcare/d14i1n0` | `ex257d14i1n0.aig` |
| 15 | 260 | `seed11/hybrid/exchange/exchange/slack15` | `ex257_slack15.aig` |
| 16 | 243 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 237 | `seed11/hybrid/care/care/d17i4n1` | `ex257_d17i4n1.aig` |
| 18 | 233 | `seed11/hybrid/care/care/d18i5n1` | `ex257_d18i5n1.aig` |
| 19 | 227 | `seed11/hybrid/paircare/paircare/d19i6n0` | `ex257d19i6n0.aig` |
| 20 | 225 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 224 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 221 | `seed11/hybrid/exchange/exchange/slack22` | `ex257_slack22.aig` |
| 23 | 219 | `seed11/hybrid/exchange/exchange/slack23` | `ex257_slack23.aig` |

### ex258

score 91.80 · VBS depths 15 · covered 15 · front steps 13 · min depth 15 (10657 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10657 | `seed9/hybrid/recover/recover/L15` | `ex258_L15.aig` |
| 16 | 4957 | `seed11/hybrid/fuse/fuse/slack16` | `ex258_slack16.aig` |
| 17 | 368 | `seed7/gpu/sub/sub/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 351 | `gpu-smooth-plus/L19/dmin_sweep` | `dmin_sweep.aig` |
| 19 | 344 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d19_polish` | `d19_polish.aig` |
| 20 | 339 | `seed10/hybrid/splice/splice/fast21` | `ex258_fast21.aig` |
| 21 | 330 | `seed7/gpu/sub/sub/L17/d21_polish` | `d21_polish.aig` |
| 22 | 325 | `seed11/hybrid/finalcare/finalcare/d22i7n1` | `ex258d22i7n1.aig` |
| 23 | 321 | `seed11/hybrid/care/care/d23i8n2` | `ex258_d23i8n2.aig` |
| 24 | 319 | `seed11/hybrid/care/care/d24i9n2` | `ex258_d24i9n2.aig` |
| 25 | 318 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |
| 26 | 316 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 314 | `seed10/hybrid/splice/splice/slack27` | `ex258_slack27.aig` |

### ex259

score 100.71 · VBS depths 14 · covered 14 · front steps 14 · min depth 17 (43197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43197 | `seed7/hybrid/wide/remap/L17` | `ex259_l17.aig` |
| 18 | 11236 | `seed9/gpu/recover/recover/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 480 | `seed11/hybrid/finalcare/finalcare/d19i2n0` | `ex259d19i2n0.aig` |
| 20 | 471 | `seed11/hybrid/finalcare/finalcare/d20i3n1` | `ex259d20i3n1.aig` |
| 21 | 459 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 450 | `seed11/hybrid/care/care/d22i5n0` | `ex259_d22i5n0.aig` |
| 23 | 439 | `seed11/hybrid/care/care/d23i6n0` | `ex259_d23i6n0.aig` |
| 24 | 438 | `gpu-smooth-plus/L24/plus0_sweep` | `plus0_sweep.aig` |
| 25 | 435 | `seed10/hybrid/splice/splice/tight25` | `ex259_tight25.aig` |
| 26 | 432 | `seed11/hybrid/finalcare/finalcare/d26i9n1` | `ex259d26i9n1.aig` |
| 27 | 431 | `seed10/hybrid/splice/splice/tight27` | `ex259_tight27.aig` |
| 29 | 426 | `seed10/hybrid/splice/splice/tight29` | `ex259_tight29.aig` |
| 30 | 424 | `seed11/hybrid/care/care/d30i12n1` | `ex259_d30i12n1.aig` |
| 31 | 423 | `seed11/hybrid/exchange/exchange/slack31` | `ex259_slack31.aig` |

### ex260

score 87.40 · VBS depths 5 · covered 5 · front steps 4 · min depth 8 (99 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 99 | `seed11/hybrid/finalcare/finalcare/d8i0n3` | `ex260d8i0n3.aig` |
| 9 | 75 | `seed10/hybrid/splice/splice/fast10` | `ex260_fast10.aig` |
| 10 | 74 | `seed10/hybrid/splice/splice/slack10` | `ex260_slack10.aig` |
| 12 | 73 | `seed10/hybrid/splice/splice/tight13` | `ex260_tight13.aig` |

### ex261

score 105.08 · VBS depths 13 · covered 13 · front steps 10 · min depth 10 (445 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 445 | `seed11/hybrid/refine/refine/p1c0` | `ex261_care0.aig` |
| 11 | 305 | `seed11/hybrid/finalcare/finalcare/d11i1n5` | `ex261d11i1n5.aig` |
| 12 | 205 | `seed11/hybrid/paircare/paircare/d12i2n0` | `ex261d12i2n0.aig` |
| 13 | 162 | `seed9/hybrid/wire/wire/d13n163l13i0` | `ex261_2_13_0.aig` |
| 14 | 153 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 15 | 150 | `seed10/hybrid/splice/splice/tight15` | `ex261_tight15.aig` |
| 16 | 145 | `seed9/hybrid/wire/wire/d16n146l16i0` | `ex261_4_16_0.aig` |
| 17 | 143 | `seed8/gpu/critical/critical/L13/d19_sweep` | `d19_sweep.aig` |
| 19 | 137 | `seed9/gpu/wire/wire/d20n140l20i0/d19_polish` | `d19_polish.aig` |
| 20 | 136 | `seed9/gpu/wire/wire/d20n140l20i0/d20_polish` | `d20_polish.aig` |

### ex262

score 107.13 · VBS depths 15 · covered 15 · front steps 11 · min depth 13 (1004 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1004 | `seed11/hybrid/refine/refine/p1c0` | `ex262_care0.aig` |
| 14 | 1000 | `seed11/hybrid/cone-beam/cone-beam/w10-l14` | `ex262_beam10_l14.aig` |
| 15 | 623 | `seed11/hybrid/refine/refine/p1c1` | `ex262_care1.aig` |
| 16 | 246 | `seed11/hybrid/finalcare/finalcare/d16i2n0` | `ex262d16i2n0.aig` |
| 17 | 237 | `seed11/hybrid/care/care/d17i4n3` | `ex262_d17i4n3.aig` |
| 18 | 234 | `seed11/hybrid/fuse/fuse/slack18` | `ex262_slack18.aig` |
| 19 | 227 | `seed11/hybrid/finalcare/finalcare/d19i5n0` | `ex262d19i5n0.aig` |
| 20 | 225 | `seed11/hybrid/care/care/d20i7n3` | `ex262_d20i7n3.aig` |
| 21 | 224 | `seed11/hybrid/care/care/d21i8n3` | `ex262_d21i8n3.aig` |
| 22 | 222 | `seed11/hybrid/care/care/d22i9n1` | `ex262_d22i9n1.aig` |
| 23 | 220 | `seed11/hybrid/care/care/d23i10n1` | `ex262_d23i10n1.aig` |

### ex263

score 90.18 · VBS depths 17 · covered 17 · front steps 11 · min depth 15 (5056 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5056 | `seed11/hybrid/fuse/fuse/tight15` | `ex263_tight15.aig` |
| 16 | 2684 | `seed11/hybrid/fuse/fuse/tight16` | `ex263_tight16.aig` |
| 17 | 355 | `seed11/hybrid/refine/refine/p0c2` | `ex263_care2.aig` |
| 18 | 348 | `seed11/hybrid/care/care/d18i3n1` | `ex263_d18i3n1.aig` |
| 19 | 342 | `seed11/hybrid/care/care/d19i4n0` | `ex263_d19i4n0.aig` |
| 20 | 334 | `seed11/hybrid/care/care/d20i5n0` | `ex263_d20i5n0.aig` |
| 21 | 321 | `seed11/hybrid/finalcare/finalcare/d21i6n4` | `ex263d21i6n4.aig` |
| 23 | 319 | `seed11/hybrid/care/care/d23i8n2` | `ex263_d23i8n2.aig` |
| 25 | 317 | `seed11/hybrid/finalcare/finalcare/d25i8n0` | `ex263d25i8n0.aig` |
| 26 | 315 | `seed11/hybrid/care/care/d26i11n1` | `ex263_d26i11n1.aig` |
| 27 | 313 | `seed11/hybrid/care/care/d27i12n1` | `ex263_d27i12n1.aig` |

### ex264

score 88.43 · VBS depths 21 · covered 21 · front steps 12 · min depth 17 (24448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 24448 | `seed7/hybrid/wide/remap/L17` | `ex264_l17.aig` |
| 18 | 13562 | `seed7/hybrid/wide/remap/L18` | `ex264_l18.aig` |
| 19 | 476 | `seed11/hybrid/care/care/d19i2n2` | `ex264_d19i2n2.aig` |
| 20 | 459 | `seed11/hybrid/care/care/d20i3n0` | `ex264_d20i3n0.aig` |
| 21 | 449 | `seed11/hybrid/care/care/d21i4n1` | `ex264_d21i4n1.aig` |
| 22 | 442 | `seed11/hybrid/care/care/d22i5n1` | `ex264_d22i5n1.aig` |
| 23 | 441 | `seed11/hybrid/care/care/d23i6n1` | `ex264_d23i6n1.aig` |
| 24 | 433 | `seed11/hybrid/fuse/fuse/slack24` | `ex264_slack24.aig` |
| 26 | 429 | `seed11/hybrid/care/care/d26i9n1` | `ex264_d26i9n1.aig` |
| 28 | 428 | `seed11/hybrid/care/care/d28i10n1` | `ex264_d28i10n1.aig` |
| 30 | 424 | `seed11/hybrid/fuse/fuse/slack30` | `ex264_slack30.aig` |
| 31 | 422 | `seed11/hybrid/care/care/d31i12n1` | `ex264_d31i12n1.aig` |

### ex265

score 91.33 · VBS depths 6 · covered 6 · front steps 4 · min depth 6 (58 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 58 | `seed11/hybrid/refine/refine/p0fast6` | `ex265_fast6.aig` |
| 7 | 42 | `seed9/gpu/wire/wire/d8n43l8i0/d10_polish` | `d10_polish.aig` |
| 12 | 40 | `seed9/hybrid/wire/wire/d11n42l13i2` | `ex265_2_13_2.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 85.67 · VBS depths 12 · covered 12 · front steps 12 · min depth 8 (157 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 157 | `seed11/hybrid/finalcare/finalcare/d8i0n0` | `ex266d8i0n0.aig` |
| 9 | 102 | `seed11/hybrid/fuse/fuse/slack9` | `ex266_slack9.aig` |
| 10 | 100 | `seed9/gpu/wire/wire/d9n115l11i1/dmin_polish` | `dmin_polish.aig` |
| 12 | 95 | `seed11/hybrid/care/care/d12i2n0` | `ex266_d12i2n0.aig` |
| 13 | 91 | `seed11/hybrid/paircare/paircare/d13i4n2` | `ex266d13i4n2.aig` |
| 15 | 88 | `seed9/hybrid/wire/wire/d13n103l15i1` | `ex266_2_15_1.aig` |
| 17 | 86 | `seed11/hybrid/paircare/paircare/d17i6n1` | `ex266d17i6n1.aig` |
| 18 | 83 | `seed9/hybrid/wire/wire/d18n85l18i0` | `ex266_5_18_0.aig` |
| 19 | 81 | `seed10/hybrid/splice/splice/fast20` | `ex266_fast20.aig` |
| 20 | 79 | `seed9/hybrid/wire/wire/d18n85l20i1` | `ex266_5_20_1.aig` |
| 21 | 78 | `seed10/hybrid/splice/splice/fast22` | `ex266_fast22.aig` |
| 23 | 76 | `fam/gpu3/gpu3/L5/d23_sweep` | `d23_sweep.aig` |

### ex267

score 88.71 · VBS depths 21 · covered 21 · front steps 23 · min depth 10 (338 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 338 | `seed11/hybrid/care/care/d10i0n3` | `ex267_d10i0n3.aig` |
| 11 | 283 | `seed11/hybrid/paircare/paircare/d11i1n2` | `ex267d11i1n2.aig` |
| 12 | 219 | `seed11/hybrid/fuse/fuse/slack12` | `ex267_slack12.aig` |
| 13 | 212 | `seed11/hybrid/finalcare/finalcare/d13i3n1` | `ex267d13i3n1.aig` |
| 15 | 182 | `seed11/hybrid/refine/refine/p0slack15` | `ex267_slack15.aig` |
| 16 | 177 | `seed11/hybrid/fuse/fuse/tight16` | `ex267_tight16.aig` |
| 17 | 168 | `seed11/hybrid/paircare/paircare/d17i6n2` | `ex267d17i6n2.aig` |
| 18 | 163 | `seed11/hybrid/care/care/d18i7n2` | `ex267_d18i7n2.aig` |
| 19 | 160 | `seed11/hybrid/finalcare/finalcare/d19i8n4` | `ex267d19i8n4.aig` |
| 20 | 156 | `seed11/hybrid/fuse/fuse/slack20` | `ex267_slack20.aig` |
| 22 | 155 | `seed11/hybrid/care/care/d22i11n4` | `ex267_d22i11n4.aig` |
| 24 | 153 | `seed11/hybrid/care/care/d24i13n0` | `ex267_d24i13n0.aig` |
| 27 | 138 | `seed11/hybrid/refine/refine/p0slack27` | `ex267_slack27.aig` |
| 28 | 136 | `seed10/hybrid/splice/splice/fast29` | `ex267_fast29.aig` |
| 29 | 134 | `seed10/hybrid/splice/splice/tight29` | `ex267_tight29.aig` |
| 30 | 133 | `seed10/hybrid/splice/splice/fast31` | `ex267_fast31.aig` |
| 31 | 128 | `seed10/hybrid/splice/splice/fast32` | `ex267_fast32.aig` |
| 32 | 126 | `seed10/hybrid/splice/splice/fast33` | `ex267_fast33.aig` |
| 33 | 125 | `seed10/hybrid/splice/splice/fast34` | `ex267_fast34.aig` |
| 34 | 124 | `fam/gpu4/s0/d34_polish` | `d34_polish.aig` |
| 35 | 121 | `seed10/hybrid/splice/splice/fast36` | `ex267_fast36.aig` |
| 36 | 120 | `seed10/hybrid/splice/splice/tight36` | `ex267_tight36.aig` |
| 38 | 119 | `fam/gpu4/s0/d43_polish` | `d43_polish.aig` |

### ex268

score 91.47 · VBS depths 30 · covered 30 · front steps 27 · min depth 12 (598 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 598 | `seed11/hybrid/refine/refine/p1c0` | `ex268_care0.aig` |
| 13 | 584 | `seed11/hybrid/finalcare/finalcare/d13i1n1` | `ex268d13i1n1.aig` |
| 15 | 360 | `seed11/hybrid/refine/refine/p1slack15` | `ex268_slack15.aig` |
| 16 | 350 | `seed11/hybrid/finalcare/finalcare/d16i3n2` | `ex268d16i3n2.aig` |
| 17 | 338 | `seed11/hybrid/refine/refine/p1c4` | `ex268_care4.aig` |
| 18 | 336 | `seed11/hybrid/refine/refine/p0slack18` | `ex268_slack18.aig` |
| 19 | 332 | `seed11/hybrid/finalcare/finalcare/d19i5n4` | `ex268d19i5n4.aig` |
| 21 | 290 | `seed11/hybrid/finalcare/finalcare/d21i6n3` | `ex268d21i6n3.aig` |
| 22 | 272 | `seed11/hybrid/fuse/fuse/tight22` | `ex268_tight22.aig` |
| 23 | 262 | `seed11/hybrid/paircare/paircare/d23i9n3` | `ex268d23i9n3.aig` |
| 25 | 246 | `seed11/hybrid/refine/refine/p1slack25` | `ex268_slack25.aig` |
| 29 | 235 | `seed11/hybrid/finalcare/finalcare/d29i11n1` | `ex268d29i11n1.aig` |
| 35 | 224 | `seed11/hybrid/paircare/paircare/d35i13n1` | `ex268d35i13n1.aig` |
| 36 | 215 | `seed11/hybrid/care/care/d36i17n2` | `ex268_d36i17n2.aig` |
| 37 | 205 | `seed10/hybrid/splice/splice/fast38` | `ex268_fast38.aig` |
| 38 | 203 | `seed11/hybrid/fuse/fuse/tight38` | `ex268_tight38.aig` |
| 39 | 202 | `seed11/hybrid/care/care/d39i20n3` | `ex268_d39i20n3.aig` |
| 43 | 184 | `seed10/hybrid/splice/splice/fast44` | `ex268_fast44.aig` |
| 44 | 182 | `seed10/hybrid/splice/splice/fast45` | `ex268_fast45.aig` |
| 45 | 180 | `seed11/hybrid/fuse/fuse/tight45` | `ex268_tight45.aig` |
| 48 | 175 | `seed11/hybrid/fuse/fuse/tight48` | `ex268_tight48.aig` |
| 49 | 174 | `seed11/hybrid/paircare/paircare/d49i22n0` | `ex268d49i22n0.aig` |
| 50 | 172 | `seed11/hybrid/fuse/fuse/tight50` | `ex268_tight50.aig` |
| 51 | 171 | `seed11/hybrid/fuse/fuse/tight51` | `ex268_tight51.aig` |
| 54 | 170 | `seed11/hybrid/fuse/fuse/tight54` | `ex268_tight54.aig` |
| 55 | 169 | `seed11/hybrid/fuse/fuse/tight55` | `ex268_tight55.aig` |
| 56 | 168 | `seed11/hybrid/paircare/paircare/d56i27n0` | `ex268d56i27n0.aig` |

### ex269

score 102.34 · VBS depths 50 · covered 50 · front steps 30 · min depth 14 (1462 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1462 | `seed11/hybrid/refine/refine/p1fast14` | `ex269_fast14.aig` |
| 15 | 1379 | `seed11/hybrid/refine/refine/p0slack15` | `ex269_slack15.aig` |
| 16 | 1356 | `seed11/hybrid/refine/refine/p0fast16` | `ex269_fast16.aig` |
| 17 | 1354 | `seed11/hybrid/refine/refine/p0slack16` | `ex269_slack16.aig` |
| 19 | 539 | `seed11/hybrid/refine/refine/p1c4` | `ex269_care4.aig` |
| 21 | 505 | `seed11/hybrid/finalcare/finalcare/d21i4n0` | `ex269d21i4n0.aig` |
| 22 | 502 | `seed11/hybrid/finalcare/finalcare/d22i5n0` | `ex269d22i5n0.aig` |
| 25 | 377 | `seed11/hybrid/finalcare/finalcare/d25i6n4` | `ex269d25i6n4.aig` |
| 27 | 359 | `seed11/hybrid/refine/refine/p0slack27` | `ex269_slack27.aig` |
| 29 | 344 | `seed11/hybrid/paircare/paircare/d29i9n2` | `ex269d29i9n2.aig` |
| 32 | 339 | `seed11/hybrid/refine/refine/p1slack32` | `ex269_slack32.aig` |
| 33 | 336 | `seed11/hybrid/refine/refine/p0c11` | `ex269_care11.aig` |
| 34 | 326 | `seed11/hybrid/refine/refine/p1slack34` | `ex269_slack34.aig` |
| 36 | 312 | `seed11/hybrid/finalcare/finalcare/d36i12n3` | `ex269d36i12n3.aig` |
| 47 | 303 | `seed11/hybrid/fuse/fuse/fast52` | `ex269_fast52.aig` |
| 50 | 287 | `seed11/hybrid/fuse/fuse/slack50` | `ex269_slack50.aig` |
| 51 | 274 | `seed11/hybrid/refine/refine/p0slack51` | `ex269_slack51.aig` |
| 56 | 268 | `seed11/hybrid/cone-beam/cone-beam/w10-l56` | `ex269_beam10_l56.aig` |
| 57 | 267 | `seed11/hybrid/refine/refine/p0slack57` | `ex269_slack57.aig` |
| 58 | 262 | `seed11/hybrid/fuse/fuse/slack58` | `ex269_slack58.aig` |
| 60 | 258 | `seed11/hybrid/fuse/fuse/slack60` | `ex269_slack60.aig` |
| 63 | 248 | `seed11/hybrid/finalcare/finalcare/d63i23n0` | `ex269d63i23n0.aig` |
| 64 | 246 | `seed11/hybrid/refine/refine/p0slack64` | `ex269_slack64.aig` |
| 68 | 245 | `seed11/hybrid/care/care/d68i38n3` | `ex269_d68i38n3.aig` |
| 69 | 242 | `seed11/hybrid/fuse/fuse/slack69` | `ex269_slack69.aig` |
| 70 | 241 | `seed11/hybrid/fuse/fuse/slack70` | `ex269_slack70.aig` |
| 71 | 238 | `seed11/hybrid/fuse/fuse/slack71` | `ex269_slack71.aig` |
| 72 | 236 | `seed11/hybrid/care/care/d72i42n2` | `ex269_d72i42n2.aig` |
| 73 | 235 | `seed11/hybrid/care/care/d73i43n2` | `ex269_d73i43n2.aig` |
| 75 | 234 | `seed11/hybrid/care/care/d75i45n3` | `ex269_d75i45n3.aig` |

### ex270

score 89.62 · VBS depths 13 · covered 13 · front steps 7 · min depth 8 (376 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 376 | `seed11/hybrid/refine/refine/p0fast8` | `ex270_fast8.aig` |
| 9 | 292 | `seed11/hybrid/refine/refine/p0c1` | `ex270_care1.aig` |
| 10 | 226 | `seed11/hybrid/care/care/d10i2n3` | `ex270_d10i2n3.aig` |
| 11 | 199 | `seed11/hybrid/finalcare/finalcare/d11i3n1` | `ex270d11i3n1.aig` |
| 12 | 184 | `seed11/hybrid/finalcare/finalcare/d12i4n0` | `ex270d12i4n0.aig` |
| 13 | 171 | `seed11/hybrid/fuse/fuse/slack13` | `ex270_slack13.aig` |
| 14 | 167 | `seed11/hybrid/fuse/fuse/slack14` | `ex270_slack14.aig` |

### ex271

score 97.23 · VBS depths 30 · covered 30 · front steps 9 · min depth 11 (1063 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1063 | `seed11/hybrid/refine/refine/p1c0` | `ex271_care0.aig` |
| 12 | 856 | `seed11/hybrid/refine/refine/p0slack12` | `ex271_slack12.aig` |
| 13 | 721 | `seed11/hybrid/refine/refine/p1c2` | `ex271_care2.aig` |
| 14 | 586 | `seed11/hybrid/refine/refine/p1c3` | `ex271_care3.aig` |
| 15 | 326 | `seed11/hybrid/finalcare/finalcare/d15i4n3` | `ex271d15i4n3.aig` |
| 16 | 311 | `seed11/hybrid/finalcare/finalcare/d16i5n0` | `ex271d16i5n0.aig` |
| 30 | 308 | `seed11/hybrid/finalcare/finalcare/d30i6n0` | `ex271d30i6n0.aig` |
| 31 | 306 | `seed11/hybrid/finalcare/finalcare/d31i7n0` | `ex271d31i7n0.aig` |
| 32 | 305 | `seed10/hybrid/graft/graft/tight32` | `ex271_tight32.aig` |

### ex272

score 112.36 · VBS depths 22 · covered 22 · front steps 19 · min depth 13 (3127 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3127 | `seed11/hybrid/fuse/fuse/tight13` | `ex272_tight13.aig` |
| 14 | 2668 | `seed11/hybrid/refine/refine/p0slack14` | `ex272_slack14.aig` |
| 15 | 2134 | `seed11/hybrid/refine/refine/p0slack15` | `ex272_slack15.aig` |
| 16 | 1664 | `seed11/hybrid/refine/refine/p0slack16` | `ex272_slack16.aig` |
| 17 | 511 | `seed11/hybrid/refine/refine/p1slack17` | `ex272_slack17.aig` |
| 22 | 503 | `seed11/hybrid/paircare/paircare/d22i7n0` | `ex272d22i7n0.aig` |
| 24 | 497 | `seed11/hybrid/fuse/fuse/tight24` | `ex272_tight24.aig` |
| 25 | 491 | `seed11/hybrid/care/care/d25i10n0` | `ex272_d25i10n0.aig` |
| 27 | 486 | `seed11/hybrid/care/care/d27i11n2` | `ex272_d27i11n2.aig` |
| 28 | 483 | `seed11/hybrid/finalcare/finalcare/d28i10n1` | `ex272d28i10n1.aig` |
| 30 | 482 | `seed11/hybrid/care/care/d30i13n0` | `ex272_d30i13n0.aig` |
| 31 | 479 | `seed11/hybrid/care/care/d31i14n2` | `ex272_d31i14n2.aig` |
| 33 | 477 | `seed11/hybrid/finalcare/finalcare/d33i13n1` | `ex272d33i13n1.aig` |
| 34 | 476 | `seed11/hybrid/care/care/d34i17n2` | `ex272_d34i17n2.aig` |
| 35 | 473 | `seed11/hybrid/care/care/d35i18n2` | `ex272_d35i18n2.aig` |
| 36 | 472 | `seed11/hybrid/care/care/d36i19n0` | `ex272_d36i19n0.aig` |
| 37 | 470 | `seed11/hybrid/fuse/fuse/tight37` | `ex272_tight37.aig` |
| 39 | 468 | `seed11/hybrid/care/care/d39i21n0` | `ex272_d39i21n0.aig` |
| 40 | 465 | `seed11/hybrid/fuse/fuse/tight40` | `ex272_tight40.aig` |

### ex273

score 105.13 · VBS depths 23 · covered 23 · front steps 26 · min depth 15 (9964 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9964 | `seed11/hybrid/remap/remap/L15` | `ex273_l15.aig` |
| 16 | 8531 | `seed11/hybrid/remap/remap/L16` | `ex273_l16.aig` |
| 17 | 6899 | `seed11/hybrid/fuse/fuse/tight17` | `ex273_tight17.aig` |
| 18 | 3903 | `seed11/hybrid/refine/refine/p0slack18` | `ex273_slack18.aig` |
| 19 | 736 | `seed11/hybrid/refine/refine/p0slack19` | `ex273_slack19.aig` |
| 20 | 727 | `seed11/hybrid/refine/refine/p0c5` | `ex273_care5.aig` |
| 23 | 726 | `seed11/hybrid/care/care/d23i7n0` | `ex273_d23i7n0.aig` |
| 24 | 713 | `seed11/hybrid/care/care/d24i8n0` | `ex273_d24i8n0.aig` |
| 25 | 701 | `seed11/hybrid/care/care/d25i9n0` | `ex273_d25i9n0.aig` |
| 26 | 698 | `seed11/hybrid/care/care/d26i10n0` | `ex273_d26i10n0.aig` |
| 27 | 695 | `seed11/hybrid/fuse/fuse/tight27` | `ex273_tight27.aig` |
| 28 | 692 | `seed11/hybrid/fuse/fuse/slack28` | `ex273_slack28.aig` |
| 29 | 689 | `seed11/hybrid/fuse/fuse/tight29` | `ex273_tight29.aig` |
| 31 | 687 | `seed10/hybrid/graft/graft/fast32` | `ex273_fast32.aig` |
| 32 | 683 | `seed11/hybrid/finalcare/finalcare/d32i14n1` | `ex273d32i14n1.aig` |
| 34 | 681 | `seed11/hybrid/finalcare/finalcare/d34i15n1` | `ex273d34i15n1.aig` |
| 36 | 679 | `gpu-smooth-plus/L31/plus5_polish` | `plus5_polish.aig` |
| 37 | 677 | `seed11/hybrid/care/care/d37i20n1` | `ex273_d37i20n1.aig` |
| 38 | 675 | `seed11/hybrid/fuse/fuse/tight38` | `ex273_tight38.aig` |
| 39 | 674 | `seed11/hybrid/care/care/d39i22n0` | `ex273_d39i22n0.aig` |
| 40 | 672 | `seed10/hybrid/graft/graft/fast41` | `ex273_fast41.aig` |
| 41 | 670 | `seed10/hybrid/graft/graft/tight41` | `ex273_tight41.aig` |
| 42 | 667 | `seed11/hybrid/finalcare/finalcare/d42i23n1` | `ex273d42i23n1.aig` |
| 44 | 665 | `seed11/hybrid/fuse/fuse/tight44` | `ex273_tight44.aig` |
| 47 | 659 | `seed11/hybrid/care/care/d47i27n0` | `ex273_d47i27n0.aig` |
| 48 | 657 | `seed11/hybrid/care/care/d48i28n0` | `ex273_d48i28n0.aig` |

### ex274

score 107.97 · VBS depths 29 · covered 29 · front steps 27 · min depth 17 (32983 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 32983 | `seed10/gpu/sqmix/sqmix/L17+abc/dmin_polish` | `dmin_polish.aig` |
| 18 | 25854 | `seed11/hybrid/remap/remap/L18` | `ex274_l18.aig` |
| 19 | 17517 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex274_beam20_l19.aig` |
| 20 | 1067 | `seed11/hybrid/refine/refine/p1c3` | `ex274_care3.aig` |
| 21 | 1033 | `seed11/hybrid/finalcare/finalcare/d21i4n0` | `ex274d21i4n0.aig` |
| 22 | 1019 | `seed11/hybrid/refine/refine/p0slack22` | `ex274_slack22.aig` |
| 23 | 978 | `seed11/hybrid/care/care/d23i6n0` | `ex274_d23i6n0.aig` |
| 24 | 969 | `seed11/hybrid/paircare/paircare/d24i7n0` | `ex274d24i7n0.aig` |
| 25 | 959 | `seed11/hybrid/paircare/paircare/d25i8n0` | `ex274d25i8n0.aig` |
| 26 | 952 | `seed10/hybrid/graft/graft/tight26` | `ex274_tight26.aig` |
| 27 | 947 | `seed11/hybrid/care/care/d27i10n0` | `ex274_d27i10n0.aig` |
| 28 | 937 | `seed11/hybrid/fuse/fuse/slack28` | `ex274_slack28.aig` |
| 30 | 931 | `seed11/hybrid/care/care/d30i12n0` | `ex274_d30i12n0.aig` |
| 32 | 926 | `seed11/hybrid/refine/refine/p0slack32` | `ex274_slack32.aig` |
| 33 | 921 | `seed11/hybrid/refine/refine/p0slack33` | `ex274_slack33.aig` |
| 34 | 920 | `seed11/hybrid/refine/refine/p0slack34` | `ex274_slack34.aig` |
| 35 | 916 | `seed11/hybrid/refine/refine/p0slack35` | `ex274_slack35.aig` |
| 37 | 914 | `seed11/hybrid/care/care/d37i16n0` | `ex274_d37i16n0.aig` |
| 40 | 909 | `seed11/hybrid/paircare/paircare/d40i17n0` | `ex274d40i17n0.aig` |
| 43 | 904 | `seed11/hybrid/fuse/fuse/slack43` | `ex274_slack43.aig` |
| 44 | 902 | `seed11/hybrid/care/care/d44i20n0` | `ex274_d44i20n0.aig` |
| 51 | 896 | `seed11/hybrid/care/care/d51i21n0` | `ex274_d51i21n0.aig` |
| 52 | 894 | `seed11/hybrid/care/care/d52i22n0` | `ex274_d52i22n0.aig` |
| 53 | 892 | `seed11/hybrid/care/care/d53i23n0` | `ex274_d53i23n0.aig` |
| 54 | 890 | `seed11/hybrid/care/care/d54i24n0` | `ex274_d54i24n0.aig` |
| 55 | 884 | `seed11/hybrid/care/care/d55i25n0` | `ex274_d55i25n0.aig` |
| 56 | 881 | `seed11/hybrid/care/care/d56i26n0` | `ex274_d56i26n0.aig` |

### ex275

score 94.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (35 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 35 | `seed9/gpu/wire/wire/d6n36l6i0/d7_sweep` | `d7_sweep.aig` |
| 7 | 34 | `fam/sweep4/ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7` | `ex275_ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7.aig` |

### ex276

score 81.89 · VBS depths 9 · covered 9 · front steps 6 · min depth 8 (91 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 91 | `seed11/hybrid/care/care/d8i0n2` | `ex276_d8i0n2.aig` |
| 9 | 76 | `seed9/gpu/wire/wire/d9n82l9i0/dmin_polish` | `dmin_polish.aig` |
| 10 | 75 | `seed9/gpu/wire/wire/d9n82l9i0/d10_polish` | `d10_polish.aig` |
| 11 | 73 | `seed11/hybrid/fuse/fuse/tight11` | `ex276_tight11.aig` |
| 12 | 71 | `seed11/hybrid/care/care/d15i5n3` | `ex276_d15i5n3.aig` |
| 22 | 66 | `seed11/hybrid/finalcare/finalcare/d23i6n6` | `ex276d23i6n6.aig` |

### ex277

score 76.53 · VBS depths 19 · covered 19 · front steps 17 · min depth 10 (220 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 220 | `seed11/hybrid/finalcare/finalcare/d10i0n1` | `ex277d10i0n1.aig` |
| 11 | 203 | `seed11/hybrid/paircare/paircare/d11i1n1` | `ex277d11i1n1.aig` |
| 12 | 189 | `seed11/hybrid/care/care/d12i2n5` | `ex277_d12i2n5.aig` |
| 13 | 187 | `seed11/hybrid/refine/refine/p1c3` | `ex277_care3.aig` |
| 14 | 186 | `seed11/hybrid/care/care/d14i4n2` | `ex277_d14i4n2.aig` |
| 16 | 169 | `seed11/hybrid/care/care/d16i6n1` | `ex277_d16i6n1.aig` |
| 17 | 162 | `seed11/hybrid/care/care/d17i7n1` | `ex277_d17i7n1.aig` |
| 18 | 135 | `seed11/hybrid/refine/refine/p0slack18` | `ex277_slack18.aig` |
| 19 | 130 | `seed11/hybrid/finalcare/finalcare/d19i8n1` | `ex277d19i8n1.aig` |
| 23 | 127 | `seed11/hybrid/finalcare/finalcare/d23i9n0` | `ex277d23i9n0.aig` |
| 25 | 126 | `seed9/hybrid/wire/wire/d25n127l25i0` | `ex277_14_25_0.aig` |
| 26 | 123 | `seed10/hybrid/splice/splice/fast27` | `ex277_fast27.aig` |
| 27 | 119 | `seed10/hybrid/splice/splice/tight27` | `ex277_tight27.aig` |
| 29 | 117 | `seed11/hybrid/finalcare/finalcare/d29i13n2` | `ex277d29i13n2.aig` |
| 31 | 113 | `seed11/hybrid/refine/refine/p0c14` | `ex277_care14.aig` |
| 32 | 110 | `seed11/hybrid/refine/refine/p1slack32` | `ex277_slack32.aig` |
| 33 | 109 | `seed11/hybrid/refine/refine/p0c16` | `ex277_care16.aig` |

### ex278

score 81.93 · VBS depths 27 · covered 27 · front steps 23 · min depth 11 (592 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 592 | `seed11/hybrid/refine/refine/p1c0` | `ex278_care0.aig` |
| 12 | 429 | `seed11/hybrid/paircare/paircare/d12i1n0` | `ex278d12i1n0.aig` |
| 13 | 419 | `seed11/hybrid/finalcare/finalcare/d13i2n0` | `ex278d13i2n0.aig` |
| 14 | 414 | `seed11/hybrid/fuse/fuse/tight14` | `ex278_tight14.aig` |
| 17 | 321 | `seed11/hybrid/finalcare/finalcare/d17i4n0` | `ex278d17i4n0.aig` |
| 18 | 301 | `seed11/hybrid/fuse/fuse/tight18` | `ex278_tight18.aig` |
| 19 | 290 | `seed11/hybrid/paircare/paircare/d19i6n2` | `ex278d19i6n2.aig` |
| 20 | 288 | `seed11/hybrid/finalcare/finalcare/d20i7n0` | `ex278d20i7n0.aig` |
| 21 | 257 | `seed11/hybrid/refine/refine/p1c8` | `ex278_care8.aig` |
| 26 | 254 | `seed11/hybrid/fuse/fuse/fast27` | `ex278_fast27.aig` |
| 27 | 253 | `seed11/hybrid/paircare/paircare/d27i10n3` | `ex278d27i10n3.aig` |
| 30 | 238 | `seed11/hybrid/finalcare/finalcare/d30i12n2` | `ex278d30i12n2.aig` |
| 32 | 210 | `seed11/hybrid/fuse/fuse/slack32` | `ex278_slack32.aig` |
| 34 | 202 | `seed11/hybrid/finalcare/finalcare/d34i14n1` | `ex278d34i14n1.aig` |
| 35 | 187 | `seed11/hybrid/care/care/d35i14n2` | `ex278_d35i14n2.aig` |
| 36 | 183 | `seed11/hybrid/care/care/d36i15n1` | `ex278_d36i15n1.aig` |
| 37 | 179 | `seed11/hybrid/care/care/d37i16n1` | `ex278_d37i16n1.aig` |
| 38 | 176 | `seed11/hybrid/care/care/d38i17n2` | `ex278_d38i17n2.aig` |
| 39 | 174 | `seed11/hybrid/care/care/d39i18n2` | `ex278_d39i18n2.aig` |
| 41 | 172 | `seed11/hybrid/care/care/d41i19n1` | `ex278_d41i19n1.aig` |
| 43 | 170 | `seed11/hybrid/care/care/d43i20n1` | `ex278_d43i20n1.aig` |
| 45 | 168 | `seed11/hybrid/refine/refine/p0fast49` | `ex278_fast49.aig` |
| 49 | 166 | `seed11/hybrid/fuse/fuse/tight51` | `ex278_tight51.aig` |

### ex279

score 87.41 · VBS depths 39 · covered 39 · front steps 33 · min depth 13 (911 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 911 | `seed11/hybrid/refine/refine/p1c0` | `ex279_care0.aig` |
| 14 | 879 | `seed11/hybrid/finalcare/finalcare/d14i1n0` | `ex279d14i1n0.aig` |
| 15 | 862 | `seed11/hybrid/finalcare/finalcare/d15i2n1` | `ex279d15i2n1.aig` |
| 16 | 860 | `seed11/hybrid/refine/refine/p0slack16` | `ex279_slack16.aig` |
| 20 | 488 | `seed11/hybrid/finalcare/finalcare/d20i4n1` | `ex279d20i4n1.aig` |
| 21 | 452 | `seed11/hybrid/refine/refine/p1slack21` | `ex279_slack21.aig` |
| 23 | 439 | `seed11/hybrid/refine/refine/p0slack23` | `ex279_slack23.aig` |
| 24 | 427 | `seed11/hybrid/refine/refine/p0slack24` | `ex279_slack24.aig` |
| 25 | 421 | `seed11/hybrid/finalcare/finalcare/d25i8n1` | `ex279d25i8n1.aig` |
| 27 | 355 | `seed11/hybrid/refine/refine/p1slack27` | `ex279_slack27.aig` |
| 28 | 353 | `seed11/hybrid/refine/refine/p0slack28` | `ex279_slack28.aig` |
| 29 | 347 | `seed11/hybrid/refine/refine/p0slack29` | `ex279_slack29.aig` |
| 31 | 340 | `seed11/hybrid/fuse/fuse/tight31` | `ex279_tight31.aig` |
| 34 | 326 | `seed11/hybrid/paircare/paircare/d34i12n3` | `ex279d34i12n3.aig` |
| 41 | 286 | `seed11/hybrid/refine/refine/p0slack41` | `ex279_slack41.aig` |
| 42 | 285 | `seed11/hybrid/finalcare/finalcare/d42i16n1` | `ex279d42i16n1.aig` |
| 43 | 282 | `seed11/hybrid/finalcare/finalcare/d43i17n1` | `ex279d43i17n1.aig` |
| 44 | 279 | `seed11/hybrid/finalcare/finalcare/d44i18n0` | `ex279d44i18n0.aig` |
| 46 | 275 | `seed11/hybrid/refine/refine/p1slack46` | `ex279_slack46.aig` |
| 47 | 273 | `seed11/hybrid/fuse/fuse/slack47` | `ex279_slack47.aig` |
| 48 | 266 | `seed11/hybrid/refine/refine/p1c20` | `ex279_care20.aig` |
| 49 | 263 | `seed11/hybrid/fuse/fuse/slack49` | `ex279_slack49.aig` |
| 50 | 257 | `seed11/hybrid/fuse/fuse/slack50` | `ex279_slack50.aig` |
| 52 | 252 | `seed11/hybrid/care/care/d52i29n2` | `ex279_d52i29n2.aig` |
| 53 | 251 | `seed11/hybrid/care/care/d53i30n2` | `ex279_d53i30n2.aig` |
| 54 | 247 | `seed11/hybrid/care/care/d54i31n1` | `ex279_d54i31n1.aig` |
| 55 | 244 | `seed11/hybrid/care/care/d55i32n2` | `ex279_d55i32n2.aig` |
| 56 | 243 | `seed11/hybrid/care/care/d56i33n3` | `ex279_d56i33n3.aig` |
| 57 | 241 | `seed11/hybrid/care/care/d57i34n1` | `ex279_d57i34n1.aig` |
| 59 | 239 | `seed11/hybrid/finalcare/finalcare/d59i30n2` | `ex279d59i30n2.aig` |
| 61 | 237 | `seed11/hybrid/refine/refine/p0slack61` | `ex279_slack61.aig` |
| 62 | 235 | `seed11/hybrid/finalcare/finalcare/d62i32n1` | `ex279d62i32n1.aig` |
| 64 | 232 | `seed11/hybrid/fuse/fuse/tight64` | `ex279_tight64.aig` |

### ex280

score 91.90 · VBS depths 10 · covered 10 · front steps 10 · min depth 12 (217 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 217 | `seed11/hybrid/refine/refine/p0fast12` | `ex280_fast12.aig` |
| 13 | 168 | `seed11/hybrid/refine/refine/p0fast13` | `ex280_fast13.aig` |
| 14 | 149 | `seed11/hybrid/refine/refine/p0slack14` | `ex280_slack14.aig` |
| 16 | 139 | `seed11/hybrid/fuse/fuse/tight16` | `ex280_tight16.aig` |
| 17 | 137 | `seed11/hybrid/fuse/fuse/tight17` | `ex280_tight17.aig` |
| 18 | 134 | `seed11/hybrid/fuse/fuse/slack18` | `ex280_slack18.aig` |
| 19 | 127 | `seed11/hybrid/fuse/fuse/tight19` | `ex280_tight19.aig` |
| 22 | 113 | `seed11/hybrid/fuse/fuse/tight22` | `ex280_tight22.aig` |
| 24 | 110 | `seed11/hybrid/fuse/fuse/tight24` | `ex280_tight24.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 88.17 · VBS depths 12 · covered 12 · front steps 13 · min depth 12 (264 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 264 | `seed11/hybrid/refine/refine/p0slack12` | `ex281_slack12.aig` |
| 13 | 241 | `seed11/hybrid/refine/refine/p0slack13` | `ex281_slack13.aig` |
| 14 | 191 | `seed11/hybrid/fuse/fuse/tight14` | `ex281_tight14.aig` |
| 16 | 168 | `seed11/hybrid/exchange/exchange/slack16` | `ex281_slack16.aig` |
| 17 | 162 | `seed11/hybrid/exchange/exchange/slack17` | `ex281_slack17.aig` |
| 18 | 161 | `seed11/hybrid/exchange/exchange/slack18` | `ex281_slack18.aig` |
| 19 | 155 | `seed11/hybrid/exchange/exchange/slack19` | `ex281_slack19.aig` |
| 20 | 151 | `seed11/hybrid/exchange/exchange/slack20` | `ex281_slack20.aig` |
| 22 | 139 | `seed11/hybrid/exchange/exchange/slack22` | `ex281_slack22.aig` |
| 23 | 131 | `seed11/hybrid/fuse/fuse/tight23` | `ex281_tight23.aig` |
| 24 | 125 | `seed11/hybrid/exchange/exchange/slack24` | `ex281_slack24.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 91.58 · VBS depths 12 · covered 12 · front steps 14 · min depth 12 (319 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 319 | `seed11/hybrid/refine/refine/p0slack12` | `ex282_slack12.aig` |
| 13 | 293 | `seed11/gpu/PalClique/PalClique/b13+abcdrw/dmin_polish` | `dmin_polish.aig` |
| 14 | 219 | `seed11/hybrid/exchange/exchange/slack14` | `ex282_slack14.aig` |
| 15 | 205 | `seed11/hybrid/exchange/exchange/slack15` | `ex282_slack15.aig` |
| 16 | 187 | `seed11/hybrid/fuse/fuse/tight16` | `ex282_tight16.aig` |
| 17 | 181 | `seed11/hybrid/fuse/fuse/slack17` | `ex282_slack17.aig` |
| 18 | 177 | `seed11/hybrid/fuse/fuse/tight18` | `ex282_tight18.aig` |
| 20 | 170 | `seed11/hybrid/fuse/fuse/slack20` | `ex282_slack20.aig` |
| 21 | 164 | `seed10/hybrid/splice/splice/slack21` | `ex282_slack21.aig` |
| 22 | 146 | `seed11/hybrid/exchange/exchange/slack22` | `ex282_slack22.aig` |
| 24 | 138 | `seed10/hybrid/splice/splice/slack24` | `ex282_slack24.aig` |
| 26 | 132 | `seed10/hybrid/splice/splice/slack26` | `ex282_slack26.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 88.09 · VBS depths 11 · covered 11 · front steps 14 · min depth 13 (321 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 321 | `seed11/hybrid/fuse/fuse/tight13` | `ex283_tight13.aig` |
| 14 | 262 | `seed11/hybrid/refine/refine/p0slack14` | `ex283_slack14.aig` |
| 16 | 215 | `seed11/hybrid/fuse/fuse/tight16` | `ex283_tight16.aig` |
| 17 | 209 | `seed11/hybrid/fuse/fuse/tight17` | `ex283_tight17.aig` |
| 18 | 201 | `seed11/hybrid/fuse/fuse/tight18` | `ex283_tight18.aig` |
| 19 | 191 | `seed11/hybrid/fuse/fuse/tight19` | `ex283_tight19.aig` |
| 20 | 178 | `seed11/hybrid/fuse/fuse/tight20` | `ex283_tight20.aig` |
| 22 | 171 | `seed11/hybrid/fuse/fuse/tight22` | `ex283_tight22.aig` |
| 24 | 162 | `seed11/hybrid/fuse/fuse/tight24` | `ex283_tight24.aig` |
| 26 | 159 | `seed11/hybrid/exchange/exchange/slack26` | `ex283_slack26.aig` |
| 27 | 154 | `seed10/hybrid/splice/splice/tight27` | `ex283_tight27.aig` |
| 28 | 150 | `seed10/hybrid/splice/splice/tight28` | `ex283_tight28.aig` |
| 30 | 142 | `seed10/hybrid/splice/splice/tight30` | `ex283_tight30.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 91.06 · VBS depths 17 · covered 17 · front steps 14 · min depth 13 (408 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 408 | `seed11/hybrid/fuse/fuse/tight13` | `ex284_tight13.aig` |
| 14 | 343 | `seed11/hybrid/finalcare/finalcare/d14i1n0` | `ex284d14i1n0.aig` |
| 16 | 244 | `seed11/hybrid/fuse/fuse/slack16` | `ex284_slack16.aig` |
| 17 | 237 | `seed11/hybrid/fuse/fuse/tight17` | `ex284_tight17.aig` |
| 18 | 199 | `seed11/hybrid/refine/refine/p0slack18` | `ex284_slack18.aig` |
| 20 | 187 | `seed11/hybrid/finalcare/finalcare/d20i5n0` | `ex284d20i5n0.aig` |
| 22 | 184 | `seed11/hybrid/finalcare/finalcare/d22i6n0` | `ex284d22i6n0.aig` |
| 24 | 178 | `seed11/hybrid/finalcare/finalcare/d24i7n0` | `ex284d24i7n0.aig` |
| 25 | 172 | `seed11/hybrid/exchange/exchange/slack25` | `ex284_slack25.aig` |
| 26 | 170 | `seed11/hybrid/exchange/exchange/slack26` | `ex284_slack26.aig` |
| 28 | 167 | `seed11/hybrid/refine/refine/p0slack28` | `ex284_slack28.aig` |
| 30 | 152 | `seed11/hybrid/exchange/exchange/slack30` | `ex284_slack30.aig` |
| 32 | 149 | `gpu-smooth-plus/L33/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 146 | `structured/pp_ripple_ripple_aoi+abca` | `ex284_pp_ripple_ripple_aoi+abca.aig` |

### ex285

score 88.50 · VBS depths 4 · covered 4 · front steps 5 · min depth 10 (205 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 205 | `seed9/gpu/recover/recover/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 187 | `seed11/hybrid/paircare/paircare/d11i1n0` | `ex285d11i1n0.aig` |
| 12 | 183 | `seed8/gpu/rescue/rescue/L10/d12_polish` | `d12_polish.aig` |
| 14 | 168 | `seed11/seed/wing/wing/d14` | `ex285_wing14.aig` |
| 16 | 166 | `seed11/hybrid/paircare/paircare/d16i4n2` | `ex285d16i4n2.aig` |

### ex286

score 90.00 · VBS depths 7 · covered 7 · front steps 4 · min depth 11 (270 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 270 | `seed11/abc/wing/wing/d12+abcg` | `ex286_wing12+abcg.aig` |
| 12 | 210 | `seed11/seed/wing/wing/d12` | `ex286_wing12.aig` |
| 13 | 202 | `seed11/hybrid/fuse/fuse/fast13` | `ex286_fast13.aig` |
| 14 | 186 | `seed11/seed/wing/wing/d14` | `ex286_wing14.aig` |

### ex287

score 91.50 · VBS depths 4 · covered 4 · front steps 5 · min depth 11 (256 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 256 | `seed11/hybrid/paircare/paircare/d11i0n3` | `ex287d11i0n3.aig` |
| 12 | 229 | `seed11/hybrid/fuse/fuse/tight12` | `ex287_tight12.aig` |
| 13 | 223 | `seed11/hybrid/paircare/paircare/d13i2n0` | `ex287d13i2n0.aig` |
| 14 | 210 | `seed11/seed/wing/wing/d14` | `ex287_wing14.aig` |
| 15 | 197 | `seed11/hybrid/exchange/exchange/slack15` | `ex287_slack15.aig` |

### ex288

score 95.33 · VBS depths 6 · covered 6 · front steps 4 · min depth 11 (328 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 328 | `seed11/abc/pola/pola/d11+abcr` | `ex288_pola11+abcr.aig` |
| 12 | 260 | `seed11/gpu/wing/wing/d12/d12_polish` | `d12_polish.aig` |
| 13 | 257 | `seed11/hybrid/fuse/fuse/fast14` | `ex288_fast14.aig` |
| 14 | 237 | `seed11/seed/wing/wing/d14` | `ex288_wing14.aig` |

### ex289

score 88.50 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (364 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 364 | `seed11/abc/wing/wing/d12+abcg` | `ex289_wing12+abcg.aig` |
| 12 | 292 | `seed11/seed/wing/wing/d12` | `ex289_wing12.aig` |
| 13 | 288 | `seed10/hybrid/splice/splice/fast14` | `ex289_fast14.aig` |
| 14 | 265 | `seed11/hybrid/exchange/exchange/fast14` | `ex289_fast14.aig` |

### ex290

score 561.75 · VBS depths 4 · covered 4 · front steps 3 · min depth 12 (574 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 574 | `seed11/hybrid/finalcare/finalcare/d12i0n1` | `ex290d12i0n1.aig` |
| 13 | 498 | `seed11/hybrid/paircare/paircare/d13i1n0` | `ex290d13i1n0.aig` |
| 14 | 496 | `seed11/hybrid/paircare/paircare/d14i2n0` | `ex290d14i2n0.aig` |

### ex291

score 813.50 · VBS depths 8 · covered 8 · front steps 5 · min depth 12 (731 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 731 | `seed11/hybrid/care/care/d12i0n0` | `ex291_d12i0n0.aig` |
| 13 | 594 | `fam/sweep4/ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13` | `ex291_ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13.aig` |
| 14 | 564 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 560 | `fam/sweep4/plus0_sweep_1ea775_T60-sweep4L15` | `ex291_plus0_sweep_1ea775_T60-sweep4L15.aig` |
| 16 | 559 | `gpu-smooth-plus/L20/plus0_sweep` | `plus0_sweep.aig` |

### ex292

score 956.33 · VBS depths 6 · covered 6 · front steps 4 · min depth 12 (776 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 776 | `seed10/abc/deep/deep/d12s1+abca` | `ex292d12s1.aig` |
| 13 | 642 | `seed9/gpu/phase/phase/0123m0+abcr/dmin_polish` | `dmin_polish.aig` |
| 14 | 602 | `gpu-smooth-vbs/L14/d14_sweep` | `d14_sweep.aig` |
| 15 | 599 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex293

score 1053.50 · VBS depths 2 · covered 2 · front steps 3 · min depth 12 (871 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 871 | `seed11/hybrid/refine/refine/p0c0` | `ex293_care0.aig` |
| 13 | 682 | `fam/gpu4/s1/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 639 | `seed6/gpu/barrel/barrelrev+abca/d14_polish` | `d14_polish.aig` |

### ex294

score 1255.91 · VBS depths 11 · covered 11 · front steps 4 · min depth 12 (934 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 934 | `seed11/hybrid/refine/refine/p0c0` | `ex294_care0.aig` |
| 13 | 736 | `seed11/hybrid/care/care/d13i1n1` | `ex294_d13i1n1.aig` |
| 14 | 685 | `fam/gpu4/s1/d14_sweep` | `d14_sweep.aig` |
| 16 | 681 | `seed11/hybrid/exchange/exchange/slack16` | `ex294_slack16.aig` |

### ex295

score 113.29 · VBS depths 49 · covered 49 · front steps 26 · min depth 13 (8910 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 8910 | `seed10/hybrid/graft/graft/tight13` | `ex295_tight13.aig` |
| 15 | 8595 | `seed10/hybrid/graft/graft/slack15` | `ex295_slack15.aig` |
| 16 | 8229 | `seed11/hybrid/exchange/exchange/slack16` | `ex295_slack16.aig` |
| 17 | 8194 | `seed11/hybrid/fuse/fuse/slack17` | `ex295_slack17.aig` |
| 18 | 8183 | `seed11/hybrid/fuse/fuse/tight19` | `ex295_tight19.aig` |
| 23 | 2554 | `seed11/hybrid/fuse/fuse/tight23` | `ex295_tight23.aig` |
| 24 | 2162 | `seed11/hybrid/refine/refine/p0slack24` | `ex295_slack24.aig` |
| 25 | 2130 | `seed11/hybrid/refine/refine/p0fast25` | `ex295_fast25.aig` |
| 30 | 2115 | `seed11/hybrid/fuse/fuse/tight31` | `ex295_tight31.aig` |
| 49 | 1721 | `seed11/hybrid/refine/refine/p0fast49` | `ex295_fast49.aig` |
| 50 | 1674 | `seed11/hybrid/refine/refine/p0slack50` | `ex295_slack50.aig` |
| 51 | 1601 | `seed11/hybrid/refine/refine/p0slack51` | `ex295_slack51.aig` |
| 52 | 1560 | `seed11/hybrid/finalcare/finalcare/d52i13n0` | `ex295d52i13n0.aig` |
| 53 | 1559 | `seed11/hybrid/finalcare/finalcare/d53i14n0` | `ex295d53i14n0.aig` |
| 55 | 1440 | `seed11/hybrid/finalcare/finalcare/d55i15n0` | `ex295d55i15n0.aig` |
| 56 | 1418 | `seed11/hybrid/refine/refine/p0slack56` | `ex295_slack56.aig` |
| 59 | 1380 | `seed11/hybrid/finalcare/finalcare/d59i17n0` | `ex295d59i17n0.aig` |
| 60 | 1341 | `seed11/hybrid/refine/refine/p0slack60` | `ex295_slack60.aig` |
| 61 | 1307 | `seed11/hybrid/refine/refine/p1slack61` | `ex295_slack61.aig` |
| 62 | 1276 | `seed11/hybrid/refine/refine/p0slack62` | `ex295_slack62.aig` |
| 63 | 1254 | `seed10/hybrid/splice/splice/slack63` | `ex295_slack63.aig` |
| 69 | 1242 | `seed11/hybrid/refine/refine/p0slack69` | `ex295_slack69.aig` |
| 70 | 1236 | `seed11/hybrid/refine/refine/p0slack70` | `ex295_slack70.aig` |
| 71 | 1191 | `seed11/hybrid/refine/refine/p1slack71` | `ex295_slack71.aig` |
| 72 | 1115 | `seed11/hybrid/refine/refine/p1slack72` | `ex295_slack72.aig` |
| 73 | 1098 | `seed11/hybrid/refine/refine/p1slack73` | `ex295_slack73.aig` |

### ex296

score 93.71 · VBS depths 7 · covered 7 · front steps 14 · min depth 14 (11511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11511 | `seed9/hybrid/cone-beam/cone-beam/w20-l14` | `ex296_beam20_l14.aig` |
| 15 | 6512 | `seed11/hybrid/fuse/fuse/slack15` | `ex296_slack15.aig` |
| 16 | 6500 | `seed11/hybrid/fuse/fuse/slack16` | `ex296_slack16.aig` |
| 19 | 6496 | `seed11/hybrid/fuse/fuse/slack21` | `ex296_slack21.aig` |
| 48 | 1320 | `seed11/hybrid/refine/refine/p0slack48` | `ex296_slack48.aig` |
| 49 | 1244 | `seed11/hybrid/refine/refine/p0slack49` | `ex296_slack49.aig` |
| 50 | 1192 | `seed11/hybrid/finalcare/finalcare/d50i6n0` | `ex296d50i6n0.aig` |
| 64 | 1132 | `seed11/hybrid/refine/refine/p1c7` | `ex296_care7.aig` |
| 65 | 1106 | `seed11/hybrid/refine/refine/p1slack65` | `ex296_slack65.aig` |
| 66 | 1082 | `seed11/hybrid/refine/refine/p0c9` | `ex296_care9.aig` |
| 68 | 1067 | `seed11/hybrid/refine/refine/p1slack68` | `ex296_slack68.aig` |
| 69 | 1055 | `seed11/hybrid/refine/refine/p1c11` | `ex296_care11.aig` |
| 71 | 1049 | `seed11/hybrid/refine/refine/p1c12` | `ex296_care12.aig` |
| 72 | 1043 | `seed11/hybrid/refine/refine/p0slack72` | `ex296_slack72.aig` |

### ex297

score 176.85 · VBS depths 34 · covered 34 · front steps 22 · min depth 15 (35750 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 35750 | `seed11/seed/bank5/bank5/a1` | `ex297_1.aig` |
| 16 | 33340 | `seed9/seed/lut4/lut4/banks` | `ex297.aig` |
| 19 | 32767 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 32437 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 32414 | `gpu-smooth-vbs/L22/d22_polish` | `d22_polish.aig` |
| 25 | 32381 | `seed7/hybrid/choices/choices/L36` | `ex297_36.aig` |
| 26 | 6550 | `seed11/hybrid/exchange/exchange/fast26` | `ex297_fast26.aig` |
| 28 | 5715 | `seed11/hybrid/fuse/fuse/tight28` | `ex297_tight28.aig` |
| 29 | 5353 | `seed11/hybrid/fuse/fuse/tight29` | `ex297_tight29.aig` |
| 30 | 5289 | `seed11/hybrid/fuse/fuse/fast30` | `ex297_fast30.aig` |
| 34 | 5280 | `seed11/hybrid/fuse/fuse/tight40` | `ex297_tight40.aig` |
| 57 | 2342 | `seed11/hybrid/fuse/fuse/tight57` | `ex297_tight57.aig` |
| 66 | 1960 | `seed11/hybrid/refine/refine/p0slack66` | `ex297_slack66.aig` |
| 78 | 1908 | `seed11/hybrid/refine/refine/p0slack78` | `ex297_slack78.aig` |
| 80 | 1837 | `seed11/hybrid/refine/refine/p0slack80` | `ex297_slack80.aig` |
| 81 | 1822 | `seed11/hybrid/fuse/fuse/tight81` | `ex297_tight81.aig` |
| 83 | 1749 | `seed11/hybrid/refine/refine/p1slack83` | `ex297_slack83.aig` |
| 84 | 1747 | `seed10/hybrid/graft/graft/tight85` | `ex297_tight85.aig` |
| 85 | 1687 | `seed11/hybrid/refine/refine/p0slack85` | `ex297_slack85.aig` |
| 87 | 1618 | `seed11/hybrid/refine/refine/p0slack87` | `ex297_slack87.aig` |
| 89 | 1585 | `seed11/hybrid/refine/refine/p0slack89` | `ex297_slack89.aig` |
| 90 | 1575 | `seed10/hybrid/graft/graft/tight98` | `ex297_tight98.aig` |

### ex298

score 105.50 · VBS depths 16 · covered 16 · front steps 17 · min depth 16 (39779 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 39779 | `seed10/hybrid/remap/remap/L16` | `ex298_l16.aig` |
| 17 | 22136 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/dmin_polish` | `dmin_polish.aig` |
| 18 | 22130 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d18_polish` | `d18_polish.aig` |
| 21 | 22108 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d21_polish` | `d21_polish.aig` |
| 22 | 22097 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d34_polish` | `d34_polish.aig` |
| 56 | 1888 | `seed11/hybrid/refine/refine/p0slack56` | `ex298_slack56.aig` |
| 57 | 1755 | `seed11/hybrid/fuse/fuse/slack57` | `ex298_slack57.aig` |
| 60 | 1661 | `seed11/hybrid/refine/refine/p0slack60` | `ex298_slack60.aig` |
| 61 | 1649 | `seed11/hybrid/finalcare/finalcare/d61i8n0` | `ex298d61i8n0.aig` |
| 62 | 1599 | `seed11/hybrid/refine/refine/p0slack62` | `ex298_slack62.aig` |
| 67 | 1574 | `seed11/hybrid/refine/refine/p1slack67` | `ex298_slack67.aig` |
| 68 | 1559 | `seed11/hybrid/refine/refine/p1slack68` | `ex298_slack68.aig` |
| 70 | 1520 | `seed11/hybrid/refine/refine/p0slack70` | `ex298_slack70.aig` |
| 75 | 1494 | `seed11/hybrid/refine/refine/p0slack75` | `ex298_slack75.aig` |
| 80 | 1464 | `seed11/hybrid/refine/refine/p0slack80` | `ex298_slack80.aig` |
| 82 | 1459 | `seed11/hybrid/refine/refine/p0slack82` | `ex298_slack82.aig` |
| 83 | 1451 | `seed11/hybrid/finalcare/finalcare/d83i15n0` | `ex298d83i15n0.aig` |

### ex299

score 372.67 · VBS depths 46 · covered 46 · front steps 17 · min depth 17 (141703 AND)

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
| 65 | 3034 | `seed11/hybrid/fuse/fuse/tight65` | `ex299_tight65.aig` |
| 75 | 2544 | `seed11/hybrid/fuse/fuse/tight75` | `ex299_tight75.aig` |
| 88 | 2496 | `seed11/hybrid/exchange/exchange/slack88` | `ex299_slack88.aig` |
| 91 | 2429 | `seed11/hybrid/fuse/fuse/slack91` | `ex299_slack91.aig` |
| 92 | 2372 | `seed11/hybrid/fuse/fuse/slack92` | `ex299_slack92.aig` |
| 94 | 2286 | `seed11/hybrid/refine/refine/p0slack94` | `ex299_slack94.aig` |
| 95 | 2120 | `seed11/hybrid/fuse/fuse/tight95` | `ex299_tight95.aig` |
| 96 | 2072 | `seed11/hybrid/care/care/d96i16n0` | `ex299_d96i16n0.aig` |
| 97 | 2056 | `seed7/gpu/ca-smdom/smdom/K1+abc2/d103_sweep` | `d103_sweep.aig` |
