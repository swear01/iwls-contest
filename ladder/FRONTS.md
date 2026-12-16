# Verified fronts：每個深度上的最小 AND 與它的來源

本表由實驗目錄的 `scripts/front_report.py` 匯出。每個點都已對原始真值表通過 ABC `&cec`。
執行 `python3 scripts/score_ladder.py` 可用固定的 2,186 個 VBS 深度重算本次分數。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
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
| `seed12` | 1156 |
| `seed11` | 87 |
| `seed10` | 40 |
| `seed9` | 28 |
| `gpu-smooth-plus` | 26 |
| `seed7` | 22 |
| `seed8` | 11 |
| `gpu-smooth-vbs` | 7 |
| `gpu4` | 5 |
| `structured` | 5 |
| `gpu3` | 4 |
| `small` | 4 |
| `sweep4` | 3 |
| `d23a114431` | 1 |
| `gpu2` | 1 |

## 逐題前緣

### ex200

score 92.44 · VBS depths 54 · covered 54 · front steps 21 · min depth 13 (3711 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3711 | `seed12/hybrid/fuse/fuse/area13` | `ex200_area13.aig` |
| 14 | 3706 | `seed12/hybrid/fuse/fuse/area14` | `ex200_area14.aig` |
| 26 | 2021 | `seed12/hybrid/finalmix/finalmix/area26` | `ex200_area26.aig` |
| 27 | 1806 | `seed12/hybrid/finalmix/finalmix/area27` | `ex200_area27.aig` |
| 28 | 1589 | `seed12/hybrid/follow/follow/d28p0` | `ex200_d28p0.aig` |
| 29 | 1564 | `seed12/hybrid/follow/follow/d29p0` | `ex200_d29p0.aig` |
| 31 | 1467 | `seed12/hybrid/finalmix/finalmix/area31` | `ex200_area31.aig` |
| 32 | 1457 | `seed12/hybrid/finalmix/finalmix/area32` | `ex200_area32.aig` |
| 36 | 1378 | `seed12/hybrid/follow/follow/d36p0` | `ex200_d36p0.aig` |
| 37 | 1255 | `seed12/hybrid/finalmix/finalmix/area37` | `ex200_area37.aig` |
| 38 | 1253 | `seed12/hybrid/finalmix/finalmix/depth42` | `ex200_depth42.aig` |
| 39 | 1244 | `seed12/hybrid/follow/follow/d39p0` | `ex200_d39p0.aig` |
| 42 | 1230 | `seed12/hybrid/follow/follow/d42p0` | `ex200_d42p0.aig` |
| 43 | 1200 | `seed12/hybrid/finalmix/finalmix/area43` | `ex200_area43.aig` |
| 44 | 1192 | `seed12/hybrid/finalmix/finalmix/area44` | `ex200_area44.aig` |
| 45 | 1189 | `seed12/hybrid/finalmix/finalmix/area45` | `ex200_area45.aig` |
| 46 | 1185 | `seed12/hybrid/follow/follow/d46p0` | `ex200_d46p0.aig` |
| 47 | 1183 | `seed12/hybrid/finalmix/finalmix/area47` | `ex200_area47.aig` |
| 48 | 1170 | `seed12/hybrid/follow/follow/d48p0` | `ex200_d48p0.aig` |
| 52 | 1157 | `seed12/hybrid/follow/follow/d52p0` | `ex200_d52p0.aig` |
| 68 | 1144 | `seed12/hybrid/follow/follow/d68p0` | `ex200_d68p0.aig` |

### ex201

score 86.56 · VBS depths 32 · covered 32 · front steps 17 · min depth 12 (1675 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1675 | `seed12/hybrid/follow/follow/d12p0` | `ex201_d12p0.aig` |
| 13 | 1643 | `seed12/hybrid/follow/follow/d13p0` | `ex201_d13p0.aig` |
| 18 | 1287 | `seed12/hybrid/finalmix/finalmix/area18` | `ex201_area18.aig` |
| 19 | 1117 | `seed12/hybrid/follow/follow/d19p0` | `ex201_d19p0.aig` |
| 20 | 914 | `seed12/hybrid/refine/refine/p1c4` | `ex201_care4.aig` |
| 21 | 774 | `seed12/hybrid/finalmix/finalmix/area21` | `ex201_area21.aig` |
| 22 | 763 | `seed12/hybrid/finalmix/finalmix/area22` | `ex201_area22.aig` |
| 23 | 725 | `seed12/hybrid/products/products/d23p2` | `ex201_d23p2.aig` |
| 24 | 711 | `seed12/hybrid/products/products/d24p1` | `ex201_d24p1.aig` |
| 25 | 696 | `seed12/hybrid/products/products/d25p3` | `ex201_d25p3.aig` |
| 27 | 679 | `seed12/hybrid/products/products/d27p3` | `ex201_d27p3.aig` |
| 29 | 663 | `seed12/hybrid/products/products/d29p3` | `ex201_d29p3.aig` |
| 30 | 653 | `seed12/hybrid/finalmix/finalmix/area30` | `ex201_area30.aig` |
| 31 | 651 | `seed12/hybrid/refine/refine/p0c14` | `ex201_care14.aig` |
| 34 | 643 | `seed12/hybrid/finalmix/finalmix/area34` | `ex201_area34.aig` |
| 35 | 640 | `seed12/hybrid/products/products/d35p3` | `ex201_d35p3.aig` |
| 46 | 631 | `seed12/hybrid/products/products/d46p1` | `ex201_d46p1.aig` |

### ex202

score 94.60 · VBS depths 40 · covered 40 · front steps 16 · min depth 13 (3764 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3764 | `seed12/hybrid/refine/refine/p0slack13` | `ex202_slack13.aig` |
| 14 | 3716 | `seed12/hybrid/finalmix/finalmix/area14` | `ex202_area14.aig` |
| 27 | 2020 | `seed12/hybrid/finalmix/finalmix/area27` | `ex202_area27.aig` |
| 28 | 1742 | `seed12/hybrid/follow/follow/d28p0` | `ex202_d28p0.aig` |
| 32 | 1457 | `seed12/hybrid/finalmix/finalmix/area32` | `ex202_area32.aig` |
| 34 | 1365 | `seed12/hybrid/finalmix/finalmix/area34` | `ex202_area34.aig` |
| 35 | 1349 | `seed12/hybrid/finalmix/finalmix/area35` | `ex202_area35.aig` |
| 37 | 1294 | `seed12/hybrid/finalmix/finalmix/area37` | `ex202_area37.aig` |
| 38 | 1271 | `seed12/hybrid/follow/follow/d38p0` | `ex202_d38p0.aig` |
| 46 | 1213 | `seed12/hybrid/finalmix/finalmix/area46` | `ex202_area46.aig` |
| 47 | 1211 | `seed12/hybrid/follow/follow/d47p0` | `ex202_d47p0.aig` |
| 49 | 1190 | `seed12/hybrid/finalmix/finalmix/depth51` | `ex202_depth51.aig` |
| 50 | 1179 | `seed12/hybrid/follow/follow/d50p0` | `ex202_d50p0.aig` |
| 51 | 1174 | `seed12/hybrid/follow/follow/d51p0` | `ex202_d51p0.aig` |
| 53 | 1154 | `seed12/hybrid/follow/follow/d53p0` | `ex202_d53p0.aig` |
| 59 | 1148 | `seed12/hybrid/flexmid/flexmid/d59p0` | `ex202_d59p0.aig` |

### ex203

score 118.96 · VBS depths 50 · covered 50 · front steps 24 · min depth 15 (5305 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5305 | `seed11/hybrid/fuse/fuse/tight15` | `ex203_tight15.aig` |
| 16 | 5067 | `seed12/hybrid/finalmix/finalmix/area16` | `ex203_area16.aig` |
| 17 | 4249 | `seed12/hybrid/refine/refine/p0slack17` | `ex203_slack17.aig` |
| 18 | 4143 | `seed12/hybrid/fuse/fuse/area18` | `ex203_area18.aig` |
| 19 | 3889 | `seed12/hybrid/fuse/fuse/area19` | `ex203_area19.aig` |
| 20 | 3863 | `seed12/hybrid/refine/refine/p1slack20` | `ex203_slack20.aig` |
| 25 | 2891 | `seed12/hybrid/finalmix/finalmix/depth25` | `ex203_depth25.aig` |
| 26 | 2761 | `seed12/hybrid/finalmix/finalmix/area26` | `ex203_area26.aig` |
| 27 | 1573 | `seed12/hybrid/follow/follow/d27p0` | `ex203_d27p0.aig` |
| 28 | 1424 | `seed12/hybrid/follow/follow/d28p0` | `ex203_d28p0.aig` |
| 30 | 1320 | `seed12/hybrid/follow/follow/d30p0` | `ex203_d30p0.aig` |
| 31 | 1283 | `seed12/hybrid/follow/follow/d31p0` | `ex203_d31p0.aig` |
| 32 | 1277 | `seed12/hybrid/follow/follow/d32p0` | `ex203_d32p0.aig` |
| 40 | 1046 | `seed12/hybrid/finalmix/finalmix/area40` | `ex203_area40.aig` |
| 41 | 1042 | `seed12/hybrid/refine/refine/p1slack41` | `ex203_slack41.aig` |
| 44 | 998 | `seed12/hybrid/refine/refine/p1c15` | `ex203_care15.aig` |
| 46 | 992 | `seed12/hybrid/finalmix/finalmix/area46` | `ex203_area46.aig` |
| 48 | 983 | `seed12/hybrid/refine/refine/p1c17` | `ex203_care17.aig` |
| 50 | 975 | `seed12/hybrid/finalmix/finalmix/area50` | `ex203_area50.aig` |
| 52 | 973 | `seed12/hybrid/finalmix/finalmix/area52` | `ex203_area52.aig` |
| 55 | 960 | `seed12/hybrid/refine/refine/p1c22` | `ex203_care22.aig` |
| 68 | 957 | `seed12/hybrid/finalmix/finalmix/depth69` | `ex203_depth69.aig` |
| 69 | 949 | `seed12/hybrid/finalmix/finalmix/area69` | `ex203_area69.aig` |
| 74 | 941 | `seed12/hybrid/refine/refine/p1c25` | `ex203_care25.aig` |

### ex204

score 96.55 · VBS depths 29 · covered 29 · front steps 14 · min depth 13 (1312 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1312 | `seed12/hybrid/fuse/fuse/area13` | `ex204_area13.aig` |
| 14 | 1301 | `seed12/hybrid/follow/follow/d14p0` | `ex204_d14p0.aig` |
| 15 | 1151 | `seed12/hybrid/finalmix/finalmix/area15` | `ex204_area15.aig` |
| 16 | 1113 | `seed12/hybrid/follow/follow/d16p0` | `ex204_d16p0.aig` |
| 18 | 765 | `seed12/hybrid/products/products/d18p1` | `ex204_d18p1.aig` |
| 19 | 742 | `seed12/hybrid/refine/refine/p1slack19` | `ex204_slack19.aig` |
| 25 | 651 | `seed12/hybrid/products/products/d25p3` | `ex204_d25p3.aig` |
| 28 | 596 | `seed12/hybrid/products/products/d28p3` | `ex204_d28p3.aig` |
| 29 | 580 | `seed12/hybrid/finalmix/finalmix/depth30` | `ex204_depth30.aig` |
| 30 | 573 | `seed12/hybrid/finalmix/finalmix/area30` | `ex204_area30.aig` |
| 31 | 565 | `seed12/hybrid/finalmix/finalmix/area31` | `ex204_area31.aig` |
| 40 | 561 | `seed12/hybrid/products/products/d40p0` | `ex204_d40p0.aig` |
| 44 | 543 | `seed12/hybrid/products/products/d44p3` | `ex204_d44p3.aig` |
| 47 | 539 | `seed12/hybrid/finalmix/finalmix/area47` | `ex204_area47.aig` |

### ex205

score 108.33 · VBS depths 46 · covered 46 · front steps 19 · min depth 15 (5204 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5204 | `seed12/hybrid/share/share/area15` | `ex205_area15.aig` |
| 16 | 4664 | `seed12/hybrid/fuse/fuse/area16` | `ex205_area16.aig` |
| 17 | 4569 | `seed12/hybrid/refine/refine/p0slack17` | `ex205_slack17.aig` |
| 18 | 4458 | `seed12/hybrid/finalmix/finalmix/area18` | `ex205_area18.aig` |
| 21 | 4427 | `seed12/hybrid/finalmix/finalmix/area21` | `ex205_area21.aig` |
| 22 | 4391 | `seed12/hybrid/finalmix/finalmix/area22` | `ex205_area22.aig` |
| 26 | 2719 | `seed12/hybrid/follow/follow/d26p0` | `ex205_d26p0.aig` |
| 27 | 1656 | `seed12/hybrid/finalmix/finalmix/depth27` | `ex205_depth27.aig` |
| 28 | 1425 | `seed12/hybrid/follow/follow/d28p0` | `ex205_d28p0.aig` |
| 29 | 1349 | `seed12/hybrid/finalmix/finalmix/area29` | `ex205_area29.aig` |
| 30 | 1320 | `seed12/hybrid/finalmix/finalmix/area30` | `ex205_area30.aig` |
| 35 | 1237 | `seed12/hybrid/finalmix/finalmix/area35` | `ex205_area35.aig` |
| 39 | 963 | `seed12/hybrid/refine/refine/p1c12` | `ex205_care12.aig` |
| 41 | 952 | `seed12/hybrid/refine/refine/p1c13` | `ex205_care13.aig` |
| 46 | 932 | `seed12/hybrid/refine/refine/p1c14` | `ex205_care14.aig` |
| 47 | 911 | `seed12/hybrid/refine/refine/p0c15` | `ex205_care15.aig` |
| 49 | 901 | `seed12/hybrid/refine/refine/p1c16` | `ex205_care16.aig` |
| 58 | 883 | `seed12/hybrid/products/products/d58p1` | `ex205_d58p1.aig` |
| 59 | 878 | `seed12/hybrid/products/products/d59p0` | `ex205_d59p0.aig` |

### ex206

score 207.35 · VBS depths 37 · covered 37 · front steps 24 · min depth 16 (34076 AND)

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
| 67 | 5672 | `seed12/hybrid/finalmix/finalmix/area67` | `ex206_area67.aig` |
| 70 | 5203 | `seed12/hybrid/finalmix/finalmix/depth70` | `ex206_depth70.aig` |
| 73 | 4154 | `seed12/hybrid/finalmix/finalmix/area73` | `ex206_area73.aig` |
| 90 | 3857 | `seed12/hybrid/finalmix/finalmix/depth91` | `ex206_depth91.aig` |
| 91 | 3844 | `seed12/hybrid/refine/refine/p0slack91` | `ex206_slack91.aig` |
| 102 | 3843 | `seed12/hybrid/fuse/fuse/area102` | `ex206_area102.aig` |
| 104 | 3832 | `seed12/hybrid/refine/refine/p1slack104` | `ex206_slack104.aig` |
| 107 | 3813 | `seed12/hybrid/fuse/fuse/area107` | `ex206_area107.aig` |
| 112 | 3785 | `seed12/hybrid/finalmix/finalmix/area112` | `ex206_area112.aig` |
| 115 | 3748 | `seed12/hybrid/finalmix/finalmix/area115` | `ex206_area115.aig` |
| 118 | 3732 | `seed12/hybrid/fuse/fuse/area118` | `ex206_area118.aig` |

### ex207

score 167.16 · VBS depths 49 · covered 49 · front steps 29 · min depth 16 (38361 AND)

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
| 66 | 5263 | `seed12/hybrid/fuse/fuse/area66` | `ex207_area66.aig` |
| 67 | 5256 | `seed12/hybrid/fuse/fuse/area67` | `ex207_area67.aig` |
| 70 | 5190 | `seed12/hybrid/finalmix/finalmix/area70` | `ex207_area70.aig` |
| 72 | 5165 | `seed12/hybrid/finalmix/finalmix/area72` | `ex207_area72.aig` |
| 80 | 5120 | `seed12/hybrid/refine/refine/p0slack80` | `ex207_slack80.aig` |
| 85 | 4955 | `seed12/hybrid/finalmix/finalmix/area85` | `ex207_area85.aig` |
| 86 | 4925 | `seed12/hybrid/finalmix/finalmix/depth86` | `ex207_depth86.aig` |
| 87 | 4924 | `seed12/hybrid/finalmix/finalmix/depth89` | `ex207_depth89.aig` |
| 88 | 4903 | `seed12/hybrid/refine/refine/p0slack88` | `ex207_slack88.aig` |
| 89 | 4883 | `seed12/hybrid/refine/refine/p0slack89` | `ex207_slack89.aig` |
| 94 | 4528 | `seed12/hybrid/finalmix/finalmix/area94` | `ex207_area94.aig` |
| 95 | 4523 | `seed12/hybrid/finalmix/finalmix/area95` | `ex207_area95.aig` |
| 110 | 4493 | `seed12/hybrid/refine/refine/p0slack110` | `ex207_slack110.aig` |
| 111 | 4479 | `seed12/hybrid/finalmix/finalmix/area111` | `ex207_area111.aig` |
| 112 | 4446 | `seed12/hybrid/finalmix/finalmix/area112` | `ex207_area112.aig` |
| 117 | 4431 | `seed12/hybrid/finalmix/finalmix/area117` | `ex207_area117.aig` |

### ex208

score 91.25 · VBS depths 8 · covered 8 · front steps 13 · min depth 12 (2045 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2045 | `seed12/hybrid/follow/follow/d12p0` | `ex208_d12p0.aig` |
| 13 | 2017 | `seed12/hybrid/finalmix/finalmix/area13` | `ex208_area13.aig` |
| 26 | 1832 | `seed12/hybrid/finalmix/finalmix/area26` | `ex208_area26.aig` |
| 31 | 1628 | `seed12/hybrid/follow/follow/d31p0` | `ex208_d31p0.aig` |
| 34 | 1483 | `seed12/hybrid/finalmix/finalmix/area34` | `ex208_area34.aig` |
| 39 | 1448 | `seed12/hybrid/finalmix/finalmix/area39` | `ex208_area39.aig` |
| 41 | 1428 | `seed12/hybrid/finalmix/finalmix/depth42` | `ex208_depth42.aig` |
| 42 | 1419 | `seed12/hybrid/finalmix/finalmix/area42` | `ex208_area42.aig` |
| 47 | 1412 | `seed12/hybrid/finalmix/finalmix/depth49` | `ex208_depth49.aig` |
| 49 | 1402 | `seed12/hybrid/finalmix/finalmix/area49` | `ex208_area49.aig` |
| 51 | 1401 | `seed12/hybrid/finalmix/finalmix/area51` | `ex208_area51.aig` |
| 52 | 1394 | `seed12/hybrid/finalmix/finalmix/area52` | `ex208_area52.aig` |
| 59 | 1379 | `seed12/hybrid/finalmix/finalmix/area60` | `ex208_area60.aig` |

### ex209

score 92.22 · VBS depths 23 · covered 23 · front steps 10 · min depth 11 (631 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 631 | `seed12/hybrid/finalmix/finalmix/depth11` | `ex209_depth11.aig` |
| 12 | 616 | `seed12/hybrid/finalmix/finalmix/area12` | `ex209_area12.aig` |
| 13 | 610 | `seed12/hybrid/finalmix/finalmix/area13` | `ex209_area13.aig` |
| 16 | 489 | `seed12/hybrid/products/products/d16p1` | `ex209_d16p1.aig` |
| 17 | 483 | `seed12/hybrid/refine/refine/p0c4` | `ex209_care4.aig` |
| 18 | 462 | `seed12/hybrid/refine/refine/p0c5` | `ex209_care5.aig` |
| 19 | 445 | `seed12/hybrid/finalmix/finalmix/area19` | `ex209_area19.aig` |
| 20 | 438 | `seed12/hybrid/products/products/d20p3` | `ex209_d20p3.aig` |
| 21 | 437 | `seed12/hybrid/products/products/d21p5` | `ex209_d21p5.aig` |
| 22 | 431 | `seed12/hybrid/products/products/d22p5` | `ex209_d22p5.aig` |

### ex210

score 85.33 · VBS depths 6 · covered 6 · front steps 8 · min depth 13 (2321 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2321 | `seed12/hybrid/follow/follow/d13p0` | `ex210_d13p0.aig` |
| 14 | 2312 | `seed12/hybrid/finalmix/finalmix/area14` | `ex210_area14.aig` |
| 15 | 2293 | `seed12/hybrid/finalmix/finalmix/area15` | `ex210_area15.aig` |
| 23 | 2212 | `seed12/hybrid/finalmix/finalmix/area23` | `ex210_area23.aig` |
| 36 | 2149 | `seed12/hybrid/finalmix/finalmix/area36` | `ex210_area36.aig` |
| 38 | 2138 | `seed12/hybrid/finalmix/finalmix/area38` | `ex210_area38.aig` |
| 40 | 2128 | `seed12/hybrid/finalmix/finalmix/area40` | `ex210_area40.aig` |
| 43 | 2122 | `seed12/hybrid/finalmix/finalmix/area43` | `ex210_area43.aig` |

### ex211

score 88.75 · VBS depths 12 · covered 12 · front steps 9 · min depth 8 (271 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 271 | `seed12/hybrid/products/products/d8p6` | `ex211_d8p6.aig` |
| 9 | 231 | `seed12/hybrid/extract/extract/d9r2` | `ex211-9.aig` |
| 10 | 229 | `seed12/hybrid/extract/extract/d10r2` | `ex211-10.aig` |
| 12 | 207 | `seed12/hybrid/products/products/d12p12` | `ex211_d12p12.aig` |
| 13 | 198 | `seed12/hybrid/extract/extract/d13r2` | `ex211-13.aig` |
| 15 | 190 | `seed12/hybrid/finalmix/finalmix/area15` | `ex211_area15.aig` |
| 18 | 187 | `seed12/hybrid/extract/extract/d18r2` | `ex211-18.aig` |
| 19 | 185 | `seed12/hybrid/finalmix/finalmix/area19` | `ex211_area19.aig` |
| 21 | 181 | `seed12/hybrid/products/products/d21p7` | `ex211_d21p7.aig` |

### ex212

score 87.75 · VBS depths 16 · covered 16 · front steps 10 · min depth 8 (316 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 316 | `seed12/hybrid/products/products/d8p4` | `ex212_d8p4.aig` |
| 9 | 249 | `seed11/gpu/FracBias/FracBias/k0+abcG/dmin_polish` | `dmin_polish.aig` |
| 11 | 203 | `seed12/hybrid/finalmix/finalmix/area11` | `ex212_area11.aig` |
| 12 | 191 | `seed12/hybrid/fuse/fuse/area12` | `ex212_area12.aig` |
| 15 | 188 | `seed12/hybrid/refine/refine/p1fast16` | `ex212_fast16.aig` |
| 16 | 186 | `seed12/hybrid/refine/refine/p1c5` | `ex212_care5.aig` |
| 18 | 183 | `seed12/hybrid/refine/refine/p0c7` | `ex212_care7.aig` |
| 19 | 182 | `seed12/hybrid/flex/flex/d19p0` | `ex212_d19p0.aig` |
| 20 | 180 | `seed12/hybrid/flex/flex/d20p3` | `ex212_d20p3.aig` |
| 22 | 176 | `seed12/hybrid/products/products/d22p5` | `ex212_d22p5.aig` |

### ex213

score 83.21 · VBS depths 14 · covered 14 · front steps 8 · min depth 9 (341 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 341 | `seed12/hybrid/refine/refine/p0c0` | `ex213_care0.aig` |
| 10 | 298 | `seed12/hybrid/extract/extract/d10r2` | `ex213-10.aig` |
| 11 | 226 | `seed12/hybrid/products/products/d11p5` | `ex213_d11p5.aig` |
| 12 | 204 | `seed12/hybrid/refine/refine/p1c3` | `ex213_care3.aig` |
| 13 | 199 | `seed12/hybrid/products/products/d13p5` | `ex213_d13p5.aig` |
| 14 | 194 | `seed12/hybrid/products/products/d14p12` | `ex213_d14p12.aig` |
| 15 | 190 | `seed12/hybrid/flex/flex/d15p0` | `ex213_d15p0.aig` |
| 23 | 184 | `seed12/hybrid/refine/refine/p0c7` | `ex213_care7.aig` |

### ex214

score 84.13 · VBS depths 15 · covered 15 · front steps 7 · min depth 8 (310 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 310 | `seed12/hybrid/extract/extract/d8r2` | `ex214-8.aig` |
| 9 | 269 | `seed12/hybrid/extract/extract/d9r2` | `ex214-9.aig` |
| 10 | 263 | `seed12/hybrid/extract/extract/d10r2` | `ex214-10.aig` |
| 12 | 237 | `seed12/hybrid/products/products/d12p0` | `ex214_d12p0.aig` |
| 13 | 230 | `seed12/hybrid/finalmix/finalmix/area13` | `ex214_area13.aig` |
| 14 | 229 | `seed12/hybrid/products/products/d14p7` | `ex214_d14p7.aig` |
| 19 | 223 | `seed12/hybrid/products/products/d19p11` | `ex214_d19p11.aig` |

### ex215

score 93.68 · VBS depths 22 · covered 22 · front steps 11 · min depth 9 (406 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 406 | `seed12/hybrid/extract/extract/d9r2` | `ex215-9.aig` |
| 10 | 333 | `seed12/hybrid/refine/refine/p0c1` | `ex215_care1.aig` |
| 11 | 323 | `seed12/hybrid/finalmix/finalmix/area11` | `ex215_area11.aig` |
| 12 | 262 | `seed12/hybrid/products/products/d12p2` | `ex215_d12p2.aig` |
| 13 | 239 | `seed12/hybrid/products/products/d13p6` | `ex215_d13p6.aig` |
| 14 | 237 | `seed12/hybrid/flex/flex/d14p2` | `ex215_d14p2.aig` |
| 15 | 231 | `seed12/hybrid/flex/flex/d15p6` | `ex215_d15p6.aig` |
| 16 | 224 | `seed12/hybrid/products/products/d16p11` | `ex215_d16p11.aig` |
| 18 | 222 | `seed12/hybrid/products/products/d18p0` | `ex215_d18p0.aig` |
| 21 | 218 | `seed12/hybrid/extract/extract/d21r2` | `ex215-21.aig` |
| 24 | 214 | `seed12/hybrid/products/products/d24p3` | `ex215_d24p3.aig` |

### ex216

score 85.92 · VBS depths 12 · covered 12 · front steps 8 · min depth 8 (452 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 452 | `seed12/hybrid/products/products/d8p0` | `ex216_d8p0.aig` |
| 9 | 354 | `seed12/hybrid/refine/refine/p0c1` | `ex216_care1.aig` |
| 10 | 345 | `seed11/hybrid/refine/refine/p0slack10` | `ex216_slack10.aig` |
| 13 | 307 | `seed12/hybrid/finalmix/finalmix/area13` | `ex216_area13.aig` |
| 14 | 290 | `seed12/hybrid/finalmix/finalmix/area14` | `ex216_area14.aig` |
| 15 | 283 | `seed12/hybrid/products/products/d15p6` | `ex216_d15p6.aig` |
| 17 | 278 | `seed12/hybrid/refine/refine/p0c6` | `ex216_care6.aig` |
| 19 | 274 | `seed12/hybrid/products/products/d19p4` | `ex216_d19p4.aig` |

### ex217

score 95.14 · VBS depths 22 · covered 22 · front steps 10 · min depth 11 (438 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 438 | `seed12/hybrid/flex/flex/d11p3` | `ex217_d11p3.aig` |
| 12 | 401 | `seed12/hybrid/extract/extract/d12r2` | `ex217-12.aig` |
| 13 | 398 | `seed12/hybrid/finalmix/finalmix/area13` | `ex217_area13.aig` |
| 15 | 389 | `seed12/hybrid/products/products/d15p2` | `ex217_d15p2.aig` |
| 17 | 315 | `seed12/hybrid/finalmix/finalmix/area17` | `ex217_area17.aig` |
| 19 | 296 | `seed12/hybrid/products/products/d19p5` | `ex217_d19p5.aig` |
| 22 | 291 | `seed12/hybrid/products/products/d22p2` | `ex217_d22p2.aig` |
| 23 | 286 | `seed12/hybrid/finalmix/finalmix/area23` | `ex217_area23.aig` |
| 24 | 281 | `seed12/hybrid/finalmix/finalmix/area24` | `ex217_area24.aig` |
| 34 | 277 | `seed12/hybrid/products/products/d34p7` | `ex217_d34p7.aig` |

### ex218

score 82.61 · VBS depths 18 · covered 18 · front steps 7 · min depth 8 (506 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 506 | `seed12/hybrid/products/products/d8p3` | `ex218_d8p3.aig` |
| 9 | 391 | `seed12/hybrid/extract/extract/d9r2` | `ex218-9.aig` |
| 10 | 351 | `seed12/hybrid/extract/extract/d10r2` | `ex218-10.aig` |
| 11 | 338 | `seed12/hybrid/products/products/d11p7` | `ex218_d11p7.aig` |
| 13 | 323 | `seed12/hybrid/products/products/d13p5` | `ex218_d13p5.aig` |
| 14 | 319 | `seed12/hybrid/flex/flex/d14p1` | `ex218_d14p1.aig` |
| 15 | 308 | `seed12/hybrid/products/products/d15p7` | `ex218_d15p7.aig` |

### ex219

score 84.27 · VBS depths 22 · covered 22 · front steps 11 · min depth 11 (456 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 456 | `seed12/hybrid/finalmix/finalmix/area11` | `ex219_area11.aig` |
| 12 | 434 | `seed12/hybrid/products/products/d12p3` | `ex219_d12p3.aig` |
| 14 | 429 | `seed12/hybrid/finalmix/finalmix/area14` | `ex219_area14.aig` |
| 18 | 420 | `seed12/hybrid/finalmix/finalmix/area18` | `ex219_area18.aig` |
| 20 | 416 | `seed12/hybrid/products/products/d20p5` | `ex219_d20p5.aig` |
| 21 | 407 | `seed12/hybrid/finalmix/finalmix/area21` | `ex219_area21.aig` |
| 22 | 402 | `seed12/hybrid/products/products/d22p7` | `ex219_d22p7.aig` |
| 36 | 381 | `seed12/hybrid/finalmix/finalmix/area36` | `ex219_area36.aig` |
| 37 | 377 | `seed12/hybrid/finalmix/finalmix/area37` | `ex219_area37.aig` |
| 38 | 370 | `seed12/hybrid/refine/refine/p0c9` | `ex219_care9.aig` |
| 41 | 368 | `seed12/hybrid/fuse/fuse/area42` | `ex219_area42.aig` |

### ex220

score 106.62 · VBS depths 40 · covered 40 · front steps 23 · min depth 16 (13448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13448 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex220_beam20_l16.aig` |
| 18 | 12019 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 11772 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11604 | `seed7/hybrid/wide/remap/L20` | `ex220_l20.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 42 | 6562 | `seed12/hybrid/finalmix/finalmix/area42` | `ex220_area42.aig` |
| 46 | 4949 | `seed12/hybrid/finalmix/finalmix/area46` | `ex220_area46.aig` |
| 47 | 4926 | `seed12/hybrid/finalmix/finalmix/area47` | `ex220_area47.aig` |
| 48 | 4892 | `seed12/hybrid/refine/refine/p0slack48` | `ex220_slack48.aig` |
| 49 | 3079 | `seed12/hybrid/finalmix/finalmix/area49` | `ex220_area49.aig` |
| 54 | 2862 | `seed12/hybrid/finalmix/finalmix/depth59` | `ex220_depth59.aig` |
| 59 | 2853 | `seed12/hybrid/finalmix/finalmix/area59` | `ex220_area59.aig` |
| 62 | 2433 | `seed12/hybrid/follow/follow/d62p0` | `ex220_d62p0.aig` |
| 69 | 2374 | `seed12/hybrid/finalmix/finalmix/area69` | `ex220_area69.aig` |
| 70 | 2357 | `seed12/hybrid/follow/follow/d70p0` | `ex220_d70p0.aig` |
| 72 | 2334 | `seed12/hybrid/finalmix/finalmix/area72` | `ex220_area72.aig` |
| 82 | 2322 | `seed12/hybrid/finalmix/finalmix/depth86` | `ex220_depth86.aig` |
| 83 | 2294 | `seed12/hybrid/finalmix/finalmix/depth87` | `ex220_depth87.aig` |
| 87 | 2259 | `seed12/hybrid/finalmix/finalmix/area87` | `ex220_area87.aig` |
| 95 | 2246 | `seed12/hybrid/finalmix/finalmix/area95` | `ex220_area95.aig` |
| 113 | 2220 | `seed12/hybrid/finalmix/finalmix/area113` | `ex220_area113.aig` |

### ex221

score 102.81 · VBS depths 54 · covered 54 · front steps 16 · min depth 15 (9598 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9598 | `seed12/hybrid/remap/remap/L15` | `ex221_l15.aig` |
| 16 | 8542 | `seed8/gpu/cone-beam/cone-beam/w20-l16/dmin_polish` | `dmin_polish.aig` |
| 17 | 7223 | `seed12/hybrid/fuse/fuse/area17` | `ex221_area17.aig` |
| 18 | 6992 | `seed12/hybrid/finalmix/finalmix/area18` | `ex221_area18.aig` |
| 19 | 6970 | `seed12/hybrid/finalmix/finalmix/area19` | `ex221_area19.aig` |
| 20 | 6877 | `seed12/hybrid/finalmix/finalmix/area20` | `ex221_area20.aig` |
| 21 | 6870 | `seed12/hybrid/finalmix/finalmix/area21` | `ex221_area21.aig` |
| 25 | 5981 | `seed12/hybrid/finalmix/finalmix/area25` | `ex221_area25.aig` |
| 27 | 3810 | `seed12/hybrid/finalmix/finalmix/area27` | `ex221_area27.aig` |
| 28 | 3590 | `seed12/hybrid/finalmix/finalmix/area28` | `ex221_area28.aig` |
| 30 | 3547 | `seed12/hybrid/finalmix/finalmix/area30` | `ex221_area30.aig` |
| 32 | 2521 | `seed12/hybrid/follow/follow/d32p0` | `ex221_d32p0.aig` |
| 36 | 1994 | `seed12/hybrid/follow/follow/d36p0` | `ex221_d36p0.aig` |
| 41 | 1755 | `seed12/hybrid/finalmix/finalmix/depth41` | `ex221_depth41.aig` |
| 44 | 1680 | `seed12/hybrid/follow/follow/d44p0` | `ex221_d44p0.aig` |
| 51 | 1620 | `seed12/hybrid/follow/follow/d51p0` | `ex221_d51p0.aig` |

### ex222

score 117.49 · VBS depths 43 · covered 43 · front steps 32 · min depth 16 (13299 AND)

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
| 41 | 6901 | `seed12/hybrid/finalmix/finalmix/area41` | `ex222_area41.aig` |
| 47 | 5317 | `seed12/hybrid/finalmix/finalmix/area47` | `ex222_area47.aig` |
| 49 | 5177 | `seed12/hybrid/finalmix/finalmix/area49` | `ex222_area49.aig` |
| 50 | 3165 | `seed12/hybrid/finalmix/finalmix/area50` | `ex222_area50.aig` |
| 53 | 3075 | `seed12/hybrid/finalmix/finalmix/depth55` | `ex222_depth55.aig` |
| 54 | 3074 | `seed12/hybrid/finalmix/finalmix/area55` | `ex222_area55.aig` |
| 65 | 3056 | `seed12/hybrid/refine/refine/p1slack65` | `ex222_slack65.aig` |
| 66 | 3051 | `seed12/hybrid/refine/refine/p0slack66` | `ex222_slack66.aig` |
| 68 | 3042 | `seed12/hybrid/finalmix/finalmix/area68` | `ex222_area68.aig` |
| 69 | 2498 | `seed12/hybrid/finalmix/finalmix/area69` | `ex222_area69.aig` |
| 71 | 2430 | `seed12/hybrid/finalmix/finalmix/area71` | `ex222_area71.aig` |
| 73 | 2424 | `seed12/hybrid/finalmix/finalmix/depth75` | `ex222_depth75.aig` |
| 74 | 2418 | `seed12/hybrid/finalmix/finalmix/area74` | `ex222_area74.aig` |
| 75 | 2395 | `seed12/hybrid/finalmix/finalmix/area75` | `ex222_area75.aig` |
| 80 | 2382 | `seed12/hybrid/finalmix/finalmix/area80` | `ex222_area80.aig` |
| 98 | 2331 | `seed12/hybrid/finalmix/finalmix/depth104` | `ex222_depth104.aig` |
| 104 | 2306 | `seed12/hybrid/finalmix/finalmix/area104` | `ex222_area104.aig` |
| 112 | 2287 | `seed12/hybrid/follow/follow/d112p0` | `ex222_d112p0.aig` |

### ex223

score 180.76 · VBS depths 37 · covered 37 · front steps 26 · min depth 16 (15597 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15597 | `seed10/hybrid/remap/remap/L16` | `ex223_l16.aig` |
| 17 | 12599 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 11086 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10697 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 2804 | `seed12/hybrid/finalmix/finalmix/area27` | `ex223_area27.aig` |
| 28 | 2670 | `seed12/hybrid/finalmix/finalmix/area28` | `ex223_area28.aig` |
| 33 | 2555 | `seed12/hybrid/finalmix/finalmix/area33` | `ex223_area33.aig` |
| 34 | 2270 | `seed12/hybrid/finalmix/finalmix/depth34` | `ex223_depth34.aig` |
| 36 | 2141 | `seed12/hybrid/finalmix/finalmix/area36` | `ex223_area36.aig` |
| 37 | 2018 | `seed12/hybrid/finalmix/finalmix/area37` | `ex223_area37.aig` |
| 41 | 1938 | `seed12/hybrid/finalmix/finalmix/area41` | `ex223_area41.aig` |
| 42 | 1915 | `seed12/hybrid/finalmix/finalmix/area42` | `ex223_area42.aig` |
| 43 | 1902 | `seed12/hybrid/finalmix/finalmix/area43` | `ex223_area43.aig` |
| 45 | 1741 | `seed12/hybrid/finalmix/finalmix/area45` | `ex223_area45.aig` |
| 49 | 1680 | `seed12/hybrid/finalmix/finalmix/area49` | `ex223_area49.aig` |
| 50 | 1673 | `seed12/hybrid/finalmix/finalmix/area50` | `ex223_area50.aig` |
| 52 | 1656 | `seed12/hybrid/finalmix/finalmix/area52` | `ex223_area52.aig` |
| 53 | 1628 | `seed12/hybrid/finalmix/finalmix/area53` | `ex223_area53.aig` |
| 59 | 1621 | `seed12/hybrid/finalmix/finalmix/area59` | `ex223_area59.aig` |
| 61 | 1616 | `seed12/hybrid/finalmix/finalmix/area61` | `ex223_area61.aig` |
| 70 | 1615 | `seed12/hybrid/follow/follow/d70p0` | `ex223_d70p0.aig` |
| 73 | 1610 | `seed12/hybrid/finalmix/finalmix/area73` | `ex223_area73.aig` |
| 78 | 1573 | `seed12/hybrid/finalmix/finalmix/area78` | `ex223_area78.aig` |

### ex224

score 111.59 · VBS depths 29 · covered 29 · front steps 9 · min depth 15 (8407 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8407 | `seed12/hybrid/share/share/area15` | `ex224_area15.aig` |
| 16 | 5465 | `seed12/hybrid/refine/refine/p0slack16` | `ex224_slack16.aig` |
| 17 | 5418 | `seed12/hybrid/fuse/fuse/area17` | `ex224_area17.aig` |
| 19 | 3843 | `seed12/hybrid/fuse/fuse/area19` | `ex224_area19.aig` |
| 20 | 3827 | `seed12/hybrid/fuse/fuse/area20` | `ex224_area20.aig` |
| 22 | 3157 | `seed12/hybrid/finalmix/finalmix/area22` | `ex224_area22.aig` |
| 24 | 2178 | `seed12/hybrid/finalmix/finalmix/area24` | `ex224_area24.aig` |
| 26 | 2159 | `seed12/hybrid/finalmix/finalmix/area26` | `ex224_area26.aig` |
| 31 | 2156 | `seed12/hybrid/finalmix/finalmix/area31` | `ex224_area31.aig` |

### ex225

score 142.68 · VBS depths 37 · covered 37 · front steps 29 · min depth 16 (15709 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15709 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex225_beam20_l16.aig` |
| 17 | 13548 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 13546 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d18_polish` | `d18_polish.aig` |
| 22 | 13527 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d33_polish` | `d33_polish.aig` |
| 28 | 4436 | `seed12/hybrid/fuse/fuse/area28` | `ex225_area28.aig` |
| 29 | 2625 | `seed12/hybrid/finalmix/finalmix/area29` | `ex225_area29.aig` |
| 32 | 2532 | `seed12/hybrid/finalmix/finalmix/area32` | `ex225_area32.aig` |
| 33 | 2488 | `seed12/hybrid/finalmix/finalmix/area33` | `ex225_area33.aig` |
| 34 | 2467 | `seed12/hybrid/follow/follow/d34p0` | `ex225_d34p0.aig` |
| 36 | 2029 | `seed12/hybrid/finalmix/finalmix/area36` | `ex225_area36.aig` |
| 40 | 1885 | `seed12/hybrid/finalmix/finalmix/area40` | `ex225_area40.aig` |
| 42 | 1782 | `seed12/hybrid/finalmix/finalmix/area42` | `ex225_area42.aig` |
| 43 | 1742 | `seed12/hybrid/finalmix/finalmix/area43` | `ex225_area43.aig` |
| 45 | 1717 | `seed12/hybrid/finalmix/finalmix/area45` | `ex225_area45.aig` |
| 47 | 1635 | `seed12/hybrid/finalmix/finalmix/area47` | `ex225_area47.aig` |
| 48 | 1625 | `seed12/hybrid/finalmix/finalmix/area48` | `ex225_area48.aig` |
| 49 | 1609 | `seed12/hybrid/finalmix/finalmix/area49` | `ex225_area49.aig` |
| 57 | 1592 | `seed12/hybrid/finalmix/finalmix/depth58` | `ex225_depth58.aig` |
| 58 | 1582 | `seed12/hybrid/finalmix/finalmix/area58` | `ex225_area58.aig` |
| 59 | 1581 | `seed12/hybrid/finalmix/finalmix/depth61` | `ex225_depth61.aig` |
| 61 | 1575 | `seed12/hybrid/finalmix/finalmix/area61` | `ex225_area61.aig` |
| 63 | 1572 | `seed12/hybrid/finalmix/finalmix/area63` | `ex225_area63.aig` |
| 69 | 1562 | `seed12/hybrid/finalmix/finalmix/area69` | `ex225_area69.aig` |
| 75 | 1551 | `seed12/hybrid/finalmix/finalmix/depth76` | `ex225_depth76.aig` |
| 76 | 1547 | `seed12/hybrid/finalmix/finalmix/area76` | `ex225_area76.aig` |
| 77 | 1542 | `seed12/hybrid/finalmix/finalmix/area77` | `ex225_area77.aig` |
| 78 | 1536 | `seed12/hybrid/finalmix/finalmix/area78` | `ex225_area78.aig` |
| 84 | 1526 | `seed12/hybrid/finalmix/finalmix/area84` | `ex225_area84.aig` |
| 85 | 1522 | `seed12/hybrid/follow/follow/d85p0` | `ex225_d85p0.aig` |

### ex226

score 150.42 · VBS depths 67 · covered 67 · front steps 27 · min depth 16 (35783 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 35783 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 35606 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 33566 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 33268 | `seed7/hybrid/wide/remap/L20` | `ex226_l20.aig` |
| 21 | 33076 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 25 | 32858 | `seed12/hybrid/remap/remap/L25` | `ex226_l25.aig` |
| 26 | 32810 | `seed12/hybrid/remap/remap/L26` | `ex226_l26.aig` |
| 28 | 32798 | `seed12/hybrid/remap/remap/L28` | `ex226_l28.aig` |
| 29 | 32737 | `seed12/hybrid/remap/remap/L29` | `ex226_l29.aig` |
| 30 | 32661 | `seed12/hybrid/remap/remap/L30` | `ex226_l30.aig` |
| 48 | 21313 | `seed10/seed/direct/direct/three` | `ex226-direct-three.aig` |
| 56 | 17436 | `seed10/abc/steps/steps/four+abc` | `ex226-steps-four.abc.aig` |
| 59 | 11139 | `seed10/seed/steer/steer/fast` | `ex226-steer-fast.aig` |
| 61 | 10585 | `seed10/seed/steer/steer/flat` | `ex226-steer-flat.aig` |
| 65 | 5496 | `seed12/hybrid/finalmix/finalmix/depth65` | `ex226_depth65.aig` |
| 76 | 5272 | `seed12/hybrid/finalmix/finalmix/depth77` | `ex226_depth77.aig` |
| 77 | 5263 | `seed12/hybrid/finalmix/finalmix/area77` | `ex226_area77.aig` |
| 78 | 5240 | `seed12/hybrid/finalmix/finalmix/area78` | `ex226_area78.aig` |
| 79 | 5215 | `seed12/hybrid/finalmix/finalmix/depth80` | `ex226_depth80.aig` |
| 80 | 5186 | `seed12/hybrid/finalmix/finalmix/area80` | `ex226_area80.aig` |
| 82 | 5179 | `seed12/hybrid/refine/refine/p1slack82` | `ex226_slack82.aig` |
| 83 | 5155 | `seed12/hybrid/finalmix/finalmix/area83` | `ex226_area83.aig` |
| 88 | 4803 | `seed12/hybrid/finalmix/finalmix/depth89` | `ex226_depth89.aig` |
| 89 | 4785 | `seed12/hybrid/finalmix/finalmix/area89` | `ex226_area89.aig` |
| 90 | 4759 | `seed12/hybrid/finalmix/finalmix/area90` | `ex226_area90.aig` |
| 94 | 4737 | `seed12/hybrid/finalmix/finalmix/area94` | `ex226_area94.aig` |
| 99 | 4724 | `seed12/hybrid/finalmix/finalmix/area99` | `ex226_area99.aig` |

### ex227

score 157.45 · VBS depths 51 · covered 51 · front steps 28 · min depth 16 (41635 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41635 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 41377 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 39974 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 39626 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 24 | 39233 | `seed11/hybrid/remap/remap/L24` | `ex227_l24.aig` |
| 25 | 39187 | `seed12/hybrid/remap/remap/L25` | `ex227_l25.aig` |
| 48 | 29478 | `seed10/seed/direct/direct/three` | `ex227-direct-three.aig` |
| 53 | 27702 | `seed10/seed/steps/steps/four` | `ex227-steps-four.aig` |
| 55 | 22552 | `seed10/abc/steps/steps/four+abc` | `ex227-steps-four.abc.aig` |
| 59 | 13000 | `seed10/seed/steer/steer/fast` | `ex227-steer-fast.aig` |
| 62 | 11885 | `seed10/seed/steer/steer/flat` | `ex227-steer-flat.aig` |
| 66 | 10301 | `seed10/abc/steer/steer/flat+abc` | `ex227-steer-flat.abc.aig` |
| 67 | 6547 | `seed12/hybrid/fuse/fuse/area67` | `ex227_area67.aig` |
| 72 | 6527 | `seed12/hybrid/finalmix/finalmix/area72` | `ex227_area72.aig` |
| 73 | 6522 | `seed12/hybrid/finalmix/finalmix/depth74` | `ex227_depth74.aig` |
| 74 | 6473 | `seed12/hybrid/finalmix/finalmix/area74` | `ex227_area74.aig` |
| 75 | 6464 | `seed12/hybrid/finalmix/finalmix/depth77` | `ex227_depth77.aig` |
| 80 | 6317 | `seed12/hybrid/finalmix/finalmix/depth85` | `ex227_depth85.aig` |
| 81 | 6315 | `seed12/hybrid/finalmix/finalmix/area81` | `ex227_area81.aig` |
| 82 | 6286 | `seed12/hybrid/finalmix/finalmix/depth84` | `ex227_depth84.aig` |
| 84 | 6279 | `seed12/hybrid/finalmix/finalmix/area84` | `ex227_area84.aig` |
| 85 | 6272 | `seed12/hybrid/finalmix/finalmix/area85` | `ex227_area85.aig` |
| 86 | 6253 | `seed12/hybrid/finalmix/finalmix/area86` | `ex227_area86.aig` |
| 88 | 6251 | `seed12/hybrid/fuse/fuse/area88` | `ex227_area88.aig` |
| 92 | 6192 | `seed12/hybrid/fuse/fuse/area92` | `ex227_area92.aig` |
| 108 | 6164 | `seed12/hybrid/finalmix/finalmix/area108` | `ex227_area108.aig` |
| 109 | 6135 | `seed12/hybrid/fuse/fuse/area109` | `ex227_area109.aig` |

### ex228

score 103.19 · VBS depths 21 · covered 21 · front steps 18 · min depth 14 (7211 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 7211 | `seed12/hybrid/fuse/fuse/area14` | `ex228_area14.aig` |
| 15 | 7086 | `seed12/hybrid/finalmix/finalmix/area15` | `ex228_area15.aig` |
| 16 | 7061 | `seed12/hybrid/finalmix/finalmix/area16` | `ex228_area16.aig` |
| 17 | 7045 | `seed12/hybrid/finalmix/finalmix/area17` | `ex228_area17.aig` |
| 22 | 7012 | `seed12/hybrid/fuse/fuse/area22` | `ex228_area22.aig` |
| 23 | 6922 | `seed12/hybrid/share/share/area23` | `ex228_area23.aig` |
| 24 | 4880 | `seed12/hybrid/refine/refine/p0slack24` | `ex228_slack24.aig` |
| 25 | 4871 | `seed12/hybrid/finalmix/finalmix/area25` | `ex228_area25.aig` |
| 26 | 4597 | `seed12/hybrid/cone-beam/cone-beam/w10-l26` | `ex228_beam10_l26.aig` |
| 27 | 4489 | `seed12/hybrid/finalmix/finalmix/area27` | `ex228_area27.aig` |
| 28 | 4480 | `seed12/hybrid/finalmix/finalmix/area28` | `ex228_area28.aig` |
| 30 | 3588 | `seed12/hybrid/refine/refine/p0slack30` | `ex228_slack30.aig` |
| 31 | 3519 | `seed12/hybrid/finalmix/finalmix/area31` | `ex228_area31.aig` |
| 32 | 3453 | `seed12/hybrid/refine/refine/p0slack32` | `ex228_slack32.aig` |
| 33 | 3430 | `seed12/hybrid/refine/refine/p0slack33` | `ex228_slack33.aig` |
| 34 | 3415 | `seed12/hybrid/fuse/fuse/area34` | `ex228_area34.aig` |
| 35 | 3413 | `seed12/hybrid/fuse/fuse/area35` | `ex228_area35.aig` |
| 37 | 3318 | `seed12/hybrid/refine/refine/p0slack37` | `ex228_slack37.aig` |

### ex229

score 101.96 · VBS depths 23 · covered 23 · front steps 15 · min depth 14 (3941 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3941 | `seed12/hybrid/fuse/fuse/area14` | `ex229_area14.aig` |
| 15 | 3892 | `seed12/hybrid/refine/refine/p0slack15` | `ex229_slack15.aig` |
| 21 | 2552 | `seed12/hybrid/finalmix/finalmix/area21` | `ex229_area21.aig` |
| 23 | 2487 | `seed12/hybrid/finalmix/finalmix/area23` | `ex229_area23.aig` |
| 24 | 2483 | `seed12/hybrid/finalmix/finalmix/area24` | `ex229_area24.aig` |
| 26 | 2369 | `seed12/hybrid/follow/follow/d26p0` | `ex229_d26p0.aig` |
| 28 | 1964 | `seed12/hybrid/finalmix/finalmix/area28` | `ex229_area28.aig` |
| 29 | 1930 | `seed12/hybrid/finalmix/finalmix/area29` | `ex229_area29.aig` |
| 31 | 1829 | `seed12/hybrid/finalmix/finalmix/area31` | `ex229_area31.aig` |
| 32 | 1822 | `seed12/hybrid/finalmix/finalmix/area32` | `ex229_area32.aig` |
| 34 | 1668 | `seed12/hybrid/finalmix/finalmix/area34` | `ex229_area34.aig` |
| 35 | 1662 | `seed12/hybrid/finalmix/finalmix/area35` | `ex229_area35.aig` |
| 36 | 1599 | `seed12/hybrid/finalmix/finalmix/area36` | `ex229_area36.aig` |
| 37 | 1586 | `seed12/hybrid/finalmix/finalmix/area37` | `ex229_area37.aig` |
| 41 | 1563 | `seed12/hybrid/follow/follow/d41p0` | `ex229_d41p0.aig` |

### ex230

score 122.82 · VBS depths 17 · covered 17 · front steps 20 · min depth 15 (8723 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8723 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 8678 | `seed8/gpu/cone-beam/cone-beam/w20-l15/d16_polish` | `d16_polish.aig` |
| 17 | 7436 | `seed12/hybrid/share/share/area17` | `ex230_area17.aig` |
| 18 | 7197 | `seed12/hybrid/finalmix/finalmix/area18` | `ex230_area18.aig` |
| 19 | 7080 | `seed12/hybrid/finalmix/finalmix/area19` | `ex230_area19.aig` |
| 20 | 7027 | `seed12/hybrid/finalmix/finalmix/area20` | `ex230_area20.aig` |
| 24 | 6971 | `seed12/hybrid/fuse/fuse/area24` | `ex230_area24.aig` |
| 25 | 5888 | `seed12/gpu/OddStep/OddStep/d2h2+abc/dmin_polish` | `dmin_polish.aig` |
| 26 | 5669 | `seed12/hybrid/finalmix/finalmix/area26` | `ex230_area26.aig` |
| 27 | 5624 | `seed12/hybrid/finalmix/finalmix/area27` | `ex230_area27.aig` |
| 28 | 5601 | `seed12/hybrid/finalmix/finalmix/area28` | `ex230_area28.aig` |
| 29 | 5285 | `seed12/hybrid/finalmix/finalmix/area29` | `ex230_area29.aig` |
| 30 | 5254 | `seed12/hybrid/finalmix/finalmix/area30` | `ex230_area30.aig` |
| 33 | 4490 | `seed12/hybrid/finalmix/finalmix/area33` | `ex230_area33.aig` |
| 34 | 4401 | `seed12/hybrid/fuse/fuse/area34` | `ex230_area34.aig` |
| 36 | 3990 | `seed12/hybrid/refine/refine/p0slack36` | `ex230_slack36.aig` |
| 37 | 3465 | `seed12/hybrid/finalmix/finalmix/area37` | `ex230_area37.aig` |
| 39 | 3418 | `seed12/hybrid/refine/refine/p0slack39` | `ex230_slack39.aig` |
| 40 | 3397 | `seed12/hybrid/refine/refine/p1slack40` | `ex230_slack40.aig` |
| 42 | 3346 | `seed12/hybrid/fuse/fuse/area42` | `ex230_area42.aig` |

### ex231

score 114.89 · VBS depths 9 · covered 9 · front steps 16 · min depth 12 (1608 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1608 | `seed12/hybrid/flexmid/flexmid/d12p0` | `ex231_d12p0.aig` |
| 13 | 1473 | `seed12/hybrid/follow/follow/d13p0` | `ex231_d13p0.aig` |
| 14 | 1264 | `seed12/hybrid/follow/follow/d14p0` | `ex231_d14p0.aig` |
| 15 | 886 | `seed12/hybrid/finalmix/finalmix/area15` | `ex231_area15.aig` |
| 17 | 785 | `seed12/hybrid/products/products/d17p0` | `ex231_d17p0.aig` |
| 18 | 712 | `seed12/hybrid/finalmix/finalmix/area18` | `ex231_area18.aig` |
| 19 | 658 | `seed12/hybrid/finalmix/finalmix/area19` | `ex231_area19.aig` |
| 20 | 652 | `seed12/hybrid/finalmix/finalmix/area20` | `ex231_area20.aig` |
| 21 | 627 | `seed12/hybrid/products/products/d21p3` | `ex231_d21p3.aig` |
| 24 | 624 | `seed12/hybrid/products/products/d24p3` | `ex231_d24p3.aig` |
| 29 | 585 | `seed12/hybrid/products/products/d29p0` | `ex231_d29p0.aig` |
| 30 | 579 | `seed12/hybrid/finalmix/finalmix/depth32` | `ex231_depth32.aig` |
| 31 | 570 | `seed12/hybrid/products/products/d31p1` | `ex231_d31p1.aig` |
| 32 | 569 | `seed12/hybrid/refine/refine/p1c13` | `ex231_care13.aig` |
| 36 | 562 | `seed12/hybrid/extract/extract/d36r2` | `ex231-36.aig` |
| 37 | 561 | `seed12/hybrid/extract/extract/d37r2` | `ex231-37.aig` |

### ex232

score 99.53 · VBS depths 19 · covered 19 · front steps 12 · min depth 12 (1794 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1794 | `seed12/hybrid/follow/follow/d12p0` | `ex232_d12p0.aig` |
| 13 | 1774 | `seed12/hybrid/finalmix/finalmix/area13` | `ex232_area13.aig` |
| 14 | 1573 | `seed12/hybrid/follow/follow/d14p0` | `ex232_d14p0.aig` |
| 16 | 759 | `seed12/hybrid/finalmix/finalmix/area16` | `ex232_area16.aig` |
| 17 | 752 | `seed12/hybrid/finalmix/finalmix/area17` | `ex232_area17.aig` |
| 18 | 726 | `seed12/hybrid/products/products/d18p3` | `ex232_d18p3.aig` |
| 20 | 471 | `seed12/hybrid/products/products/d20p3` | `ex232_d20p3.aig` |
| 21 | 461 | `seed12/hybrid/refine/refine/p0c8` | `ex232_care8.aig` |
| 22 | 402 | `seed12/hybrid/products/products/d22p6` | `ex232_d22p6.aig` |
| 26 | 397 | `seed12/hybrid/finalmix/finalmix/area26` | `ex232_area26.aig` |
| 28 | 394 | `seed12/hybrid/finalmix/finalmix/depth29` | `ex232_depth29.aig` |
| 29 | 392 | `seed12/hybrid/products/products/d29p7` | `ex232_d29p7.aig` |

### ex233

score 98.11 · VBS depths 37 · covered 37 · front steps 22 · min depth 13 (2153 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2153 | `seed12/hybrid/large/large/d13p0` | `ex233_d13p0.aig` |
| 14 | 2132 | `seed12/hybrid/follow/follow/d14p0` | `ex233_d14p0.aig` |
| 15 | 1989 | `seed12/hybrid/large/large/d15p0` | `ex233_d15p0.aig` |
| 16 | 777 | `seed12/hybrid/products/products/d16p0` | `ex233_d16p0.aig` |
| 17 | 771 | `seed12/hybrid/products/products/d17p1` | `ex233_d17p1.aig` |
| 18 | 758 | `seed12/hybrid/products/products/d18p0` | `ex233_d18p0.aig` |
| 19 | 748 | `seed12/hybrid/refine/refine/p1c6` | `ex233_care6.aig` |
| 20 | 737 | `seed12/hybrid/finalmix/finalmix/area20` | `ex233_area20.aig` |
| 21 | 736 | `seed12/hybrid/finalmix/finalmix/area21` | `ex233_area21.aig` |
| 22 | 726 | `seed12/hybrid/finalmix/finalmix/area22` | `ex233_area22.aig` |
| 37 | 674 | `seed12/hybrid/finalmix/finalmix/area37` | `ex233_area37.aig` |
| 38 | 669 | `seed12/hybrid/finalmix/finalmix/area38` | `ex233_area38.aig` |
| 42 | 666 | `seed12/hybrid/products/products/d42p1` | `ex233_d42p1.aig` |
| 76 | 586 | `seed12/hybrid/finalmix/finalmix/area77` | `ex233_area77.aig` |
| 77 | 584 | `seed12/hybrid/finalmix/finalmix/depth78` | `ex233_depth78.aig` |
| 78 | 579 | `seed12/hybrid/products/products/d78p2` | `ex233_d78p2.aig` |
| 93 | 531 | `seed12/hybrid/products/products/d93p2` | `ex233_d93p2.aig` |
| 101 | 510 | `seed12/hybrid/refine/refine/p0c19` | `ex233_care19.aig` |
| 103 | 507 | `seed12/hybrid/refine/refine/p1c19` | `ex233_care19.aig` |
| 104 | 506 | `seed12/hybrid/refine/refine/p1c20` | `ex233_care20.aig` |
| 112 | 488 | `seed12/hybrid/finalmix/finalmix/depth115` | `ex233_depth115.aig` |
| 115 | 487 | `seed12/hybrid/products/products/d115p1` | `ex233_d115p1.aig` |

### ex234

score 88.30 · VBS depths 20 · covered 20 · front steps 17 · min depth 12 (2082 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2082 | `seed12/hybrid/large/large/d12p0` | `ex234_d12p0.aig` |
| 13 | 1893 | `seed12/hybrid/follow/follow/d13p0` | `ex234_d13p0.aig` |
| 15 | 1606 | `seed12/hybrid/follow/follow/d15p0` | `ex234_d15p0.aig` |
| 16 | 1494 | `seed12/hybrid/follow/follow/d16p0` | `ex234_d16p0.aig` |
| 18 | 1059 | `seed12/hybrid/refine/refine/p1c4` | `ex234_care4.aig` |
| 19 | 968 | `seed12/hybrid/refine/refine/p0c5` | `ex234_care5.aig` |
| 22 | 894 | `seed12/hybrid/products/products/d22p1` | `ex234_d22p1.aig` |
| 23 | 884 | `seed12/hybrid/products/products/d23p1` | `ex234_d23p1.aig` |
| 25 | 777 | `seed12/hybrid/finalmix/finalmix/area25` | `ex234_area25.aig` |
| 26 | 768 | `seed12/hybrid/finalmix/finalmix/area26` | `ex234_area26.aig` |
| 27 | 737 | `seed12/hybrid/refine/refine/p0c11` | `ex234_care11.aig` |
| 28 | 713 | `seed12/hybrid/flexmid/flexmid/d28p0` | `ex234_d28p0.aig` |
| 29 | 694 | `seed12/hybrid/products/products/d29p1` | `ex234_d29p1.aig` |
| 31 | 682 | `seed12/hybrid/products/products/d31p3` | `ex234_d31p3.aig` |
| 32 | 677 | `seed12/hybrid/products/products/d32p3` | `ex234_d32p3.aig` |
| 35 | 670 | `seed12/hybrid/products/products/d35p2` | `ex234_d35p2.aig` |
| 38 | 666 | `seed12/hybrid/finalmix/finalmix/area38` | `ex234_area38.aig` |

### ex235

score 102.31 · VBS depths 16 · covered 16 · front steps 17 · min depth 13 (1994 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1994 | `seed12/hybrid/finalmix/finalmix/area13` | `ex235_area13.aig` |
| 14 | 1941 | `seed12/hybrid/follow/follow/d14p0` | `ex235_d14p0.aig` |
| 15 | 1631 | `seed12/hybrid/finalmix/finalmix/area15` | `ex235_area15.aig` |
| 16 | 1629 | `seed12/hybrid/follow/follow/d16p0` | `ex235_d16p0.aig` |
| 17 | 1539 | `seed12/hybrid/finalmix/finalmix/area17` | `ex235_area17.aig` |
| 18 | 984 | `seed12/hybrid/refine/refine/p1c5` | `ex235_care5.aig` |
| 19 | 932 | `seed12/hybrid/finalmix/finalmix/area19` | `ex235_area19.aig` |
| 20 | 920 | `seed12/hybrid/finalmix/finalmix/area20` | `ex235_area20.aig` |
| 21 | 908 | `seed12/hybrid/finalmix/finalmix/area21` | `ex235_area21.aig` |
| 22 | 896 | `seed12/hybrid/refine/refine/p1c9` | `ex235_care9.aig` |
| 25 | 825 | `seed12/hybrid/finalmix/finalmix/area25` | `ex235_area25.aig` |
| 27 | 799 | `seed12/hybrid/finalmix/finalmix/area27` | `ex235_area27.aig` |
| 29 | 756 | `seed12/hybrid/finalmix/finalmix/area29` | `ex235_area29.aig` |
| 31 | 747 | `seed12/hybrid/finalmix/finalmix/area31` | `ex235_area31.aig` |
| 33 | 738 | `seed12/hybrid/finalmix/finalmix/area33` | `ex235_area33.aig` |
| 38 | 731 | `seed12/hybrid/finalmix/finalmix/area39` | `ex235_area39.aig` |
| 40 | 727 | `seed12/hybrid/finalmix/finalmix/area40` | `ex235_area40.aig` |

### ex236

score 98.15 · VBS depths 27 · covered 27 · front steps 13 · min depth 12 (1276 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1276 | `seed12/hybrid/fuse/fuse/area12` | `ex236_area12.aig` |
| 13 | 1268 | `seed12/hybrid/follow/follow/d13p0` | `ex236_d13p0.aig` |
| 14 | 1266 | `seed12/hybrid/finalmix/finalmix/area14` | `ex236_area14.aig` |
| 17 | 889 | `seed12/hybrid/refine/refine/p0c3` | `ex236_care3.aig` |
| 19 | 837 | `seed12/hybrid/products/products/d19p1` | `ex236_d19p1.aig` |
| 20 | 823 | `seed12/hybrid/refine/refine/p0c5` | `ex236_care5.aig` |
| 22 | 810 | `seed12/hybrid/products/products/d22p1` | `ex236_d22p1.aig` |
| 25 | 806 | `seed12/hybrid/products/products/d25p0` | `ex236_d25p0.aig` |
| 32 | 759 | `seed12/hybrid/refine/refine/p1c8` | `ex236_care8.aig` |
| 34 | 746 | `seed12/hybrid/refine/refine/p1c9` | `ex236_care9.aig` |
| 36 | 739 | `seed12/hybrid/finalmix/finalmix/depth39` | `ex236_depth39.aig` |
| 39 | 732 | `seed12/hybrid/finalmix/finalmix/area39` | `ex236_area39.aig` |
| 41 | 710 | `seed12/hybrid/finalmix/finalmix/area41` | `ex236_area41.aig` |

### ex237

score 93.30 · VBS depths 27 · covered 27 · front steps 18 · min depth 14 (3147 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3147 | `seed12/hybrid/finalmix/finalmix/area14` | `ex237_area14.aig` |
| 16 | 3074 | `seed12/hybrid/fuse/fuse/area16` | `ex237_area16.aig` |
| 17 | 2006 | `seed12/hybrid/follow/follow/d17p0` | `ex237_d17p0.aig` |
| 19 | 1103 | `seed12/hybrid/follow/follow/d19p0` | `ex237_d19p0.aig` |
| 20 | 1060 | `seed12/hybrid/refine/refine/p1c4` | `ex237_care4.aig` |
| 21 | 1039 | `seed12/hybrid/refine/refine/p1c5` | `ex237_care5.aig` |
| 22 | 1024 | `seed12/hybrid/refine/refine/p1c6` | `ex237_care6.aig` |
| 23 | 1018 | `seed12/hybrid/refine/refine/p1c7` | `ex237_care7.aig` |
| 24 | 1009 | `seed12/hybrid/refine/refine/p1c8` | `ex237_care8.aig` |
| 26 | 1001 | `seed12/hybrid/refine/refine/p1c9` | `ex237_care9.aig` |
| 27 | 923 | `seed12/hybrid/finalmix/finalmix/area27` | `ex237_area27.aig` |
| 28 | 903 | `seed12/hybrid/finalmix/finalmix/area28` | `ex237_area28.aig` |
| 34 | 862 | `seed12/hybrid/finalmix/finalmix/area34` | `ex237_area34.aig` |
| 35 | 835 | `seed12/hybrid/finalmix/finalmix/area35` | `ex237_area35.aig` |
| 37 | 823 | `seed12/hybrid/finalmix/finalmix/area37` | `ex237_area37.aig` |
| 41 | 808 | `seed12/hybrid/products/products/d41p1` | `ex237_d41p1.aig` |
| 44 | 799 | `seed12/hybrid/products/products/d44p1` | `ex237_d44p1.aig` |
| 50 | 791 | `seed12/hybrid/refine/refine/p0c21` | `ex237_care21.aig` |

### ex238

score 108.30 · VBS depths 20 · covered 20 · front steps 13 · min depth 12 (1506 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1506 | `seed12/hybrid/flexmid/flexmid/d12p0` | `ex238_d12p0.aig` |
| 13 | 1336 | `seed12/hybrid/follow/follow/d13p0` | `ex238_d13p0.aig` |
| 18 | 971 | `seed12/hybrid/finalmix/finalmix/depth18` | `ex238_depth18.aig` |
| 19 | 959 | `seed12/hybrid/finalmix/finalmix/area19` | `ex238_area19.aig` |
| 20 | 933 | `seed12/hybrid/finalmix/finalmix/area20` | `ex238_area20.aig` |
| 21 | 928 | `seed12/hybrid/finalmix/finalmix/area21` | `ex238_area21.aig` |
| 23 | 921 | `seed12/hybrid/finalmix/finalmix/area23` | `ex238_area23.aig` |
| 27 | 826 | `seed12/hybrid/finalmix/finalmix/area27` | `ex238_area27.aig` |
| 29 | 789 | `seed12/hybrid/finalmix/finalmix/area29` | `ex238_area29.aig` |
| 30 | 778 | `seed12/hybrid/finalmix/finalmix/area30` | `ex238_area30.aig` |
| 32 | 775 | `seed12/hybrid/finalmix/finalmix/area32` | `ex238_area32.aig` |
| 39 | 771 | `seed12/hybrid/finalmix/finalmix/area39` | `ex238_area39.aig` |
| 42 | 761 | `seed12/hybrid/finalmix/finalmix/area43` | `ex238_area43.aig` |

### ex239

score 92.73 · VBS depths 15 · covered 15 · front steps 18 · min depth 14 (3266 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3266 | `seed12/hybrid/fuse/fuse/area14` | `ex239_area14.aig` |
| 15 | 3245 | `seed12/hybrid/finalmix/finalmix/area15` | `ex239_area15.aig` |
| 16 | 2921 | `seed12/hybrid/finalmix/finalmix/area16` | `ex239_area16.aig` |
| 17 | 2778 | `seed12/hybrid/finalmix/finalmix/area17` | `ex239_area17.aig` |
| 18 | 1364 | `seed12/hybrid/finalmix/finalmix/area18` | `ex239_area18.aig` |
| 19 | 1322 | `seed12/hybrid/follow/follow/d19p0` | `ex239_d19p0.aig` |
| 21 | 1297 | `seed12/hybrid/follow/follow/d21p0` | `ex239_d21p0.aig` |
| 23 | 1288 | `seed12/hybrid/follow/follow/d23p0` | `ex239_d23p0.aig` |
| 26 | 1046 | `seed12/hybrid/finalmix/finalmix/area26` | `ex239_area26.aig` |
| 27 | 1032 | `seed12/hybrid/finalmix/finalmix/area27` | `ex239_area27.aig` |
| 29 | 1021 | `seed12/hybrid/finalmix/finalmix/area29` | `ex239_area29.aig` |
| 30 | 1005 | `seed12/hybrid/refine/refine/p1c11` | `ex239_care11.aig` |
| 32 | 960 | `seed12/hybrid/refine/refine/p1c12` | `ex239_care12.aig` |
| 33 | 949 | `seed12/hybrid/refine/refine/p1slack33` | `ex239_slack33.aig` |
| 36 | 923 | `seed12/hybrid/flexmid/flexmid/d36p0` | `ex239_d36p0.aig` |
| 47 | 864 | `seed12/hybrid/refine/refine/p1c15` | `ex239_care15.aig` |
| 49 | 854 | `seed12/hybrid/refine/refine/p1c16` | `ex239_care16.aig` |
| 50 | 850 | `seed12/hybrid/products/products/d50p1` | `ex239_d50p1.aig` |

### ex240

score 99.09 · VBS depths 32 · covered 32 · front steps 16 · min depth 14 (1468 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1468 | `seed12/hybrid/follow/follow/d14p0` | `ex240_d14p0.aig` |
| 15 | 1417 | `seed12/hybrid/follow/follow/d15p0` | `ex240_d15p0.aig` |
| 16 | 1383 | `seed12/hybrid/finalmix/finalmix/area16` | `ex240_area16.aig` |
| 18 | 1100 | `seed12/hybrid/finalmix/finalmix/area18` | `ex240_area18.aig` |
| 20 | 434 | `seed12/hybrid/finalmix/finalmix/depth20` | `ex240_depth20.aig` |
| 21 | 422 | `seed12/hybrid/products/products/d21p5` | `ex240_d21p5.aig` |
| 22 | 402 | `seed12/hybrid/finalmix/finalmix/area22` | `ex240_area22.aig` |
| 23 | 387 | `seed12/hybrid/products/products/d23p7` | `ex240_d23p7.aig` |
| 27 | 338 | `seed12/hybrid/finalmix/finalmix/area27` | `ex240_area27.aig` |
| 30 | 310 | `seed12/hybrid/finalmix/finalmix/area30` | `ex240_area30.aig` |
| 32 | 309 | `seed12/hybrid/flex/flex/d32p0` | `ex240_d32p0.aig` |
| 34 | 297 | `seed12/hybrid/finalmix/finalmix/area34` | `ex240_area34.aig` |
| 35 | 295 | `seed12/hybrid/finalmix/finalmix/area35` | `ex240_area35.aig` |
| 38 | 294 | `seed12/hybrid/flex/flex/d38p2` | `ex240_d38p2.aig` |
| 40 | 290 | `seed12/hybrid/flex/flex/d40p0` | `ex240_d40p0.aig` |
| 44 | 281 | `seed12/hybrid/finalmix/finalmix/area44` | `ex240_area44.aig` |

### ex241

score 92.27 · VBS depths 15 · covered 15 · front steps 10 · min depth 12 (834 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 834 | `seed12/hybrid/finalmix/finalmix/area12` | `ex241_area12.aig` |
| 13 | 818 | `seed12/hybrid/products/products/d13p0` | `ex241_d13p0.aig` |
| 15 | 326 | `seed12/hybrid/products/products/d15p3` | `ex241_d15p3.aig` |
| 16 | 254 | `seed12/hybrid/finalmix/finalmix/area16` | `ex241_area16.aig` |
| 17 | 249 | `seed12/hybrid/fuse/fuse/area17` | `ex241_area17.aig` |
| 18 | 237 | `seed11/hybrid/fuse/fuse/tight18` | `ex241_tight18.aig` |
| 19 | 225 | `seed12/hybrid/extract/extract/d19r2` | `ex241-19.aig` |
| 20 | 221 | `seed12/hybrid/flex/flex/d20p1` | `ex241_d20p1.aig` |
| 21 | 217 | `seed12/hybrid/products/products/d21p8` | `ex241_d21p8.aig` |
| 25 | 214 | `seed12/hybrid/products/products/d25p5` | `ex241_d25p5.aig` |

### ex242

score 90.40 · VBS depths 15 · covered 15 · front steps 11 · min depth 12 (666 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 666 | `seed12/hybrid/flexmid/flexmid/d12p1` | `ex242_d12p1.aig` |
| 13 | 648 | `seed12/hybrid/products/products/d13p2` | `ex242_d13p2.aig` |
| 16 | 307 | `seed12/hybrid/products/products/d16p1` | `ex242_d16p1.aig` |
| 17 | 279 | `seed12/hybrid/products/products/d17p6` | `ex242_d17p6.aig` |
| 18 | 268 | `seed12/hybrid/finalmix/finalmix/area18` | `ex242_area18.aig` |
| 19 | 252 | `seed12/hybrid/extract/extract/d19r2` | `ex242-19.aig` |
| 20 | 247 | `seed12/hybrid/products/products/d20p1` | `ex242_d20p1.aig` |
| 22 | 240 | `seed12/hybrid/finalmix/finalmix/area22` | `ex242_area22.aig` |
| 23 | 236 | `seed12/hybrid/finalmix/finalmix/area23` | `ex242_area23.aig` |
| 24 | 232 | `seed12/hybrid/extract/extract/d24r2` | `ex242-24.aig` |
| 29 | 229 | `seed12/hybrid/flex/flex/d29p0` | `ex242_d29p0.aig` |

### ex243

score 166.19 · VBS depths 78 · covered 78 · front steps 16 · min depth 14 (2282 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2282 | `seed12/hybrid/follow/follow/d14p0` | `ex243_d14p0.aig` |
| 15 | 2050 | `seed12/hybrid/follow/follow/d15p0` | `ex243_d15p0.aig` |
| 16 | 1426 | `seed12/hybrid/follow/follow/d16p0` | `ex243_d16p0.aig` |
| 17 | 953 | `seed12/hybrid/refine/refine/p1c3` | `ex243_care3.aig` |
| 18 | 946 | `seed12/hybrid/finalmix/finalmix/area18` | `ex243_area18.aig` |
| 19 | 940 | `seed12/hybrid/fuse/fuse/area19` | `ex243_area19.aig` |
| 20 | 937 | `seed12/hybrid/refine/refine/p0c6` | `ex243_care6.aig` |
| 47 | 607 | `seed12/hybrid/products/products/d47p0` | `ex243_d47p0.aig` |
| 51 | 558 | `seed12/hybrid/products/products/d51p3` | `ex243_d51p3.aig` |
| 55 | 514 | `seed12/hybrid/finalmix/finalmix/depth57` | `ex243_depth57.aig` |
| 56 | 508 | `seed12/hybrid/extract/extract/d56r2` | `ex243-56.aig` |
| 57 | 504 | `seed12/hybrid/extract/extract/d57r2` | `ex243-57.aig` |
| 61 | 491 | `seed12/hybrid/extract/extract/d61r2` | `ex243-61.aig` |
| 62 | 487 | `seed12/hybrid/extract/extract/d62r2` | `ex243-62.aig` |
| 63 | 482 | `seed12/hybrid/finalmix/finalmix/area63` | `ex243_area63.aig` |
| 71 | 479 | `seed12/hybrid/extract/extract/d71r2` | `ex243-71.aig` |

### ex244

score 88.53 · VBS depths 17 · covered 17 · front steps 12 · min depth 11 (497 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 497 | `seed12/hybrid/products/products/d11p0` | `ex244_d11p0.aig` |
| 12 | 452 | `seed12/hybrid/products/products/d12p3` | `ex244_d12p3.aig` |
| 13 | 324 | `seed12/hybrid/products/products/d13p6` | `ex244_d13p6.aig` |
| 14 | 309 | `seed12/hybrid/extract/extract/d14r2` | `ex244-14.aig` |
| 15 | 297 | `seed12/hybrid/products/products/d15p1` | `ex244_d15p1.aig` |
| 16 | 259 | `seed12/hybrid/flex/flex/d16p3` | `ex244_d16p3.aig` |
| 17 | 254 | `seed12/hybrid/products/products/d17p1` | `ex244_d17p1.aig` |
| 20 | 215 | `seed12/hybrid/products/products/d20p3` | `ex244_d20p3.aig` |
| 23 | 196 | `seed12/hybrid/products/products/d23p5` | `ex244_d23p5.aig` |
| 25 | 189 | `seed12/hybrid/flex/flex/d25p2` | `ex244_d25p2.aig` |
| 31 | 186 | `seed12/hybrid/products/products/d31p4` | `ex244_d31p4.aig` |
| 32 | 182 | `seed12/hybrid/extract/extract/d32r2` | `ex244-32.aig` |

### ex245

score 80.85 · VBS depths 20 · covered 20 · front steps 17 · min depth 12 (1040 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1040 | `seed12/hybrid/refine/refine/p1c0` | `ex245_care0.aig` |
| 13 | 976 | `seed12/hybrid/finalmix/finalmix/area13` | `ex245_area13.aig` |
| 14 | 754 | `seed12/hybrid/finalmix/finalmix/area14` | `ex245_area14.aig` |
| 15 | 696 | `seed12/hybrid/finalmix/finalmix/area15` | `ex245_area15.aig` |
| 16 | 591 | `seed12/hybrid/finalmix/finalmix/area16` | `ex245_area16.aig` |
| 17 | 470 | `seed12/hybrid/refine/refine/p0c5` | `ex245_care5.aig` |
| 18 | 444 | `seed12/hybrid/refine/refine/p0c6` | `ex245_care6.aig` |
| 19 | 427 | `seed12/hybrid/products/products/d19p4` | `ex245_d19p4.aig` |
| 20 | 359 | `seed12/hybrid/flex/flex/d20p3` | `ex245_d20p3.aig` |
| 21 | 350 | `seed12/hybrid/products/products/d21p7` | `ex245_d21p7.aig` |
| 22 | 330 | `seed12/hybrid/finalmix/finalmix/area22` | `ex245_area22.aig` |
| 23 | 303 | `seed12/hybrid/products/products/d23p4` | `ex245_d23p4.aig` |
| 27 | 283 | `seed12/hybrid/finalmix/finalmix/area27` | `ex245_area27.aig` |
| 28 | 268 | `seed12/hybrid/finalmix/finalmix/area28` | `ex245_area28.aig` |
| 30 | 260 | `seed12/hybrid/flex/flex/d30p1` | `ex245_d30p1.aig` |
| 34 | 259 | `seed12/hybrid/flex/flex/d34p2` | `ex245_d34p2.aig` |
| 37 | 258 | `seed12/hybrid/flex/flex/d37p0` | `ex245_d37p0.aig` |

### ex246

score 85.73 · VBS depths 11 · covered 11 · front steps 11 · min depth 11 (484 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 484 | `seed12/hybrid/products/products/d11p3` | `ex246_d11p3.aig` |
| 12 | 220 | `seed12/hybrid/products/products/d12p11` | `ex246_d12p11.aig` |
| 13 | 216 | `seed12/hybrid/products/products/d13p3` | `ex246_d13p3.aig` |
| 14 | 175 | `seed12/hybrid/products/products/d14p12` | `ex246_d14p12.aig` |
| 15 | 169 | `seed11/hybrid/refine/refine/p1c4` | `ex246_care4.aig` |
| 16 | 160 | `seed12/hybrid/extract/extract/d16r2` | `ex246-16.aig` |
| 17 | 153 | `seed12/hybrid/extract/extract/d17r2` | `ex246-17.aig` |
| 18 | 149 | `seed12/hybrid/extract/extract/d18r2` | `ex246-18.aig` |
| 19 | 144 | `seed12/hybrid/extract/extract/d19r2` | `ex246-19.aig` |
| 20 | 143 | `seed12/hybrid/flex/flex/d20p4` | `ex246_d20p4.aig` |
| 21 | 142 | `seed12/hybrid/flex/flex/d21p0` | `ex246_d21p0.aig` |

### ex247

score 93.00 · VBS depths 16 · covered 16 · front steps 9 · min depth 11 (425 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 425 | `seed12/hybrid/finalmix/finalmix/depth11` | `ex247_depth11.aig` |
| 12 | 309 | `seed12/hybrid/extract/extract/d12r2` | `ex247-12.aig` |
| 13 | 292 | `seed12/hybrid/products/products/d13p6` | `ex247_d13p6.aig` |
| 14 | 174 | `seed12/hybrid/products/products/d14p9` | `ex247_d14p9.aig` |
| 15 | 165 | `seed12/hybrid/extract/extract/d15r2` | `ex247-15.aig` |
| 16 | 162 | `seed12/hybrid/refine/refine/p0slack16` | `ex247_slack16.aig` |
| 17 | 159 | `seed12/hybrid/flex/flex/d17p0` | `ex247_d17p0.aig` |
| 20 | 151 | `seed12/hybrid/products/products/d20p12` | `ex247_d20p12.aig` |
| 22 | 148 | `seed12/hybrid/flex/flex/d22p0` | `ex247_d22p0.aig` |

### ex248

score 98.88 · VBS depths 16 · covered 16 · front steps 9 · min depth 13 (377 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 377 | `seed12/hybrid/extract/extract/d13r2` | `ex248-13.aig` |
| 14 | 321 | `seed12/hybrid/refine/refine/p0c1` | `ex248_care1.aig` |
| 15 | 295 | `seed12/hybrid/finalmix/finalmix/area15` | `ex248_area15.aig` |
| 16 | 263 | `seed12/hybrid/finalmix/finalmix/area16` | `ex248_area16.aig` |
| 17 | 249 | `seed12/hybrid/products/products/d17p2` | `ex248_d17p2.aig` |
| 18 | 242 | `seed12/hybrid/refine/refine/p1c5` | `ex248_care5.aig` |
| 20 | 224 | `seed12/hybrid/products/products/d20p13` | `ex248_d20p13.aig` |
| 22 | 211 | `seed12/hybrid/products/products/d22p8` | `ex248_d22p8.aig` |
| 26 | 208 | `seed12/hybrid/products/products/d26p11` | `ex248_d26p11.aig` |

### ex249

score 86.18 · VBS depths 11 · covered 11 · front steps 7 · min depth 10 (239 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 239 | `seed12/hybrid/share/share/area10` | `ex249_area10.aig` |
| 11 | 204 | `seed12/hybrid/finalmix/finalmix/area11` | `ex249_area11.aig` |
| 12 | 144 | `seed12/hybrid/products/products/d12p2` | `ex249_d12p2.aig` |
| 13 | 137 | `seed12/hybrid/flex/flex/d13p3` | `ex249_d13p3.aig` |
| 14 | 127 | `seed12/hybrid/finalmix/finalmix/area14` | `ex249_area14.aig` |
| 15 | 125 | `seed12/hybrid/extract/extract/d15r2` | `ex249-15.aig` |
| 16 | 124 | `seed12/hybrid/extract/extract/d16r2` | `ex249-16.aig` |

### ex250

score 79.45 · VBS depths 20 · covered 20 · front steps 15 · min depth 13 (1302 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1302 | `seed12/hybrid/follow/follow/d13p0` | `ex250_d13p0.aig` |
| 14 | 639 | `seed12/hybrid/finalmix/finalmix/area14` | `ex250_area14.aig` |
| 16 | 504 | `seed12/hybrid/finalmix/finalmix/area16` | `ex250_area16.aig` |
| 17 | 404 | `seed12/hybrid/finalmix/finalmix/area17` | `ex250_area17.aig` |
| 18 | 379 | `seed12/hybrid/finalmix/finalmix/area18` | `ex250_area18.aig` |
| 19 | 367 | `seed12/hybrid/products/products/d19p7` | `ex250_d19p7.aig` |
| 24 | 364 | `seed12/hybrid/finalmix/finalmix/area24` | `ex250_area24.aig` |
| 25 | 359 | `seed12/hybrid/extract/extract/d25r2` | `ex250-25.aig` |
| 26 | 350 | `seed12/hybrid/fuse/fuse/area26` | `ex250_area26.aig` |
| 27 | 335 | `seed12/hybrid/finalmix/finalmix/area27` | `ex250_area27.aig` |
| 29 | 333 | `seed12/hybrid/products/products/d29p5` | `ex250_d29p5.aig` |
| 30 | 332 | `seed12/hybrid/fuse/fuse/area30` | `ex250_area30.aig` |
| 33 | 324 | `seed12/hybrid/products/products/d33p1` | `ex250_d33p1.aig` |
| 36 | 314 | `seed12/hybrid/finalmix/finalmix/area36` | `ex250_area36.aig` |
| 41 | 312 | `seed12/hybrid/products/products/d41p2` | `ex250_d41p2.aig` |

### ex251

score 163.50 · VBS depths 18 · covered 18 · front steps 13 · min depth 13 (2245 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2245 | `seed12/hybrid/finalmix/finalmix/area13` | `ex251_area13.aig` |
| 14 | 1799 | `seed12/hybrid/finalmix/finalmix/area14` | `ex251_area14.aig` |
| 15 | 1648 | `seed12/hybrid/follow/follow/d15p0` | `ex251_d15p0.aig` |
| 16 | 896 | `seed12/hybrid/fuse/fuse/area16` | `ex251_area16.aig` |
| 17 | 800 | `seed12/hybrid/finalmix/finalmix/area17` | `ex251_area17.aig` |
| 19 | 285 | `seed12/hybrid/refine/refine/p1slack19` | `ex251_slack19.aig` |
| 20 | 265 | `seed12/hybrid/extract/extract/d20r2` | `ex251-20.aig` |
| 21 | 254 | `seed12/hybrid/finalmix/finalmix/area21` | `ex251_area21.aig` |
| 22 | 248 | `seed12/hybrid/products/products/d22p3` | `ex251_d22p3.aig` |
| 23 | 240 | `seed12/hybrid/flex/flex/d23p0` | `ex251_d23p0.aig` |
| 24 | 237 | `seed12/hybrid/fuse/fuse/depth28` | `ex251_depth28.aig` |
| 26 | 234 | `seed12/hybrid/flex/flex/d26p5` | `ex251_d26p5.aig` |
| 28 | 232 | `seed11/hybrid/fuse/fuse/slack28` | `ex251_slack28.aig` |

### ex252

score 112.00 · VBS depths 13 · covered 13 · front steps 10 · min depth 13 (738 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 738 | `seed12/hybrid/finalmix/finalmix/area13` | `ex252_area13.aig` |
| 14 | 670 | `seed12/hybrid/finalmix/finalmix/area14` | `ex252_area14.aig` |
| 15 | 206 | `seed12/hybrid/products/products/d15p4` | `ex252_d15p4.aig` |
| 16 | 149 | `seed12/hybrid/extract/extract/d16r2` | `ex252-16.aig` |
| 17 | 146 | `seed12/hybrid/flex/flex/d17p0` | `ex252_d17p0.aig` |
| 18 | 141 | `seed9/gpu/dpheap/dpheap/base+abcd/dmin_polish` | `dmin_polish.aig` |
| 19 | 129 | `seed11/hybrid/fuse/fuse/slack19` | `ex252_slack19.aig` |
| 20 | 128 | `fam/gpu4/s2/d20_polish` | `d20_polish.aig` |
| 21 | 127 | `fam/gpu4/s2/d21_sweep` | `d21_sweep.aig` |
| 28 | 124 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |

### ex253

score 100.10 · VBS depths 10 · covered 10 · front steps 7 · min depth 12 (156 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 156 | `seed12/hybrid/flex/flex/d12p0` | `ex253_d12p0.aig` |
| 13 | 138 | `seed12/hybrid/extract/extract/d13r2` | `ex253-13.aig` |
| 14 | 134 | `seed12/hybrid/extract/extract/d14r2` | `ex253-14.aig` |
| 17 | 116 | `seed12/hybrid/refine/refine/p0fast18` | `ex253_fast18.aig` |
| 18 | 114 | `seed12/hybrid/extract/extract/d18r2` | `ex253-18.aig` |
| 19 | 113 | `seed11/hybrid/care/care/d20i6n5` | `ex253_d20i6n5.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 90.07 · VBS depths 30 · covered 30 · front steps 22 · min depth 14 (2797 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2797 | `seed12/hybrid/finalmix/finalmix/area14` | `ex254_area14.aig` |
| 15 | 858 | `seed12/hybrid/refine/refine/p0c1` | `ex254_care1.aig` |
| 16 | 821 | `seed12/hybrid/refine/refine/p1c2` | `ex254_care2.aig` |
| 18 | 743 | `seed12/hybrid/refine/refine/p1c3` | `ex254_care3.aig` |
| 19 | 735 | `seed12/hybrid/finalmix/finalmix/area19` | `ex254_area19.aig` |
| 20 | 722 | `seed12/hybrid/finalmix/finalmix/area20` | `ex254_area20.aig` |
| 22 | 698 | `seed12/hybrid/products/products/d22p2` | `ex254_d22p2.aig` |
| 25 | 560 | `seed12/hybrid/flexmid/flexmid/d25p0` | `ex254_d25p0.aig` |
| 26 | 411 | `seed12/hybrid/products/products/d26p7` | `ex254_d26p7.aig` |
| 27 | 410 | `seed12/hybrid/products/products/d27p7` | `ex254_d27p7.aig` |
| 28 | 397 | `seed12/hybrid/products/products/d28p6` | `ex254_d28p6.aig` |
| 29 | 384 | `seed11/hybrid/refine/refine/p0slack29` | `ex254_slack29.aig` |
| 31 | 378 | `seed12/hybrid/products/products/d31p0` | `ex254_d31p0.aig` |
| 32 | 364 | `seed12/hybrid/products/products/d32p5` | `ex254_d32p5.aig` |
| 35 | 343 | `seed12/hybrid/products/products/d35p1` | `ex254_d35p1.aig` |
| 38 | 336 | `seed12/hybrid/flex/flex/d38p2` | `ex254_d38p2.aig` |
| 40 | 323 | `seed12/hybrid/products/products/d40p1` | `ex254_d40p1.aig` |
| 41 | 315 | `seed12/hybrid/products/products/d41p6` | `ex254_d41p6.aig` |
| 45 | 310 | `seed12/hybrid/products/products/d45p3` | `ex254_d45p3.aig` |
| 47 | 306 | `seed12/hybrid/products/products/d47p6` | `ex254_d47p6.aig` |
| 52 | 302 | `seed12/hybrid/products/products/d52p5` | `ex254_d52p5.aig` |
| 53 | 297 | `seed12/hybrid/flex/flex/d53p0` | `ex254_d53p0.aig` |

### ex255

score 83.17 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (168 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 168 | `seed12/hybrid/products/products/d8p6` | `ex255_d8p6.aig` |
| 9 | 120 | `seed12/hybrid/products/products/d9p10` | `ex255_d9p10.aig` |
| 10 | 90 | `seed9/hybrid/wire/wire/d10n91l10i0` | `ex255_1_10_0.aig` |
| 11 | 83 | `seed12/gpu/fapair/fapair/s96care/dmin_polish` | `dmin_polish.aig` |
| 12 | 81 | `seed12/gpu/fapair/fapair/s96care/d12_polish` | `d12_polish.aig` |
| 13 | 79 | `seed12/gpu/fapair/fapair/s96care/d13_polish` | `d13_polish.aig` |
| 14 | 75 | `seed12/hybrid/products/products/d14p4` | `ex255_d14p4.aig` |

### ex256

score 84.67 · VBS depths 9 · covered 9 · front steps 9 · min depth 10 (719 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 719 | `seed12/hybrid/finalmix/finalmix/area10` | `ex256_area10.aig` |
| 11 | 389 | `seed12/hybrid/products/products/d11p4` | `ex256_d11p4.aig` |
| 12 | 298 | `seed12/hybrid/products/products/d12p5` | `ex256_d12p5.aig` |
| 13 | 159 | `seed12/hybrid/products/products/d13p4` | `ex256_d13p4.aig` |
| 14 | 149 | `seed12/hybrid/extract/extract/d14r2` | `ex256-14.aig` |
| 15 | 144 | `seed12/hybrid/extract/extract/d15r2` | `ex256-15.aig` |
| 16 | 140 | `seed12/hybrid/extract/extract/d16r2` | `ex256-16.aig` |
| 18 | 137 | `seed12/hybrid/extract/extract/d18r2` | `ex256-18.aig` |
| 20 | 136 | `seed9/hybrid/wire/wire/d20n137l20i0` | `ex256_7_20_0.aig` |

### ex257

score 90.27 · VBS depths 11 · covered 11 · front steps 12 · min depth 13 (3441 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3441 | `seed12/hybrid/fuse/fuse/area13` | `ex257_area13.aig` |
| 14 | 1404 | `seed12/hybrid/follow/follow/d14p0` | `ex257_d14p0.aig` |
| 15 | 259 | `seed12/hybrid/flex/flex/d15p0` | `ex257_d15p0.aig` |
| 16 | 242 | `seed12/hybrid/extract/extract/d16r2` | `ex257-16.aig` |
| 17 | 234 | `seed12/hybrid/refine/refine/p0c4` | `ex257_care4.aig` |
| 18 | 230 | `seed12/hybrid/extract/extract/d18r2` | `ex257-18.aig` |
| 19 | 226 | `seed12/hybrid/extract/extract/d19r2` | `ex257-19.aig` |
| 20 | 225 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 224 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 220 | `seed12/hybrid/flex/flex/d22p4` | `ex257_d22p4.aig` |
| 23 | 218 | `seed12/seed/faroute/faroute/s1797` | `ex257-L23.aig` |
| 24 | 216 | `seed12/gpu/faroute/faroute/s357/d24_polish` | `d24_polish.aig` |

### ex258

score 92.20 · VBS depths 15 · covered 15 · front steps 11 · min depth 15 (10657 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10657 | `seed9/hybrid/recover/recover/L15` | `ex258_L15.aig` |
| 16 | 4954 | `seed12/hybrid/finalmix/finalmix/area16` | `ex258_area16.aig` |
| 17 | 368 | `seed7/gpu/sub/sub/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 349 | `seed12/hybrid/extract/extract/d18r2` | `ex258-18.aig` |
| 19 | 339 | `seed12/hybrid/extract/extract/d19r2` | `ex258-19.aig` |
| 20 | 335 | `seed12/hybrid/extract/extract/d20r2` | `ex258-20.aig` |
| 21 | 329 | `seed12/hybrid/extract/extract/d21r2` | `ex258-21.aig` |
| 22 | 325 | `seed11/hybrid/finalcare/finalcare/d22i7n1` | `ex258d22i7n1.aig` |
| 23 | 321 | `seed11/hybrid/care/care/d23i8n2` | `ex258_d23i8n2.aig` |
| 24 | 316 | `seed12/hybrid/products/products/d24p6` | `ex258_d24p6.aig` |
| 27 | 311 | `seed12/gpu/faroute/faroute/s147/d27_polish` | `d27_polish.aig` |

### ex259

score 101.07 · VBS depths 14 · covered 14 · front steps 14 · min depth 17 (43197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43197 | `seed7/hybrid/wide/remap/L17` | `ex259_l17.aig` |
| 18 | 11236 | `seed9/gpu/recover/recover/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 479 | `seed12/hybrid/extract/extract/d19r2` | `ex259-19.aig` |
| 20 | 471 | `seed11/hybrid/finalcare/finalcare/d20i3n1` | `ex259d20i3n1.aig` |
| 21 | 457 | `seed12/hybrid/extract/extract/d21r2` | `ex259-21.aig` |
| 22 | 449 | `seed12/hybrid/extract/extract/d22r2` | `ex259-22.aig` |
| 23 | 438 | `seed12/hybrid/extract/extract/d23r2` | `ex259-23.aig` |
| 25 | 435 | `seed10/hybrid/splice/splice/tight25` | `ex259_tight25.aig` |
| 26 | 432 | `seed11/hybrid/finalcare/finalcare/d26i9n1` | `ex259d26i9n1.aig` |
| 27 | 431 | `seed10/hybrid/splice/splice/tight27` | `ex259_tight27.aig` |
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

score 106.31 · VBS depths 13 · covered 13 · front steps 12 · min depth 10 (438 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 438 | `seed12/hybrid/refine/refine/p1c0` | `ex261_care0.aig` |
| 11 | 298 | `seed12/hybrid/products/products/d11p6` | `ex261_d11p6.aig` |
| 12 | 189 | `seed12/hybrid/products/products/d12p9` | `ex261_d12p9.aig` |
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

score 108.80 · VBS depths 15 · covered 15 · front steps 12 · min depth 13 (995 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 995 | `seed12/hybrid/refine/refine/p0c0` | `ex262_care0.aig` |
| 14 | 967 | `seed12/hybrid/finalmix/finalmix/area14` | `ex262_area14.aig` |
| 15 | 589 | `seed12/hybrid/finalmix/finalmix/area15` | `ex262_area15.aig` |
| 16 | 246 | `seed11/hybrid/finalcare/finalcare/d16i2n0` | `ex262d16i2n0.aig` |
| 17 | 237 | `seed11/hybrid/care/care/d17i4n3` | `ex262_d17i4n3.aig` |
| 18 | 233 | `seed12/hybrid/flex/flex/d18p3` | `ex262_d18p3.aig` |
| 19 | 225 | `seed12/hybrid/refine/refine/p1c6` | `ex262_care6.aig` |
| 20 | 223 | `seed12/hybrid/extract/extract/d20r2` | `ex262-20.aig` |
| 21 | 222 | `seed12/hybrid/extract/extract/d21r2` | `ex262-21.aig` |
| 22 | 221 | `seed12/hybrid/flex/flex/d22p4` | `ex262_d22p4.aig` |
| 23 | 220 | `seed11/hybrid/care/care/d23i10n1` | `ex262_d23i10n1.aig` |
| 28 | 215 | `seed12/hybrid/refine/refine/p0c11` | `ex262_care11.aig` |

### ex263

score 90.59 · VBS depths 17 · covered 17 · front steps 12 · min depth 15 (5049 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5049 | `seed12/hybrid/finalmix/finalmix/area15` | `ex263_area15.aig` |
| 16 | 2533 | `seed12/hybrid/finalmix/finalmix/area16` | `ex263_area16.aig` |
| 17 | 355 | `seed11/hybrid/refine/refine/p0c2` | `ex263_care2.aig` |
| 18 | 346 | `seed12/hybrid/flex/flex/d18p3` | `ex263_d18p3.aig` |
| 19 | 337 | `seed12/hybrid/extract/extract/d19r2` | `ex263-19.aig` |
| 20 | 330 | `seed12/hybrid/refine/refine/p0c5` | `ex263_care5.aig` |
| 21 | 320 | `seed12/hybrid/extract/extract/d21r2` | `ex263-21.aig` |
| 23 | 317 | `seed12/hybrid/extract/extract/d23r2` | `ex263-23.aig` |
| 24 | 315 | `seed12/hybrid/products/products/d25p5` | `ex263_d25p5.aig` |
| 26 | 314 | `seed12/hybrid/extract/extract/d26r2` | `ex263-26.aig` |
| 27 | 313 | `seed11/hybrid/care/care/d27i12n1` | `ex263_d27i12n1.aig` |
| 75 | 310 | `seed12/hybrid/products/products/d77p1` | `ex263_d77p1.aig` |

### ex264

score 89.00 · VBS depths 21 · covered 21 · front steps 15 · min depth 17 (24448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 24448 | `seed7/hybrid/wide/remap/L17` | `ex264_l17.aig` |
| 18 | 13562 | `seed7/hybrid/wide/remap/L18` | `ex264_l18.aig` |
| 19 | 474 | `seed12/hybrid/extract/extract/d19r2` | `ex264-19.aig` |
| 20 | 458 | `seed12/hybrid/extract/extract/d20r2` | `ex264-20.aig` |
| 21 | 443 | `seed12/hybrid/refine/refine/p0c4` | `ex264_care4.aig` |
| 22 | 441 | `seed12/hybrid/flex/flex/d22p0` | `ex264_d22p0.aig` |
| 23 | 437 | `seed12/hybrid/products/products/d23p7` | `ex264_d23p7.aig` |
| 24 | 432 | `seed12/hybrid/flex/flex/d24p2` | `ex264_d24p2.aig` |
| 25 | 430 | `seed12/hybrid/refine/refine/p0c8` | `ex264_care8.aig` |
| 26 | 429 | `seed11/hybrid/care/care/d26i9n1` | `ex264_d26i9n1.aig` |
| 28 | 425 | `seed12/hybrid/extract/extract/d28r2` | `ex264-28.aig` |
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

score 86.42 · VBS depths 12 · covered 12 · front steps 10 · min depth 8 (152 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 152 | `seed12/hybrid/products/products/d8p7` | `ex266_d8p7.aig` |
| 9 | 100 | `seed12/hybrid/products/products/d9p1` | `ex266_d9p1.aig` |
| 12 | 94 | `seed12/hybrid/flex/flex/d12p0` | `ex266_d12p0.aig` |
| 13 | 91 | `seed11/hybrid/paircare/paircare/d13i4n2` | `ex266d13i4n2.aig` |
| 15 | 87 | `seed12/hybrid/extract/extract/d15r2` | `ex266-15.aig` |
| 17 | 82 | `seed12/hybrid/finalmix/finalmix/depth18` | `ex266_depth18.aig` |
| 18 | 80 | `seed12/hybrid/extract/extract/d18r2` | `ex266-18.aig` |
| 20 | 79 | `seed9/hybrid/wire/wire/d18n85l20i1` | `ex266_5_20_1.aig` |
| 21 | 78 | `seed10/hybrid/splice/splice/fast22` | `ex266_fast22.aig` |
| 23 | 76 | `fam/gpu3/gpu3/L5/d23_sweep` | `d23_sweep.aig` |

### ex267

score 90.76 · VBS depths 21 · covered 21 · front steps 20 · min depth 10 (329 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 329 | `seed12/hybrid/products/products/d10p7` | `ex267_d10p7.aig` |
| 11 | 277 | `seed12/hybrid/finalmix/finalmix/area11` | `ex267_area11.aig` |
| 12 | 217 | `seed12/hybrid/flex/flex/d12p0` | `ex267_d12p0.aig` |
| 13 | 207 | `seed12/hybrid/products/products/d13p14` | `ex267_d13p14.aig` |
| 15 | 176 | `seed12/hybrid/products/products/d15p6` | `ex267_d15p6.aig` |
| 16 | 166 | `seed12/hybrid/finalmix/finalmix/area16` | `ex267_area16.aig` |
| 17 | 160 | `seed12/hybrid/products/products/d17p13` | `ex267_d17p13.aig` |
| 18 | 158 | `seed12/hybrid/refine/refine/p1slack18` | `ex267_slack18.aig` |
| 19 | 155 | `seed12/hybrid/products/products/d19p9` | `ex267_d19p9.aig` |
| 20 | 152 | `seed12/hybrid/products/products/d20p13` | `ex267_d20p13.aig` |
| 21 | 149 | `seed12/hybrid/finalmix/finalmix/area22` | `ex267_area22.aig` |
| 26 | 139 | `seed12/hybrid/extract/extract/d26r2` | `ex267-26.aig` |
| 27 | 138 | `seed11/hybrid/refine/refine/p0slack27` | `ex267_slack27.aig` |
| 28 | 133 | `seed12/hybrid/extract/extract/d28r2` | `ex267-28.aig` |
| 30 | 128 | `seed12/hybrid/refine/refine/p0c14` | `ex267_care14.aig` |
| 31 | 126 | `seed12/hybrid/refine/refine/p1c15` | `ex267_care15.aig` |
| 33 | 123 | `seed12/hybrid/extract/extract/d33r2` | `ex267-33.aig` |
| 35 | 121 | `seed10/hybrid/splice/splice/fast36` | `ex267_fast36.aig` |
| 36 | 120 | `seed10/hybrid/splice/splice/tight36` | `ex267_tight36.aig` |
| 38 | 119 | `fam/gpu4/s0/d43_polish` | `d43_polish.aig` |

### ex268

score 95.60 · VBS depths 30 · covered 30 · front steps 28 · min depth 12 (579 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 579 | `seed12/hybrid/products/products/d12p3` | `ex268_d12p3.aig` |
| 13 | 573 | `seed12/hybrid/products/products/d13p2` | `ex268_d13p2.aig` |
| 14 | 374 | `seed12/hybrid/products/products/d14p0` | `ex268_d14p0.aig` |
| 15 | 350 | `seed12/hybrid/refine/refine/p0c3` | `ex268_care3.aig` |
| 16 | 339 | `seed12/hybrid/finalmix/finalmix/area16` | `ex268_area16.aig` |
| 17 | 332 | `seed12/hybrid/products/products/d17p3` | `ex268_d17p3.aig` |
| 18 | 328 | `seed12/hybrid/products/products/d18p0` | `ex268_d18p0.aig` |
| 19 | 324 | `seed12/hybrid/finalmix/finalmix/area19` | `ex268_area19.aig` |
| 21 | 279 | `seed12/hybrid/refine/refine/p1c8` | `ex268_care8.aig` |
| 22 | 261 | `seed12/hybrid/products/products/d22p4` | `ex268_d22p4.aig` |
| 23 | 255 | `seed12/hybrid/flex/flex/d23p3` | `ex268_d23p3.aig` |
| 25 | 242 | `seed12/hybrid/fuse/fuse/area25` | `ex268_area25.aig` |
| 26 | 234 | `seed12/hybrid/products/products/d26p10` | `ex268_d26p10.aig` |
| 29 | 223 | `seed12/hybrid/products/products/d29p3` | `ex268_d29p3.aig` |
| 35 | 222 | `seed12/hybrid/products/products/d35p3` | `ex268_d35p3.aig` |
| 36 | 201 | `seed12/hybrid/finalmix/finalmix/depth36` | `ex268_depth36.aig` |
| 38 | 192 | `seed12/hybrid/finalmix/finalmix/area38` | `ex268_area38.aig` |
| 39 | 189 | `seed12/hybrid/finalmix/finalmix/depth40` | `ex268_depth40.aig` |
| 40 | 185 | `seed12/hybrid/refine/refine/p0c19` | `ex268_care19.aig` |
| 43 | 183 | `seed12/hybrid/flex/flex/d43p2` | `ex268_d43p2.aig` |
| 44 | 181 | `seed12/hybrid/fuse/fuse/area44` | `ex268_area44.aig` |
| 45 | 179 | `seed12/hybrid/flex/flex/d45p3` | `ex268_d45p3.aig` |
| 48 | 174 | `seed12/hybrid/flex/flex/d48p5` | `ex268_d48p5.aig` |
| 49 | 173 | `seed12/hybrid/flex/flex/d49p0` | `ex268_d49p0.aig` |
| 50 | 171 | `seed12/hybrid/flex/flex/d50p1` | `ex268_d50p1.aig` |
| 51 | 170 | `seed12/hybrid/flex/flex/d51p2` | `ex268_d51p2.aig` |
| 55 | 169 | `seed11/hybrid/fuse/fuse/tight55` | `ex268_tight55.aig` |
| 56 | 168 | `seed11/hybrid/paircare/paircare/d56i27n0` | `ex268d56i27n0.aig` |

### ex269

score 104.28 · VBS depths 50 · covered 50 · front steps 31 · min depth 14 (1429 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1429 | `seed12/hybrid/follow/follow/d14p0` | `ex269_d14p0.aig` |
| 15 | 1360 | `seed12/hybrid/flexmid/flexmid/d15p0` | `ex269_d15p0.aig` |
| 16 | 1336 | `seed12/hybrid/follow/follow/d16p0` | `ex269_d16p0.aig` |
| 19 | 535 | `seed12/hybrid/extract/extract/d19r2` | `ex269-19.aig` |
| 20 | 507 | `seed12/hybrid/products/products/d20p3` | `ex269_d20p3.aig` |
| 21 | 499 | `seed12/hybrid/fuse/fuse/area21` | `ex269_area21.aig` |
| 22 | 491 | `seed12/hybrid/products/products/d22p1` | `ex269_d22p1.aig` |
| 25 | 361 | `seed12/hybrid/extract/extract/d25r2` | `ex269-25.aig` |
| 27 | 357 | `seed12/hybrid/fuse/fuse/area27` | `ex269_area27.aig` |
| 29 | 340 | `seed12/hybrid/finalmix/finalmix/area29` | `ex269_area29.aig` |
| 32 | 323 | `seed12/hybrid/extract/extract/d32r2` | `ex269-32.aig` |
| 33 | 321 | `seed12/hybrid/products/products/d33p5` | `ex269_d33p5.aig` |
| 34 | 313 | `seed12/hybrid/fuse/fuse/area34` | `ex269_area34.aig` |
| 36 | 309 | `seed12/hybrid/flex/flex/d36p3` | `ex269_d36p3.aig` |
| 46 | 288 | `seed12/hybrid/finalmix/finalmix/depth48` | `ex269_depth48.aig` |
| 47 | 282 | `seed12/hybrid/finalmix/finalmix/depth50` | `ex269_depth50.aig` |
| 48 | 277 | `seed12/hybrid/products/products/d48p2` | `ex269_d48p2.aig` |
| 50 | 273 | `seed12/hybrid/products/products/d50p6` | `ex269_d50p6.aig` |
| 51 | 270 | `seed12/hybrid/flex/flex/d51p1` | `ex269_d51p1.aig` |
| 56 | 266 | `seed12/hybrid/products/products/d56p6` | `ex269_d56p6.aig` |
| 57 | 263 | `seed12/hybrid/finalmix/finalmix/area57` | `ex269_area57.aig` |
| 58 | 258 | `seed12/hybrid/fuse/fuse/area58` | `ex269_area58.aig` |
| 60 | 257 | `seed12/hybrid/flex/flex/d60p0` | `ex269_d60p0.aig` |
| 61 | 255 | `seed12/hybrid/finalmix/finalmix/depth72` | `ex269_depth72.aig` |
| 63 | 246 | `seed12/hybrid/flex/flex/d63p0` | `ex269_d63p0.aig` |
| 64 | 245 | `seed12/hybrid/flex/flex/d64p0` | `ex269_d64p0.aig` |
| 68 | 241 | `seed12/hybrid/extract/extract/d68r2` | `ex269-68.aig` |
| 70 | 237 | `seed12/hybrid/extract/extract/d70r2` | `ex269-70.aig` |
| 72 | 233 | `seed12/hybrid/extract/extract/d72r2` | `ex269-72.aig` |
| 75 | 232 | `seed12/hybrid/flex/flex/d75p2` | `ex269_d75p2.aig` |
| 77 | 229 | `seed12/abc/Glide/Glide/j5+abcarea` | `ex269-Glide-j5-area.aig` |

### ex270

score 93.38 · VBS depths 13 · covered 13 · front steps 7 · min depth 8 (364 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 364 | `seed12/hybrid/products/products/d8p4` | `ex270_d8p4.aig` |
| 9 | 284 | `seed12/hybrid/extract/extract/d9r2` | `ex270-9.aig` |
| 10 | 223 | `seed12/hybrid/products/products/d10p10` | `ex270_d10p10.aig` |
| 11 | 186 | `seed12/hybrid/refine/refine/p1c3` | `ex270_care3.aig` |
| 12 | 178 | `seed12/hybrid/extract/extract/d12r2` | `ex270-12.aig` |
| 13 | 166 | `seed12/hybrid/products/products/d13p14` | `ex270_d13p14.aig` |
| 14 | 160 | `seed12/hybrid/flex/flex/d14p5` | `ex270_d14p5.aig` |

### ex271

score 101.57 · VBS depths 30 · covered 30 · front steps 6 · min depth 11 (1044 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1044 | `seed12/hybrid/refine/refine/p1c0` | `ex271_care0.aig` |
| 12 | 853 | `seed12/hybrid/fuse/fuse/area12` | `ex271_area12.aig` |
| 13 | 707 | `seed12/hybrid/products/products/d13p3` | `ex271_d13p3.aig` |
| 14 | 569 | `seed12/hybrid/products/products/d14p3` | `ex271_d14p3.aig` |
| 15 | 312 | `seed12/hybrid/refine/refine/p0c4` | `ex271_care4.aig` |
| 16 | 294 | `seed12/hybrid/products/products/d16p2` | `ex271_d16p2.aig` |

### ex272

score 114.23 · VBS depths 22 · covered 22 · front steps 16 · min depth 13 (3104 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3104 | `seed12/hybrid/finalmix/finalmix/area13` | `ex272_area13.aig` |
| 14 | 2644 | `seed12/hybrid/follow/follow/d14p0` | `ex272_d14p0.aig` |
| 15 | 2101 | `seed12/hybrid/follow/follow/d15p0` | `ex272_d15p0.aig` |
| 16 | 1636 | `seed12/hybrid/follow/follow/d16p0` | `ex272_d16p0.aig` |
| 17 | 494 | `seed12/hybrid/products/products/d17p1` | `ex272_d17p1.aig` |
| 24 | 491 | `seed12/hybrid/extract/extract/d24r2` | `ex272-24.aig` |
| 25 | 486 | `seed12/hybrid/refine/refine/p0c6` | `ex272_care6.aig` |
| 27 | 482 | `seed12/hybrid/extract/extract/d27r2` | `ex272-27.aig` |
| 28 | 480 | `seed12/hybrid/extract/extract/d28r2` | `ex272-28.aig` |
| 31 | 477 | `seed12/hybrid/extract/extract/d31r2` | `ex272-31.aig` |
| 33 | 474 | `seed12/hybrid/extract/extract/d33r2` | `ex272-33.aig` |
| 34 | 471 | `seed12/hybrid/extract/extract/d34r2` | `ex272-34.aig` |
| 35 | 470 | `seed12/hybrid/extract/extract/d35r2` | `ex272-35.aig` |
| 37 | 468 | `seed12/hybrid/extract/extract/d37r2` | `ex272-37.aig` |
| 39 | 466 | `seed12/hybrid/extract/extract/d39r2` | `ex272-39.aig` |
| 40 | 465 | `seed11/hybrid/fuse/fuse/tight40` | `ex272_tight40.aig` |

### ex273

score 106.04 · VBS depths 23 · covered 23 · front steps 21 · min depth 15 (9964 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9964 | `seed11/hybrid/remap/remap/L15` | `ex273_l15.aig` |
| 16 | 8511 | `seed12/hybrid/remap/remap/L16` | `ex273_l16.aig` |
| 17 | 6875 | `seed12/hybrid/finalmix/finalmix/area17` | `ex273_area17.aig` |
| 18 | 3822 | `seed12/hybrid/finalmix/finalmix/area18` | `ex273_area18.aig` |
| 19 | 724 | `seed12/hybrid/refine/refine/p0c4` | `ex273_care4.aig` |
| 20 | 701 | `seed12/hybrid/finalmix/finalmix/area20` | `ex273_area20.aig` |
| 25 | 700 | `seed12/hybrid/products/products/d25p2` | `ex273_d25p2.aig` |
| 26 | 697 | `seed12/hybrid/finalmix/finalmix/depth27` | `ex273_depth27.aig` |
| 27 | 692 | `seed12/hybrid/products/products/d27p1` | `ex273_d27p1.aig` |
| 28 | 691 | `seed12/hybrid/products/products/d28p0` | `ex273_d28p0.aig` |
| 29 | 688 | `seed12/hybrid/products/products/d29p1` | `ex273_d29p1.aig` |
| 31 | 687 | `seed10/hybrid/graft/graft/fast32` | `ex273_fast32.aig` |
| 32 | 683 | `seed11/hybrid/finalcare/finalcare/d32i14n1` | `ex273d32i14n1.aig` |
| 34 | 681 | `seed11/hybrid/finalcare/finalcare/d34i15n1` | `ex273d34i15n1.aig` |
| 36 | 677 | `seed12/hybrid/products/products/d36p1` | `ex273_d36p1.aig` |
| 38 | 672 | `seed12/hybrid/refine/refine/p1c16` | `ex273_care16.aig` |
| 41 | 669 | `seed12/hybrid/flexmid/flexmid/d41p1` | `ex273_d41p1.aig` |
| 42 | 666 | `seed12/hybrid/products/products/d42p3` | `ex273_d42p3.aig` |
| 44 | 665 | `seed11/hybrid/fuse/fuse/tight44` | `ex273_tight44.aig` |
| 47 | 659 | `seed11/hybrid/care/care/d47i27n0` | `ex273_d47i27n0.aig` |
| 48 | 657 | `seed11/hybrid/care/care/d48i28n0` | `ex273_d48i28n0.aig` |

### ex274

score 108.76 · VBS depths 29 · covered 29 · front steps 27 · min depth 17 (32983 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 32983 | `seed10/gpu/sqmix/sqmix/L17+abc/dmin_polish` | `dmin_polish.aig` |
| 18 | 25854 | `seed11/hybrid/remap/remap/L18` | `ex274_l18.aig` |
| 19 | 17517 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex274_beam20_l19.aig` |
| 20 | 1012 | `seed12/hybrid/refine/refine/p1c3` | `ex274_care3.aig` |
| 21 | 991 | `seed12/hybrid/refine/refine/p0c4` | `ex274_care4.aig` |
| 23 | 977 | `seed12/hybrid/refine/refine/p1c5` | `ex274_care5.aig` |
| 24 | 968 | `seed12/hybrid/flexmid/flexmid/d24p0` | `ex274_d24p0.aig` |
| 25 | 959 | `seed11/hybrid/paircare/paircare/d25i8n0` | `ex274d25i8n0.aig` |
| 26 | 951 | `seed12/hybrid/flexmid/flexmid/d26p0` | `ex274_d26p0.aig` |
| 27 | 946 | `seed12/hybrid/share/share/area27` | `ex274_area27.aig` |
| 28 | 930 | `seed12/hybrid/finalmix/finalmix/depth29` | `ex274_depth29.aig` |
| 29 | 928 | `seed12/hybrid/finalmix/finalmix/area29` | `ex274_area29.aig` |
| 31 | 923 | `seed12/hybrid/refine/refine/p1c12` | `ex274_care12.aig` |
| 32 | 921 | `seed12/hybrid/finalmix/finalmix/area32` | `ex274_area32.aig` |
| 33 | 920 | `seed12/hybrid/finalmix/finalmix/area33` | `ex274_area33.aig` |
| 34 | 918 | `seed12/hybrid/refine/refine/p1c15` | `ex274_care15.aig` |
| 35 | 916 | `seed11/hybrid/refine/refine/p0slack35` | `ex274_slack35.aig` |
| 37 | 914 | `seed11/hybrid/care/care/d37i16n0` | `ex274_d37i16n0.aig` |
| 40 | 908 | `seed12/hybrid/finalmix/finalmix/area40` | `ex274_area40.aig` |
| 43 | 903 | `seed12/hybrid/refine/refine/p0c20` | `ex274_care20.aig` |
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

score 82.89 · VBS depths 9 · covered 9 · front steps 7 · min depth 8 (86 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 86 | `seed12/hybrid/products/products/d8p13` | `ex276_d8p13.aig` |
| 9 | 76 | `seed9/gpu/wire/wire/d9n82l9i0/dmin_polish` | `dmin_polish.aig` |
| 10 | 74 | `seed12/hybrid/products/products/d10p3` | `ex276_d10p3.aig` |
| 11 | 72 | `seed12/hybrid/extract/extract/d11r3` | `ex276-11.aig` |
| 12 | 71 | `seed11/hybrid/care/care/d15i5n3` | `ex276_d15i5n3.aig` |
| 18 | 70 | `seed12/hybrid/fuse/fuse/area19` | `ex276_area19.aig` |
| 20 | 65 | `seed12/hybrid/refine/refine/p0c6` | `ex276_care6.aig` |

### ex277

score 79.68 · VBS depths 19 · covered 19 · front steps 12 · min depth 10 (207 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 207 | `seed12/hybrid/products/products/d10p13` | `ex277_d10p13.aig` |
| 11 | 193 | `seed12/hybrid/products/products/d11p3` | `ex277_d11p3.aig` |
| 12 | 185 | `seed12/hybrid/flex/flex/d12p3` | `ex277_d12p3.aig` |
| 13 | 181 | `seed12/hybrid/products/products/d13p4` | `ex277_d13p4.aig` |
| 14 | 180 | `seed12/hybrid/refine/refine/p0c4` | `ex277_care4.aig` |
| 16 | 164 | `seed12/hybrid/fuse/fuse/area16` | `ex277_area16.aig` |
| 17 | 152 | `seed12/hybrid/products/products/d17p4` | `ex277_d17p4.aig` |
| 18 | 134 | `seed12/hybrid/flex/flex/d18p0` | `ex277_d18p0.aig` |
| 19 | 130 | `seed11/hybrid/finalcare/finalcare/d19i8n1` | `ex277d19i8n1.aig` |
| 20 | 128 | `seed12/hybrid/TwinRel/TwinRel/td19h21+abcdrw` | `ex277_19_21+abcdrw.aig` |
| 22 | 116 | `seed12/hybrid/fuse/fuse/depth25` | `ex277_depth25.aig` |
| 31 | 109 | `seed12/hybrid/products/products/d31p0` | `ex277_d31p0.aig` |

### ex278

score 87.33 · VBS depths 27 · covered 27 · front steps 21 · min depth 11 (570 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 570 | `seed12/hybrid/products/products/d11p2` | `ex278_d11p2.aig` |
| 12 | 425 | `seed12/hybrid/products/products/d12p4` | `ex278_d12p4.aig` |
| 13 | 413 | `seed12/hybrid/refine/refine/p0c2` | `ex278_care2.aig` |
| 17 | 309 | `seed12/hybrid/finalmix/finalmix/depth17` | `ex278_depth17.aig` |
| 18 | 299 | `seed12/hybrid/flex/flex/d18p3` | `ex278_d18p3.aig` |
| 19 | 289 | `seed12/hybrid/flex/flex/d19p3` | `ex278_d19p3.aig` |
| 20 | 282 | `seed12/hybrid/products/products/d20p4` | `ex278_d20p4.aig` |
| 21 | 254 | `seed12/hybrid/extract/extract/d21r2` | `ex278-21.aig` |
| 25 | 208 | `seed12/hybrid/products/products/d25p5` | `ex278_d25p5.aig` |
| 26 | 200 | `seed12/hybrid/finalmix/finalmix/area26` | `ex278_area26.aig` |
| 27 | 199 | `seed12/hybrid/products/products/d27p12` | `ex278_d27p12.aig` |
| 29 | 192 | `seed12/hybrid/finalmix/finalmix/area29` | `ex278_area29.aig` |
| 31 | 190 | `seed12/hybrid/finalmix/finalmix/area32` | `ex278_area32.aig` |
| 35 | 183 | `seed12/hybrid/flex/flex/d35p6` | `ex278_d35p6.aig` |
| 36 | 179 | `seed12/hybrid/fuse/fuse/area36` | `ex278_area36.aig` |
| 37 | 177 | `seed12/hybrid/flex/flex/d37p4` | `ex278_d37p4.aig` |
| 38 | 173 | `seed12/hybrid/products/products/d38p7` | `ex278_d38p7.aig` |
| 39 | 172 | `seed12/hybrid/fuse/fuse/area39` | `ex278_area39.aig` |
| 41 | 171 | `seed12/hybrid/fuse/fuse/area41` | `ex278_area41.aig` |
| 43 | 170 | `seed11/hybrid/care/care/d43i20n1` | `ex278_d43i20n1.aig` |
| 45 | 166 | `seed12/hybrid/refine/refine/p0c23` | `ex278_care23.aig` |

### ex279

score 90.44 · VBS depths 39 · covered 39 · front steps 31 · min depth 13 (904 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 904 | `seed12/hybrid/refine/refine/p0c0` | `ex279_care0.aig` |
| 14 | 876 | `seed12/hybrid/products/products/d14p1` | `ex279_d14p1.aig` |
| 15 | 858 | `seed12/hybrid/finalmix/finalmix/area15` | `ex279_area15.aig` |
| 16 | 850 | `seed12/hybrid/finalmix/finalmix/area16` | `ex279_area16.aig` |
| 18 | 840 | `seed12/hybrid/finalmix/finalmix/area18` | `ex279_area18.aig` |
| 20 | 483 | `seed12/hybrid/products/products/d20p2` | `ex279_d20p2.aig` |
| 21 | 442 | `seed12/hybrid/products/products/d21p7` | `ex279_d21p7.aig` |
| 23 | 426 | `seed12/hybrid/extract/extract/d23r2` | `ex279-23.aig` |
| 24 | 417 | `seed12/hybrid/products/products/d24p4` | `ex279_d24p4.aig` |
| 25 | 413 | `seed12/hybrid/products/products/d25p5` | `ex279_d25p5.aig` |
| 27 | 349 | `seed12/hybrid/finalmix/finalmix/area27` | `ex279_area27.aig` |
| 28 | 346 | `seed12/hybrid/products/products/d28p4` | `ex279_d28p4.aig` |
| 29 | 342 | `seed12/hybrid/extract/extract/d29r2` | `ex279-29.aig` |
| 30 | 318 | `seed12/hybrid/extract/extract/d30r2` | `ex279-30.aig` |
| 31 | 307 | `seed12/hybrid/finalmix/finalmix/area31` | `ex279_area31.aig` |
| 33 | 293 | `seed12/hybrid/finalmix/finalmix/area33` | `ex279_area33.aig` |
| 36 | 288 | `seed12/hybrid/products/products/d36p6` | `ex279_d36p6.aig` |
| 37 | 285 | `seed12/hybrid/finalmix/finalmix/area38` | `ex279_area38.aig` |
| 41 | 283 | `seed12/hybrid/products/products/d41p5` | `ex279_d41p5.aig` |
| 43 | 279 | `seed12/hybrid/extract/extract/d43r2` | `ex279-43.aig` |
| 44 | 275 | `seed12/hybrid/flex/flex/d44p1` | `ex279_d44p1.aig` |
| 45 | 272 | `seed12/hybrid/finalmix/finalmix/depth50` | `ex279_depth50.aig` |
| 47 | 259 | `seed12/hybrid/products/products/d47p6` | `ex279_d47p6.aig` |
| 50 | 255 | `seed12/hybrid/refine/refine/p0c24` | `ex279_care24.aig` |
| 52 | 251 | `seed12/hybrid/flex/flex/d52p3` | `ex279_d52p3.aig` |
| 53 | 249 | `seed12/hybrid/flex/flex/d53p1` | `ex279_d53p1.aig` |
| 54 | 244 | `seed12/hybrid/finalmix/finalmix/area54` | `ex279_area54.aig` |
| 55 | 242 | `seed12/hybrid/refine/refine/p0c28` | `ex279_care28.aig` |
| 56 | 236 | `seed12/hybrid/products/products/d56p7` | `ex279_d56p7.aig` |
| 61 | 233 | `seed12/hybrid/extract/extract/d61r2` | `ex279-61.aig` |
| 64 | 231 | `seed12/hybrid/products/products/d64p9` | `ex279_d64p9.aig` |

### ex280

score 93.10 · VBS depths 10 · covered 10 · front steps 10 · min depth 12 (213 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 213 | `seed12/hybrid/refine/refine/p0c0` | `ex280_care0.aig` |
| 13 | 167 | `seed12/hybrid/extract/extract/d13r2` | `ex280-13.aig` |
| 14 | 147 | `seed12/hybrid/flex/flex/d14p2` | `ex280_d14p2.aig` |
| 16 | 136 | `seed12/hybrid/extract/extract/d16r2` | `ex280-16.aig` |
| 17 | 134 | `seed12/hybrid/extract/extract/d17r2` | `ex280-17.aig` |
| 18 | 132 | `seed12/hybrid/flex/flex/d18p0` | `ex280_d18p0.aig` |
| 19 | 125 | `seed12/hybrid/flex/flex/d19p0` | `ex280_d19p0.aig` |
| 22 | 113 | `seed11/hybrid/fuse/fuse/tight22` | `ex280_tight22.aig` |
| 24 | 110 | `seed11/hybrid/fuse/fuse/tight24` | `ex280_tight24.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 90.83 · VBS depths 12 · covered 12 · front steps 13 · min depth 12 (252 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 252 | `seed12/hybrid/products/products/d12p0` | `ex281_d12p0.aig` |
| 13 | 233 | `seed12/hybrid/extract/extract/d13r2` | `ex281-13.aig` |
| 14 | 188 | `seed12/hybrid/flex/flex/d14p0` | `ex281_d14p0.aig` |
| 16 | 161 | `seed12/hybrid/extract/extract/d16r2` | `ex281-16.aig` |
| 17 | 159 | `seed12/hybrid/flex/flex/d17p2` | `ex281_d17p2.aig` |
| 18 | 148 | `seed12/hybrid/finalmix/finalmix/depth19` | `ex281_depth19.aig` |
| 19 | 146 | `seed12/hybrid/extract/extract/d19r2` | `ex281-19.aig` |
| 20 | 142 | `seed12/hybrid/extract/extract/d20r2` | `ex281-20.aig` |
| 22 | 139 | `seed11/hybrid/exchange/exchange/slack22` | `ex281_slack22.aig` |
| 23 | 131 | `seed11/hybrid/fuse/fuse/tight23` | `ex281_tight23.aig` |
| 24 | 125 | `seed11/hybrid/exchange/exchange/slack24` | `ex281_slack24.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 93.58 · VBS depths 12 · covered 12 · front steps 13 · min depth 12 (310 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 310 | `seed12/hybrid/products/products/d12p5` | `ex282_d12p5.aig` |
| 13 | 290 | `seed12/hybrid/extract/extract/d13r2` | `ex282-13.aig` |
| 14 | 214 | `seed12/hybrid/extract/extract/d14r2` | `ex282-14.aig` |
| 15 | 197 | `seed12/hybrid/refine/refine/p1c3` | `ex282_care3.aig` |
| 16 | 179 | `seed12/hybrid/extract/extract/d16r2` | `ex282-16.aig` |
| 18 | 169 | `seed12/hybrid/products/products/d18p2` | `ex282_d18p2.aig` |
| 20 | 167 | `seed12/hybrid/flex/flex/d20p1` | `ex282_d20p1.aig` |
| 21 | 153 | `seed12/hybrid/extract/extract/d21r2` | `ex282-21.aig` |
| 22 | 146 | `seed11/hybrid/exchange/exchange/slack22` | `ex282_slack22.aig` |
| 24 | 138 | `seed10/hybrid/splice/splice/slack24` | `ex282_slack24.aig` |
| 26 | 132 | `seed10/hybrid/splice/splice/slack26` | `ex282_slack26.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 89.73 · VBS depths 11 · covered 11 · front steps 14 · min depth 13 (319 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 319 | `seed12/hybrid/flex/flex/d13p2` | `ex283_d13p2.aig` |
| 14 | 251 | `seed12/hybrid/fuse/fuse/area14` | `ex283_area14.aig` |
| 16 | 215 | `seed11/hybrid/fuse/fuse/tight16` | `ex283_tight16.aig` |
| 17 | 209 | `seed11/hybrid/fuse/fuse/tight17` | `ex283_tight17.aig` |
| 18 | 195 | `seed12/hybrid/refine/refine/p0c4` | `ex283_care4.aig` |
| 19 | 190 | `seed12/hybrid/finalmix/finalmix/depth20` | `ex283_depth20.aig` |
| 20 | 175 | `seed12/hybrid/fuse/fuse/area20` | `ex283_area20.aig` |
| 22 | 168 | `seed12/hybrid/flex/flex/d22p0` | `ex283_d22p0.aig` |
| 24 | 160 | `seed12/hybrid/fuse/fuse/depth27` | `ex283_depth27.aig` |
| 26 | 154 | `seed12/hybrid/flex/flex/d26p2` | `ex283_d26p2.aig` |
| 27 | 151 | `seed12/hybrid/flex/flex/d27p0` | `ex283_d27p0.aig` |
| 28 | 149 | `seed12/hybrid/extract/extract/d28r2` | `ex283-28.aig` |
| 30 | 141 | `seed12/hybrid/extract/extract/d30r2` | `ex283-30.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 92.53 · VBS depths 17 · covered 17 · front steps 14 · min depth 13 (403 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 403 | `seed12/hybrid/flex/flex/d13p1` | `ex284_d13p1.aig` |
| 14 | 331 | `seed12/hybrid/extract/extract/d14r2` | `ex284-14.aig` |
| 16 | 237 | `seed12/hybrid/refine/refine/p0c2` | `ex284_care2.aig` |
| 17 | 233 | `seed12/hybrid/refine/refine/p0slack17` | `ex284_slack17.aig` |
| 18 | 197 | `seed12/hybrid/flex/flex/d18p0` | `ex284_d18p0.aig` |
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

score 90.25 · VBS depths 4 · covered 4 · front steps 6 · min depth 10 (205 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 205 | `seed9/gpu/recover/recover/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 187 | `seed11/hybrid/paircare/paircare/d11i1n0` | `ex285d11i1n0.aig` |
| 12 | 181 | `seed12/hybrid/extract/extract/d12r2` | `ex285-12.aig` |
| 13 | 170 | `seed12/hybrid/refine/refine/p0c3` | `ex285_care3.aig` |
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

score 94.00 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (248 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 248 | `seed12/hybrid/products/products/d11p4` | `ex287_d11p4.aig` |
| 12 | 226 | `seed12/hybrid/refine/refine/p0c1` | `ex287_care1.aig` |
| 13 | 210 | `seed12/hybrid/products/products/d13p8` | `ex287_d13p8.aig` |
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

score 88.75 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (364 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 364 | `seed11/abc/wing/wing/d12+abcg` | `ex289_wing12+abcg.aig` |
| 12 | 292 | `seed11/seed/wing/wing/d12` | `ex289_wing12.aig` |
| 13 | 282 | `seed12/hybrid/flex/flex/d13p0` | `ex289_d13p0.aig` |
| 14 | 265 | `seed11/hybrid/exchange/exchange/fast14` | `ex289_fast14.aig` |

### ex290

score 562.25 · VBS depths 4 · covered 4 · front steps 3 · min depth 12 (572 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 572 | `seed12/hybrid/fuse/fuse/area12` | `ex290_area12.aig` |
| 13 | 498 | `seed11/hybrid/paircare/paircare/d13i1n0` | `ex290d13i1n0.aig` |
| 14 | 496 | `seed11/hybrid/paircare/paircare/d14i2n0` | `ex290d14i2n0.aig` |

### ex291

score 813.75 · VBS depths 8 · covered 8 · front steps 5 · min depth 12 (731 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 731 | `seed11/hybrid/care/care/d12i0n0` | `ex291_d12i0n0.aig` |
| 13 | 594 | `fam/sweep4/ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13` | `ex291_ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13.aig` |
| 14 | 563 | `seed12/hybrid/refine/refine/p0c2` | `ex291_care2.aig` |
| 15 | 560 | `fam/sweep4/plus0_sweep_1ea775_T60-sweep4L15` | `ex291_plus0_sweep_1ea775_T60-sweep4L15.aig` |
| 16 | 559 | `gpu-smooth-plus/L20/plus0_sweep` | `plus0_sweep.aig` |

### ex292

score 957.00 · VBS depths 6 · covered 6 · front steps 4 · min depth 12 (776 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 776 | `seed10/abc/deep/deep/d12s1+abca` | `ex292d12s1.aig` |
| 13 | 642 | `seed9/gpu/phase/phase/0123m0+abcr/dmin_polish` | `dmin_polish.aig` |
| 14 | 600 | `seed12/hybrid/refine/refine/p0c2` | `ex292_care2.aig` |
| 15 | 599 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex293

score 1055.50 · VBS depths 2 · covered 2 · front steps 3 · min depth 12 (871 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 871 | `seed11/hybrid/refine/refine/p0c0` | `ex293_care0.aig` |
| 13 | 681 | `seed12/hybrid/flexmid/flexmid/d13p0` | `ex293_d13p0.aig` |
| 14 | 638 | `seed12/hybrid/products/products/d14p1` | `ex293_d14p1.aig` |

### ex294

score 1255.91 · VBS depths 11 · covered 11 · front steps 4 · min depth 12 (933 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 933 | `seed12/hybrid/share/share/area12` | `ex294_area12.aig` |
| 13 | 736 | `seed11/hybrid/care/care/d13i1n1` | `ex294_d13i1n1.aig` |
| 14 | 685 | `fam/gpu4/s1/d14_sweep` | `d14_sweep.aig` |
| 16 | 681 | `seed11/hybrid/exchange/exchange/slack16` | `ex294_slack16.aig` |

### ex295

score 113.69 · VBS depths 49 · covered 49 · front steps 26 · min depth 13 (8910 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 8910 | `seed10/hybrid/graft/graft/tight13` | `ex295_tight13.aig` |
| 15 | 8595 | `seed10/hybrid/graft/graft/slack15` | `ex295_slack15.aig` |
| 16 | 8228 | `seed12/hybrid/share/share/area16` | `ex295_area16.aig` |
| 17 | 8190 | `seed12/hybrid/fuse/fuse/area17` | `ex295_area17.aig` |
| 18 | 8180 | `seed12/hybrid/fuse/fuse/area18` | `ex295_area18.aig` |
| 23 | 2543 | `seed12/hybrid/follow/follow/d23p0` | `ex295_d23p0.aig` |
| 24 | 2146 | `seed12/hybrid/follow/follow/d24p0` | `ex295_d24p0.aig` |
| 25 | 2116 | `seed12/hybrid/follow/follow/d25p0` | `ex295_d25p0.aig` |
| 30 | 2111 | `seed12/hybrid/refine/refine/p0slack30` | `ex295_slack30.aig` |
| 49 | 1710 | `seed12/hybrid/fuse/fuse/area49` | `ex295_area49.aig` |
| 50 | 1666 | `seed12/hybrid/follow/follow/d50p0` | `ex295_d50p0.aig` |
| 51 | 1598 | `seed12/hybrid/flexmid/flexmid/d51p0` | `ex295_d51p0.aig` |
| 52 | 1559 | `seed12/hybrid/flexmid/flexmid/d52p0` | `ex295_d52p0.aig` |
| 53 | 1555 | `seed12/hybrid/follow/follow/d53p0` | `ex295_d53p0.aig` |
| 55 | 1417 | `seed12/hybrid/finalmix/finalmix/depth55` | `ex295_depth55.aig` |
| 56 | 1386 | `seed12/hybrid/finalmix/finalmix/area56` | `ex295_area56.aig` |
| 59 | 1357 | `seed12/hybrid/follow/follow/d59p0` | `ex295_d59p0.aig` |
| 60 | 1329 | `seed12/hybrid/follow/follow/d60p0` | `ex295_d60p0.aig` |
| 61 | 1300 | `seed12/hybrid/follow/follow/d61p0` | `ex295_d61p0.aig` |
| 62 | 1275 | `seed12/hybrid/flexmid/flexmid/d62p0` | `ex295_d62p0.aig` |
| 63 | 1250 | `seed12/hybrid/flexmid/flexmid/d63p0` | `ex295_d63p0.aig` |
| 69 | 1231 | `seed12/hybrid/fuse/fuse/area69` | `ex295_area69.aig` |
| 70 | 1222 | `seed12/hybrid/fuse/fuse/area70` | `ex295_area70.aig` |
| 71 | 1159 | `seed12/hybrid/flexmid/flexmid/d71p0` | `ex295_d71p0.aig` |
| 72 | 1115 | `seed11/hybrid/refine/refine/p1slack72` | `ex295_slack72.aig` |
| 73 | 1094 | `seed12/hybrid/flexmid/flexmid/d73p0` | `ex295_d73p0.aig` |

### ex296

score 94.14 · VBS depths 7 · covered 7 · front steps 14 · min depth 14 (11511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11511 | `seed9/hybrid/cone-beam/cone-beam/w20-l14` | `ex296_beam20_l14.aig` |
| 15 | 6507 | `seed12/hybrid/fuse/fuse/area15` | `ex296_area15.aig` |
| 16 | 6491 | `seed12/hybrid/fuse/fuse/area16` | `ex296_area16.aig` |
| 17 | 6477 | `seed12/hybrid/finalmix/finalmix/area17` | `ex296_area17.aig` |
| 48 | 1296 | `seed12/hybrid/follow/follow/d48p0` | `ex296_d48p0.aig` |
| 49 | 1225 | `seed12/hybrid/fuse/fuse/area49` | `ex296_area49.aig` |
| 50 | 1180 | `seed12/hybrid/follow/follow/d50p0` | `ex296_d50p0.aig` |
| 64 | 1123 | `seed12/hybrid/finalmix/finalmix/area64` | `ex296_area64.aig` |
| 65 | 1094 | `seed12/hybrid/finalmix/finalmix/area65` | `ex296_area65.aig` |
| 66 | 1078 | `seed12/hybrid/fuse/fuse/area66` | `ex296_area66.aig` |
| 68 | 1060 | `seed12/hybrid/refine/refine/p0slack68` | `ex296_slack68.aig` |
| 69 | 1048 | `seed12/hybrid/refine/refine/p0c11` | `ex296_care11.aig` |
| 71 | 1044 | `seed12/hybrid/flexmid/flexmid/d71p0` | `ex296_d71p0.aig` |
| 72 | 1040 | `seed12/hybrid/flexmid/flexmid/d72p0` | `ex296_d72p0.aig` |

### ex297

score 178.15 · VBS depths 34 · covered 34 · front steps 19 · min depth 15 (35750 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 35750 | `seed11/seed/bank5/bank5/a1` | `ex297_1.aig` |
| 16 | 33340 | `seed9/seed/lut4/lut4/banks` | `ex297.aig` |
| 19 | 32767 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 32437 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 32414 | `gpu-smooth-vbs/L22/d22_polish` | `d22_polish.aig` |
| 25 | 32381 | `seed7/hybrid/choices/choices/L36` | `ex297_36.aig` |
| 26 | 6508 | `seed12/hybrid/fuse/fuse/area26` | `ex297_area26.aig` |
| 28 | 5703 | `seed12/hybrid/finalmix/finalmix/area28` | `ex297_area28.aig` |
| 29 | 5352 | `seed12/hybrid/share/share/area29` | `ex297_area29.aig` |
| 30 | 5276 | `seed12/hybrid/fuse/fuse/area30` | `ex297_area30.aig` |
| 57 | 2331 | `seed12/hybrid/follow/follow/d57p0` | `ex297_d57p0.aig` |
| 66 | 1921 | `seed12/hybrid/finalmix/finalmix/area66` | `ex297_area66.aig` |
| 78 | 1899 | `seed12/hybrid/large/large/d78p0` | `ex297_d78p0.aig` |
| 80 | 1828 | `seed12/hybrid/follow/follow/d80p0` | `ex297_d80p0.aig` |
| 81 | 1820 | `seed12/hybrid/fuse/fuse/area81` | `ex297_area81.aig` |
| 83 | 1660 | `seed12/hybrid/finalmix/finalmix/area83` | `ex297_area83.aig` |
| 86 | 1645 | `seed12/hybrid/finalmix/finalmix/area86` | `ex297_area86.aig` |
| 87 | 1607 | `seed12/hybrid/flexmid/flexmid/d87p0` | `ex297_d87p0.aig` |
| 89 | 1569 | `seed12/hybrid/follow/follow/d89p0` | `ex297_d89p0.aig` |

### ex298

score 105.50 · VBS depths 16 · covered 16 · front steps 18 · min depth 16 (39779 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 39779 | `seed10/hybrid/remap/remap/L16` | `ex298_l16.aig` |
| 17 | 22136 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/dmin_polish` | `dmin_polish.aig` |
| 18 | 22130 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d18_polish` | `d18_polish.aig` |
| 21 | 22108 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d21_polish` | `d21_polish.aig` |
| 22 | 22097 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d34_polish` | `d34_polish.aig` |
| 56 | 1800 | `seed12/hybrid/follow/follow/d56p0` | `ex298_d56p0.aig` |
| 57 | 1740 | `seed12/hybrid/fuse/fuse/area57` | `ex298_area57.aig` |
| 60 | 1638 | `seed12/hybrid/follow/follow/d60p0` | `ex298_d60p0.aig` |
| 61 | 1636 | `seed12/hybrid/fuse/fuse/area61` | `ex298_area61.aig` |
| 62 | 1591 | `seed12/hybrid/finalmix/finalmix/area62` | `ex298_area62.aig` |
| 65 | 1532 | `seed12/hybrid/finalmix/finalmix/area65` | `ex298_area65.aig` |
| 67 | 1523 | `seed12/hybrid/follow/follow/d67p0` | `ex298_d67p0.aig` |
| 68 | 1519 | `seed12/hybrid/finalmix/finalmix/area68` | `ex298_area68.aig` |
| 70 | 1494 | `seed12/hybrid/finalmix/finalmix/area70` | `ex298_area70.aig` |
| 75 | 1486 | `seed12/hybrid/follow/follow/d75p0` | `ex298_d75p0.aig` |
| 80 | 1449 | `seed12/hybrid/fuse/fuse/area80` | `ex298_area80.aig` |
| 82 | 1448 | `seed12/hybrid/flexmid/flexmid/d82p0` | `ex298_d82p0.aig` |
| 83 | 1440 | `seed12/hybrid/flexmid/flexmid/d83p0` | `ex298_d83p0.aig` |

### ex299

score 374.54 · VBS depths 46 · covered 46 · front steps 17 · min depth 17 (141703 AND)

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
| 65 | 3017 | `seed12/hybrid/finalmix/finalmix/area65` | `ex299_area65.aig` |
| 75 | 2505 | `seed12/hybrid/finalmix/finalmix/area75` | `ex299_area75.aig` |
| 88 | 2488 | `seed12/hybrid/large/large/d88p0` | `ex299_d88p0.aig` |
| 91 | 2424 | `seed12/hybrid/follow/follow/d91p0` | `ex299_d91p0.aig` |
| 92 | 2357 | `seed12/hybrid/follow/follow/d92p0` | `ex299_d92p0.aig` |
| 94 | 2281 | `seed12/hybrid/follow/follow/d94p0` | `ex299_d94p0.aig` |
| 95 | 2115 | `seed12/hybrid/follow/follow/d95p0` | `ex299_d95p0.aig` |
| 96 | 2072 | `seed11/hybrid/care/care/d96i16n0` | `ex299_d96i16n0.aig` |
| 97 | 2056 | `seed7/gpu/ca-smdom/smdom/K1+abc2/d103_sweep` | `d103_sweep.aig` |
