# isqrt ex275–279：多族深度 ladder

語意為 unsigned `floor(sqrt(X))`：8/10/12/14/16 個輸入位元，4/5/6/7/8 個輸出位元，兩者皆 LSB-first（truth row 中最高 minterm 在最前）。對任意 `j`，`isqrt(X) >> j == isqrt(X >> (2*j))`；右移後的 LSB 只在完全平方數翻轉。用這個性質省比較器輸入、切 cofactor，也能把小題的電路接成大題的高位輸出。

## 族與旋鈕

- **F1 digit**（`gen/families/isqrt_digit.py`）：restoring 每次吃一對輸入位，`R ≤ 2Q` 限制位寬；比較後只把 XOR 差值乘上選擇位，不 MUX 兩個 residue。`p` 是 top-prefix 查表先算的 root 位數、`b` 是 borrow lookahead 的群寬。另測 non-restoring：保留 signed residue，依前一步符號加 `4Q+3` 或減 `4Q+1`；低兩位的 sum、carry 可共用。旋鈕 `p`、ripple/Sklansky/arrival prefix。
- **F2 interval**（`isqrt_interval.py`）：平行比較平方門檻，把 thermometer 相鄰邊界合成半開 interval，再 OR 成每個輸出 bit。旋鈕為 comparator 拓撲（positive-literal SOP、runs、split/sand）、interval 內共用等值 prefix 或 MUX、split width，以及每 bit polarity。
- **F3 cofactor**（`isqrt_cofactor.py`、`isqrt_factored.py`）：切輸入高位後，重複的低位 cofactor 共用一組 selector；低位可用 ISOP 或直接用 interval。`highK-range` 的 K 是 selector 位數；`highK-relax` 利用已確定的 cofactor containment 放寬內部 selector，完整原題仍無 don’t-care。`factored` 在平面 ISOP 中挑出共同 literals，只有兩項合併的 Kraft weight 不變大才接受。兩項各有 5 個 literals 時，若有 4 個重疊，先 OR 剩下兩個再與共同項做 AND，可少一層。對照有低位 selector、leading-one MUX、base XOR correction，以及按 root interval 守衛後最小化的 rootseg、rectangular cover、平方 residue 壓縮。
- **混合與收面積**（`isqrt_stitch.py`、`isqrt_polish.py`）：將同題及較窄題的輸出 cone 以正確偏移接起，在一個 depth cap 下用 hash 後實際共用節點數挑組合；另用 `rewire`、`dc2`、`&if -g`/`&sopb` 嘗試收既有 frontier 的面積。這是跨族組合／後處理，不另算演算法族。

## 分數、缺口與實測下限

分數為 frozen VBS 未截頂平均。基線（「iwls-sem」欄）等於 `scripts/gaps.py` 的 `score_before`，即只有 verified 的 `iwls-sem` 點；「開工時」另外包含開工前已登記的其他 session ladder 點（ex275 的 `fam/isqrt_abcsearch` 等）。開工時只有 ex276 L8、ex277 L10、ex279 L13 是真缺口；ex275 L6 已有 38 AND，ex278 L12 已有 1,599 AND。僅看 `iwls-sem` 的 dmin 則是 7/9/11/13/14。

倉庫裡的 `gaps.tsv` 是本輪之前的舊檔（那時這五題的 `score_after` 還等於基線）。上面的「現在」欄已用 `python3 scripts/gaps.py --out /tmp/gaps-isqrt-check.tsv` 重算驗過，五題 `score_before` = 37.00/49.22/55.95/61.74/67.97、`score_after` = 91.00/74.22/68.58/73.41/78.05、`min_depth_after` = 6/8/10/11/13、`miss_after` 與 `weak_after` 皆空，與本表一致。要更新共用檔時直接跑 `scripts/gaps.py`（會寫 `gaps.tsv`）。

| bench | 輸入 | iwls-sem 平均 | 開工時 | 現在 | VBS 深度 | 最小深度（gaps.tsv before→after） | 開工缺口 |
|---|---|---|---|---|---|---|---|
| ex275 | 8 | 37.00 | 88.50 | **91.00** | 2 | 7 → 6 | 無（L6 已由他人 ladder 點覆蓋） |
| ex276 | 10 | 49.22 | 49.22 | **74.22** | 9 | 9 → 8 | L8 |
| ex277 | 12 | 55.95 | 55.95 | **68.58** | 19 | 11 → 10 | L10 |
| ex278 | 14 | 61.74 | 62.74 | **73.41** | 27 | 13 → 11 | L12（原本只有 1,599 AND） |
| ex279 | 16 | 67.97 | 67.97 | **78.05** | 39 | 14 → 13 | L13 |
| isqrt 平均 | | 54.38 | 64.88 | **77.05** | | | |

收工時五題都沒有 miss（每個 VBS 深度都有點），也沒有 weak（分數 <50）深度。分數仍低的地方是深度與面積同時被 VBS 壓過的區段：ex276 全段（VBS 69 AND @8，我們 102）、ex277 L10/L11（148/145 對 259/211）、ex279 L19–L22（575/547/538 對 628/544）。

### 哪一族填哪段

- **淺段（最小深度到 +3）**：`isqrt-cofactor` 高位 cofactor 加 `isqrt-factored` 的共同項分解。ex276/277/278/279 的最小深度全來自這一類（ex276 111@8、ex277 302@10、ex278 746@11、ex279 1183@13），再把產物放進 `&deepsyn` 可再降 10–20%。
- **中段（結構解上方的 2–6 層）**：把 `iwls-sem` 的結構電路用 `&dch -f; &if -g -K 3..6 -C 8` 延遲放寬，例如 ex278 318@20 → 349@19、ex279 551@22 → 544@21、ex279 結構 → 628@20。
- **深段**：`isqrt-digit`（restoring）、`isqrt-nonrest`（non-restoring）與 radix seed；面積最小處 ex279 L65 = 239 AND、ex278 L45 = 177 AND。
- **跨族混合**：`isqrt_stitch.py` 把同題及較窄題的輸出 cone 以正確偏移接起（`isqrt(X)>>j == isqrt(X>>2j)`），在一個 depth cap 下用 hash 後實際共用節點數挑組合；ex276 L8 102、ex277 L10 259、ex279 L13 959 都是這樣來的。
- **`&deepsyn` 面積回收**是整體最大的分數來源（每題 +5 到 +25）：同一批 seed 跑 deepsyn 後往往少 10–30% AND。

### 失敗的族與下限

- **Newton 倒數平方根**：沒實作。這裡要精確的 floor，修正步驟需要乘法與比較，起點誤差又得保證；在已經用分段／cofactor 命中每個深度的情況下，預期只會落在中段，沒有先試。
- **F1 逐位（restoring / non-restoring）**：borrow／符號鏈使最深解到 60–72 層，最小深度也只降到 24–26（ex278/ex279），碰不到 flat 帶。用 prefix adder 換深度只換到 29→24。
- **rootseg / rectangular cover / residue 壓縮**：原題全輸入驗證通過，但沒有進入前緣。ex279 的實測最淺深度：rootseg L14（1712 AND）、rect L14（2054）、residue L13（2842），都比 cofactor 的 1183@13 差；拆 leading-one 再把 selector 放進 critical path，省下的 PI 不夠補回編碼器延遲。
- **`&if` 反向映射**：拿 flat 的 496@16 去 `&if -K 6..12 -C 32..128` 想換成 18–19 層的較小面積，ABC 一律重映射回 12–13 層（579–665 AND），所以中段只能靠結構電路放寬，不能靠平面解加深。

## 前緣（`scripts/front_report.py ex275 … ex279`，只讀已 `&cec` 登記的點）

每張表是一題的單調階梯：第 `L` 階就是 scorer 在深度 ≤L 實際拿到的面積。`: `src` 是 `points.tsv` 的標籤，檔案在 `ladder/fam/<bench>/aig/`（`best/`、`small/` 的是 `iwls-sem` 的 GPU 產物）。

### ex275

score 91.00 · VBS depths 2 · covered 2 · front steps 2 · min depth 6 (36 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 6 | 36 | `fam/isqrt-polish:base-d6-a38-dg10-s0` | `isqrt-polish-base-d6-a38-dg10-s0.aig` |
| 7 | 35 | `fam/isqrt_abcsearch:rand` | `s2_L7.aig` |

### ex276

score 74.22 · VBS depths 9 · covered 9 · front steps 5 · min depth 8 (102 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 8 | 102 | `fam/isqrt-polish:stitch-b6-L8-dg10-s2` | `isqrt-polish-stitch-b6-L8-dg10-s2.aig` |
| 9 | 86 | `fam/isqrt-polish:base-d11-a81-resub6-s6` | `isqrt-polish-base-d11-a81-resub6-s6.aig` |
| 10 | 84 | `fam/isqrt-polish:base-d9-a91-deepg-s3` | `isqrt-polish-base-d9-a91-deepg-s3.aig` |
| 11 | 80 | `fam/isqrt-polish:base-d9-a88-deep-s2` | `isqrt-polish-base-d9-a88-deep-s2.aig` |
| 13 | 77 | `fam/isqrt-polish:base-d9-a91-deep-s3` | `isqrt-polish-base-d9-a91-deep-s3.aig` |

### ex277

score 68.58 · VBS depths 19 · covered 19 · front steps 10 · min depth 10 (259 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 10 | 259 | `fam/isqrt-polish:base-d10-a266-resub6-s0` | `isqrt-polish-base-d10-a266-resub6-s0.aig` |
| 11 | 211 | `fam/isqrt-polish:base-d12-a213-resub6-s4` | `isqrt-polish-base-d12-a213-resub6-s4.aig` |
| 14 | 194 | `fam/isqrt-polish:base-d11-a211-deep-s2` | `isqrt-polish-base-d11-a211-deep-s2.aig` |
| 17 | 167 | `best/dmin_polish` | `dmin_polish.aig` |
| 18 | 165 | `best/d18_polish` | `d18_polish.aig` |
| 20 | 143 | `fam/isqrt-polish:base-d21-a164-deep-s8` | `isqrt-polish-base-d21-a164-deep-s8.aig` |
| 22 | 137 | `fam/isqrt-polish:base-d22-a140-deep-s7` | `isqrt-polish-base-d22-a140-deep-s7.aig` |
| 29 | 126 | `fam/isqrt-polish:base-d31-a146-deep-s15` | `isqrt-polish-base-d31-a146-deep-s15.aig` |
| 30 | 125 | `fam/isqrt-polish:base-d29-a126-deep-s10` | `isqrt-polish-base-d29-a126-deep-s10.aig` |
| 33 | 124 | `fam/isqrt-polish:base-d34-a125-deep-s11` | `isqrt-polish-base-d34-a125-deep-s11.aig` |

### ex278

score 73.41 · VBS depths 27 · covered 27 · front steps 18 · min depth 11 (746 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 11 | 746 | `fam/isqrt-cofactor:high8-relax-dg6` | `isqrt-cofactor-high8-relax-dg6.aig` |
| 12 | 483 | `fam/isqrt-polish:base-d12-a492-deepg-s0` | `isqrt-polish-base-d12-a492-deepg-s0.aig` |
| 13 | 460 | `fam/isqrt-polish:base-d13-a472-resub6-s1` | `isqrt-polish-base-d13-a472-resub6-s1.aig` |
| 14 | 436 | `fam/isqrt-polish:base-d13-a472-deep-s1` | `isqrt-polish-base-d13-a472-deep-s1.aig` |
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

score 78.05 · VBS depths 39 · covered 39 · front steps 23 · min depth 13 (959 AND)

| depth | AND | src | file |
|---:|---:|---|---|
| 13 | 959 | `fam/isqrt-polish:base-d14-a946-dg10-s1` | `isqrt-polish-base-d14-a946-dg10-s1.aig` |
| 14 | 926 | `fam/isqrt-polish:base-d16-a909-deepg-s2` | `isqrt-polish-base-d16-a909-deepg-s2.aig` |
| 15 | 909 | `fam/isqrt-polish:base-d13-a996-deep-s0` | `isqrt-polish-base-d13-a996-deep-s0.aig` |
| 16 | 898 | `fam/isqrt-polish:base-d14-a946-deep-s1` | `isqrt-polish-base-d14-a946-deep-s1.aig` |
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

### 這個前緣怎麼來的

`isqrt-polish` 的標籤要拆成「seed 來自哪裡」+「ABC 後處理」兩半看，`base-d<D>-a<A>` 是某一輪起始前緣上 深度 D、AND A 的那一點，`struct-dmin` 是 `iwls-sem` 的結構電路，`stitch-b6-L<n>` 是跨題接線的結果：

- **最小深度到 +3（淺段）**：`isqrt-cofactor` 的高位 cofactor（`highK-range`、`highK-relax`）加 `isqrt-factored` 的共同項分解。ex278 L11 746、ex279 L13、ex277 L10 的來源都是這一類，直接產物就是 ex276/277/278/279 的最小深度；再經 `dg6`/`dg10`（`&dch -f; &if -g -K 6|10 -C …; &sopb`）或 `resub6`（`resub -K 8 -N 2; rewrite -z; balance; …`）收面積。
- **中段（最小深度 +4 到結構解附近）**：`&deepsyn`（`deep` 後綴，`&deepsyn -T 8 -S 5; &put`）把 seed 換成長而小；`deepg` 是 deepsyn 再接 `&if -g -K 6 -C 16; &sopb`；`dg3c8`/`dg5c16` 是把 `iwls-sem` 結構解（`struct-dmin`，ex278 318@20、ex279 551@22）的延遲放寬。ex278 L18 367、L19 309 與 ex279 L20 628、L21 544 就是這三種後處理；ex277 的 L17/L18 則仍是未經我處理的 `best/dmin_polish`。
- **深段**：`iwls-sem` 的 `small/`、`best/` GPU 產物與 `intarith/radix4` seed（ex279 L36 = 387）在這段本來就小，我的貢獻只有 deepsyn 收面積（ex279 L40 336、L63 243、L65 239，ex278 L45 177）。
- **跨題接線**：`stitch-b6-L8` 是 ex276 的 L8 102（把 ex275 的 8-bit 解接成 10-bit 的高位輸出），這是唯一進入前緣的 stitch 點；其他題的 stitch 只在中段短暫領先，最後被 deepsyn 壓過。

重跑（依序：生成 → 登記 → 收面積 → 印前緣）：

```sh
L="$HOME/aig-round6/iwls-ladder"; export PYTHONDONTWRITEBYTECODE=1
nice -n 10 python3 "$L/gen/families/isqrt_explore.py" ex275 ex276 ex277 ex278 ex279 \
  --family cofactor interval digit factored range --passes raw dg6 dg8 dg10 dc drw
nice -n 10 python3 "$L/gen/families/isqrt_explore.py" ex275 ex276 ex277 ex278 ex279 \
  --family nonrest rootseg rect residue --passes raw dg6 dc
nice -n 10 python3 "$L/gen/families/isqrt_polish.py" ex276 ex277 ex278 ex279 ex275   # 每輪用新前緣再收
nice -n 10 python3 "$L/scripts/front_report.py" ex275 ex276 ex277 ex278 ex279
nice -n 10 python3 "$L/scripts/fam_gap.py" ex275 ex276 ex277 ex278 ex279
```

## 重跑

```sh
L="$HOME/aig-round6/iwls-ladder"
export PYTHONDONTWRITEBYTECODE=1
nice -n 10 python3 "$L/gen/families/isqrt_check.py"
nice -n 10 python3 "$L/gen/families/isqrt_explore.py" ex275 ex276 \
  --family cofactor interval digit control --passes raw g8 g10 dg8 dg10 dc drw
nice -n 10 python3 "$L/gen/families/isqrt_explore.py" ex277 ex278 ex279 ex275 ex276 \
  --family factored cofactor interval digit --passes raw dg6 dc
nice -n 10 python3 "$L/gen/families/isqrt_explore.py" ex277 ex278 ex279 ex275 ex276 \
  --family nonrest rootseg rect residue --passes raw dg6 dc
nice -n 10 python3 "$L/gen/families/isqrt_polish.py" ex276 ex277 ex278 ex279 ex275   # 可重複跑，每輪用新 frontier 再收面積
nice -n 10 python3 "$L/gen/families/isqrt_explore.py" ex277 ex278 ex279 \
  --family deep --passes deep6s2 deep0s2 deep8s7 deep0s7
nice -n 10 python3 "$L/scripts/fam_gap.py" ex275 ex276 ex277 ex278 ex279
```

`isqrt_check.py` 對 5 個 reference 一共驗了 90 個 raw variant，每個跑完整輸入域。另有 14 個已登記點用 `read_truth; &cec` 獨立重驗（257 點中抽樣），全部等價且 stats 相符。試驗 stats 在 `run/isqrt-fam/ex27*-<family>.tsv` 與 `-polish.tsv`；最終候選 AIG 在 `ladder/fam/ex27*/aig/isqrt-*.aig`；`ladder/ex27*/{skeletons,points}.tsv` 是 `scripts/register.py` 的 ABC `&cec` 與 stats 紀錄。屬於每族 Pareto 前緣的候選才留下並登記；被支配的中間檔不影響分數。全部運算 nice 10 串行，不使用 GPU。

## 2026-12-14 補記：GPU 階段（本檔「前緣」段是該輪之前的快照）

收工時沒跑 GPU（誤判 athena 沒有 GPU）。之後對五題各自前緣最淺 4 階補跑 `polish_compare.py`
（`--caps plus` 與 `vbs6`，`AIG_BIN=$HOME/AIG/build/aig`），1850 個候選全數 `&cec` 通過並登記為
`gpu-fam-plus/*`、`gpu-fam-vbs6/*`。平均 77.05 → **77.52**（ex276 +0.78、ex277 +1.00、ex278 +0.37、ex279 +0.21，
ex275 不變）：淺段本來就被 cofactor 壓到下限，GPU 只在中深段小幅收面積。現在的前緣用 `FRONTS.md`；
本輪細節見 `NOTES-gpu-fam-round.md`。
