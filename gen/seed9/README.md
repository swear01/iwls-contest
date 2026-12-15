# 第九輪生成器

從 repo 根目錄執行，需 Python 3.10 以上與 ABC。以下是各工具的個別範例。原始 seed、ABC 和 GPU 結果分別列在[候選紀錄](../../ladder/seed9/ledger.tsv)，範例只產生初始電路或指定的後處理版本。

```sh
G="$PWD/gen/seed9"
mkdir -p run/s9
git show aa555d7:ladder/FRONTS.tsv > run/s9/before.tsv
cd run/s9
python3 "$G/shallow.py" ex206 ex206.aig --cubes
python3 "$G/trigon.py" ex226 --gc 25 --drop 3 --cap 6 --align --out ex226.aig
python3 "$G/exps.py" ex200 cuts --q 15 --out ex200.aig
python3 "$G/rp.py" ex234 ex234.aig --bits 5 --prec 6 --drop 3 --curve 5
python3 "$G/add.py" ex245 ex245.aig --style sort
python3 "$G/hyp.py" arc/pair-short-8 ex243.aig
python3 "$G/dp.py" gap ex250.aig --compact --late
python3 "$G/shortmul.py" ex256 --out products --method rows
python3 "$G/twist.py" ex289 fused 0 2 ex289.aig
python3 "$G/rotate.py" ex291 octal ex291.aig --orders 1023,1023,1023 --post g
python3 "$G/torus.py" ex295 skip ex295.aig
```

| 工具 | 結構與用途 |
|---|---|
| shallow | 低四位共用布林函數，依訊號到達時間合併選擇項。忽略不影響輸出的符號位。`--compact` 合併連續位址，`--cubes` 可跨任意位元合併。 |
| trigon | 半精度先做帶符號數字常數乘法，再選二進位小數點。bfloat16 跨指數共用 2/π 的視窗。 |
| exps、rp | 指數函數共用門檻或分段線性表。冪函數按曲率與指數區間共用修正項。 |
| add、hyp、dp | FP8 加法分開處理接近消去與遠距離對齊。hyp 產生餘數或商。dp 依乘積的相對指數做捨入。 |
| shortmul | 將部分積分列或分帶，再依輸出延遲選擇可共享的邏輯。輸出是目錄。 |
| twist、rotate、torus | 分別探索受輸入控制的 butterfly、旋轉與 chi、跨輪共用狀態的環狀自動機。 |

## 從已驗證的舊電路出發

下列命令延續同一工作目錄，需要實驗主機上的舊 AIG。先從公開 VBS 檔名取得深度限制。重建使用我方的電路，公開隊伍的 AIG 只參與評分。

```sh
python3 - <<'PY'
from pathlib import Path
import csv, tarfile
with tarfile.open('../../data/official/virtual_best_solver.tar.gz') as archive, open('targets.tsv','w') as f:
    print('bench','L',sep='\t',file=f)
    for m in archive:
        if m.isfile() and m.name.endswith('.aig'):
            b,d = Path(m.name).stem.split('_')
            print(b,int(d),sep='\t',file=f)
with open('before.tsv') as f:
    src = next(r['file'] for r in csv.DictReader(f,delimiter='\t')
               if r['bench']=='ex275' and r['depth']=='6')
Path('source.txt').write_text(str(Path(src).expanduser()))
PY
python3 "$G/rewire.py" "$(cat source.txt)" ex275.aig --cap 6 --steps 700 --seed 0
python3 "$G/recover.py" before.tsv --targets targets.tsv --bench ex275 --out recover
python3 "$G/recover.py" before.tsv --targets targets.tsv --bench ex295 --out retry \
    --fallback-from ../../ladder/seed9/mappings.tsv
```

`rewire.py` 反轉候選節點，用全輸入模擬求出會影響輸出的條件，再找可替換的訊號組合。適合小電路。範例把 ex275 在第 6 層從 36 個 AND 降到 35。

`recover.py` 從前緣選出不同深度的電路，分別跑 ABC。對每個目標深度，從各電路挑可用的輸出邏輯，按合併後的 AND 總數選擇組合。`runs.tsv` 記錄每次映射，`manifest.tsv` 只列有改善的完整電路。若個別流程逾時，`--fallback-from` 接受一或多份映射紀錄，對受影響的來源深度以較小的 cut 數重試。每份輸出仍需用 ABC 檢查原始真值表和實際面積、深度。
