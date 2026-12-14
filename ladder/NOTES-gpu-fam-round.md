# GPU round：把 athena 的 4090 補到三個沒跑過 GPU 的家族（2026-12-14）

一支主 session 在各家族收工後才發現 `polish_compare.py` 一直被誤判成「athena 沒有 GPU」（原因見 PLAYBOOK「硬規則」與 `projects/iwls-ladder/gpu-stage-aig-bin`），所以 fp8（ex240–249）、dot/矩陣/FMA（ex250–254）、isqrt（ex275–279）三個家族完全沒有 GPU 階段。這一輪把它補上：不新增產生器，只對**已登記前緣的最淺 4 個點**做固定深度面積最小化。

## 怎麼跑的

```sh
cd ~/iwls-contest
# 種子 = 每題前緣最淺 4 階（scripts/front_report.py 的輸出），共 78 個
AIG_BIN=$HOME/AIG/build/aig python3 scripts/polish_compare.py \
  ~/aig-round6/iwls-ladder/run/fam_gpu_seeds.tsv \
  ~/aig-round6/iwls-ladder/run/gpu-fam/out-plus --caps plus
AIG_BIN=$HOME/AIG/build/aig python3 scripts/polish_compare.py \
  ~/aig-round6/iwls-ladder/run/fam_gpu_seeds.tsv \
  ~/aig-round6/iwls-ladder/run/gpu-fam/out-vbs6 --caps vbs6

cd ~/aig-round6/iwls-ladder
python3 scripts/import_gpu.py run/gpu-fam/out-plus --prefix gpu-fam-plus
python3 scripts/import_gpu.py run/gpu-fam/out-vbs6 --prefix gpu-fam-vbs6
python3 scripts/front_report.py
```

種子檔 `run/fam_gpu_seeds.tsv`（`arm/bench/file/tag`），輸出 `run/gpu-fam/out-{plus,vbs6}/front/points.tsv`，登記後的 `src` 前綴是 `gpu-fam-plus/…` 或 `gpu-fam-vbs6/…`。

## 成本與驗證

| 輪 | 種子 | 候選 | `&cec` ok | GPU 秒 | wall |
|---|---:|---:|---:|---:|---:|
| `--caps plus` | 78 | 936 | 936 | 93.6 | 325 s |
| `--caps vbs6` | 78 | 914 | 914 | 99.7 | 351 s |
| 收點（獨立再 `&cec`） | — | 1850 | 1850（bad 0） | — | 兩次各約 1 分鐘 |

## 分數（`fam_gap.py`，前 = 各家族收工時）

| bench | 前 | 後 | 差 |
|---|---:|---:|---:|
| ex240 | 55.53 | 57.38 | +1.85 |
| ex241 | 65.60 | 70.80 | +5.20 |
| ex242 | 66.93 | 70.40 | +3.47 |
| ex243 | 102.81 | 105.01 | +2.20 |
| ex244 | 55.65 | 60.88 | +5.23 |
| ex245 | 41.05 | 44.45 | +3.40 |
| ex246 | 57.09 | 61.55 | +4.46 |
| ex247 | 61.75 | 68.00 | +6.25 |
| ex248 | 45.88 | 46.62 | +0.74 |
| ex249 | 57.18 | 62.00 | +4.82 |
| ex250 | 41.05 | 45.20 | +4.15 |
| ex251 | 109.89 | 123.50 | +13.61 |
| ex252 | 90.92 | 96.00 | +5.08 |
| ex253 | 89.00 | 90.50 | +1.50 |
| ex254 | 40.97 | 42.77 | +1.80 |
| ex275 | 91.00 | 91.00 | 0.00 |
| ex276 | 74.22 | 75.00 | +0.78 |
| ex277 | 68.58 | 69.58 | +1.00 |
| ex278 | 73.41 | 73.78 | +0.37 |
| ex279 | 78.05 | 78.26 | +0.21 |

家族平均：fp8 60.95 → **64.71**（+3.76）、dot/矩陣/FMA 74.37 → **79.59**（+5.23）、isqrt 77.05 → **77.52**（+0.47）。

GPU 點現在佔這 20 題 388 個前緣階的 129 階（ex243 12 階、ex241 10 階、ex254 10 階最多；ex275 一階都沒拿到）。

## 讀這份記錄要注意的

- **各家族 NOTES 裡的前緣表是這輪之前的快照**：`NOTES-fam-fp8bin.md`、`NOTES-fam-dotfma.md`、`NOTES-fam-isqrt.md` 的「fronts」段由 `front_report.py` 在那時產生，數字已被本輪超過。要看現在的前緣用 `FRONTS.md` / `FRONTS.tsv`（重跑 `scripts/front_report.py`）。
- isqrt 幾乎沒有增益：它的淺段本來就被 cofactor 壓到接近下限，GPU 只能在中深段小幅收面積；ex275 完全沒動。
- 增益集中在「淺段已經是人做的、但中深段還沒 GPU 收面積」的題（ex251 +13.6 是矩陣族），所以**任何家族在收工前都該把前緣最淺幾階丟進 `plus` 與 `vbs6` 各掃一次**，成本是幾百 GPU 秒。
