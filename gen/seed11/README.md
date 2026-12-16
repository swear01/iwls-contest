# 第十一輪生成器

以下是各架構的初始電路範例。從 repo 根目錄執行，需 Python 3.10 以上、ABC 和本機的參考函數。原始電路與後續映射版本的座標分列在[實驗表](../../ladder/seed11/ledger.tsv)。產出的電路都需要再對原始真值表做等價檢查。

```sh
G="$PWD/gen/seed11"
mkdir -p run/s11
git show e35e6e9:ladder/FRONTS.tsv > run/s11/before.tsv
cd run/s11
python3 "$G/div6.py" compact ex265.aig
python3 "$G/div.py" 5 Cage/base ex266.aig
python3 "$G/prefix.py" --bench ex282 --depth 12 --shared-care --out ex282
python3 "$G/banks.py" ex297 ex297.aig --address 1,3,5,7,9
python3 "$G/odd.py" ex296 ex296.aig --mode byte --bits 1,2,3,4,5,6 --chunk 8
python3 "$G/fly.py" ex286 wing 12 ex286.aig
python3 "$G/mul.py" ex261 --out ex261
python3 "$G/fp4.py" orient ex250.aig --tail --parallel --merge --trim
python3 "$G/add.py" ex245 ex245.aig --style droppairdirectlane
python3 "$G/residue.py" carry-binary-equal-nonzero-cycle ex248.aig
python3 "$G/hypot.py" ex244 ex244.aig --mode cap --rel shared
python3 "$G/exp.py" ex200 --q 16 --radix 2 --split 10 --out ex200.aig
python3 "$G/tanh.py" ex209 --b 3 --q 5 --out ex209.aig
python3 "$G/frac.py" ex212 ex212.aig --cut 9
python3 "$G/power.py" ex219 ex219.aig --mode light --shift 44000
python3 "$G/fpow.py" ex232 --bits 6 --mode gate --out ex232.aig
python3 "$G/sqrt.py" ex277 ex277.aig --arch phase --cut 2 --count 3 --mode 17
```

| 工具 | 方法 |
|---|---|
| div6、div | 4 位除法用兩個有重疊的條件直接解最低商位。較大除法以比較器和分割的例外表產生各位。 |
| prefix | 把鏡像位元的差值配對，轉為計算置位數的第二低位。按位元選 MUX 或多數決，ex282 的 `--shared-care` 利用輸出相同時控制值無關的條件。 |
| banks、odd | 偶數寬度每 32 個位址可以選不同的切分位元，讓兩側函數都能在四層內完成。奇數寬度用末對的狀態消去一個輸入。 |
| fly、mul、sqrt | 非對稱門檻交換、乘積分區與閘級共用、循序選擇 Gray 或二進位平方根比較。 |
| fp4、add、residue、hypot | 乘積相對位置、共用高位尾數和、餘數週期分解與平方中點門檻。 |
| exp、tanh、frac、power、fpow | 分別針對合法捨入區間、曲率修正、尾數借位、立方與立方根分段和半精度冪設計。 |

## 重組已驗證的電路

下列命令延續上一段的工作目錄。before.tsv 的 file 欄指向實驗主機的 AIG。需 C++17 編譯器。輸出目錄請使用新的名稱。

```sh
g++ -std=c++17 -O3 -Wall -Wextra "$G/care.cpp" -o care
source_aig=$(awk '$1=="ex245"{print $5;exit}' before.tsv)
python3 "$G/care.py" "${source_aig/#\~/$HOME}" reduced.aig --engine ./care --seed -7
python3 "$G/exchange.py" before.tsv --bench ex277 --out exchange
python3 "$G/refine.py" before.tsv --bench ex277 ex250 ex265 --engine ./care --out refine
```

- **care** 在反向走訪時逐一反轉內部節點，以全輸入模擬找出能被任一輸出觀察到的輸入組合。替換邏輯只需在這些組合上與原節點一致。一次只用拓撲序在前的訊號，並檢查深度。種子 0 只接受嚴格省閘的替換。正值允許等面積重組，負值再嘗試兩層替換。Python 端比較所有輸出真值表，另用 ABC 獨立驗證。
- **exchange** 先找出跨電路相同或反相的函數，再以實際保留的節點和到達時間決定採用哪種實作。可用 `--donors` 加入歷史快照作為替換來源。輸入表需要 bench、depth、ands 和 file。
- **refine** 輪流執行 exchange 和 care，每回合保留未被支配的面積與深度組合。只輸出優於輸入前緣的候選。兩個方法都設有搜尋範圍，無法保證最優。

### 本輪中間資料

[研究資料](../../ladder/seed11/)的 early.tsv、stage2.tsv 到 stage5.tsv 分別保存再次映射、兩層替換、跨架構交換、再次簡化和最後兩輪重組的輸入。以 `~/` 開頭的路徑相對於實驗主機的家目錄，其餘相對於 iwls-ladder/run/seed11。沿用這些表時，請從實驗目錄執行或改寫 file 欄。最後一段用 stage5.tsv 作為輸入，額外來源為 stage3.tsv 和 before.tsv，參數為 `--passes 2 --area 4400 --nodes 65000 --cut 85 --care-area 1150`。這些表可追溯候選，不含原始 AIG。
