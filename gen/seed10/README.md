# 第十輪的 12 個合成工具

從 repo 根目錄執行，需 Python 3.10 以上、ABC 以及各題的本機參考函數。以下是初始結構的範例。部分最佳點另有 ABC、GPU 或邏輯替換步驟，見[驗證紀錄](../../ladder/seed10/ledger.tsv)。一個 AIG 必須先對原始真值表通過等價檢查，再依 ABC 實測的 AND 數與深度評分。

```sh
G="$PWD/gen/seed10"
mkdir -p run/s10
git show c399c3b:ladder/FRONTS.tsv > run/s10/before.tsv
cd run/s10
python3 "$G/orbit.py" ex295 orbit.aig --low 3 --orient fold --cluster
python3 "$G/orbit.py" ex299 periodic.aig --low 3 --orient best --stabilize --fast
python3 "$G/ring.py" ex297 carry carry.aig
python3 "$G/accum.py" fma.aig --mode mod --finish inverse --direct
python3 "$G/dot.py" direct fp4.aig --late --invert
python3 "$G/dot.py" radix int.aig --project --width 4 --early --budget 0
python3 "$G/fpadd.py" ex245 add.aig --style treebypass
python3 "$G/sq.py" ex270 --out squares --radius 3 --breakpoints
python3 "$G/root.py" ex277 root.aig --arch gray --first 3 --look 0
python3 "$G/cubic.py" ex216 cube.aig --layouts 25
python3 "$G/log.py" ex205 --q 15 --b 2 --curve 1 --cut 4 --phase 9 --clip --out log.aig
python3 "$G/waves.py" ex206 --flat --direct --steps 1 --index 10 --tail 6 --out sin.aig
```

| 程式 | 關鍵設計 |
|---|---|
| orbit | 適用於偶數長度的環狀自動機。預設由偶數位決定位移。`--orient best` 搜尋較省邏輯的等價方向，`fold` 估算重複列的節省，`--cluster` 實際合併。週期位移可用 `--stabilize` 比較成本。 |
| ring | 在跨輪狀態中預先區分下一輪的分歧分支。偶數寬度可以用 carry，奇數寬度保留末位的特殊處理。 |
| accum | 先比較量值，再用六位視窗對齊小的運算元。保留次正規數尾數及捨入資訊。 |
| dot | direct 針對每個輸出位直接選取指數與係數遮罩。ternary 測試 3 的冪乘 2 的冪。radix 分開處理整數內積的高低位和進位。 |
| fpadd | 指數差超過捨入視窗就停止對齊，平行產生候選進位。 |
| sq | 利用平方的對稱部分積，將相鄰對角線的進位合併。`--out` 指定輸出目錄。 |
| root | 由三角數取得下一個平方根位元，改用低位模數比較。 |
| cubic | 用多種位元分割構成布林矩形，依剩餘深度與可共用的節點選擇覆蓋。 |
| log | 對合法捨入區間擬合斜率與截距，將曲率和指數常數併入同一棵進位保留加法樹。 |
| waves | 共用角度縮減的乘積視窗，平行偵測前導位元。 |

## 已有電路的重組

以下範例接續前面的工作目錄，需要實驗主機上的舊 AIG。只取公開 VBS 檔名中的目標深度。

```sh
python3 - <<'PY'
from pathlib import Path
import tarfile
with tarfile.open('../../data/official/virtual_best_solver.tar.gz') as archive, open('targets.tsv','w') as f:
    print('bench','L',sep='\t',file=f)
    for m in archive:
        if m.isfile() and m.name.endswith('.aig'):
            b,d = Path(m.name).stem.split('_')
            print(b,int(d),sep='\t',file=f)
PY
python3 "$G/splice.py" before.tsv --bench ex209 --out first
python3 "$G/splice.py" before.tsv --bench ex281 --area 7800 --nodes 44000 --cut 28 --out other
python3 "$G/reselect.py" before.tsv targets.tsv nearby --bench ex245
```

`splice.py` 用全輸入模擬辨識相同或反相的內部訊號，將原電路的一部分換成另一個版本的等價邏輯。每次替換都計算真正新增的 AND，並考慮允許的深度。用 `--donors` 加入其他已驗證的電路表，欄位為 bench、depth、ands、file。標記 graft 的實驗用第九輪與本輪新架構的合併前緣做輸入，第九輪做額外來源，參數為 `--area 9000 --nodes 70000 --cut 55`。

`reselect.py` 估算臨近深度的面積改善潛力，每題選最多四個來源跑四條 ABC 流程，再按輸出選擇符合上限的組合。目錄中包含 runs.tsv 與 manifest.tsv。搜尋可能錯過其他組合，全部輸出都需要獨立驗證。
