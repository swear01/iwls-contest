# ex285 早期路由實驗

[五題完整研究](../experiments/2026-butterfly/README.md)已查清交換規則。第十四輪 ex285 在 10 層達到 200 AND，凍結基準為 193。以下保留早期單一寫法的量測。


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

## 當時的取捨

ex285 的凍結目標是 10、11、12、13 層，面積依序為 193、168、160、154。當時已有 189@12，所以 300@13 受支配。182@19 超過固定目標，當時未登記。重建共同前緣時，較深且更小的電路仍可能改變分數。

標準二輸入 XOR 在 AIG 使用三個 AND，深度為兩層。此實作的控制、正規化和路由依序相依，量測結果無法推導其他控制編碼的深度下界。

## 重跑

```sh
python3 gen/butterfly.py --bench ex285 --dry                       # 只驗證
python3 gen/butterfly.py --bench ex285 --out seeds/bfly            # 寫 AIG + print_stats
```
