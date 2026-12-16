# IWLS 2026 合成方法索引

先選題目和深度上限，再問哪個結構曾經有效。[續跑摘要](HANDOFF.md)列下一輪候選，[第十四輪](seed14/README.md)列實驗與分數，[前緣快照](FRONTS.tsv)存每個保留點的來源。[第十五輪](../experiments/2026-seed15/README.md)另存實驗前緣，加入不對稱子樹搜尋與蝴蝶網路的選擇性解碼。下方歷史工具涵蓋到第十四輪。

## 查一個點的來歷

```sh
python3 scripts/seed_history.py ex286
python3 scripts/seed_history.py ex258 --depth 17 --details
```

只需 repo 和 Python。第一條列每輪固定分及最大的面積改善。第二條可看到 ex258 的 17 層上限從 15,624 → 5,279 → 368 → 365 → 363。再少一層，卻仍要 2,174 個 AND。搜尋時先確認卡在哪一條路徑。

[查詢工具](../scripts/seed_history.py)讀第六至十四輪的 `benchmarks.tsv`、`depths.tsv` 和 `ledger.tsv`。只有改善的凍結目標會寫入深度歷史。`--details` 列符合座標的全部候選，同座標可能有多種電路。看最佳解實際用了哪一份，請查 `FRONTS.tsv`。

## 怎麼選下一個實驗

| 現象 | 先試什麼 | 判斷依據 |
|---|---|---|
| 只差一兩層，面積突然變幾倍 | 按每個輸出的到達時間混用電路。先換最晚的輸出，重算共享後的總面積 | [平方器](../gen/seed6/sq.py)只讓過深的中間位取平坦電路。整顆換成平坦表很貴 |
| 很淺卻很大 | 從較深兩至四層的緊湊解往回壓，保留每一輪成功點 | [第五輪前綴](../gen/seed5/shallow.py)交替 `&if -g`、`&dch -f`。ex280 的 15 層從 330 降到 174 |
| 深處整段面積偏大 | 分離符號與尺度，依可達輸入擬合尾數、捨入界線，僅對剩下的例外修正 | [浮點擬合](../gen/fpfit.md)記錄精度和加法器取捨。ex220 有 3,527@69 和 3,002@137 兩種用途 |
| 新結構單獨落敗 | 各留少數結構差異大的候選，在同樣預算下精修，再試逐輸出共用 | [第六輪](seed6/README.md)對受支配種子做過 GPU 試驗。保留原始版和後處理版，避免把參數掃描算成新架構 |
| 覆蓋已滿，仍差幾個 AND | 以真值找可替代的內部訊號，允許兩個節點一起改。檢查實際可共用的子圖及深度 | [雙節點搜尋](../gen/seed12/pair.py)與[選解器](../gen/seed12/extract.py)。求解器的最優性只涵蓋給定候選池 |
| 同一招有時有效有時變差 | 用相同起點與亂數逐對比較，逐深度合併 | [第十四輪對照](seed14/control.tsv)開啟局部搜尋後，161 個起點有 44 個縮小、11 個增大、106 個持平，合計多省 72 個 AND |

單一結構的效果要看對照實驗。下表的數字也包含混合、ABC 或後續精修的結果，不能把整輪增益都歸給單一技巧。

## 100 題的結構入口

| 題號 ex | 優先保留的拆法與踩過的坑 | 程式 |
|---|---|---|
| 200–202、220–222 | 指數函數按可達輸入求單一捨入門檻。淺層按指數和正負分表，深層共用定點乘法和殘差 | [擬合](../gen/fpexp_fit.py) · [分表](../gen/seed6/exp.py) · [後續](../gen/seed12/exp.py) |
| 203–205、223–225 | 對數先預測輸出指數，交集求可接受的捨入範圍。接近 1 的消去要分開處理，兩張全寬直表成本高 | [分段](../gen/seed8/logs.py) · [log2](../gen/seed8/logtwo.py) |
| 206–207、226–227 | 三角函數先縮減角度、摺疊象限。把指數修正併入插值加法，試並行正規化。ex207 有 7,227@102 和 6,818@147 | [擬合](../gen/fptrig_fit.py) · [融合](../gen/seed6/trig.py) · [波形](../gen/seed10/waves.py) |
| 208–210、228–230 | 雙曲與 sigmoid 利用奇對稱或互補，按區間預測殘差。先算修正表和加法成本，近零三次項也可能更大 | [sinh](../gen/seed8/sinh.py) · [sigmoid](../gen/seed8/sig.py) |
| 211–215、231–235 | 倒數、平方與根號按指數奇偶拆尾數。ex232 分四輸入小表，尾數欄 424 就要向指數進位 | [淺層](../gen/seed13/shallowfp.py) · [平方](../gen/seed14/square.py) |
| 216–219、236–239 | 三次方與根按指數除以三的餘數分路，再跨輸出共用。ex236 的 31 層由 769 降到 729 | [三次根](../gen/seed13/croot.py) · [重組](../gen/replay_mix.py) |
| 240、245 | FP8 加法分開對齊與消去路徑，交換輸入找共用訊號。整張差值修正表曾大於既有前緣 | [加法](../gen/seed14/add.py) · [對稱](../gen/seed14/mirror.py) |
| 241–243、246–248 | 乘除依指數選修正，次正規數另走短路。餘數利用除數 5、7 的週期，縮減指數差 | [乘除](../gen/seed14/fpmd.py) · [餘數](../gen/seed8/fmod.py) |
| 244、249 | hypot 只保留影響捨入的尺度差，利用輸入可交換性 | [hypot](../gen/seed11/hypot.py) |
| 250–254 | dot 與 FMA 用精確部分積、分視窗預先捨入。用兩組編碼查一張聯合表，表面積容易失控 | [dot](../gen/seed9/dp.py) · [FMA](../gen/seed8/fma.py) |
| 255–264 | 乘法按關鍵輸出群選壓縮樹和最終加法器。ex258 的 16 層仍是 2,174 對 535 | [乘法](../gen/seed13/mul.py) · [關鍵輸出](../gen/seed13/critical.py) |
| 265–269 | 整數除法用商門檻加小例外。按每個除數全展開或先乘倒數的對照成本高 | [門檻](../gen/seed11/div.py) · [對照](../gen/seed6/div.py) |
| 270–274 | 平方摺疊對稱部分積，依輸出混用深淺兩套邏輯，之後只重做最慢進位 | [混用](../gen/seed6/sq.py) · [平方](../gen/seed10/sq.py) |
| 275–279 | 整數根號從平方區間的共同前綴與門檻重用切入。保留餘數法負例，避免只換參數重跑 | [根號](../gen/seed12/sqrt.py) · [餘數](../gen/seed13/residue.py) |
| 280–284 | 前綴鏡像消去 XOR，二次項化成置位數的次低位。兩候選資料相同時可放寬控制 | [前綴](../gen/seed11/prefix.py) |
| 285–289 | 蝴蝶網路首層是相鄰排序。原始 key 全程固定，層內讀同一快照，缺搭檔就直通 | [研究](../experiments/2026-butterfly/README.md) · [產生器](../gen/butterfly_study.py) |
| 290–294 | 旋轉與 chi 比較八路和分段選擇，滿 16 位時可移動最後半圈旋轉 | [旋轉](../gen/seed9/rotate.py) |
| 295–299 | 環狀 CA 把每對更新寫成兩個 MAJ。偶數環可利用旋轉，奇數尾端要另處理 | [MAJ](../gen/seed6/ca.py) · [旋轉](../gen/seed10/orbit.py) · [奇數](../gen/seed11/odd.py) |

## 重建與驗收

下列指令從 repo 根目錄跑，輸出目錄要新建。`SRC` 指向 ex280 的既有 AIG。`RUN` 是原始實驗目錄，需保留 TSV 指向的 AIG 和相鄰輪次。ABC 驗證另需 `data/truth`。

```sh
mkdir -p run
RUN="$HOME/aig-round6/iwls-ladder/run/seed14"
python3 gen/seed5/shallow.py ex280 "$SRC" --out run/g3
python3 gen/replay_mix.py closing --run-dir "$RUN" --bench ex236 --out run/closing
python3 gen/replay_mix.py fusion --run-dir "$RUN" --bench ex255 --out run/fusion
g++ -std=c++17 -O3 gen/seed12/resynth.cpp -o run/resynth
python3 gen/replay_mix.py neighbor --engine run/resynth --run-dir "$RUN" --bench ex255 --out run/neighbor
for kind in g3 closing fusion neighbor; do
  python3 scripts/seed_batch.py "run/$kind/manifest.tsv" --out "run/$kind-check"
done
```

- [重組入口](../gen/replay_mix.py)保留候選加入順序。`closing` 以 `checknow.tsv` 起跑，`fusion` 和 `neighbor` 以 `broad.tsv` 起跑。實測重建 ex236 的 20 份和 ex255 的 3 份，與原檔逐位元相同，ABC 量測與等價檢查通過。這是抽驗。
- 早期 `finalmix` 使用 [share.py](../gen/seed12/share.py)，從 `stage5` 開始，依序讀 `stage4、stage3、early、before`。第十二輪再加當時已有的 `*raw.tsv`（排序），面積／節點／cut 上限為 7200／120000／95。第十三輪再加前一輪 `stage5、before`，上限為 8500／140000／105。兩輪都用 `joint` 和 `area depth`。
- [批次驗證](../scripts/seed_batch.py)檢查原始真值表等價性及 ABC 座標。合併前比較同深度或更淺的最小 AND，保留未被支配的點，包括超過最深固定上限的小電路。最後用[兩種口徑](seed14/README.md)分開重算。
- 版本庫保存方法、量測和來源。早期一次性原型、ABC 快取、全部中間 AIG 沒有完整封存。限時搜尋也可能因執行環境不同而變動。
