# 2026-12-12 夜間：IWLS 2026 × DeepSeek

兩份詳細報告：
- 打磨（VBS 為輸入）：`iwls-llm/REPORT.md`，Pareto 在 `iwls-llm/scores/paired/pareto.tsv`
- 起始電路（seed）：`iwls-seed/REPORT.md`

## 1. DeepSeek explorer 打磨 VBS（完整 100 題、2,186 點）

每點從凍結 VBS 電路出發，深度上限 = 該點深度，每法 4,000 engine ms；DeepSeek 另限 12 turns。四法在同一點共用同一個執行檔。8,744 個計分輸出全部通過官方 `&cec -t`、深度與預算檢查（主 session 另外抽 4 點重驗，全部等價）。

| 方法 | 總 AND 降幅 | 凍結 VBS 作參考的分數 |
| --- | ---: | ---: |
| polish-B | 1.871% | 100.4025 |
| resyn2rs 迴圈 | 1.291% | 100.1700 |
| kick3 | 1.362% | 100.3726 |
| DeepSeek 單獨 | 1.595% | 100.4323 |
| 固定流程合併 | 1.998% | 100.4871 |
| 固定 + DeepSeek | 2.064% | **100.5570（+0.0699）** |

- **結論：** 在 4 s／12 turns 這組預算下，DeepSeek 帶來的增益很小。它對每點最佳固定流程是 506 勝、947 平、733 負，合計反而多 30,354 AND；但和固定流程互補，合併後再省 4,917 AND（0.067%）。
- **成本：** 以官方離峰價換算 US$4.91，跑了 03:15–06:39。

## 2. 起始電路（10 題子集，不是 100 題分數）

| seed | 有效題數 | 生成後 | GPU sweep + polish 後 |
| --- | --- | ---: | ---: |
| 通用 ABC | 10/10 | 11.60 | 22.21 |
| DeepSeek 辨識 + RTL | 5/10 | 0.55 | 7.04 |
| ABC ∪ DeepSeek | 10/10 | 11.91 | **26.99** |

- **DeepSeek 的長處：** 在整數題能給出小面積、但很深的 seed，例如 ex269 除法 264 AND@81。分數要經 GPU depth sweep 才出現，ex269 單題因此達 32.96。
- **DeepSeek 失敗的題：** FP16、FP8 除法和 structured logic 都失敗。
- **成本：** US$0.18。
- **驗證：** 331/331 個輸出經官方重驗，全部等價。

## 3. 過程中修的引擎 bug

`GPU follow-up exceeded its node capacity` 是非決定性的錯誤，在 IWLS 小電路上常見。已由 PR #142 修正，main 現為 c6bc226。

- **GPU host A 驗證：** 39/39 tests 通過；ex277 重現案例跑 10/10 次都成功且等價；b19、netcard 時間不變。
- **對實驗的影響：** 受影響的 9 點已用修正版重跑。

## 4. 剩餘問題

- **不是直連 DeepSeek 官方 API。**
  - GPU host C 和 GPU host B 都沒有 `vault`，GPU host B 上的直連憑證被官方回 HTTP 402（可能是餘額不足）。
  - 兩邊都改走本機 gateway，每則回應的 model 欄位都是 `deepseek-v4.1-flash`。
  - 費用是換算值，實際帳單沒有核對。
- **只測了一組 explorer 預算**（4 s／12 turns，每點一次）。更大預算、或以整個前緣為 objective（Pareto driver over `--max-depth`）都還沒測。
- **seed 只測了 10 題。** DeepSeek RTL 需要以深度為導向的架構提示；FP16、FP8 除法和 structured logic 都還沒有等價的 seed。
- **磁碟：** 產物約 600 MB，放在 `iwls-llm/`（c6-fixed、c6-llm、runs、contest）。重跑需要這些檔案，所以先保留。
