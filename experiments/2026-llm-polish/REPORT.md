# IWLS 2026 VBS 上的 AIG 與 DeepSeek 探索

## 結果

100 題的 2,186 個 VBS 點全部完成四法配對。把 DeepSeek 加入三種固定流程的前緣，凍結 VBS 參考分數從 **100.4871 升到 100.5570**（+0.0699）。逐點取四法的最小 AND，比逐點取最佳固定流程再少 **4,917 AND（0.0667%）**。DeepSeek 單獨與每點最佳固定流程相比為 506 勝、947 平、733 負，總量多 30,354 AND。固定流程與 DeepSeek 取得的改善有互補。

凍結輸入合計 7,527,398 AND，平均深度 53.941。表中的 AND、深度及改善輸入點數以相同 2,186 點計算。新增 Pareto 點數以各方法與凍結 VBS 合併後的前緣計算。

| 方法 | 總 AND（降幅） | 平均深度 | AND 改善點 | 新增 Pareto 點 | 凍結 VBS 作參考 | VBS 對合併前緣 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| polish-B | 7,386,536（1.871%） | 53.728 | 1,367 | 1,220 | 100.4025 | 99.0591 |
| resyn2rs | 7,430,200（1.291%） | 53.835 | 1,154 | 1,079 | 100.1700 | 99.4003 |
| kick3 | 7,424,866（1.362%） | 53.549 | 1,137 | 1,021 | 100.3726 | 99.1258 |
| DeepSeek | 7,407,341（1.595%） | 53.687 | 1,493 | 1,256 | 100.4323 | 98.9430 |
| 固定流程合併 | 7,376,987（1.998%） | 53.678 | 1,456 | 1,321 | 100.4871 | 98.9115 |
| 加入 DeepSeek | 7,372,070（2.064%） | 53.660 | 1,546 | 1,393 | 100.5570 | 98.7913 |

`c6bc226` 子集有 1,633 點、58 題，其中 53 題配對完整。加上 DeepSeek，子集分數由 100.6234 升至 100.7017。`d4ba7cd` 子集有 553 點、47 題，其中 42 題配對完整，子集分數由 100.2690 升至 100.3213。版本分數各自涵蓋不同的題目與輸入點，完整 100 題的表採逐點的同執行檔比較。

## 方法

- 凍結 VBS 為官方電路壓縮檔，commit `91ad493f4b7732fcbf5384c24c18baef3e07a0c2`，SHA-256 `ca57c09e8340f609be59006a61e0d0e16329621c0878623b42e24b164e85d0ed`。ABC 對全部 100 題、2,186 個電路量測 AND 與深度，形成 `vbs.tsv`。壓縮檔與官方文字表在 ex211、ex216、ex253 各有一點差異，本實驗以電路的 ABC 量測值為準。[官方 contest repo](https://github.com/alanminko/iwls2026-ls-contest/tree/91ad493f4b7732fcbf5384c24c18baef3e07a0c2)
- AIG 起初為 `d4ba7cdc0c363058a3c8a613091adaa10664f274`，遇到 GPU follow-up 容量錯誤後切到 `c6bc226c8b46968782d129d067f317d0fc2f1ef4`。已完成且四法皆未遇到該錯誤的點保留 `d4ba7cd`，受影響點與未完成點用 `c6bc226` 重跑四法。同一點的四法共用同一個執行檔。外部 runner 為 `ba4c48adc54d02deb6ab863f6b77308c6f01b804`。GPU 工作在 GPU host B 的 RTX 4070 Ti。每點以原始 VBS 電路開始，深度上限是該點的 ABC 深度 `D`，目標為最少 AND，同 AND 時選較淺者。[AIG PR #142](https://github.com/swear01/AIG/pull/142)
- 固定流程分別重複至一輪末的 AND 不再下降。polish-B 依 round 5 的五命令流程 `resyn2rs -F 2`、`resub -K 12 -N 2 -F 4`、`rewrite -z`、`refactor -z -N 12`、`resub -K 10 -N 2 -F 2 -z`。另外跑原生 `resyn2rs` 與原生 `kick3`。所有命令都受 `--max-depth D` 約束。
- 所有方法共用每點 4,000 engine ms 候選預算與 `/tmp/aig-ge-gpu.lock`。每個引擎命令結束後才能結算時間。跨過上限的命令計入使用時間，產生的狀態不列入最佳候選。計時使用 AIG `last_ms`，排除鎖等待、模型、檔案和 CEC。DeepSeek 額外有 12 turns、至多 10 個最佳化工具呼叫額度與 150 個命令額度，未用完 GPU 配額是量測中的一部分。
- 對最佳狀態以官方 `read_truth -xf …; st; &get; &cec -t …` 判定等價，再用 ABC `read_aiger; print_stats` 取得計分座標。每個參考深度 `L` 的分數是 `floor(100 × 參考 AND / 候選在深度 ≤ L 的最小 AND)`，先取題內均值，再對題等權平均。依兩個方向計分，以凍結 VBS 或合併前緣為參考。各法比較採四法都通過驗證的同一批輸入。
- GPU host B 找不到 `vault`，本機既有直連憑證對官方 Anthropic 相容端點得到 HTTP 402。實驗走本機 gateway `a local gateway`；三次探針回應 `deepseek/deepseek-v4.1-flash`。正式 run 每則模型回應保留名稱稽核。成本依實際 cache-hit、cache-miss 與 output tokens 換算 DeepSeek 公告費率，週六為離峰。[DeepSeek 模型與費率](https://api-docs.deepseek.com/quick_start/pricing/)

## 用量與驗證

先在 ex210、ex231、ex253、ex275、ex293 各跑最淺的一點。試跑的 20 個輸出全部通過 ABC，DeepSeek 等價費用 US$0.012573。其後按五種題目家族輪替擴跑，優先完成同一題的全前緣。

2,191 次有用量的探索共回報 21,820 則模型回應，欄位值為 `deepseek-v4.1-flash` 或 `deepseek/deepseek-v4.1-flash`。用量為 81,150,720 cache-hit、12,937,101 cache-miss、4,541,023 output tokens，按官方離峰價為 **US$4.9086**。這是等價費用，實際收費取決於 gateway 上游。計分 run 的中位模型流程時間（含工具）為 55.8 秒，實驗批次從 03:15 到 06:39。polish-B、resyn2rs、kick3、DeepSeek 的中位 engine ms 分別為 162、62、807、842。四法跨過上限才結束的命令分別出現在 45、17、406、132 點，跨界狀態按同一規則排除。

8,744 個計分輸出全數通過官方 ABC 等價、深度與 engine ms 檢查。含切換前結果和 43 個額外寫出的 AIG，實際產出的 10,322 個電路也全數等價。五次啟動測試在 runner 相容層修正後重試完成。`ex240_042` 的首次模型回應沒有呼叫 AIG，依原設定補跑通過。每點採指定引擎版本的一次有效 LLM 探索，量測對應 4,000 ms／12 turns 這組預算。輸出目錄和壓縮後的 trace 已通過金鑰掃描。

## 引擎切換

舊版的容量錯誤共 9 點、9 條命令，分別為 polish-B 1、resyn2rs 1、kick3 5、DeepSeek 2。受影響的九點四法均用修正版重跑並通過，修正版觀測到 0 次容量錯誤。舊版另有一次顯存不足，降到 10 路探索後該點重跑通過。逐點分派及容量錯誤原始清單在 `scores/engine-cohorts.tsv` 和 `scores/d4-capacity-errors.tsv`。PR #142 的 ex277 CUDA 回歸測試、修正版的 29 個 Explorer 測試，以及外部 runner 的 4 個測試均通過。

## 重跑與產物

在 GPU host B 的本目錄執行。兩個 detached worktree 內的 `build-GPU host B/aig` 均用 Ninja、CUDA arch 89、`-DFETCHCONTENT_SOURCE_DIR_CLI11=~/AIG/build/_deps/cli11-src` 建置，建置時將 `/usr/local/cuda/bin` 加入 `PATH`。DeepSeek 憑證由環境注入。

```sh
repo="$HOME/a separate AIG worktree"
python3 experiment.py --aig-repo "$repo" --points-file scores/c6-points.txt --out c6-fixed --methods polish-b resyn2rs kick3 --jobs 4 --engine-ms 4000
python3 experiment.py --aig-repo "$repo" --points-file scores/c6-points.txt --out c6-llm --methods deepseek --jobs 13 --turns 12 --engine-ms 4000 --max-usd 10.75
python3 experiment.py --aig-repo "$repo" --points-file scores/c6-retry-points.txt --out c6-retries --methods deepseek --jobs 1 --turns 12 --engine-ms 4000
cat scores/d4-paired.jsonl c6-fixed/results.jsonl c6-llm/results.jsonl c6-retries/results.jsonl > scores/results.jsonl
python3 score_run.py vbs.tsv scores/results.jsonl --methods polish-b resyn2rs kick3 deepseek --out scores/paired
```

試跑用 `--pilot` 取五點，舊版用 `--aig-repo a separate AIG worktree`。`best_state.aig` 是實際最佳 checkpoint，`best_flow.aigs` 是到達該狀態的流程，`trace.jsonl` 或 `trace.jsonl.gz` 保存包含分支與 restore 的完整引擎命令。`scores.json` 與 `pareto.tsv` 保存計分和前緣，`--complete-benchmarks` 可限四法覆蓋全部輸入點的題目。`contest_io.py` 可由官方壓縮檔重建 `vbs.tsv`。
