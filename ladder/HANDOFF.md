# IWLS 續跑摘要

[100 題合成方法與重跑](METHODS.md) · [GitHub Wiki](https://github.com/swear01/iwls-contest/wiki)

**目前起點**　[第十五輪專項](../experiments/2026-seed15/README.md)在 19 題縮小 153 個固定目標。以 [final.tsv](../experiments/2026-seed15/final.tsv) 的 2,134 個點繼續，固定 94.792004，完整前緣模擬 95.090881。實驗目錄 `~/aig-round6/iwls-ladder/run/seed15/local`。第十四輪原始登記表未改。重跑 `seed_batch.py` 要加 `--before experiments/2026-seed15/final.tsv`。ex286、288 的 11 層已降至 265、326。ex288 再省一個 AND 即可升到 81 分。保留局部重寫原版與 `--skew`，逐點取優。

## 先前紀錄

[ex285–289 專項](../experiments/2026-butterfly/README.md)已核對全部輸入、25 個目標及各隊分數。六種結構共 30 份和輸入對稱搜尋沒有新前緣。優先看 ex286、ex288 第 11 層的控制路徑和尾端配對。

[第十四輪](seed14/README.md)已完成。13 隊賽後模擬 **95.018585**，固定封頂 **94.721356**，2,186 個固定目標全覆蓋。已達到模擬 95 分目標，尚未提交參賽。單獨移除本輪超過最深凍結目標的 158 個新點，模擬為 94.979338。基準為本輪 `ladder/FRONTS.tsv`，對 NUP 領先 82 題。保留完整前緣，包括超過最深固定目標的較小電路。兩種評分方式請分開追蹤。

## 第十四輪結束時的候選方向

- [淺層表](seed14/shallow.tsv)從最淺凍結目標到加兩層，共 296 點，平均由 89.54 升至 91.2432。ex258 在 16 層仍需 2,174 個 AND，基準 535。前兩輪的乘積門檻及分組映射仍卡在中間輸出位，優先試部分積的跨欄進位。ex256 L12 仍為 239 對 140。
- ex232 共享四輸入函數表並提早產生進位有效。ex247 以指數組合決定次正規數修正也有效。ex245 仍需改善接近抵消時的淺層解碼。不要重跑已失敗的單獨加法器或整批 bfloat16 四輸入表。
- [通用搜尋](../gen/seed14/README.md)先用局部切割與深度餘裕產生種子，跨電路交換後再重寫。[各階段實測](seed14/progress.tsv)可核對變化。優先處理低分題 ex250, ex277, ex276, ex218, ex210，並守住領先題。

## 派工與驗收

只派有新假設或實測收益的方向。久置長對話改開新 thread，只傳題目、現有面積與深度、失敗方向、檔案和驗收指令。Pi 指定 `opencode-go/deepseek-flash` 做明確任務，架構與審核交給主線和強推理模型。下輪工作區用 `~/aig-round6/iwls-ladder/run/seed16/<組名>/`。

```sh
python3 scripts/seed_batch.py "$D/alternatives.tsv" --out "$D/checked"
```

候選 TSV 用 Tab 分隔 `bench knob file`。批次執行，留存完整紀錄，只回報改善和例外。定稿時複驗所有電路，重算兩種分數，更新摘要與 Issue #2 各一次。原盲測結果在 [blindid](../blindid/README.md)。
