# IWLS 續跑摘要

目標 95 分。基準 [第十二輪](seed12/README.md) `c966821`，13 隊賽後模擬 91.932512，固定 91.935301，2,186 個目標全覆蓋，對 NUP 領先 74 題。保留 [FRONTS.tsv](FRONTS.tsv) 和原始 AIG 作比較。每輪完成後替換這份短摘要，Issue #2 合併更新一次。

## 選題

第十二輪已試雙節點替換、跨電路共享、CP-SAT、乘積重寫。全題批次可續跑，專用設計依增益或新假設挑選。

- ex250 點積 L32 有 332 AND，凍結基準 219。試把符號及捨入條件提前到乘積生成。
- ex277 平方根 L14 有 180，基準 115。兩位並算改善深層。第十三輪先導試驗 `mix`、cut 3、schedule 1–4、fast 9 或 11 全部等價，8 個都未勝出。改試共用相鄰平方門檻。
- ex245 加法 L13 有 976，基準 578。試分開抵消與快速捨入路徑。

## 派工與驗收

久置的長對話改開新 thread，只傳所選題目的目標、試過的方向、檔案及驗收指令。Pi 用 `opencode-go/deepseek-flash` 做明確實作及測試。主線或強推理模型負責設計、難題及審核。生成器見 [gen/seed12](../gen/seed12/README.md)。實驗區為 `~/aig-round6/iwls-ladder/run/seed13/<組名>/`，先導檔案在 `pilot/`。

從 repo 根目錄執行。候選 TSV 欄位為 `bench knob file`，使用 Tab 分隔，檔案路徑相對於 TSV 或用絕對路徑。

```sh
D="$HOME/aig-round6/iwls-ladder/run/seed13"
python3 scripts/seed_batch.py "$D/pilot/out/manifest.tsv" --out "$D/pilot/recheck"
```

每次指定新輸出目錄。ABC 重新量測每筆，與本批及前緣一起篩選。`checked.tsv` 留存全部，`manifest.tsv` 只留新階梯，不登記。有失敗時回傳非零。只回報改善和例外。每輪定稿仍要複驗最終電路，核對固定分、13 隊模擬與原領先題，參考[上輪指令](seed12/README.md#驗證與重現)。
