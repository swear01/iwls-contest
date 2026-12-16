# Depth-ladder playbook（給 LLM session 執行的工作流程）

> 這份流程記錄早期缺深度的階段。第十四輪已覆蓋全部 2,186 個固定目標。後續請先查[合成方法](METHODS.md)，兼顧淺層面積與深處重組。

目的：把「補深度覆蓋」變成一個可重複、可分工、可驗收的流程，而不是每次靠靈感挑 seed。

## 為什麼是深度覆蓋

計分定義：對 VBS 的**每一個**層數 L，取所有層數 ≤ L 的候選中 AND 最小者。缺一個深度就是零分。

`~/aig-round6/iwls-sem/REPORT.md` 的實測結論：

- 14 類裡有 10 類的損失主要來自**深度 miss**，不是面積：在有語意點的地方，面積是 VBS 的 0.6–1.0；但 17–39% 的 VBS 深度比我們最淺的點還淺。
- 全深度掃描（`vbs` 模式）相對 5 個 caps 只多 **+0.46**（封頂），因為**最佳化器只能把路徑變短，不能把結構變淺**。低於 seed 自身 dmin 的深度，掃再密也拿不到。
- 換 ABC 後處理腳本對面積只有 1.09–1.10× 的影響，但它**是深度槓桿**（FP8 raw 中位深度 70 → 24–47）。所以「換腳本不重要」只在面積上成立，在深度上不成立。

推論：**唯一能真正補深度的是 seed 結構本身**（改變 dmin），加上 caps 讓同一結構在不同深度各出一個點。

## 核心規則：band assignment

對每題，先看 VBS 的深度分佈，切成兩段，**兩段用不同的產生器**：

- **淺段**（L ≤ 約 1.3 × 語意結構的 dmin）：用**通用表層方法**（collapse / SOP / BDD / `&if`、在目標深度 L 上做精確或近似分解）。
- **深段**：用**語意結構**。

不要硬把語意結構塞進淺段。實測例子：CA 的每輪成本 ~5.5 層，VBS 的 ex299 從深度 17 就有點、ex297 從 15、ex295 從 15，任何「逐輪展開」的電路都不可能到那裡；而 k=3 的局部摺疊會爆到 6408 ANDs。淺段就該交給通用分解。

前緣 = 兩段的聯集。這正是冠軍隊伍的做法（Ningbo 淺端、NUP 深端）。

## 迴圈（每題、每段各跑一次）

1. **量測**：產生 `gaps.tsv` — 每題「VBS 有的深度」對「我們已覆蓋的深度」，列出 miss 的 L（這是唯一該最佳化的訊號）。
2. **選產生器**：依 band 規則；若是語意結構，從下面的旋鈕表挑**會動深度**的那個旋鈕。
3. **產骨架階梯**：旋鈕取一整排值（不是手挑 2–5 個變體），每個骨架記 (旋鈕值, AND, 深度)。
4. **驗證**：每個骨架都要 `&cec` 對原始真值表，不等價的直接丟。
5. **GPU**：每個骨架用 `vbs6` caps 掃描、固定深度做面積最小化、keep-best，記點。
6. **計分與 diff**：用官方 scorer 逐 (bench, VBS 深度) 算，輸出新的 miss 清單。
7. **停**：沒有 miss，或每 GPU 分鐘的邊際增益低於門檻；把「哪個旋鈕真的推動深度」寫進該家族 NOTES。

## 旋鈕表（已知有效的深度槓桿）

| 家族 | 深度旋鈕 | 階梯 |
|---|---|---|
| 乘法 / 平方 | 壓縮器拓撲、前綴加法器稀疏度、folded squarer | ripple → Brent-Kung → Kogge-Stone；Dadda vs Wallace；平方器只留 i≤j |
| 除法 / isqrt | radix（1/2/4）、迭代展開度、restoring vs non-restoring | 註：restoring 在 VBS 面積仍 1.3–2× |
| 浮點一元 | 查表分解（flat → bipartite → multipartite）、range reduction、多項式次數 | bipartite ≈ flat 的一半面積、兩倍深度 |
| FP8 二元 | 平行 normal/subnormal 路徑、延遲導向 ABC 後處理 `+dg/+sg/+syn8/+g8` | 實測讓 FP8 分數 2–4× |
| prefix / butterfly | 前綴稀疏度、控制合併（把控制 XOR 推過前一級 mux，每級 4 層 → 2 層） | |
| rot+chi | barrel（14 層 ~550–710 AND）vs radix-4 one-hot（13 層 ~600–840 AND） | 16:1 shifter 要 6 層才能到 12 |
| ring CA | 每級輪數 K、前 K0 輪塌成 SOP、淺段的局部鄰域摺疊 | `ca_stageK`、`ca_firstKc+stageK`、K∈{1,2,3}、K0∈{2,3}；k≥3 會爆 |

## 角色（可以一個 agent 全包一個家族，同時最多 3 個家族）

- **ladder architect**：讀語意與 VBS 深度分佈，定 band 邊界、選旋鈕與階梯。
- **builder / sweeper**：產骨架、驗證、跑 GPU、記點。
- **verifier**：獨立 `&cec` 與 stats 複核（不信任 builder 自報）。
- **gap driver**：維護 `gaps.tsv`，每輪指出「下一個該補的 (bench, L)」與建議旋鈕。

## 產物

`ladder/<bench>/skeletons.tsv`（旋鈕 → AND/深度）、`points.tsv`、`gaps.tsv`、`NOTES.md`；頂層 `REPORT.md` 要有一張表：每題的 VBS 深度覆蓋率（改前/改後）、分數（改前/改後）、以及哪個旋鈕貢獻最大。

## 硬規則

- 只支援 CUDA 建置；GPU 主機 valkyrie / mazu / cthulhu / **athena**（RTX 4090、driver 620.70.10、CUDA 13.5）。
  鎖 `/tmp/aig-ge-gpu.lock` 是**每台機器各自**的檔案，只互斥同一台機器上的 worker，跨主機不互斥。
- `polish_compare.py` 的引擎來自 `$AIG_BIN`，預設值是 PATH 上的 `aig`；**athena 的 PATH 上沒有 `aig`**，
  不設就得到 `[Errno 2] No such file or directory: PosixPath('aig')`，`jobs.tsv` 記成 `gpu_error`。
  athena 的 CUDA 建置是 `$HOME/AIG/build/aig`：
  `AIG_BIN=$HOME/AIG/build/aig python3 scripts/polish_compare.py run/sel.tsv run/gpu-x --caps vbs6`。
  看到 `gpu_error` 先檢查這行，不要推論成「本機沒有 GPU」。
- 不要開 codex / GPT session（額度用完）。
- 新東西只寫在自己的新目錄；不要動 `iwls-sem/`、`iwls-astra/`、`iwls-seed/` 的既有資料。
- 每個登記的點都必須對原始真值表 `&cec` 通過；不等價的不准計分。
- caps 預設用 `vbs6`（同成本、比 `D+{0,2,5,10,20}` 好）。
- 不要依賴 `&ttopt`（我們的 ABC build 會 assert）。
- 主 I/O 沒有 don't care：候選必須與完全指定的真值表全等價。don't care 只能用在結構內部的不可達狀態與 observability。
