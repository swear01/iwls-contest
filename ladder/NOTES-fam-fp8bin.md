# FP8 二元多族前緣（ex240–249）

ex240–244 是 E4M3FN；ex245–249 是有限值 E5M2；各組依序 add、mul、div、fmod、hypot。A 是輸入低 byte、B 是高 byte，輸出 LSB 先、bit 7 是符號。保留 NaN `0x7f`、飽和到 `0x7e`、逐步下溢、tie-to-even、正負零與 fmod 被除數的符號。用 `iwls-sem` 真值表和唯讀語意函式，不用 VBS AIG 當生成器輸入。此檔只記 FP8；另外三組由平行 session 處理。

## 族與旋鈕

| 代號 | 演算法與主要旋鈕 |
|---|---|
| M | `gen/families/fp8_matrix.py`：按指數／尾數分割精確布林矩陣，輸出是局部謂詞的 AND–OR。`--split exp/lsb/operand`、`--cover row/col/greedy/weighted`、`--phase auto/0/1`。主要成功點用 `exp + col`：合併在尾數側相同的欄，避免為每個尾數 cofactor 重建指數網路；add 預設分開計算兩種相對符號，`--sign-plane` 則共用一張表。 |
| P | `gen/families/fp8_parallel.py`：mul/div 把未偏移指數的和／差與正常捨入、下溢候選並行；其餘題按主／次指數及等價捨入偏移分類。`--merge man/exp`、`--emit joint/separate`；mul/div 可用 `--exp-chunk 2..5` 群組獨立求和，或 `--split-hidden` 用指數條件吸收 hidden bit。 |
| C | `gen/families/fp8_correct.py`，add/hypot：選主指數，遠距不變、近距做小的有號 code correction。`--combine or/xor/toggle`、`--merge man/exp`。 |
| R | `gen/families/fp8_residue.py`，fmod：按除數尾數 `m_b` 平行選 `2^d mod m_b`，`--pack stack/fuse` 切換獨立 residue 再 pack，或直接合併 pack 到指數謂詞；`--merge man/exp`。 |
| S | `gen/families/fp8_splice.py` 是後處理，不另計演算法族：從已驗證種子取個別輸出 cone，單獨重映射關鍵輸出，再依深度 cap 組出面積較小的完整 8 輸出網路。`--caps`、`--seeds`、`--rounds`、`--recipes`。 |
| 原語意族 | `iwls-sem/gen/fp8bin.py` 的近遠路徑／直接位元移位加法、`md2/cd` 正常及下溢 pack、`log/res` 模餘、`hypot_sel` 小表。原本負責中深段，沿用既有等價記錄。 |

M/P/C/R 的局部 `--table`：`g` = collapse + `&if -g -K 8 -C 64; &sopb`；`d` = factor (`sop; fx`) + `&dch -f; &if -g -K 8 -C 64; &sopb`；另提供 `a` 面積導向和 `i` ISOP。`--post` 的 `raw` 不加工，`g/d` 用上述 cut recipe，`a` 在 `d` 前加 `dc2`；完整命令在 `fp8_matrix.py`。`ladder/fam/exNNN/aig/fp8*.aig` 對應 `ladder/exNNN/{points,skeletons}.tsv`。M/P/C/R 先全表模擬，再由 `scripts/register.py` 用 ABC `&cec -t` 對完整真值表複驗；S 對完整輸出跑同樣的 `register.py` 閘門。

例如：

```sh
L=$HOME/aig-round6/iwls-ladder
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 "$L/gen/families/fp8_matrix.py" ex240 --cover col --post a
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 "$L/gen/families/fp8_parallel.py" ex243 --merge man --table d --post d
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 "$L/scripts/fam_gap.py" ex240 ex243 ex249
```

## 逐題結果

分數為凍結 VBS 不封頂，三欄依序為 `iwls-sem` → 開工時已登記聯集 → 本輪聯集。只列本輪對某個 VBS 深度確實改善的點；`AND@depth: L` 表示該點改善的 VBS 深度。較深段沒有列新點的，沿用已驗證的語意族。

| 題目 | 前→後分數 | dmin | 新補 L | 尚缺 L | 改善點與旋鈕 |
|---|---:|---:|---|---|---|
| ex240 | 51.53 → 51.53 → 55.53 | 16→14 | 14,15 | — | M `exp-col-g-pauto-a` 2927@14: 14,15,16,17,20,21 |
| ex241 | 49.60 → 56.53 → 65.60 | 14→12 | 12,13 | — | P `exp-d-joint-d-h` 1183@12: 12,13,14 |
| ex242 | 57.47 → 57.47 → 66.93 | 14→12 | 12,13 | — | P `exp-d-joint-d-h` 1187@12: 12,13,14,15 |
| ex243 | 92.44 → 92.90 → 102.81 | 14→14 | — | — | P `man-d-joint-d` 2776@14: 14,15,16,17; R `stack-exp-d-d` 1449@18: 18,20,21,25,26,27,28 |
| ex244 | 50.88 → 50.88 → 55.65 | 14→11 | 12,13 | — | M `exp-col-g-pauto-d` 710@11: 12,13,14,15 |
| ex245 | 31.10 → 31.10 → 41.05 | 15→12 | 12,13,14 | — | S `L12-cf7b669ed9` 1765@12: 12; M `exp-col-d-p1-d-sp` 1361@13: 13,14; C `exp-toggle-d-d` 1300@15: 15,17,19,20,21,22 |
| ex246 | 46.64 → 46.91 → 57.09 | 12→11 | 11 | — | P `exp-d-joint-d-h` 738@11: 11; P `man-d-joint-d` 471@12: 12; P `man-d-joint-d-e3` 359@13: 13,14 |
| ex247 | 54.00 → 54.00 → 61.75 | 13→11 | 11,12 | — | P `exp-d-joint-d-h` 901@11: 11; P `man-d-joint-d` 576@12: 12; P `man-d-joint-d-e3` 453@13: 13,14 |
| ex248 | 42.06 → 42.06 → 45.88 | 14→13 | 13 | — | M `exp-col-g-pauto-d` 3088@13: 13; R `stack-exp-d-d` 678@16: 16 |
| ex249 | 50.91 → 50.91 → 57.18 | 12→10 | 10,11 | — | S `L10` 455@10: 10; S `L11` 391@11: 11 |

FP8 十題平均 **52.66 → 53.43 → 60.95**；231 個 VBS 深度的 miss **19 → 17 → 0**。S 先找到 ex241/242 的 L12（2002/1966 AND），P 的 `--split-hidden` 把 hidden 判斷吸收到指數側，保留 L12 且面積更小。

187 個本輪登記點全部通過 `&cec`，並比對 `skeletons.tsv`、`points.tsv` 與 AIG 路徑無缺漏。原本 69 個 VBS 深度分數 <50，本輪剩 55；只算已有分但不到 50 的點會從 52 增到 55，因為部分原本的 miss 已有淺而偏大的解。

## 已登記前緣（`scripts/front_report.py`）

只讀 `ladder/exNNN/points.tsv` 已 `&cec` 的點，逐題印非支配前緣；`VBS depths`／`covered` 是凍結 VBS 的深度個數，`front steps` 是這條前緣的段數。分數與 `fam_gap.py` 同源（`scripts/common.py` 的 `score()`），十題逐題相同，沒有需要以登記點覆蓋的差異；ex248 的精確平均是 45.875，兩邊都印成 45.88。

#### ex240

score 55.53 · VBS depths 32 · covered 32 · front steps 16 · min depth 14 (2927 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2927 | `fam/fp8matrix:exp-col-g-pauto-a` | `fp8matrix-exp-col-g-pauto-a.aig` |
| 24 | 1761 | `fp8bin/delta_r+syn8` | `ex240_delta_r+syn8.aig` |
| 25 | 1400 | `fp8bin/delta_p+syn8` | `ex240_delta_p+syn8.aig` |
| 26 | 1333 | `fp8bin/delta_r+dch+syn8` | `ex240_delta_r+dch+syn8.aig` |
| 27 | 1161 | `fp8bin/delta_p+dch+g8` | `ex240_delta_p+dch+g8.aig` |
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

#### ex241

score 65.60 · VBS depths 15 · covered 15 · front steps 8 · min depth 12 (1183 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1183 | `fam/fp8parallel:exp-d-joint-d-h` | `fp8parallel-exp-d-joint-d-h.aig` |
| 15 | 409 | `fam/fp8_iter:beam` | `ex241_md2_r+syn8.j.1b871c36.h.2940b7d7.a.15844106.aig` |
| 16 | 395 | `fam/fp8_iter:beam` | `ex241_md2bdd_p+dch+g8.b.27750560.h.c6c13.j.86463c98.aig` |
| 17 | 331 | `best/dmin_polish` | `dmin_polish.aig` |
| 19 | 325 | `best/plus2_polish` | `plus2_polish.aig` |
| 20 | 313 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 303 | `best/plus5_polish` | `plus5_polish.aig` |
| 40 | 288 | `best/plus20_polish` | `plus20_polish.aig` |

#### ex242

score 66.93 · VBS depths 15 · covered 15 · front steps 8 · min depth 12 (1187 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1187 | `fam/fp8parallel:exp-d-joint-d-h` | `fp8parallel-exp-d-joint-d-h.aig` |
| 16 | 342 | `best/plus0_polish` | `plus0_polish.aig` |
| 17 | 327 | `best/d17_polish` | `d17_polish.aig` |
| 18 | 319 | `best/plus2_polish` | `plus2_polish.aig` |
| 19 | 309 | `best/d19_polish` | `d19_polish.aig` |
| 21 | 301 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 296 | `best/plus10_polish` | `plus10_polish.aig` |
| 27 | 292 | `best/plus20_polish` | `plus20_polish.aig` |

#### ex243

score 102.81 · VBS depths 78 · covered 78 · front steps 15 · min depth 14 (2776 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 14 | 2776 | `fam/fp8parallel:man-d-joint-d` | `fp8parallel-man-d-joint-d.aig` |
| 18 | 1449 | `fam/fp8residue:stack-exp-d-d` | `fp8residue-stack-exp-d-d.aig` |
| 35 | 1362 | `fp8bin/log2g_r+dch+g8` | `ex243_log2g_r+dch+g8.aig` |
| 39 | 1227 | `fp8bin/log2g_r+dch+dchg` | `ex243_log2g_r+dch+dchg.aig` |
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

#### ex244

score 55.65 · VBS depths 17 · covered 17 · front steps 15 · min depth 11 (710 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 710 | `fam/fp8matrix:exp-col-g-pauto-d` | `fp8matrix-exp-col-g-pauto-d.aig` |
| 16 | 670 | `fp8bin/sel_dch+dch+g8` | `ex244_sel_dch+dch+g8.aig` |
| 17 | 579 | `fp8bin/selbin_bdd+dch+g8` | `ex244_selbin_bdd+dch+g8.aig` |
| 18 | 500 | `fp8bin/abctab_p+dch+syn8` | `ex244_abctab_p+dch+syn8.aig` |
| 20 | 439 | `fp8bin/tab_r+dch+syn8` | `ex244_tab_r+dch+syn8.aig` |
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

#### ex245

score 41.05 · VBS depths 20 · covered 20 · front steps 16 · min depth 12 (1765 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 12 | 1765 | `fam/fp8splice:L12-cf7b669ed9` | `fp8splice-L12-cf7b669ed9.aig` |
| 13 | 1361 | `fam/fp8matrix:exp-col-d-p1-d-sp` | `fp8matrix-exp-col-d-p1-d-sp.aig` |
| 15 | 1300 | `fam/fp8correct:exp-toggle-d-d` | `fp8correct-exp-toggle-d-d.aig` |
| 23 | 739 | `best/dmin_polish` | `dmin_polish.aig` |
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

#### ex246

score 57.09 · VBS depths 11 · covered 11 · front steps 10 · min depth 11 (738 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 738 | `fam/fp8parallel:exp-d-joint-d-h` | `fp8parallel-exp-d-joint-d-h.aig` |
| 12 | 471 | `fam/fp8parallel:man-d-joint-d` | `fp8parallel-man-d-joint-d.aig` |
| 13 | 359 | `fam/fp8parallel:man-d-joint-d-e3` | `fp8parallel-man-d-joint-d-e3.aig` |
| 15 | 226 | `best/dmin_polish` | `dmin_polish.aig` |
| 17 | 207 | `best/d17_polish` | `d17_polish.aig` |
| 18 | 206 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 203 | `best/d19_polish` | `d19_polish.aig` |
| 20 | 202 | `best/plus5_polish` | `plus5_polish.aig` |
| 25 | 199 | `best/plus10_polish` | `plus10_polish.aig` |
| 26 | 196 | `small/d26_polish` | `d26_polish.aig` |

#### ex247

score 61.75 · VBS depths 16 · covered 16 · front steps 12 · min depth 11 (901 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 901 | `fam/fp8parallel:exp-d-joint-d-h` | `fp8parallel-exp-d-joint-d-h.aig` |
| 12 | 576 | `fam/fp8parallel:man-d-joint-d` | `fp8parallel-man-d-joint-d.aig` |
| 13 | 453 | `fam/fp8parallel:man-d-joint-d-e3` | `fp8parallel-man-d-joint-d-e3.aig` |
| 15 | 293 | `fp8bin/md2_p+syn8` | `ex247_md2_p+syn8.aig` |
| 16 | 234 | `best/plus0_polish` | `plus0_polish.aig` |
| 17 | 230 | `best/d17_polish` | `d17_polish.aig` |
| 18 | 223 | `best/plus2_polish` | `plus2_polish.aig` |
| 19 | 218 | `best/d19_polish` | `d19_polish.aig` |
| 21 | 211 | `best/plus5_polish` | `plus5_polish.aig` |
| 22 | 198 | `best/d22_polish` | `d22_polish.aig` |
| 24 | 197 | `best/d32_polish` | `d32_polish.aig` |
| 31 | 196 | `small/d32_polish` | `d32_polish.aig` |

#### ex248

score 45.88 · VBS depths 16 · covered 16 · front steps 11 · min depth 13 (3088 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 3088 | `fam/fp8matrix:exp-col-g-pauto-d` | `fp8matrix-exp-col-g-pauto-d.aig` |
| 14 | 1969 | `best/dmin_polish` | `dmin_polish.aig` |
| 15 | 1941 | `best/d15_polish` | `d15_polish.aig` |
| 16 | 678 | `fam/fp8residue:stack-exp-d-d` | `fp8residue-stack-exp-d-d.aig` |
| 17 | 370 | `best/plus0_polish` | `plus0_polish.aig` |
| 18 | 363 | `best/d18_polish` | `d18_polish.aig` |
| 19 | 355 | `best/plus2_polish` | `plus2_polish.aig` |
| 20 | 351 | `best/d20_polish` | `d20_polish.aig` |
| 22 | 340 | `best/plus5_polish` | `plus5_polish.aig` |
| 24 | 339 | `best/plus10_polish` | `plus10_polish.aig` |
| 50 | 328 | `small/plus0_polish` | `plus0_polish.aig` |

#### ex249

score 57.18 · VBS depths 11 · covered 11 · front steps 12 · min depth 10 (455 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 455 | `fam/fp8splice:L10` | `fp8splice-L10.aig` |
| 11 | 391 | `fam/fp8splice:L11` | `fp8splice-L11.aig` |
| 12 | 316 | `best/dmin_polish` | `dmin_polish.aig` |
| 13 | 300 | `best/d13_polish` | `d13_polish.aig` |
| 14 | 194 | `best/plus0_polish` | `plus0_polish.aig` |
| 15 | 168 | `best/d15_polish` | `d15_polish.aig` |
| 16 | 167 | `best/plus2_polish` | `plus2_polish.aig` |
| 17 | 162 | `best/d17_polish` | `d17_polish.aig` |
| 21 | 159 | `best/d24_polish` | `d24_polish.aig` |
| 24 | 156 | `small/d24_polish` | `d24_polish.aig` |
| 26 | 154 | `small/plus0_sweep` | `plus0_sweep.aig` |
| 27 | 153 | `small/plus0_polish` | `plus0_polish.aig` |

### 這個前緣怎麼來的

* **淺段（各題 dmin 到 +1/+2 層）= 本輪四個新族。** 主幹是 M `fp8matrix`：`--cover col` 把同一指數 pair 下尾數側相同的欄併成一列，`--split exp` 讓指數與尾數各一張局部表，add 再用 `--sign-plane` 把相對符號收進尾數平面。ex244 的 11 層單點、ex240/248 的 dmin 都由它拿下。P `fp8parallel` 的 `--split-hidden`（把 hidden bit 判斷吸收進指數側的遮罩）把 ex241/242/246/247 的 dmin 定在 11–12 層；`--exp-chunk 3/5` 只是同深度的較大面積變體。C `fp8correct` 只在 add 題（ex245/ex249）中段給點（`--combine toggle` 15 層）。R `fp8residue` 只在 fmod 題（ex243/ex248）中段給點（`--pack fuse` 15/14 層，`stack` 18/16 層但面積更小）。S `fp8splice` 不是演算法族，是把既有種子的個別輸出 cone 單獨重映射後組出 cap 內的較小完整網路：ex249 的 10/11 層與 ex241/242/245 的 12 層都是它，`--caps 12 13 14 --rounds 2` 對 ex245 才收斂。
* **ABC 後處理後綴**（`fp8_matrix.py` 的 `POST`）：`raw` 是生成器原樣；`g` = `collapse; &if -g -K 8 -C 64; &sopb`；`d` = 先 factor（`sop; fx`）再加 `&dch -f; &if -g -K 8 -C 64; &sopb`；`a` = `d` 前多一次 `dc2`。同一結構換後綴通常掉 1–2 層並改面積（ex240 的 `exp-col-g-pauto-{raw,g,d,a}` 是 16/14/14/14 層），所以前緣上每個深度只留最小的那一個。
* **中深段 = `iwls-sem` 既有語意族**（`fp8bin/*`：`md2/cd` 正常與下溢並行 pack、`add2/delta` 近遠路徑、`sel*` hypot 小表、`log*` 模餘、`rest_r` 還原除法），字尾 `+dch` / `+g8` / `+syn8` / `+dchg` / `+k10` 是它們的延遲導向後處理變體。ex245 的 28–37 層、ex247 的 15 層、ex243 的 35/39 層都來自這批。
* **深段 = `iwls-sem` GPU polish 分支**（`run/gpu-*/<arm>/exNNN-{best,small}/*_{polish,sweep}.aig`，前緣表裡顯示成 `best/…`、`small/…`）。它們從語意種子的 dmin 與各 cap 起跑，深處面積最小；這些不是本輪新增點。
* **前一輪留下的 `fam/fp8_iter:beam`**（ex241 的 15/16 層）是 `fp8bin` 種子上的配方疊代結果，本輪沒有改動。
* 本輪 187 個新點都不在深段：新族全部落在各題 dmin–15 層，深段面積仍由語意族與 GPU 分支提供，這正是分數卡在 45–65 的原因（VBS 在同深度面積是我們的 3–4 倍）。

重跑（皆在 `~/aig-round6/iwls-ladder`）：

```sh
python3 scripts/front_report.py ex240 ex241 ex242 ex243 ex244 ex245 ex246 ex247 ex248 ex249
python3 scripts/fam_gap.py ex240 ex249          # 逐 L 的 VBS/我們/分數
python3 scripts/fam_score.py                    # 25 題前後分數

# 淺段主幹（例）
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 gen/families/fp8_matrix.py ex240 --cover col --post a
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 gen/families/fp8_parallel.py ex241 --split-hidden --table d --merge exp --post d
# 需要 --sign-plane 的兩題（add，正反相共用一張尾數表）
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 gen/families/fp8_matrix.py ex245 --cover col --sign-plane --phase 1 --table d --post d
# 中段 add / fmod
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 gen/families/fp8_correct.py ex245 --combine toggle --table d --post d
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 gen/families/fp8_residue.py ex243 --pack stack --table d --post d
# 補 cap 內的逐輸出重映射
PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 gen/families/fp8_splice.py ex245 --caps 12 13 14 --rounds 2 --recipes k6 k10 k12 sg10 dc
```

每個生成器都先做全表模擬比對，寫檔後再由 `scripts/register.py` 用 ABC `&cec -t` 對完整真值表複驗；前緣表只含通過的那一邊。

## 實測限制

- 完整 16 輸入平面 ISOP 的 AND 數太大；ex240 的矩陣 `exp-row-g` 也仍是 20,384 AND @18，改 `col` 並簡化到 2,927 AND @14。矩陣覆蓋提供淺點，但多數仍比 VBS 大，不能視為解決 weak。
- add 的近距消去、RNE 與組裝 exponent 仍需分流。C 的 correction 改善 ex245 的中段，但額外候選選擇不是淺層解；M 的 `--sign-plane` 降低淺段面積，但正反相各自整網只到 13 層。S 的第一輪策略仍卡在輸出 bit 1；納入 `--phase 0/1` 種子，再用 `--caps 12 13 14 --rounds 2 --recipes k6 k10 k12 sg10 dc` 才補上 L12（1765 AND，VBS 664）。P 的群組加法本身沒有把 E4M3 乘除推低到 VBS；要用 `--split-hidden`。
- R 的 `stack` 多出一層 remainder→pack 選擇，但面積較小：ex243 `fuse` 3853@15、`stack` 1449@18；ex248 `fuse` 2065@14、`stack` 678@16。原先更深的小面積語意族仍保留。
- 所列 dmin 都是本次探索可達值，不是電路下界；VBS 更淺的點已證明不是不可達。

## 2026-12-14 補記：GPU 階段（本檔上方「前緣」表是該輪之前的快照）

本檔收工時沒有跑 GPU（當時誤判 athena 沒有 GPU）。後來對十題各自前緣最淺 4 階補跑 `polish_compare.py`
（`--caps plus` 與 `vbs6`，`AIG_BIN=$HOME/AIG/build/aig`），936+914 個候選全數 `&cec` 通過並登記為
`gpu-fam-plus/*`、`gpu-fam-vbs6/*`。平均 60.95 → **64.71**（ex247 +6.25、ex244 +5.23、ex241 +5.20、ex249 +4.82）。
現在的前緣請用 `FRONTS.md` 或重跑 `scripts/front_report.py`；本輪細節見 `NOTES-gpu-fam-round.md`。
