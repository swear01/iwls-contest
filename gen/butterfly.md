# butterfly — 自控蝴蝶洗牌的結構化種子（ex285–ex289），以及為什麼它沒進前緣

`gen/butterfly.py` 直接用 `ref/ex285.py` 的語意鋪電路：`control = (x ^ (x>>8)) & 15`、每對
adjacent bits 正規化（`0b01 -> 0b10`）、nibble 內交換 lanes、再把每個 2-bit lane block 用
`control & 3` 路由到四個輸出位置（每個輸出位是一個 4:1 mux）。全 4,096 輸入對 `ref/ex285.py`
逐位元驗證通過（`--dry` 也會驗）。

## 量測（ABC `print_stats`）

| 版本 | AND | lev |
|---|---:|---:|
| 產生器原樣 | 260 | 29 |
| `&if -g -K 6` | 303 | 17 |
| `&if -g -K 10` | 751 | 13 |
| `&deepsyn -T 4` | **182** | 19 |
| `&deepsyn -T 4` + `&if -g -K 6` | 300 | 13 |
| VBS（參考） | 193 | **10** |

## 結論：不值得登記

- ex285 的 VBS 深度只有 10/11/12/13（193/168/160/154），**14 以上不計分**。我們現有前緣是
  189@12，新的 182@19 只改善深度 ≥19，落在計分範圍外；300@13 又比現有的 189@12 差。
- 深度追不上的原因是 AIG 裡 XOR 本身就是 3 層，`control` 先吃掉 3 層，後面正常化(2) +
  switch(3) + 路由(3) 無法壓到 10 層。要真的打進 10/11 需要不同的控制編碼（例如把
  `x ^ (x>>8)` 融進 lane 正規化），那是另一個研究題目，收益上限只有 ex285 的兩階（約 +17 分，
  全庫 +0.17）。
- 產生器留著（`gen/butterfly.py`），等哪天要重做控制編碼時可以直接量。

## 重跑

```sh
python3 gen/butterfly.py --bench ex285 --dry                       # 只驗證
python3 gen/butterfly.py --bench ex285 --out seeds/bfly            # 寫 AIG + print_stats
```
