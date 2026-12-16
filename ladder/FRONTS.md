# Verified fronts：每個深度上的最小 AND 與它的來源

本表由實驗目錄的 `scripts/front_report.py` 匯出。每個點都已對原始真值表通過 ABC `&cec`。
執行 `python3 scripts/score_ladder.py` 可用固定的 2,186 個 VBS 深度重算本次分數。

- 前緣 = 每個深度取最小 AND，再只留嚴格遞減的階梯；更深的點若要更多 AND 就不算前緣。
- `score` = 官方 scorer 對凍結 VBS 的未截頂平均。
- `covered` = 至少有一個點 ≤ L 的 VBS 深度數；`VBS depths` 是該題 VBS 的深度數。
- `src` 告訴你這個點是誰做的：`fam/<family>-<variant>:<knob>` 是家族生成器與旋鈕，
  第十四輪的來源以 `seed14/` 開頭，詳見 [第十四輪研究](seed14/README.md)。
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
| `seed14` | 1822 |
| `seed13` | 90 |
| `seed12` | 66 |
| `seed11` | 34 |
| `seed10` | 31 |
| `gpu-smooth-plus` | 23 |
| `seed7` | 19 |
| `seed9` | 18 |
| `seed8` | 8 |
| `gpu-smooth-vbs` | 7 |
| `structured` | 5 |
| `gpu3` | 3 |
| `gpu4` | 2 |
| `small` | 2 |
| `d23a114431` | 1 |
| `gpu2` | 1 |
| `sweep4` | 1 |

## 逐題前緣

### ex200

score 96.96 · VBS depths 54 · covered 54 · front steps 28 · min depth 13 (3676 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3676 | `seed14/hybrid/divisors/divisors/area13` | `ex200_area13.aig` |
| 14 | 3641 | `seed14/hybrid/closing/closing/area14` | `ex200_area14.aig` |
| 25 | 2276 | `seed14/hybrid/local/local/area25` | `ex200_area25.aig` |
| 26 | 1929 | `seed14/hybrid/middle/middle/d26p0` | `ex200_d26p0.aig` |
| 27 | 1741 | `seed14/hybrid/middle/middle/d27p0` | `ex200_d27p0.aig` |
| 28 | 1554 | `seed14/hybrid/closing/closing/area28` | `ex200_area28.aig` |
| 29 | 1527 | `seed14/hybrid/target/target/d29i0` | `ex200d29i0.aig` |
| 30 | 1492 | `seed14/hybrid/target/target/d30i0` | `ex200d30i0.aig` |
| 31 | 1431 | `seed14/hybrid/closing/closing/area31` | `ex200_area31.aig` |
| 32 | 1427 | `seed14/hybrid/target/target/d32i0` | `ex200d32i0.aig` |
| 34 | 1367 | `seed14/hybrid/expand/expand/d34p1` | `ex200_d34p1.aig` |
| 35 | 1274 | `seed14/hybrid/expand/expand/d35p0` | `ex200_d35p0.aig` |
| 36 | 1255 | `seed14/hybrid/expand/expand/d35p1` | `ex200_d35p1.aig` |
| 37 | 1189 | `seed14/hybrid/closing/closing/area37` | `ex200_area37.aig` |
| 38 | 1176 | `seed14/hybrid/expand/expand/d37p1` | `ex200_d37p1.aig` |
| 42 | 1167 | `seed14/hybrid/closing/closing/area42` | `ex200_area42.aig` |
| 43 | 1157 | `seed14/hybrid/expand/expand/d42p1` | `ex200_d42p1.aig` |
| 44 | 1150 | `seed14/hybrid/expand/expand/d44p0` | `ex200_d44p0.aig` |
| 45 | 1144 | `seed14/hybrid/expand/expand/d45p0` | `ex200_d45p0.aig` |
| 46 | 1133 | `seed14/hybrid/expand/expand/d45p1` | `ex200_d45p1.aig` |
| 48 | 1131 | `seed14/hybrid/expand/expand/d48p0` | `ex200_d48p0.aig` |
| 49 | 1125 | `seed14/hybrid/expand/expand/d48p1` | `ex200_d48p1.aig` |
| 50 | 1123 | `seed14/hybrid/closing/closing/area50` | `ex200_area50.aig` |
| 51 | 1114 | `seed14/hybrid/closing/closing/area51` | `ex200_area51.aig` |
| 56 | 1103 | `seed14/hybrid/closing/closing/area56` | `ex200_area56.aig` |
| 57 | 1099 | `seed14/hybrid/expand/expand/d56p1` | `ex200_d56p1.aig` |
| 72 | 1096 | `seed14/hybrid/middle/middle/d73p0` | `ex200_d73p0.aig` |
| 73 | 1083 | `seed14/hybrid/closing/closing/area74` | `ex200_area74.aig` |

### ex201

score 90.81 · VBS depths 32 · covered 32 · front steps 31 · min depth 12 (1660 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1660 | `seed14/hybrid/target/target/d12i0` | `ex201d12i0.aig` |
| 13 | 1619 | `seed14/hybrid/closing/closing/area13` | `ex201_area13.aig` |
| 14 | 1599 | `seed14/hybrid/closing/closing/area14` | `ex201_area14.aig` |
| 16 | 1591 | `seed14/hybrid/closing/closing/area16` | `ex201_area16.aig` |
| 17 | 1590 | `seed14/hybrid/middle/middle/d14p0` | `ex201_d14p0.aig` |
| 18 | 1172 | `seed14/hybrid/closing/closing/area18` | `ex201_area18.aig` |
| 19 | 1049 | `seed14/hybrid/expand/expand/d19p1` | `ex201_d19p1.aig` |
| 20 | 878 | `seed14/hybrid/expand/expand/d20p2` | `ex201_d20p2.aig` |
| 21 | 727 | `seed14/hybrid/retry/retry/d21p0` | `ex201_d21p0.aig` |
| 22 | 713 | `seed14/hybrid/retry/retry/d22p0` | `ex201_d22p0.aig` |
| 23 | 688 | `seed14/hybrid/retry/retry/d23p0` | `ex201_d23p0.aig` |
| 24 | 675 | `seed14/hybrid/retry/retry/d24p0` | `ex201_d24p0.aig` |
| 25 | 668 | `seed14/hybrid/retry/retry/d25p0` | `ex201_d25p0.aig` |
| 26 | 657 | `seed14/hybrid/retry/retry/d24p2` | `ex201_d24p2.aig` |
| 27 | 648 | `seed14/hybrid/retry/retry/d26p1` | `ex201_d26p1.aig` |
| 28 | 644 | `seed14/hybrid/retry/retry/d26p2` | `ex201_d26p2.aig` |
| 29 | 642 | `seed14/hybrid/retry/retry/d29p0` | `ex201_d29p0.aig` |
| 30 | 633 | `seed14/hybrid/retry/retry/d30p0` | `ex201_d30p0.aig` |
| 31 | 628 | `seed14/hybrid/retry/retry/d30p1` | `ex201_d30p1.aig` |
| 32 | 622 | `seed14/hybrid/retry/retry/d32p0` | `ex201_d32p0.aig` |
| 34 | 618 | `seed14/hybrid/retry/retry/d32p2` | `ex201_d32p2.aig` |
| 35 | 614 | `seed14/hybrid/retry/retry/d35p0` | `ex201_d35p0.aig` |
| 36 | 611 | `seed14/hybrid/retry/retry/d35p1` | `ex201_d35p1.aig` |
| 37 | 610 | `seed14/hybrid/retry/retry/d35p2` | `ex201_d35p2.aig` |
| 38 | 606 | `seed14/hybrid/retry/retry/d37p1` | `ex201_d37p1.aig` |
| 39 | 603 | `seed14/hybrid/retry/retry/d37p2` | `ex201_d37p2.aig` |
| 45 | 602 | `seed14/hybrid/retry/retry/d44p1` | `ex201_d44p1.aig` |
| 46 | 600 | `seed14/hybrid/retry/retry/d45p1` | `ex201_d45p1.aig` |
| 47 | 598 | `seed14/hybrid/retry/retry/d45p2` | `ex201_d45p2.aig` |
| 58 | 596 | `seed14/hybrid/retry/retry/d58p0` | `ex201_d58p0.aig` |
| 59 | 593 | `seed14/hybrid/retry/retry/d58p2` | `ex201_d58p2.aig` |

### ex202

score 100.53 · VBS depths 40 · covered 40 · front steps 25 · min depth 13 (3707 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3707 | `seed14/hybrid/closing/closing/area13` | `ex202_area13.aig` |
| 14 | 3652 | `seed14/hybrid/closing/closing/area14` | `ex202_area14.aig` |
| 27 | 1911 | `seed14/hybrid/middle/middle/d27p0` | `ex202_d27p0.aig` |
| 28 | 1729 | `seed14/hybrid/local/local/area28` | `ex202_area28.aig` |
| 30 | 1712 | `seed14/hybrid/closing/closing/area30` | `ex202_area30.aig` |
| 31 | 1669 | `seed14/hybrid/middle/middle/d31p0` | `ex202_d31p0.aig` |
| 32 | 1436 | `seed14/hybrid/local/local/area32` | `ex202_area32.aig` |
| 33 | 1351 | `seed14/hybrid/expand/expand/d33p1` | `ex202_d33p1.aig` |
| 34 | 1282 | `seed14/hybrid/expand/expand/d34p0` | `ex202_d34p0.aig` |
| 35 | 1234 | `seed14/hybrid/expand/expand/d34p1` | `ex202_d34p1.aig` |
| 37 | 1207 | `seed14/hybrid/expand/expand/d36p1` | `ex202_d36p1.aig` |
| 39 | 1200 | `seed14/hybrid/expand/expand/d38p1` | `ex202_d38p1.aig` |
| 42 | 1187 | `seed14/hybrid/closing/closing/area42` | `ex202_area42.aig` |
| 43 | 1173 | `seed14/hybrid/closing/closing/area43` | `ex202_area43.aig` |
| 46 | 1156 | `seed14/hybrid/closing/closing/area46` | `ex202_area46.aig` |
| 47 | 1137 | `seed14/hybrid/closing/closing/area47` | `ex202_area47.aig` |
| 48 | 1122 | `seed14/hybrid/expand/expand/d48p0` | `ex202_d48p0.aig` |
| 49 | 1111 | `seed14/hybrid/expand/expand/d48p1` | `ex202_d48p1.aig` |
| 50 | 1103 | `seed14/hybrid/closing/closing/area50` | `ex202_area50.aig` |
| 51 | 1096 | `seed14/hybrid/expand/expand/d50p1` | `ex202_d50p1.aig` |
| 55 | 1092 | `seed14/hybrid/closing/closing/area55` | `ex202_area55.aig` |
| 56 | 1082 | `seed14/hybrid/closing/closing/area56` | `ex202_area56.aig` |
| 59 | 1077 | `seed14/hybrid/closing/closing/area59` | `ex202_area59.aig` |
| 65 | 1072 | `seed14/hybrid/closing/closing/area66` | `ex202_area66.aig` |
| 67 | 1067 | `seed14/hybrid/expand/expand/d66p1` | `ex202_d66p1.aig` |

### ex203

score 124.56 · VBS depths 50 · covered 50 · front steps 39 · min depth 15 (5303 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5303 | `seed14/hybrid/divisors/divisors/area15` | `ex203_area15.aig` |
| 16 | 5066 | `seed13/hybrid/local/local/area16` | `ex203_area16.aig` |
| 17 | 4237 | `seed13/hybrid/local/local/area17` | `ex203_area17.aig` |
| 18 | 4141 | `seed13/hybrid/divisors/divisors/area18` | `ex203_area18.aig` |
| 19 | 3889 | `seed12/hybrid/fuse/fuse/area19` | `ex203_area19.aig` |
| 20 | 3863 | `seed12/hybrid/refine/refine/p1slack20` | `ex203_slack20.aig` |
| 25 | 2839 | `seed14/hybrid/local/local/area25` | `ex203_area25.aig` |
| 26 | 2729 | `seed14/hybrid/local/local/area26` | `ex203_area26.aig` |
| 27 | 1546 | `seed14/hybrid/middle/middle/d27p0` | `ex203_d27p0.aig` |
| 28 | 1381 | `seed14/hybrid/expand/expand/d28p0` | `ex203_d28p0.aig` |
| 29 | 1321 | `seed14/hybrid/expand/expand/d29p0` | `ex203_d29p0.aig` |
| 30 | 1279 | `seed14/hybrid/expand/expand/d30p0` | `ex203_d30p0.aig` |
| 31 | 1246 | `seed14/hybrid/expand/expand/d31p0` | `ex203_d31p0.aig` |
| 32 | 1234 | `seed14/hybrid/expand/expand/d31p1` | `ex203_d31p1.aig` |
| 33 | 1221 | `seed14/hybrid/expand/expand/d32p1` | `ex203_d32p1.aig` |
| 34 | 1218 | `seed14/hybrid/closing/closing/area34` | `ex203_area34.aig` |
| 35 | 1211 | `seed14/hybrid/closing/closing/area35` | `ex203_area35.aig` |
| 37 | 1207 | `seed14/hybrid/closing/closing/area37` | `ex203_area37.aig` |
| 38 | 1200 | `seed14/hybrid/closing/closing/area38` | `ex203_area38.aig` |
| 40 | 1002 | `seed14/hybrid/expand/expand/d40p0` | `ex203_d40p0.aig` |
| 41 | 992 | `seed14/hybrid/closing/closing/area41` | `ex203_area41.aig` |
| 42 | 978 | `seed14/hybrid/expand/expand/d42p0` | `ex203_d42p0.aig` |
| 43 | 969 | `seed14/hybrid/closing/closing/area43` | `ex203_area43.aig` |
| 44 | 961 | `seed14/hybrid/closing/closing/area44` | `ex203_area44.aig` |
| 45 | 958 | `seed14/hybrid/closing/closing/area45` | `ex203_area45.aig` |
| 46 | 955 | `seed14/hybrid/expand/expand/d46p0` | `ex203_d46p0.aig` |
| 47 | 943 | `seed14/hybrid/closing/closing/area47` | `ex203_area47.aig` |
| 48 | 935 | `seed14/hybrid/closing/closing/area48` | `ex203_area48.aig` |
| 50 | 928 | `seed14/hybrid/closing/closing/area50` | `ex203_area50.aig` |
| 51 | 926 | `seed14/hybrid/closing/closing/area51` | `ex203_area51.aig` |
| 52 | 920 | `seed14/hybrid/closing/closing/area53` | `ex203_area53.aig` |
| 54 | 917 | `seed14/hybrid/expand/expand/d52p2` | `ex203_d52p2.aig` |
| 56 | 909 | `seed14/hybrid/closing/closing/depth62` | `ex203_depth62.aig` |
| 58 | 906 | `seed14/hybrid/closing/closing/area59` | `ex203_area59.aig` |
| 59 | 902 | `seed14/hybrid/closing/closing/area60` | `ex203_area60.aig` |
| 60 | 890 | `seed14/hybrid/closing/closing/area62` | `ex203_area62.aig` |
| 68 | 888 | `seed14/hybrid/closing/closing/area68` | `ex203_area68.aig` |
| 69 | 884 | `seed14/hybrid/expand/expand/d68p1` | `ex203_d68p1.aig` |
| 70 | 881 | `seed14/hybrid/expand/expand/d68p2` | `ex203_d68p2.aig` |

### ex204

score 101.93 · VBS depths 29 · covered 29 · front steps 40 · min depth 13 (1272 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1272 | `seed14/hybrid/expand/expand/d13p0` | `ex204_d13p0.aig` |
| 14 | 1200 | `seed14/hybrid/closing/closing/area14` | `ex204_area14.aig` |
| 15 | 1127 | `seed14/hybrid/expand/expand/d15p0` | `ex204_d15p0.aig` |
| 16 | 1096 | `seed14/hybrid/closing/closing/area16` | `ex204_area16.aig` |
| 17 | 1090 | `seed14/hybrid/closing/closing/area17` | `ex204_area17.aig` |
| 18 | 744 | `seed14/hybrid/retry/retry/d18p0` | `ex204_d18p0.aig` |
| 19 | 717 | `seed14/hybrid/closing/closing/area19` | `ex204_area19.aig` |
| 20 | 714 | `seed14/hybrid/retry/retry/d19p1` | `ex204_d19p1.aig` |
| 21 | 707 | `seed14/hybrid/retry/retry/d19p2` | `ex204_d19p2.aig` |
| 22 | 702 | `seed14/hybrid/retry/retry/d20p2` | `ex204_d20p2.aig` |
| 23 | 701 | `seed14/hybrid/closing/closing/area23` | `ex204_area23.aig` |
| 24 | 690 | `seed14/hybrid/retry/retry/d24p1` | `ex204_d24p1.aig` |
| 25 | 627 | `seed14/hybrid/retry/retry/d25p0` | `ex204_d25p0.aig` |
| 26 | 619 | `seed14/hybrid/retry/retry/d25p1` | `ex204_d25p1.aig` |
| 27 | 603 | `seed14/hybrid/retry/retry/d27p0` | `ex204_d27p0.aig` |
| 28 | 571 | `seed14/hybrid/retry/retry/d28p4` | `ex204_d28p4.aig` |
| 29 | 547 | `seed14/hybrid/retry/retry/d29p0` | `ex204_d29p0.aig` |
| 30 | 543 | `seed14/hybrid/retry/retry/d29p1` | `ex204_d29p1.aig` |
| 31 | 538 | `seed14/hybrid/retry/retry/d30p1` | `ex204_d30p1.aig` |
| 32 | 536 | `seed14/hybrid/retry/retry/d30p2` | `ex204_d30p2.aig` |
| 33 | 535 | `seed14/hybrid/retry/retry/d30p3` | `ex204_d30p3.aig` |
| 34 | 530 | `seed14/hybrid/retry/retry/d32p3` | `ex204_d32p3.aig` |
| 38 | 525 | `seed14/hybrid/retry/retry/d38p0` | `ex204_d38p0.aig` |
| 39 | 524 | `seed14/hybrid/retry/retry/d38p1` | `ex204_d38p1.aig` |
| 40 | 522 | `seed14/hybrid/sprint/sprint/d41p0` | `ex204_d41p0.aig` |
| 42 | 520 | `seed14/hybrid/sprint/sprint/d41p1` | `ex204_d41p1.aig` |
| 43 | 517 | `seed14/hybrid/sprint/sprint/d43p0` | `ex204_d43p0.aig` |
| 45 | 515 | `seed14/hybrid/sprint/sprint/d43p2` | `ex204_d43p2.aig` |
| 46 | 513 | `seed14/hybrid/sprint/sprint/d45p1` | `ex204_d45p1.aig` |
| 47 | 511 | `seed14/hybrid/sprint/sprint/d45p2` | `ex204_d45p2.aig` |
| 49 | 509 | `seed14/hybrid/sprint/sprint/d49p0` | `ex204_d49p0.aig` |
| 50 | 508 | `seed14/hybrid/sprint/sprint/d49p1` | `ex204_d49p1.aig` |
| 52 | 507 | `seed14/hybrid/sprint/sprint/d50p2` | `ex204_d50p2.aig` |
| 54 | 504 | `seed14/hybrid/sprint/sprint/d54p0` | `ex204_d54p0.aig` |
| 55 | 502 | `seed14/hybrid/sprint/sprint/d54p2` | `ex204_d54p2.aig` |
| 57 | 499 | `seed14/hybrid/retry/retry/d56p1` | `ex204_d56p1.aig` |
| 58 | 497 | `seed14/hybrid/sprint/sprint/d58p0` | `ex204_d58p0.aig` |
| 60 | 494 | `seed14/hybrid/sprint/sprint/d58p3` | `ex204_d58p3.aig` |
| 68 | 493 | `seed14/hybrid/sprint/sprint/d69p1` | `ex204_d69p1.aig` |
| 70 | 492 | `seed14/hybrid/sprint/sprint/d69p2` | `ex204_d69p2.aig` |

### ex205

score 112.26 · VBS depths 46 · covered 46 · front steps 40 · min depth 15 (5204 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 5204 | `seed12/hybrid/share/share/area15` | `ex205_area15.aig` |
| 16 | 4655 | `seed14/hybrid/refine/refine/p0slack16` | `ex205_slack16.aig` |
| 17 | 4558 | `seed14/hybrid/divisors/divisors/area17` | `ex205_area17.aig` |
| 18 | 4451 | `seed13/hybrid/local/local/area18` | `ex205_area18.aig` |
| 21 | 4414 | `seed13/hybrid/finalmix/finalmix/area21` | `ex205_area21.aig` |
| 22 | 4389 | `seed13/hybrid/divisors/divisors/area22` | `ex205_area22.aig` |
| 26 | 2692 | `seed14/hybrid/local/local/area26` | `ex205_area26.aig` |
| 27 | 1574 | `seed14/hybrid/middle/middle/d27p0` | `ex205_d27p0.aig` |
| 28 | 1371 | `seed14/hybrid/expand/expand/d28p0` | `ex205_d28p0.aig` |
| 29 | 1310 | `seed14/hybrid/expand/expand/d29p0` | `ex205_d29p0.aig` |
| 30 | 1290 | `seed14/hybrid/expand/expand/d30p0` | `ex205_d30p0.aig` |
| 31 | 1279 | `seed14/hybrid/expand/expand/d30p1` | `ex205_d30p1.aig` |
| 33 | 1261 | `seed14/hybrid/expand/expand/d33p0` | `ex205_d33p0.aig` |
| 34 | 1243 | `seed14/hybrid/expand/expand/d33p1` | `ex205_d33p1.aig` |
| 35 | 1201 | `seed14/hybrid/expand/expand/d35p0` | `ex205_d35p0.aig` |
| 36 | 1190 | `seed14/hybrid/expand/expand/d35p1` | `ex205_d35p1.aig` |
| 37 | 1182 | `seed14/hybrid/closing/closing/area37` | `ex205_area37.aig` |
| 38 | 1176 | `seed14/hybrid/closing/closing/area38` | `ex205_area38.aig` |
| 39 | 929 | `seed14/hybrid/middle/middle/d39p0` | `ex205_d39p0.aig` |
| 40 | 922 | `seed14/hybrid/closing/closing/area40` | `ex205_area40.aig` |
| 41 | 921 | `seed14/hybrid/closing/closing/area41` | `ex205_area41.aig` |
| 43 | 905 | `seed14/hybrid/expand/expand/d43p0` | `ex205_d43p0.aig` |
| 44 | 898 | `seed14/hybrid/closing/closing/area44` | `ex205_area44.aig` |
| 45 | 894 | `seed14/hybrid/expand/expand/d43p2` | `ex205_d43p2.aig` |
| 46 | 892 | `seed14/hybrid/closing/closing/area46` | `ex205_area46.aig` |
| 47 | 883 | `seed14/hybrid/closing/closing/area47` | `ex205_area47.aig` |
| 48 | 878 | `seed14/hybrid/closing/closing/area48` | `ex205_area48.aig` |
| 49 | 873 | `seed14/hybrid/expand/expand/d47p2` | `ex205_d47p2.aig` |
| 53 | 860 | `seed14/hybrid/closing/closing/depth58` | `ex205_depth58.aig` |
| 55 | 858 | `seed14/hybrid/closing/closing/area55` | `ex205_area55.aig` |
| 56 | 854 | `seed14/hybrid/closing/closing/area56` | `ex205_area56.aig` |
| 57 | 850 | `seed14/hybrid/closing/closing/area57` | `ex205_area57.aig` |
| 58 | 848 | `seed14/hybrid/closing/closing/area58` | `ex205_area58.aig` |
| 62 | 841 | `seed14/hybrid/expand/expand/d62p0` | `ex205_d62p0.aig` |
| 63 | 839 | `seed14/hybrid/expand/expand/d62p1` | `ex205_d62p1.aig` |
| 64 | 837 | `seed14/hybrid/expand/expand/d62p2` | `ex205_d62p2.aig` |
| 65 | 835 | `seed14/hybrid/closing/closing/area65` | `ex205_area65.aig` |
| 67 | 828 | `seed14/hybrid/closing/closing/depth72` | `ex205_depth72.aig` |
| 70 | 825 | `seed14/hybrid/closing/closing/area71` | `ex205_area71.aig` |
| 72 | 822 | `seed14/hybrid/expand/expand/d70p2` | `ex205_d70p2.aig` |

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
| 67 | 5640 | `seed14/hybrid/divisors/divisors/area67` | `ex206_area67.aig` |
| 70 | 5169 | `seed14/hybrid/local/local/area70` | `ex206_area70.aig` |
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
| 66 | 5253 | `seed14/hybrid/divisors/divisors/area66` | `ex207_area66.aig` |
| 67 | 5242 | `seed14/hybrid/divisors/divisors/area67` | `ex207_area67.aig` |
| 70 | 5160 | `seed14/hybrid/divisors/divisors/area70` | `ex207_area70.aig` |
| 72 | 5150 | `seed14/hybrid/divisors/divisors/area72` | `ex207_area72.aig` |
| 80 | 5116 | `seed13/hybrid/finalmix/finalmix/area80` | `ex207_area80.aig` |
| 85 | 4920 | `seed14/hybrid/divisors/divisors/area85` | `ex207_area85.aig` |
| 86 | 4909 | `seed13/hybrid/finalmix/finalmix/area86` | `ex207_area86.aig` |
| 88 | 4896 | `seed13/hybrid/finalmix/finalmix/area88` | `ex207_area88.aig` |
| 89 | 4871 | `seed13/hybrid/finalmix/finalmix/area89` | `ex207_area89.aig` |
| 94 | 4525 | `seed13/hybrid/local/local/area94` | `ex207_area94.aig` |
| 95 | 4521 | `seed13/hybrid/divisors/divisors/area95` | `ex207_area95.aig` |
| 110 | 4483 | `seed14/hybrid/divisors/divisors/area110` | `ex207_area110.aig` |
| 111 | 4475 | `seed13/hybrid/local/local/area111` | `ex207_area111.aig` |
| 112 | 4444 | `seed13/hybrid/local/local/area112` | `ex207_area112.aig` |
| 117 | 4430 | `seed13/hybrid/local/local/area117` | `ex207_area117.aig` |

### ex208

score 92.38 · VBS depths 8 · covered 8 · front steps 24 · min depth 12 (2036 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 2036 | `seed14/hybrid/divisors/divisors/area12` | `ex208_area12.aig` |
| 13 | 1999 | `seed14/hybrid/target/target/d13i0` | `ex208d13i0.aig` |
| 14 | 1991 | `seed14/hybrid/closing/closing/area14` | `ex208_area14.aig` |
| 26 | 1811 | `seed14/hybrid/closing/closing/area26` | `ex208_area26.aig` |
| 29 | 1800 | `seed14/hybrid/closing/closing/area29` | `ex208_area29.aig` |
| 30 | 1768 | `seed14/hybrid/middle/middle/d30p0` | `ex208_d30p0.aig` |
| 31 | 1608 | `seed14/hybrid/fusion/fusion/area31` | `ex208_area31.aig` |
| 32 | 1596 | `seed14/hybrid/fusion/fusion/area32` | `ex208_area32.aig` |
| 33 | 1550 | `seed14/hybrid/middle/middle/d33p0` | `ex208_d33p0.aig` |
| 34 | 1463 | `seed14/hybrid/closing/closing/area34` | `ex208_area34.aig` |
| 36 | 1439 | `seed14/hybrid/closing/closing/area36` | `ex208_area36.aig` |
| 37 | 1436 | `seed14/hybrid/closing/closing/area37` | `ex208_area37.aig` |
| 39 | 1390 | `seed14/hybrid/expand/expand/d39p0` | `ex208_d39p0.aig` |
| 40 | 1372 | `seed14/hybrid/expand/expand/d39p1` | `ex208_d39p1.aig` |
| 41 | 1358 | `seed14/hybrid/expand/expand/d41p0` | `ex208_d41p0.aig` |
| 42 | 1346 | `seed14/hybrid/expand/expand/d41p1` | `ex208_d41p1.aig` |
| 43 | 1345 | `seed14/hybrid/expand/expand/d42p1` | `ex208_d42p1.aig` |
| 45 | 1333 | `seed14/hybrid/expand/expand/d44p1` | `ex208_d44p1.aig` |
| 46 | 1331 | `seed14/hybrid/expand/expand/d45p1` | `ex208_d45p1.aig` |
| 48 | 1324 | `seed14/hybrid/expand/expand/d47p1` | `ex208_d47p1.aig` |
| 51 | 1314 | `seed14/hybrid/expand/expand/d50p1` | `ex208_d50p1.aig` |
| 53 | 1309 | `seed14/hybrid/expand/expand/d52p1` | `ex208_d52p1.aig` |
| 58 | 1291 | `seed14/hybrid/expand/expand/d57p1` | `ex208_d57p1.aig` |
| 72 | 1277 | `seed14/hybrid/expand/expand/d71p1` | `ex208_d71p1.aig` |

### ex209

score 98.39 · VBS depths 23 · covered 23 · front steps 22 · min depth 11 (617 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 617 | `seed14/hybrid/retry/retry/d11p0` | `ex209_d11p0.aig` |
| 12 | 610 | `seed14/hybrid/retry/retry/d12p0` | `ex209_d12p0.aig` |
| 13 | 600 | `seed14/hybrid/retry/retry/d13p0` | `ex209_d13p0.aig` |
| 14 | 597 | `seed14/hybrid/retry/retry/d13p1` | `ex209_d13p1.aig` |
| 15 | 581 | `seed14/hybrid/retry/retry/d15p2` | `ex209_d15p2.aig` |
| 16 | 468 | `seed14/hybrid/retry/retry/d16p4` | `ex209_d16p4.aig` |
| 17 | 455 | `seed14/hybrid/sprint/sprint/d17p4` | `ex209_d17p4.aig` |
| 18 | 434 | `seed14/hybrid/sprint/sprint/d18p0` | `ex209_d18p0.aig` |
| 19 | 422 | `seed14/hybrid/sprint/sprint/d19p0` | `ex209_d19p0.aig` |
| 20 | 420 | `seed14/hybrid/sprint/sprint/d19p1` | `ex209_d19p1.aig` |
| 21 | 415 | `seed14/hybrid/sprint/sprint/d21p0` | `ex209_d21p0.aig` |
| 22 | 412 | `seed14/hybrid/sprint/sprint/d22p0` | `ex209_d22p0.aig` |
| 23 | 409 | `seed14/hybrid/sprint/sprint/d22p1` | `ex209_d22p1.aig` |
| 24 | 407 | `seed14/hybrid/sprint/sprint/d22p2` | `ex209_d22p2.aig` |
| 25 | 404 | `seed14/hybrid/sprint/sprint/d22p3` | `ex209_d22p3.aig` |
| 26 | 402 | `seed14/hybrid/sprint/sprint/d26p0` | `ex209_d26p0.aig` |
| 27 | 399 | `seed14/hybrid/sprint/sprint/d27p0` | `ex209_d27p0.aig` |
| 28 | 397 | `seed14/hybrid/sprint/sprint/d27p1` | `ex209_d27p1.aig` |
| 29 | 395 | `seed14/hybrid/sprint/sprint/d27p2` | `ex209_d27p2.aig` |
| 30 | 392 | `seed14/hybrid/sprint/sprint/d30p0` | `ex209_d30p0.aig` |
| 31 | 388 | `seed14/hybrid/sprint/sprint/d30p1` | `ex209_d30p1.aig` |
| 32 | 387 | `seed14/hybrid/sprint/sprint/d30p2` | `ex209_d30p2.aig` |

### ex210

score 88.17 · VBS depths 6 · covered 6 · front steps 20 · min depth 13 (2279 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2279 | `seed14/hybrid/closing/closing/area13` | `ex210_area13.aig` |
| 14 | 2244 | `seed14/hybrid/closing/closing/area14` | `ex210_area14.aig` |
| 15 | 2218 | `seed14/hybrid/closing/closing/area15` | `ex210_area15.aig` |
| 19 | 2208 | `seed14/hybrid/closing/closing/area19` | `ex210_area19.aig` |
| 23 | 2198 | `seed14/hybrid/local/local/area23` | `ex210_area23.aig` |
| 27 | 2160 | `seed14/hybrid/closing/closing/area27` | `ex210_area27.aig` |
| 30 | 2151 | `seed14/hybrid/closing/closing/area30` | `ex210_area30.aig` |
| 32 | 2148 | `seed14/hybrid/closing/closing/area32` | `ex210_area32.aig` |
| 36 | 2132 | `seed14/hybrid/local/local/area36` | `ex210_area36.aig` |
| 38 | 2127 | `seed14/hybrid/fusion/fusion/area38` | `ex210_area38.aig` |
| 39 | 2118 | `seed14/hybrid/local/local/area39` | `ex210_area39.aig` |
| 40 | 2110 | `seed14/hybrid/local/local/area40` | `ex210_area40.aig` |
| 41 | 2095 | `seed14/hybrid/closing/closing/area41` | `ex210_area41.aig` |
| 43 | 2092 | `seed14/hybrid/closing/closing/depth44` | `ex210_depth44.aig` |
| 44 | 2088 | `seed14/hybrid/closing/closing/depth46` | `ex210_depth46.aig` |
| 45 | 2086 | `seed14/hybrid/closing/closing/area45` | `ex210_area45.aig` |
| 46 | 2083 | `seed14/hybrid/fusion/fusion/area46` | `ex210_area46.aig` |
| 47 | 2073 | `seed14/hybrid/closing/closing/depth49` | `ex210_depth49.aig` |
| 49 | 2072 | `seed14/hybrid/closing/closing/area49` | `ex210_area49.aig` |
| 51 | 2069 | `seed14/hybrid/fusion/fusion/area51` | `ex210_area51.aig` |

### ex211

score 92.50 · VBS depths 12 · covered 12 · front steps 14 · min depth 8 (253 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 253 | `seed14/hybrid/sprint/sprint/d8p5` | `ex211_d8p5.aig` |
| 9 | 229 | `seed14/hybrid/retry/retry/d9p0` | `ex211_d9p0.aig` |
| 10 | 224 | `seed14/hybrid/retry/retry/d10p0` | `ex211_d10p0.aig` |
| 11 | 218 | `seed14/hybrid/retry/retry/d11p8` | `ex211_d11p8.aig` |
| 12 | 199 | `seed14/hybrid/expand/expand/d12p0` | `ex211_d12p0.aig` |
| 13 | 190 | `seed14/hybrid/sprint/sprint/d12p6` | `ex211_d12p6.aig` |
| 14 | 186 | `seed14/hybrid/sprint/sprint/d14p4` | `ex211_d14p4.aig` |
| 16 | 183 | `seed14/hybrid/retry/retry/d16p0` | `ex211_d16p0.aig` |
| 17 | 182 | `seed14/hybrid/cuts/cuts/d17p1` | `ex211_d17p1.aig` |
| 18 | 180 | `seed14/hybrid/retry/retry/d18p0` | `ex211_d18p0.aig` |
| 19 | 179 | `seed14/hybrid/neighbor/neighbor/d19i0` | `ex211d19i0.aig` |
| 20 | 174 | `seed14/hybrid/sprint/sprint/d20p5` | `ex211_d20p5.aig` |
| 22 | 172 | `seed14/hybrid/sprint/sprint/d20p6` | `ex211_d20p6.aig` |
| 26 | 171 | `seed14/hybrid/sprint/sprint/d20p7` | `ex211_d20p7.aig` |

### ex212

score 95.38 · VBS depths 16 · covered 16 · front steps 18 · min depth 8 (294 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 294 | `seed14/hybrid/closing/closing/area8` | `ex212_area8.aig` |
| 9 | 246 | `seed14/hybrid/walk/walk/d9c10p0` | `ex212_d9c10p0.aig` |
| 10 | 238 | `seed14/hybrid/sprint/sprint/d10p1` | `ex212_d10p1.aig` |
| 11 | 190 | `seed14/hybrid/expand/expand/d11p0` | `ex212_d11p0.aig` |
| 12 | 184 | `seed14/hybrid/sprint/sprint/d11p1` | `ex212_d11p1.aig` |
| 13 | 180 | `seed14/hybrid/neighbor/neighbor/d12i3` | `ex212d12i3.aig` |
| 14 | 175 | `seed14/hybrid/sprint/sprint/d14p0` | `ex212_d14p0.aig` |
| 16 | 173 | `seed14/hybrid/expand/expand/d15p1` | `ex212_d15p1.aig` |
| 17 | 168 | `seed14/hybrid/sprint/sprint/d16p1` | `ex212_d16p1.aig` |
| 18 | 166 | `seed14/hybrid/sprint/sprint/d18p4` | `ex212_d18p4.aig` |
| 20 | 165 | `seed14/hybrid/retry/retry/d18p2` | `ex212_d18p2.aig` |
| 21 | 164 | `seed14/hybrid/sprint/sprint/d20p1` | `ex212_d20p1.aig` |
| 22 | 163 | `seed14/hybrid/sprint/sprint/d20p2` | `ex212_d20p2.aig` |
| 23 | 160 | `seed14/hybrid/closing/closing/area24` | `ex212_area24.aig` |
| 25 | 159 | `seed14/hybrid/closing/closing/area26` | `ex212_area26.aig` |
| 26 | 158 | `seed14/hybrid/closing/closing/area30` | `ex212_area30.aig` |
| 28 | 156 | `seed14/hybrid/closing/closing/area32` | `ex212_area32.aig` |
| 32 | 155 | `seed14/hybrid/sprint/sprint/d32p0` | `ex212_d32p0.aig` |

### ex213

score 90.64 · VBS depths 14 · covered 14 · front steps 13 · min depth 9 (302 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 302 | `seed14/hybrid/sprint/sprint/d9p6` | `ex213_d9p6.aig` |
| 10 | 290 | `seed14/hybrid/sprint/sprint/d10p6` | `ex213_d10p6.aig` |
| 11 | 208 | `seed14/hybrid/retry/retry/d11p0` | `ex213_d11p0.aig` |
| 12 | 196 | `seed14/hybrid/retry/retry/d12p0` | `ex213_d12p0.aig` |
| 13 | 188 | `seed14/hybrid/expand/expand/d13p4` | `ex213_d13p4.aig` |
| 14 | 183 | `seed14/hybrid/sprint/sprint/d14p0` | `ex213_d14p0.aig` |
| 15 | 179 | `seed14/hybrid/sprint/sprint/d15p4` | `ex213_d15p4.aig` |
| 16 | 177 | `seed14/hybrid/retry/retry/d14p5` | `ex213_d14p5.aig` |
| 17 | 176 | `seed14/hybrid/retry/retry/d14p6` | `ex213_d14p6.aig` |
| 18 | 170 | `seed14/hybrid/sprint/sprint/d18p4` | `ex213_d18p4.aig` |
| 20 | 169 | `seed14/hybrid/sprint/sprint/d20p4` | `ex213_d20p4.aig` |
| 22 | 167 | `seed14/hybrid/closing/closing/area24` | `ex213_area24.aig` |
| 24 | 165 | `seed14/hybrid/sprint/sprint/d24p0` | `ex213_d24p0.aig` |

### ex214

score 89.80 · VBS depths 15 · covered 15 · front steps 15 · min depth 8 (292 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 292 | `seed14/hybrid/retry/retry/d8p0` | `ex214_d8p0.aig` |
| 9 | 264 | `seed14/hybrid/retry/retry/d9p0` | `ex214_d9p0.aig` |
| 10 | 259 | `seed14/hybrid/closing/closing/area10` | `ex214_area10.aig` |
| 11 | 247 | `seed14/hybrid/sprint/sprint/d11p6` | `ex214_d11p6.aig` |
| 12 | 229 | `seed14/hybrid/local/local/area12` | `ex214_area12.aig` |
| 13 | 223 | `seed14/hybrid/neighbor/neighbor/d13i0` | `ex214d13i0.aig` |
| 14 | 221 | `seed14/hybrid/expand/expand/d13p1` | `ex214_d13p1.aig` |
| 15 | 219 | `seed14/hybrid/sprint/sprint/d15p0` | `ex214_d15p0.aig` |
| 16 | 218 | `seed14/hybrid/expand/expand/d16p4` | `ex214_d16p4.aig` |
| 17 | 214 | `seed14/hybrid/closing/closing/depth18` | `ex214_depth18.aig` |
| 18 | 210 | `seed14/hybrid/retry/retry/d18p4` | `ex214_d18p4.aig` |
| 19 | 209 | `seed14/hybrid/closing/closing/area20` | `ex214_area20.aig` |
| 22 | 206 | `seed14/hybrid/closing/closing/area25` | `ex214_area25.aig` |
| 27 | 205 | `seed14/hybrid/closing/closing/area33` | `ex214_area33.aig` |
| 35 | 204 | `seed14/hybrid/sprint/sprint/d33p5` | `ex214_d33p5.aig` |

### ex215

score 99.82 · VBS depths 22 · covered 22 · front steps 15 · min depth 9 (365 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 9 | 365 | `seed14/hybrid/sprint/sprint/d9p6` | `ex215_d9p6.aig` |
| 10 | 312 | `seed14/hybrid/sprint/sprint/d10p4` | `ex215_d10p4.aig` |
| 11 | 304 | `seed14/hybrid/sprint/sprint/d11p3` | `ex215_d11p3.aig` |
| 12 | 247 | `seed14/hybrid/sprint/sprint/d12p0` | `ex215_d12p0.aig` |
| 13 | 230 | `seed14/hybrid/closing/closing/area13` | `ex215_area13.aig` |
| 14 | 221 | `seed14/hybrid/sprint/sprint/d14p4` | `ex215_d14p4.aig` |
| 16 | 217 | `seed14/hybrid/closing/closing/area16` | `ex215_area16.aig` |
| 17 | 215 | `seed14/hybrid/retry/retry/d17p4` | `ex215_d17p4.aig` |
| 19 | 212 | `seed14/hybrid/retry/retry/d16p3` | `ex215_d16p3.aig` |
| 20 | 209 | `seed14/hybrid/sprint/sprint/d20p0` | `ex215_d20p0.aig` |
| 21 | 207 | `seed14/hybrid/retry/retry/d20p1` | `ex215_d20p1.aig` |
| 22 | 204 | `seed14/hybrid/sprint/sprint/d22p4` | `ex215_d22p4.aig` |
| 24 | 203 | `seed14/hybrid/sprint/sprint/d22p5` | `ex215_d22p5.aig` |
| 25 | 202 | `seed14/hybrid/sprint/sprint/d21p6` | `ex215_d21p6.aig` |
| 27 | 199 | `seed14/hybrid/sprint/sprint/d29p1` | `ex215_d29p1.aig` |

### ex216

score 92.17 · VBS depths 12 · covered 12 · front steps 21 · min depth 8 (422 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 422 | `seed14/hybrid/sprint/sprint/d8p2` | `ex216_d8p2.aig` |
| 9 | 336 | `seed14/hybrid/retry/retry/d9p4` | `ex216_d9p4.aig` |
| 10 | 321 | `seed14/hybrid/sprint/sprint/d10p4` | `ex216_d10p4.aig` |
| 11 | 312 | `seed14/hybrid/sprint/sprint/d11p4` | `ex216_d11p4.aig` |
| 12 | 306 | `seed14/hybrid/sprint/sprint/d12p4` | `ex216_d12p4.aig` |
| 13 | 289 | `seed14/hybrid/sprint/sprint/d13p0` | `ex216_d13p0.aig` |
| 14 | 279 | `seed14/hybrid/sprint/sprint/d14p4` | `ex216_d14p4.aig` |
| 15 | 270 | `seed14/hybrid/closing/closing/area15` | `ex216_area15.aig` |
| 16 | 264 | `seed14/hybrid/sprint/sprint/d16p0` | `ex216_d16p0.aig` |
| 17 | 261 | `seed14/hybrid/retry/retry/d17p4` | `ex216_d17p4.aig` |
| 18 | 259 | `seed14/hybrid/sprint/sprint/d17p1` | `ex216_d17p1.aig` |
| 19 | 257 | `seed14/hybrid/sprint/sprint/d19p0` | `ex216_d19p0.aig` |
| 20 | 256 | `seed14/hybrid/sprint/sprint/d19p1` | `ex216_d19p1.aig` |
| 22 | 254 | `seed14/hybrid/sprint/sprint/d22p4` | `ex216_d22p4.aig` |
| 24 | 253 | `seed14/hybrid/retry/retry/d22p5` | `ex216_d22p5.aig` |
| 26 | 251 | `seed14/hybrid/sprint/sprint/d24p2` | `ex216_d24p2.aig` |
| 28 | 247 | `seed14/hybrid/closing/closing/area28` | `ex216_area28.aig` |
| 29 | 244 | `seed14/hybrid/closing/closing/area29` | `ex216_area29.aig` |
| 30 | 243 | `seed14/hybrid/closing/closing/area30` | `ex216_area30.aig` |
| 31 | 241 | `seed14/hybrid/sprint/sprint/d29p2` | `ex216_d29p2.aig` |
| 33 | 239 | `seed14/hybrid/sprint/sprint/d34p0` | `ex216_d34p0.aig` |

### ex217

score 104.09 · VBS depths 22 · covered 22 · front steps 26 · min depth 11 (417 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 417 | `seed14/hybrid/retry/retry/d11p1` | `ex217_d11p1.aig` |
| 12 | 388 | `seed14/hybrid/closing/closing/area12` | `ex217_area12.aig` |
| 13 | 371 | `seed14/hybrid/closing/closing/area13` | `ex217_area13.aig` |
| 14 | 369 | `seed14/hybrid/sprint/sprint/d14p4` | `ex217_d14p4.aig` |
| 15 | 365 | `seed14/hybrid/sprint/sprint/d15p0` | `ex217_d15p0.aig` |
| 16 | 361 | `seed14/hybrid/sprint/sprint/d16p2` | `ex217_d16p2.aig` |
| 17 | 295 | `seed14/hybrid/retry/retry/d17p4` | `ex217_d17p4.aig` |
| 18 | 281 | `seed14/hybrid/closing/closing/area18` | `ex217_area18.aig` |
| 19 | 278 | `seed14/hybrid/sprint/sprint/d19p0` | `ex217_d19p0.aig` |
| 20 | 276 | `seed14/hybrid/closing/closing/area20` | `ex217_area20.aig` |
| 21 | 273 | `seed14/hybrid/retry/retry/d21p0` | `ex217_d21p0.aig` |
| 22 | 272 | `seed14/hybrid/sprint/sprint/d21p1` | `ex217_d21p1.aig` |
| 23 | 269 | `seed14/hybrid/sprint/sprint/d21p2` | `ex217_d21p2.aig` |
| 24 | 268 | `seed14/hybrid/retry/retry/d23p1` | `ex217_d23p1.aig` |
| 25 | 265 | `seed14/hybrid/sprint/sprint/d25p4` | `ex217_d25p4.aig` |
| 26 | 264 | `seed14/hybrid/retry/retry/d26p0` | `ex217_d26p0.aig` |
| 27 | 262 | `seed14/hybrid/sprint/sprint/d25p5` | `ex217_d25p5.aig` |
| 28 | 261 | `seed14/hybrid/closing/closing/area30` | `ex217_area30.aig` |
| 32 | 258 | `seed14/hybrid/closing/closing/area33` | `ex217_area33.aig` |
| 33 | 256 | `seed14/hybrid/sprint/sprint/d33p0` | `ex217_d33p0.aig` |
| 35 | 255 | `seed14/hybrid/sprint/sprint/d33p2` | `ex217_d33p2.aig` |
| 39 | 254 | `seed14/hybrid/sprint/sprint/d40p0` | `ex217_d40p0.aig` |
| 41 | 252 | `seed14/hybrid/closing/closing/area43` | `ex217_area43.aig` |
| 43 | 251 | `seed14/hybrid/sprint/sprint/d43p2` | `ex217_d43p2.aig` |
| 44 | 249 | `seed14/hybrid/closing/closing/area51` | `ex217_area51.aig` |
| 48 | 247 | `seed14/hybrid/closing/closing/area53` | `ex217_area53.aig` |

### ex218

score 88.06 · VBS depths 18 · covered 18 · front steps 19 · min depth 8 (468 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 468 | `seed14/hybrid/sprint/sprint/d8p1` | `ex218_d8p1.aig` |
| 9 | 352 | `seed14/hybrid/closing/closing/area9` | `ex218_area9.aig` |
| 10 | 333 | `seed14/hybrid/expand/expand/d10p4` | `ex218_d10p4.aig` |
| 11 | 322 | `seed14/hybrid/closing/closing/area11` | `ex218_area11.aig` |
| 12 | 316 | `seed14/hybrid/expand/expand/d12p0` | `ex218_d12p0.aig` |
| 13 | 306 | `seed14/hybrid/sprint/sprint/d13p4` | `ex218_d13p4.aig` |
| 14 | 304 | `seed14/hybrid/sprint/sprint/d13p1` | `ex218_d13p1.aig` |
| 15 | 301 | `seed14/hybrid/sprint/sprint/d15p4` | `ex218_d15p4.aig` |
| 16 | 299 | `seed14/hybrid/sprint/sprint/d16p0` | `ex218_d16p0.aig` |
| 17 | 297 | `seed14/hybrid/sprint/sprint/d17p0` | `ex218_d17p0.aig` |
| 18 | 296 | `seed14/hybrid/sprint/sprint/d17p1` | `ex218_d17p1.aig` |
| 19 | 295 | `seed14/hybrid/retry/retry/d17p2` | `ex218_d17p2.aig` |
| 20 | 294 | `seed14/hybrid/sprint/sprint/d16p6` | `ex218_d16p6.aig` |
| 21 | 293 | `seed14/hybrid/sprint/sprint/d17p6` | `ex218_d17p6.aig` |
| 23 | 291 | `seed14/hybrid/sprint/sprint/d21p2` | `ex218_d21p2.aig` |
| 24 | 290 | `seed14/hybrid/closing/closing/area27` | `ex218_area27.aig` |
| 26 | 288 | `seed14/hybrid/closing/closing/area28` | `ex218_area28.aig` |
| 27 | 284 | `seed14/hybrid/closing/closing/area30` | `ex218_area30.aig` |
| 30 | 282 | `seed14/hybrid/sprint/sprint/d30p6` | `ex218_d30p6.aig` |

### ex219

score 92.68 · VBS depths 22 · covered 22 · front steps 29 · min depth 11 (440 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 440 | `seed14/hybrid/retry/retry/d11p0` | `ex219_d11p0.aig` |
| 12 | 413 | `seed14/hybrid/sprint/sprint/d12p0` | `ex219_d12p0.aig` |
| 13 | 402 | `seed14/hybrid/sprint/sprint/d13p4` | `ex219_d13p4.aig` |
| 14 | 396 | `seed14/hybrid/sprint/sprint/d14p0` | `ex219_d14p0.aig` |
| 15 | 394 | `seed14/hybrid/sprint/sprint/d13p2` | `ex219_d13p2.aig` |
| 17 | 391 | `seed14/hybrid/sprint/sprint/d17p4` | `ex219_d17p4.aig` |
| 18 | 388 | `seed14/hybrid/sprint/sprint/d18p0` | `ex219_d18p0.aig` |
| 20 | 387 | `seed14/hybrid/sprint/sprint/d19p1` | `ex219_d19p1.aig` |
| 21 | 386 | `seed14/hybrid/sprint/sprint/d19p5` | `ex219_d19p5.aig` |
| 22 | 382 | `seed14/hybrid/sprint/sprint/d22p4` | `ex219_d22p4.aig` |
| 23 | 381 | `seed14/hybrid/sprint/sprint/d23p0` | `ex219_d23p0.aig` |
| 24 | 377 | `seed14/hybrid/closing/closing/area25` | `ex219_area25.aig` |
| 26 | 373 | `seed14/hybrid/sprint/sprint/d26p4` | `ex219_d26p4.aig` |
| 28 | 370 | `seed14/hybrid/closing/closing/area29` | `ex219_area29.aig` |
| 29 | 369 | `seed14/hybrid/closing/closing/depth33` | `ex219_depth33.aig` |
| 30 | 368 | `seed14/hybrid/closing/closing/area31` | `ex219_area31.aig` |
| 31 | 365 | `seed14/hybrid/closing/closing/area33` | `ex219_area33.aig` |
| 32 | 364 | `seed14/hybrid/sprint/sprint/d33p0` | `ex219_d33p0.aig` |
| 34 | 360 | `seed14/hybrid/sprint/sprint/d33p2` | `ex219_d33p2.aig` |
| 35 | 354 | `seed14/hybrid/sprint/sprint/d35p0` | `ex219_d35p0.aig` |
| 36 | 340 | `seed14/hybrid/closing/closing/depth39` | `ex219_depth39.aig` |
| 37 | 331 | `seed14/hybrid/closing/closing/area37` | `ex219_area37.aig` |
| 38 | 327 | `seed14/hybrid/closing/closing/area41` | `ex219_area41.aig` |
| 40 | 326 | `seed14/hybrid/sprint/sprint/d38p3` | `ex219_d38p3.aig` |
| 41 | 325 | `seed14/hybrid/sprint/sprint/d39p2` | `ex219_d39p2.aig` |
| 43 | 324 | `seed14/hybrid/sprint/sprint/d41p2` | `ex219_d41p2.aig` |
| 45 | 322 | `seed14/hybrid/closing/closing/depth48` | `ex219_depth48.aig` |
| 47 | 318 | `seed14/hybrid/closing/closing/area48` | `ex219_area48.aig` |
| 48 | 316 | `seed14/hybrid/sprint/sprint/d48p1` | `ex219_d48p1.aig` |

### ex220

score 108.40 · VBS depths 40 · covered 40 · front steps 36 · min depth 16 (13448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 13448 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex220_beam20_l16.aig` |
| 18 | 12019 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 11772 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 11604 | `seed7/hybrid/wide/remap/L20` | `ex220_l20.aig` |
| 21 | 11549 | `gpu-smooth-plus/L32/dmin_polish` | `dmin_polish.aig` |
| 25 | 11492 | `gpu-smooth-plus/L31/plus10_sweep` | `plus10_sweep.aig` |
| 29 | 11427 | `gpu-smooth-plus/L31/plus0_polish` | `plus0_polish.aig` |
| 42 | 6545 | `seed14/hybrid/fusion/fusion/area42` | `ex220_area42.aig` |
| 46 | 4908 | `seed14/hybrid/local/local/area46` | `ex220_area46.aig` |
| 47 | 4881 | `seed14/hybrid/local/local/area47` | `ex220_area47.aig` |
| 48 | 4869 | `seed14/hybrid/local/local/area48` | `ex220_area48.aig` |
| 49 | 2837 | `seed14/hybrid/closing/closing/area49` | `ex220_area49.aig` |
| 51 | 2719 | `seed14/hybrid/closing/closing/area51` | `ex220_area51.aig` |
| 52 | 2703 | `seed14/hybrid/closing/closing/area52` | `ex220_area52.aig` |
| 53 | 2665 | `seed14/hybrid/fusion/fusion/area53` | `ex220_area53.aig` |
| 54 | 2639 | `seed14/hybrid/closing/closing/area54` | `ex220_area54.aig` |
| 57 | 2580 | `seed14/hybrid/closing/closing/area57` | `ex220_area57.aig` |
| 58 | 2553 | `seed14/hybrid/closing/closing/area58` | `ex220_area58.aig` |
| 59 | 2532 | `seed14/hybrid/fusion/fusion/area59` | `ex220_area59.aig` |
| 61 | 2526 | `seed14/hybrid/fusion/fusion/area61` | `ex220_area61.aig` |
| 62 | 2407 | `seed14/hybrid/closing/closing/area62` | `ex220_area62.aig` |
| 65 | 2371 | `seed14/hybrid/closing/closing/area65` | `ex220_area65.aig` |
| 66 | 2368 | `seed14/hybrid/closing/closing/depth67` | `ex220_depth67.aig` |
| 67 | 2362 | `seed14/hybrid/fusion/fusion/depth67` | `ex220_depth67.aig` |
| 69 | 2356 | `seed14/hybrid/local/local/area69` | `ex220_area69.aig` |
| 70 | 2347 | `seed14/hybrid/local/local/area70` | `ex220_area70.aig` |
| 72 | 2322 | `seed14/hybrid/local/local/area72` | `ex220_area72.aig` |
| 74 | 2256 | `seed14/hybrid/fusion/fusion/area74` | `ex220_area74.aig` |
| 77 | 2235 | `seed14/hybrid/closing/closing/area77` | `ex220_area77.aig` |
| 81 | 2232 | `seed14/hybrid/local/local/area81` | `ex220_area81.aig` |
| 83 | 2228 | `seed14/hybrid/closing/closing/area83` | `ex220_area83.aig` |
| 87 | 2220 | `seed14/hybrid/fusion/fusion/area87` | `ex220_area87.aig` |
| 88 | 2207 | `seed14/hybrid/fusion/fusion/area88` | `ex220_area88.aig` |
| 117 | 2199 | `seed14/hybrid/local/local/area117` | `ex220_area117.aig` |
| 120 | 2193 | `seed14/hybrid/local/local/area121` | `ex220_area121.aig` |
| 122 | 2186 | `seed14/hybrid/local/local/area123` | `ex220_area123.aig` |

### ex221

score 105.44 · VBS depths 54 · covered 54 · front steps 32 · min depth 15 (9592 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9592 | `seed14/hybrid/remap/remap/L15` | `ex221_l15.aig` |
| 16 | 8532 | `seed14/hybrid/fusion/fusion/area16` | `ex221_area16.aig` |
| 17 | 7211 | `seed14/hybrid/fusion/fusion/area17` | `ex221_area17.aig` |
| 18 | 6979 | `seed14/hybrid/closing/closing/area18` | `ex221_area18.aig` |
| 19 | 6959 | `seed14/hybrid/closing/closing/area19` | `ex221_area19.aig` |
| 20 | 6865 | `seed14/hybrid/closing/closing/area20` | `ex221_area20.aig` |
| 21 | 6863 | `seed14/hybrid/closing/closing/area21` | `ex221_area21.aig` |
| 25 | 5975 | `seed14/hybrid/fusion/fusion/area25` | `ex221_area25.aig` |
| 27 | 3798 | `seed13/hybrid/local/local/area27` | `ex221_area27.aig` |
| 28 | 3564 | `seed13/hybrid/divisors/divisors/area28` | `ex221_area28.aig` |
| 30 | 3482 | `seed14/hybrid/fusion/fusion/area30` | `ex221_area30.aig` |
| 31 | 3468 | `seed14/hybrid/divisors/divisors/area31` | `ex221_area31.aig` |
| 32 | 2513 | `seed14/hybrid/fusion/fusion/area32` | `ex221_area32.aig` |
| 34 | 2469 | `seed14/hybrid/fusion/fusion/area34` | `ex221_area34.aig` |
| 35 | 2439 | `seed14/hybrid/fusion/fusion/area35` | `ex221_area35.aig` |
| 36 | 1986 | `seed14/hybrid/divisors/divisors/depth36` | `ex221_depth36.aig` |
| 39 | 1921 | `seed14/hybrid/closing/closing/depth39` | `ex221_depth39.aig` |
| 40 | 1868 | `seed14/hybrid/middle/middle/d40p0` | `ex221_d40p0.aig` |
| 41 | 1747 | `seed13/hybrid/widecare/widecare/d41p0` | `ex221_d41p0.aig` |
| 43 | 1682 | `seed14/hybrid/fusion/fusion/area43` | `ex221_area43.aig` |
| 44 | 1676 | `seed14/hybrid/local/local/area44` | `ex221_area44.aig` |
| 45 | 1669 | `seed14/hybrid/closing/closing/area45` | `ex221_area45.aig` |
| 46 | 1664 | `seed14/hybrid/fusion/fusion/area46` | `ex221_area46.aig` |
| 47 | 1654 | `seed14/hybrid/medium/medium/d47c47r0` | `ex221_d47c47r0.aig` |
| 48 | 1618 | `seed14/hybrid/divisors/divisors/area48` | `ex221_area48.aig` |
| 49 | 1616 | `seed14/hybrid/local/local/area49` | `ex221_area49.aig` |
| 50 | 1606 | `seed14/hybrid/fusion/fusion/area50` | `ex221_area50.aig` |
| 55 | 1599 | `seed14/hybrid/local/local/depth57` | `ex221_depth57.aig` |
| 56 | 1590 | `seed14/hybrid/closing/closing/area56` | `ex221_area56.aig` |
| 57 | 1589 | `seed14/hybrid/fusion/fusion/area58` | `ex221_area58.aig` |
| 58 | 1577 | `seed14/hybrid/closing/closing/area58` | `ex221_area58.aig` |
| 71 | 1568 | `seed14/hybrid/middle/middle/d58p0` | `ex221_d58p0.aig` |

### ex222

score 120.30 · VBS depths 43 · covered 43 · front steps 51 · min depth 16 (13299 AND)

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
| 41 | 6812 | `seed14/hybrid/fusion/fusion/area41` | `ex222_area41.aig` |
| 47 | 5282 | `seed14/hybrid/divisors/divisors/area47` | `ex222_area47.aig` |
| 49 | 5165 | `seed14/hybrid/local/local/area49` | `ex222_area49.aig` |
| 50 | 2914 | `seed14/hybrid/fusion/fusion/area50` | `ex222_area50.aig` |
| 51 | 2893 | `seed14/hybrid/closing/closing/area51` | `ex222_area51.aig` |
| 52 | 2827 | `seed14/hybrid/closing/closing/area52` | `ex222_area52.aig` |
| 53 | 2826 | `seed14/hybrid/fusion/fusion/area53` | `ex222_area53.aig` |
| 54 | 2817 | `seed14/hybrid/fusion/fusion/area54` | `ex222_area54.aig` |
| 56 | 2736 | `seed14/hybrid/local/local/area56` | `ex222_area56.aig` |
| 61 | 2675 | `seed14/hybrid/fusion/fusion/area61` | `ex222_area61.aig` |
| 62 | 2673 | `seed14/hybrid/closing/closing/depth64` | `ex222_depth64.aig` |
| 64 | 2662 | `seed14/hybrid/closing/closing/area64` | `ex222_area64.aig` |
| 65 | 2566 | `seed14/hybrid/local/local/area65` | `ex222_area65.aig` |
| 66 | 2552 | `seed14/hybrid/fusion/fusion/area66` | `ex222_area66.aig` |
| 67 | 2480 | `seed14/hybrid/local/local/area67` | `ex222_area67.aig` |
| 68 | 2463 | `seed14/hybrid/local/local/area68` | `ex222_area68.aig` |
| 69 | 2411 | `seed14/hybrid/closing/closing/area69` | `ex222_area69.aig` |
| 70 | 2398 | `seed14/hybrid/fusion/fusion/area70` | `ex222_area70.aig` |
| 72 | 2376 | `seed14/hybrid/fusion/fusion/area72` | `ex222_area72.aig` |
| 73 | 2371 | `seed14/hybrid/fusion/fusion/area73` | `ex222_area73.aig` |
| 74 | 2346 | `seed14/hybrid/fusion/fusion/area74` | `ex222_area74.aig` |
| 76 | 2333 | `seed14/hybrid/fusion/fusion/area76` | `ex222_area76.aig` |
| 77 | 2331 | `seed14/hybrid/closing/closing/depth79` | `ex222_depth79.aig` |
| 78 | 2322 | `seed14/hybrid/local/local/area78` | `ex222_area78.aig` |
| 79 | 2317 | `seed14/hybrid/closing/closing/area79` | `ex222_area79.aig` |
| 80 | 2309 | `seed14/hybrid/closing/closing/area80` | `ex222_area80.aig` |
| 84 | 2292 | `seed14/hybrid/local/local/area85` | `ex222_area85.aig` |
| 90 | 2283 | `seed14/hybrid/closing/closing/depth91` | `ex222_depth91.aig` |
| 91 | 2282 | `seed14/hybrid/closing/closing/depth96` | `ex222_depth96.aig` |
| 94 | 2278 | `seed14/hybrid/fusion/fusion/depth99` | `ex222_depth99.aig` |
| 96 | 2272 | `seed14/hybrid/fusion/fusion/area96` | `ex222_area96.aig` |
| 97 | 2268 | `seed14/hybrid/fusion/fusion/depth103` | `ex222_depth103.aig` |
| 100 | 2266 | `seed14/hybrid/closing/closing/depth108` | `ex222_depth108.aig` |
| 102 | 2265 | `seed14/hybrid/closing/closing/area102` | `ex222_area102.aig` |
| 103 | 2260 | `seed14/hybrid/local/local/area104` | `ex222_area104.aig` |
| 105 | 2255 | `seed14/hybrid/local/local/area107` | `ex222_area107.aig` |
| 108 | 2242 | `seed14/hybrid/closing/closing/area108` | `ex222_area108.aig` |

### ex223

score 184.73 · VBS depths 37 · covered 37 · front steps 49 · min depth 16 (15597 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15597 | `seed10/hybrid/remap/remap/L16` | `ex223_l16.aig` |
| 17 | 12599 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 11086 | `seed7/gpu/wide/remap/L18/dmin_polish` | `dmin_polish.aig` |
| 19 | 10697 | `seed7/gpu/wide/remap/L18/d19_polish` | `d19_polish.aig` |
| 20 | 10493 | `fam/gpu3/gpu3/L0/dmin_polish` | `dmin_polish.aig` |
| 21 | 10452 | `fam/gpu3/gpu3/L1/d21_polish` | `d21_polish.aig` |
| 24 | 10436 | `fam/gpu3/gpu3/L1/d24_polish` | `d24_polish.aig` |
| 27 | 2731 | `seed14/hybrid/fusion/fusion/area27` | `ex223_area27.aig` |
| 28 | 2647 | `seed14/hybrid/fusion/fusion/area28` | `ex223_area28.aig` |
| 29 | 2636 | `seed14/hybrid/closing/closing/area29` | `ex223_area29.aig` |
| 30 | 2624 | `seed14/hybrid/closing/closing/area30` | `ex223_area30.aig` |
| 31 | 2616 | `seed14/hybrid/fusion/fusion/area31` | `ex223_area31.aig` |
| 33 | 2542 | `seed14/hybrid/medium/medium/d33c33r0` | `ex223_d33c33r0.aig` |
| 34 | 2212 | `seed14/hybrid/local/local/depth34` | `ex223_depth34.aig` |
| 35 | 2134 | `seed14/hybrid/closing/closing/depth35` | `ex223_depth35.aig` |
| 36 | 2083 | `seed14/hybrid/local/local/area36` | `ex223_area36.aig` |
| 37 | 1990 | `seed14/hybrid/local/local/area37` | `ex223_area37.aig` |
| 38 | 1977 | `seed14/hybrid/closing/closing/area38` | `ex223_area38.aig` |
| 39 | 1966 | `seed14/hybrid/closing/closing/area39` | `ex223_area39.aig` |
| 40 | 1915 | `seed14/hybrid/closing/closing/area40` | `ex223_area40.aig` |
| 41 | 1879 | `seed14/hybrid/fusion/fusion/area41` | `ex223_area41.aig` |
| 42 | 1873 | `seed14/hybrid/fusion/fusion/area42` | `ex223_area42.aig` |
| 43 | 1861 | `seed14/hybrid/closing/closing/area43` | `ex223_area43.aig` |
| 44 | 1836 | `seed14/hybrid/middle/middle/d42p0` | `ex223_d42p0.aig` |
| 45 | 1734 | `seed14/hybrid/fusion/fusion/area45` | `ex223_area45.aig` |
| 47 | 1709 | `seed14/hybrid/closing/closing/area47` | `ex223_area47.aig` |
| 48 | 1688 | `seed14/hybrid/fusion/fusion/area48` | `ex223_area48.aig` |
| 49 | 1670 | `seed14/hybrid/divisors/divisors/area49` | `ex223_area49.aig` |
| 50 | 1666 | `seed13/hybrid/divisors/divisors/area50` | `ex223_area50.aig` |
| 51 | 1643 | `seed14/hybrid/fusion/fusion/depth52` | `ex223_depth52.aig` |
| 52 | 1639 | `seed14/hybrid/local/local/area52` | `ex223_area52.aig` |
| 53 | 1617 | `seed14/hybrid/local/local/area53` | `ex223_area53.aig` |
| 54 | 1611 | `seed14/hybrid/closing/closing/area54` | `ex223_area54.aig` |
| 55 | 1601 | `seed14/hybrid/closing/closing/area55` | `ex223_area55.aig` |
| 57 | 1596 | `seed14/hybrid/local/local/area57` | `ex223_area57.aig` |
| 60 | 1585 | `seed14/hybrid/closing/closing/depth62` | `ex223_depth62.aig` |
| 61 | 1583 | `seed14/hybrid/closing/closing/area62` | `ex223_area62.aig` |
| 65 | 1582 | `seed14/hybrid/local/local/area67` | `ex223_area67.aig` |
| 69 | 1578 | `seed14/hybrid/local/local/area70` | `ex223_area70.aig` |
| 71 | 1566 | `seed14/hybrid/middle/middle/d56p0` | `ex223_d56p0.aig` |
| 74 | 1547 | `seed14/hybrid/closing/closing/area74` | `ex223_area74.aig` |
| 76 | 1545 | `seed14/hybrid/fusion/fusion/area77` | `ex223_area77.aig` |
| 79 | 1531 | `seed14/hybrid/fusion/fusion/depth82` | `ex223_depth82.aig` |
| 80 | 1530 | `seed14/hybrid/closing/closing/depth83` | `ex223_depth83.aig` |
| 83 | 1524 | `seed14/hybrid/fusion/fusion/area84` | `ex223_area84.aig` |
| 91 | 1522 | `seed14/hybrid/expand/expand/d76p0` | `ex223_d76p0.aig` |
| 95 | 1519 | `seed14/hybrid/middle/middle/d81p0` | `ex223_d81p0.aig` |
| 96 | 1511 | `seed14/hybrid/expand/expand/d81p0` | `ex223_d81p0.aig` |
| 98 | 1505 | `seed14/hybrid/expand/expand/d83p0` | `ex223_d83p0.aig` |

### ex224

score 113.62 · VBS depths 29 · covered 29 · front steps 17 · min depth 15 (8405 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8405 | `seed13/hybrid/local/local/area15` | `ex224_area15.aig` |
| 16 | 5459 | `seed14/hybrid/fusion/fusion/area16` | `ex224_area16.aig` |
| 17 | 5414 | `seed14/hybrid/divisors/divisors/area17` | `ex224_area17.aig` |
| 19 | 3832 | `seed14/hybrid/divisors/divisors/area19` | `ex224_area19.aig` |
| 20 | 3812 | `seed14/hybrid/local/local/area20` | `ex224_area20.aig` |
| 22 | 3036 | `seed14/hybrid/closing/closing/area22` | `ex224_area22.aig` |
| 23 | 3032 | `seed14/hybrid/closing/closing/area23` | `ex224_area23.aig` |
| 24 | 2171 | `seed14/hybrid/closing/closing/area24` | `ex224_area24.aig` |
| 26 | 2142 | `seed14/hybrid/closing/closing/area26` | `ex224_area26.aig` |
| 28 | 2129 | `seed14/hybrid/closing/closing/area28` | `ex224_area28.aig` |
| 29 | 2127 | `seed14/hybrid/closing/closing/area29` | `ex224_area29.aig` |
| 30 | 2119 | `seed14/hybrid/closing/closing/area30` | `ex224_area30.aig` |
| 31 | 2117 | `seed14/hybrid/closing/closing/area31` | `ex224_area31.aig` |
| 33 | 2112 | `seed14/hybrid/closing/closing/depth35` | `ex224_depth35.aig` |
| 35 | 2107 | `seed14/hybrid/closing/closing/area35` | `ex224_area35.aig` |
| 38 | 2104 | `seed14/hybrid/closing/closing/area39` | `ex224_area39.aig` |
| 41 | 2090 | `seed14/hybrid/closing/closing/area41` | `ex224_area41.aig` |

### ex225

score 144.78 · VBS depths 37 · covered 37 · front steps 47 · min depth 16 (15709 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 15709 | `seed9/hybrid/cone-beam/cone-beam/w20-l16` | `ex225_beam20_l16.aig` |
| 17 | 13548 | `seed8/gpu/cone-beam/cone-beam/w20-l17/dmin_polish` | `dmin_polish.aig` |
| 18 | 13546 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d18_polish` | `d18_polish.aig` |
| 22 | 13527 | `seed8/gpu/cone-beam/cone-beam/w20-l17/d33_polish` | `d33_polish.aig` |
| 28 | 4419 | `seed14/hybrid/divisors/divisors/area28` | `ex225_area28.aig` |
| 29 | 2610 | `seed14/hybrid/fusion/fusion/area29` | `ex225_area29.aig` |
| 31 | 2575 | `seed14/hybrid/fusion/fusion/area31` | `ex225_area31.aig` |
| 32 | 2485 | `seed14/hybrid/closing/closing/area32` | `ex225_area32.aig` |
| 33 | 2477 | `seed14/hybrid/closing/closing/area33` | `ex225_area33.aig` |
| 34 | 2461 | `seed14/hybrid/local/local/area34` | `ex225_area34.aig` |
| 35 | 2429 | `seed14/hybrid/fusion/fusion/area35` | `ex225_area35.aig` |
| 36 | 2002 | `seed14/hybrid/local/local/area36` | `ex225_area36.aig` |
| 37 | 1972 | `seed14/hybrid/fusion/fusion/area37` | `ex225_area37.aig` |
| 38 | 1959 | `seed14/hybrid/local/local/area38` | `ex225_area38.aig` |
| 39 | 1927 | `seed14/hybrid/local/local/area39` | `ex225_area39.aig` |
| 40 | 1850 | `seed14/hybrid/local/local/area40` | `ex225_area40.aig` |
| 41 | 1798 | `seed14/hybrid/local/local/area41` | `ex225_area41.aig` |
| 42 | 1751 | `seed14/hybrid/local/local/area42` | `ex225_area42.aig` |
| 43 | 1731 | `seed14/hybrid/local/local/area43` | `ex225_area43.aig` |
| 44 | 1695 | `seed14/hybrid/local/local/area44` | `ex225_area44.aig` |
| 46 | 1664 | `seed14/hybrid/fusion/fusion/area46` | `ex225_area46.aig` |
| 47 | 1631 | `seed14/hybrid/divisors/divisors/area47` | `ex225_area47.aig` |
| 48 | 1612 | `seed14/hybrid/local/local/area48` | `ex225_area48.aig` |
| 49 | 1597 | `seed14/hybrid/fusion/fusion/area49` | `ex225_area49.aig` |
| 50 | 1592 | `seed14/hybrid/closing/closing/area50` | `ex225_area50.aig` |
| 51 | 1588 | `seed14/hybrid/closing/closing/area51` | `ex225_area51.aig` |
| 52 | 1584 | `seed14/hybrid/closing/closing/area52` | `ex225_area52.aig` |
| 53 | 1574 | `seed14/hybrid/fusion/fusion/area53` | `ex225_area53.aig` |
| 54 | 1570 | `seed14/hybrid/fusion/fusion/area54` | `ex225_area54.aig` |
| 56 | 1569 | `seed14/hybrid/fusion/fusion/area56` | `ex225_area56.aig` |
| 57 | 1557 | `seed13/hybrid/finalmix/finalmix/area57` | `ex225_area57.aig` |
| 61 | 1549 | `seed14/hybrid/closing/closing/depth61` | `ex225_depth61.aig` |
| 64 | 1545 | `seed14/hybrid/local/local/area65` | `ex225_area65.aig` |
| 69 | 1537 | `seed14/hybrid/local/local/area69` | `ex225_area69.aig` |
| 74 | 1528 | `seed14/hybrid/fusion/fusion/area74` | `ex225_area74.aig` |
| 75 | 1524 | `seed14/hybrid/local/local/area75` | `ex225_area75.aig` |
| 76 | 1518 | `seed14/hybrid/closing/closing/area76` | `ex225_area76.aig` |
| 77 | 1517 | `seed14/hybrid/fusion/fusion/area77` | `ex225_area77.aig` |
| 78 | 1516 | `seed14/hybrid/fusion/fusion/area78` | `ex225_area78.aig` |
| 81 | 1513 | `seed14/hybrid/local/local/area81` | `ex225_area81.aig` |
| 83 | 1508 | `seed14/hybrid/local/local/area84` | `ex225_area84.aig` |
| 84 | 1501 | `seed14/hybrid/expand/expand/d69p0` | `ex225_d69p0.aig` |
| 89 | 1497 | `seed14/hybrid/closing/closing/depth90` | `ex225_depth90.aig` |
| 90 | 1493 | `seed14/hybrid/expand/expand/d75p0` | `ex225_d75p0.aig` |
| 91 | 1490 | `seed14/hybrid/expand/expand/d77p0` | `ex225_d77p0.aig` |
| 104 | 1489 | `seed14/hybrid/expand/expand/d89p0` | `ex225_d89p0.aig` |
| 105 | 1486 | `seed14/hybrid/expand/expand/d90p0` | `ex225_d90p0.aig` |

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
| 28 | 32661 | `seed14/hybrid/remap/remap/L28` | `ex226_l28.aig` |
| 29 | 32650 | `seed14/hybrid/remap/remap/L29` | `ex226_l29.aig` |
| 30 | 32641 | `seed14/hybrid/remap/remap/L30` | `ex226_l30.aig` |
| 48 | 21313 | `seed10/seed/direct/direct/three` | `ex226-direct-three.aig` |
| 56 | 17436 | `seed10/abc/steps/steps/four+abc` | `ex226-steps-four.abc.aig` |
| 59 | 11139 | `seed10/seed/steer/steer/fast` | `ex226-steer-fast.aig` |
| 61 | 10585 | `seed10/seed/steer/steer/flat` | `ex226-steer-flat.aig` |
| 65 | 5453 | `seed14/hybrid/local/local/area65` | `ex226_area65.aig` |
| 76 | 5246 | `seed14/hybrid/local/local/area76` | `ex226_area76.aig` |
| 77 | 5189 | `seed14/hybrid/fusion/fusion/area77` | `ex226_area77.aig` |
| 78 | 5180 | `seed14/hybrid/closing/closing/area78` | `ex226_area78.aig` |
| 80 | 5175 | `seed14/hybrid/closing/closing/area80` | `ex226_area80.aig` |
| 82 | 5164 | `seed14/hybrid/divisors/divisors/area82` | `ex226_area82.aig` |
| 83 | 5144 | `seed14/hybrid/closing/closing/area83` | `ex226_area83.aig` |
| 87 | 4796 | `seed14/hybrid/closing/closing/area87` | `ex226_area87.aig` |
| 88 | 4777 | `seed14/hybrid/closing/closing/area88` | `ex226_area88.aig` |
| 89 | 4773 | `seed13/hybrid/finalmix/finalmix/area89` | `ex226_area89.aig` |
| 90 | 4746 | `seed14/hybrid/refine/refine/p1slack90` | `ex226_slack90.aig` |
| 94 | 4732 | `seed13/hybrid/divisors/divisors/area94` | `ex226_area94.aig` |
| 98 | 4723 | `seed13/hybrid/divisors/divisors/area99` | `ex226_area99.aig` |

### ex227

score 157.53 · VBS depths 51 · covered 51 · front steps 27 · min depth 16 (41635 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 41635 | `seed9/gpu/lut4/lut4/compact/dmin_polish` | `dmin_polish.aig` |
| 17 | 41377 | `seed9/gpu/lut4/lut4/compact/d17_polish` | `d17_polish.aig` |
| 19 | 39974 | `seed7/gpu/wide/remap/L19/dmin_polish` | `dmin_polish.aig` |
| 20 | 39626 | `seed7/gpu/wide/remap/L19/d20_polish` | `d20_polish.aig` |
| 22 | 39399 | `gpu-smooth-plus/L28/dmin_polish` | `dmin_polish.aig` |
| 24 | 39219 | `seed13/hybrid/remap/remap/L24` | `ex227_l24.aig` |
| 25 | 39162 | `seed14/hybrid/remap/remap/L25` | `ex227_l25.aig` |
| 48 | 29478 | `seed10/seed/direct/direct/three` | `ex227-direct-three.aig` |
| 53 | 27702 | `seed10/seed/steps/steps/four` | `ex227-steps-four.aig` |
| 55 | 22552 | `seed10/abc/steps/steps/four+abc` | `ex227-steps-four.abc.aig` |
| 59 | 13000 | `seed10/seed/steer/steer/fast` | `ex227-steer-fast.aig` |
| 62 | 11885 | `seed10/seed/steer/steer/flat` | `ex227-steer-flat.aig` |
| 66 | 10301 | `seed10/abc/steer/steer/flat+abc` | `ex227-steer-flat.abc.aig` |
| 67 | 6525 | `seed14/hybrid/local/local/area67` | `ex227_area67.aig` |
| 72 | 6507 | `seed14/hybrid/divisors/divisors/area72` | `ex227_area72.aig` |
| 73 | 6487 | `seed14/hybrid/divisors/divisors/area73` | `ex227_area73.aig` |
| 74 | 6462 | `seed14/hybrid/local/local/area74` | `ex227_area74.aig` |
| 75 | 6444 | `seed14/hybrid/divisors/divisors/area75` | `ex227_area75.aig` |
| 79 | 6273 | `seed14/hybrid/local/local/area79` | `ex227_area79.aig` |
| 80 | 6255 | `seed14/hybrid/local/local/area80` | `ex227_area80.aig` |
| 81 | 6246 | `seed14/hybrid/local/local/area81` | `ex227_area81.aig` |
| 82 | 6236 | `seed14/hybrid/local/local/area82` | `ex227_area82.aig` |
| 86 | 6229 | `seed14/hybrid/divisors/divisors/area86` | `ex227_area86.aig` |
| 91 | 6193 | `seed14/hybrid/local/local/area91` | `ex227_area91.aig` |
| 92 | 6185 | `seed14/hybrid/divisors/divisors/area92` | `ex227_area92.aig` |
| 108 | 6157 | `seed14/hybrid/divisors/divisors/area108` | `ex227_area108.aig` |
| 109 | 6132 | `seed14/hybrid/divisors/divisors/area109` | `ex227_area109.aig` |

### ex228

score 108.71 · VBS depths 21 · covered 21 · front steps 21 · min depth 14 (7145 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 7145 | `seed14/hybrid/closing/closing/area14` | `ex228_area14.aig` |
| 15 | 7077 | `seed14/hybrid/closing/closing/area15` | `ex228_area15.aig` |
| 16 | 7050 | `seed14/hybrid/closing/closing/area16` | `ex228_area16.aig` |
| 17 | 7033 | `seed14/hybrid/closing/closing/area17` | `ex228_area17.aig` |
| 21 | 5332 | `seed14/hybrid/remap/remap/L21` | `ex228_l21.aig` |
| 22 | 4999 | `seed14/hybrid/closing/closing/area22` | `ex228_area22.aig` |
| 23 | 4954 | `seed14/hybrid/fusion/fusion/area23` | `ex228_area23.aig` |
| 24 | 4640 | `seed14/hybrid/closing/closing/depth24` | `ex228_depth24.aig` |
| 25 | 4477 | `seed14/hybrid/fusion/fusion/area25` | `ex228_area25.aig` |
| 26 | 4467 | `seed14/hybrid/closing/closing/area26` | `ex228_area26.aig` |
| 27 | 4425 | `seed14/hybrid/fusion/fusion/area27` | `ex228_area27.aig` |
| 28 | 4409 | `seed14/hybrid/fusion/fusion/area28` | `ex228_area28.aig` |
| 30 | 3564 | `seed13/hybrid/local/local/area30` | `ex228_area30.aig` |
| 31 | 3492 | `seed13/hybrid/divisors/divisors/area31` | `ex228_area31.aig` |
| 32 | 3422 | `seed13/hybrid/divisors/divisors/area32` | `ex228_area32.aig` |
| 33 | 3352 | `seed13/hybrid/divisors/divisors/area33` | `ex228_area33.aig` |
| 34 | 3337 | `seed14/hybrid/closing/closing/area34` | `ex228_area34.aig` |
| 35 | 3334 | `seed14/hybrid/closing/closing/area35` | `ex228_area35.aig` |
| 37 | 3306 | `seed14/hybrid/closing/closing/area37` | `ex228_area37.aig` |
| 40 | 3282 | `seed14/hybrid/closing/closing/area40` | `ex228_area40.aig` |
| 41 | 3273 | `seed14/hybrid/closing/closing/area41` | `ex228_area41.aig` |

### ex229

score 104.43 · VBS depths 23 · covered 23 · front steps 28 · min depth 14 (3909 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 3909 | `seed14/hybrid/local/local/area14` | `ex229_area14.aig` |
| 15 | 3857 | `seed14/hybrid/local/local/area15` | `ex229_area15.aig` |
| 21 | 2524 | `seed14/hybrid/closing/closing/area21` | `ex229_area21.aig` |
| 22 | 2510 | `seed14/hybrid/closing/closing/area22` | `ex229_area22.aig` |
| 23 | 2478 | `seed14/hybrid/divisors/divisors/area23` | `ex229_area23.aig` |
| 24 | 2469 | `seed14/hybrid/closing/closing/area24` | `ex229_area24.aig` |
| 25 | 2462 | `seed14/hybrid/local/local/area25` | `ex229_area25.aig` |
| 26 | 2338 | `seed14/hybrid/local/local/area26` | `ex229_area26.aig` |
| 27 | 1919 | `seed14/hybrid/local/local/area27` | `ex229_area27.aig` |
| 28 | 1909 | `seed14/hybrid/closing/closing/depth28` | `ex229_depth28.aig` |
| 29 | 1851 | `seed14/hybrid/closing/closing/area29` | `ex229_area29.aig` |
| 30 | 1823 | `seed14/hybrid/fusion/fusion/area30` | `ex229_area30.aig` |
| 31 | 1810 | `seed14/hybrid/local/local/area31` | `ex229_area31.aig` |
| 32 | 1785 | `seed14/hybrid/local/local/area32` | `ex229_area32.aig` |
| 33 | 1753 | `seed14/hybrid/local/local/area33` | `ex229_area33.aig` |
| 34 | 1662 | `seed13/hybrid/local/local/area34` | `ex229_area34.aig` |
| 35 | 1622 | `seed14/hybrid/local/local/area35` | `ex229_area35.aig` |
| 36 | 1574 | `seed13/hybrid/finalmix/finalmix/area36` | `ex229_area36.aig` |
| 37 | 1569 | `seed14/hybrid/local/local/area37` | `ex229_area37.aig` |
| 40 | 1555 | `seed14/hybrid/local/local/area40` | `ex229_area40.aig` |
| 41 | 1542 | `seed13/hybrid/refine/refine/p2c15` | `ex229_care15.aig` |
| 44 | 1540 | `seed14/hybrid/fusion/fusion/area44` | `ex229_area44.aig` |
| 46 | 1534 | `seed14/hybrid/relax/relax/d41c46r0` | `ex229_d41c46r0.aig` |
| 49 | 1513 | `seed14/hybrid/fusion/fusion/depth50` | `ex229_depth50.aig` |
| 50 | 1511 | `seed14/hybrid/closing/closing/area50` | `ex229_area50.aig` |
| 51 | 1509 | `seed14/hybrid/local/local/area54` | `ex229_area54.aig` |
| 56 | 1494 | `seed14/hybrid/expand/expand/d41p0` | `ex229_d41p0.aig` |
| 64 | 1482 | `seed14/hybrid/expand/expand/d49p0` | `ex229_d49p0.aig` |

### ex230

score 123.88 · VBS depths 17 · covered 17 · front steps 24 · min depth 15 (8695 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 8695 | `seed14/hybrid/fusion/fusion/area15` | `ex230_area15.aig` |
| 16 | 8641 | `seed14/hybrid/fusion/fusion/area16` | `ex230_area16.aig` |
| 17 | 7426 | `seed14/hybrid/fusion/fusion/area17` | `ex230_area17.aig` |
| 18 | 7183 | `seed14/hybrid/fusion/fusion/area18` | `ex230_area18.aig` |
| 19 | 7078 | `seed14/hybrid/fusion/fusion/area19` | `ex230_area19.aig` |
| 20 | 7026 | `seed14/hybrid/local/local/area20` | `ex230_area20.aig` |
| 24 | 6967 | `seed14/hybrid/closing/closing/area24` | `ex230_area24.aig` |
| 25 | 5888 | `seed12/gpu/OddStep/OddStep/d2h2+abc/dmin_polish` | `dmin_polish.aig` |
| 26 | 5625 | `seed14/hybrid/closing/closing/area26` | `ex230_area26.aig` |
| 27 | 5591 | `seed14/hybrid/fusion/fusion/area27` | `ex230_area27.aig` |
| 28 | 5584 | `seed14/hybrid/fusion/fusion/area28` | `ex230_area28.aig` |
| 29 | 5275 | `seed14/hybrid/local/local/area29` | `ex230_area29.aig` |
| 30 | 5243 | `seed14/hybrid/fusion/fusion/area30` | `ex230_area30.aig` |
| 33 | 4487 | `seed14/hybrid/refine/refine/p0slack33` | `ex230_slack33.aig` |
| 34 | 4396 | `seed13/hybrid/local/local/area34` | `ex230_area34.aig` |
| 36 | 3984 | `seed14/hybrid/divisors/divisors/area36` | `ex230_area36.aig` |
| 37 | 3419 | `seed14/hybrid/divisors/divisors/area37` | `ex230_area37.aig` |
| 39 | 3381 | `seed14/hybrid/divisors/divisors/area39` | `ex230_area39.aig` |
| 40 | 3347 | `seed14/hybrid/fusion/fusion/area40` | `ex230_area40.aig` |
| 41 | 3336 | `seed14/hybrid/local/local/area41` | `ex230_area41.aig` |
| 42 | 3310 | `seed14/hybrid/refine/refine/p0slack42` | `ex230_slack42.aig` |
| 44 | 3287 | `seed14/hybrid/closing/closing/area44` | `ex230_area44.aig` |
| 45 | 3272 | `seed14/hybrid/closing/closing/area45` | `ex230_area45.aig` |
| 47 | 3252 | `seed14/hybrid/fusion/fusion/area47` | `ex230_area47.aig` |

### ex231

score 128.56 · VBS depths 9 · covered 9 · front steps 28 · min depth 12 (1057 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1057 | `seed14/hybrid/closing/closing/area12` | `ex231_area12.aig` |
| 13 | 1038 | `seed14/hybrid/closing/closing/area13` | `ex231_area13.aig` |
| 14 | 1017 | `seed14/hybrid/closing/closing/area14` | `ex231_area14.aig` |
| 15 | 847 | `seed14/hybrid/closing/closing/area15` | `ex231_area15.aig` |
| 16 | 818 | `seed14/hybrid/expand/expand/d16p2` | `ex231_d16p2.aig` |
| 17 | 725 | `seed14/hybrid/retry/retry/d17p2` | `ex231_d17p2.aig` |
| 18 | 653 | `seed14/hybrid/retry/retry/d18p0` | `ex231_d18p0.aig` |
| 19 | 636 | `seed14/hybrid/retry/retry/d19p0` | `ex231_d19p0.aig` |
| 20 | 613 | `seed14/hybrid/closing/closing/area20` | `ex231_area20.aig` |
| 21 | 597 | `seed14/hybrid/retry/retry/d21p0` | `ex231_d21p0.aig` |
| 22 | 591 | `seed14/hybrid/retry/retry/d20p2` | `ex231_d20p2.aig` |
| 23 | 587 | `seed14/hybrid/retry/retry/d21p2` | `ex231_d21p2.aig` |
| 27 | 583 | `seed14/hybrid/retry/retry/d27p4` | `ex231_d27p4.aig` |
| 28 | 575 | `seed14/hybrid/retry/retry/d28p0` | `ex231_d28p0.aig` |
| 29 | 558 | `seed14/hybrid/retry/retry/d29p0` | `ex231_d29p0.aig` |
| 30 | 552 | `seed14/hybrid/retry/retry/d30p0` | `ex231_d30p0.aig` |
| 31 | 549 | `seed14/hybrid/closing/closing/area31` | `ex231_area31.aig` |
| 32 | 542 | `seed14/hybrid/retry/retry/d32p0` | `ex231_d32p0.aig` |
| 33 | 540 | `seed14/hybrid/retry/retry/d32p1` | `ex231_d32p1.aig` |
| 35 | 538 | `seed14/hybrid/closing/closing/area36` | `ex231_area36.aig` |
| 36 | 536 | `seed14/hybrid/retry/retry/d35p1` | `ex231_d35p1.aig` |
| 38 | 535 | `seed14/hybrid/retry/retry/d35p3` | `ex231_d35p3.aig` |
| 41 | 532 | `seed14/hybrid/closing/closing/area42` | `ex231_area42.aig` |
| 44 | 529 | `seed14/hybrid/retry/retry/d41p3` | `ex231_d41p3.aig` |
| 45 | 528 | `seed14/hybrid/closing/closing/area47` | `ex231_area47.aig` |
| 46 | 527 | `seed14/hybrid/closing/closing/area48` | `ex231_area48.aig` |
| 48 | 526 | `seed14/hybrid/retry/retry/d48p0` | `ex231_d48p0.aig` |
| 61 | 524 | `seed14/hybrid/retry/retry/d62p2` | `ex231_d62p2.aig` |

### ex232

score 112.21 · VBS depths 19 · covered 19 · front steps 18 · min depth 12 (1148 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1148 | `seed14/hybrid/closing/closing/area12` | `ex232_area12.aig` |
| 13 | 1105 | `seed14/hybrid/expand/expand/d13p0` | `ex232_d13p0.aig` |
| 14 | 1099 | `seed14/hybrid/expand/expand/d13p1` | `ex232_d13p1.aig` |
| 16 | 719 | `seed14/hybrid/retry/retry/d16p0` | `ex232_d16p0.aig` |
| 17 | 701 | `seed14/hybrid/retry/retry/d16p1` | `ex232_d16p1.aig` |
| 18 | 691 | `seed14/hybrid/retry/retry/d18p0` | `ex232_d18p0.aig` |
| 19 | 666 | `seed14/hybrid/retry/retry/d19p2` | `ex232_d19p2.aig` |
| 20 | 461 | `seed14/hybrid/retry/retry/d20p4` | `ex232_d20p4.aig` |
| 21 | 443 | `seed14/hybrid/retry/retry/d21p0` | `ex232_d21p0.aig` |
| 22 | 376 | `seed14/hybrid/sprint/sprint/d22p0` | `ex232_d22p0.aig` |
| 23 | 375 | `seed14/hybrid/retry/retry/d22p1` | `ex232_d22p1.aig` |
| 24 | 371 | `seed14/hybrid/sprint/sprint/d22p5` | `ex232_d22p5.aig` |
| 26 | 367 | `seed14/hybrid/closing/closing/depth27` | `ex232_depth27.aig` |
| 27 | 363 | `seed14/hybrid/sprint/sprint/d27p0` | `ex232_d27p0.aig` |
| 29 | 362 | `seed14/hybrid/retry/retry/d27p2` | `ex232_d27p2.aig` |
| 31 | 361 | `seed14/hybrid/retry/retry/d29p2` | `ex232_d29p2.aig` |
| 32 | 358 | `seed14/hybrid/sprint/sprint/d32p0` | `ex232_d32p0.aig` |
| 34 | 357 | `seed14/hybrid/sprint/sprint/d32p5` | `ex232_d32p5.aig` |

### ex233

score 107.84 · VBS depths 37 · covered 37 · front steps 49 · min depth 13 (1362 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1362 | `seed14/hybrid/expand/expand/d13p0` | `ex233_d13p0.aig` |
| 14 | 1328 | `seed14/hybrid/expand/expand/d14p0` | `ex233_d14p0.aig` |
| 15 | 1321 | `seed14/hybrid/expand/expand/d15p1` | `ex233_d15p1.aig` |
| 16 | 760 | `seed14/hybrid/middle/middle/d16p0` | `ex233_d16p0.aig` |
| 17 | 735 | `seed14/hybrid/retry/retry/d17p0` | `ex233_d17p0.aig` |
| 18 | 728 | `seed14/hybrid/retry/retry/d17p1` | `ex233_d17p1.aig` |
| 19 | 715 | `seed14/hybrid/retry/retry/d19p0` | `ex233_d19p0.aig` |
| 20 | 702 | `seed14/hybrid/retry/retry/d20p0` | `ex233_d20p0.aig` |
| 21 | 694 | `seed14/hybrid/retry/retry/d20p1` | `ex233_d20p1.aig` |
| 22 | 690 | `seed14/hybrid/retry/retry/d20p2` | `ex233_d20p2.aig` |
| 24 | 685 | `seed14/hybrid/retry/retry/d24p0` | `ex233_d24p0.aig` |
| 25 | 679 | `seed14/hybrid/retry/retry/d23p2` | `ex233_d23p2.aig` |
| 29 | 676 | `seed14/hybrid/retry/retry/d29p0` | `ex233_d29p0.aig` |
| 30 | 674 | `seed14/hybrid/retry/retry/d29p1` | `ex233_d29p1.aig` |
| 31 | 669 | `seed14/hybrid/retry/retry/d29p2` | `ex233_d29p2.aig` |
| 32 | 666 | `seed14/hybrid/retry/retry/d30p2` | `ex233_d30p2.aig` |
| 36 | 656 | `seed14/hybrid/closing/closing/area38` | `ex233_area38.aig` |
| 37 | 653 | `seed14/hybrid/retry/retry/d37p0` | `ex233_d37p0.aig` |
| 39 | 651 | `seed14/hybrid/retry/retry/d37p2` | `ex233_d37p2.aig` |
| 43 | 650 | `seed14/hybrid/retry/retry/d43p0` | `ex233_d43p0.aig` |
| 44 | 648 | `seed14/hybrid/retry/retry/d43p2` | `ex233_d43p2.aig` |
| 75 | 551 | `seed14/hybrid/retry/retry/d75p0` | `ex233_d75p0.aig` |
| 76 | 550 | `seed14/hybrid/retry/retry/d75p1` | `ex233_d75p1.aig` |
| 77 | 547 | `seed14/hybrid/retry/retry/d76p1` | `ex233_d76p1.aig` |
| 78 | 535 | `seed14/hybrid/retry/retry/d78p4` | `ex233_d78p4.aig` |
| 79 | 534 | `seed14/hybrid/retry/retry/d78p1` | `ex233_d78p1.aig` |
| 80 | 529 | `seed14/hybrid/retry/retry/d80p0` | `ex233_d80p0.aig` |
| 81 | 524 | `seed14/hybrid/retry/retry/d80p1` | `ex233_d80p1.aig` |
| 82 | 519 | `seed14/hybrid/retry/retry/d80p2` | `ex233_d80p2.aig` |
| 83 | 518 | `seed14/hybrid/retry/retry/d80p3` | `ex233_d80p3.aig` |
| 84 | 513 | `seed14/hybrid/sprint/sprint/d84p0` | `ex233_d84p0.aig` |
| 85 | 508 | `seed14/hybrid/sprint/sprint/d85p0` | `ex233_d85p0.aig` |
| 86 | 505 | `seed14/hybrid/sprint/sprint/d86p4` | `ex233_d86p4.aig` |
| 87 | 504 | `seed14/hybrid/sprint/sprint/d85p2` | `ex233_d85p2.aig` |
| 88 | 502 | `seed14/hybrid/sprint/sprint/d86p2` | `ex233_d86p2.aig` |
| 89 | 501 | `seed14/hybrid/sprint/sprint/d86p3` | `ex233_d86p3.aig` |
| 94 | 499 | `seed14/hybrid/sprint/sprint/d91p3` | `ex233_d91p3.aig` |
| 95 | 497 | `seed14/hybrid/sprint/sprint/d95p0` | `ex233_d95p0.aig` |
| 97 | 493 | `seed14/hybrid/sprint/sprint/d97p4` | `ex233_d97p4.aig` |
| 98 | 488 | `seed14/hybrid/sprint/sprint/d98p0` | `ex233_d98p0.aig` |
| 99 | 485 | `seed14/hybrid/retry/retry/d97p2` | `ex233_d97p2.aig` |
| 100 | 483 | `seed14/hybrid/sprint/sprint/d100p0` | `ex233_d100p0.aig` |
| 101 | 479 | `seed14/hybrid/sprint/sprint/d100p1` | `ex233_d100p1.aig` |
| 103 | 478 | `seed14/hybrid/sprint/sprint/d100p3` | `ex233_d100p3.aig` |
| 104 | 476 | `seed14/hybrid/retry/retry/d102p2` | `ex233_d102p2.aig` |
| 105 | 475 | `seed14/hybrid/retry/retry/d102p3` | `ex233_d102p3.aig` |
| 108 | 474 | `seed14/hybrid/sprint/sprint/d109p4` | `ex233_d109p4.aig` |
| 109 | 473 | `seed14/hybrid/sprint/sprint/d109p1` | `ex233_d109p1.aig` |
| 113 | 472 | `seed14/hybrid/sprint/sprint/d114p0` | `ex233_d114p0.aig` |

### ex234

score 99.05 · VBS depths 20 · covered 20 · front steps 28 · min depth 12 (1204 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1204 | `seed14/hybrid/closing/closing/area12` | `ex234_area12.aig` |
| 13 | 1181 | `seed14/hybrid/middle/middle/d13p0` | `ex234_d13p0.aig` |
| 14 | 1171 | `seed14/hybrid/closing/closing/area14` | `ex234_area14.aig` |
| 16 | 1168 | `seed14/hybrid/closing/closing/area16` | `ex234_area16.aig` |
| 17 | 1163 | `seed14/hybrid/closing/closing/area17` | `ex234_area17.aig` |
| 18 | 995 | `seed14/hybrid/expand/expand/d18p1` | `ex234_d18p1.aig` |
| 19 | 935 | `seed14/hybrid/expand/expand/d19p0` | `ex234_d19p0.aig` |
| 20 | 925 | `seed14/hybrid/closing/closing/area20` | `ex234_area20.aig` |
| 21 | 914 | `seed14/hybrid/closing/closing/area21` | `ex234_area21.aig` |
| 22 | 863 | `seed14/hybrid/expand/expand/d22p0` | `ex234_d22p0.aig` |
| 23 | 860 | `seed14/hybrid/expand/expand/d23p0` | `ex234_d23p0.aig` |
| 24 | 832 | `seed14/hybrid/expand/expand/d24p2` | `ex234_d24p2.aig` |
| 25 | 748 | `seed14/hybrid/retry/retry/d25p0` | `ex234_d25p0.aig` |
| 26 | 722 | `seed14/hybrid/retry/retry/d26p0` | `ex234_d26p0.aig` |
| 27 | 711 | `seed14/hybrid/retry/retry/d27p0` | `ex234_d27p0.aig` |
| 28 | 694 | `seed14/hybrid/retry/retry/d28p0` | `ex234_d28p0.aig` |
| 29 | 679 | `seed14/hybrid/closing/closing/area29` | `ex234_area29.aig` |
| 30 | 665 | `seed14/hybrid/retry/retry/d30p0` | `ex234_d30p0.aig` |
| 31 | 659 | `seed14/hybrid/closing/closing/area31` | `ex234_area31.aig` |
| 33 | 653 | `seed14/hybrid/retry/retry/d33p0` | `ex234_d33p0.aig` |
| 34 | 651 | `seed14/hybrid/retry/retry/d33p1` | `ex234_d33p1.aig` |
| 35 | 650 | `seed14/hybrid/retry/retry/d33p2` | `ex234_d33p2.aig` |
| 36 | 647 | `seed14/hybrid/retry/retry/d34p2` | `ex234_d34p2.aig` |
| 37 | 645 | `seed14/hybrid/retry/retry/d35p2` | `ex234_d35p2.aig` |
| 43 | 644 | `seed14/hybrid/retry/retry/d42p1` | `ex234_d42p1.aig` |
| 44 | 641 | `seed14/hybrid/retry/retry/d42p2` | `ex234_d42p2.aig` |
| 53 | 640 | `seed14/hybrid/retry/retry/d52p1` | `ex234_d52p1.aig` |
| 54 | 637 | `seed14/hybrid/retry/retry/d52p2` | `ex234_d52p2.aig` |

### ex235

score 108.94 · VBS depths 16 · covered 16 · front steps 25 · min depth 13 (1502 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1502 | `seed14/hybrid/target/target/d13i0` | `ex235d13i0.aig` |
| 14 | 1483 | `seed14/hybrid/closing/closing/area14` | `ex235_area14.aig` |
| 15 | 1471 | `seed14/hybrid/closing/closing/area15` | `ex235_area15.aig` |
| 17 | 1446 | `seed14/hybrid/expand/expand/d17p0` | `ex235_d17p0.aig` |
| 18 | 957 | `seed14/hybrid/expand/expand/d18p0` | `ex235_d18p0.aig` |
| 19 | 906 | `seed14/hybrid/closing/closing/area19` | `ex235_area19.aig` |
| 20 | 889 | `seed14/hybrid/expand/expand/d20p0` | `ex235_d20p0.aig` |
| 21 | 882 | `seed14/hybrid/closing/closing/area21` | `ex235_area21.aig` |
| 22 | 877 | `seed14/hybrid/expand/expand/d22p0` | `ex235_d22p0.aig` |
| 23 | 868 | `seed14/hybrid/expand/expand/d23p0` | `ex235_d23p0.aig` |
| 24 | 852 | `seed14/hybrid/expand/expand/d24p2` | `ex235_d24p2.aig` |
| 25 | 797 | `seed14/hybrid/expand/expand/d25p0` | `ex235_d25p0.aig` |
| 26 | 786 | `seed14/hybrid/closing/closing/area26` | `ex235_area26.aig` |
| 27 | 777 | `seed14/hybrid/closing/closing/area27` | `ex235_area27.aig` |
| 28 | 770 | `seed14/hybrid/middle/middle/d28p0` | `ex235_d28p0.aig` |
| 29 | 742 | `seed14/hybrid/expand/expand/d29p0` | `ex235_d29p0.aig` |
| 30 | 739 | `seed14/hybrid/closing/closing/area30` | `ex235_area30.aig` |
| 31 | 727 | `seed14/hybrid/retry/retry/d31p0` | `ex235_d31p0.aig` |
| 32 | 718 | `seed14/hybrid/retry/retry/d32p0` | `ex235_d32p0.aig` |
| 33 | 716 | `seed14/hybrid/retry/retry/d32p1` | `ex235_d32p1.aig` |
| 34 | 712 | `seed14/hybrid/retry/retry/d32p2` | `ex235_d32p2.aig` |
| 43 | 711 | `seed14/hybrid/retry/retry/d43p0` | `ex235_d43p0.aig` |
| 44 | 709 | `seed14/hybrid/retry/retry/d43p1` | `ex235_d43p1.aig` |
| 45 | 706 | `seed14/hybrid/retry/retry/d43p2` | `ex235_d43p2.aig` |
| 49 | 704 | `seed14/hybrid/retry/retry/d47p2` | `ex235_d47p2.aig` |

### ex236

score 102.19 · VBS depths 27 · covered 27 · front steps 29 · min depth 12 (1262 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1262 | `seed14/hybrid/closing/closing/area12` | `ex236_area12.aig` |
| 13 | 1243 | `seed14/hybrid/closing/closing/area13` | `ex236_area13.aig` |
| 14 | 1242 | `seed14/hybrid/expand/expand/d13p1` | `ex236_d13p1.aig` |
| 15 | 1236 | `seed14/hybrid/closing/closing/area15` | `ex236_area15.aig` |
| 16 | 1231 | `seed14/hybrid/expand/expand/d16p0` | `ex236_d16p0.aig` |
| 17 | 864 | `seed14/hybrid/expand/expand/d17p0` | `ex236_d17p0.aig` |
| 18 | 834 | `seed14/hybrid/closing/closing/area18` | `ex236_area18.aig` |
| 19 | 815 | `seed14/hybrid/middle/middle/d19p0` | `ex236_d19p0.aig` |
| 20 | 800 | `seed14/hybrid/closing/closing/area20` | `ex236_area20.aig` |
| 21 | 793 | `seed14/hybrid/middle/middle/d21p0` | `ex236_d21p0.aig` |
| 22 | 788 | `seed14/hybrid/closing/closing/area22` | `ex236_area22.aig` |
| 23 | 783 | `seed14/hybrid/closing/closing/area23` | `ex236_area23.aig` |
| 24 | 779 | `seed14/hybrid/closing/closing/area24` | `ex236_area24.aig` |
| 25 | 773 | `seed14/hybrid/closing/closing/area25` | `ex236_area25.aig` |
| 26 | 772 | `seed14/hybrid/closing/closing/area26` | `ex236_area26.aig` |
| 27 | 771 | `seed14/hybrid/closing/closing/area27` | `ex236_area27.aig` |
| 28 | 768 | `seed14/hybrid/closing/closing/area29` | `ex236_area29.aig` |
| 31 | 729 | `seed14/hybrid/closing/closing/depth33` | `ex236_depth33.aig` |
| 33 | 726 | `seed14/hybrid/expand/expand/d33p0` | `ex236_d33p0.aig` |
| 34 | 717 | `seed14/hybrid/retry/retry/d34p0` | `ex236_d34p0.aig` |
| 35 | 714 | `seed14/hybrid/retry/retry/d35p0` | `ex236_d35p0.aig` |
| 36 | 712 | `seed14/hybrid/retry/retry/d35p1` | `ex236_d35p1.aig` |
| 37 | 708 | `seed14/hybrid/retry/retry/d36p1` | `ex236_d36p1.aig` |
| 38 | 707 | `seed14/hybrid/retry/retry/d36p2` | `ex236_d36p2.aig` |
| 39 | 686 | `seed14/hybrid/closing/closing/depth40` | `ex236_depth40.aig` |
| 40 | 679 | `seed14/hybrid/retry/retry/d40p0` | `ex236_d40p0.aig` |
| 41 | 677 | `seed14/hybrid/retry/retry/d40p1` | `ex236_d40p1.aig` |
| 42 | 676 | `seed14/hybrid/retry/retry/d40p2` | `ex236_d40p2.aig` |
| 43 | 674 | `seed14/hybrid/retry/retry/d41p2` | `ex236_d41p2.aig` |

### ex237

score 102.48 · VBS depths 27 · covered 27 · front steps 32 · min depth 14 (1686 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1686 | `seed14/hybrid/divisors/divisors/area14` | `ex237_area14.aig` |
| 15 | 1658 | `seed14/hybrid/target/target/d15i0` | `ex237d15i0.aig` |
| 17 | 1651 | `seed14/hybrid/closing/closing/area17` | `ex237_area17.aig` |
| 18 | 1649 | `seed14/hybrid/middle/middle/d17p0` | `ex237_d17p0.aig` |
| 19 | 1049 | `seed14/hybrid/closing/closing/area19` | `ex237_area19.aig` |
| 20 | 1022 | `seed14/hybrid/closing/closing/area20` | `ex237_area20.aig` |
| 21 | 1019 | `seed14/hybrid/expand/expand/d21p0` | `ex237_d21p0.aig` |
| 22 | 985 | `seed14/hybrid/expand/expand/d22p0` | `ex237_d22p0.aig` |
| 23 | 980 | `seed14/hybrid/expand/expand/d22p1` | `ex237_d22p1.aig` |
| 25 | 973 | `seed14/hybrid/closing/closing/area25` | `ex237_area25.aig` |
| 26 | 964 | `seed14/hybrid/middle/middle/d26p1` | `ex237_d26p1.aig` |
| 27 | 869 | `seed14/hybrid/closing/closing/area27` | `ex237_area27.aig` |
| 28 | 858 | `seed14/hybrid/closing/closing/area28` | `ex237_area28.aig` |
| 29 | 854 | `seed14/hybrid/closing/closing/area29` | `ex237_area29.aig` |
| 30 | 844 | `seed14/hybrid/closing/closing/area30` | `ex237_area30.aig` |
| 31 | 837 | `seed14/hybrid/closing/closing/area31` | `ex237_area31.aig` |
| 32 | 826 | `seed14/hybrid/closing/closing/area32` | `ex237_area32.aig` |
| 33 | 818 | `seed14/hybrid/closing/closing/area34` | `ex237_area34.aig` |
| 35 | 814 | `seed14/hybrid/closing/closing/area35` | `ex237_area35.aig` |
| 37 | 808 | `seed14/hybrid/closing/closing/area37` | `ex237_area37.aig` |
| 38 | 807 | `seed14/hybrid/expand/expand/d37p1` | `ex237_d37p1.aig` |
| 39 | 804 | `seed14/hybrid/closing/closing/area39` | `ex237_area39.aig` |
| 41 | 796 | `seed14/hybrid/closing/closing/area41` | `ex237_area41.aig` |
| 42 | 791 | `seed14/hybrid/closing/closing/area42` | `ex237_area42.aig` |
| 43 | 787 | `seed14/hybrid/closing/closing/area43` | `ex237_area43.aig` |
| 45 | 783 | `seed14/hybrid/expand/expand/d44p1` | `ex237_d44p1.aig` |
| 46 | 781 | `seed14/hybrid/expand/expand/d44p2` | `ex237_d44p2.aig` |
| 47 | 780 | `seed14/hybrid/middle/middle/d46p1` | `ex237_d46p1.aig` |
| 48 | 777 | `seed14/hybrid/middle/middle/d48p0` | `ex237_d48p0.aig` |
| 49 | 775 | `seed14/hybrid/closing/closing/area49` | `ex237_area49.aig` |
| 50 | 774 | `seed14/hybrid/expand/expand/d49p1` | `ex237_d49p1.aig` |
| 55 | 772 | `seed14/hybrid/closing/closing/area56` | `ex237_area56.aig` |

### ex238

score 111.30 · VBS depths 20 · covered 20 · front steps 23 · min depth 12 (1462 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1462 | `seed14/hybrid/expand/expand/d12p0` | `ex238_d12p0.aig` |
| 13 | 1316 | `seed14/hybrid/expand/expand/d13p0` | `ex238_d13p0.aig` |
| 14 | 1312 | `seed14/hybrid/expand/expand/d13p1` | `ex238_d13p1.aig` |
| 15 | 1305 | `seed14/hybrid/expand/expand/d15p0` | `ex238_d15p0.aig` |
| 16 | 1298 | `seed14/hybrid/expand/expand/d15p1` | `ex238_d15p1.aig` |
| 18 | 944 | `seed14/hybrid/closing/closing/area18` | `ex238_area18.aig` |
| 19 | 925 | `seed14/hybrid/closing/closing/area19` | `ex238_area19.aig` |
| 20 | 904 | `seed14/hybrid/expand/expand/d20p0` | `ex238_d20p0.aig` |
| 21 | 901 | `seed14/hybrid/expand/expand/d20p1` | `ex238_d20p1.aig` |
| 22 | 898 | `seed14/hybrid/expand/expand/d20p2` | `ex238_d20p2.aig` |
| 23 | 896 | `seed14/hybrid/closing/closing/depth26` | `ex238_depth26.aig` |
| 25 | 889 | `seed14/hybrid/closing/closing/area25` | `ex238_area25.aig` |
| 26 | 884 | `seed14/hybrid/expand/expand/d25p2` | `ex238_d25p2.aig` |
| 27 | 779 | `seed14/hybrid/closing/closing/area27` | `ex238_area27.aig` |
| 28 | 775 | `seed14/hybrid/expand/expand/d27p1` | `ex238_d27p1.aig` |
| 29 | 771 | `seed14/hybrid/closing/closing/area29` | `ex238_area29.aig` |
| 30 | 763 | `seed14/hybrid/closing/closing/area30` | `ex238_area30.aig` |
| 31 | 762 | `seed14/hybrid/expand/expand/d30p1` | `ex238_d30p1.aig` |
| 36 | 752 | `seed14/hybrid/retry/retry/d36p0` | `ex238_d36p0.aig` |
| 37 | 749 | `seed14/hybrid/retry/retry/d37p0` | `ex238_d37p0.aig` |
| 39 | 744 | `seed14/hybrid/neighbor/neighbor/d39i0` | `ex238d39i0.aig` |
| 40 | 741 | `seed14/hybrid/retry/retry/d40p0` | `ex238_d40p0.aig` |
| 42 | 740 | `seed14/hybrid/retry/retry/d40p2` | `ex238_d40p2.aig` |

### ex239

score 107.60 · VBS depths 15 · covered 15 · front steps 35 · min depth 14 (1816 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1816 | `seed14/hybrid/closing/closing/area14` | `ex239_area14.aig` |
| 15 | 1803 | `seed14/hybrid/closing/closing/area15` | `ex239_area15.aig` |
| 16 | 1797 | `seed14/hybrid/target/target/d16i0` | `ex239d16i0.aig` |
| 17 | 1792 | `seed14/hybrid/middle/middle/d16p0` | `ex239_d16p0.aig` |
| 18 | 1326 | `seed14/hybrid/expand/expand/d18p0` | `ex239_d18p0.aig` |
| 19 | 1290 | `seed14/hybrid/expand/expand/d19p0` | `ex239_d19p0.aig` |
| 20 | 1284 | `seed14/hybrid/expand/expand/d19p1` | `ex239_d19p1.aig` |
| 21 | 1272 | `seed14/hybrid/expand/expand/d21p0` | `ex239_d21p0.aig` |
| 22 | 1261 | `seed14/hybrid/expand/expand/d21p1` | `ex239_d21p1.aig` |
| 23 | 1259 | `seed14/hybrid/expand/expand/d23p1` | `ex239_d23p1.aig` |
| 24 | 1055 | `seed14/hybrid/closing/closing/area24` | `ex239_area24.aig` |
| 25 | 1034 | `seed14/hybrid/closing/closing/area25` | `ex239_area25.aig` |
| 26 | 990 | `seed14/hybrid/expand/expand/d26p0` | `ex239_d26p0.aig` |
| 27 | 983 | `seed14/hybrid/closing/closing/area27` | `ex239_area27.aig` |
| 29 | 971 | `seed14/hybrid/expand/expand/d29p0` | `ex239_d29p0.aig` |
| 30 | 948 | `seed14/hybrid/expand/expand/d30p0` | `ex239_d30p0.aig` |
| 31 | 945 | `seed14/hybrid/expand/expand/d30p1` | `ex239_d30p1.aig` |
| 32 | 911 | `seed14/hybrid/closing/closing/area32` | `ex239_area32.aig` |
| 33 | 902 | `seed14/hybrid/closing/closing/area33` | `ex239_area33.aig` |
| 34 | 890 | `seed14/hybrid/closing/closing/area34` | `ex239_area34.aig` |
| 35 | 883 | `seed14/hybrid/closing/closing/area35` | `ex239_area35.aig` |
| 36 | 872 | `seed14/hybrid/closing/closing/area36` | `ex239_area36.aig` |
| 37 | 866 | `seed14/hybrid/closing/closing/area37` | `ex239_area37.aig` |
| 38 | 861 | `seed14/hybrid/closing/closing/area38` | `ex239_area38.aig` |
| 39 | 859 | `seed14/hybrid/expand/expand/d37p2` | `ex239_d37p2.aig` |
| 41 | 856 | `seed14/hybrid/expand/expand/d39p2` | `ex239_d39p2.aig` |
| 42 | 852 | `seed14/hybrid/closing/closing/area42` | `ex239_area42.aig` |
| 43 | 849 | `seed14/hybrid/middle/middle/d41p2` | `ex239_d41p2.aig` |
| 44 | 846 | `seed14/hybrid/closing/closing/area45` | `ex239_area45.aig` |
| 46 | 831 | `seed14/hybrid/closing/closing/area46` | `ex239_area46.aig` |
| 47 | 822 | `seed14/hybrid/expand/expand/d47p0` | `ex239_d47p0.aig` |
| 48 | 818 | `seed14/hybrid/middle/middle/d47p1` | `ex239_d47p1.aig` |
| 49 | 816 | `seed14/hybrid/expand/expand/d47p2` | `ex239_d47p2.aig` |
| 50 | 814 | `seed14/hybrid/closing/closing/area50` | `ex239_area50.aig` |
| 52 | 813 | `seed14/hybrid/expand/expand/d50p2` | `ex239_d50p2.aig` |

### ex240

score 104.81 · VBS depths 32 · covered 32 · front steps 29 · min depth 14 (1393 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1393 | `seed14/hybrid/expand/expand/d14p0` | `ex240_d14p0.aig` |
| 15 | 1358 | `seed14/hybrid/expand/expand/d14p1` | `ex240_d14p1.aig` |
| 16 | 1327 | `seed14/hybrid/expand/expand/d16p0` | `ex240_d16p0.aig` |
| 17 | 1303 | `seed14/hybrid/expand/expand/d16p1` | `ex240_d16p1.aig` |
| 18 | 954 | `seed14/hybrid/expand/expand/d18p0` | `ex240_d18p0.aig` |
| 19 | 934 | `seed14/hybrid/closing/closing/area19` | `ex240_area19.aig` |
| 20 | 408 | `seed14/hybrid/expand/expand/d20p4` | `ex240_d20p4.aig` |
| 21 | 398 | `seed14/hybrid/sprint/sprint/d21p0` | `ex240_d21p0.aig` |
| 22 | 373 | `seed14/hybrid/sprint/sprint/d22p4` | `ex240_d22p4.aig` |
| 23 | 365 | `seed14/hybrid/sprint/sprint/d23p0` | `ex240_d23p0.aig` |
| 24 | 360 | `seed14/hybrid/sprint/sprint/d24p0` | `ex240_d24p0.aig` |
| 25 | 354 | `seed14/hybrid/sprint/sprint/d25p4` | `ex240_d25p4.aig` |
| 26 | 344 | `seed14/hybrid/sprint/sprint/d26p3` | `ex240_d26p3.aig` |
| 27 | 313 | `seed14/hybrid/sprint/sprint/d27p4` | `ex240_d27p4.aig` |
| 28 | 310 | `seed14/hybrid/fusion/fusion/area28` | `ex240_area28.aig` |
| 29 | 297 | `seed14/hybrid/sprint/sprint/d27p5` | `ex240_d27p5.aig` |
| 30 | 293 | `seed14/hybrid/sprint/sprint/d27p6` | `ex240_d27p6.aig` |
| 32 | 287 | `seed14/hybrid/closing/closing/area32` | `ex240_area32.aig` |
| 33 | 286 | `seed14/hybrid/sprint/sprint/d32p1` | `ex240_d32p1.aig` |
| 34 | 285 | `seed14/hybrid/expand/expand/d32p5` | `ex240_d32p5.aig` |
| 35 | 284 | `seed14/hybrid/sprint/sprint/d34p1` | `ex240_d34p1.aig` |
| 36 | 283 | `seed14/hybrid/retry/retry/d36p4` | `ex240_d36p4.aig` |
| 38 | 282 | `seed14/hybrid/sprint/sprint/d36p2` | `ex240_d36p2.aig` |
| 40 | 278 | `seed14/hybrid/sprint/sprint/d40p0` | `ex240_d40p0.aig` |
| 41 | 277 | `seed14/hybrid/retry/retry/d41p4` | `ex240_d41p4.aig` |
| 42 | 276 | `seed14/hybrid/sprint/sprint/d40p2` | `ex240_d40p2.aig` |
| 43 | 275 | `seed14/hybrid/fusion/fusion/area45` | `ex240_area45.aig` |
| 44 | 273 | `seed14/hybrid/closing/closing/area45` | `ex240_area45.aig` |
| 45 | 272 | `seed14/hybrid/closing/closing/area47` | `ex240_area47.aig` |

### ex241

score 98.20 · VBS depths 15 · covered 15 · front steps 13 · min depth 12 (777 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 777 | `seed14/hybrid/closing/closing/area12` | `ex241_area12.aig` |
| 13 | 735 | `seed14/hybrid/retry/retry/d13p0` | `ex241_d13p0.aig` |
| 14 | 695 | `seed14/hybrid/retry/retry/d14p2` | `ex241_d14p2.aig` |
| 15 | 290 | `seed14/hybrid/retry/retry/d15p6` | `ex241_d15p6.aig` |
| 16 | 248 | `seed14/hybrid/neighbor/neighbor/d16i0` | `ex241d16i0.aig` |
| 17 | 234 | `seed14/hybrid/neighbor/neighbor/d17i1` | `ex241d17i1.aig` |
| 18 | 224 | `seed14/hybrid/retry/retry/d17p9` | `ex241_d17p9.aig` |
| 19 | 213 | `seed14/hybrid/retry/retry/d19p0` | `ex241_d19p0.aig` |
| 20 | 212 | `seed14/hybrid/retry/retry/d20p4` | `ex241_d20p4.aig` |
| 21 | 209 | `seed14/hybrid/sprint/sprint/d21p4` | `ex241_d21p4.aig` |
| 22 | 208 | `seed14/hybrid/sprint/sprint/d22p0` | `ex241_d22p0.aig` |
| 26 | 206 | `seed14/hybrid/closing/closing/area27` | `ex241_area27.aig` |
| 32 | 204 | `seed14/hybrid/closing/closing/area33` | `ex241_area33.aig` |

### ex242

score 96.47 · VBS depths 15 · covered 15 · front steps 17 · min depth 12 (641 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 641 | `seed14/hybrid/retry/retry/d12p0` | `ex242_d12p0.aig` |
| 13 | 620 | `seed14/hybrid/retry/retry/d13p0` | `ex242_d13p0.aig` |
| 14 | 611 | `seed14/hybrid/retry/retry/d14p0` | `ex242_d14p0.aig` |
| 15 | 596 | `seed14/hybrid/retry/retry/d15p2` | `ex242_d15p2.aig` |
| 16 | 270 | `seed14/hybrid/retry/retry/d16p6` | `ex242_d16p6.aig` |
| 17 | 252 | `seed14/hybrid/neighbor/neighbor/d17i0` | `ex242d17i0.aig` |
| 18 | 243 | `seed14/hybrid/sprint/sprint/d18p0` | `ex242_d18p0.aig` |
| 19 | 238 | `seed14/hybrid/walk/walk/d19c19p4` | `ex242_d19c19p4.aig` |
| 20 | 235 | `seed14/hybrid/repeat/repeat/d18c20r20` | `ex242_d18c20r20.aig` |
| 21 | 229 | `seed14/hybrid/retry/retry/d21p4` | `ex242_d21p4.aig` |
| 22 | 226 | `seed14/hybrid/expand/expand/d22p0` | `ex242_d22p0.aig` |
| 23 | 224 | `seed14/hybrid/closing/closing/area23` | `ex242_area23.aig` |
| 24 | 222 | `seed14/hybrid/expand/expand/d24p4` | `ex242_d24p4.aig` |
| 25 | 221 | `seed14/hybrid/retry/retry/d24p1` | `ex242_d24p1.aig` |
| 26 | 217 | `seed14/hybrid/retry/retry/d26p4` | `ex242_d26p4.aig` |
| 28 | 215 | `seed14/hybrid/sprint/sprint/d28p4` | `ex242_d28p4.aig` |
| 30 | 214 | `seed14/hybrid/sprint/sprint/d26p6` | `ex242_d26p6.aig` |

### ex243

score 180.72 · VBS depths 78 · covered 78 · front steps 37 · min depth 14 (2270 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2270 | `seed14/hybrid/local/local/area14` | `ex243_area14.aig` |
| 15 | 2040 | `seed14/hybrid/medium/medium/d15c15r0` | `ex243_d15c15r0.aig` |
| 16 | 1407 | `seed14/hybrid/expand/expand/d16p1` | `ex243_d16p1.aig` |
| 17 | 919 | `seed14/hybrid/closing/closing/area17` | `ex243_area17.aig` |
| 18 | 906 | `seed14/hybrid/closing/closing/depth18` | `ex243_depth18.aig` |
| 19 | 897 | `seed14/hybrid/closing/closing/area19` | `ex243_area19.aig` |
| 20 | 890 | `seed14/hybrid/closing/closing/area20` | `ex243_area20.aig` |
| 21 | 888 | `seed14/hybrid/closing/closing/area21` | `ex243_area21.aig` |
| 24 | 884 | `seed14/hybrid/expand/expand/d24p0` | `ex243_d24p0.aig` |
| 25 | 880 | `seed14/hybrid/closing/closing/area25` | `ex243_area25.aig` |
| 47 | 556 | `seed14/hybrid/retry/retry/d47p0` | `ex243_d47p0.aig` |
| 48 | 544 | `seed14/hybrid/retry/retry/d47p1` | `ex243_d47p1.aig` |
| 49 | 541 | `seed14/hybrid/retry/retry/d47p2` | `ex243_d47p2.aig` |
| 50 | 519 | `seed14/hybrid/sprint/sprint/d50p0` | `ex243_d50p0.aig` |
| 51 | 515 | `seed14/hybrid/sprint/sprint/d51p4` | `ex243_d51p4.aig` |
| 52 | 511 | `seed14/hybrid/sprint/sprint/d52p0` | `ex243_d52p0.aig` |
| 53 | 503 | `seed14/hybrid/sprint/sprint/d53p4` | `ex243_d53p4.aig` |
| 54 | 498 | `seed14/hybrid/sprint/sprint/d54p4` | `ex243_d54p4.aig` |
| 55 | 487 | `seed14/hybrid/sprint/sprint/d55p4` | `ex243_d55p4.aig` |
| 56 | 484 | `seed14/hybrid/sprint/sprint/d56p4` | `ex243_d56p4.aig` |
| 57 | 478 | `seed14/hybrid/sprint/sprint/d57p0` | `ex243_d57p0.aig` |
| 58 | 476 | `seed14/hybrid/sprint/sprint/d58p0` | `ex243_d58p0.aig` |
| 59 | 473 | `seed14/hybrid/sprint/sprint/d59p4` | `ex243_d59p4.aig` |
| 60 | 470 | `seed14/hybrid/sprint/sprint/d58p2` | `ex243_d58p2.aig` |
| 61 | 460 | `seed14/hybrid/sprint/sprint/d61p0` | `ex243_d61p0.aig` |
| 62 | 455 | `seed14/hybrid/sprint/sprint/d62p4` | `ex243_d62p4.aig` |
| 63 | 453 | `seed14/hybrid/sprint/sprint/d61p2` | `ex243_d61p2.aig` |
| 64 | 448 | `seed14/hybrid/sprint/sprint/d63p1` | `ex243_d63p1.aig` |
| 65 | 447 | `seed14/hybrid/sprint/sprint/d63p2` | `ex243_d63p2.aig` |
| 69 | 446 | `seed14/hybrid/sprint/sprint/d69p0` | `ex243_d69p0.aig` |
| 70 | 442 | `seed14/hybrid/sprint/sprint/d70p4` | `ex243_d70p4.aig` |
| 71 | 441 | `seed14/hybrid/sprint/sprint/d70p1` | `ex243_d70p1.aig` |
| 72 | 440 | `seed14/hybrid/sprint/sprint/d72p4` | `ex243_d72p4.aig` |
| 73 | 439 | `seed14/hybrid/sprint/sprint/d72p3` | `ex243_d72p3.aig` |
| 80 | 438 | `seed14/hybrid/sprint/sprint/d80p4` | `ex243_d80p4.aig` |
| 86 | 437 | `seed14/hybrid/sprint/sprint/d87p1` | `ex243_d87p1.aig` |
| 87 | 436 | `seed14/hybrid/sprint/sprint/d87p4` | `ex243_d87p4.aig` |

### ex244

score 94.24 · VBS depths 17 · covered 17 · front steps 23 · min depth 11 (439 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 439 | `seed14/hybrid/sprint/sprint/d11p4` | `ex244_d11p4.aig` |
| 12 | 398 | `seed14/hybrid/sprint/sprint/d12p1` | `ex244_d12p1.aig` |
| 13 | 300 | `seed14/hybrid/retry/retry/d13p4` | `ex244_d13p4.aig` |
| 14 | 285 | `seed14/hybrid/sprint/sprint/d14p4` | `ex244_d14p4.aig` |
| 15 | 279 | `seed14/hybrid/sprint/sprint/d15p5` | `ex244_d15p5.aig` |
| 16 | 251 | `seed14/hybrid/neighbor/neighbor/d16i3` | `ex244d16i3.aig` |
| 17 | 241 | `seed14/hybrid/neighbor/neighbor/d17i3` | `ex244d17i3.aig` |
| 18 | 228 | `seed14/hybrid/sprint/sprint/d18p0` | `ex244_d18p0.aig` |
| 19 | 221 | `seed14/hybrid/sprint/sprint/d19p1` | `ex244_d19p1.aig` |
| 20 | 204 | `seed14/hybrid/closing/closing/area20` | `ex244_area20.aig` |
| 21 | 198 | `seed14/hybrid/retry/retry/d21p0` | `ex244_d21p0.aig` |
| 22 | 191 | `seed14/hybrid/sprint/sprint/d22p4` | `ex244_d22p4.aig` |
| 23 | 190 | `seed14/hybrid/expand/expand/d22p1` | `ex244_d22p1.aig` |
| 24 | 188 | `seed14/hybrid/retry/retry/d21p3` | `ex244_d21p3.aig` |
| 25 | 187 | `seed14/hybrid/retry/retry/d25p0` | `ex244_d25p0.aig` |
| 26 | 184 | `seed14/hybrid/expand/expand/d26p4` | `ex244_d26p4.aig` |
| 27 | 183 | `seed14/hybrid/sprint/sprint/d26p1` | `ex244_d26p1.aig` |
| 28 | 182 | `seed14/hybrid/sprint/sprint/d26p2` | `ex244_d26p2.aig` |
| 29 | 180 | `seed14/hybrid/sprint/sprint/d28p1` | `ex244_d28p1.aig` |
| 30 | 179 | `seed14/hybrid/sprint/sprint/d28p5` | `ex244_d28p5.aig` |
| 31 | 177 | `seed14/hybrid/closing/closing/area32` | `ex244_area32.aig` |
| 32 | 175 | `seed14/hybrid/sprint/sprint/d32p0` | `ex244_d32p0.aig` |
| 33 | 173 | `seed14/hybrid/sprint/sprint/d32p1` | `ex244_d32p1.aig` |

### ex245

score 89.70 · VBS depths 20 · covered 20 · front steps 27 · min depth 12 (969 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 969 | `seed14/hybrid/closing/closing/area12` | `ex245_area12.aig` |
| 13 | 907 | `seed14/hybrid/expand/expand/d13p2` | `ex245_d13p2.aig` |
| 14 | 653 | `seed14/hybrid/retry/retry/d14p1` | `ex245_d14p1.aig` |
| 15 | 616 | `seed14/hybrid/retry/retry/d15p2` | `ex245_d15p2.aig` |
| 16 | 495 | `seed14/hybrid/sprint/sprint/d16p2` | `ex245_d16p2.aig` |
| 17 | 426 | `seed14/hybrid/sprint/sprint/d17p4` | `ex245_d17p4.aig` |
| 18 | 408 | `seed14/hybrid/sprint/sprint/d18p4` | `ex245_d18p4.aig` |
| 19 | 391 | `seed14/hybrid/sprint/sprint/d19p2` | `ex245_d19p2.aig` |
| 20 | 316 | `seed14/hybrid/sprint/sprint/d20p0` | `ex245_d20p0.aig` |
| 21 | 299 | `seed14/hybrid/closing/closing/area21` | `ex245_area21.aig` |
| 22 | 293 | `seed14/hybrid/retry/retry/d22p0` | `ex245_d22p0.aig` |
| 23 | 277 | `seed14/hybrid/sprint/sprint/d23p0` | `ex245_d23p0.aig` |
| 24 | 276 | `seed14/hybrid/sprint/sprint/d23p1` | `ex245_d23p1.aig` |
| 25 | 271 | `seed14/hybrid/retry/retry/d25p4` | `ex245_d25p4.aig` |
| 26 | 267 | `seed14/hybrid/sprint/sprint/d26p0` | `ex245_d26p0.aig` |
| 27 | 262 | `seed14/hybrid/retry/retry/d27p0` | `ex245_d27p0.aig` |
| 28 | 250 | `seed14/hybrid/neighbor/neighbor/d28i0` | `ex245d28i0.aig` |
| 29 | 248 | `seed14/hybrid/refine/refine/p1slack29` | `ex245_slack29.aig` |
| 30 | 246 | `seed14/hybrid/sprint/sprint/d30p4` | `ex245_d30p4.aig` |
| 31 | 243 | `seed14/hybrid/retry/retry/d31p0` | `ex245_d31p0.aig` |
| 32 | 240 | `seed14/hybrid/sprint/sprint/d32p0` | `ex245_d32p0.aig` |
| 34 | 238 | `seed14/hybrid/sprint/sprint/d33p1` | `ex245_d33p1.aig` |
| 36 | 236 | `seed14/hybrid/sprint/sprint/d34p5` | `ex245_d34p5.aig` |
| 39 | 234 | `seed14/hybrid/closing/closing/area40` | `ex245_area40.aig` |
| 41 | 233 | `seed14/hybrid/closing/closing/area42` | `ex245_area42.aig` |
| 42 | 232 | `seed14/hybrid/closing/closing/area44` | `ex245_area44.aig` |
| 43 | 231 | `seed14/hybrid/closing/closing/area45` | `ex245_area45.aig` |

### ex246

score 90.45 · VBS depths 11 · covered 11 · front steps 13 · min depth 11 (311 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 311 | `seed14/hybrid/sprint/sprint/d11p3` | `ex246_d11p3.aig` |
| 12 | 205 | `seed14/hybrid/neighbor/neighbor/d12i0` | `ex246d12i0.aig` |
| 13 | 192 | `seed14/hybrid/retry/retry/d13p5` | `ex246_d13p5.aig` |
| 14 | 165 | `seed14/hybrid/neighbor/neighbor/d14i0` | `ex246d14i0.aig` |
| 15 | 160 | `seed14/hybrid/repeat/repeat/d15c15r10` | `ex246_d15c15r10.aig` |
| 16 | 157 | `seed14/hybrid/cuts/cuts/d16p2` | `ex246_d16p2.aig` |
| 17 | 152 | `seed14/hybrid/cuts/cuts/d17p2` | `ex246_d17p2.aig` |
| 18 | 148 | `seed14/hybrid/repeat/repeat/d17c18r0` | `ex246_d17c18r0.aig` |
| 19 | 144 | `seed12/hybrid/extract/extract/d19r2` | `ex246-19.aig` |
| 20 | 143 | `seed12/hybrid/flex/flex/d20p4` | `ex246_d20p4.aig` |
| 21 | 142 | `seed12/hybrid/flex/flex/d21p0` | `ex246_d21p0.aig` |
| 24 | 140 | `seed14/hybrid/retry/retry/d26p1` | `ex246_d26p1.aig` |
| 34 | 139 | `seed14/hybrid/sprint/sprint/d40p7` | `ex246_d40p7.aig` |

### ex247

score 99.44 · VBS depths 16 · covered 16 · front steps 14 · min depth 11 (367 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 367 | `seed14/hybrid/sprint/sprint/d11p1` | `ex247_d11p1.aig` |
| 12 | 223 | `seed14/hybrid/retry/retry/d12p0` | `ex247_d12p0.aig` |
| 13 | 217 | `seed14/hybrid/sprint/sprint/d13p1` | `ex247_d13p1.aig` |
| 14 | 168 | `seed14/hybrid/repeat/repeat/d14c14r3` | `ex247_d14c14r3.aig` |
| 15 | 162 | `seed14/hybrid/neighbor/neighbor/d15i2` | `ex247d15i2.aig` |
| 16 | 155 | `seed14/hybrid/expand/expand/d16p4` | `ex247_d16p4.aig` |
| 17 | 153 | `seed14/hybrid/retry/retry/d16p1` | `ex247_d16p1.aig` |
| 18 | 151 | `seed14/hybrid/neighbor/neighbor/d18i0` | `ex247d18i0.aig` |
| 19 | 148 | `seed14/hybrid/retry/retry/d18p1` | `ex247_d18p1.aig` |
| 21 | 147 | `seed14/hybrid/expand/expand/d20p1` | `ex247_d20p1.aig` |
| 22 | 146 | `seed14/hybrid/neighbor/neighbor/d19i2` | `ex247d19i2.aig` |
| 23 | 145 | `seed14/hybrid/retry/retry/d21p5` | `ex247_d21p5.aig` |
| 25 | 144 | `seed14/hybrid/sprint/sprint/d22p8` | `ex247_d22p8.aig` |
| 28 | 143 | `seed14/hybrid/sprint/sprint/d29p0` | `ex247_d29p0.aig` |

### ex248

score 104.62 · VBS depths 16 · covered 16 · front steps 18 · min depth 13 (355 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 355 | `seed14/hybrid/retry/retry/d13p6` | `ex248_d13p6.aig` |
| 14 | 306 | `seed14/hybrid/sprint/sprint/d14p2` | `ex248_d14p2.aig` |
| 15 | 284 | `seed14/hybrid/sprint/sprint/d15p5` | `ex248_d15p5.aig` |
| 16 | 252 | `seed14/hybrid/retry/retry/d16p0` | `ex248_d16p0.aig` |
| 17 | 236 | `seed14/hybrid/neighbor/neighbor/d17i0` | `ex248d17i0.aig` |
| 18 | 224 | `seed14/hybrid/retry/retry/d18p0` | `ex248_d18p0.aig` |
| 19 | 217 | `seed14/hybrid/neighbor/neighbor/d19i1` | `ex248d19i1.aig` |
| 20 | 212 | `seed14/hybrid/neighbor/neighbor/d20i0` | `ex248d20i0.aig` |
| 21 | 207 | `seed14/hybrid/retry/retry/d21p4` | `ex248_d21p4.aig` |
| 23 | 206 | `seed14/hybrid/cuts/cuts/d23p4` | `ex248_d23p4.aig` |
| 24 | 204 | `seed14/hybrid/sprint/sprint/d24p4` | `ex248_d24p4.aig` |
| 26 | 202 | `seed14/hybrid/closing/closing/depth27` | `ex248_depth27.aig` |
| 27 | 199 | `seed14/hybrid/expand/expand/d27p0` | `ex248_d27p0.aig` |
| 29 | 198 | `seed14/hybrid/expand/expand/d27p5` | `ex248_d27p5.aig` |
| 31 | 196 | `seed14/hybrid/closing/closing/area32` | `ex248_area32.aig` |
| 32 | 195 | `seed14/hybrid/closing/closing/area33` | `ex248_area33.aig` |
| 38 | 194 | `seed14/hybrid/closing/closing/area39` | `ex248_area39.aig` |
| 49 | 193 | `seed14/hybrid/sprint/sprint/d39p9` | `ex248_d39p9.aig` |

### ex249

score 90.45 · VBS depths 11 · covered 11 · front steps 9 · min depth 10 (210 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 210 | `seed14/hybrid/sprint/sprint/d10p0` | `ex249_d10p0.aig` |
| 11 | 175 | `seed14/hybrid/sprint/sprint/d11p6` | `ex249_d11p6.aig` |
| 12 | 140 | `seed14/hybrid/retry/retry/d12p0` | `ex249_d12p0.aig` |
| 13 | 127 | `seed14/hybrid/retry/retry/d13p0` | `ex249_d13p0.aig` |
| 14 | 124 | `seed14/hybrid/repeat/repeat/d13c14r2` | `ex249_d13c14r2.aig` |
| 15 | 123 | `seed14/hybrid/local/local/depth16` | `ex249_depth16.aig` |
| 16 | 121 | `seed14/hybrid/divisors/divisors/depth17` | `ex249_depth17.aig` |
| 20 | 120 | `seed14/hybrid/cuts/cuts/d22p1` | `ex249_d22p1.aig` |
| 29 | 119 | `seed14/hybrid/sprint/sprint/d15p9` | `ex249_d15p9.aig` |

### ex250

score 84.95 · VBS depths 20 · covered 20 · front steps 26 · min depth 13 (1191 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 1191 | `seed14/hybrid/closing/closing/area13` | `ex250_area13.aig` |
| 14 | 613 | `seed14/hybrid/retry/retry/d14p0` | `ex250_d14p0.aig` |
| 15 | 600 | `seed14/hybrid/retry/retry/d15p2` | `ex250_d15p2.aig` |
| 16 | 450 | `seed14/hybrid/sprint/sprint/d16p4` | `ex250_d16p4.aig` |
| 17 | 379 | `seed14/hybrid/sprint/sprint/d17p2` | `ex250_d17p2.aig` |
| 18 | 351 | `seed14/hybrid/sprint/sprint/d18p0` | `ex250_d18p0.aig` |
| 19 | 347 | `seed14/hybrid/retry/retry/d19p4` | `ex250_d19p4.aig` |
| 21 | 343 | `seed14/hybrid/closing/closing/area21` | `ex250_area21.aig` |
| 22 | 337 | `seed14/hybrid/closing/closing/area25` | `ex250_area25.aig` |
| 25 | 336 | `seed14/hybrid/sprint/sprint/d25p0` | `ex250_d25p0.aig` |
| 26 | 320 | `seed14/hybrid/retry/retry/d26p4` | `ex250_d26p4.aig` |
| 27 | 317 | `seed14/hybrid/retry/retry/d26p1` | `ex250_d26p1.aig` |
| 28 | 314 | `seed14/hybrid/retry/retry/d28p4` | `ex250_d28p4.aig` |
| 29 | 312 | `seed14/hybrid/closing/closing/depth30` | `ex250_depth30.aig` |
| 30 | 306 | `seed14/hybrid/retry/retry/d30p0` | `ex250_d30p0.aig` |
| 32 | 303 | `seed14/hybrid/retry/retry/d30p2` | `ex250_d30p2.aig` |
| 34 | 300 | `seed14/hybrid/sprint/sprint/d30p6` | `ex250_d30p6.aig` |
| 35 | 299 | `seed14/hybrid/closing/closing/area36` | `ex250_area36.aig` |
| 36 | 298 | `seed14/hybrid/sprint/sprint/d32p6` | `ex250_d32p6.aig` |
| 37 | 296 | `seed14/hybrid/sprint/sprint/d35p2` | `ex250_d35p2.aig` |
| 38 | 295 | `seed14/hybrid/sprint/sprint/d36p2` | `ex250_d36p2.aig` |
| 39 | 289 | `seed14/hybrid/closing/closing/area40` | `ex250_area40.aig` |
| 41 | 288 | `seed14/hybrid/retry/retry/d39p2` | `ex250_d39p2.aig` |
| 42 | 287 | `seed14/hybrid/sprint/sprint/d39p3` | `ex250_d39p3.aig` |
| 46 | 284 | `seed14/hybrid/sprint/sprint/d49p4` | `ex250_d49p4.aig` |
| 48 | 283 | `seed14/hybrid/sprint/sprint/d49p1` | `ex250_d49p1.aig` |

### ex251

score 169.67 · VBS depths 18 · covered 18 · front steps 19 · min depth 13 (2065 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 2065 | `seed14/hybrid/fusion/fusion/depth13` | `ex251_depth13.aig` |
| 14 | 1708 | `seed14/hybrid/middle/middle/d14p0` | `ex251_d14p0.aig` |
| 15 | 1592 | `seed14/hybrid/middle/middle/d15p0` | `ex251_d15p0.aig` |
| 16 | 863 | `seed14/hybrid/expand/expand/d16p2` | `ex251_d16p2.aig` |
| 17 | 749 | `seed14/hybrid/retry/retry/d17p0` | `ex251_d17p0.aig` |
| 18 | 721 | `seed14/hybrid/retry/retry/d18p2` | `ex251_d18p2.aig` |
| 19 | 275 | `seed14/hybrid/retry/retry/d19p5` | `ex251_d19p5.aig` |
| 20 | 257 | `seed14/hybrid/repeat/repeat/d20c20r13` | `ex251_d20c20r13.aig` |
| 21 | 248 | `seed14/hybrid/retry/retry/d21p4` | `ex251_d21p4.aig` |
| 22 | 242 | `seed14/hybrid/expand/expand/d22p0` | `ex251_d22p0.aig` |
| 23 | 237 | `seed14/hybrid/retry/retry/d23p0` | `ex251_d23p0.aig` |
| 24 | 232 | `seed14/hybrid/sprint/sprint/d24p4` | `ex251_d24p4.aig` |
| 25 | 231 | `seed14/hybrid/sprint/sprint/d25p4` | `ex251_d25p4.aig` |
| 26 | 229 | `seed14/hybrid/sprint/sprint/d25p1` | `ex251_d25p1.aig` |
| 28 | 228 | `seed14/hybrid/closing/closing/area28` | `ex251_area28.aig` |
| 31 | 225 | `seed14/hybrid/retry/retry/d31p0` | `ex251_d31p0.aig` |
| 34 | 224 | `seed14/hybrid/retry/retry/d34p4` | `ex251_d34p4.aig` |
| 44 | 223 | `seed14/hybrid/retry/retry/d45p4` | `ex251_d45p4.aig` |
| 46 | 222 | `seed14/hybrid/sprint/sprint/d31p9` | `ex251_d31p9.aig` |

### ex252

score 118.69 · VBS depths 13 · covered 13 · front steps 12 · min depth 13 (528 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 528 | `seed14/hybrid/retry/retry/d13p3` | `ex252_d13p3.aig` |
| 14 | 474 | `seed14/hybrid/sprint/sprint/d14p3` | `ex252_d14p3.aig` |
| 15 | 173 | `seed14/hybrid/neighbor/neighbor/d15i0` | `ex252d15i0.aig` |
| 16 | 146 | `seed14/hybrid/cuts/cuts/d16p0` | `ex252_d16p0.aig` |
| 17 | 139 | `seed14/hybrid/expand/expand/d16p2` | `ex252_d16p2.aig` |
| 18 | 136 | `seed14/hybrid/expand/expand/d18p0` | `ex252_d18p0.aig` |
| 19 | 129 | `seed11/hybrid/fuse/fuse/slack19` | `ex252_slack19.aig` |
| 20 | 128 | `fam/gpu4/s2/d20_polish` | `d20_polish.aig` |
| 21 | 127 | `fam/gpu4/s2/d21_sweep` | `d21_sweep.aig` |
| 27 | 126 | `seed13/hybrid/repeat/repeat/d20c27r8` | `ex252_d20c27r8.aig` |
| 28 | 123 | `seed14/hybrid/closing/closing/area28` | `ex252_area28.aig` |
| 32 | 122 | `seed14/hybrid/neighbor/neighbor/d28i3` | `ex252d28i3.aig` |

### ex253

score 103.30 · VBS depths 10 · covered 10 · front steps 9 · min depth 12 (146 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 146 | `seed14/hybrid/walk/walk/d12c12p8` | `ex253_d12c12p8.aig` |
| 13 | 130 | `seed13/hybrid/tightcare/tightcare/d13p0` | `ex253d13p0.aig` |
| 15 | 129 | `seed14/hybrid/repeat/repeat/d13c15r1` | `ex253_d13c15r1.aig` |
| 16 | 126 | `seed14/hybrid/relax/relax/d16c16r5` | `ex253_d16c16r5.aig` |
| 17 | 116 | `seed12/hybrid/refine/refine/p0fast18` | `ex253_fast18.aig` |
| 18 | 114 | `seed12/hybrid/extract/extract/d18r2` | `ex253-18.aig` |
| 19 | 113 | `seed11/hybrid/care/care/d20i6n5` | `ex253_d20i6n5.aig` |
| 20 | 112 | `seed14/hybrid/walk/walk/d17c20p17` | `ex253_d17c20p17.aig` |
| 21 | 110 | `seed14/hybrid/walk/walk/d21c33p29` | `ex253_d21c33p29.aig` |

### ex254

score 94.70 · VBS depths 30 · covered 30 · front steps 39 · min depth 14 (2694 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2694 | `seed14/hybrid/local/local/area14` | `ex254_area14.aig` |
| 15 | 836 | `seed14/hybrid/closing/closing/area15` | `ex254_area15.aig` |
| 16 | 804 | `seed14/hybrid/neighbor/neighbor/d16i0` | `ex254d16i0.aig` |
| 17 | 764 | `seed14/hybrid/expand/expand/d17p0` | `ex254_d17p0.aig` |
| 18 | 729 | `seed14/hybrid/retry/retry/d18p0` | `ex254_d18p0.aig` |
| 19 | 696 | `seed14/hybrid/retry/retry/d19p0` | `ex254_d19p0.aig` |
| 20 | 681 | `seed14/hybrid/closing/closing/area20` | `ex254_area20.aig` |
| 21 | 669 | `seed14/hybrid/retry/retry/d21p0` | `ex254_d21p0.aig` |
| 22 | 659 | `seed14/hybrid/retry/retry/d22p0` | `ex254_d22p0.aig` |
| 23 | 649 | `seed14/hybrid/retry/retry/d23p0` | `ex254_d23p0.aig` |
| 24 | 629 | `seed14/hybrid/retry/retry/d24p2` | `ex254_d24p2.aig` |
| 25 | 528 | `seed14/hybrid/retry/retry/d25p3` | `ex254_d25p3.aig` |
| 26 | 394 | `seed14/hybrid/retry/retry/d26p0` | `ex254_d26p0.aig` |
| 27 | 379 | `seed14/hybrid/sprint/sprint/d27p4` | `ex254_d27p4.aig` |
| 28 | 368 | `seed14/hybrid/sprint/sprint/d28p0` | `ex254_d28p0.aig` |
| 29 | 366 | `seed14/hybrid/closing/closing/area29` | `ex254_area29.aig` |
| 30 | 358 | `seed14/hybrid/sprint/sprint/d30p4` | `ex254_d30p4.aig` |
| 31 | 354 | `seed14/hybrid/sprint/sprint/d31p4` | `ex254_d31p4.aig` |
| 32 | 349 | `seed14/hybrid/sprint/sprint/d32p0` | `ex254_d32p0.aig` |
| 33 | 348 | `seed14/hybrid/sprint/sprint/d32p1` | `ex254_d32p1.aig` |
| 34 | 329 | `seed14/hybrid/sprint/sprint/d34p4` | `ex254_d34p4.aig` |
| 35 | 327 | `seed14/hybrid/retry/retry/d34p1` | `ex254_d34p1.aig` |
| 36 | 325 | `seed14/hybrid/sprint/sprint/d35p1` | `ex254_d35p1.aig` |
| 37 | 322 | `seed14/hybrid/retry/retry/d37p0` | `ex254_d37p0.aig` |
| 38 | 321 | `seed14/hybrid/sprint/sprint/d36p2` | `ex254_d36p2.aig` |
| 39 | 316 | `seed14/hybrid/retry/retry/d39p0` | `ex254_d39p0.aig` |
| 40 | 307 | `seed14/hybrid/sprint/sprint/d40p4` | `ex254_d40p4.aig` |
| 41 | 305 | `seed14/hybrid/sprint/sprint/d41p4` | `ex254_d41p4.aig` |
| 42 | 303 | `seed14/hybrid/sprint/sprint/d42p0` | `ex254_d42p0.aig` |
| 43 | 301 | `seed14/hybrid/closing/closing/area43` | `ex254_area43.aig` |
| 44 | 298 | `seed14/hybrid/sprint/sprint/d44p0` | `ex254_d44p0.aig` |
| 45 | 297 | `seed14/hybrid/sprint/sprint/d44p1` | `ex254_d44p1.aig` |
| 46 | 295 | `seed14/hybrid/retry/retry/d44p5` | `ex254_d44p5.aig` |
| 47 | 293 | `seed14/hybrid/retry/retry/d47p4` | `ex254_d47p4.aig` |
| 48 | 292 | `seed14/hybrid/expand/expand/d47p1` | `ex254_d47p1.aig` |
| 49 | 288 | `seed14/hybrid/retry/retry/d47p5` | `ex254_d47p5.aig` |
| 50 | 287 | `seed14/hybrid/retry/retry/d48p2` | `ex254_d48p2.aig` |
| 58 | 286 | `seed14/hybrid/sprint/sprint/d60p4` | `ex254_d60p4.aig` |
| 59 | 284 | `seed14/hybrid/sprint/sprint/d60p0` | `ex254_d60p0.aig` |

### ex255

score 90.67 · VBS depths 6 · covered 6 · front steps 7 · min depth 8 (136 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 136 | `seed14/hybrid/further/further/d8p0` | `ex255_d8p0.aig` |
| 9 | 92 | `seed14/hybrid/sprint/sprint/d9p6` | `ex255_d9p6.aig` |
| 10 | 87 | `seed14/hybrid/further/further/d10p0` | `ex255_d10p0.aig` |
| 11 | 83 | `seed12/gpu/fapair/fapair/s96care/dmin_polish` | `dmin_polish.aig` |
| 12 | 81 | `seed12/gpu/fapair/fapair/s96care/d12_polish` | `d12_polish.aig` |
| 13 | 79 | `seed12/gpu/fapair/fapair/s96care/d13_polish` | `d13_polish.aig` |
| 14 | 74 | `seed13/hybrid/finalmix/finalmix/depth15` | `ex255_depth15.aig` |

### ex256

score 87.56 · VBS depths 9 · covered 9 · front steps 10 · min depth 10 (684 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 684 | `seed14/hybrid/retry/retry/d10p2` | `ex256_d10p2.aig` |
| 11 | 362 | `seed14/hybrid/further/further/d11p2` | `ex256_d11p2.aig` |
| 12 | 239 | `seed14/hybrid/further/further/d12p2` | `ex256_d12p2.aig` |
| 13 | 158 | `seed14/hybrid/cuts/cuts/d13p1` | `ex256_d13p1.aig` |
| 14 | 147 | `seed13/hybrid/repeat/repeat/d14c14r6` | `ex256_d14c14r6.aig` |
| 15 | 142 | `seed14/hybrid/repeat/repeat/d14c15r18` | `ex256_d14c15r18.aig` |
| 16 | 140 | `seed12/hybrid/extract/extract/d16r2` | `ex256-16.aig` |
| 17 | 137 | `seed14/hybrid/sprint/sprint/d17p6` | `ex256_d17p6.aig` |
| 18 | 135 | `seed14/hybrid/closing/closing/area18` | `ex256_area18.aig` |
| 22 | 134 | `seed13/hybrid/repeat/repeat/d21c29r0` | `ex256_d21c29r0.aig` |

### ex257

score 91.09 · VBS depths 11 · covered 11 · front steps 12 · min depth 13 (3401 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3401 | `seed14/hybrid/closing/closing/area13` | `ex257_area13.aig` |
| 14 | 1307 | `seed14/hybrid/expand/expand/d14p1` | `ex257_d14p1.aig` |
| 15 | 258 | `seed13/hybrid/repeat/repeat/d15c15r1` | `ex257_d15c15r1.aig` |
| 16 | 242 | `seed12/hybrid/extract/extract/d16r2` | `ex257-16.aig` |
| 17 | 233 | `seed13/hybrid/refine/refine/p0c4` | `ex257_care4.aig` |
| 18 | 228 | `seed14/hybrid/relax/relax/d17c18r3` | `ex257_d17c18r3.aig` |
| 19 | 224 | `seed14/hybrid/neighbor/neighbor/d18i3` | `ex257d18i3.aig` |
| 20 | 223 | `seed14/hybrid/local/local/area20` | `ex257_area20.aig` |
| 21 | 220 | `seed14/hybrid/neighbor/neighbor/d21i0` | `ex257d21i0.aig` |
| 22 | 219 | `seed14/hybrid/repeat/repeat/d19c22r8` | `ex257_d19c22r8.aig` |
| 23 | 217 | `seed14/hybrid/cuts/cuts/d23p1` | `ex257_d23p1.aig` |
| 24 | 216 | `seed12/gpu/faroute/faroute/s357/d24_polish` | `d24_polish.aig` |

### ex258

score 93.67 · VBS depths 15 · covered 15 · front steps 13 · min depth 15 (10414 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 10414 | `seed14/hybrid/remap/remap/L15` | `ex258_l15.aig` |
| 16 | 2174 | `seed14/hybrid/closing/closing/area16` | `ex258_area16.aig` |
| 17 | 363 | `seed14/hybrid/repeat/repeat/d17c17r3` | `ex258_d17c17r3.aig` |
| 18 | 349 | `seed12/hybrid/extract/extract/d18r2` | `ex258-18.aig` |
| 19 | 339 | `seed12/hybrid/extract/extract/d19r2` | `ex258-19.aig` |
| 20 | 333 | `seed13/hybrid/relax/relax/d19c20r4` | `ex258_d19c20r4.aig` |
| 21 | 326 | `seed14/hybrid/neighbor/neighbor/d21i0` | `ex258d21i0.aig` |
| 22 | 323 | `seed13/hybrid/relax/relax/d21c23r0` | `ex258_d21c23r0.aig` |
| 23 | 321 | `seed11/hybrid/care/care/d23i8n2` | `ex258_d23i8n2.aig` |
| 24 | 316 | `seed12/hybrid/products/products/d24p6` | `ex258_d24p6.aig` |
| 25 | 313 | `seed14/hybrid/retry/retry/d24p1` | `ex258_d24p1.aig` |
| 26 | 312 | `seed13/hybrid/repeat/repeat/d24c26r2` | `ex258_d24c26r2.aig` |
| 27 | 311 | `seed12/gpu/faroute/faroute/s147/d27_polish` | `d27_polish.aig` |

### ex259

score 139.36 · VBS depths 14 · covered 14 · front steps 16 · min depth 17 (43197 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 43197 | `seed7/hybrid/wide/remap/L17` | `ex259_l17.aig` |
| 18 | 2521 | `seed14/hybrid/closing/closing/depth18` | `ex259_depth18.aig` |
| 19 | 478 | `seed13/hybrid/extract/extract/d19r3` | `ex259-19.aig` |
| 20 | 461 | `seed14/hybrid/sprint/sprint/d20p4` | `ex259_d20p4.aig` |
| 21 | 448 | `seed14/hybrid/neighbor/neighbor/d21i0` | `ex259d21i0.aig` |
| 22 | 442 | `seed14/hybrid/retry/retry/d22p4` | `ex259_d22p4.aig` |
| 23 | 438 | `seed12/hybrid/extract/extract/d23r2` | `ex259-23.aig` |
| 24 | 434 | `seed14/hybrid/fusion/fusion/area24` | `ex259_area24.aig` |
| 25 | 432 | `seed14/hybrid/retry/retry/d24p1` | `ex259_d24p1.aig` |
| 26 | 430 | `seed14/hybrid/sprint/sprint/d24p2` | `ex259_d24p2.aig` |
| 27 | 429 | `seed14/hybrid/expand/expand/d24p3` | `ex259_d24p3.aig` |
| 28 | 428 | `seed13/hybrid/repeat/repeat/d26c28r0` | `ex259_d26c28r0.aig` |
| 29 | 425 | `seed12/hybrid/flex/flex/d29p3` | `ex259_d29p3.aig` |
| 30 | 424 | `seed11/hybrid/care/care/d30i12n1` | `ex259_d30i12n1.aig` |
| 31 | 423 | `seed11/hybrid/exchange/exchange/slack31` | `ex259_slack31.aig` |
| 32 | 420 | `seed12/gpu/faroute/faroute/s357/d32_polish` | `d32_polish.aig` |

### ex260

score 90.80 · VBS depths 5 · covered 5 · front steps 6 · min depth 8 (82 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 82 | `seed14/hybrid/mirror/mirror/area8` | `ex260_area8.aig` |
| 9 | 75 | `seed10/hybrid/splice/splice/fast10` | `ex260_fast10.aig` |
| 10 | 74 | `seed10/hybrid/splice/splice/slack10` | `ex260_slack10.aig` |
| 12 | 73 | `seed10/hybrid/splice/splice/tight13` | `ex260_tight13.aig` |
| 13 | 72 | `seed14/abc/deep/deep/i1s47t5` | `ex260.aig` |
| 17 | 71 | `seed14/hybrid/further/further/d13p6` | `ex260_d13p6.aig` |

### ex261

score 107.85 · VBS depths 13 · covered 13 · front steps 13 · min depth 10 (422 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 422 | `seed14/hybrid/retry/retry/d10p2` | `ex261_d10p2.aig` |
| 11 | 282 | `seed14/hybrid/expand/expand/d11p6` | `ex261_d11p6.aig` |
| 12 | 179 | `seed14/hybrid/further/further/d12p0` | `ex261_d12p0.aig` |
| 13 | 162 | `seed9/hybrid/wire/wire/d13n163l13i0` | `ex261_2_13_0.aig` |
| 14 | 153 | `seed8/gpu/critical/critical/L13/d14_polish` | `d14_polish.aig` |
| 15 | 148 | `seed12/hybrid/extract/extract/d15r2` | `ex261-15.aig` |
| 16 | 145 | `seed9/hybrid/wire/wire/d16n146l16i0` | `ex261_4_16_0.aig` |
| 17 | 143 | `seed8/gpu/critical/critical/L13/d19_sweep` | `d19_sweep.aig` |
| 18 | 138 | `seed12/hybrid/refine/refine/p0c8` | `ex261_care8.aig` |
| 19 | 137 | `seed9/gpu/wire/wire/d20n140l20i0/d19_polish` | `d19_polish.aig` |
| 20 | 136 | `seed9/gpu/wire/wire/d20n140l20i0/d20_polish` | `d20_polish.aig` |
| 26 | 135 | `seed12/hybrid/fuse/fuse/depth29` | `ex261_depth29.aig` |
| 29 | 134 | `seed14/hybrid/repeat/repeat/d26c34r20` | `ex261_d26c34r20.aig` |

### ex262

score 112.93 · VBS depths 15 · covered 15 · front steps 10 · min depth 13 (954 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 954 | `seed14/hybrid/closing/closing/area13` | `ex262_area13.aig` |
| 14 | 904 | `seed14/hybrid/closing/closing/area14` | `ex262_area14.aig` |
| 15 | 521 | `seed14/hybrid/retry/retry/d15p2` | `ex262_d15p2.aig` |
| 16 | 235 | `seed14/hybrid/ctrl/ctrl/cutsd16` | `ex262d16cuts0.aig` |
| 17 | 229 | `seed14/hybrid/expand/expand/d17p4` | `ex262_d17p4.aig` |
| 18 | 223 | `seed14/hybrid/expand/expand/d18p4` | `ex262_d18p4.aig` |
| 19 | 221 | `seed14/hybrid/expand/expand/d17p2` | `ex262_d17p2.aig` |
| 20 | 220 | `seed14/hybrid/walk/walk/d18c20p15` | `ex262_d18c20p15.aig` |
| 21 | 217 | `seed14/hybrid/neighbor/neighbor/d19i2` | `ex262d19i2.aig` |
| 23 | 215 | `seed14/hybrid/walk/walk/d21c33p12` | `ex262_d21c33p12.aig` |

### ex263

score 95.41 · VBS depths 17 · covered 17 · front steps 16 · min depth 15 (4918 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 4918 | `seed14/hybrid/closing/closing/area15` | `ex263_area15.aig` |
| 16 | 900 | `seed14/hybrid/expand/expand/d16p2` | `ex263_d16p2.aig` |
| 17 | 351 | `seed14/hybrid/neighbor/neighbor/d17i0` | `ex263d17i0.aig` |
| 18 | 337 | `seed14/hybrid/retry/retry/d18p4` | `ex263_d18p4.aig` |
| 19 | 329 | `seed14/hybrid/closing/closing/area19` | `ex263_area19.aig` |
| 20 | 327 | `seed14/hybrid/neighbor/neighbor/d19i2` | `ex263d19i2.aig` |
| 21 | 320 | `seed12/hybrid/extract/extract/d21r2` | `ex263-21.aig` |
| 22 | 318 | `seed14/hybrid/repeat/repeat/d20c22r6` | `ex263_d20c22r6.aig` |
| 23 | 316 | `seed13/hybrid/repeat/repeat/d21c23r4` | `ex263_d21c23r4.aig` |
| 24 | 314 | `seed14/hybrid/neighbor/neighbor/d21i3` | `ex263d21i3.aig` |
| 25 | 312 | `seed14/hybrid/local/local/area26` | `ex263_area26.aig` |
| 26 | 311 | `seed14/hybrid/expand/expand/d25p1` | `ex263_d25p1.aig` |
| 27 | 310 | `seed14/hybrid/local/local/area28` | `ex263_area28.aig` |
| 28 | 309 | `seed14/hybrid/retry/retry/d26p5` | `ex263_d26p5.aig` |
| 74 | 307 | `seed14/hybrid/local/local/depth74` | `ex263_depth74.aig` |
| 75 | 306 | `seed14/hybrid/local/local/area75` | `ex263_area75.aig` |

### ex264

score 108.81 · VBS depths 21 · covered 21 · front steps 17 · min depth 17 (24448 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 24448 | `seed7/hybrid/wide/remap/L17` | `ex264_l17.aig` |
| 18 | 956 | `seed14/hybrid/expand/expand/d18p1` | `ex264_d18p1.aig` |
| 19 | 466 | `seed14/hybrid/retry/retry/d19p0` | `ex264_d19p0.aig` |
| 20 | 444 | `seed14/hybrid/divisors/divisors/area20` | `ex264_area20.aig` |
| 21 | 437 | `seed14/hybrid/sprint/sprint/d20p1` | `ex264_d20p1.aig` |
| 22 | 435 | `seed14/hybrid/retry/retry/d20p2` | `ex264_d20p2.aig` |
| 23 | 433 | `seed14/hybrid/retry/retry/d23p0` | `ex264_d23p0.aig` |
| 24 | 430 | `seed14/hybrid/retry/retry/d23p1` | `ex264_d23p1.aig` |
| 25 | 429 | `seed14/hybrid/retry/retry/d23p2` | `ex264_d23p2.aig` |
| 26 | 427 | `seed14/hybrid/sprint/sprint/d26p0` | `ex264_d26p0.aig` |
| 27 | 425 | `seed14/hybrid/sprint/sprint/d27p0` | `ex264_d27p0.aig` |
| 28 | 424 | `seed14/hybrid/sprint/sprint/d27p1` | `ex264_d27p1.aig` |
| 29 | 423 | `seed14/hybrid/sprint/sprint/d27p2` | `ex264_d27p2.aig` |
| 30 | 422 | `seed14/hybrid/sprint/sprint/d27p3` | `ex264_d27p3.aig` |
| 31 | 420 | `seed14/hybrid/retry/retry/d29p3` | `ex264_d29p3.aig` |
| 32 | 418 | `seed14/hybrid/sprint/sprint/d31p2` | `ex264_d31p2.aig` |
| 54 | 417 | `seed12/hybrid/refine/refine/p0c14` | `ex264_care14.aig` |

### ex265

score 92.33 · VBS depths 6 · covered 6 · front steps 4 · min depth 6 (54 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 54 | `seed14/hybrid/neighbor/neighbor/d6i2` | `ex265d6i2.aig` |
| 7 | 42 | `seed9/gpu/wire/wire/d8n43l8i0/d10_polish` | `d10_polish.aig` |
| 11 | 40 | `seed14/hybrid/neighbor/neighbor/d11i0` | `ex265d11i0.aig` |
| 14 | 39 | `gpu-smooth-plus/L15/plus0_sweep` | `plus0_sweep.aig` |

### ex266

score 89.75 · VBS depths 12 · covered 12 · front steps 12 · min depth 8 (139 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 139 | `seed14/hybrid/expand/expand/d8p6` | `ex266_d8p6.aig` |
| 9 | 95 | `seed14/hybrid/further/further/d9p0` | `ex266_d9p0.aig` |
| 11 | 93 | `seed14/hybrid/retry/retry/d11p2` | `ex266_d11p2.aig` |
| 12 | 88 | `seed14/hybrid/local/local/area12` | `ex266_area12.aig` |
| 13 | 87 | `seed13/hybrid/repeat/repeat/d12c13r9` | `ex266_d12c13r9.aig` |
| 15 | 86 | `seed14/hybrid/further/further/d13p2` | `ex266_d13p2.aig` |
| 16 | 83 | `seed14/hybrid/further/further/d16p4` | `ex266_d16p4.aig` |
| 17 | 82 | `seed12/hybrid/finalmix/finalmix/depth18` | `ex266_depth18.aig` |
| 18 | 80 | `seed12/hybrid/extract/extract/d18r2` | `ex266-18.aig` |
| 20 | 79 | `seed9/hybrid/wire/wire/d18n85l20i1` | `ex266_5_20_1.aig` |
| 21 | 77 | `seed14/hybrid/sprint/sprint/d21p0` | `ex266_d21p0.aig` |
| 22 | 75 | `seed14/hybrid/sprint/sprint/d22p0` | `ex266_d22p0.aig` |

### ex267

score 95.19 · VBS depths 21 · covered 21 · front steps 24 · min depth 10 (287 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 287 | `seed14/hybrid/further/further/d10p2` | `ex267_d10p2.aig` |
| 11 | 251 | `seed14/hybrid/further/further/d11p2` | `ex267_d11p2.aig` |
| 12 | 208 | `seed14/hybrid/repeat/repeat/d12c12r19` | `ex267_d12c12r19.aig` |
| 13 | 202 | `seed14/hybrid/walk/walk/d12c13p26` | `ex267_d12c13p26.aig` |
| 14 | 198 | `seed14/hybrid/further/further/d13p9` | `ex267_d13p9.aig` |
| 15 | 166 | `seed14/hybrid/further/further/d15p0` | `ex267_d15p0.aig` |
| 16 | 157 | `seed14/hybrid/neighbor/neighbor/d16i2` | `ex267d16i2.aig` |
| 17 | 149 | `seed14/hybrid/retry/retry/d17p0` | `ex267_d17p0.aig` |
| 18 | 147 | `seed14/hybrid/retry/retry/d17p1` | `ex267_d17p1.aig` |
| 19 | 146 | `seed14/hybrid/retry/retry/d17p2` | `ex267_d17p2.aig` |
| 20 | 143 | `seed14/hybrid/further/further/d20p0` | `ex267_d20p0.aig` |
| 21 | 142 | `seed14/hybrid/further/further/d21p0` | `ex267_d21p0.aig` |
| 23 | 140 | `seed14/hybrid/further/further/d21p3` | `ex267_d21p3.aig` |
| 26 | 136 | `seed14/hybrid/neighbor/neighbor/d26i3` | `ex267d26i3.aig` |
| 27 | 132 | `seed14/hybrid/neighbor/neighbor/d27i1` | `ex267d27i1.aig` |
| 28 | 130 | `seed14/hybrid/refine/refine/p0c12` | `ex267_care12.aig` |
| 29 | 128 | `seed14/hybrid/neighbor/neighbor/d29i2` | `ex267d29i2.aig` |
| 30 | 125 | `seed14/hybrid/fusion/fusion/area30` | `ex267_area30.aig` |
| 31 | 124 | `seed14/hybrid/expand/expand/d30p1` | `ex267_d30p1.aig` |
| 32 | 122 | `seed14/hybrid/retry/retry/d30p5` | `ex267_d30p5.aig` |
| 33 | 121 | `seed14/hybrid/further/further/d32p1` | `ex267_d32p1.aig` |
| 34 | 120 | `seed14/hybrid/further/further/d32p2` | `ex267_d32p2.aig` |
| 35 | 119 | `seed14/hybrid/closing/closing/area36` | `ex267_area36.aig` |
| 38 | 118 | `seed14/hybrid/ctrl/ctrl/cutsd39` | `ex267d39cuts2.aig` |

### ex268

score 99.47 · VBS depths 30 · covered 30 · front steps 31 · min depth 12 (550 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 550 | `seed14/hybrid/retry/retry/d12p0` | `ex268_d12p0.aig` |
| 13 | 519 | `seed14/hybrid/sprint/sprint/d13p4` | `ex268_d13p4.aig` |
| 14 | 348 | `seed14/hybrid/retry/retry/d14p0` | `ex268_d14p0.aig` |
| 15 | 340 | `seed14/hybrid/retry/retry/d15p4` | `ex268_d15p4.aig` |
| 16 | 328 | `seed14/hybrid/sprint/sprint/d16p4` | `ex268_d16p4.aig` |
| 17 | 319 | `seed14/hybrid/sprint/sprint/d17p0` | `ex268_d17p0.aig` |
| 18 | 313 | `seed14/hybrid/neighbor/neighbor/d18i0` | `ex268d18i0.aig` |
| 19 | 308 | `seed14/hybrid/expand/expand/d19p4` | `ex268_d19p4.aig` |
| 20 | 306 | `seed14/hybrid/sprint/sprint/d19p5` | `ex268_d19p5.aig` |
| 21 | 268 | `seed14/hybrid/repeat/repeat/d21c21r16` | `ex268_d21c21r16.aig` |
| 22 | 230 | `seed14/hybrid/expand/expand/d22p0` | `ex268_d22p0.aig` |
| 23 | 225 | `seed14/hybrid/neighbor/neighbor/d23i0` | `ex268d23i0.aig` |
| 24 | 222 | `seed14/hybrid/fusion/fusion/area24` | `ex268_area24.aig` |
| 25 | 220 | `seed14/hybrid/sprint/sprint/d25p4` | `ex268_d25p4.aig` |
| 35 | 215 | `seed14/hybrid/expand/expand/d35p1` | `ex268_d35p1.aig` |
| 36 | 195 | `seed14/hybrid/neighbor/neighbor/d36i0` | `ex268d36i0.aig` |
| 37 | 188 | `seed14/hybrid/fusion/fusion/area37` | `ex268_area37.aig` |
| 38 | 185 | `seed14/hybrid/repeat/repeat/d37c38r5` | `ex268_d37c38r5.aig` |
| 39 | 183 | `seed14/hybrid/cuts/cuts/d39p2` | `ex268_d39p2.aig` |
| 40 | 181 | `seed14/hybrid/retry/retry/d39p1` | `ex268_d39p1.aig` |
| 41 | 179 | `seed14/hybrid/sprint/sprint/d40p1` | `ex268_d40p1.aig` |
| 42 | 178 | `seed14/hybrid/sprint/sprint/d40p2` | `ex268_d40p2.aig` |
| 43 | 177 | `seed14/hybrid/sprint/sprint/d40p3` | `ex268_d40p3.aig` |
| 45 | 176 | `seed14/hybrid/neighbor/neighbor/d42i1` | `ex268d42i1.aig` |
| 46 | 175 | `seed14/hybrid/relax/relax/d43c46r1` | `ex268_d43c46r1.aig` |
| 47 | 174 | `seed14/hybrid/walk/walk/d42c47p11` | `ex268_d42c47p11.aig` |
| 48 | 173 | `seed14/hybrid/expand/expand/d46p2` | `ex268_d46p2.aig` |
| 50 | 171 | `seed12/hybrid/flex/flex/d50p1` | `ex268_d50p1.aig` |
| 51 | 170 | `seed12/hybrid/flex/flex/d51p2` | `ex268_d51p2.aig` |
| 52 | 169 | `seed14/hybrid/relax/relax/d50c55r7` | `ex268_d50c55r7.aig` |
| 55 | 168 | `seed14/hybrid/local/local/area56` | `ex268_area56.aig` |

### ex269

score 110.08 · VBS depths 50 · covered 50 · front steps 44 · min depth 14 (1358 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 1358 | `seed14/hybrid/expand/expand/d14p1` | `ex269_d14p1.aig` |
| 15 | 1216 | `seed14/hybrid/closing/closing/area15` | `ex269_area15.aig` |
| 16 | 1207 | `seed14/hybrid/expand/expand/d15p1` | `ex269_d15p1.aig` |
| 18 | 1176 | `seed14/hybrid/closing/closing/area18` | `ex269_area18.aig` |
| 19 | 509 | `seed14/hybrid/sprint/sprint/d19p4` | `ex269_d19p4.aig` |
| 20 | 487 | `seed14/hybrid/sprint/sprint/d20p0` | `ex269_d20p0.aig` |
| 21 | 476 | `seed14/hybrid/sprint/sprint/d21p4` | `ex269_d21p4.aig` |
| 22 | 470 | `seed14/hybrid/sprint/sprint/d22p4` | `ex269_d22p4.aig` |
| 23 | 469 | `seed14/hybrid/sprint/sprint/d22p1` | `ex269_d22p1.aig` |
| 24 | 461 | `seed14/hybrid/retry/retry/d24p1` | `ex269_d24p1.aig` |
| 25 | 346 | `seed14/hybrid/closing/closing/area25` | `ex269_area25.aig` |
| 26 | 328 | `seed14/hybrid/sprint/sprint/d26p0` | `ex269_d26p0.aig` |
| 27 | 321 | `seed14/hybrid/closing/closing/area27` | `ex269_area27.aig` |
| 28 | 319 | `seed14/hybrid/closing/closing/area28` | `ex269_area28.aig` |
| 29 | 316 | `seed14/hybrid/retry/retry/d29p4` | `ex269_d29p4.aig` |
| 30 | 314 | `seed14/hybrid/sprint/sprint/d30p0` | `ex269_d30p0.aig` |
| 32 | 312 | `seed14/hybrid/closing/closing/area32` | `ex269_area32.aig` |
| 33 | 305 | `seed14/hybrid/retry/retry/d33p4` | `ex269_d33p4.aig` |
| 35 | 304 | `seed14/hybrid/expand/expand/d33p2` | `ex269_d33p2.aig` |
| 37 | 303 | `seed14/hybrid/walk/walk/d37c45p1` | `ex269_d37c45p1.aig` |
| 38 | 302 | `seed14/hybrid/sprint/sprint/d37p1` | `ex269_d37p1.aig` |
| 46 | 269 | `seed14/hybrid/closing/closing/area46` | `ex269_area46.aig` |
| 47 | 263 | `seed14/hybrid/closing/closing/area47` | `ex269_area47.aig` |
| 48 | 259 | `seed14/hybrid/sprint/sprint/d47p1` | `ex269_d47p1.aig` |
| 49 | 257 | `seed14/hybrid/closing/closing/area49` | `ex269_area49.aig` |
| 50 | 255 | `seed14/hybrid/closing/closing/area50` | `ex269_area50.aig` |
| 51 | 253 | `seed14/hybrid/closing/closing/area51` | `ex269_area51.aig` |
| 52 | 251 | `seed14/hybrid/closing/closing/area52` | `ex269_area52.aig` |
| 53 | 250 | `seed14/hybrid/closing/closing/area53` | `ex269_area53.aig` |
| 54 | 247 | `seed14/hybrid/closing/closing/area54` | `ex269_area54.aig` |
| 55 | 246 | `seed14/hybrid/closing/closing/area55` | `ex269_area55.aig` |
| 56 | 245 | `seed14/hybrid/closing/closing/area56` | `ex269_area56.aig` |
| 57 | 243 | `seed14/hybrid/sprint/sprint/d57p0` | `ex269_d57p0.aig` |
| 58 | 240 | `seed14/hybrid/closing/closing/area58` | `ex269_area58.aig` |
| 60 | 239 | `seed14/hybrid/sprint/sprint/d58p2` | `ex269_d58p2.aig` |
| 61 | 238 | `seed14/hybrid/retry/retry/d61p0` | `ex269_d61p0.aig` |
| 63 | 237 | `seed14/hybrid/sprint/sprint/d61p2` | `ex269_d61p2.aig` |
| 66 | 235 | `seed14/hybrid/closing/closing/area66` | `ex269_area66.aig` |
| 70 | 234 | `seed14/hybrid/divisors/divisors/area70` | `ex269_area70.aig` |
| 71 | 232 | `seed14/hybrid/sprint/sprint/d70p1` | `ex269_d70p1.aig` |
| 72 | 231 | `seed14/hybrid/expand/expand/d71p1` | `ex269_d71p1.aig` |
| 73 | 229 | `seed14/hybrid/retry/retry/d73p4` | `ex269_d73p4.aig` |
| 74 | 228 | `seed14/hybrid/sprint/sprint/d73p1` | `ex269_d73p1.aig` |
| 83 | 227 | `seed14/hybrid/local/local/area85` | `ex269_area85.aig` |

### ex270

score 103.23 · VBS depths 13 · covered 13 · front steps 12 · min depth 8 (337 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 337 | `seed14/hybrid/retry/retry/d8p2` | `ex270_d8p2.aig` |
| 9 | 260 | `seed14/hybrid/sprint/sprint/d9p3` | `ex270_d9p3.aig` |
| 10 | 218 | `seed14/hybrid/cuts/cuts/d10p1` | `ex270_d10p1.aig` |
| 11 | 173 | `seed14/hybrid/retry/retry/d11p0` | `ex270_d11p0.aig` |
| 12 | 164 | `seed14/hybrid/refine/refine/p1c4` | `ex270_care4.aig` |
| 13 | 152 | `seed14/hybrid/retry/retry/d12p8` | `ex270_d12p8.aig` |
| 14 | 150 | `seed14/hybrid/sprint/sprint/d13p1` | `ex270_d13p1.aig` |
| 15 | 145 | `seed14/hybrid/sprint/sprint/d13p7` | `ex270_d13p7.aig` |
| 16 | 142 | `seed14/hybrid/walk/walk/d16c19p1` | `ex270_d16c19p1.aig` |
| 17 | 141 | `seed14/hybrid/expand/expand/d16p1` | `ex270_d16p1.aig` |
| 18 | 139 | `seed14/hybrid/retry/retry/d16p5` | `ex270_d16p5.aig` |
| 20 | 138 | `seed14/hybrid/repeat/repeat/d16c20r3` | `ex270_d16c20r3.aig` |

### ex271

score 113.40 · VBS depths 30 · covered 30 · front steps 20 · min depth 11 (1004 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 1004 | `seed14/hybrid/expand/expand/d11p0` | `ex271_d11p0.aig` |
| 12 | 830 | `seed14/hybrid/expand/expand/d12p2` | `ex271_d12p2.aig` |
| 13 | 682 | `seed14/hybrid/retry/retry/d13p2` | `ex271_d13p2.aig` |
| 14 | 537 | `seed14/hybrid/retry/retry/d14p1` | `ex271_d14p1.aig` |
| 15 | 298 | `seed14/hybrid/retry/retry/d15p0` | `ex271_d15p0.aig` |
| 16 | 284 | `seed14/hybrid/expand/expand/d16p4` | `ex271_d16p4.aig` |
| 17 | 279 | `seed14/hybrid/repeat/repeat/d16c17r8` | `ex271_d16c17r8.aig` |
| 18 | 274 | `seed14/hybrid/neighbor/neighbor/d17i2` | `ex271d17i2.aig` |
| 19 | 267 | `seed14/hybrid/neighbor/neighbor/d19i0` | `ex271d19i0.aig` |
| 20 | 266 | `seed14/hybrid/expand/expand/d19p1` | `ex271_d19p1.aig` |
| 21 | 265 | `seed14/hybrid/cuts/cuts/d21p1` | `ex271_d21p1.aig` |
| 22 | 262 | `seed14/hybrid/neighbor/neighbor/d19i1` | `ex271d19i1.aig` |
| 23 | 261 | `seed14/hybrid/retry/retry/d21p2` | `ex271_d21p2.aig` |
| 24 | 258 | `seed14/hybrid/walk/walk/d19c24p5` | `ex271_d19c24p5.aig` |
| 25 | 257 | `seed14/hybrid/expand/expand/d24p1` | `ex271_d24p1.aig` |
| 26 | 256 | `seed14/hybrid/local/local/area27` | `ex271_area27.aig` |
| 27 | 255 | `seed14/hybrid/retry/retry/d24p3` | `ex271_d24p3.aig` |
| 28 | 254 | `seed14/hybrid/repeat/repeat/d21c28r10` | `ex271_d21c28r10.aig` |
| 29 | 253 | `seed14/hybrid/walk/walk/d28c40p17` | `ex271_d28c40p17.aig` |
| 30 | 252 | `seed14/hybrid/neighbor/neighbor/d24i3` | `ex271d24i3.aig` |

### ex272

score 126.36 · VBS depths 22 · covered 22 · front steps 24 · min depth 13 (3093 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3093 | `seed14/hybrid/local/local/area13` | `ex272_area13.aig` |
| 14 | 2621 | `seed14/hybrid/local/local/area14` | `ex272_area14.aig` |
| 15 | 2070 | `seed14/hybrid/fusion/fusion/area15` | `ex272_area15.aig` |
| 16 | 1615 | `seed14/hybrid/middle/middle/d16p0` | `ex272_d16p0.aig` |
| 17 | 481 | `seed14/hybrid/sprint/sprint/d17p0` | `ex272_d17p0.aig` |
| 18 | 456 | `seed14/hybrid/closing/closing/area18` | `ex272_area18.aig` |
| 19 | 440 | `seed14/hybrid/sprint/sprint/d19p0` | `ex272_d19p0.aig` |
| 20 | 432 | `seed14/hybrid/retry/retry/d20p4` | `ex272_d20p4.aig` |
| 21 | 429 | `seed14/hybrid/closing/closing/area21` | `ex272_area21.aig` |
| 22 | 424 | `seed14/hybrid/retry/retry/d22p0` | `ex272_d22p0.aig` |
| 23 | 420 | `seed14/hybrid/sprint/sprint/d23p4` | `ex272_d23p4.aig` |
| 24 | 419 | `seed14/hybrid/neighbor/neighbor/d24i0` | `ex272d24i0.aig` |
| 25 | 418 | `seed14/hybrid/neighbor/neighbor/d22i1` | `ex272d22i1.aig` |
| 26 | 412 | `seed14/hybrid/closing/closing/area26` | `ex272_area26.aig` |
| 27 | 410 | `seed14/hybrid/sprint/sprint/d26p1` | `ex272_d26p1.aig` |
| 28 | 408 | `seed14/hybrid/closing/closing/area28` | `ex272_area28.aig` |
| 29 | 407 | `seed14/hybrid/closing/closing/area29` | `ex272_area29.aig` |
| 31 | 406 | `seed14/hybrid/fusion/fusion/area31` | `ex272_area31.aig` |
| 32 | 403 | `seed14/hybrid/expand/expand/d31p1` | `ex272_d31p1.aig` |
| 33 | 398 | `seed14/hybrid/closing/closing/area33` | `ex272_area33.aig` |
| 35 | 397 | `seed14/hybrid/expand/expand/d33p2` | `ex272_d33p2.aig` |
| 36 | 395 | `seed14/hybrid/closing/closing/area36` | `ex272_area36.aig` |
| 37 | 394 | `seed14/hybrid/closing/closing/area37` | `ex272_area37.aig` |
| 38 | 393 | `seed14/hybrid/retry/retry/d40p0` | `ex272_d40p0.aig` |

### ex273

score 116.13 · VBS depths 23 · covered 23 · front steps 33 · min depth 15 (9964 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 15 | 9964 | `seed11/hybrid/remap/remap/L15` | `ex273_l15.aig` |
| 16 | 8473 | `seed14/hybrid/closing/closing/area16` | `ex273_area16.aig` |
| 17 | 6847 | `seed14/hybrid/closing/closing/area17` | `ex273_area17.aig` |
| 18 | 3815 | `seed14/hybrid/closing/closing/area18` | `ex273_area18.aig` |
| 19 | 708 | `seed14/hybrid/retry/retry/d19p2` | `ex273_d19p2.aig` |
| 20 | 668 | `seed14/hybrid/expand/expand/d20p0` | `ex273_d20p0.aig` |
| 21 | 646 | `seed14/hybrid/retry/retry/d20p1` | `ex273_d20p1.aig` |
| 22 | 635 | `seed14/hybrid/retry/retry/d22p0` | `ex273_d22p0.aig` |
| 23 | 627 | `seed14/hybrid/fusion/fusion/area23` | `ex273_area23.aig` |
| 24 | 617 | `seed14/hybrid/retry/retry/d24p0` | `ex273_d24p0.aig` |
| 25 | 612 | `seed14/hybrid/retry/retry/d24p1` | `ex273_d24p1.aig` |
| 26 | 607 | `seed14/hybrid/retry/retry/d24p2` | `ex273_d24p2.aig` |
| 27 | 605 | `seed14/hybrid/closing/closing/depth35` | `ex273_depth35.aig` |
| 28 | 603 | `seed14/hybrid/expand/expand/d28p0` | `ex273_d28p0.aig` |
| 29 | 601 | `seed14/hybrid/walk/walk/d29c41p2` | `ex273_d29c41p2.aig` |
| 30 | 600 | `seed14/hybrid/expand/expand/d28p2` | `ex273_d28p2.aig` |
| 31 | 598 | `seed14/hybrid/closing/closing/area31` | `ex273_area31.aig` |
| 32 | 596 | `seed14/hybrid/neighbor/neighbor/d32i0` | `ex273d32i0.aig` |
| 33 | 593 | `seed14/hybrid/expand/expand/d32p1` | `ex273_d32p1.aig` |
| 34 | 590 | `seed14/hybrid/expand/expand/d32p2` | `ex273_d32p2.aig` |
| 35 | 589 | `seed14/hybrid/expand/expand/d32p3` | `ex273_d32p3.aig` |
| 36 | 588 | `seed14/hybrid/retry/retry/d33p3` | `ex273_d33p3.aig` |
| 37 | 587 | `seed14/hybrid/retry/retry/d34p3` | `ex273_d34p3.aig` |
| 38 | 586 | `seed14/hybrid/retry/retry/d35p3` | `ex273_d35p3.aig` |
| 40 | 583 | `seed14/hybrid/retry/retry/d40p0` | `ex273_d40p0.aig` |
| 41 | 582 | `seed14/hybrid/expand/expand/d40p1` | `ex273_d40p1.aig` |
| 42 | 581 | `seed14/hybrid/closing/closing/area43` | `ex273_area43.aig` |
| 43 | 580 | `seed14/hybrid/retry/retry/d40p3` | `ex273_d40p3.aig` |
| 44 | 578 | `seed14/hybrid/expand/expand/d44p0` | `ex273_d44p0.aig` |
| 45 | 577 | `seed14/hybrid/expand/expand/d44p1` | `ex273_d44p1.aig` |
| 46 | 576 | `seed14/hybrid/expand/expand/d46p0` | `ex273_d46p0.aig` |
| 47 | 575 | `seed14/hybrid/expand/expand/d48p4` | `ex273_d48p4.aig` |
| 49 | 574 | `seed14/hybrid/neighbor/neighbor/d49i0` | `ex273d49i0.aig` |

### ex274

score 118.97 · VBS depths 29 · covered 29 · front steps 25 · min depth 17 (32983 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 17 | 32983 | `seed10/gpu/sqmix/sqmix/L17+abc/dmin_polish` | `dmin_polish.aig` |
| 18 | 25850 | `seed14/hybrid/remap/remap/L18` | `ex274_l18.aig` |
| 19 | 17517 | `seed10/hybrid/cone-beam/cone-beam/w20-l19` | `ex274_beam20_l19.aig` |
| 20 | 975 | `seed14/hybrid/expand/expand/d20p1` | `ex274_d20p1.aig` |
| 21 | 921 | `seed14/hybrid/expand/expand/d21p0` | `ex274_d21p0.aig` |
| 22 | 904 | `seed14/hybrid/closing/closing/area22` | `ex274_area22.aig` |
| 23 | 889 | `seed14/hybrid/closing/closing/area23` | `ex274_area23.aig` |
| 24 | 874 | `seed14/hybrid/closing/closing/area24` | `ex274_area24.aig` |
| 25 | 848 | `seed14/hybrid/closing/closing/area25` | `ex274_area25.aig` |
| 26 | 836 | `seed14/hybrid/closing/closing/area26` | `ex274_area26.aig` |
| 27 | 828 | `seed14/hybrid/middle/middle/d27p0` | `ex274_d27p0.aig` |
| 28 | 821 | `seed14/hybrid/closing/closing/area28` | `ex274_area28.aig` |
| 29 | 820 | `seed14/hybrid/expand/expand/d28p1` | `ex274_d28p1.aig` |
| 30 | 818 | `seed14/hybrid/expand/expand/d28p2` | `ex274_d28p2.aig` |
| 31 | 817 | `seed14/hybrid/expand/expand/d29p2` | `ex274_d29p2.aig` |
| 32 | 816 | `seed14/hybrid/middle/middle/d31p1` | `ex274_d31p1.aig` |
| 33 | 814 | `seed14/hybrid/closing/closing/area33` | `ex274_area33.aig` |
| 36 | 811 | `seed14/hybrid/expand/expand/d36p0` | `ex274_d36p0.aig` |
| 37 | 809 | `seed14/hybrid/expand/expand/d36p1` | `ex274_d36p1.aig` |
| 38 | 807 | `seed14/hybrid/middle/middle/d36p2` | `ex274_d36p2.aig` |
| 40 | 805 | `seed14/hybrid/expand/expand/d40p0` | `ex274_d40p0.aig` |
| 41 | 802 | `seed14/hybrid/closing/closing/area41` | `ex274_area41.aig` |
| 42 | 800 | `seed14/hybrid/closing/closing/area42` | `ex274_area42.aig` |
| 45 | 798 | `seed14/hybrid/expand/expand/d44p1` | `ex274_d44p1.aig` |
| 46 | 797 | `seed14/hybrid/expand/expand/d44p2` | `ex274_d44p2.aig` |

### ex275

score 95.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (35 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 35 | `seed9/gpu/wire/wire/d6n36l6i0/d7_sweep` | `d7_sweep.aig` |
| 7 | 33 | `seed14/hybrid/expand/expand/d7p5` | `ex275_d7p5.aig` |

### ex276

score 84.33 · VBS depths 9 · covered 9 · front steps 8 · min depth 8 (82 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 82 | `seed13/hybrid/tightcare/tightcare/d8p6` | `ex276d8p6.aig` |
| 9 | 75 | `seed14/hybrid/neighbor/neighbor/d9i1` | `ex276d9i1.aig` |
| 10 | 73 | `seed14/hybrid/walk/walk/d10c11p1` | `ex276_d10c11p1.aig` |
| 11 | 72 | `seed12/hybrid/extract/extract/d11r3` | `ex276-11.aig` |
| 12 | 71 | `seed11/hybrid/care/care/d15i5n3` | `ex276_d15i5n3.aig` |
| 18 | 70 | `seed12/hybrid/fuse/fuse/area19` | `ex276_area19.aig` |
| 19 | 64 | `seed14/hybrid/expand/expand/d19p4` | `ex276_d19p4.aig` |
| 20 | 63 | `seed14/hybrid/closing/closing/area21` | `ex276_area21.aig` |

### ex277

score 81.89 · VBS depths 19 · covered 19 · front steps 18 · min depth 10 (187 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 187 | `seed14/hybrid/further/further/d10p0` | `ex277_d10p0.aig` |
| 11 | 182 | `seed14/hybrid/walk/walk/d11c11p4` | `ex277_d11c11p4.aig` |
| 12 | 173 | `seed14/hybrid/refine/refine/p1c2` | `ex277_care2.aig` |
| 13 | 168 | `seed14/hybrid/sprint/sprint/d13p0` | `ex277_d13p0.aig` |
| 14 | 166 | `seed14/hybrid/further/further/d12p6` | `ex277_d12p6.aig` |
| 15 | 161 | `seed14/hybrid/neighbor/neighbor/d15i1` | `ex277d15i1.aig` |
| 16 | 152 | `seed14/hybrid/further/further/d16p0` | `ex277_d16p0.aig` |
| 17 | 143 | `seed14/hybrid/further/further/d17p2` | `ex277_d17p2.aig` |
| 18 | 131 | `seed14/hybrid/repeat/repeat/d18c18r18` | `ex277_d18c18r18.aig` |
| 19 | 128 | `seed14/hybrid/walk/walk/d18c20p22` | `ex277_d18c20p22.aig` |
| 21 | 126 | `seed14/hybrid/repeat/repeat/d19c21r6` | `ex277_d19c21r6.aig` |
| 22 | 116 | `seed12/hybrid/fuse/fuse/depth25` | `ex277_depth25.aig` |
| 23 | 115 | `seed14/hybrid/local/local/depth28` | `ex277_depth28.aig` |
| 28 | 114 | `seed14/hybrid/closing/closing/area29` | `ex277_area29.aig` |
| 31 | 108 | `seed13/hybrid/divisors/divisors/area31` | `ex277_area31.aig` |
| 34 | 107 | `seed14/hybrid/further/further/d35p4` | `ex277_d35p4.aig` |
| 35 | 106 | `seed14/hybrid/further/further/d35p0` | `ex277_d35p0.aig` |
| 38 | 104 | `seed14/hybrid/closing/closing/area41` | `ex277_area41.aig` |

### ex278

score 90.78 · VBS depths 27 · covered 27 · front steps 31 · min depth 11 (511 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 511 | `seed14/hybrid/sprint/sprint/d11p2` | `ex278_d11p2.aig` |
| 12 | 411 | `seed14/hybrid/further/further/d12p0` | `ex278_d12p0.aig` |
| 13 | 401 | `seed14/hybrid/further/further/d13p0` | `ex278_d13p0.aig` |
| 14 | 394 | `seed14/hybrid/further/further/d14p0` | `ex278_d14p0.aig` |
| 15 | 385 | `seed14/hybrid/further/further/d15p0` | `ex278_d15p0.aig` |
| 16 | 372 | `seed14/hybrid/further/further/d16p6` | `ex278_d16p6.aig` |
| 17 | 289 | `seed14/hybrid/further/further/d17p0` | `ex278_d17p0.aig` |
| 18 | 275 | `seed14/hybrid/further/further/d18p0` | `ex278_d18p0.aig` |
| 19 | 270 | `seed14/hybrid/retry/retry/d19p4` | `ex278_d19p4.aig` |
| 20 | 261 | `seed14/hybrid/further/further/d20p6` | `ex278_d20p6.aig` |
| 21 | 240 | `seed14/hybrid/sprint/sprint/d21p4` | `ex278_d21p4.aig` |
| 22 | 235 | `seed14/hybrid/closing/closing/area22` | `ex278_area22.aig` |
| 23 | 233 | `seed14/hybrid/neighbor/neighbor/d23i0` | `ex278d23i0.aig` |
| 24 | 229 | `seed14/hybrid/retry/retry/d24p5` | `ex278_d24p5.aig` |
| 25 | 204 | `seed14/hybrid/cuts/cuts/d25p0` | `ex278_d25p0.aig` |
| 26 | 197 | `seed14/hybrid/divisors/divisors/area26` | `ex278_area26.aig` |
| 27 | 192 | `seed14/hybrid/further/further/d27p0` | `ex278_d27p0.aig` |
| 29 | 189 | `seed14/hybrid/further/further/d27p5` | `ex278_d27p5.aig` |
| 30 | 188 | `seed14/hybrid/retry/retry/d29p1` | `ex278_d29p1.aig` |
| 31 | 186 | `seed14/hybrid/further/further/d29p2` | `ex278_d29p2.aig` |
| 35 | 182 | `seed13/hybrid/repeat/repeat/d35c35r4` | `ex278_d35c35r4.aig` |
| 36 | 178 | `seed14/hybrid/sprint/sprint/d36p4` | `ex278_d36p4.aig` |
| 37 | 175 | `seed14/hybrid/walk/walk/d36c37p5` | `ex278_d36c37p5.aig` |
| 38 | 173 | `seed12/hybrid/products/products/d38p7` | `ex278_d38p7.aig` |
| 39 | 171 | `seed14/hybrid/neighbor/neighbor/d39i0` | `ex278d39i0.aig` |
| 40 | 170 | `seed14/hybrid/repeat/repeat/d37c40r2` | `ex278_d37c40r2.aig` |
| 42 | 169 | `seed14/hybrid/fusion/fusion/area43` | `ex278_area43.aig` |
| 45 | 164 | `seed13/hybrid/xorcare/xorcare/d45p3` | `ex278_d45p3.aig` |
| 47 | 163 | `seed14/hybrid/sprint/sprint/d45p2` | `ex278_d45p2.aig` |
| 49 | 162 | `seed14/hybrid/fusion/fusion/area53` | `ex278_area53.aig` |
| 51 | 161 | `seed14/hybrid/expand/expand/d49p5` | `ex278_d49p5.aig` |

### ex279

score 92.74 · VBS depths 39 · covered 39 · front steps 43 · min depth 13 (882 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 882 | `seed14/hybrid/expand/expand/d13p0` | `ex279_d13p0.aig` |
| 14 | 861 | `seed14/hybrid/neighbor/neighbor/d14i0` | `ex279d14i0.aig` |
| 15 | 830 | `seed14/hybrid/expand/expand/d15p0` | `ex279_d15p0.aig` |
| 16 | 828 | `seed14/hybrid/expand/expand/d16p0` | `ex279_d16p0.aig` |
| 17 | 817 | `seed14/hybrid/expand/expand/d17p0` | `ex279_d17p0.aig` |
| 18 | 816 | `seed14/hybrid/expand/expand/d17p1` | `ex279_d17p1.aig` |
| 19 | 800 | `seed14/hybrid/middle/middle/d19p2` | `ex279_d19p2.aig` |
| 20 | 455 | `seed14/hybrid/sprint/sprint/d20p0` | `ex279_d20p0.aig` |
| 21 | 432 | `seed14/hybrid/sprint/sprint/d20p2` | `ex279_d20p2.aig` |
| 22 | 419 | `seed14/hybrid/sprint/sprint/d22p4` | `ex279_d22p4.aig` |
| 23 | 406 | `seed14/hybrid/walk/walk/d23c26p2` | `ex279_d23c26p2.aig` |
| 24 | 401 | `seed14/hybrid/retry/retry/d23p1` | `ex279_d23p1.aig` |
| 25 | 395 | `seed14/hybrid/retry/retry/d25p4` | `ex279_d25p4.aig` |
| 26 | 390 | `seed14/hybrid/retry/retry/d26p2` | `ex279_d26p2.aig` |
| 27 | 341 | `seed14/hybrid/retry/retry/d27p0` | `ex279_d27p0.aig` |
| 28 | 335 | `seed14/hybrid/neighbor/neighbor/d28i0` | `ex279d28i0.aig` |
| 29 | 328 | `seed14/hybrid/retry/retry/d29p1` | `ex279_d29p1.aig` |
| 30 | 304 | `seed14/hybrid/expand/expand/d30p4` | `ex279_d30p4.aig` |
| 31 | 295 | `seed14/hybrid/expand/expand/d31p0` | `ex279_d31p0.aig` |
| 32 | 292 | `seed14/hybrid/repeat/repeat/d31c32r6` | `ex279_d31c32r6.aig` |
| 33 | 289 | `seed14/hybrid/closing/closing/area33` | `ex279_area33.aig` |
| 35 | 285 | `seed14/hybrid/fusion/fusion/area35` | `ex279_area35.aig` |
| 36 | 282 | `seed14/hybrid/expand/expand/d36p4` | `ex279_d36p4.aig` |
| 37 | 280 | `seed14/hybrid/retry/retry/d37p0` | `ex279_d37p0.aig` |
| 38 | 279 | `seed14/hybrid/retry/retry/d37p1` | `ex279_d37p1.aig` |
| 40 | 278 | `seed14/hybrid/retry/retry/d37p6` | `ex279_d37p6.aig` |
| 42 | 273 | `seed14/hybrid/retry/retry/d42p0` | `ex279_d42p0.aig` |
| 43 | 268 | `seed14/hybrid/expand/expand/d42p1` | `ex279_d42p1.aig` |
| 44 | 266 | `seed14/hybrid/sprint/sprint/d42p2` | `ex279_d42p2.aig` |
| 45 | 265 | `seed14/hybrid/expand/expand/d42p3` | `ex279_d42p3.aig` |
| 46 | 261 | `seed14/hybrid/retry/retry/d46p0` | `ex279_d46p0.aig` |
| 47 | 259 | `seed12/hybrid/products/products/d47p6` | `ex279_d47p6.aig` |
| 48 | 254 | `seed14/hybrid/relax/relax/d47c48r2` | `ex279_d47c48r2.aig` |
| 49 | 252 | `seed13/hybrid/repeat/repeat/d47c49r2` | `ex279_d47c49r2.aig` |
| 50 | 250 | `seed14/hybrid/sprint/sprint/d49p1` | `ex279_d49p1.aig` |
| 51 | 249 | `seed14/hybrid/neighbor/neighbor/d48i2` | `ex279d48i2.aig` |
| 52 | 248 | `seed13/hybrid/repeat/repeat/d50c52r10` | `ex279_d50c52r10.aig` |
| 53 | 246 | `seed14/hybrid/walk/walk/d48c53p10` | `ex279_d48c53p10.aig` |
| 54 | 242 | `seed14/hybrid/divisors/divisors/area54` | `ex279_area54.aig` |
| 55 | 238 | `seed14/hybrid/neighbor/neighbor/d55i0` | `ex279d55i0.aig` |
| 56 | 235 | `seed14/hybrid/neighbor/neighbor/d55i3` | `ex279d55i3.aig` |
| 57 | 232 | `seed14/hybrid/walk/walk/d58c70p1` | `ex279_d58c70p1.aig` |
| 64 | 230 | `seed14/hybrid/cuts/cuts/d64p3` | `ex279_d64p3.aig` |

### ex280

score 94.10 · VBS depths 10 · covered 10 · front steps 12 · min depth 12 (211 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 211 | `seed14/hybrid/repeat/repeat/d12c12r13` | `ex280_d12c12r13.aig` |
| 13 | 167 | `seed12/hybrid/extract/extract/d13r2` | `ex280-13.aig` |
| 14 | 147 | `seed12/hybrid/flex/flex/d14p2` | `ex280_d14p2.aig` |
| 15 | 146 | `seed13/hybrid/repeat/repeat/d14c15r0` | `ex280_d14c15r0.aig` |
| 16 | 133 | `seed13/hybrid/local/local/area16` | `ex280_area16.aig` |
| 17 | 132 | `seed14/hybrid/repeat/repeat/d16c17r0` | `ex280_d16c17r0.aig` |
| 18 | 128 | `seed13/hybrid/repeat/repeat/d16c18r0` | `ex280_d16c18r0.aig` |
| 19 | 125 | `seed12/hybrid/flex/flex/d19p0` | `ex280_d19p0.aig` |
| 20 | 123 | `seed14/hybrid/extract/extract/d20r3` | `ex280-20.aig` |
| 22 | 113 | `seed11/hybrid/fuse/fuse/tight22` | `ex280_tight22.aig` |
| 24 | 110 | `seed11/hybrid/fuse/fuse/tight24` | `ex280_tight24.aig` |
| 26 | 106 | `structured/pp_ripple_ripple_aoi+abca` | `ex280_pp_ripple_ripple_aoi+abca.aig` |

### ex281

score 92.17 · VBS depths 12 · covered 12 · front steps 15 · min depth 12 (252 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 252 | `seed12/hybrid/products/products/d12p0` | `ex281_d12p0.aig` |
| 13 | 218 | `seed13/hybrid/finalmix/finalmix/area13` | `ex281_area13.aig` |
| 14 | 188 | `seed12/hybrid/flex/flex/d14p0` | `ex281_d14p0.aig` |
| 15 | 177 | `seed14/hybrid/local/local/area15` | `ex281_area15.aig` |
| 16 | 161 | `seed12/hybrid/extract/extract/d16r2` | `ex281-16.aig` |
| 17 | 159 | `seed12/hybrid/flex/flex/d17p2` | `ex281_d17p2.aig` |
| 18 | 147 | `seed13/hybrid/xorcare/xorcare/d18p0` | `ex281_d18p0.aig` |
| 19 | 146 | `seed12/hybrid/extract/extract/d19r2` | `ex281-19.aig` |
| 20 | 142 | `seed12/hybrid/extract/extract/d20r2` | `ex281-20.aig` |
| 21 | 135 | `seed13/hybrid/xorcare/xorcare/d22p6` | `ex281_d22p6.aig` |
| 22 | 132 | `seed14/hybrid/repeat/repeat/d21c22r8` | `ex281_d21c22r8.aig` |
| 23 | 131 | `seed11/hybrid/fuse/fuse/tight23` | `ex281_tight23.aig` |
| 24 | 125 | `seed11/hybrid/exchange/exchange/slack24` | `ex281_slack24.aig` |
| 26 | 119 | `structured/pp_sklansky_direct_aoi+abcds` | `ex281_pp_sklansky_direct_aoi+abcds.aig` |
| 28 | 117 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex282

score 94.58 · VBS depths 12 · covered 12 · front steps 16 · min depth 12 (306 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 306 | `seed14/hybrid/cuts/cuts/d12p1` | `ex282_d12p1.aig` |
| 13 | 286 | `seed14/hybrid/refine/refine/p0c1` | `ex282_care1.aig` |
| 14 | 212 | `seed13/hybrid/finalmix/finalmix/area14` | `ex282_area14.aig` |
| 15 | 196 | `seed14/hybrid/repeat/repeat/d15c15r1` | `ex282_d15c15r1.aig` |
| 16 | 179 | `seed12/hybrid/extract/extract/d16r2` | `ex282-16.aig` |
| 17 | 177 | `seed14/hybrid/retry/retry/d17p0` | `ex282_d17p0.aig` |
| 18 | 164 | `seed14/hybrid/retry/retry/d16p5` | `ex282_d16p5.aig` |
| 19 | 163 | `seed14/hybrid/expand/expand/d17p6` | `ex282_d17p6.aig` |
| 20 | 160 | `seed14/hybrid/retry/retry/d19p1` | `ex282_d19p1.aig` |
| 21 | 153 | `seed12/hybrid/extract/extract/d21r2` | `ex282-21.aig` |
| 22 | 146 | `seed11/hybrid/exchange/exchange/slack22` | `ex282_slack22.aig` |
| 23 | 144 | `seed14/hybrid/walk/walk/d22c23p13` | `ex282_d22c23p13.aig` |
| 24 | 138 | `seed10/hybrid/splice/splice/slack24` | `ex282_slack24.aig` |
| 26 | 132 | `seed10/hybrid/splice/splice/slack26` | `ex282_slack26.aig` |
| 28 | 129 | `structured/pp_sklansky_direct_aoi+abcds` | `ex282_pp_sklansky_direct_aoi+abcds.aig` |
| 30 | 126 | `structured/pp_bk_bk_aoi+abcds` | `ex282_pp_bk_bk_aoi+abcds.aig` |

### ex283

score 91.27 · VBS depths 11 · covered 11 · front steps 16 · min depth 13 (306 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 306 | `seed13/hybrid/refine/refine/p0c0` | `ex283_care0.aig` |
| 14 | 243 | `seed14/hybrid/fusion/fusion/depth15` | `ex283_depth15.aig` |
| 15 | 240 | `seed14/hybrid/walk/walk/d14c15p8` | `ex283_d14c15p8.aig` |
| 16 | 212 | `seed13/hybrid/extract/extract/d16r3` | `ex283-16.aig` |
| 17 | 209 | `seed11/hybrid/fuse/fuse/tight17` | `ex283_tight17.aig` |
| 18 | 189 | `seed13/hybrid/local/local/area18` | `ex283_area18.aig` |
| 19 | 183 | `seed13/hybrid/local/local/area19` | `ex283_area19.aig` |
| 20 | 173 | `seed14/hybrid/cuts/cuts/d20p3` | `ex283_d20p3.aig` |
| 22 | 166 | `seed14/hybrid/repeat/repeat/d22c23r2` | `ex283_d22c23r2.aig` |
| 24 | 160 | `seed12/hybrid/fuse/fuse/depth27` | `ex283_depth27.aig` |
| 25 | 158 | `seed14/hybrid/retry/retry/d25p0` | `ex283_d25p0.aig` |
| 26 | 154 | `seed12/hybrid/flex/flex/d26p2` | `ex283_d26p2.aig` |
| 27 | 151 | `seed12/hybrid/flex/flex/d27p0` | `ex283_d27p0.aig` |
| 28 | 148 | `seed14/hybrid/repeat/repeat/d27c29r8` | `ex283_d27c29r8.aig` |
| 30 | 141 | `seed12/hybrid/extract/extract/d30r2` | `ex283-30.aig` |
| 32 | 137 | `small/plus0_sweep` | `plus0_sweep.aig` |

### ex284

score 92.76 · VBS depths 17 · covered 17 · front steps 15 · min depth 13 (403 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 403 | `seed12/hybrid/flex/flex/d13p1` | `ex284_d13p1.aig` |
| 14 | 328 | `seed14/hybrid/local/local/area15` | `ex284_area15.aig` |
| 16 | 236 | `seed13/hybrid/xorcare/xorcare/d16p3` | `ex284_d16p3.aig` |
| 17 | 229 | `seed14/hybrid/cuts/cuts/d17p0` | `ex284_d17p0.aig` |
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

score 92.50 · VBS depths 4 · covered 4 · front steps 7 · min depth 10 (200 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 200 | `seed14/hybrid/neighbor/neighbor/d10i1` | `ex285d10i1.aig` |
| 11 | 184 | `seed14/hybrid/cuts/cuts/d11p1` | `ex285_d11p1.aig` |
| 12 | 173 | `seed14/hybrid/closing/closing/depth12` | `ex285_depth12.aig` |
| 13 | 168 | `seed14/hybrid/cuts/cuts/d13p2` | `ex285_d13p2.aig` |
| 16 | 165 | `seed14/hybrid/cuts/cuts/d16p2` | `ex285_d16p2.aig` |
| 18 | 164 | `seed14/hybrid/divisors/divisors/area21` | `ex285_area21.aig` |
| 19 | 162 | `seed14/hybrid/sprint/sprint/d20p4` | `ex285_d20p4.aig` |

### ex286

score 90.00 · VBS depths 7 · covered 7 · front steps 4 · min depth 11 (270 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 270 | `seed11/abc/wing/wing/d12+abcg` | `ex286_wing12+abcg.aig` |
| 12 | 210 | `seed11/seed/wing/wing/d12` | `ex286_wing12.aig` |
| 13 | 202 | `seed11/hybrid/fuse/fuse/fast13` | `ex286_fast13.aig` |
| 14 | 186 | `seed11/seed/wing/wing/d14` | `ex286_wing14.aig` |

### ex287

score 94.75 · VBS depths 4 · covered 4 · front steps 5 · min depth 11 (247 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 247 | `seed14/hybrid/ctrl/ctrl/cutsd11` | `ex287d11cuts0.aig` |
| 12 | 223 | `seed14/hybrid/cuts/cuts/d12p2` | `ex287_d12p2.aig` |
| 13 | 209 | `seed14/hybrid/refine/refine/p0fast14` | `ex287_fast14.aig` |
| 14 | 205 | `seed14/hybrid/repeat/repeat/d13c14r5` | `ex287_d13c14r5.aig` |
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

score 89.25 · VBS depths 4 · covered 4 · front steps 4 · min depth 11 (361 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 361 | `seed13/hybrid/extract/extract/d11r3` | `ex289-11.aig` |
| 12 | 287 | `seed14/hybrid/extract/extract/d12r3` | `ex289-12.aig` |
| 13 | 282 | `seed12/hybrid/flex/flex/d13p0` | `ex289_d13p0.aig` |
| 14 | 263 | `seed13/hybrid/extract/extract/d14r3` | `ex289-14.aig` |

### ex290

score 565.25 · VBS depths 4 · covered 4 · front steps 6 · min depth 12 (564 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 564 | `seed14/hybrid/retry/retry/d12p0` | `ex290_d12p0.aig` |
| 13 | 498 | `seed11/hybrid/paircare/paircare/d13i1n0` | `ex290d13i1n0.aig` |
| 14 | 496 | `seed11/hybrid/paircare/paircare/d14i2n0` | `ex290d14i2n0.aig` |
| 15 | 495 | `seed14/hybrid/closing/closing/area16` | `ex290_area16.aig` |
| 16 | 494 | `seed14/hybrid/retry/retry/d16p0` | `ex290_d16p0.aig` |
| 18 | 493 | `seed14/hybrid/sprint/sprint/d16p2` | `ex290_d16p2.aig` |

### ex291

score 818.25 · VBS depths 8 · covered 8 · front steps 5 · min depth 12 (731 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 731 | `seed11/hybrid/care/care/d12i0n0` | `ex291_d12i0n0.aig` |
| 13 | 594 | `fam/sweep4/ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13` | `ex291_ex291_rot_barrel_rev_barrel_rev_barrel_revabcg_9d9b7b_T60_284f9f_T30_7cdd0b_T60-sweep4L13.aig` |
| 14 | 561 | `seed14/hybrid/walk/walk/d14c26p0` | `ex291_d14c26p0.aig` |
| 15 | 557 | `seed14/hybrid/divisors/divisors/area15` | `ex291_area15.aig` |
| 16 | 555 | `seed14/hybrid/closing/closing/area17` | `ex291_area17.aig` |

### ex292

score 960.50 · VBS depths 6 · covered 6 · front steps 4 · min depth 12 (773 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 773 | `seed14/hybrid/expand/expand/d12p1` | `ex292_d12p1.aig` |
| 13 | 641 | `seed13/hybrid/tightcare/tightcare/d13p4` | `ex292d13p4.aig` |
| 14 | 599 | `seed14/hybrid/cuts/cuts/d14p1` | `ex292_d14p1.aig` |
| 15 | 596 | `seed14/hybrid/retry/retry/d15p4` | `ex292_d15p4.aig` |

### ex293

score 1055.50 · VBS depths 2 · covered 2 · front steps 4 · min depth 12 (869 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 869 | `seed13/hybrid/repeat/repeat/d12c12r1` | `ex293_d12c12r1.aig` |
| 13 | 681 | `seed12/hybrid/flexmid/flexmid/d13p0` | `ex293_d13p0.aig` |
| 14 | 638 | `seed12/hybrid/products/products/d14p1` | `ex293_d14p1.aig` |
| 15 | 637 | `seed14/hybrid/retry/retry/d14p1` | `ex293_d14p1.aig` |

### ex294

score 1257.45 · VBS depths 11 · covered 11 · front steps 5 · min depth 12 (929 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 929 | `seed14/hybrid/closing/closing/area12` | `ex294_area12.aig` |
| 13 | 736 | `seed11/hybrid/care/care/d13i1n1` | `ex294_d13i1n1.aig` |
| 14 | 684 | `seed13/hybrid/tightcare/tightcare/d14p0` | `ex294d14p0.aig` |
| 16 | 681 | `seed11/hybrid/exchange/exchange/slack16` | `ex294_slack16.aig` |
| 18 | 680 | `seed14/hybrid/local/local/area23` | `ex294_area23.aig` |

### ex295

score 114.65 · VBS depths 49 · covered 49 · front steps 34 · min depth 13 (8714 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 8714 | `seed14/hybrid/fusion/fusion/area13` | `ex295_area13.aig` |
| 15 | 8533 | `seed14/hybrid/fusion/fusion/area15` | `ex295_area15.aig` |
| 16 | 8210 | `seed14/hybrid/closing/closing/area16` | `ex295_area16.aig` |
| 17 | 8169 | `seed14/hybrid/closing/closing/area17` | `ex295_area17.aig` |
| 18 | 8160 | `seed14/hybrid/closing/closing/area18` | `ex295_area18.aig` |
| 23 | 2538 | `seed14/hybrid/medium/medium/d23c23r0` | `ex295_d23c23r0.aig` |
| 24 | 2143 | `seed14/hybrid/closing/closing/area24` | `ex295_area24.aig` |
| 25 | 2111 | `seed14/hybrid/closing/closing/depth25` | `ex295_depth25.aig` |
| 29 | 2106 | `seed14/hybrid/closing/closing/area29` | `ex295_area29.aig` |
| 30 | 2103 | `seed14/hybrid/closing/closing/area30` | `ex295_area30.aig` |
| 33 | 2095 | `seed14/hybrid/closing/closing/area33` | `ex295_area33.aig` |
| 41 | 2094 | `seed14/hybrid/closing/closing/area43` | `ex295_area43.aig` |
| 49 | 1706 | `seed14/hybrid/target/target/d49i0` | `ex295d49i0.aig` |
| 50 | 1647 | `seed14/hybrid/fusion/fusion/area50` | `ex295_area50.aig` |
| 51 | 1591 | `seed14/hybrid/local/local/area51` | `ex295_area51.aig` |
| 52 | 1553 | `seed14/hybrid/local/local/area52` | `ex295_area52.aig` |
| 53 | 1532 | `seed14/hybrid/local/local/area53` | `ex295_area53.aig` |
| 54 | 1487 | `seed14/hybrid/expand/expand/d53p0` | `ex295_d53p0.aig` |
| 55 | 1393 | `seed14/hybrid/expand/expand/d55p0` | `ex295_d55p0.aig` |
| 56 | 1361 | `seed14/hybrid/expand/expand/d56p0` | `ex295_d56p0.aig` |
| 57 | 1349 | `seed14/hybrid/expand/expand/d56p1` | `ex295_d56p1.aig` |
| 58 | 1331 | `seed14/hybrid/expand/expand/d58p0` | `ex295_d58p0.aig` |
| 59 | 1319 | `seed14/hybrid/expand/expand/d58p1` | `ex295_d58p1.aig` |
| 60 | 1315 | `seed14/hybrid/expand/expand/d60p0` | `ex295_d60p0.aig` |
| 61 | 1285 | `seed14/hybrid/expand/expand/d61p0` | `ex295_d61p0.aig` |
| 62 | 1268 | `seed14/hybrid/expand/expand/d62p0` | `ex295_d62p0.aig` |
| 63 | 1249 | `seed14/hybrid/expand/expand/d63p0` | `ex295_d63p0.aig` |
| 64 | 1246 | `seed14/hybrid/expand/expand/d63p1` | `ex295_d63p1.aig` |
| 68 | 1236 | `seed14/hybrid/closing/closing/area68` | `ex295_area68.aig` |
| 69 | 1226 | `seed14/hybrid/expand/expand/d69p0` | `ex295_d69p0.aig` |
| 70 | 1216 | `seed14/hybrid/expand/expand/d70p0` | `ex295_d70p0.aig` |
| 71 | 1128 | `seed14/hybrid/fusion/fusion/area71` | `ex295_area71.aig` |
| 72 | 1110 | `seed13/hybrid/repeat/repeat/d72c72r0` | `ex295_d72c72r0.aig` |
| 73 | 1092 | `seed13/hybrid/refine/refine/p1c25` | `ex295_care25.aig` |

### ex296

score 94.29 · VBS depths 7 · covered 7 · front steps 25 · min depth 14 (11391 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 11391 | `seed13/hybrid/shallowmix/shallowmix/area14` | `ex296_area14.aig` |
| 15 | 6503 | `seed14/hybrid/local/local/area15` | `ex296_area15.aig` |
| 16 | 6487 | `seed14/hybrid/divisors/divisors/area16` | `ex296_area16.aig` |
| 17 | 6475 | `seed13/hybrid/finalmix/finalmix/area17` | `ex296_area17.aig` |
| 48 | 1261 | `seed14/hybrid/expand/expand/d48p0` | `ex296_d48p0.aig` |
| 49 | 1198 | `seed14/hybrid/expand/expand/d49p0` | `ex296_d49p0.aig` |
| 50 | 1155 | `seed14/hybrid/expand/expand/d50p0` | `ex296_d50p0.aig` |
| 51 | 1131 | `seed14/hybrid/closing/closing/area51` | `ex296_area51.aig` |
| 52 | 1115 | `seed14/hybrid/closing/closing/area52` | `ex296_area52.aig` |
| 53 | 1107 | `seed14/hybrid/expand/expand/d52p1` | `ex296_d52p1.aig` |
| 54 | 1096 | `seed14/hybrid/middle/middle/d53p1` | `ex296_d53p1.aig` |
| 57 | 1080 | `seed14/hybrid/closing/closing/area57` | `ex296_area57.aig` |
| 58 | 1071 | `seed14/hybrid/closing/closing/area58` | `ex296_area58.aig` |
| 59 | 1067 | `seed14/hybrid/closing/closing/area59` | `ex296_area59.aig` |
| 60 | 1062 | `seed14/hybrid/closing/closing/area60` | `ex296_area60.aig` |
| 63 | 1059 | `seed14/hybrid/middle/middle/d62p1` | `ex296_d62p1.aig` |
| 66 | 1055 | `seed14/hybrid/expand/expand/d66p0` | `ex296_d66p0.aig` |
| 67 | 1043 | `seed14/hybrid/expand/expand/d67p0` | `ex296_d67p0.aig` |
| 68 | 1040 | `seed14/hybrid/expand/expand/d68p0` | `ex296_d68p0.aig` |
| 69 | 1037 | `seed14/hybrid/closing/closing/area69` | `ex296_area69.aig` |
| 71 | 1032 | `seed14/hybrid/expand/expand/d71p0` | `ex296_d71p0.aig` |
| 72 | 1030 | `seed14/hybrid/expand/expand/d71p1` | `ex296_d71p1.aig` |
| 73 | 1027 | `seed14/hybrid/expand/expand/d73p0` | `ex296_d73p0.aig` |
| 76 | 1022 | `seed14/hybrid/closing/closing/area77` | `ex296_area77.aig` |
| 77 | 1021 | `seed14/hybrid/closing/closing/area78` | `ex296_area78.aig` |

### ex297

score 185.68 · VBS depths 34 · covered 34 · front steps 30 · min depth 15 (35750 AND)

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
| 57 | 2322 | `seed14/hybrid/local/local/area57` | `ex297_area57.aig` |
| 61 | 2198 | `seed14/hybrid/local/local/area61` | `ex297_area61.aig` |
| 65 | 2125 | `seed14/hybrid/fusion/fusion/area65` | `ex297_area65.aig` |
| 66 | 1901 | `seed14/hybrid/fusion/fusion/area66` | `ex297_area66.aig` |
| 69 | 1843 | `seed14/hybrid/local/local/area69` | `ex297_area69.aig` |
| 70 | 1812 | `seed14/hybrid/fusion/fusion/area70` | `ex297_area70.aig` |
| 71 | 1780 | `seed14/hybrid/local/local/area71` | `ex297_area71.aig` |
| 75 | 1745 | `seed14/hybrid/local/local/area75` | `ex297_area75.aig` |
| 82 | 1716 | `seed14/hybrid/fusion/fusion/area82` | `ex297_area82.aig` |
| 83 | 1640 | `seed13/hybrid/divisors/divisors/area83` | `ex297_area83.aig` |
| 84 | 1631 | `seed14/hybrid/closing/closing/area84` | `ex297_area84.aig` |
| 85 | 1622 | `seed14/hybrid/fusion/fusion/area85` | `ex297_area85.aig` |
| 86 | 1587 | `seed14/hybrid/divisors/divisors/area86` | `ex297_area86.aig` |
| 87 | 1571 | `seed14/hybrid/closing/closing/depth90` | `ex297_depth90.aig` |
| 88 | 1557 | `seed14/hybrid/divisors/divisors/area88` | `ex297_area88.aig` |
| 89 | 1528 | `seed14/hybrid/closing/closing/area89` | `ex297_area89.aig` |
| 90 | 1522 | `seed14/hybrid/divisors/divisors/area94` | `ex297_area94.aig` |
| 97 | 1512 | `seed14/hybrid/local/local/area101` | `ex297_area101.aig` |
| 104 | 1509 | `seed14/hybrid/expand/expand/d89p0` | `ex297_d89p0.aig` |
| 105 | 1504 | `seed14/hybrid/expand/expand/d97p0` | `ex297_d97p0.aig` |

### ex298

score 105.50 · VBS depths 16 · covered 16 · front steps 28 · min depth 16 (39779 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 16 | 39779 | `seed10/hybrid/remap/remap/L16` | `ex298_l16.aig` |
| 17 | 22136 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/dmin_polish` | `dmin_polish.aig` |
| 18 | 22130 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d18_polish` | `d18_polish.aig` |
| 21 | 22108 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d21_polish` | `d21_polish.aig` |
| 22 | 22097 | `seed11/gpu/Oddbyte/Oddbyte/byte6c8+abcr/d34_polish` | `d34_polish.aig` |
| 56 | 1753 | `seed14/hybrid/fusion/fusion/area56` | `ex298_area56.aig` |
| 57 | 1731 | `seed14/hybrid/divisors/divisors/area57` | `ex298_area57.aig` |
| 58 | 1709 | `seed14/hybrid/fusion/fusion/area58` | `ex298_area58.aig` |
| 59 | 1679 | `seed14/hybrid/local/local/area59` | `ex298_area59.aig` |
| 60 | 1631 | `seed14/hybrid/local/local/area60` | `ex298_area60.aig` |
| 61 | 1597 | `seed14/hybrid/local/local/area61` | `ex298_area61.aig` |
| 62 | 1581 | `seed14/hybrid/divisors/divisors/area62` | `ex298_area62.aig` |
| 63 | 1562 | `seed14/hybrid/local/local/area63` | `ex298_area63.aig` |
| 64 | 1519 | `seed14/hybrid/divisors/divisors/area64` | `ex298_area64.aig` |
| 65 | 1518 | `seed14/hybrid/divisors/divisors/area65` | `ex298_area65.aig` |
| 67 | 1507 | `seed13/hybrid/refine/refine/p2c11` | `ex298_care11.aig` |
| 68 | 1496 | `seed14/hybrid/divisors/divisors/area68` | `ex298_area68.aig` |
| 70 | 1477 | `seed14/hybrid/divisors/divisors/area70` | `ex298_area70.aig` |
| 72 | 1465 | `seed14/hybrid/local/local/area72` | `ex298_area72.aig` |
| 75 | 1459 | `seed14/hybrid/fusion/fusion/area75` | `ex298_area75.aig` |
| 78 | 1455 | `seed14/hybrid/fusion/fusion/area78` | `ex298_area78.aig` |
| 80 | 1442 | `seed13/hybrid/finalmix/finalmix/area80` | `ex298_area80.aig` |
| 83 | 1430 | `seed13/hybrid/refine/refine/p1c16` | `ex298_care16.aig` |
| 85 | 1426 | `seed14/hybrid/divisors/divisors/area88` | `ex298_area88.aig` |
| 91 | 1423 | `seed14/hybrid/local/local/area96` | `ex298_area96.aig` |
| 98 | 1420 | `seed14/hybrid/expand/expand/d83p0` | `ex298_d83p0.aig` |
| 100 | 1419 | `seed14/hybrid/expand/expand/d85p0` | `ex298_d85p0.aig` |
| 106 | 1418 | `seed14/hybrid/expand/expand/d91p0` | `ex298_d91p0.aig` |

### ex299

score 388.91 · VBS depths 46 · covered 46 · front steps 21 · min depth 17 (141703 AND)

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
| 65 | 3012 | `seed14/hybrid/local/local/area65` | `ex299_area65.aig` |
| 69 | 2893 | `seed14/hybrid/closing/closing/area69` | `ex299_area69.aig` |
| 70 | 2863 | `seed14/hybrid/local/local/area70` | `ex299_area70.aig` |
| 74 | 2738 | `seed14/hybrid/closing/closing/area74` | `ex299_area74.aig` |
| 75 | 2474 | `seed14/hybrid/closing/closing/area75` | `ex299_area75.aig` |
| 79 | 2365 | `seed14/hybrid/fusion/fusion/area79` | `ex299_area79.aig` |
| 88 | 2274 | `seed14/hybrid/fusion/fusion/area88` | `ex299_area88.aig` |
| 94 | 2248 | `seed14/hybrid/local/local/area94` | `ex299_area94.aig` |
| 95 | 2047 | `seed14/hybrid/local/local/area95` | `ex299_area95.aig` |
| 96 | 2015 | `seed14/hybrid/local/local/area96` | `ex299_area96.aig` |
| 98 | 1984 | `seed14/hybrid/local/local/area98` | `ex299_area98.aig` |
| 102 | 1972 | `seed14/hybrid/closing/closing/depth107` | `ex299_depth107.aig` |
| 107 | 1959 | `seed14/hybrid/local/local/area110` | `ex299_area110.aig` |
