# IWLS 2026 真值表 seed 實驗

2026-12-12，GPU host C RTX 4060。預先選定 10 題，涵蓋 FP16 unary（ex236、239）、FP8（ex242、249）、整數算術（ex255、260、269、277）及 structured logic（ex285、295）。

**ABC 在這批題目表現較穩定。DeepSeek 生成的較小電路能補上 ABC 前緣的部分區間，但差距主要到 GPU 搜尋後才轉成分數。** 對凍結 VBS，ABC 單組 polish 後得 22.2050，合併 DeepSeek 前緣後得 26.9864。合併組多跑了 DeepSeek 的五個 seed。這些是 **10 題子集**成績，同時有兩種 seed 的 5 題也另外計分。

## 分數與前緣

每題在每個 VBS 深度 \(L\) 上取候選深度 ≤ \(L\) 的最小 AND 數，套用官方 `floor(100 × VBS AND / 候選 AND)`，無候選給 0。先以官方 scorer 對每題 VBS 深度平均，再對子集平均。每一欄累計保留前一階段的點。括號是 10 題合計的 Pareto 點數。[官方資料、scorer 與 VBS](https://github.com/alanminko/iwls2026-ls-contest/tree/91ad493f4b7732fcbf5384c24c18baef3e07a0c2)

| Seed 來源 | 有效題數 | 生成後 | 加 depth sweep | 加 polish-B |
| --- | ---: | ---: | ---: | ---: |
| 通用 ABC | 10/10 | 11.5993（13） | 21.7684（16） | 22.2050（24） |
| DeepSeek，含數值特徵修復 | 5/10 | 0.5455（6） | 6.7271（11） | 7.0400（12） |
| ABC ∪ DeepSeek | 10/10 | 11.9084（19） | — | 26.9864（36） |
| RTLREX | 8/10 | 1.5408（8） | 6.6019（19） | 6.8310（26） |

共同成功的 **5 題**（ex249、255、260、269、277），ABC 為 **13.4064 → 26.3417**，DeepSeek 為 **1.0909 → 14.0800**，兩組合併為 **14.0246 → 35.9044**。獨立的 CPU 參考組在每題選定的 ABC seed 上跑 `&deepsyn -T 5`，10/10 等價。單組 **13.6248**，併回原 ABC seed 為 **16.5148**，共用 56.367 秒生成時間。

下表的 `AND@深度` 是各階段前緣上最小 AND 的點。實際計分取整條前緣，較淺的點見 [逐點資料](run/frontiers.tsv)。逐題分數及兩個分母見 [10 題](run/scores.tsv)和 [5 題](run/scores-matched.tsv)。

| 題目 | DeepSeek seed 類型 | ABC AND@深度 | DeepSeek AND@深度 | RTLREX AND@深度 | ABC 分數 | DeepSeek 分數 |
| --- | --- | --- | --- | --- | --- | --- |
| ex236 | FP16 unary，無有效點 | 2414@17 → 2303@17 | — | — | 26.07 → 35.52 | 0 → 0 |
| ex239 | FP16 unary，無有效點 | 4176@25 → 3834@25 | — | — | 7.47 → 26.80 | 0 → 0 |
| ex242 | 辨識 E4M3FN 除法，RTL 有反例 | 2807@26 → 2593@17 | — | 11746@330 → 11196@334 | 1.40 → 8.53 | 0 → 0 |
| ex249 | FP8 加法型，依大小與差距分段 | 405@20 → 297@18 | 181@33 → 156@33 | 3385@105 → 2845@104 | 4.82 → 30.18 | 5.45 → 10.55 |
| ex255 | 無號 4×4 乘法，分組加 partial products | 278@11 → 231@11 | 90@15 → 83@15 | 94@19 → 85@17 | 12.50 → 26.17 | 0 → 25.00 |
| ex260 | 有號 4×4 乘法 | 223@14 → 202@9 | 125@20 → 105@19 | 125@20 → 105@19 | 16.40 → 26.40 | 0 → 0 |
| ex269 | 8-bit 無號 restoring 除法，除以零輸出 255 | 2859@24 → 2712@19 | 264@81 → 259@80 | 272@77 → 260@79 | 8.84 → 12.96 | 0 → 32.96 |
| ex277 | 12-bit 整數平方根，逐位試平方 | 297@18 → 275@11 | 238@49 → 186@41 | 2700@780 → 2476@717 | 24.47 → 36.00 | 0 → 1.89 |
| ex285 | Structured logic，無有效點 | 965@22 → 704@22 | — | 812@19 → 697@19 | 0 → 0 | 0 → 0 |
| ex295 | Structured logic，無有效點 | 10793@22 → 8498@26 | — | 9885@20 → 9424@21 | 14.02 → 19.49 | 0 → 0 |

- **Seed 的效應。** ex269 在生成階段已有 2859 → 264 AND 的差距。這個 DeepSeek 點深度 81，超出凍結 VBS 最大深度 76。ex249 在生成階段就有可計分的長路徑小面積點，加入 ABC 原始前緣後，該題由 4.82 升到 7.91。ex249 的分段規則由腳本檢查真值表後提供，DeepSeek 生成 RTL 並依 CEC 反例修復。
- **搜尋的效應。** ex269 將小面積 seed 延伸到 379 AND@44，DeepSeek 單組拿 32.96，與 ABC 的淺點合併得 41.54。ex255 也形成互補，合併得 41.33。多數分數增量在 depth sweep 已出現。ex260 即使降至最低 15 層仍高於 VBS 上限 13。
- **RTLREX 對照。** 使用同一 Yosys 與 GPU 流程，原始 seed 在七個有效題目因深度無法得分。ex269 polish 後為 27.80，接近同法搜尋的 DeepSeek 32.96。ex236 遇到 Yosys 不支援的 `$pow`，ex239 在 2 GiB 位址空間上限下配置失敗。[RTLREX 固定版本](https://github.com/wuqian-tang/RTLREX/tree/9ca80321b7e12c45cdb8a11b1cb1f2bb75f90ab2)

## 生成、時間與驗證

- **ABC。** 重跑 round 5 的 `collapse; strash`、`collapse; sop; fx; strash`、`collapse; muxes; strash` 與 `&ttopt`。前三種 30/30 通過，生成合計 23.311 秒。這版 ABC 的 `&ttopt` 在 10 題都觸發 assertion。
- **DeepSeek。** 以位寬、I/O 樣本、各輸出 support 與單調性、半字交換對稱性開跑，後續加入公開家族提示與真值表計算的數值特徵，將 ABC 的反例回傳修復。前三批辨識出四個整數題，逐題數值提示與修復加上 ex249。36 個 RTL 候選中 13 個通過，21 個有反例，2 個 Yosys 失敗。Yosys 0.69+post（`143eb14f9`）以 `synth -top seed -flatten; aigmap; opt_clean; write_aiger` 轉 AIG。
- **API。** GPU host C 無 `vault` CLI，按備援走本機 gateway 的 OpenAI 相容 API。使用環境變數注入認證。有效回覆模型為 `deepseek-v4.1-flash` 或帶 `deepseek/` 前綴的同名模型。88 個研究請求中 86 筆回傳用量，2 個 Pro 路由請求回 HTTP 400。研究請求 input 176,502（cache hit 15,104）、output 256,767（reasoning 219,978），52 筆回覆達 token 上限。首末請求跨度 475.719 秒，請求時間加總 2,051.588 秒。含連線試驗按官方離峰價換算 **US$0.17833**，gateway 實際帳單未核對。用量與批次時間在 [deepseek-usage.json](run/deepseek-usage.json)。[DeepSeek 官方價格](https://api-docs.deepseek.com/quick_start/pricing/)
- **GPU。** 每組每題以原始凍結分數選一個 seed，並列依 AND、深度排序。每 seed 同樣跑六分支，五個原始深度上限 \(D+\{0,2,5,10,20\}\)，以及 `balance; rewrite -d --rounds 0; balance` 取得的深度。各分支從 seed 開始跑一次 `resyn2rs --max-depth`，再跑同一限制的內建 `polish`（polish-B）。GPU host C 的同一把 `/tmp/aig-ge-gpu.lock` 鎖住每個 GPU process，鎖與執行各有 timeout。ABC 13.735 秒、DeepSeek 3.084 秒、RTLREX 10.812 秒為 GPU process wall 加總。分別有 **120/120、54/54、96/96** 個寫出的候選通過 CEC 與 stats 核對。DeepSeek ex249 與 ex277 合計四個分支觸及 AIG node capacity，保留成功寫出的結果。ex277 的錯誤分支在重跑時有變化。
- **計分前核對。** 用固定 commit 的官方 `equivalent()` 和 `aig_stats()` 重驗，331/331 個登錄 AIG 等價且 AND/深度一致。Yosys 的 AIGER header 會計入 ABC 讀回時合併的節點，正式結果統一採 ABC `print_stats`。這項更正改變 ex269 的 seed 選擇，該題已用同預算重跑。ABC 1.01（2026-09-25 build）。AIG 執行檔來自 `d4ba7cdc0c363058a3c8a613091adaa10664f274` 的 detached worktree。[驗證明細](run/verification.tsv)

## 重跑

從 `experiments (iwls-seed)` 執行。保留的 `data/official` 含選定真值表、scorer 與完整壓縮 VBS，`data/rtlrex` 含選定來源 RTL，原始提交寫在兩個 `SOURCE_COMMIT`。`run/llm*/` 保留每個 prompt、回覆文字、候選 RTL、CEC 與用量。可從現成 AIG 重算，重新生成時模型回覆和 GPU 搜尋結果可能變動。

```bash
benches=(ex236 ex239 ex242 ex249 ex255 ex260 ex269 ex277 ex285 ex295)
truth=data/official/benchmarks/truth
score=(python3 scripts/frozen_score.py data/official/score_iwls2026.py
       data/official/virtual_best_solver.tar.gz --benches "${benches[@]}")

python3 scripts/baseline.py "$truth" run/recheck-abc "${benches[@]}"
python3 scripts/rtlrex.py --out run/recheck-rtlrex "${benches[@]}"
"${score[@]}" --points run/recheck-abc/points.tsv --select abc > run/recheck-abc/selected.tsv
python3 scripts/polish_compare.py run/recheck-abc/selected.tsv run/recheck-abc-gpu
python3 scripts/polish_compare.py run/deepseek-selected.tsv run/recheck-deepseek-gpu

"${score[@]}" --points run/abc/points.tsv \
    --points run/abc/points.tsv run/polish-abc/abc/points.tsv \
    --points run/deepseek.points.tsv \
    --points run/deepseek.points.tsv run/deepseek-polish.tsv
# 加 --frontier 可輸出每題前緣。
abc -q "read_truth -xf $truth/ex269.truth; st; &get; &cec -t run/llm_guided/ex269/ex269-r1-1.aig"
```

生成的主要 prompt 變體可用下列命令重跑，使用已注入的 `DEEPSEEK_API_KEY`。首次 JSON 批次使用預設 `--effort low --max-tokens 4600 --rounds 3`，非思考 JSON 批次用 `--effort none --max-tokens 3600 --rounds 3`。數值特徵和修復則分別讀取 `run/probe`、`run/probe-repair`，只有目錄內的題目要跑。

```bash
python3 scripts/deepseek_seed.py --truth "$truth" --out run/recheck-llm \
    --base-url http://a local gateway/v1 --plain --family-hints \
    --effort none --max-tokens 2600 --rounds 2 "${benches[@]}"
python3 scripts/deepseek_seed.py --truth "$truth" --out run/recheck-fp8 \
    --base-url http://a local gateway/v1 --plain --effort none \
    --max-tokens 7000 --rounds 2 --extra run/probe-repair ex249 ex242
```

AIG 保留可執行檔 `a separate AIG worktree/iwls-seed/build-GPU host C/aig`，SHA-256 為 `ad8d1eed7ad828acbeaa6d6a63257c8365071d77937cddeed4eaef8a5ffba496`。重建於 GPU host C 用 Ninja、CUDA PATH、`-DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=OFF`，並設 `-DFETCHCONTENT_SOURCE_DIR_CLI11=$HOME/AIG/build/_deps/cli11-src`、`-DFETCHCONTENT_SOURCE_DIR_CADICAL=$PWD/run/cadical-src`。保留的 CaDiCaL 副本與建置 log 供重建。

## 剩餘問題

通用 ABC seed 的淺點較穩定。DeepSeek 辨識較有把握的算式仍需深度導向的 RTL 架構，例如 ex260 的短路徑乘法與 ex277 的逐位餘數平方根。FP8 除法、兩題 FP16 unary 及兩題 structured logic 仍無等價 RTL。這批屬小樣本，數值特徵與修復輪次是按初步結果加做的。完整 100 題的覆蓋率、成本及分數仍待量測。
