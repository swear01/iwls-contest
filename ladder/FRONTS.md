# Verified fronts：每個深度上的最小 AND 與它的來源

本表由實驗目錄的 `scripts/front_report.py` 匯出。每個點都已對原始真值表通過 ABC `&cec`。
執行 `python3 scripts/score_ladder.py` 可用固定的 2,186 個 VBS 深度重算本次分數。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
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
| `seed10` | 1124 |
| `gpu-smooth-plus` | 84 |
| `seed9` | 70 |
| `seed7` | 47 |
| `gpu4` | 41 |
| `seed8` | 41 |
| `gpu-smooth-vbs` | 31 |
| `gpu3` | 18 |
| `small` | 15 |
| `sweep4` | 13 |
| `structured` | 10 |
| `best` | 9 |
| `gpu2` | 8 |
| `sweep3` | 7 |
| `gpu-mulsq` | 5 |
| `gpu-fam-plus` | 3 |
| `seed6` | 3 |
| `d23a114431` | 1 |
| `intarith` | 1 |
| `seed5` | 1 |
| `udiv-gpu` | 1 |

## 逐題前緣

### ex200

score 79.61 · VBS depths 54 · covered 54 · front steps 21 · min depth 13 (3848 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3848 | `seed10/hybrid/splice/splice/slack13` | `ex200_slack13.aig` |
| 14 | 3819 | `seed10/hybrid/splice/splice/tight14` | `ex200_tight14.aig` |
| 27 | 3026 | `seed10/hybrid/remap/remap/L27` | `ex200_l27.aig` |
| 28 | 2276 | `seed10/hybrid/remap/remap/L28` | `ex200_l28.aig` |
| 29 | 2139 | `seed10/hybrid/remap/remap/L29` | `ex200_l29.aig` |
| 30 | 2102 | `seed10/hybrid/splice/splice/slack30` | `ex200_slack30.aig` |
| 32 | 1997 | `seed10/hybrid/splice/splice/slack32` | `ex200_slack32.aig` |
| 34 | 1753 | `seed10/hybrid/splice/splice/tight34` | `ex200_tight34.aig` |
| 35 | 1736 | `seed10/hybrid/splice/splice/tight35` | `ex200_tight35.aig` |
| 36 | 1645 | `seed10/hybrid/splice/splice/fast37` | `ex200_fast37.aig` |
| 37 | 1589 | `seed10/hybrid/cone-beam/cone-beam/w20-l37` | `ex200_beam20_l37.aig` |
| 38 | 1479 | `seed10/hybrid/splice/splice/tight38` | `ex200_tight38.aig` |
| 41 | 1431 | `seed10/hybrid/splice/splice/slack41` | `ex200_slack41.aig` |
| 44 | 1389 | `seed10/hybrid/splice/splice/tight47` | `ex200_tight47.aig` |
| 48 | 1336 | `seed10/hybrid/splice/splice/fast49` | `ex200_fast49.aig` |
| 49 | 1323 | `seed10/hybrid/splice/splice/slack49` | `ex200_slack49.aig` |
| 55 | 1315 | `seed10/hybrid/splice/splice/fast56` | `ex200_fast56.aig` |
| 56 | 1305 | `seed10/hybrid/splice/splice/tight56` | `ex200_tight56.aig` |
| 62 | 1303 | `seed10/hybrid/splice/splice/fast63` | `ex200_fast63.aig` |
| 63 | 1293 | `seed10/hybrid/splice/splice/slack63` | `ex200_slack63.aig` |
| 70 | 1284 | `seed10/hybrid/splice/splice/tight70` | `ex200_tight70.aig` |

### ex201

score 80.25 · VBS depths 32 · covered 32 · front steps 28 · min depth 12 (1791 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1791 | `seed10/hybrid/splice/splice/tight12` | `ex201_tight12.aig` |
| 13 | 1766 | `seed10/hybrid/splice/splice/tight13` | `ex201_tight13.aig` |
| 16 | 1759 | `seed10/hybrid/splice/splice/tight18` | `ex201_tight18.aig` |
| 20 | 1116 | `gpu-smooth-vbs/L20/dmin_polish` | `dmin_polish.aig` |
| 21 | 1010 | `gpu-smooth-plus/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 863 | `seed10/hybrid/splice/splice/tight22` | `ex201_tight22.aig` |
| 23 | 824 | `seed10/hybrid/remap/remap/L23` | `ex201_l23.aig` |
| 24 | 774 | `seed10/hybrid/splice/splice/fast25` | `ex201_fast25.aig` |
| 25 | 748 | `seed10/hybrid/splice/splice/fast26` | `ex201_fast26.aig` |
| 26 | 731 | `seed10/hybrid/splice/splice/tight26` | `ex201_tight26.aig` |
| 27 | 725 | `seed10/hybrid/splice/splice/tight27` | `ex201_tight27.aig` |
| 28 | 709 | `seed10/hybrid/splice/splice/tight28` | `ex201_tight28.aig` |
| 29 | 700 | `seed10/hybrid/splice/splice/tight29` | `ex201_tight29.aig` |
| 30 | 693 | `seed10/hybrid/splice/splice/tight30` | `ex201_tight30.aig` |
| 32 | 688 | `seed10/hybrid/splice/splice/fast33` | `ex201_fast33.aig` |
| 33 | 686 | `seed10/hybrid/splice/splice/tight33` | `ex201_tight33.aig` |
| 34 | 682 | `seed10/hybrid/splice/splice/fast35` | `ex201_fast35.aig` |
| 35 | 678 | `seed10/hybrid/splice/splice/fast36` | `ex201_fast36.aig` |
| 36 | 677 | `seed10/hybrid/splice/splice/tight36` | `ex201_tight36.aig` |
| 37 | 675 | `seed10/hybrid/splice/splice/fast38` | `ex201_fast38.aig` |
| 38 | 670 | `seed10/hybrid/splice/splice/fast39` | `ex201_fast39.aig` |
| 39 | 669 | `seed10/hybrid/splice/splice/fast40` | `ex201_fast40.aig` |
| 40 | 665 | `seed10/hybrid/splice/splice/fast41` | `ex201_fast41.aig` |
| 41 | 663 | `seed10/hybrid/splice/splice/fast42` | `ex201_fast42.aig` |
| 42 | 661 | `seed10/hybrid/splice/splice/fast43` | `ex201_fast43.aig` |
| 43 | 659 | `seed10/hybrid/splice/splice/tight43` | `ex201_tight43.aig` |
| 45 | 658 | `seed10/hybrid/splice/splice/fast46` | `ex201_fast46.aig` |
| 46 | 656 | `seed10/hybrid/splice/splice/tight46` | `ex201_tight46.aig` |

### ex202

score 80.55 · VBS depths 40 · covered 40 · front steps 23 · min depth 13 (3940 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3940 | `seed10/hybrid/splice/splice/slack13` | `ex202_slack13.aig` |
| 14 | 3912 | `seed10/hybrid/splice/splice/slack14` | `ex202_slack14.aig` |
| 16 | 3888 | `seed10/hybrid/splice/splice/slack18` | `ex202_slack18.aig` |
| 29 | 2321 | `seed10/hybrid/splice/splice/slack29` | `ex202_slack29.aig` |
| 30 | 2318 | `seed10/hybrid/splice/splice/fast31` | `ex202_fast31.aig` |
| 31 | 2278 | `seed10/hybrid/splice/splice/fast32` | `ex202_fast32.aig` |
| 32 | 2262 | `seed10/hybrid/splice/splice/slack32` | `ex202_slack32.aig` |
| 33 | 1950 | `seed10/hybrid/remap/remap/L33` | `ex202_l33.aig` |
| 34 | 1878 | `seed10/hybrid/remap/remap/L34` | `ex202_l34.aig` |
| 35 | 1768 | `seed10/hybrid/remap/remap/L35` | `ex202_l35.aig` |
| 36 | 1764 | `seed10/hybrid/splice/splice/fast36` | `ex202_fast36.aig` |
| 38 | 1571 | `seed10/hybrid/splice/splice/tight38` | `ex202_tight38.aig` |
| 39 | 1527 | `seed10/hybrid/splice/splice/tight39` | `ex202_tight39.aig` |
| 46 | 1491 | `seed10/hybrid/splice/splice/fast47` | `ex202_fast47.aig` |
| 47 | 1428 | `seed10/hybrid/splice/splice/slack47` | `ex202_slack47.aig` |
| 51 | 1403 | `seed10/hybrid/splice/splice/fast52` | `ex202_fast52.aig` |
| 52 | 1390 | `seed10/hybrid/splice/splice/slack52` | `ex202_slack52.aig` |
| 53 | 1380 | `seed10/hybrid/splice/splice/slack53` | `ex202_slack53.aig` |
| 54 | 1326 | `seed10/hybrid/splice/splice/fast55` | `ex202_fast55.aig` |
| 55 | 1310 | `seed10/hybrid/splice/splice/tight55` | `ex202_tight55.aig` |
| 62 | 1305 | `seed10/hybrid/splice/splice/tight62` | `ex202_tight62.aig` |
| 68 | 1303 | `seed10/hybrid/splice/splice/slack69` | `ex202_slack69.aig` |
| 78 | 1292 | `seed10/hybrid/splice/splice/tight78` | `ex202_tight78.aig` |

### ex203

score 109.50 · VBS depths 50 · covered 50 · front steps 19 · min depth 15 (5406 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5406 | `seed10/hybrid/graft/graft/tight15` | `ex203_tight15.aig` |
| 16 | 5089 | `seed10/hybrid/graft/graft/slack16` | `ex203_slack16.aig` |
| 17 | 4278 | `seed10/hybrid/graft/graft/slack17` | `ex203_slack17.aig` |
| 18 | 4166 | `seed10/hybrid/graft/graft/slack18` | `ex203_slack18.aig` |
| 19 | 3992 | `seed10/hybrid/graft/graft/slack19` | `ex203_slack19.aig` |
| 20 | 3958 | `seed10/hybrid/graft/graft/tight20` | `ex203_tight20.aig` |
| 25 | 3472 | `seed10/hybrid/graft/graft/slack25` | `ex203_slack25.aig` |
| 26 | 3199 | `seed10/hybrid/graft/graft/slack26` | `ex203_slack26.aig` |
| 27 | 1764 | `seed10/hybrid/graft/graft/tight27` | `ex203_tight27.aig` |
| 28 | 1602 | `seed10/hybrid/graft/graft/slack28` | `ex203_slack28.aig` |
| 30 | 1464 | `seed10/hybrid/graft/graft/slack30` | `ex203_slack30.aig` |
| 31 | 1420 | `seed10/hybrid/graft/graft/tight31` | `ex203_tight31.aig` |
| 40 | 1146 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/dmin_polish` | `dmin_polish.aig` |
| 41 | 1143 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/d41_polish` | `d41_polish.aig` |
| 48 | 1056 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/d48_polish` | `d48_polish.aig` |
| 55 | 1035 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/d55_polish` | `d55_polish.aig` |
| 70 | 1020 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/d70_polish` | `d70_polish.aig` |
| 79 | 1007 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/d90_sweep` | `d90_sweep.aig` |
| 88 | 991 | `seed10/gpu/ArcWindow/ArcWindow/clipsopp2q13b2c-1t4r4ripple+abcb/d90_polish` | `d90_polish.aig` |

### ex204

score 88.14 · VBS depths 29 · covered 29 · front steps 26 · min depth 13 (1322 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1322 | `seed10/hybrid/splice/splice/tight13` | `ex204_tight13.aig` |
| 14 | 1316 | `seed10/hybrid/splice/splice/tight14` | `ex204_tight14.aig` |
| 15 | 1194 | `seed10/hybrid/splice/splice/slack15` | `ex204_slack15.aig` |
| 16 | 1130 | `seed10/hybrid/splice/splice/slack16` | `ex204_slack16.aig` |
| 18 | 1079 | `seed10/hybrid/splice/splice/tight18` | `ex204_tight18.aig` |
| 19 | 959 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex204_beam20_l19.aig` |
| 20 | 812 | `seed10/hybrid/remap/remap/L20` | `ex204_l20.aig` |
| 21 | 782 | `seed10/hybrid/splice/splice/tight21` | `ex204_tight21.aig` |
| 25 | 740 | `seed10/hybrid/splice/splice/tight25` | `ex204_tight25.aig` |
| 26 | 734 | `seed10/hybrid/splice/splice/tight26` | `ex204_tight26.aig` |
| 28 | 733 | `seed10/hybrid/splice/splice/tight28` | `ex204_tight28.aig` |
| 29 | 645 | `seed10/hybrid/splice/splice/tight29` | `ex204_tight29.aig` |
| 31 | 634 | `seed10/hybrid/splice/splice/tight31` | `ex204_tight31.aig` |
| 32 | 629 | `seed10/hybrid/splice/splice/fast33` | `ex204_fast33.aig` |
| 33 | 627 | `seed10/hybrid/splice/splice/tight33` | `ex204_tight33.aig` |
| 35 | 622 | `seed10/hybrid/splice/splice/slack35` | `ex204_slack35.aig` |
| 37 | 620 | `seed10/hybrid/splice/splice/tight37` | `ex204_tight37.aig` |
| 38 | 617 | `seed10/hybrid/splice/splice/tight38` | `ex204_tight38.aig` |
| 39 | 613 | `seed10/hybrid/splice/splice/slack39` | `ex204_slack39.aig` |
| 45 | 601 | `seed10/hybrid/splice/splice/fast46` | `ex204_fast46.aig` |
| 46 | 591 | `seed10/hybrid/splice/splice/fast47` | `ex204_fast47.aig` |
| 47 | 581 | `seed10/hybrid/splice/splice/fast48` | `ex204_fast48.aig` |
| 48 | 580 | `seed10/hybrid/splice/splice/slack48` | `ex204_slack48.aig` |
| 57 | 562 | `seed10/hybrid/splice/splice/fast60` | `ex204_fast60.aig` |
| 58 | 561 | `seed10/hybrid/splice/splice/fast59` | `ex204_fast59.aig` |
| 59 | 560 | `seed10/hybrid/splice/splice/slack59` | `ex204_slack59.aig` |

### ex205

score 95.22 · VBS depths 46 · covered 46 · front steps 19 · min depth 15 (5292 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5292 | `seed10/hybrid/graft/graft/slack15` | `ex205_slack15.aig` |
| 16 | 4813 | `seed10/hybrid/splice/splice/tight16` | `ex205_tight16.aig` |
| 17 | 4658 | `seed10/hybrid/graft/graft/slack17` | `ex205_slack17.aig` |
| 18 | 4607 | `seed10/hybrid/graft/graft/slack18` | `ex205_slack18.aig` |
| 21 | 4555 | `seed10/hybrid/graft/graft/slack21` | `ex205_slack21.aig` |
| 22 | 4544 | `seed10/hybrid/graft/graft/slack22` | `ex205_slack22.aig` |
| 26 | 3155 | `seed10/hybrid/graft/graft/tight26` | `ex205_tight26.aig` |
| 28 | 1544 | `seed10/hybrid/graft/graft/tight28` | `ex205_tight28.aig` |
| 29 | 1477 | `seed10/hybrid/graft/graft/slack29` | `ex205_slack29.aig` |
| 30 | 1434 | `seed10/hybrid/graft/graft/tight30` | `ex205_tight30.aig` |
| 37 | 1358 | `seed10/hybrid/graft/graft/fast38` | `ex205_fast38.aig` |
| 38 | 1345 | `seed10/hybrid/graft/graft/fast39` | `ex205_fast39.aig` |
| 39 | 1335 | `seed10/hybrid/graft/graft/tight39` | `ex205_tight39.aig` |
| 41 | 1112 | `seed10/gpu/ArcWindow/ArcWindow/clipfastp9q15b2c1t4r4bk/dmin_polish` | `dmin_polish.aig` |
| 42 | 1096 | `seed10/gpu/ArcWindow/ArcWindow/clipfastp9q15b2c1t4r4bk/d42_polish` | `d42_polish.aig` |
| 47 | 1058 | `seed10/gpu/ArcWindow/ArcWindow/clipfastp9q15b2c1t4r4bk/d47_polish` | `d47_polish.aig` |
| 54 | 1024 | `seed10/gpu/ArcWindow/ArcWindow/clipfastp9q15b2c1t4r4bk/d54_polish` | `d54_polish.aig` |
| 64 | 1008 | `seed10/gpu/ArcWindow/ArcWindow/clipfastp9q15b2c1t4r4bk/d64_polish` | `d64_polish.aig` |
| 70 | 1003 | `seed10/gpu/ArcWindow/ArcWindow/clipfastp9q15b2c1t4r4bk/d70_polish` | `d70_polish.aig` |

### ex206

score 191.14 · VBS depths 37 · covered 37 · front steps 23 · min depth 16 (34076 AND)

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
| 67 | 5774 | `seed10/hybrid/graft/graft/slack68` | `ex206_slack68.aig` |
| 70 | 5317 | `seed10/hybrid/graft/graft/tight72` | `ex206_tight72.aig` |
| 73 | 4647 | `seed10/gpu/packed/packed/core+abc/dmin_polish` | `dmin_polish.aig` |
| 77 | 4600 | `seed10/hybrid/graft/graft/slack77` | `ex206_slack77.aig` |
| 103 | 4352 | `seed10/hybrid/graft/graft/fast104` | `ex206_fast104.aig` |
| 104 | 4167 | `seed10/hybrid/graft/graft/fast105` | `ex206_fast105.aig` |
| 105 | 4166 | `seed10/hybrid/graft/graft/slack105` | `ex206_slack105.aig` |
| 109 | 4116 | `seed10/hybrid/graft/graft/slack117` | `ex206_slack117.aig` |
| 115 | 4093 | `seed10/hybrid/splice/splice/tight123` | `ex206_tight123.aig` |
| 119 | 4080 | `seed10/hybrid/graft/graft/slack123` | `ex206_slack123.aig` |

### ex207

score 156.06 · VBS depths 49 · covered 49 · front steps 25 · min depth 16 (38361 AND)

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
| 66 | 5476 | `seed10/gpu/split/split/small+abc/dmin_polish` | `dmin_polish.aig` |
| 76 | 5379 | `seed10/hybrid/graft/graft/fast78` | `ex207_fast78.aig` |
| 77 | 5375 | `seed10/hybrid/graft/graft/tight78` | `ex207_tight78.aig` |
| 80 | 5187 | `seed10/hybrid/graft/graft/slack80` | `ex207_slack80.aig` |
| 93 | 5055 | `seed10/hybrid/graft/graft/fast94` | `ex207_fast94.aig` |
| 94 | 4938 | `seed10/hybrid/graft/graft/fast95` | `ex207_fast95.aig` |
| 95 | 4897 | `seed10/hybrid/graft/graft/slack95` | `ex207_slack95.aig` |
| 109 | 4842 | `seed10/hybrid/graft/graft/fast110` | `ex207_fast110.aig` |
| 110 | 4837 | `seed10/hybrid/graft/graft/slack110` | `ex207_slack110.aig` |
| 115 | 4827 | `seed10/hybrid/graft/graft/fast120` | `ex207_fast120.aig` |
| 116 | 4824 | `seed10/hybrid/graft/graft/slack120` | `ex207_slack120.aig` |
| 118 | 4789 | `seed10/hybrid/graft/graft/tight128` | `ex207_tight128.aig` |

### ex208

score 88.25 · VBS depths 8 · covered 8 · front steps 9 · min depth 12 (2112 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2112 | `seed10/hybrid/splice/splice/slack12` | `ex208_slack12.aig` |
| 13 | 2061 | `seed10/hybrid/splice/splice/tight13` | `ex208_tight13.aig` |
| 26 | 2027 | `seed10/hybrid/splice/splice/tight26` | `ex208_tight26.aig` |
| 31 | 1861 | `seed10/hybrid/splice/splice/slack31` | `ex208_slack31.aig` |
| 34 | 1637 | `seed10/hybrid/splice/splice/tight34` | `ex208_tight34.aig` |
| 58 | 1561 | `seed10/hybrid/splice/splice/fast67` | `ex208_fast67.aig` |
| 59 | 1559 | `seed10/hybrid/splice/splice/slack67` | `ex208_slack67.aig` |
| 60 | 1540 | `seed10/hybrid/splice/splice/fast68` | `ex208_fast68.aig` |
| 61 | 1538 | `seed10/hybrid/splice/splice/slack68` | `ex208_slack68.aig` |

### ex209

score 87.35 · VBS depths 23 · covered 23 · front steps 12 · min depth 11 (642 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 642 | `seed10/hybrid/splice/splice/fast11` | `ex209_fast11.aig` |
| 12 | 633 | `seed10/hybrid/splice/splice/slack12` | `ex209_slack12.aig` |
| 13 | 629 | `seed10/hybrid/splice/splice/tight15` | `ex209_tight15.aig` |
| 16 | 540 | `seed10/hybrid/splice/splice/fast17` | `ex209_fast17.aig` |
| 17 | 521 | `seed10/hybrid/splice/splice/tight17` | `ex209_tight17.aig` |
| 18 | 483 | `seed10/hybrid/splice/splice/tight18` | `ex209_tight18.aig` |
| 19 | 477 | `seed10/hybrid/splice/splice/tight19` | `ex209_tight19.aig` |
| 23 | 459 | `seed10/hybrid/splice/splice/tight23` | `ex209_tight23.aig` |
| 27 | 455 | `seed10/hybrid/splice/splice/tight27` | `ex209_tight27.aig` |
| 28 | 451 | `seed10/hybrid/cone-beam/cone-beam/w20-l28` | `ex209_beam20_l28.aig` |
| 29 | 449 | `seed10/hybrid/splice/splice/tight31` | `ex209_tight31.aig` |
| 30 | 447 | `seed10/hybrid/splice/splice/tight32` | `ex209_tight32.aig` |

### ex210

score 82.33 · VBS depths 6 · covered 6 · front steps 6 · min depth 13 (2411 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2411 | `seed10/hybrid/splice/splice/slack13` | `ex210_slack13.aig` |
| 14 | 2402 | `seed10/hybrid/splice/splice/slack14` | `ex210_slack14.aig` |
| 15 | 2388 | `seed10/hybrid/splice/splice/fast15` | `ex210_fast15.aig` |
| 23 | 2329 | `seed10/hybrid/splice/splice/slack23` | `ex210_slack23.aig` |
| 42 | 2266 | `seed10/hybrid/splice/splice/fast47` | `ex210_fast47.aig` |
| 43 | 2263 | `seed10/hybrid/splice/splice/slack47` | `ex210_slack47.aig` |

### ex211

score 83.25 · VBS depths 12 · covered 12 · front steps 13 · min depth 8 (291 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 291 | `seed10/hybrid/splice/splice/tight8` | `ex211_tight8.aig` |
| 9 | 274 | `seed7/hybrid/wide/remap/L9` | `ex211_l9.aig` |
| 10 | 270 | `seed10/hybrid/splice/splice/tight10` | `ex211_tight10.aig` |
| 11 | 261 | `fam/sweep4/ex211_ex211_pow_bip25m-sop-parsg_c76383_T60-sweep4L11-sweep4L11` | `ex211_ex211_ex211_pow_bip25m-sop-parsg_c76383_T60-sweep4L11-sweep4L11.aig` |
| 12 | 215 | `seed10/hybrid/splice/splice/tight12` | `ex211_tight12.aig` |
| 13 | 209 | `gpu-smooth-plus/L16/dmin_polish` | `dmin_polish.aig` |
| 14 | 204 | `seed10/hybrid/splice/splice/tight14` | `ex211_tight14.aig` |
| 15 | 196 | `seed10/hybrid/splice/splice/fast16` | `ex211_fast16.aig` |
| 16 | 194 | `fam/gpu4/s2/d16_polish` | `d16_polish.aig` |
| 18 | 192 | `seed10/hybrid/splice/splice/fast19` | `ex211_fast19.aig` |
| 19 | 190 | `fam/gpu4/s1/d19_polish` | `d19_polish.aig` |
| 21 | 188 | `seed10/hybrid/splice/splice/tight21` | `ex211_tight21.aig` |
| 22 | 186 | `seed10/hybrid/splice/splice/tight23` | `ex211_tight23.aig` |

### ex212

score 78.81 · VBS depths 16 · covered 16 · front steps 14 · min depth 8 (339 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 339 | `seed10/hybrid/splice/splice/tight8` | `ex212_tight8.aig` |
| 9 | 330 | `seed7/gpu/wide/remap/L8/d9_polish` | `d9_polish.aig` |
| 10 | 297 | `seed10/hybrid/splice/splice/tight10` | `ex212_tight10.aig` |
| 11 | 285 | `seed10/hybrid/splice/splice/tight11` | `ex212_tight11.aig` |
| 13 | 214 | `seed8/gpu/critical/critical/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 206 | `seed10/hybrid/splice/splice/fast15` | `ex212_fast15.aig` |
| 15 | 197 | `seed8/gpu/critical/critical/L13/d15_polish` | `d15_polish.aig` |
| 16 | 196 | `seed10/hybrid/splice/splice/fast17` | `ex212_fast17.aig` |
| 17 | 194 | `seed8/gpu/critical/critical/L13/d17_polish` | `d17_polish.aig` |
| 19 | 189 | `seed10/hybrid/splice/splice/fast20` | `ex212_fast20.aig` |
| 20 | 187 | `seed8/gpu/critical/critical/L13/d20_polish` | `d20_polish.aig` |
| 22 | 184 | `seed10/hybrid/splice/splice/tight24` | `ex212_tight24.aig` |
| 26 | 183 | `seed10/hybrid/splice/splice/fast27` | `ex212_fast27.aig` |
| 27 | 180 | `seed10/hybrid/splice/splice/tight28` | `ex212_tight28.aig` |

### ex213

score 74.00 · VBS depths 14 · covered 14 · front steps 13 · min depth 9 (367 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 367 | `seed10/hybrid/splice/splice/fast9` | `ex213_fast9.aig` |
| 10 | 337 | `seed10/hybrid/splice/splice/tight10` | `ex213_tight10.aig` |
| 11 | 332 | `gpu-smooth-vbs/L10/d17_sweep` | `d17_sweep.aig` |
| 12 | 260 | `seed7/gpu/wide/remap/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 241 | `gpu-smooth-plus/L14/dmin_polish` | `dmin_polish.aig` |
| 14 | 237 | `fam/sweep3/s3/dmin_polish` | `ex213_s3-dmin_polish_L14_237.aig` |
| 15 | 231 | `seed10/hybrid/remap/remap/L15` | `ex213_l15.aig` |
| 16 | 212 | `seed10/hybrid/splice/splice/tight16` | `ex213_tight16.aig` |
| 17 | 206 | `seed10/hybrid/splice/splice/fast18` | `ex213_fast18.aig` |
| 18 | 203 | `fam/gpu3/gpu3/L3/d18_sweep` | `d18_sweep.aig` |
| 20 | 200 | `seed10/hybrid/splice/splice/fast21` | `ex213_fast21.aig` |
| 21 | 196 | `fam/sweep3/g0/d21_polish` | `ex213_g0-d21_polish_L21_196.aig` |
| 23 | 192 | `fam/gpu3/gpu3/L4/d23_sweep` | `d23_sweep.aig` |

### ex214

score 78.53 · VBS depths 15 · covered 15 · front steps 11 · min depth 8 (347 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 347 | `seed10/abc/BfCover/BfCover/r10+abcA` | `ex214_r10+abcA.aig` |
| 9 | 310 | `seed10/hybrid/splice/splice/slack9` | `ex214_slack9.aig` |
| 10 | 301 | `seed10/hybrid/splice/splice/fast12` | `ex214_fast12.aig` |
| 11 | 300 | `seed10/hybrid/splice/splice/slack12` | `ex214_slack12.aig` |
| 13 | 274 | `seed10/hybrid/splice/splice/fast14` | `ex214_fast14.aig` |
| 14 | 269 | `fam/gpu3/gpu3/L0/d14_polish` | `d14_polish.aig` |
| 15 | 257 | `seed10/hybrid/splice/splice/fast16` | `ex214_fast16.aig` |
| 16 | 251 | `seed10/hybrid/splice/splice/tight16` | `ex214_tight16.aig` |
| 19 | 241 | `seed10/hybrid/splice/splice/fast20` | `ex214_fast20.aig` |
| 20 | 231 | `seed10/hybrid/splice/splice/fast23` | `ex214_fast23.aig` |
| 23 | 229 | `seed10/hybrid/splice/splice/tight23` | `ex214_tight23.aig` |

### ex215

score 89.32 · VBS depths 22 · covered 22 · front steps 13 · min depth 9 (443 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 443 | `seed10/hybrid/splice/splice/tight9` | `ex215_tight9.aig` |
| 10 | 385 | `seed10/hybrid/splice/splice/tight10` | `ex215_tight10.aig` |
| 11 | 366 | `seed10/hybrid/cone-beam/cone-beam/w20-l11` | `ex215_beam20_l11.aig` |
| 12 | 287 | `seed10/hybrid/splice/splice/slack12` | `ex215_slack12.aig` |
| 13 | 267 | `seed10/hybrid/cone-beam/cone-beam/w20-l13` | `ex215_beam20_l13.aig` |
| 14 | 251 | `seed10/hybrid/splice/splice/tight14` | `ex215_tight14.aig` |
| 15 | 241 | `seed10/hybrid/splice/splice/fast16` | `ex215_fast16.aig` |
| 16 | 238 | `seed10/hybrid/splice/splice/fast17` | `ex215_fast17.aig` |
| 17 | 233 | `seed10/hybrid/splice/splice/fast18` | `ex215_fast18.aig` |
| 18 | 230 | `fam/gpu4/s0/d18_polish` | `d18_polish.aig` |
| 20 | 227 | `fam/gpu4/s0/d20_polish` | `d20_polish.aig` |
| 21 | 224 | `seed10/hybrid/splice/splice/tight22` | `ex215_tight22.aig` |
| 24 | 221 | `seed10/hybrid/splice/splice/tight25` | `ex215_tight25.aig` |

### ex216

score 76.75 · VBS depths 12 · covered 12 · front steps 10 · min depth 8 (517 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 517 | `seed10/abc/BfCover/BfCover/r25+abcG` | `ex216_r25+abcG.aig` |
| 9 | 383 | `seed10/hybrid/cone-beam/cone-beam/w20-l9` | `ex216_beam20_l9.aig` |
| 10 | 373 | `seed10/hybrid/splice/splice/tight10` | `ex216_tight10.aig` |
| 11 | 360 | `seed10/hybrid/splice/splice/tight12` | `ex216_tight12.aig` |
| 12 | 357 | `seed10/hybrid/splice/splice/slack13` | `ex216_slack13.aig` |
| 15 | 319 | `seed10/hybrid/splice/splice/tight15` | `ex216_tight15.aig` |
| 20 | 316 | `seed10/hybrid/splice/splice/fast21` | `ex216_fast21.aig` |
| 21 | 314 | `seed10/hybrid/splice/splice/tight21` | `ex216_tight21.aig` |
| 23 | 310 | `seed10/hybrid/splice/splice/fast24` | `ex216_fast24.aig` |
| 24 | 306 | `seed10/hybrid/splice/splice/tight27` | `ex216_tight27.aig` |

### ex217

score 88.45 · VBS depths 22 · covered 22 · front steps 17 · min depth 11 (448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 448 | `seed10/hybrid/splice/splice/tight11` | `ex217_tight11.aig` |
| 12 | 439 | `seed10/hybrid/splice/splice/tight12` | `ex217_tight12.aig` |
| 13 | 431 | `seed10/hybrid/splice/splice/tight17` | `ex217_tight17.aig` |
| 15 | 427 | `seed10/hybrid/cone-beam/cone-beam/w20-l15` | `ex217_beam20_l15.aig` |
| 17 | 415 | `seed10/hybrid/splice/splice/slack17` | `ex217_slack17.aig` |
| 19 | 407 | `seed9/abc/deep/deep/d12s23+abca` | `d12_s23_a.aig` |
| 21 | 356 | `seed10/hybrid/splice/splice/fast22` | `ex217_fast22.aig` |
| 22 | 330 | `seed10/hybrid/cone-beam/cone-beam/w20-l22` | `ex217_beam20_l22.aig` |
| 23 | 329 | `seed9/gpu/deep/deep/d22s23+abcb/d23_polish` | `d23_polish.aig` |
| 24 | 327 | `seed10/hybrid/splice/splice/fast25` | `ex217_fast25.aig` |
| 25 | 310 | `seed10/hybrid/splice/splice/tight25` | `ex217_tight25.aig` |
| 31 | 303 | `seed10/hybrid/splice/splice/fast32` | `ex217_fast32.aig` |
| 32 | 296 | `seed10/hybrid/splice/splice/fast33` | `ex217_fast33.aig` |
| 33 | 293 | `seed10/hybrid/splice/splice/tight33` | `ex217_tight33.aig` |
| 35 | 289 | `seed10/hybrid/splice/splice/fast36` | `ex217_fast36.aig` |
| 36 | 288 | `seed10/hybrid/splice/splice/tight36` | `ex217_tight36.aig` |
| 38 | 286 | `seed10/hybrid/splice/splice/tight40` | `ex217_tight40.aig` |

### ex218

score 76.83 · VBS depths 18 · covered 18 · front steps 11 · min depth 8 (579 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 579 | `seed10/abc/BfCover/BfCover/r13+abcG` | `ex218_r13+abcG.aig` |
| 9 | 449 | `seed10/hybrid/splice/splice/tight9` | `ex218_tight9.aig` |
| 10 | 400 | `seed8/gpu/cube-rows/cube/rows3+abcT4/dmin_polish` | `dmin_polish.aig` |
| 11 | 378 | `seed8/gpu/critical/critical/L13/dmin_polish` | `dmin_polish.aig` |
| 12 | 371 | `seed8/gpu/critical/critical/L13/d12_polish` | `d12_polish.aig` |
| 14 | 348 | `seed10/hybrid/splice/splice/tight14` | `ex218_tight14.aig` |
| 15 | 331 | `seed10/hybrid/splice/splice/tight15` | `ex218_tight15.aig` |
| 16 | 325 | `seed10/hybrid/splice/splice/tight16` | `ex218_tight16.aig` |
| 18 | 323 | `seed10/hybrid/splice/splice/tight18` | `ex218_tight18.aig` |
| 19 | 322 | `seed10/hybrid/splice/splice/fast20` | `ex218_fast20.aig` |
| 20 | 320 | `seed10/hybrid/splice/splice/tight20` | `ex218_tight20.aig` |

### ex219

score 78.77 · VBS depths 22 · covered 22 · front steps 13 · min depth 11 (474 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 474 | `seed10/hybrid/splice/splice/tight11` | `ex219_tight11.aig` |
| 12 | 461 | `seed10/hybrid/splice/splice/slack12` | `ex219_slack12.aig` |
| 13 | 457 | `seed10/hybrid/cone-beam/cone-beam/w20-l13` | `ex219_beam20_l13.aig` |
| 14 | 451 | `seed10/hybrid/splice/splice/tight15` | `ex219_tight15.aig` |
| 15 | 448 | `seed10/hybrid/splice/splice/slack15` | `ex219_slack15.aig` |
| 18 | 446 | `seed10/hybrid/splice/splice/tight18` | `ex219_tight18.aig` |
| 19 | 440 | `seed10/hybrid/splice/splice/fast20` | `ex219_fast20.aig` |
| 20 | 431 | `seed10/hybrid/splice/splice/tight20` | `ex219_tight20.aig` |
| 21 | 429 | `fam/gpu3/gpu3/L1/d22_sweep` | `d22_sweep.aig` |
| 22 | 418 | `seed10/hybrid/splice/splice/tight23` | `ex219_tight23.aig` |
| 23 | 417 | `seed10/hybrid/splice/splice/slack23` | `ex219_slack23.aig` |
| 24 | 415 | `fam/gpu3/gpu3/L4/d24_polish` | `d24_polish.aig` |
| 27 | 412 | `seed10/hybrid/splice/splice/tight32` | `ex219_tight32.aig` |

### ex220

score 91.78 · VBS depths 40 · covered 40 · front steps 19 · min depth 16 (13448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13448 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex220_beam20_l16.aig` |
| 18 | 12019 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 11772 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11604 | `seed7/hybrid/wide/remap/L20` | `ex220_l20.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 46 | 5102 | `seed10/hybrid/splice/splice/tight46` | `ex220_tight46.aig` |
| 47 | 5021 | `seed10/hybrid/splice/splice/fast48` | `ex220_fast48.aig` |
| 48 | 4911 | `seed10/hybrid/splice/splice/tight48` | `ex220_tight48.aig` |
| 56 | 3060 | `seed10/hybrid/splice/splice/tight56` | `ex220_tight56.aig` |
| 61 | 3021 | `seed10/hybrid/splice/splice/fast62` | `ex220_fast62.aig` |
| 62 | 2952 | `seed10/hybrid/splice/splice/tight62` | `ex220_tight62.aig` |
| 71 | 2747 | `seed10/hybrid/splice/splice/fast74` | `ex220_fast74.aig` |
| 72 | 2737 | `seed10/hybrid/splice/splice/tight74` | `ex220_tight74.aig` |
| 96 | 2703 | `seed10/hybrid/splice/splice/fast97` | `ex220_fast97.aig` |
| 97 | 2702 | `seed10/hybrid/splice/splice/tight98` | `ex220_tight98.aig` |
| 121 | 2671 | `seed10/hybrid/splice/splice/fast123` | `ex220_fast123.aig` |
| 123 | 2641 | `seed10/hybrid/splice/splice/tight130` | `ex220_tight130.aig` |

### ex221

score 94.50 · VBS depths 54 · covered 54 · front steps 19 · min depth 15 (9602 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9602 | `seed10/hybrid/remap/remap/L15` | `ex221_l15.aig` |
| 16 | 8542 | `seed8/gpu/cone-beam/cone-beam/w20-l16/dmin_polish` | `dmin_polish.aig` |
| 17 | 7263 | `seed10/hybrid/splice/splice/tight17` | `ex221_tight17.aig` |
| 18 | 7032 | `seed10/hybrid/splice/splice/tight18` | `ex221_tight18.aig` |
| 19 | 7011 | `seed10/hybrid/splice/splice/tight19` | `ex221_tight19.aig` |
| 20 | 6899 | `seed10/hybrid/splice/splice/tight20` | `ex221_tight20.aig` |
| 21 | 6897 | `seed10/hybrid/splice/splice/tight21` | `ex221_tight21.aig` |
| 25 | 6029 | `seed10/hybrid/splice/splice/tight25` | `ex221_tight25.aig` |
| 27 | 4368 | `gpu-smooth-vbs/L27/dmin_polish` | `dmin_polish.aig` |
| 28 | 4050 | `gpu-smooth-plus/L30/dmin_polish` | `dmin_polish.aig` |
| 30 | 4017 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 32 | 2687 | `fam/gpu2/gpu2/L1/dmin_polish` | `dmin_polish.aig` |
| 35 | 2657 | `fam/gpu2/gpu2/L4/dmin_polish` | `dmin_polish.aig` |
| 42 | 1941 | `seed10/hybrid/splice/splice/tight42` | `ex221_tight42.aig` |
| 45 | 1891 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d45_polish` | `d45_polish.aig` |
| 55 | 1804 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d110_sweep` | `d110_sweep.aig` |
| 60 | 1802 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d64_sweep` | `d64_sweep.aig` |
| 61 | 1777 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d110_polish` | `d110_polish.aig` |
| 63 | 1765 | `seed9/gpu/affexp/affexp/q18r2h7p7d6sk/d241_polish` | `d241_polish.aig` |

### ex222

score 97.58 · VBS depths 43 · covered 43 · front steps 27 · min depth 16 (13299 AND)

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
| 47 | 5343 | `seed10/hybrid/splice/splice/tight47` | `ex222_tight47.aig` |
| 50 | 5182 | `seed10/hybrid/splice/splice/tight50` | `ex222_tight50.aig` |
| 58 | 3407 | `seed10/hybrid/splice/splice/tight58` | `ex222_tight58.aig` |
| 59 | 3344 | `seed10/hybrid/splice/splice/tight59` | `ex222_tight59.aig` |
| 70 | 3059 | `seed10/hybrid/splice/splice/fast72` | `ex222_fast72.aig` |
| 71 | 3002 | `seed10/hybrid/splice/splice/tight72` | `ex222_tight72.aig` |
| 81 | 2946 | `seed10/hybrid/splice/splice/tight82` | `ex222_tight82.aig` |
| 90 | 2942 | `seed10/hybrid/splice/splice/fast92` | `ex222_fast92.aig` |
| 91 | 2941 | `seed10/hybrid/splice/splice/tight92` | `ex222_tight92.aig` |
| 99 | 2902 | `seed10/hybrid/splice/splice/fast102` | `ex222_fast102.aig` |
| 100 | 2897 | `seed10/hybrid/splice/splice/tight102` | `ex222_tight102.aig` |
| 104 | 2895 | `seed10/hybrid/splice/splice/tight109` | `ex222_tight109.aig` |
| 122 | 2842 | `seed10/hybrid/splice/splice/tight130` | `ex222_tight130.aig` |

### ex223

score 159.57 · VBS depths 37 · covered 37 · front steps 24 · min depth 16 (15597 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15597 | `seed10/hybrid/remap/remap/L16` | `ex223_l16.aig` |
| 17 | 12599 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 11086 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10697 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 3100 | `seed10/hybrid/graft/graft/slack27` | `ex223_slack27.aig` |
| 28 | 2910 | `seed10/hybrid/graft/graft/slack28` | `ex223_slack28.aig` |
| 29 | 2803 | `seed10/hybrid/graft/graft/tight29` | `ex223_tight29.aig` |
| 33 | 2682 | `seed10/hybrid/graft/graft/tight33` | `ex223_tight33.aig` |
| 34 | 2654 | `seed10/hybrid/splice/splice/slack34` | `ex223_slack34.aig` |
| 39 | 2607 | `seed10/hybrid/graft/graft/fast40` | `ex223_fast40.aig` |
| 40 | 2596 | `seed10/hybrid/graft/graft/tight40` | `ex223_tight40.aig` |
| 42 | 2362 | `seed10/hybrid/cone-beam/cone-beam/w20-l42` | `ex223_beam20_l42.aig` |
| 43 | 2141 | `seed10/hybrid/graft/graft/slack43` | `ex223_slack43.aig` |
| 46 | 1919 | `seed10/gpu/ArcLook/ArcLook/quickq19b4c2t3r4sklansky/dmin_polish` | `dmin_polish.aig` |
| 54 | 1815 | `seed10/gpu/ArcLook/ArcLook/quickq19b4c2t3r4sklansky/d54_polish` | `d54_polish.aig` |
| 63 | 1789 | `seed10/gpu/ArcLook/ArcLook/quickq19b4c2t3r4sklansky/d63_polish` | `d63_polish.aig` |
| 77 | 1770 | `seed10/gpu/ArcLook/ArcLook/quickq19b4c2t3r4sklansky/d77_polish` | `d77_polish.aig` |
| 84 | 1723 | `seed10/hybrid/graft/graft/fast88` | `ex223_fast88.aig` |
| 85 | 1720 | `seed10/hybrid/graft/graft/slack88` | `ex223_slack88.aig` |
| 86 | 1680 | `seed10/hybrid/graft/graft/fast90` | `ex223_fast90.aig` |
| 87 | 1679 | `seed10/hybrid/graft/graft/tight90` | `ex223_tight90.aig` |

### ex224

score 108.52 · VBS depths 29 · covered 29 · front steps 9 · min depth 15 (8436 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8436 | `seed8/gpu/stripe/stripe/7bal+abc/dmin_polish` | `dmin_polish.aig` |
| 16 | 5487 | `seed10/hybrid/splice/splice/slack16` | `ex224_slack16.aig` |
| 17 | 5461 | `seed10/hybrid/splice/splice/slack17` | `ex224_slack17.aig` |
| 19 | 3908 | `seed10/hybrid/splice/splice/tight19` | `ex224_tight19.aig` |
| 20 | 3874 | `seed10/hybrid/splice/splice/tight20` | `ex224_tight20.aig` |
| 22 | 3243 | `seed10/hybrid/splice/splice/slack22` | `ex224_slack22.aig` |
| 24 | 2241 | `seed10/hybrid/splice/splice/tight24` | `ex224_tight24.aig` |
| 30 | 2235 | `seed10/hybrid/splice/splice/tight30` | `ex224_tight30.aig` |
| 32 | 2226 | `seed10/hybrid/splice/splice/tight35` | `ex224_tight35.aig` |

### ex225

score 125.59 · VBS depths 37 · covered 37 · front steps 22 · min depth 16 (15709 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15709 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex225_beam20_l16.aig` |
| 17 | 13548 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 13546 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d18_polish` | `d18_polish.aig` |
| 22 | 13527 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d33_polish` | `d33_polish.aig` |
| 28 | 4461 | `seed10/hybrid/graft/graft/slack28` | `ex225_slack28.aig` |
| 29 | 2814 | `seed10/hybrid/graft/graft/slack29` | `ex225_slack29.aig` |
| 32 | 2711 | `seed10/hybrid/splice/splice/fast33` | `ex225_fast33.aig` |
| 33 | 2673 | `seed10/hybrid/graft/graft/tight33` | `ex225_tight33.aig` |
| 34 | 2655 | `seed10/hybrid/graft/graft/tight34` | `ex225_tight34.aig` |
| 40 | 2611 | `seed10/hybrid/graft/graft/fast41` | `ex225_fast41.aig` |
| 41 | 2519 | `seed10/hybrid/cone-beam/cone-beam/w20-l41` | `ex225_beam20_l41.aig` |
| 42 | 2131 | `seed10/hybrid/graft/graft/fast43` | `ex225_fast43.aig` |
| 43 | 2127 | `seed10/hybrid/graft/graft/slack43` | `ex225_slack43.aig` |
| 45 | 1947 | `seed10/gpu/ArcLook/ArcLook/quickq20b4c2t3r4sklansky/dmin_polish` | `dmin_polish.aig` |
| 50 | 1799 | `seed10/gpu/ArcLook/ArcLook/quickq20b4c2t3r4sklansky/d50_polish` | `d50_polish.aig` |
| 65 | 1793 | `seed10/hybrid/graft/graft/slack70` | `ex225_slack70.aig` |
| 66 | 1745 | `seed10/gpu/ArcLook/ArcLook/quickq20b4c2t3r4sklansky/d66_polish` | `d66_polish.aig` |
| 73 | 1740 | `seed10/gpu/ArcLook/ArcLook/quickq20b4c2t3r4sklansky/d73_polish` | `d73_polish.aig` |
| 78 | 1731 | `seed10/hybrid/graft/graft/fast83` | `ex225_fast83.aig` |
| 80 | 1722 | `seed10/hybrid/graft/graft/slack83` | `ex225_slack83.aig` |
| 84 | 1647 | `seed10/hybrid/graft/graft/fast88` | `ex225_fast88.aig` |
| 85 | 1646 | `seed10/hybrid/graft/graft/slack88` | `ex225_slack88.aig` |

### ex226

score 135.61 · VBS depths 67 · covered 67 · front steps 21 · min depth 16 (35783 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 35783 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 35606 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 33566 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 33268 | `seed7/hybrid/wide/remap/L20` | `ex226_l20.aig` |
| 21 | 33076 | `fam/gpu2/gpu2/L0/dmin_polish` | `dmin_polish.aig` |
| 25 | 32956 | `fam/gpu2/gpu2/L0/d25_polish` | `d25_polish.aig` |
| 26 | 32930 | `seed10/hybrid/remap/remap/L26` | `ex226_l26.aig` |
| 28 | 32866 | `seed10/hybrid/remap/remap/L28` | `ex226_l28.aig` |
| 29 | 32857 | `seed10/hybrid/remap/remap/L29` | `ex226_l29.aig` |
| 48 | 21313 | `seed10/seed/direct/direct/three` | `ex226-direct-three.aig` |
| 56 | 17436 | `seed10/abc/steps/steps/four+abc` | `ex226-steps-four.abc.aig` |
| 59 | 11139 | `seed10/seed/steer/steer/fast` | `ex226-steer-fast.aig` |
| 61 | 10585 | `seed10/seed/steer/steer/flat` | `ex226-steer-flat.aig` |
| 65 | 5841 | `seed10/gpu/split/split/small+abc/dmin_polish` | `dmin_polish.aig` |
| 96 | 5581 | `seed10/gpu/split/split/small+abc/d431_sweep` | `d431_sweep.aig` |
| 99 | 5557 | `seed10/gpu/split/split/small+abc/d252_sweep` | `d252_sweep.aig` |
| 103 | 5509 | `seed10/hybrid/graft/graft/fast104` | `ex226_fast104.aig` |
| 104 | 5507 | `seed10/hybrid/graft/graft/slack104` | `ex226_slack104.aig` |
| 114 | 5391 | `seed10/gpu/split/split/small+abc/d431_polish` | `d431_polish.aig` |
| 120 | 5334 | `seed10/gpu/split/split/small+abc/d300_polish` | `d300_polish.aig` |
| 122 | 5315 | `seed10/gpu/split/split/small+abc/d252_polish` | `d252_polish.aig` |

### ex227

score 152.67 · VBS depths 51 · covered 51 · front steps 22 · min depth 16 (41635 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41635 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 41377 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 39974 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 39626 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 26 | 39398 | `seed10/hybrid/remap/remap/L26` | `ex227_l26.aig` |
| 27 | 39356 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 29 | 39346 | `gpu-smooth-plus/L28/plus10_polish` | `plus10_polish.aig` |
| 48 | 29478 | `seed10/seed/direct/direct/three` | `ex227-direct-three.aig` |
| 53 | 27702 | `seed10/seed/steps/steps/four` | `ex227-steps-four.aig` |
| 55 | 22552 | `seed10/abc/steps/steps/four+abc` | `ex227-steps-four.abc.aig` |
| 59 | 13000 | `seed10/seed/steer/steer/fast` | `ex227-steer-fast.aig` |
| 62 | 11885 | `seed10/seed/steer/steer/flat` | `ex227-steer-flat.aig` |
| 66 | 10301 | `seed10/abc/steer/steer/flat+abc` | `ex227-steer-flat.abc.aig` |
| 67 | 6940 | `seed10/gpu/split/split/small+abc/dmin_polish` | `dmin_polish.aig` |
| 80 | 6884 | `seed10/hybrid/graft/graft/tight82` | `ex227_tight82.aig` |
| 100 | 6569 | `seed10/gpu/split/split/small+abc/d154_sweep` | `d154_sweep.aig` |
| 101 | 6548 | `seed10/gpu/split/split/small+abc/d110_sweep` | `d110_sweep.aig` |
| 102 | 6524 | `seed10/gpu/split/split/small+abc/d124_sweep` | `d124_sweep.aig` |
| 104 | 6470 | `seed10/gpu/split/split/small+abc/d333_sweep` | `d333_sweep.aig` |
| 110 | 6436 | `seed10/gpu/split/split/small+abc/d110_polish` | `d110_polish.aig` |
| 122 | 6321 | `seed10/gpu/split/split/small+abc/d124_polish` | `d124_polish.aig` |

### ex228

score 93.62 · VBS depths 21 · covered 21 · front steps 15 · min depth 14 (7737 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 7737 | `seed10/hybrid/splice/splice/tight14` | `ex228_tight14.aig` |
| 15 | 7138 | `seed10/hybrid/splice/splice/tight15` | `ex228_tight15.aig` |
| 16 | 7118 | `seed10/hybrid/splice/splice/tight16` | `ex228_tight16.aig` |
| 18 | 7091 | `seed10/hybrid/splice/splice/tight19` | `ex228_tight19.aig` |
| 22 | 7029 | `seed10/hybrid/splice/splice/tight22` | `ex228_tight22.aig` |
| 23 | 6938 | `seed10/hybrid/splice/splice/tight23` | `ex228_tight23.aig` |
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

score 91.43 · VBS depths 23 · covered 23 · front steps 17 · min depth 14 (4061 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 4061 | `seed10/hybrid/splice/splice/tight14` | `ex229_tight14.aig` |
| 15 | 4016 | `seed10/hybrid/splice/splice/tight15` | `ex229_tight15.aig` |
| 21 | 2698 | `seed10/hybrid/remap/remap/L21` | `ex229_l21.aig` |
| 22 | 2629 | `seed10/hybrid/splice/splice/tight22` | `ex229_tight22.aig` |
| 23 | 2569 | `seed10/hybrid/splice/splice/tight23` | `ex229_tight23.aig` |
| 24 | 2560 | `seed10/hybrid/splice/splice/tight24` | `ex229_tight24.aig` |
| 26 | 2478 | `seed10/hybrid/splice/splice/tight26` | `ex229_tight26.aig` |
| 28 | 2354 | `seed10/hybrid/remap/remap/L28` | `ex229_l28.aig` |
| 29 | 2278 | `seed10/hybrid/remap/remap/L29` | `ex229_l29.aig` |
| 31 | 2036 | `seed10/hybrid/splice/splice/tight31` | `ex229_tight31.aig` |
| 32 | 2020 | `seed10/hybrid/splice/splice/tight32` | `ex229_tight32.aig` |
| 35 | 1975 | `seed10/hybrid/splice/splice/fast36` | `ex229_fast36.aig` |
| 36 | 1972 | `seed10/hybrid/splice/splice/tight36` | `ex229_tight36.aig` |
| 37 | 1954 | `seed10/hybrid/splice/splice/fast38` | `ex229_fast38.aig` |
| 38 | 1950 | `seed10/hybrid/splice/splice/tight38` | `ex229_tight38.aig` |
| 41 | 1946 | `seed10/hybrid/splice/splice/tight41` | `ex229_tight41.aig` |
| 43 | 1942 | `seed10/hybrid/splice/splice/tight45` | `ex229_tight45.aig` |

### ex230

score 99.47 · VBS depths 17 · covered 17 · front steps 14 · min depth 15 (8723 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8723 | `seed8/gpu/cone-beam/cone-beam/w20-l15/dmin_polish` | `dmin_polish.aig` |
| 16 | 8678 | `seed8/gpu/cone-beam/cone-beam/w20-l15/d16_polish` | `d16_polish.aig` |
| 17 | 7487 | `seed10/hybrid/splice/splice/tight17` | `ex230_tight17.aig` |
| 18 | 7270 | `seed10/hybrid/splice/splice/tight18` | `ex230_tight18.aig` |
| 19 | 7110 | `seed10/hybrid/splice/splice/tight19` | `ex230_tight19.aig` |
| 20 | 7048 | `seed10/hybrid/splice/splice/tight20` | `ex230_tight20.aig` |
| 24 | 6989 | `seed10/hybrid/splice/splice/tight25` | `ex230_tight25.aig` |
| 27 | 6957 | `seed8/gpu/shift/shift/3mux+abcdc2/dmin_polish` | `dmin_polish.aig` |
| 28 | 6861 | `seed10/hybrid/remap/remap/L28` | `ex230_l28.aig` |
| 30 | 6748 | `seed10/hybrid/remap/remap/L30` | `ex230_l30.aig` |
| 33 | 4980 | `seed8/gpu/remap/remap/L37/dmin_polish` | `dmin_polish.aig` |
| 34 | 4844 | `seed8/gpu/remap/remap/L40/dmin_polish` | `dmin_polish.aig` |
| 37 | 4791 | `seed8/gpu/remap/remap/L40/d37_polish` | `d37_polish.aig` |
| 39 | 4748 | `seed8/gpu/remap/remap/L40/d39_polish` | `d39_polish.aig` |

### ex231

score 107.00 · VBS depths 9 · covered 9 · front steps 16 · min depth 12 (1666 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1666 | `fam/sweep4/ex231_ex231_ex231_ex231_dmin_polish-sweep4L12_71b449_T30-sweep4L12-sweep4L12_c3a01e_T60-sweep4L12-sweep4L12` | `ex231_ex231_ex231_ex231_ex231_dmin_polish-sweep4L12_71b449_T30-sweep4L12-sweep4L12_c3a01e_T60-sweep4L12-sweep4L12.aig` |
| 13 | 1518 | `seed10/hybrid/splice/splice/tight13` | `ex231_tight13.aig` |
| 14 | 1365 | `seed10/hybrid/splice/splice/tight14` | `ex231_tight14.aig` |
| 15 | 1129 | `seed10/hybrid/splice/splice/tight15` | `ex231_tight15.aig` |
| 17 | 879 | `seed10/hybrid/splice/splice/tight17` | `ex231_tight17.aig` |
| 18 | 862 | `seed10/hybrid/splice/splice/tight18` | `ex231_tight18.aig` |
| 19 | 832 | `seed10/hybrid/splice/splice/tight19` | `ex231_tight19.aig` |
| 20 | 689 | `seed10/hybrid/splice/splice/tight20` | `ex231_tight20.aig` |
| 23 | 662 | `seed10/hybrid/splice/splice/fast24` | `ex231_fast24.aig` |
| 24 | 652 | `seed10/hybrid/splice/splice/tight24` | `ex231_tight24.aig` |
| 28 | 650 | `seed10/hybrid/splice/splice/tight29` | `ex231_tight29.aig` |
| 30 | 606 | `seed10/hybrid/splice/splice/tight30` | `ex231_tight30.aig` |
| 33 | 594 | `seed10/hybrid/splice/splice/fast34` | `ex231_fast34.aig` |
| 34 | 580 | `seed10/hybrid/splice/splice/tight34` | `ex231_tight34.aig` |
| 40 | 572 | `seed10/hybrid/splice/splice/fast41` | `ex231_fast41.aig` |
| 41 | 570 | `seed10/hybrid/splice/splice/slack41` | `ex231_slack41.aig` |

### ex232

score 85.53 · VBS depths 19 · covered 19 · front steps 16 · min depth 12 (1835 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1835 | `seed10/hybrid/splice/splice/slack12` | `ex232_slack12.aig` |
| 13 | 1824 | `seed10/hybrid/splice/splice/slack13` | `ex232_slack13.aig` |
| 14 | 1651 | `seed10/hybrid/splice/splice/tight14` | `ex232_tight14.aig` |
| 16 | 1129 | `seed10/hybrid/cone-beam/cone-beam/w20-l16` | `ex232_beam20_l16.aig` |
| 17 | 805 | `seed10/hybrid/splice/splice/tight17` | `ex232_tight17.aig` |
| 18 | 784 | `seed10/hybrid/splice/splice/fast19` | `ex232_fast19.aig` |
| 19 | 768 | `seed10/hybrid/splice/splice/tight19` | `ex232_tight19.aig` |
| 21 | 518 | `seed10/hybrid/splice/splice/tight21` | `ex232_tight21.aig` |
| 22 | 501 | `seed10/hybrid/splice/splice/tight22` | `ex232_tight22.aig` |
| 23 | 494 | `seed10/hybrid/splice/splice/fast24` | `ex232_fast24.aig` |
| 24 | 477 | `seed10/hybrid/splice/splice/slack24` | `ex232_slack24.aig` |
| 25 | 463 | `seed10/hybrid/splice/splice/tight25` | `ex232_tight25.aig` |
| 27 | 455 | `seed10/hybrid/splice/splice/slack27` | `ex232_slack27.aig` |
| 33 | 447 | `seed10/hybrid/splice/splice/fast34` | `ex232_fast34.aig` |
| 34 | 445 | `seed10/hybrid/splice/splice/fast35` | `ex232_fast35.aig` |
| 35 | 442 | `seed10/hybrid/splice/splice/tight35` | `ex232_tight35.aig` |

### ex233

score 84.57 · VBS depths 37 · covered 37 · front steps 23 · min depth 13 (2194 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2194 | `seed10/hybrid/splice/splice/slack13` | `ex233_slack13.aig` |
| 14 | 2176 | `seed10/hybrid/splice/splice/tight14` | `ex233_tight14.aig` |
| 15 | 2099 | `seed10/hybrid/splice/splice/slack15` | `ex233_slack15.aig` |
| 16 | 815 | `seed10/hybrid/splice/splice/tight16` | `ex233_tight16.aig` |
| 17 | 805 | `seed10/hybrid/splice/splice/tight17` | `ex233_tight17.aig` |
| 18 | 782 | `seed10/hybrid/splice/splice/tight18` | `ex233_tight18.aig` |
| 19 | 776 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex233_beam20_l19.aig` |
| 20 | 773 | `seed10/hybrid/cone-beam/cone-beam/w20-l20` | `ex233_beam20_l20.aig` |
| 22 | 768 | `seed10/hybrid/splice/splice/fast23` | `ex233_fast23.aig` |
| 23 | 762 | `seed10/hybrid/splice/splice/fast24` | `ex233_fast24.aig` |
| 24 | 760 | `seed10/hybrid/splice/splice/fast25` | `ex233_fast25.aig` |
| 25 | 759 | `seed10/hybrid/splice/splice/tight25` | `ex233_tight25.aig` |
| 26 | 756 | `seed10/hybrid/splice/splice/fast27` | `ex233_fast27.aig` |
| 27 | 755 | `seed10/hybrid/splice/splice/tight27` | `ex233_tight27.aig` |
| 41 | 710 | `seed10/hybrid/splice/splice/tight44` | `ex233_tight44.aig` |
| 44 | 694 | `seed10/hybrid/splice/splice/fast45` | `ex233_fast45.aig` |
| 45 | 693 | `seed10/hybrid/splice/splice/slack45` | `ex233_slack45.aig` |
| 99 | 665 | `seed10/hybrid/splice/splice/tight99` | `ex233_tight99.aig` |
| 103 | 658 | `seed10/hybrid/splice/splice/fast104` | `ex233_fast104.aig` |
| 104 | 654 | `seed10/hybrid/splice/splice/tight104` | `ex233_tight104.aig` |
| 116 | 632 | `seed10/hybrid/splice/splice/fast120` | `ex233_fast120.aig` |
| 117 | 631 | `seed10/hybrid/splice/splice/slack120` | `ex233_slack120.aig` |
| 120 | 610 | `seed10/hybrid/splice/splice/tight125` | `ex233_tight125.aig` |

### ex234

score 84.00 · VBS depths 20 · covered 20 · front steps 18 · min depth 12 (2139 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2139 | `seed10/hybrid/splice/splice/tight12` | `ex234_tight12.aig` |
| 13 | 1948 | `seed10/hybrid/splice/splice/tight13` | `ex234_tight13.aig` |
| 15 | 1659 | `seed10/hybrid/splice/splice/tight15` | `ex234_tight15.aig` |
| 16 | 1579 | `seed10/hybrid/splice/splice/tight16` | `ex234_tight16.aig` |
| 18 | 1146 | `seed10/hybrid/splice/splice/tight18` | `ex234_tight18.aig` |
| 19 | 1029 | `seed10/hybrid/splice/splice/tight19` | `ex234_tight19.aig` |
| 20 | 1016 | `seed10/hybrid/splice/splice/tight20` | `ex234_tight20.aig` |
| 21 | 1015 | `seed10/hybrid/splice/splice/tight21` | `ex234_tight21.aig` |
| 22 | 934 | `seed10/hybrid/splice/splice/tight22` | `ex234_tight22.aig` |
| 23 | 922 | `seed10/hybrid/splice/splice/tight23` | `ex234_tight23.aig` |
| 27 | 911 | `seed10/hybrid/splice/splice/tight27` | `ex234_tight27.aig` |
| 28 | 841 | `seed10/hybrid/remap/remap/L28` | `ex234_l28.aig` |
| 29 | 731 | `seed10/hybrid/splice/splice/tight29` | `ex234_tight29.aig` |
| 30 | 719 | `seed10/hybrid/splice/splice/fast31` | `ex234_fast31.aig` |
| 31 | 707 | `seed10/hybrid/splice/splice/tight31` | `ex234_tight31.aig` |
| 38 | 680 | `seed10/hybrid/splice/splice/fast39` | `ex234_fast39.aig` |
| 39 | 678 | `seed10/hybrid/splice/splice/tight39` | `ex234_tight39.aig` |
| 40 | 677 | `seed10/hybrid/splice/splice/tight43` | `ex234_tight43.aig` |

### ex235

score 95.31 · VBS depths 16 · covered 16 · front steps 17 · min depth 13 (2102 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2102 | `seed10/hybrid/splice/splice/slack13` | `ex235_slack13.aig` |
| 14 | 2063 | `seed10/hybrid/splice/splice/slack14` | `ex235_slack14.aig` |
| 15 | 1780 | `seed7/hybrid/wide/remap/L15` | `ex235_l15.aig` |
| 16 | 1774 | `seed10/hybrid/cone-beam/cone-beam/w20-l16` | `ex235_beam20_l16.aig` |
| 18 | 1210 | `seed10/hybrid/splice/splice/tight18` | `ex235_tight18.aig` |
| 19 | 1106 | `seed10/hybrid/remap/remap/L19` | `ex235_l19.aig` |
| 20 | 953 | `seed10/hybrid/splice/splice/tight20` | `ex235_tight20.aig` |
| 21 | 936 | `seed10/hybrid/splice/splice/tight21` | `ex235_tight21.aig` |
| 26 | 932 | `seed10/hybrid/splice/splice/fast27` | `ex235_fast27.aig` |
| 27 | 913 | `seed10/hybrid/splice/splice/slack27` | `ex235_slack27.aig` |
| 28 | 839 | `seed10/hybrid/splice/splice/tight28` | `ex235_tight28.aig` |
| 29 | 795 | `seed10/hybrid/splice/splice/tight29` | `ex235_tight29.aig` |
| 30 | 792 | `seed10/hybrid/splice/splice/tight30` | `ex235_tight30.aig` |
| 31 | 772 | `seed10/hybrid/splice/splice/tight31` | `ex235_tight31.aig` |
| 33 | 767 | `seed10/hybrid/splice/splice/fast34` | `ex235_fast34.aig` |
| 34 | 761 | `seed10/hybrid/splice/splice/tight34` | `ex235_tight34.aig` |
| 42 | 748 | `seed10/hybrid/splice/splice/tight47` | `ex235_tight47.aig` |

### ex236

score 87.81 · VBS depths 27 · covered 27 · front steps 11 · min depth 12 (1297 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1297 | `seed10/hybrid/splice/splice/slack12` | `ex236_slack12.aig` |
| 13 | 1293 | `seed8/gpu/cone-beam/cone-beam/w20-l12/d13_polish` | `d13_polish.aig` |
| 14 | 1285 | `seed10/hybrid/splice/splice/tight16` | `ex236_tight16.aig` |
| 17 | 987 | `seed10/hybrid/remap/remap/L17` | `ex236_l17.aig` |
| 18 | 954 | `seed10/hybrid/splice/splice/slack18` | `ex236_slack18.aig` |
| 19 | 900 | `seed10/hybrid/splice/splice/slack19` | `ex236_slack19.aig` |
| 20 | 885 | `seed10/hybrid/splice/splice/tight20` | `ex236_tight20.aig` |
| 25 | 870 | `seed10/hybrid/splice/splice/fast27` | `ex236_fast27.aig` |
| 27 | 862 | `seed10/hybrid/splice/splice/tight27` | `ex236_tight27.aig` |
| 31 | 858 | `seed10/hybrid/splice/splice/tight31` | `ex236_tight31.aig` |
| 32 | 853 | `seed10/hybrid/splice/splice/tight36` | `ex236_tight36.aig` |

### ex237

score 85.67 · VBS depths 27 · covered 27 · front steps 24 · min depth 14 (3361 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3361 | `seed10/hybrid/splice/splice/tight14` | `ex237_tight14.aig` |
| 15 | 3342 | `seed10/hybrid/splice/splice/tight15` | `ex237_tight15.aig` |
| 16 | 3338 | `seed10/hybrid/splice/splice/tight16` | `ex237_tight16.aig` |
| 17 | 2191 | `seed10/hybrid/splice/splice/tight17` | `ex237_tight17.aig` |
| 19 | 1171 | `seed10/hybrid/splice/splice/tight19` | `ex237_tight19.aig` |
| 20 | 1107 | `seed10/hybrid/splice/splice/tight20` | `ex237_tight20.aig` |
| 21 | 1085 | `seed10/hybrid/splice/splice/tight21` | `ex237_tight21.aig` |
| 22 | 1072 | `seed10/hybrid/splice/splice/tight22` | `ex237_tight22.aig` |
| 23 | 1065 | `seed10/hybrid/splice/splice/tight23` | `ex237_tight23.aig` |
| 24 | 1059 | `seed10/hybrid/cone-beam/cone-beam/w20-l24` | `ex237_beam20_l24.aig` |
| 25 | 1056 | `seed10/hybrid/splice/splice/tight25` | `ex237_tight25.aig` |
| 26 | 1048 | `seed10/hybrid/splice/splice/tight26` | `ex237_tight26.aig` |
| 33 | 995 | `seed10/hybrid/splice/splice/fast33` | `ex237_fast33.aig` |
| 34 | 977 | `seed10/hybrid/splice/splice/fast34` | `ex237_fast34.aig` |
| 35 | 955 | `seed10/hybrid/splice/splice/fast36` | `ex237_fast36.aig` |
| 36 | 946 | `seed10/hybrid/splice/splice/tight36` | `ex237_tight36.aig` |
| 39 | 896 | `seed10/hybrid/splice/splice/fast40` | `ex237_fast40.aig` |
| 40 | 885 | `seed10/hybrid/splice/splice/tight40` | `ex237_tight40.aig` |
| 46 | 870 | `seed10/hybrid/splice/splice/fast48` | `ex237_fast48.aig` |
| 47 | 863 | `seed10/hybrid/splice/splice/tight48` | `ex237_tight48.aig` |
| 48 | 860 | `seed10/hybrid/splice/splice/fast50` | `ex237_fast50.aig` |
| 49 | 855 | `seed10/hybrid/splice/splice/tight50` | `ex237_tight50.aig` |
| 52 | 846 | `seed10/hybrid/splice/splice/fast54` | `ex237_fast54.aig` |
| 53 | 839 | `seed10/hybrid/splice/splice/tight54` | `ex237_tight54.aig` |

### ex238

score 94.80 · VBS depths 20 · covered 20 · front steps 9 · min depth 12 (1548 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1548 | `seed10/hybrid/splice/splice/tight12` | `ex238_tight12.aig` |
| 13 | 1363 | `seed10/hybrid/splice/splice/tight13` | `ex238_tight13.aig` |
| 14 | 1360 | `seed10/hybrid/splice/splice/slack14` | `ex238_slack14.aig` |
| 18 | 1073 | `seed10/hybrid/splice/splice/tight18` | `ex238_tight18.aig` |
| 19 | 1024 | `seed10/hybrid/splice/splice/slack19` | `ex238_slack19.aig` |
| 20 | 1002 | `seed10/hybrid/splice/splice/tight20` | `ex238_tight20.aig` |
| 23 | 999 | `seed10/hybrid/splice/splice/fast24` | `ex238_fast24.aig` |
| 24 | 980 | `seed10/hybrid/splice/splice/slack24` | `ex238_slack24.aig` |
| 30 | 969 | `seed10/hybrid/splice/splice/tight30` | `ex238_tight30.aig` |

### ex239

score 81.13 · VBS depths 15 · covered 15 · front steps 16 · min depth 14 (3526 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3526 | `seed10/hybrid/splice/splice/tight14` | `ex239_tight14.aig` |
| 15 | 3499 | `seed7/hybrid/wide/remap/L15` | `ex239_l15.aig` |
| 16 | 3176 | `seed10/hybrid/splice/splice/tight16` | `ex239_tight16.aig` |
| 17 | 2995 | `seed10/hybrid/splice/splice/tight17` | `ex239_tight17.aig` |
| 18 | 1889 | `seed10/hybrid/splice/splice/tight18` | `ex239_tight18.aig` |
| 19 | 1393 | `seed10/hybrid/splice/splice/tight19` | `ex239_tight19.aig` |
| 20 | 1368 | `seed10/hybrid/splice/splice/tight20` | `ex239_tight20.aig` |
| 21 | 1349 | `seed10/hybrid/splice/splice/tight21` | `ex239_tight21.aig` |
| 22 | 1341 | `seed10/hybrid/splice/splice/tight22` | `ex239_tight22.aig` |
| 23 | 1331 | `seed10/hybrid/splice/splice/tight23` | `ex239_tight23.aig` |
| 26 | 1314 | `seed10/hybrid/splice/splice/tight26` | `ex239_tight26.aig` |
| 27 | 1312 | `seed10/hybrid/splice/splice/tight27` | `ex239_tight27.aig` |
| 29 | 1310 | `seed10/hybrid/splice/splice/fast30` | `ex239_fast30.aig` |
| 32 | 1076 | `seed10/hybrid/splice/splice/tight32` | `ex239_tight32.aig` |
| 49 | 969 | `seed10/hybrid/splice/splice/fast52` | `ex239_fast52.aig` |
| 50 | 957 | `seed10/hybrid/splice/splice/tight52` | `ex239_tight52.aig` |

### ex240

score 86.34 · VBS depths 32 · covered 32 · front steps 29 · min depth 14 (1562 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1562 | `seed10/hybrid/graft/graft/slack14` | `ex240_slack14.aig` |
| 15 | 1511 | `seed10/hybrid/graft/graft/tight15` | `ex240_tight15.aig` |
| 16 | 1467 | `seed10/hybrid/graft/graft/tight16` | `ex240_tight16.aig` |
| 17 | 1460 | `seed10/hybrid/graft/graft/tight17` | `ex240_tight17.aig` |
| 19 | 1324 | `seed10/hybrid/graft/graft/slack19` | `ex240_slack19.aig` |
| 20 | 1015 | `seed10/hybrid/graft/graft/slack20` | `ex240_slack20.aig` |
| 21 | 971 | `seed10/hybrid/graft/graft/tight21` | `ex240_tight21.aig` |
| 22 | 487 | `seed10/gpu/FractionTripleInject/FractionTripleInject/tinypairsplit+abcsyn/dmin_polish` | `dmin_polish.aig` |
| 23 | 470 | `seed10/gpu/FractionTripleInject/FractionTripleInject/tinyrecsplit+abcsyn/dmin_polish` | `dmin_polish.aig` |
| 24 | 435 | `seed10/gpu/FractionTripleInject/FractionTripleInject/tinypairsplit+abcsyn/d24_polish` | `d24_polish.aig` |
| 28 | 402 | `seed10/hybrid/graft/graft/fast29` | `ex240_fast29.aig` |
| 29 | 395 | `seed10/hybrid/graft/graft/tight29` | `ex240_tight29.aig` |
| 30 | 361 | `seed10/hybrid/graft/graft/tight30` | `ex240_tight30.aig` |
| 31 | 354 | `seed10/hybrid/graft/graft/tight31` | `ex240_tight31.aig` |
| 32 | 331 | `seed10/hybrid/splice/splice/fast33` | `ex240_fast33.aig` |
| 33 | 328 | `seed10/hybrid/graft/graft/fast34` | `ex240_fast34.aig` |
| 34 | 320 | `seed10/hybrid/graft/graft/fast35` | `ex240_fast35.aig` |
| 35 | 316 | `seed10/hybrid/graft/graft/fast36` | `ex240_fast36.aig` |
| 36 | 313 | `seed10/hybrid/graft/graft/tight36` | `ex240_tight36.aig` |
| 37 | 310 | `seed10/hybrid/graft/graft/tight37` | `ex240_tight37.aig` |
| 38 | 308 | `fam/gpu3/gpu3/L5/d38_sweep` | `d38_sweep.aig` |
| 39 | 304 | `seed10/hybrid/splice/splice/fast40` | `ex240_fast40.aig` |
| 40 | 303 | `fam/gpu3/gpu3/L5/d40_sweep` | `d40_sweep.aig` |
| 41 | 301 | `seed10/hybrid/graft/graft/fast42` | `ex240_fast42.aig` |
| 42 | 300 | `fam/gpu3/gpu3/L5/d42_sweep` | `d42_sweep.aig` |
| 43 | 299 | `fam/gpu3/gpu3/L5/d43_sweep` | `d43_sweep.aig` |
| 44 | 298 | `fam/gpu3/gpu3/L3/d44_sweep` | `d44_sweep.aig` |
| 46 | 292 | `seed10/hybrid/graft/graft/fast47` | `ex240_fast47.aig` |
| 47 | 291 | `fam/sweep3/g0/d47_polish` | `ex240_g0-d47_polish_L47_291.aig` |

### ex241

score 86.40 · VBS depths 15 · covered 15 · front steps 11 · min depth 12 (956 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 956 | `seed10/hybrid/splice/splice/slack12` | `ex241_slack12.aig` |
| 13 | 931 | `seed10/hybrid/splice/splice/slack13` | `ex241_slack13.aig` |
| 15 | 363 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 265 | `seed9/gpu/recover/recover/L16/dmin_polish` | `dmin_polish.aig` |
| 17 | 254 | `seed8/gpu/critical/critical/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 245 | `seed10/hybrid/splice/splice/slack18` | `ex241_slack18.aig` |
| 19 | 240 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 231 | `seed10/hybrid/splice/splice/tight20` | `ex241_tight20.aig` |
| 24 | 225 | `seed10/hybrid/splice/splice/tight24` | `ex241_tight24.aig` |
| 25 | 223 | `seed10/hybrid/splice/splice/fast26` | `ex241_fast26.aig` |
| 26 | 221 | `fam/sweep3/g1/d27_sweep` | `ex241_g1-d27_sweep_L26_221.aig` |

### ex242

score 85.27 · VBS depths 15 · covered 15 · front steps 15 · min depth 12 (695 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 695 | `seed10/hybrid/splice/splice/tight12` | `ex242_tight12.aig` |
| 13 | 673 | `seed10/hybrid/splice/splice/tight13` | `ex242_tight13.aig` |
| 15 | 670 | `seed10/hybrid/splice/splice/slack15` | `ex242_slack15.aig` |
| 16 | 335 | `seed10/hybrid/splice/splice/tight16` | `ex242_tight16.aig` |
| 17 | 306 | `gpu-smooth-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 297 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 19 | 275 | `seed10/hybrid/splice/splice/fast20` | `ex242_fast20.aig` |
| 20 | 269 | `fam/gpu4/s2/d20_sweep` | `d20_sweep.aig` |
| 21 | 268 | `seed10/hybrid/splice/splice/fast22` | `ex242_fast22.aig` |
| 22 | 256 | `seed10/hybrid/splice/splice/fast23` | `ex242_fast23.aig` |
| 23 | 249 | `fam/gpu4/s2/d23_polish` | `d23_polish.aig` |
| 24 | 245 | `seed10/hybrid/splice/splice/tight24` | `ex242_tight24.aig` |
| 25 | 243 | `fam/gpu4/s2/d25_polish` | `d25_polish.aig` |
| 35 | 242 | `seed10/hybrid/splice/splice/fast36` | `ex242_fast36.aig` |
| 36 | 238 | `seed10/hybrid/splice/splice/tight36` | `ex242_tight36.aig` |

### ex243

score 148.82 · VBS depths 78 · covered 78 · front steps 32 · min depth 14 (2413 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2413 | `seed10/hybrid/splice/splice/tight14` | `ex243_tight14.aig` |
| 15 | 2080 | `seed10/hybrid/splice/splice/tight15` | `ex243_tight15.aig` |
| 16 | 1458 | `seed10/hybrid/splice/splice/tight16` | `ex243_tight16.aig` |
| 17 | 1180 | `seed10/hybrid/splice/splice/tight17` | `ex243_tight17.aig` |
| 18 | 996 | `seed10/hybrid/remap/remap/L18` | `ex243_l18.aig` |
| 19 | 976 | `seed10/hybrid/splice/splice/tight19` | `ex243_tight19.aig` |
| 20 | 964 | `seed10/hybrid/splice/splice/tight20` | `ex243_tight20.aig` |
| 22 | 963 | `seed10/hybrid/splice/splice/tight24` | `ex243_tight24.aig` |
| 48 | 866 | `seed10/hybrid/splice/splice/tight48` | `ex243_tight48.aig` |
| 52 | 854 | `seed10/hybrid/splice/splice/fast53` | `ex243_fast53.aig` |
| 53 | 770 | `seed10/hybrid/splice/splice/fast54` | `ex243_fast54.aig` |
| 54 | 769 | `seed10/hybrid/splice/splice/slack54` | `ex243_slack54.aig` |
| 58 | 762 | `seed10/hybrid/splice/splice/fast59` | `ex243_fast59.aig` |
| 59 | 761 | `seed10/hybrid/splice/splice/tight59` | `ex243_tight59.aig` |
| 61 | 622 | `seed10/hybrid/splice/splice/fast62` | `ex243_fast62.aig` |
| 62 | 586 | `seed10/hybrid/splice/splice/fast63` | `ex243_fast63.aig` |
| 63 | 581 | `seed10/hybrid/splice/splice/fast64` | `ex243_fast64.aig` |
| 64 | 580 | `seed10/hybrid/splice/splice/slack64` | `ex243_slack64.aig` |
| 65 | 578 | `seed10/hybrid/splice/splice/slack65` | `ex243_slack65.aig` |
| 66 | 574 | `seed10/hybrid/splice/splice/slack66` | `ex243_slack66.aig` |
| 68 | 562 | `seed10/hybrid/splice/splice/slack68` | `ex243_slack68.aig` |
| 71 | 554 | `seed10/hybrid/splice/splice/fast72` | `ex243_fast72.aig` |
| 72 | 553 | `seed10/hybrid/splice/splice/slack72` | `ex243_slack72.aig` |
| 74 | 552 | `seed10/hybrid/splice/splice/tight74` | `ex243_tight74.aig` |
| 75 | 551 | `seed10/hybrid/splice/splice/fast76` | `ex243_fast76.aig` |
| 76 | 550 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L76` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L76.aig` |
| 77 | 549 | `fam/sweep4/ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L77` | `ex243_ex243_ex243_log_rdch_d807c1_T60-sweep4L91_622dfd_T60-sweep4L77.aig` |
| 79 | 546 | `seed10/hybrid/splice/splice/slack80` | `ex243_slack80.aig` |
| 80 | 541 | `seed10/hybrid/splice/splice/slack81` | `ex243_slack81.aig` |
| 89 | 533 | `seed10/hybrid/splice/splice/fast92` | `ex243_fast92.aig` |
| 90 | 532 | `seed10/hybrid/splice/splice/tight92` | `ex243_tight92.aig` |
| 93 | 531 | `seed10/hybrid/splice/splice/tight95` | `ex243_tight95.aig` |

### ex244

score 77.65 · VBS depths 17 · covered 17 · front steps 14 · min depth 11 (567 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 567 | `seed10/hybrid/splice/splice/slack11` | `ex244_slack11.aig` |
| 12 | 478 | `seed10/hybrid/splice/splice/tight12` | `ex244_tight12.aig` |
| 13 | 471 | `gpu-smooth-vbs/L16/d13_polish` | `d13_polish.aig` |
| 14 | 459 | `seed10/hybrid/splice/splice/tight14` | `ex244_tight14.aig` |
| 16 | 391 | `seed10/hybrid/remap/remap/L16` | `ex244_l16.aig` |
| 17 | 326 | `seed10/hybrid/splice/splice/tight17` | `ex244_tight17.aig` |
| 18 | 323 | `seed9/gpu/recover/recover/L17/d18_polish` | `d18_polish.aig` |
| 20 | 242 | `seed10/hybrid/splice/splice/slack20` | `ex244_slack20.aig` |
| 21 | 233 | `seed10/hybrid/splice/splice/tight21` | `ex244_tight21.aig` |
| 22 | 224 | `seed10/hybrid/splice/splice/tight22` | `ex244_tight22.aig` |
| 23 | 200 | `seed10/hybrid/splice/splice/tight23` | `ex244_tight23.aig` |
| 26 | 191 | `seed10/hybrid/splice/splice/slack26` | `ex244_slack26.aig` |
| 31 | 190 | `seed10/hybrid/splice/splice/fast32` | `ex244_fast32.aig` |
| 32 | 189 | `seed10/hybrid/splice/splice/tight32` | `ex244_tight32.aig` |

### ex245

score 70.90 · VBS depths 20 · covered 20 · front steps 21 · min depth 12 (1171 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1171 | `seed10/hybrid/graft/graft/tight12` | `ex245_tight12.aig` |
| 13 | 1107 | `seed10/hybrid/graft/graft/slack13` | `ex245_slack13.aig` |
| 14 | 1089 | `seed10/hybrid/graft/graft/tight14` | `ex245_tight14.aig` |
| 15 | 799 | `seed10/hybrid/graft/graft/tight15` | `ex245_tight15.aig` |
| 17 | 529 | `seed10/hybrid/graft/graft/tight17` | `ex245_tight17.aig` |
| 18 | 513 | `seed10/hybrid/graft/graft/fast19` | `ex245_fast19.aig` |
| 19 | 483 | `seed10/hybrid/graft/graft/tight19` | `ex245_tight19.aig` |
| 21 | 390 | `seed10/gpu/SharedCarry/SharedCarry/effcarry+abcbal/dmin_polish` | `dmin_polish.aig` |
| 22 | 371 | `seed10/gpu/SharedCarry/SharedCarry/effcarry+abcbal/d22_polish` | `d22_polish.aig` |
| 25 | 345 | `seed10/hybrid/graft/graft/tight25` | `ex245_tight25.aig` |
| 26 | 340 | `seed9/gpu/recover/recover/L25/d26_polish` | `d26_polish.aig` |
| 27 | 332 | `seed10/hybrid/splice/splice/fast28` | `ex245_fast28.aig` |
| 28 | 310 | `seed10/hybrid/graft/graft/slack28` | `ex245_slack28.aig` |
| 33 | 281 | `seed10/hybrid/graft/graft/fast34` | `ex245_fast34.aig` |
| 34 | 280 | `seed10/hybrid/graft/graft/slack34` | `ex245_slack34.aig` |
| 35 | 277 | `seed10/hybrid/graft/graft/fast36` | `ex245_fast36.aig` |
| 36 | 274 | `seed10/hybrid/graft/graft/tight36` | `ex245_tight36.aig` |
| 37 | 272 | `seed10/hybrid/graft/graft/tight37` | `ex245_tight37.aig` |
| 39 | 270 | `seed10/hybrid/graft/graft/slack40` | `ex245_slack40.aig` |
| 41 | 268 | `fam/gpu2/gpu2/L2/d41_polish` | `d41_polish.aig` |
| 44 | 264 | `seed10/hybrid/graft/graft/fast45` | `ex245_fast45.aig` |

### ex246

score 79.45 · VBS depths 11 · covered 11 · front steps 11 · min depth 11 (579 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 579 | `seed10/hybrid/splice/splice/tight11` | `ex246_tight11.aig` |
| 12 | 309 | `seed10/hybrid/splice/splice/tight12` | `ex246_tight12.aig` |
| 13 | 272 | `seed7/hybrid/wide/remap/L13` | `ex246_l13.aig` |
| 14 | 184 | `seed10/hybrid/splice/splice/tight14` | `ex246_tight14.aig` |
| 15 | 171 | `seed10/hybrid/splice/splice/fast16` | `ex246_fast16.aig` |
| 16 | 165 | `seed10/hybrid/splice/splice/tight16` | `ex246_tight16.aig` |
| 17 | 157 | `seed10/hybrid/splice/splice/tight17` | `ex246_tight17.aig` |
| 18 | 154 | `seed10/hybrid/splice/splice/fast19` | `ex246_fast19.aig` |
| 19 | 149 | `seed10/hybrid/splice/splice/slack19` | `ex246_slack19.aig` |
| 20 | 148 | `seed10/hybrid/splice/splice/slack20` | `ex246_slack20.aig` |
| 22 | 146 | `seed10/hybrid/splice/splice/slack22` | `ex246_slack22.aig` |

### ex247

score 88.00 · VBS depths 16 · covered 16 · front steps 14 · min depth 11 (566 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 566 | `seed10/hybrid/splice/splice/fast11` | `ex247_fast11.aig` |
| 12 | 349 | `seed9/hybrid/recover/recover/L12` | `ex247_L12.aig` |
| 13 | 326 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 182 | `seed10/hybrid/splice/splice/slack14` | `ex247_slack14.aig` |
| 15 | 175 | `seed7/gpu/wide/remap/L14/d15_polish` | `d15_polish.aig` |
| 16 | 169 | `seed10/hybrid/splice/splice/slack16` | `ex247_slack16.aig` |
| 18 | 164 | `seed10/hybrid/splice/splice/tight18` | `ex247_tight18.aig` |
| 19 | 161 | `fam/gpu4/s0/d19_polish` | `d19_polish.aig` |
| 20 | 158 | `fam/gpu4/s0/d20_polish` | `d20_polish.aig` |
| 21 | 156 | `seed10/hybrid/splice/splice/fast22` | `ex247_fast22.aig` |
| 22 | 154 | `seed10/hybrid/splice/splice/fast23` | `ex247_fast23.aig` |
| 23 | 152 | `seed10/hybrid/splice/splice/fast24` | `ex247_fast24.aig` |
| 24 | 151 | `fam/gpu4/s1/d24_sweep` | `d24_sweep.aig` |
| 25 | 150 | `fam/gpu4/s0/d25_sweep` | `d25_sweep.aig` |

### ex248

score 88.62 · VBS depths 16 · covered 16 · front steps 11 · min depth 13 (405 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 405 | `seed9/hybrid/recover/recover/L13` | `ex248_L13.aig` |
| 14 | 360 | `seed10/hybrid/splice/splice/tight14` | `ex248_tight14.aig` |
| 15 | 323 | `seed8/gpu/fmod-residue-class/fmod/residue-class-pair-binary+abcrw/dmin_polish` | `dmin_polish.aig` |
| 16 | 302 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-pair-binary+abcdc/dmin_polish` | `dmin_polish.aig` |
| 17 | 285 | `seed10/hybrid/splice/splice/tight17` | `ex248_tight17.aig` |
| 18 | 279 | `seed8/gpu/fmod-residue-residue/fmod/residue-residue-tree-binary/d18_polish` | `d18_polish.aig` |
| 20 | 275 | `seed10/hybrid/splice/splice/tight21` | `ex248_tight21.aig` |
| 25 | 274 | `seed10/hybrid/splice/splice/tight25` | `ex248_tight25.aig` |
| 26 | 232 | `fam/gpu2/gpu2/L0/d26_polish` | `d26_polish.aig` |
| 27 | 225 | `fam/gpu2/gpu2/L0/d27_sweep` | `d27_sweep.aig` |
| 29 | 224 | `fam/gpu2/gpu2/L1/d32_sweep` | `d32_sweep.aig` |

### ex249

score 81.73 · VBS depths 11 · covered 11 · front steps 7 · min depth 10 (248 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 248 | `seed9/hybrid/recover/recover/L10` | `ex249_L10.aig` |
| 11 | 241 | `seed10/hybrid/splice/splice/slack11` | `ex249_slack11.aig` |
| 12 | 156 | `seed7/gpu/wide/remap/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 140 | `seed10/hybrid/splice/splice/tight13` | `ex249_tight13.aig` |
| 14 | 133 | `seed10/hybrid/splice/splice/tight14` | `ex249_tight14.aig` |
| 15 | 131 | `seed7/gpu/wide/remap/L12/d15_polish` | `d15_polish.aig` |
| 16 | 129 | `seed10/hybrid/splice/splice/tight16` | `ex249_tight16.aig` |

### ex250

score 69.90 · VBS depths 20 · covered 20 · front steps 19 · min depth 13 (1504 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1504 | `seed10/hybrid/graft/graft/slack13` | `ex250_slack13.aig` |
| 14 | 676 | `seed10/gpu/dotdirect/dotdirect/lateinvert+abcy4/dmin_polish` | `dmin_polish.aig` |
| 15 | 669 | `seed10/gpu/dotdirect/dotdirect/lateinvert+abcy4/d15_polish` | `d15_polish.aig` |
| 16 | 543 | `seed10/hybrid/graft/graft/slack16` | `ex250_slack16.aig` |
| 17 | 529 | `seed10/hybrid/graft/graft/slack17` | `ex250_slack17.aig` |
| 18 | 526 | `seed10/hybrid/graft/graft/tight18` | `ex250_tight18.aig` |
| 19 | 520 | `seed10/hybrid/graft/graft/tight19` | `ex250_tight19.aig` |
| 20 | 499 | `seed10/hybrid/graft/graft/slack20` | `ex250_slack20.aig` |
| 21 | 488 | `seed10/hybrid/graft/graft/tight21` | `ex250_tight21.aig` |
| 22 | 466 | `seed10/hybrid/graft/graft/tight22` | `ex250_tight22.aig` |
| 23 | 455 | `seed10/hybrid/graft/graft/tight23` | `ex250_tight23.aig` |
| 24 | 404 | `seed10/hybrid/graft/graft/slack24` | `ex250_slack24.aig` |
| 25 | 385 | `seed10/hybrid/graft/graft/tight25` | `ex250_tight25.aig` |
| 26 | 371 | `seed10/hybrid/graft/graft/tight26` | `ex250_tight26.aig` |
| 28 | 352 | `seed10/hybrid/graft/graft/tight28` | `ex250_tight28.aig` |
| 29 | 346 | `seed10/hybrid/graft/graft/fast30` | `ex250_fast30.aig` |
| 30 | 343 | `seed10/hybrid/graft/graft/tight30` | `ex250_tight30.aig` |
| 32 | 341 | `seed10/hybrid/graft/graft/fast33` | `ex250_fast33.aig` |
| 33 | 338 | `seed10/hybrid/graft/graft/tight33` | `ex250_tight33.aig` |

### ex251

score 156.06 · VBS depths 18 · covered 18 · front steps 15 · min depth 13 (2732 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2732 | `seed10/hybrid/graft/graft/slack13` | `ex251_slack13.aig` |
| 14 | 1954 | `seed10/hybrid/graft/graft/slack14` | `ex251_slack14.aig` |
| 15 | 1757 | `seed10/hybrid/cone-beam/cone-beam/w20-l15` | `ex251_beam20_l15.aig` |
| 16 | 949 | `seed10/gpu/dotradix/dotradix/projectwidth4earlybudget0+abcy7/d22_sweep` | `d22_sweep.aig` |
| 17 | 893 | `seed10/hybrid/graft/graft/tight17` | `ex251_tight17.aig` |
| 18 | 879 | `seed10/hybrid/graft/graft/tight18` | `ex251_tight18.aig` |
| 19 | 311 | `seed10/hybrid/graft/graft/tight19` | `ex251_tight19.aig` |
| 20 | 299 | `seed10/hybrid/graft/graft/fast21` | `ex251_fast21.aig` |
| 21 | 262 | `seed10/hybrid/graft/graft/tight21` | `ex251_tight21.aig` |
| 22 | 251 | `seed10/hybrid/graft/graft/tight22` | `ex251_tight22.aig` |
| 23 | 241 | `seed10/hybrid/graft/graft/tight24` | `ex251_tight24.aig` |
| 25 | 240 | `seed10/hybrid/graft/graft/fast26` | `ex251_fast26.aig` |
| 26 | 239 | `fam/gpu4/s0/d26_polish` | `d26_polish.aig` |
| 28 | 235 | `seed10/hybrid/graft/graft/fast31` | `ex251_fast31.aig` |
| 30 | 233 | `seed10/hybrid/graft/graft/tight31` | `ex251_tight31.aig` |

### ex252

score 105.08 · VBS depths 13 · covered 13 · front steps 10 · min depth 13 (1016 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1016 | `seed10/hybrid/splice/splice/slack13` | `ex252_slack13.aig` |
| 14 | 1000 | `seed10/hybrid/splice/splice/slack14` | `ex252_slack14.aig` |
| 15 | 246 | `seed10/hybrid/splice/splice/tight15` | `ex252_tight15.aig` |
| 16 | 170 | `seed10/hybrid/splice/splice/fast17` | `ex252_fast17.aig` |
| 17 | 150 | `gpu-fam-plus/L17/plus0_polish` | `plus0_polish.aig` |
| 18 | 141 | `seed9/gpu/dpheap/dpheap/base+abcd/dmin_polish` | `dmin_polish.aig` |
| 19 | 134 | `seed9/gpu/dpheap/dpheap/base+abcd/d19_polish` | `d19_polish.aig` |
| 20 | 128 | `fam/gpu4/s2/d20_polish` | `d20_polish.aig` |
| 21 | 127 | `fam/gpu4/s2/d21_sweep` | `d21_sweep.aig` |
| 28 | 124 | `fam/gpu4/s0/d29_polish` | `d29_polish.aig` |

### ex253

score 97.40 · VBS depths 10 · covered 10 · front steps 8 · min depth 12 (170 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 170 | `seed10/hybrid/splice/splice/slack12` | `ex253_slack12.aig` |
| 13 | 144 | `seed9/hybrid/recover/recover/L13` | `ex253_L13.aig` |
| 14 | 138 | `seed10/hybrid/splice/splice/fast16` | `ex253_fast16.aig` |
| 16 | 137 | `fam/gpu4/s0/d16_polish` | `d16_polish.aig` |
| 18 | 117 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 115 | `gpu-fam-plus/L19/plus0_polish` | `plus0_polish.aig` |
| 20 | 113 | `gpu-fam-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 112 | `small/plus2_sweep` | `plus2_sweep.aig` |

### ex254

score 81.63 · VBS depths 30 · covered 30 · front steps 24 · min depth 14 (3068 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3068 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 15 | 910 | `seed10/hybrid/graft/graft/tight15` | `ex254_tight15.aig` |
| 16 | 862 | `seed10/hybrid/graft/graft/slack16` | `ex254_slack16.aig` |
| 18 | 804 | `seed10/hybrid/graft/graft/tight18` | `ex254_tight18.aig` |
| 19 | 793 | `seed10/hybrid/graft/graft/fast20` | `ex254_fast20.aig` |
| 20 | 765 | `seed10/hybrid/graft/graft/slack20` | `ex254_slack20.aig` |
| 23 | 758 | `seed10/hybrid/graft/graft/slack23` | `ex254_slack23.aig` |
| 25 | 622 | `seed10/gpu/AccumInvert/AccumInvert/hot1+abcd6-d8-d4/dmin_polish` | `dmin_polish.aig` |
| 26 | 528 | `seed10/hybrid/graft/graft/slack26` | `ex254_slack26.aig` |
| 27 | 462 | `seed10/gpu/AccumInvert/AccumInvert/mod1+abcd6-d4/dmin_polish` | `dmin_polish.aig` |
| 28 | 452 | `seed10/gpu/AccumInvert/AccumInvert/mod1+abcd6-d4/d28_polish` | `d28_polish.aig` |
| 30 | 421 | `seed10/gpu/AccumWindow/AccumWindow/mod0+abcdsd/dmin_polish` | `dmin_polish.aig` |
| 31 | 420 | `seed10/gpu/AccumWindow/AccumWindow/mod0+abcdsd/d31_polish` | `d31_polish.aig` |
| 32 | 404 | `seed10/gpu/AccumInvert/AccumInvert/mod1+abcd6-d4/d33_polish` | `d33_polish.aig` |
| 35 | 365 | `seed10/gpu/AccumWindow/AccumWindow/mod0+abcdsd/d35_polish` | `d35_polish.aig` |
| 41 | 358 | `seed10/gpu/AccumWindow/AccumWindow/mod0+abcdsd/d41_polish` | `d41_polish.aig` |
| 43 | 352 | `seed10/hybrid/graft/graft/fast45` | `ex254_fast45.aig` |
| 44 | 350 | `seed10/hybrid/graft/graft/slack45` | `ex254_slack45.aig` |
| 47 | 343 | `seed10/hybrid/graft/graft/fast48` | `ex254_fast48.aig` |
| 48 | 340 | `seed10/hybrid/graft/graft/tight48` | `ex254_tight48.aig` |
| 50 | 334 | `seed10/hybrid/graft/graft/fast52` | `ex254_fast52.aig` |
| 51 | 333 | `seed10/hybrid/graft/graft/slack52` | `ex254_slack52.aig` |
| 55 | 324 | `seed10/hybrid/graft/graft/fast57` | `ex254_fast57.aig` |
| 56 | 321 | `seed10/hybrid/graft/graft/tight57` | `ex254_tight57.aig` |

### ex255

score 76.83 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (186 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 186 | `seed8/gpu/rescue/rescue/L9/dmin_polish` | `dmin_polish.aig` |
| 9 | 159 | `seed10/hybrid/splice/splice/tight9` | `ex255_tight9.aig` |
| 10 | 90 | `seed9/hybrid/wire/wire/d10n91l10i0` | `ex255_1_10_0.aig` |
| 11 | 89 | `seed8/gpu/critical/critical/L10/d11_polish` | `d11_polish.aig` |
| 12 | 85 | `seed9/gpu/wire/wire/d13n84l13i0/dmin_polish` | `dmin_polish.aig` |
| 13 | 82 | `seed9/gpu/wire/wire/d13n84l13i0/d13_polish` | `d13_polish.aig` |
| 15 | 81 | `seed9/hybrid/wire/wire/d15n82l15i0` | `ex255_5_15_0.aig` |

### ex256

score 77.56 · VBS depths 9 · covered 9 · front steps 10 · min depth 11 (623 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 623 | `seed10/hybrid/splice/splice/slack11` | `ex256_slack11.aig` |
| 12 | 374 | `seed10/hybrid/splice/splice/tight12` | `ex256_tight12.aig` |
| 13 | 164 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/dmin_polish` | `dmin_polish.aig` |
| 14 | 155 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d14_polish` | `d14_polish.aig` |
| 15 | 151 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d15_polish` | `d15_polish.aig` |
| 16 | 147 | `seed10/hybrid/splice/splice/slack16` | `ex256_slack16.aig` |
| 17 | 145 | `seed9/gpu/wire/wire/d17n148l17i0/d17_polish` | `d17_polish.aig` |
| 18 | 142 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d18_polish` | `d18_polish.aig` |
| 19 | 141 | `seed9/gpu/tileheap/tileheap/L14+abcmixif/d20_polish` | `d20_polish.aig` |
| 20 | 136 | `seed9/hybrid/wire/wire/d20n137l20i0` | `ex256_7_20_0.aig` |

### ex257

score 85.64 · VBS depths 11 · covered 11 · front steps 11 · min depth 13 (3680 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3680 | `seed10/hybrid/splice/splice/slack13` | `ex257_slack13.aig` |
| 14 | 2483 | `seed10/hybrid/splice/splice/slack14` | `ex257_slack14.aig` |
| 15 | 262 | `seed10/hybrid/splice/splice/fast16` | `ex257_fast16.aig` |
| 16 | 243 | `gpu-smooth-plus/L23/dmin_polish` | `dmin_polish.aig` |
| 17 | 239 | `seed6/gpu/flatcarry/fc.dadda.depth.or.w4+dchif.d16.a268/d17_polish` | `d17_polish.aig` |
| 18 | 234 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 228 | `best/plus2_sweep` | `plus2_sweep.aig` |
| 20 | 225 | `gpu-smooth-plus/L18/plus2_polish` | `plus2_polish.aig` |
| 21 | 224 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 222 | `best/plus5_polish` | `plus5_polish.aig` |
| 23 | 220 | `gpu-smooth-plus/L22/plus2_sweep` | `plus2_sweep.aig` |

### ex258

score 91.80 · VBS depths 15 · covered 15 · front steps 13 · min depth 15 (10657 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10657 | `seed9/hybrid/recover/recover/L15` | `ex258_L15.aig` |
| 16 | 5244 | `seed10/hybrid/splice/splice/slack16` | `ex258_slack16.aig` |
| 17 | 368 | `seed7/gpu/sub/sub/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 351 | `gpu-smooth-plus/L19/dmin_sweep` | `dmin_sweep.aig` |
| 19 | 344 | `gpu-mulsq/struct_and.dadda.hyb4-sklansky.depth+dch_sopb@18/d19_polish` | `d19_polish.aig` |
| 20 | 339 | `seed10/hybrid/splice/splice/fast21` | `ex258_fast21.aig` |
| 21 | 330 | `seed7/gpu/sub/sub/L17/d21_polish` | `d21_polish.aig` |
| 22 | 326 | `seed10/hybrid/splice/splice/slack22` | `ex258_slack22.aig` |
| 23 | 322 | `gpu-smooth-plus/L21/plus2_sweep` | `plus2_sweep.aig` |
| 24 | 320 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 318 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |
| 26 | 316 | `gpu-smooth-plus/L26/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 314 | `seed10/hybrid/splice/splice/slack27` | `ex258_slack27.aig` |

### ex259

score 100.43 · VBS depths 14 · covered 14 · front steps 14 · min depth 17 (43197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43197 | `seed7/hybrid/wide/remap/L17` | `ex259_l17.aig` |
| 18 | 11236 | `seed9/gpu/recover/recover/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 494 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@19/dmin_polish` | `dmin_polish.aig` |
| 20 | 472 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@19/d20_polish` | `d20_polish.aig` |
| 21 | 459 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 452 | `seed10/hybrid/splice/splice/fast23` | `ex259_fast23.aig` |
| 23 | 440 | `seed10/hybrid/splice/splice/tight23` | `ex259_tight23.aig` |
| 24 | 438 | `gpu-smooth-plus/L24/plus0_sweep` | `plus0_sweep.aig` |
| 25 | 435 | `seed10/hybrid/splice/splice/tight25` | `ex259_tight25.aig` |
| 26 | 433 | `gpu-smooth-plus/L24/plus2_sweep` | `plus2_sweep.aig` |
| 27 | 431 | `seed10/hybrid/splice/splice/tight27` | `ex259_tight27.aig` |
| 29 | 426 | `seed10/hybrid/splice/splice/tight29` | `ex259_tight29.aig` |
| 30 | 425 | `gpu-smooth-plus/L21/plus10_sweep` | `plus10_sweep.aig` |
| 31 | 424 | `intarith/and-tdm-ripple-area` | `ex259_and-tdm-ripple-area.aig` |

### ex260

score 86.80 · VBS depths 5 · covered 5 · front steps 4 · min depth 8 (103 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 103 | `seed10/hybrid/splice/splice/tight8` | `ex260_tight8.aig` |
| 9 | 75 | `seed10/hybrid/splice/splice/fast10` | `ex260_fast10.aig` |
| 10 | 74 | `seed10/hybrid/splice/splice/slack10` | `ex260_slack10.aig` |
| 12 | 73 | `seed10/hybrid/splice/splice/tight13` | `ex260_tight13.aig` |

### ex261

score 85.15 · VBS depths 13 · covered 12 · front steps 9 · min depth 11 (343 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 343 | `seed9/gpu/recover/recover/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 213 | `seed10/hybrid/cone-beam/cone-beam/w20-l12` | `ex261_beam20_l12.aig` |
| 13 | 162 | `seed9/hybrid/wire/wire/d13n163l13i0` | `ex261_2_13_0.aig` |
| 14 | 153 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 15 | 150 | `seed10/hybrid/splice/splice/tight15` | `ex261_tight15.aig` |
| 16 | 145 | `seed9/hybrid/wire/wire/d16n146l16i0` | `ex261_4_16_0.aig` |
| 17 | 143 | `seed8/gpu/critical/critical/L13/d19_sweep` | `d19_sweep.aig` |
| 19 | 137 | `seed9/gpu/wire/wire/d20n140l20i0/d19_polish` | `d19_polish.aig` |
| 20 | 136 | `seed9/gpu/wire/wire/d20n140l20i0/d20_polish` | `d20_polish.aig` |

### ex262

score 104.33 · VBS depths 15 · covered 15 · front steps 11 · min depth 13 (1077 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1077 | `seed10/hybrid/splice/splice/tight13` | `ex262_tight13.aig` |
| 14 | 1057 | `seed10/hybrid/splice/splice/tight14` | `ex262_tight14.aig` |
| 15 | 684 | `seed10/hybrid/splice/splice/slack15` | `ex262_slack15.aig` |
| 16 | 248 | `gpu-mulsq/struct_and.dadda.csel8-arr0.depth+dch_sopb@16/dmin_polish` | `dmin_polish.aig` |
| 17 | 239 | `gpu-smooth-vbs/L16/d17_polish` | `d17_polish.aig` |
| 18 | 237 | `small/d18_sweep` | `d18_sweep.aig` |
| 19 | 228 | `gpu-smooth-plus/L17/plus2_polish` | `plus2_polish.aig` |
| 20 | 227 | `best/d20_polish` | `d20_polish.aig` |
| 21 | 226 | `gpu-smooth-plus/L19/plus2_sweep` | `plus2_sweep.aig` |
| 22 | 223 | `gpu-smooth-plus/L20/plus2_sweep` | `plus2_sweep.aig` |
| 23 | 221 | `gpu-smooth-plus/L20/plus5_sweep` | `plus5_sweep.aig` |

### ex263

score 89.00 · VBS depths 17 · covered 17 · front steps 13 · min depth 15 (5271 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5271 | `seed10/hybrid/splice/splice/slack15` | `ex263_slack15.aig` |
| 16 | 2795 | `seed10/hybrid/splice/splice/slack16` | `ex263_slack16.aig` |
| 17 | 371 | `seed7/gpu/sub/sub/L17/dmin_polish` | `dmin_polish.aig` |
| 18 | 355 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 19 | 346 | `gpu-mulsq/struct_and.dadda.arr0.depth+dch_sopb@18/d19_sweep` | `d19_sweep.aig` |
| 20 | 337 | `gpu-smooth-plus/L18/plus2_sweep` | `plus2_sweep.aig` |
| 21 | 330 | `seed10/hybrid/splice/splice/slack21` | `ex263_slack21.aig` |
| 22 | 325 | `seed7/gpu/sub/sub/L17/d22_polish` | `d22_polish.aig` |
| 23 | 321 | `seed10/hybrid/splice/splice/slack23` | `ex263_slack23.aig` |
| 24 | 320 | `gpu-smooth-plus/L24/plus0_sweep` | `plus0_sweep.aig` |
| 25 | 319 | `seed10/hybrid/splice/splice/fast26` | `ex263_fast26.aig` |
| 26 | 316 | `seed10/hybrid/splice/splice/fast27` | `ex263_fast27.aig` |
| 27 | 314 | `gpu-smooth-plus/L24/plus5_sweep` | `plus5_sweep.aig` |

### ex264

score 88.10 · VBS depths 21 · covered 21 · front steps 13 · min depth 17 (24448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 24448 | `seed7/hybrid/wide/remap/L17` | `ex264_l17.aig` |
| 18 | 13562 | `seed7/hybrid/wide/remap/L18` | `ex264_l18.aig` |
| 19 | 485 | `seed10/hybrid/splice/splice/tight19` | `ex264_tight19.aig` |
| 20 | 461 | `seed10/hybrid/splice/splice/tight20` | `ex264_tight20.aig` |
| 21 | 450 | `seed10/hybrid/splice/splice/fast22` | `ex264_fast22.aig` |
| 22 | 443 | `seed10/hybrid/splice/splice/tight22` | `ex264_tight22.aig` |
| 23 | 442 | `seed10/hybrid/splice/splice/tight23` | `ex264_tight23.aig` |
| 24 | 436 | `seed10/hybrid/splice/splice/slack24` | `ex264_slack24.aig` |
| 25 | 434 | `seed10/hybrid/splice/splice/fast26` | `ex264_fast26.aig` |
| 26 | 431 | `gpu-smooth-plus/L26/plus0_polish` | `plus0_polish.aig` |
| 28 | 429 | `gpu-smooth-plus/L26/plus2_sweep` | `plus2_sweep.aig` |
| 30 | 426 | `seed10/hybrid/splice/splice/fast31` | `ex264_fast31.aig` |
| 31 | 423 | `seed10/hybrid/splice/splice/slack31` | `ex264_slack31.aig` |

### ex265

score 77.67 · VBS depths 6 · covered 5 · front steps 3 · min depth 7 (42 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 7 | 42 | `seed9/gpu/wire/wire/d8n43l8i0/d10_polish` | `d10_polish.aig` |
| 12 | 40 | `seed9/hybrid/wire/wire/d11n42l13i2` | `ex265_2_13_2.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 79.83 · VBS depths 12 · covered 11 · front steps 11 · min depth 9 (105 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 105 | `seed10/hybrid/remap/remap/L9` | `ex266_l9.aig` |
| 10 | 100 | `seed9/gpu/wire/wire/d9n115l11i1/dmin_polish` | `dmin_polish.aig` |
| 12 | 98 | `seed10/hybrid/remap/remap/L12` | `ex266_l12.aig` |
| 13 | 93 | `seed10/hybrid/splice/splice/tight13` | `ex266_tight13.aig` |
| 15 | 88 | `seed9/hybrid/wire/wire/d13n103l15i1` | `ex266_2_15_1.aig` |
| 17 | 87 | `seed9/hybrid/wire/wire/d15n95l17i0` | `ex266_4_17_0.aig` |
| 18 | 83 | `seed9/hybrid/wire/wire/d18n85l18i0` | `ex266_5_18_0.aig` |
| 19 | 81 | `seed10/hybrid/splice/splice/fast20` | `ex266_fast20.aig` |
| 20 | 79 | `seed9/hybrid/wire/wire/d18n85l20i1` | `ex266_5_20_1.aig` |
| 21 | 78 | `seed10/hybrid/splice/splice/fast22` | `ex266_fast22.aig` |
| 23 | 76 | `fam/gpu3/gpu3/L5/d23_sweep` | `d23_sweep.aig` |

### ex267

score 84.95 · VBS depths 21 · covered 21 · front steps 24 · min depth 10 (347 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 347 | `gpu-smooth-vbs/L10/d12_sweep` | `d12_sweep.aig` |
| 11 | 303 | `fam/udiv-gpu:gpu-udiv/s1/plus0_polish` | `plus0_polish.aig` |
| 12 | 259 | `seed10/hybrid/splice/splice/tight12` | `ex267_tight12.aig` |
| 13 | 232 | `seed10/hybrid/remap/remap/L13` | `ex267_l13.aig` |
| 15 | 216 | `fam/sweep4/ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L15` | `ex267_ex267_radix16-pre-arrc0_70fdfd_T30-sweep4L15.aig` |
| 16 | 188 | `seed7/gpu/wide/remap/L17/dmin_polish` | `dmin_polish.aig` |
| 17 | 178 | `seed7/gpu/wide/remap/L17/d17_polish` | `d17_polish.aig` |
| 18 | 173 | `seed10/hybrid/splice/splice/fast19` | `ex267_fast19.aig` |
| 19 | 169 | `seed10/hybrid/splice/splice/tight19` | `ex267_tight19.aig` |
| 20 | 167 | `seed10/hybrid/splice/splice/fast21` | `ex267_fast21.aig` |
| 21 | 166 | `seed7/gpu/wide/remap/L17/d21_polish` | `d21_polish.aig` |
| 22 | 162 | `seed10/hybrid/splice/splice/fast23` | `ex267_fast23.aig` |
| 23 | 161 | `seed10/hybrid/splice/splice/slack23` | `ex267_slack23.aig` |
| 24 | 160 | `fam/gpu4/s0/d24_polish` | `d24_polish.aig` |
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

score 86.17 · VBS depths 30 · covered 30 · front steps 31 · min depth 12 (649 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 649 | `seed10/hybrid/splice/splice/slack12` | `ex268_slack12.aig` |
| 13 | 610 | `seed10/hybrid/splice/splice/tight13` | `ex268_tight13.aig` |
| 14 | 598 | `fam/sweep4/ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L14` | `ex268_ex268_ex268_ex268_ex268_d26_sweep_9d968d_T60-sweep4L13_b62c29_T30-sweep4L14_746f_00a7b3_T90-sweep4L14.aig` |
| 15 | 388 | `seed10/hybrid/splice/splice/fast16` | `ex268_fast16.aig` |
| 16 | 375 | `seed10/hybrid/splice/splice/tight16` | `ex268_tight16.aig` |
| 18 | 358 | `seed10/hybrid/splice/splice/fast19` | `ex268_fast19.aig` |
| 19 | 354 | `seed10/hybrid/splice/splice/slack19` | `ex268_slack19.aig` |
| 20 | 352 | `seed10/hybrid/splice/splice/fast21` | `ex268_fast21.aig` |
| 21 | 346 | `seed10/hybrid/splice/splice/tight21` | `ex268_tight21.aig` |
| 22 | 316 | `seed10/hybrid/splice/splice/tight22` | `ex268_tight22.aig` |
| 23 | 290 | `seed10/hybrid/splice/splice/tight23` | `ex268_tight23.aig` |
| 26 | 280 | `seed10/hybrid/splice/splice/fast27` | `ex268_fast27.aig` |
| 27 | 279 | `seed10/hybrid/splice/splice/tight27` | `ex268_tight27.aig` |
| 30 | 261 | `seed10/hybrid/splice/splice/fast31` | `ex268_fast31.aig` |
| 31 | 257 | `seed10/hybrid/splice/splice/slack31` | `ex268_slack31.aig` |
| 34 | 255 | `seed10/hybrid/splice/splice/tight34` | `ex268_tight34.aig` |
| 35 | 228 | `seed10/hybrid/splice/splice/tight35` | `ex268_tight35.aig` |
| 36 | 218 | `fam/gpu4/s2/dmin_polish` | `dmin_polish.aig` |
| 37 | 205 | `seed10/hybrid/splice/splice/fast38` | `ex268_fast38.aig` |
| 38 | 204 | `fam/gpu4/s2/d38_polish` | `d38_polish.aig` |
| 39 | 203 | `fam/gpu4/s2/d39_polish` | `d39_polish.aig` |
| 43 | 184 | `seed10/hybrid/splice/splice/fast44` | `ex268_fast44.aig` |
| 44 | 182 | `seed10/hybrid/splice/splice/fast45` | `ex268_fast45.aig` |
| 45 | 181 | `fam/gpu4/s2/d45_polish` | `d45_polish.aig` |
| 48 | 176 | `seed10/hybrid/splice/splice/fast49` | `ex268_fast49.aig` |
| 49 | 175 | `fam/gpu4/s2/d49_polish` | `d49_polish.aig` |
| 50 | 173 | `seed10/hybrid/splice/splice/fast51` | `ex268_fast51.aig` |
| 51 | 172 | `seed10/hybrid/splice/splice/tight51` | `ex268_tight51.aig` |
| 54 | 171 | `seed10/hybrid/splice/splice/fast55` | `ex268_fast55.aig` |
| 55 | 170 | `fam/sweep4/ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58` | `ex268_ex268_ex268_radix2-pre-arrc0dch2_250750_T60-sweep4L58_406288_T30_e54c85_T60-sweep4L58.aig` |
| 56 | 169 | `fam/gpu4/s0/d58_sweep` | `d58_sweep.aig` |

### ex269

score 94.30 · VBS depths 50 · covered 50 · front steps 46 · min depth 14 (1705 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1705 | `seed10/hybrid/splice/splice/slack14` | `ex269_slack14.aig` |
| 15 | 1663 | `seed10/hybrid/splice/splice/tight15` | `ex269_tight15.aig` |
| 16 | 1647 | `seed10/hybrid/splice/splice/tight16` | `ex269_tight16.aig` |
| 17 | 1523 | `seed10/hybrid/splice/splice/tight17` | `ex269_tight17.aig` |
| 19 | 578 | `seed10/hybrid/splice/splice/tight19` | `ex269_tight19.aig` |
| 21 | 526 | `seed10/hybrid/splice/splice/fast22` | `ex269_fast22.aig` |
| 22 | 519 | `seed7/gpu/wide/remap/L19/d22_polish` | `d22_polish.aig` |
| 25 | 458 | `seed10/hybrid/splice/splice/slack25` | `ex269_slack25.aig` |
| 26 | 441 | `seed10/hybrid/splice/splice/fast27` | `ex269_fast27.aig` |
| 27 | 407 | `seed10/hybrid/splice/splice/tight27` | `ex269_tight27.aig` |
| 28 | 397 | `seed10/hybrid/splice/splice/tight28` | `ex269_tight28.aig` |
| 29 | 374 | `seed10/hybrid/splice/splice/fast30` | `ex269_fast30.aig` |
| 30 | 370 | `seed10/hybrid/splice/splice/tight30` | `ex269_tight30.aig` |
| 32 | 363 | `seed10/hybrid/splice/splice/fast33` | `ex269_fast33.aig` |
| 33 | 362 | `seed10/hybrid/splice/splice/tight33` | `ex269_tight33.aig` |
| 36 | 347 | `seed10/hybrid/splice/splice/fast37` | `ex269_fast37.aig` |
| 37 | 341 | `seed10/hybrid/splice/splice/fast38` | `ex269_fast38.aig` |
| 38 | 340 | `seed10/hybrid/splice/splice/slack38` | `ex269_slack38.aig` |
| 48 | 337 | `seed10/hybrid/splice/splice/fast49` | `ex269_fast49.aig` |
| 49 | 334 | `seed10/hybrid/splice/splice/tight49` | `ex269_tight49.aig` |
| 50 | 315 | `seed10/hybrid/splice/splice/tight50` | `ex269_tight50.aig` |
| 51 | 304 | `seed10/hybrid/splice/splice/fast52` | `ex269_fast52.aig` |
| 52 | 301 | `seed10/hybrid/splice/splice/fast53` | `ex269_fast53.aig` |
| 53 | 298 | `seed10/hybrid/splice/splice/slack53` | `ex269_slack53.aig` |
| 54 | 295 | `small/d54_polish` | `d54_polish.aig` |
| 55 | 291 | `seed10/hybrid/splice/splice/fast56` | `ex269_fast56.aig` |
| 56 | 286 | `seed10/hybrid/splice/splice/fast57` | `ex269_fast57.aig` |
| 57 | 284 | `seed10/hybrid/splice/splice/tight57` | `ex269_tight57.aig` |
| 58 | 276 | `seed10/hybrid/splice/splice/fast59` | `ex269_fast59.aig` |
| 59 | 274 | `seed10/hybrid/splice/splice/tight59` | `ex269_tight59.aig` |
| 60 | 273 | `seed10/hybrid/splice/splice/fast61` | `ex269_fast61.aig` |
| 61 | 271 | `gpu-smooth-plus/L59/plus2_polish` | `plus2_polish.aig` |
| 62 | 266 | `seed10/hybrid/splice/splice/fast63` | `ex269_fast63.aig` |
| 63 | 263 | `seed10/hybrid/splice/splice/fast64` | `ex269_fast64.aig` |
| 64 | 261 | `gpu-smooth-plus/L59/plus5_polish` | `plus5_polish.aig` |
| 65 | 260 | `seed10/hybrid/splice/splice/fast66` | `ex269_fast66.aig` |
| 66 | 257 | `seed10/hybrid/splice/splice/fast67` | `ex269_fast67.aig` |
| 67 | 256 | `fam/gpu4/s0/d67_polish` | `d67_polish.aig` |
| 68 | 249 | `seed10/hybrid/splice/splice/fast69` | `ex269_fast69.aig` |
| 69 | 247 | `seed10/hybrid/splice/splice/fast70` | `ex269_fast70.aig` |
| 70 | 246 | `seed10/hybrid/splice/splice/tight70` | `ex269_tight70.aig` |
| 71 | 243 | `seed10/hybrid/splice/splice/fast72` | `ex269_fast72.aig` |
| 72 | 240 | `seed10/hybrid/splice/splice/fast73` | `ex269_fast73.aig` |
| 73 | 239 | `fam/gpu4/s0/d74_polish` | `d74_polish.aig` |
| 74 | 238 | `seed10/hybrid/splice/splice/fast75` | `ex269_fast75.aig` |
| 75 | 237 | `fam/gpu4/s0/d76_sweep` | `d76_sweep.aig` |

### ex270

score 85.54 · VBS depths 13 · covered 13 · front steps 6 · min depth 8 (396 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 396 | `seed10/hybrid/graft/graft/tight8` | `ex270_tight8.aig` |
| 9 | 308 | `seed10/hybrid/graft/graft/slack9` | `ex270_slack9.aig` |
| 10 | 228 | `seed10/gpu/sqmix/sqmix/L10+abc/dmin_polish` | `dmin_polish.aig` |
| 12 | 192 | `seed10/hybrid/graft/graft/fast13` | `ex270_fast13.aig` |
| 13 | 180 | `seed10/hybrid/cone-beam/cone-beam/w20-l13` | `ex270_beam20_l13.aig` |
| 14 | 174 | `seed10/hybrid/graft/graft/slack14` | `ex270_slack14.aig` |

### ex271

score 94.10 · VBS depths 30 · covered 30 · front steps 17 · min depth 11 (1104 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1104 | `seed10/hybrid/graft/graft/slack11` | `ex271_slack11.aig` |
| 12 | 869 | `seed10/gpu/sqmix/sqmix/L12+abc/dmin_polish` | `dmin_polish.aig` |
| 13 | 752 | `seed10/hybrid/cone-beam/cone-beam/w20-l13` | `ex271_beam20_l13.aig` |
| 14 | 605 | `seed10/hybrid/graft/graft/slack14` | `ex271_slack14.aig` |
| 15 | 357 | `seed10/hybrid/graft/graft/slack15` | `ex271_slack15.aig` |
| 16 | 339 | `seed10/hybrid/graft/graft/slack16` | `ex271_slack16.aig` |
| 20 | 334 | `seed10/hybrid/graft/graft/fast21` | `ex271_fast21.aig` |
| 21 | 331 | `seed10/hybrid/graft/graft/tight21` | `ex271_tight21.aig` |
| 22 | 329 | `seed10/hybrid/graft/graft/tight22` | `ex271_tight22.aig` |
| 23 | 324 | `seed10/hybrid/graft/graft/slack23` | `ex271_slack23.aig` |
| 24 | 321 | `seed10/hybrid/graft/graft/slack24` | `ex271_slack24.aig` |
| 26 | 317 | `seed10/hybrid/graft/graft/slack26` | `ex271_slack26.aig` |
| 28 | 315 | `seed10/hybrid/graft/graft/slack28` | `ex271_slack28.aig` |
| 29 | 314 | `seed10/hybrid/graft/graft/slack29` | `ex271_slack29.aig` |
| 30 | 312 | `gpu-smooth-plus/L28/plus2_sweep` | `plus2_sweep.aig` |
| 31 | 310 | `gpu-smooth-plus/L28/plus5_sweep` | `plus5_sweep.aig` |
| 32 | 305 | `seed10/hybrid/graft/graft/tight32` | `ex271_tight32.aig` |

### ex272

score 109.05 · VBS depths 22 · covered 22 · front steps 23 · min depth 13 (3177 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3177 | `seed10/gpu/sqmix/sqmix/L13+abc/dmin_polish` | `dmin_polish.aig` |
| 14 | 2727 | `seed10/hybrid/cone-beam/cone-beam/w20-l14` | `ex272_beam20_l14.aig` |
| 15 | 2201 | `seed10/hybrid/cone-beam/cone-beam/w20-l15` | `ex272_beam20_l15.aig` |
| 16 | 1708 | `seed10/hybrid/graft/graft/slack16` | `ex272_slack16.aig` |
| 17 | 569 | `seed10/hybrid/graft/graft/slack17` | `ex272_slack17.aig` |
| 18 | 539 | `seed10/hybrid/graft/graft/tight18` | `ex272_tight18.aig` |
| 20 | 526 | `seed10/hybrid/graft/graft/fast21` | `ex272_fast21.aig` |
| 21 | 519 | `seed10/hybrid/graft/graft/slack21` | `ex272_slack21.aig` |
| 22 | 509 | `seed10/hybrid/cone-beam/cone-beam/w20-l22` | `ex272_beam20_l22.aig` |
| 24 | 500 | `seed10/hybrid/graft/graft/tight24` | `ex272_tight24.aig` |
| 25 | 492 | `gpu-smooth-plus/L25/plus0_polish` | `plus0_polish.aig` |
| 27 | 488 | `seed10/hybrid/graft/graft/fast28` | `ex272_fast28.aig` |
| 28 | 485 | `gpu-smooth-plus/L28/plus0_polish` | `plus0_polish.aig` |
| 30 | 483 | `gpu-smooth-plus/L28/plus2_sweep` | `plus2_sweep.aig` |
| 31 | 481 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 32 | 480 | `gpu-smooth-plus/L31/plus2_sweep` | `plus2_sweep.aig` |
| 33 | 479 | `gpu-smooth-plus/L28/plus5_polish` | `plus5_polish.aig` |
| 34 | 478 | `seed10/hybrid/graft/graft/fast35` | `ex272_fast35.aig` |
| 35 | 475 | `gpu-smooth-plus/L25/plus10_polish` | `plus10_polish.aig` |
| 36 | 473 | `gpu-smooth-plus/L25/plus20_sweep` | `plus20_sweep.aig` |
| 37 | 472 | `small/d37_polish` | `d37_polish.aig` |
| 39 | 469 | `gpu-smooth-plus/L26/plus20_polish` | `plus20_polish.aig` |
| 40 | 466 | `small/plus0_polish` | `plus0_polish.aig` |

### ex273

score 103.00 · VBS depths 23 · covered 23 · front steps 29 · min depth 15 (10788 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10788 | `seed10/gpu/sqmix/sqmix/L15+abc/dmin_polish` | `dmin_polish.aig` |
| 16 | 8533 | `seed10/hybrid/cone-beam/cone-beam/w20-l16` | `ex273_beam20_l16.aig` |
| 17 | 6918 | `seed10/hybrid/cone-beam/cone-beam/w20-l17` | `ex273_beam20_l17.aig` |
| 18 | 4020 | `seed10/hybrid/cone-beam/cone-beam/w20-l18` | `ex273_beam20_l18.aig` |
| 19 | 797 | `seed10/hybrid/graft/graft/slack19` | `ex273_slack19.aig` |
| 20 | 766 | `seed10/hybrid/cone-beam/cone-beam/w20-l20` | `ex273_beam20_l20.aig` |
| 22 | 745 | `seed10/hybrid/cone-beam/cone-beam/w20-l22` | `ex273_beam20_l22.aig` |
| 23 | 727 | `gpu-smooth-vbs/L22/d23_polish` | `d23_polish.aig` |
| 24 | 714 | `gpu-smooth-vbs/L22/d24_polish` | `d24_polish.aig` |
| 25 | 702 | `gpu-smooth-vbs/L22/d25_sweep` | `d25_sweep.aig` |
| 26 | 699 | `gpu-smooth-vbs/L22/d26_sweep` | `d26_sweep.aig` |
| 27 | 697 | `gpu-smooth-plus/L27/plus0_polish` | `plus0_polish.aig` |
| 28 | 695 | `seed10/hybrid/graft/graft/fast29` | `ex273_fast29.aig` |
| 29 | 692 | `small/d29_polish` | `d29_polish.aig` |
| 30 | 690 | `gpu-smooth-plus/L25/plus5_polish` | `plus5_polish.aig` |
| 31 | 687 | `seed10/hybrid/graft/graft/fast32` | `ex273_fast32.aig` |
| 32 | 684 | `gpu-smooth-plus/L32/plus0_polish` | `plus0_polish.aig` |
| 34 | 682 | `gpu-smooth-plus/L32/plus2_polish` | `plus2_polish.aig` |
| 35 | 681 | `seed10/hybrid/graft/graft/fast36` | `ex273_fast36.aig` |
| 36 | 679 | `gpu-smooth-plus/L31/plus5_polish` | `plus5_polish.aig` |
| 37 | 678 | `small/d37_polish` | `d37_polish.aig` |
| 38 | 676 | `gpu-smooth-vbs/L22/d39_polish` | `d39_polish.aig` |
| 39 | 675 | `small/d39_polish` | `d39_polish.aig` |
| 40 | 672 | `seed10/hybrid/graft/graft/fast41` | `ex273_fast41.aig` |
| 41 | 670 | `seed10/hybrid/graft/graft/tight41` | `ex273_tight41.aig` |
| 42 | 668 | `gpu-smooth-plus/L31/plus20_polish` | `plus20_polish.aig` |
| 44 | 666 | `gpu-smooth-plus/L25/plus20_polish` | `plus20_polish.aig` |
| 47 | 660 | `seed10/hybrid/graft/graft/fast48` | `ex273_fast48.aig` |
| 48 | 658 | `small/plus0_polish` | `plus0_polish.aig` |

### ex274

score 106.59 · VBS depths 29 · covered 29 · front steps 27 · min depth 17 (32983 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 32983 | `seed10/gpu/sqmix/sqmix/L17+abc/dmin_polish` | `dmin_polish.aig` |
| 18 | 25859 | `seed10/hybrid/cone-beam/cone-beam/w20-l18` | `ex274_beam20_l18.aig` |
| 19 | 17517 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex274_beam20_l19.aig` |
| 20 | 1194 | `seed10/hybrid/graft/graft/slack20` | `ex274_slack20.aig` |
| 21 | 1071 | `seed10/hybrid/graft/graft/slack21` | `ex274_slack21.aig` |
| 22 | 1024 | `gpu-smooth-vbs/L22/dmin_sweep` | `dmin_sweep.aig` |
| 23 | 988 | `gpu-smooth-plus/L51/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 971 | `seed10/hybrid/graft/graft/tight24` | `ex274_tight24.aig` |
| 25 | 961 | `seed10/hybrid/graft/graft/tight25` | `ex274_tight25.aig` |
| 26 | 952 | `seed10/hybrid/graft/graft/tight26` | `ex274_tight26.aig` |
| 27 | 948 | `seed10/hybrid/graft/graft/tight27` | `ex274_tight27.aig` |
| 28 | 940 | `seed10/hybrid/graft/graft/tight28` | `ex274_tight28.aig` |
| 30 | 932 | `gpu-smooth-plus/L30/plus0_polish` | `plus0_polish.aig` |
| 32 | 930 | `gpu-smooth-plus/L30/plus2_sweep` | `plus2_sweep.aig` |
| 33 | 926 | `seed10/hybrid/graft/graft/slack33` | `ex274_slack33.aig` |
| 35 | 922 | `small/d35_sweep` | `d35_sweep.aig` |
| 37 | 915 | `seed10/hybrid/graft/graft/slack37` | `ex274_slack37.aig` |
| 40 | 911 | `seed10/hybrid/graft/graft/slack40` | `ex274_slack40.aig` |
| 42 | 910 | `seed10/hybrid/graft/graft/tight42` | `ex274_tight42.aig` |
| 43 | 907 | `seed10/hybrid/graft/graft/tight43` | `ex274_tight43.aig` |
| 44 | 903 | `seed10/hybrid/graft/graft/slack44` | `ex274_slack44.aig` |
| 51 | 900 | `seed10/hybrid/graft/graft/fast52` | `ex274_fast52.aig` |
| 52 | 898 | `seed10/hybrid/graft/graft/tight52` | `ex274_tight52.aig` |
| 53 | 896 | `seed10/hybrid/graft/graft/fast54` | `ex274_fast54.aig` |
| 54 | 894 | `seed10/hybrid/graft/graft/tight54` | `ex274_tight54.aig` |
| 55 | 891 | `seed10/hybrid/graft/graft/fast56` | `ex274_fast56.aig` |
| 56 | 882 | `small/plus0_polish` | `plus0_polish.aig` |

### ex275

score 94.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (35 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 35 | `seed9/gpu/wire/wire/d6n36l6i0/d7_sweep` | `d7_sweep.aig` |
| 7 | 34 | `fam/sweep4/ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7` | `ex275_ex275_radix4-f4-dadda-arr0_c1d9a3_T60-sweep4L7.aig` |

### ex276

score 81.11 · VBS depths 9 · covered 9 · front steps 7 · min depth 8 (94 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 94 | `seed10/hybrid/splice/splice/fast9` | `ex276_fast9.aig` |
| 9 | 76 | `seed9/gpu/wire/wire/d9n82l9i0/dmin_polish` | `dmin_polish.aig` |
| 10 | 75 | `seed9/gpu/wire/wire/d9n82l9i0/d10_polish` | `d10_polish.aig` |
| 11 | 74 | `fam/sweep4/plus2_sweep_0c93c6_T60-sweep4L11` | `ex276_plus2_sweep_0c93c6_T60-sweep4L11.aig` |
| 12 | 72 | `seed9/hybrid/wire/wire/d13n72l13i0` | `ex276_5_13_0.aig` |
| 15 | 71 | `seed9/hybrid/wire/wire/d13n72l15i0` | `ex276_5_15_0.aig` |
| 23 | 68 | `seed10/abc/GrayTri/GrayTri/f3l0+abcfraig` | `ex276_gray30z.aig` |

### ex277

score 74.68 · VBS depths 19 · covered 19 · front steps 17 · min depth 10 (234 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 234 | `seed7/hybrid/wide/remap/L10` | `ex277_l10.aig` |
| 11 | 206 | `seed10/hybrid/splice/splice/tight11` | `ex277_tight11.aig` |
| 12 | 193 | `seed10/hybrid/splice/splice/fast13` | `ex277_fast13.aig` |
| 13 | 190 | `seed10/hybrid/splice/splice/tight13` | `ex277_tight13.aig` |
| 14 | 189 | `gpu-smooth-vbs/L12/d23_sweep` | `d23_sweep.aig` |
| 15 | 188 | `gpu-smooth-plus/L15/plus0_polish` | `plus0_polish.aig` |
| 16 | 174 | `gpu-smooth-plus/L20/dmin_polish` | `dmin_polish.aig` |
| 17 | 165 | `seed9/gpu/wire/wire/d19n144l19i0/dmin_polish` | `dmin_polish.aig` |
| 18 | 145 | `seed10/hybrid/splice/splice/tight18` | `ex277_tight18.aig` |
| 19 | 132 | `seed10/hybrid/splice/splice/slack19` | `ex277_slack19.aig` |
| 21 | 131 | `seed9/hybrid/wire/wire/d21n136l21i0` | `ex277_11_21_0.aig` |
| 23 | 130 | `seed9/hybrid/wire/wire/d21n136l23i0` | `ex277_11_23_0.aig` |
| 25 | 126 | `seed9/hybrid/wire/wire/d25n127l25i0` | `ex277_14_25_0.aig` |
| 26 | 123 | `seed10/hybrid/splice/splice/fast27` | `ex277_fast27.aig` |
| 27 | 119 | `seed10/hybrid/splice/splice/tight27` | `ex277_tight27.aig` |
| 29 | 118 | `fam/sweep3/g0/d29_polish` | `ex277_g0-d29_polish_L29_118.aig` |
| 35 | 110 | `seed10/abc/GrayTri/GrayTri/f3l0+abcfraig` | `ex277_gray30z.aig` |

### ex278

score 79.74 · VBS depths 27 · covered 27 · front steps 22 · min depth 11 (645 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 645 | `gpu-smooth-vbs/L11/dmin_polish` | `dmin_polish.aig` |
| 12 | 450 | `seed10/hybrid/splice/splice/tight12` | `ex278_tight12.aig` |
| 13 | 433 | `gpu-smooth-vbs/L13/d13_polish` | `d13_polish.aig` |
| 14 | 431 | `seed10/hybrid/splice/splice/fast15` | `ex278_fast15.aig` |
| 17 | 377 | `seed10/hybrid/splice/splice/slack17` | `ex278_slack17.aig` |
| 18 | 322 | `gpu-smooth-plus/L18/plus0_polish` | `plus0_polish.aig` |
| 19 | 307 | `gpu-smooth-plus/L22/dmin_polish` | `dmin_polish.aig` |
| 20 | 298 | `seed10/hybrid/splice/splice/tight20` | `ex278_tight20.aig` |
| 21 | 270 | `seed10/hybrid/splice/splice/fast22` | `ex278_fast22.aig` |
| 22 | 263 | `seed10/hybrid/splice/splice/slack23` | `ex278_slack23.aig` |
| 27 | 258 | `seed10/hybrid/splice/splice/fast28` | `ex278_fast28.aig` |
| 28 | 257 | `seed10/hybrid/splice/splice/tight28` | `ex278_tight28.aig` |
| 30 | 243 | `seed10/hybrid/splice/splice/tight30` | `ex278_tight30.aig` |
| 32 | 215 | `seed10/hybrid/splice/splice/tight32` | `ex278_tight32.aig` |
| 35 | 188 | `seed10/hybrid/splice/splice/tight35` | `ex278_tight35.aig` |
| 36 | 184 | `seed10/hybrid/splice/splice/fast37` | `ex278_fast37.aig` |
| 37 | 180 | `fam/gpu4/s2/d37_polish` | `d37_polish.aig` |
| 38 | 177 | `seed10/hybrid/splice/splice/tight38` | `ex278_tight38.aig` |
| 39 | 175 | `fam/gpu4/s0/d39_polish` | `d39_polish.aig` |
| 41 | 173 | `fam/gpu4/s0/d41_polish` | `d41_polish.aig` |
| 43 | 171 | `fam/gpu4/s0/d43_sweep` | `d43_sweep.aig` |
| 47 | 169 | `seed10/abc/GrayTri/GrayTri/f3l0+abclut` | `ex278_gray30b.aig` |

### ex279

score 83.15 · VBS depths 39 · covered 39 · front steps 37 · min depth 13 (929 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 929 | `seed10/hybrid/splice/splice/tight13` | `ex279_tight13.aig` |
| 14 | 895 | `gpu-smooth-vbs/L15/dmin_polish` | `dmin_polish.aig` |
| 15 | 886 | `fam/sweep4/dmin_polish_6bd585_T60_b41b24_T30-sweep4L16` | `ex279_dmin_polish_6bd585_T60_b41b24_T30-sweep4L16.aig` |
| 16 | 872 | `seed10/hybrid/splice/splice/tight16` | `ex279_tight16.aig` |
| 20 | 521 | `seed10/hybrid/splice/splice/slack20` | `ex279_slack20.aig` |
| 21 | 491 | `seed10/hybrid/splice/splice/slack21` | `ex279_slack21.aig` |
| 24 | 460 | `seed10/hybrid/splice/splice/fast25` | `ex279_fast25.aig` |
| 25 | 447 | `seed10/hybrid/splice/splice/tight26` | `ex279_tight26.aig` |
| 26 | 444 | `seed10/hybrid/splice/splice/fast28` | `ex279_fast28.aig` |
| 27 | 438 | `seed10/hybrid/splice/splice/slack28` | `ex279_slack28.aig` |
| 28 | 425 | `seed10/hybrid/splice/splice/fast29` | `ex279_fast29.aig` |
| 29 | 398 | `seed10/hybrid/splice/splice/fast30` | `ex279_fast30.aig` |
| 30 | 391 | `seed10/hybrid/splice/splice/tight30` | `ex279_tight30.aig` |
| 31 | 377 | `seed10/hybrid/splice/splice/fast32` | `ex279_fast32.aig` |
| 32 | 373 | `seed10/hybrid/splice/splice/tight32` | `ex279_tight32.aig` |
| 35 | 345 | `seed10/hybrid/splice/splice/fast36` | `ex279_fast36.aig` |
| 36 | 343 | `seed10/hybrid/splice/splice/slack36` | `ex279_slack36.aig` |
| 38 | 336 | `seed10/hybrid/splice/splice/fast40` | `ex279_fast40.aig` |
| 40 | 332 | `seed10/hybrid/splice/splice/tight40` | `ex279_tight40.aig` |
| 41 | 317 | `seed10/hybrid/splice/splice/fast42` | `ex279_fast42.aig` |
| 42 | 306 | `seed10/hybrid/splice/splice/tight42` | `ex279_tight42.aig` |
| 43 | 303 | `seed10/hybrid/splice/splice/tight43` | `ex279_tight43.aig` |
| 44 | 292 | `seed10/hybrid/splice/splice/fast45` | `ex279_fast45.aig` |
| 46 | 282 | `fam/gpu4/s1/d46_sweep` | `d46_sweep.aig` |
| 47 | 275 | `seed10/hybrid/splice/splice/fast48` | `ex279_fast48.aig` |
| 48 | 269 | `seed10/hybrid/splice/splice/slack48` | `ex279_slack48.aig` |
| 49 | 266 | `seed10/hybrid/splice/splice/fast50` | `ex279_fast50.aig` |
| 50 | 261 | `seed10/hybrid/splice/splice/slack50` | `ex279_slack50.aig` |
| 51 | 260 | `seed10/hybrid/splice/splice/fast52` | `ex279_fast52.aig` |
| 52 | 255 | `seed10/hybrid/splice/splice/slack52` | `ex279_slack52.aig` |
| 53 | 253 | `seed10/hybrid/splice/splice/slack53` | `ex279_slack53.aig` |
| 54 | 248 | `seed10/hybrid/splice/splice/slack54` | `ex279_slack54.aig` |
| 55 | 245 | `seed10/hybrid/splice/splice/slack55` | `ex279_slack55.aig` |
| 56 | 244 | `seed10/hybrid/splice/splice/slack56` | `ex279_slack56.aig` |
| 57 | 242 | `fam/gpu4/s2/d57_polish` | `d57_polish.aig` |
| 59 | 240 | `fam/gpu4/s1/d59_polish` | `d59_polish.aig` |
| 64 | 238 | `seed10/hybrid/splice/splice/tight65` | `ex279_tight65.aig` |

### ex280

score 87.80 · VBS depths 10 · covered 10 · front steps 12 · min depth 12 (227 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 227 | `seed9/gpu/recover/recover/L12/dmin_polish` | `dmin_polish.aig` |
| 13 | 183 | `seed10/hybrid/splice/splice/fast14` | `ex280_fast14.aig` |
| 14 | 160 | `seed10/hybrid/splice/splice/slack14` | `ex280_slack14.aig` |
| 16 | 144 | `seed10/hybrid/splice/splice/tight16` | `ex280_tight16.aig` |
| 17 | 142 | `seed10/hybrid/splice/splice/tight17` | `ex280_tight17.aig` |
| 18 | 140 | `seed10/hybrid/splice/splice/tight18` | `ex280_tight18.aig` |
| 19 | 132 | `seed10/hybrid/splice/splice/slack19` | `ex280_slack19.aig` |
| 20 | 131 | `seed10/hybrid/splice/splice/tight20` | `ex280_tight20.aig` |
| 21 | 128 | `fam/sweep3/g0/d21_polish` | `ex280_g0-d21_polish_L21_128.aig` |
| 22 | 116 | `seed10/hybrid/splice/splice/fast24` | `ex280_fast24.aig` |
| 24 | 112 | `structured/pp_sklansky_bk_aoi+abcds` | `ex280_pp_sklansky_bk_aoi+abcds.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 74.08 · VBS depths 12 · covered 10 · front steps 11 · min depth 14 (201 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 201 | `seed10/hybrid/splice/splice/tight14` | `ex281_tight14.aig` |
| 16 | 170 | `seed10/hybrid/splice/splice/fast17` | `ex281_fast17.aig` |
| 17 | 164 | `seed10/hybrid/splice/splice/fast18` | `ex281_fast18.aig` |
| 18 | 162 | `seed10/hybrid/splice/splice/slack18` | `ex281_slack18.aig` |
| 19 | 158 | `seed10/hybrid/splice/splice/fast20` | `ex281_fast20.aig` |
| 20 | 152 | `seed10/hybrid/splice/splice/tight20` | `ex281_tight20.aig` |
| 22 | 140 | `gpu-smooth-plus/L26/dmin_sweep` | `dmin_sweep.aig` |
| 23 | 135 | `seed10/hybrid/splice/splice/fast24` | `ex281_fast24.aig` |
| 24 | 126 | `seed10/hybrid/splice/splice/fast26` | `ex281_fast26.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 76.42 · VBS depths 12 · covered 10 · front steps 12 · min depth 14 (221 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 221 | `seed10/hybrid/splice/splice/tight14` | `ex282_tight14.aig` |
| 15 | 208 | `seed10/hybrid/splice/splice/fast16` | `ex282_fast16.aig` |
| 16 | 191 | `seed10/hybrid/splice/splice/tight16` | `ex282_tight16.aig` |
| 17 | 187 | `seed10/hybrid/splice/splice/tight17` | `ex282_tight17.aig` |
| 18 | 179 | `seed10/hybrid/splice/splice/slack18` | `ex282_slack18.aig` |
| 20 | 175 | `seed10/hybrid/splice/splice/tight20` | `ex282_tight20.aig` |
| 21 | 164 | `seed10/hybrid/splice/splice/slack21` | `ex282_slack21.aig` |
| 22 | 150 | `seed10/hybrid/splice/splice/tight22` | `ex282_tight22.aig` |
| 24 | 138 | `seed10/hybrid/splice/splice/slack24` | `ex282_slack24.aig` |
| 26 | 132 | `seed10/hybrid/splice/splice/slack26` | `ex282_slack26.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 76.45 · VBS depths 11 · covered 10 · front steps 15 · min depth 14 (330 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 330 | `seed10/hybrid/splice/splice/tight14` | `ex283_tight14.aig` |
| 15 | 303 | `seed10/hybrid/splice/splice/slack15` | `ex283_slack15.aig` |
| 16 | 226 | `seed10/hybrid/splice/splice/tight16` | `ex283_tight16.aig` |
| 17 | 220 | `seed10/hybrid/splice/splice/fast18` | `ex283_fast18.aig` |
| 18 | 208 | `seed10/hybrid/splice/splice/tight18` | `ex283_tight18.aig` |
| 19 | 201 | `seed10/hybrid/splice/splice/slack19` | `ex283_slack19.aig` |
| 20 | 184 | `seed10/hybrid/splice/splice/tight20` | `ex283_tight20.aig` |
| 22 | 177 | `seed10/hybrid/splice/splice/tight22` | `ex283_tight22.aig` |
| 24 | 168 | `seed10/hybrid/splice/splice/tight24` | `ex283_tight24.aig` |
| 25 | 165 | `seed10/hybrid/splice/splice/tight25` | `ex283_tight25.aig` |
| 26 | 160 | `seed10/hybrid/splice/splice/tight26` | `ex283_tight26.aig` |
| 27 | 154 | `seed10/hybrid/splice/splice/tight27` | `ex283_tight27.aig` |
| 28 | 150 | `seed10/hybrid/splice/splice/tight28` | `ex283_tight28.aig` |
| 30 | 142 | `seed10/hybrid/splice/splice/tight30` | `ex283_tight30.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 77.88 · VBS depths 17 · covered 15 · front steps 13 · min depth 15 (430 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 430 | `seed10/hybrid/splice/splice/tight15` | `ex284_tight15.aig` |
| 16 | 250 | `seed10/hybrid/splice/splice/slack16` | `ex284_slack16.aig` |
| 17 | 242 | `seed5/gpu1/pr17/dmin_sweep` | `dmin_sweep.aig` |
| 18 | 219 | `seed10/hybrid/splice/splice/tight18` | `ex284_tight18.aig` |
| 20 | 196 | `seed10/hybrid/splice/splice/fast21` | `ex284_fast21.aig` |
| 22 | 193 | `fam/sweep3/s2/dmin_polish` | `ex284_s2-dmin_polish_L22_193.aig` |
| 24 | 183 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 175 | `fam/gpu3/gpu3/L1/d25_polish` | `d25_polish.aig` |
| 26 | 173 | `fam/gpu3/gpu3/L1/d26_polish` | `d26_polish.aig` |
| 28 | 170 | `best/d28_sweep` | `d28_sweep.aig` |
| 30 | 153 | `seed10/hybrid/splice/splice/fast32` | `ex284_fast32.aig` |
| 32 | 149 | `gpu-smooth-plus/L33/plus0_sweep` | `plus0_sweep.aig` |
| 34 | 146 | `structured/pp_ripple_ripple_aoi+abca` | `ex284_pp_ripple_ripple_aoi+abca.aig` |

### ex285

score 88.25 · VBS depths 4 · covered 4 · front steps 5 · min depth 10 (205 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 205 | `seed9/gpu/recover/recover/L10/dmin_polish` | `dmin_polish.aig` |
| 11 | 189 | `seed10/hybrid/remap/remap/L11` | `ex285_l11.aig` |
| 12 | 183 | `seed8/gpu/rescue/rescue/L10/d12_polish` | `d12_polish.aig` |
| 15 | 171 | `seed9/seed/fused/fused/00` | `ex285_fused_00.aig` |
| 17 | 167 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex286

score 88.29 · VBS depths 7 · covered 7 · front steps 4 · min depth 11 (271 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 271 | `structured/bf_push2+abcg` | `ex286_bf_push2+abcg.aig` |
| 12 | 224 | `best/d12_polish` | `d12_polish.aig` |
| 13 | 208 | `seed10/hybrid/splice/splice/fast14` | `ex286_fast14.aig` |
| 14 | 188 | `structured/bf_aoi+abca` | `ex286_bf_aoi+abca.aig` |

### ex287

score 90.00 · VBS depths 4 · covered 4 · front steps 6 · min depth 11 (263 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 263 | `seed10/hybrid/splice/splice/tight11` | `ex287_tight11.aig` |
| 12 | 234 | `seed10/hybrid/splice/splice/tight12` | `ex287_tight12.aig` |
| 13 | 227 | `gpu-smooth-vbs/L13/dmin_polish` | `dmin_polish.aig` |
| 14 | 213 | `gpu-smooth-plus/L17/dmin_polish` | `dmin_polish.aig` |
| 15 | 198 | `seed7/hybrid/wide/remap/L15` | `ex287_l15.aig` |
| 16 | 197 | `structured/bf_maj+abcds` | `ex287_bf_maj+abcds.aig` |

### ex288

score 94.00 · VBS depths 6 · covered 6 · front steps 4 · min depth 11 (330 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 330 | `seed10/hybrid/remap/remap/L11` | `ex288_l11.aig` |
| 12 | 271 | `seed10/hybrid/splice/splice/fast13` | `ex288_fast13.aig` |
| 13 | 260 | `seed10/hybrid/splice/splice/fast14` | `ex288_fast14.aig` |
| 14 | 239 | `structured/bf_aoi+abca` | `ex288_bf_aoi+abca.aig` |

### ex289

score 87.25 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (366 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 366 | `seed9/gpu/fused/fused/02+abcd/dmin_polish` | `dmin_polish.aig` |
| 12 | 301 | `seed10/hybrid/splice/splice/fast13` | `ex289_fast13.aig` |
| 13 | 288 | `seed10/hybrid/splice/splice/fast14` | `ex289_fast14.aig` |
| 14 | 267 | `fam/sweep4/ex289_bf_merged_spec1abcds_98d19c_T60-sweep4L14` | `ex289_ex289_bf_merged_spec1abcds_98d19c_T60-sweep4L14.aig` |

### ex290

score 559.75 · VBS depths 4 · covered 4 · front steps 3 · min depth 12 (580 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 580 | `seed9/abc/split/split/1023-1032-0132m5+abc5222` | `cap2-2.aig` |
| 13 | 499 | `fam/gpu4/s0/dmin_sweep` | `dmin_sweep.aig` |
| 14 | 497 | `fam/gpu4/s0/d16_sweep` | `d16_sweep.aig` |

### ex291

score 813.50 · VBS depths 8 · covered 8 · front steps 5 · min depth 12 (733 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 733 | `seed10/abc/deep/deep/d12s1+abca` | `ex291d12s1.aig` |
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

score 1053.50 · VBS depths 2 · covered 2 · front steps 3 · min depth 12 (878 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 878 | `seed10/abc/deep/deep/d12s1+abca` | `ex293d12s1.aig` |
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

score 110.45 · VBS depths 49 · covered 49 · front steps 28 · min depth 13 (8910 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 8910 | `seed10/hybrid/graft/graft/tight13` | `ex295_tight13.aig` |
| 15 | 8595 | `seed10/hybrid/graft/graft/slack15` | `ex295_slack15.aig` |
| 16 | 8243 | `seed10/hybrid/graft/graft/slack16` | `ex295_slack16.aig` |
| 17 | 8214 | `seed10/hybrid/graft/graft/fast18` | `ex295_fast18.aig` |
| 18 | 8197 | `seed10/hybrid/graft/graft/tight21` | `ex295_tight21.aig` |
| 19 | 8191 | `seed10/hybrid/graft/graft/tight22` | `ex295_tight22.aig` |
| 23 | 2580 | `seed10/gpu/orbit/orbit/p0m3s1/dmin_sweep` | `dmin_sweep.aig` |
| 24 | 2574 | `seed10/gpu/orbit/orbit/p0m3s1/d59_sweep` | `d59_sweep.aig` |
| 25 | 2196 | `seed10/gpu/cluster/cluster/foldm3t0/dmin_sweep` | `dmin_sweep.aig` |
| 26 | 2140 | `seed10/gpu/cluster/cluster/foldm3t0/dmin_polish` | `dmin_polish.aig` |
| 31 | 2118 | `seed10/gpu/cluster/cluster/foldm3t0/d31_polish` | `d31_polish.aig` |
| 49 | 1774 | `seed10/abc/Ringcarry/Ringcarry/carry+abcd` | `ex295_carry+abcd.aig` |
| 50 | 1723 | `seed10/abc/Ringroll/Ringroll/roll+abcb` | `ex295_roll+abcb.aig` |
| 51 | 1609 | `seed10/hybrid/splice/splice/tight51` | `ex295_tight51.aig` |
| 52 | 1572 | `seed10/hybrid/splice/splice/tight52` | `ex295_tight52.aig` |
| 53 | 1566 | `seed10/hybrid/splice/splice/tight53` | `ex295_tight53.aig` |
| 56 | 1502 | `seed10/hybrid/splice/splice/fast57` | `ex295_fast57.aig` |
| 57 | 1475 | `seed10/abc/Ringsplit/Ringsplit/split+abcd` | `ex295_split+abcd.aig` |
| 59 | 1437 | `seed10/hybrid/splice/splice/fast60` | `ex295_fast60.aig` |
| 60 | 1388 | `seed10/hybrid/splice/splice/tight60` | `ex295_tight60.aig` |
| 61 | 1321 | `seed10/hybrid/splice/splice/fast62` | `ex295_fast62.aig` |
| 62 | 1279 | `seed10/hybrid/splice/splice/slack62` | `ex295_slack62.aig` |
| 63 | 1254 | `seed10/hybrid/splice/splice/slack63` | `ex295_slack63.aig` |
| 69 | 1250 | `seed10/hybrid/splice/splice/fast70` | `ex295_fast70.aig` |
| 70 | 1241 | `seed10/hybrid/splice/splice/slack70` | `ex295_slack70.aig` |
| 71 | 1219 | `seed10/hybrid/splice/splice/fast72` | `ex295_fast72.aig` |
| 72 | 1176 | `seed7/gpu/ca-smdom/smdom/K1+abc2/dmin_polish` | `dmin_polish.aig` |
| 73 | 1158 | `seed7/gpu/ca-smdom/smdom/K1+abc2/d102_sweep` | `d102_sweep.aig` |

### ex296

score 69.86 · VBS depths 7 · covered 7 · front steps 16 · min depth 14 (11511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11511 | `seed9/hybrid/cone-beam/cone-beam/w20-l14` | `ex296_beam20_l14.aig` |
| 15 | 9164 | `seed7/gpu/wide/remap/L15/dmin_polish` | `dmin_polish.aig` |
| 16 | 9084 | `seed7/gpu/wide/remap/L15/d16_polish` | `d16_polish.aig` |
| 18 | 9071 | `fam/gpu3/gpu3/L3/d21_sweep` | `d21_sweep.aig` |
| 20 | 9051 | `seed7/gpu/wide/remap/L15/d27_polish` | `d27_polish.aig` |
| 21 | 9047 | `fam/gpu3/gpu3/L3/d27_polish` | `d27_polish.aig` |
| 48 | 1564 | `seed10/abc/Ringmux/Ringmux/mux+abcx` | `ex296_mux+abcx.aig` |
| 49 | 1294 | `seed10/hybrid/splice/splice/tight49` | `ex296_tight49.aig` |
| 50 | 1202 | `seed10/hybrid/splice/splice/tight50` | `ex296_tight50.aig` |
| 64 | 1155 | `seed10/hybrid/splice/splice/tight64` | `ex296_tight64.aig` |
| 65 | 1143 | `seed10/hybrid/splice/splice/slack65` | `ex296_slack65.aig` |
| 66 | 1105 | `seed10/hybrid/splice/splice/tight66` | `ex296_tight66.aig` |
| 68 | 1090 | `seed10/hybrid/splice/splice/fast69` | `ex296_fast69.aig` |
| 69 | 1075 | `seed10/hybrid/splice/splice/slack69` | `ex296_slack69.aig` |
| 71 | 1067 | `seed10/hybrid/splice/splice/fast80` | `ex296_fast80.aig` |
| 72 | 1054 | `seed10/hybrid/splice/splice/tight80` | `ex296_tight80.aig` |

### ex297

score 172.85 · VBS depths 34 · covered 33 · front steps 22 · min depth 16 (33340 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 33340 | `seed9/seed/lut4/lut4/banks` | `ex297.aig` |
| 19 | 32767 | `gpu-smooth-vbs/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 32437 | `gpu-smooth-vbs/L22/dmin_polish` | `dmin_polish.aig` |
| 22 | 32414 | `gpu-smooth-vbs/L22/d22_polish` | `d22_polish.aig` |
| 25 | 32381 | `seed7/hybrid/choices/choices/L36` | `ex297_36.aig` |
| 26 | 6560 | `seed10/gpu/orbit/orbit/p0m3s1/dmin_polish` | `dmin_polish.aig` |
| 28 | 5746 | `seed10/gpu/periodic/periodic/bestm3t1/dmin_polish` | `dmin_polish.aig` |
| 29 | 5379 | `seed10/gpu/cluster/cluster/foldm3t0/dmin_polish` | `dmin_polish.aig` |
| 30 | 5351 | `seed10/gpu/periodic/periodic/bestm3t0/dmin_polish` | `dmin_polish.aig` |
| 36 | 5334 | `seed10/gpu/periodic/periodic/bestm3t0/d36_polish` | `d36_polish.aig` |
| 41 | 5323 | `seed10/gpu/periodic/periodic/bestm3t0/d67_polish` | `d67_polish.aig` |
| 57 | 2373 | `seed10/abc/Ringcarry/Ringcarry/carry+abcd` | `ex297_carry+abcd.aig` |
| 66 | 1981 | `seed10/abc/Ringsplit/Ringsplit/split+abcd` | `ex297_split+abcd.aig` |
| 78 | 1921 | `seed10/hybrid/graft/graft/tight78` | `ex297_tight78.aig` |
| 80 | 1853 | `seed10/hybrid/graft/graft/tight80` | `ex297_tight80.aig` |
| 81 | 1834 | `seed10/hybrid/graft/graft/slack81` | `ex297_slack81.aig` |
| 83 | 1774 | `seed10/hybrid/graft/graft/slack83` | `ex297_slack83.aig` |
| 84 | 1747 | `seed10/hybrid/graft/graft/tight85` | `ex297_tight85.aig` |
| 85 | 1712 | `seed10/hybrid/graft/graft/tight86` | `ex297_tight86.aig` |
| 87 | 1621 | `seed10/hybrid/graft/graft/slack93` | `ex297_slack93.aig` |
| 89 | 1596 | `seed10/hybrid/graft/graft/fast98` | `ex297_fast98.aig` |
| 90 | 1575 | `seed10/hybrid/graft/graft/tight98` | `ex297_tight98.aig` |

### ex298

score 67.62 · VBS depths 16 · covered 16 · front steps 10 · min depth 16 (39779 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 39779 | `seed10/hybrid/remap/remap/L16` | `ex298_l16.aig` |
| 17 | 35620 | `seed9/seed/lut4/lut4/banks` | `ex298.aig` |
| 56 | 2164 | `seed10/abc/Ringmux/Ringmux/mux+abcx` | `ex298_mux+abcx.aig` |
| 57 | 1791 | `seed10/hybrid/splice/splice/tight57` | `ex298_tight57.aig` |
| 60 | 1759 | `seed10/hybrid/splice/splice/fast61` | `ex298_fast61.aig` |
| 61 | 1696 | `seed10/hybrid/splice/splice/slack61` | `ex298_slack61.aig` |
| 62 | 1616 | `seed10/hybrid/splice/splice/slack62` | `ex298_slack62.aig` |
| 75 | 1514 | `seed10/hybrid/splice/splice/tight78` | `ex298_tight78.aig` |
| 83 | 1485 | `seed10/hybrid/splice/splice/fast84` | `ex298_fast84.aig` |
| 84 | 1460 | `seed10/hybrid/splice/splice/tight84` | `ex298_tight84.aig` |

### ex299

score 367.72 · VBS depths 46 · covered 45 · front steps 18 · min depth 18 (161354 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 18 | 161354 | `gpu-smooth-vbs/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 161346 | `gpu-smooth-vbs/L18/d19_polish` | `d19_polish.aig` |
| 21 | 117364 | `gpu-smooth-vbs/L21/dmin_polish` | `dmin_polish.aig` |
| 22 | 112954 | `d23a114431/dmin_polish` | `dmin_polish.aig` |
| 23 | 112162 | `gpu-smooth-vbs/L24/dmin_polish` | `dmin_polish.aig` |
| 28 | 112100 | `gpu-smooth-vbs/L24/d45_polish` | `d45_polish.aig` |
| 29 | 112096 | `gpu-smooth-vbs/L24/d110_polish` | `d110_polish.aig` |
| 30 | 19542 | `seed10/gpu/orbit/orbit/p0m3s1/dmin_polish` | `dmin_polish.aig` |
| 32 | 16049 | `seed10/gpu/cluster/cluster/foldm3t0/dmin_polish` | `dmin_polish.aig` |
| 65 | 3069 | `seed10/abc/Ringcarry/Ringcarry/carry+abcd` | `ex299_carry+abcd.aig` |
| 75 | 2584 | `seed10/abc/Ringsplit/Ringsplit/split+abcd` | `ex299_split+abcd.aig` |
| 88 | 2504 | `seed10/hybrid/graft/graft/tight88` | `ex299_tight88.aig` |
| 91 | 2462 | `seed10/hybrid/graft/graft/slack91` | `ex299_slack91.aig` |
| 92 | 2421 | `seed10/hybrid/graft/graft/slack92` | `ex299_slack92.aig` |
| 94 | 2306 | `seed10/hybrid/graft/graft/fast95` | `ex299_fast95.aig` |
| 95 | 2133 | `seed10/hybrid/graft/graft/fast96` | `ex299_fast96.aig` |
| 96 | 2080 | `seed7/gpu/ca-smdom/smdom/K1+abc2/dmin_polish` | `dmin_polish.aig` |
| 97 | 2056 | `seed7/gpu/ca-smdom/smdom/K1+abc2/d103_sweep` | `d103_sweep.aig` |
