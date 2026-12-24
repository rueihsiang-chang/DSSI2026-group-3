# S8／S9 主視覺 2026-12-12 重新搜尋與更新紀錄

- `research_mayors_22_20261212.csv`：12/08 列為「未取得」的 22 位縣市長候選人，2026-12-12 由 Claude 子代理以 Chrome 查 Google 圖片並讀來源頁重新搜尋的原始結果（每人最多約 4 組關鍵字）。此輪搜尋時「社群圖卡不算」尚未決定，故檔內仍有依圖卡編碼的列；套用規則後的結果見更新表。由 `data/temp/visual_s8_s9_mayor_research_20261212/codes.csv` 逐位元組複製。SHA-256：`7dee784afa0b9c73287ed27aca5a03e276dc57593259ae1d0ef73c41d7c31a2d`
- `research_followup_16_20261212.csv`：依「社群圖卡不算」改為未取得的 12 人補查實體看板（task A），以及 4 人重看 S9 主色（task B）。由 `data/temp/visual_s8_s9_card_rule_followup_20261212/codes.csv` 逐位元組複製。此輪搜尋時「競總舞台背板、手舉旗牌不算」尚未決定，檔內相關列於更新表改判。SHA-256：`6aa968c2ffb58493cf6f19ec6da5c9eb03536bb7471e6117689ca4685bf2502f`
- `s8_s9_updates_20261212.csv`：12/12 逐人更新表（62 人），整合上述兩份搜尋結果與 `data/raw/student_decisions_20261212/` 的兩份學生決定紀錄；每列給出新值與 `decision_ref`。由 Claude 依學生 12/12 決定的規則逐筆整理。SHA-256：`c7033cb99fb462d46db4eb83fe93dd45e0f40159e95f8052d91d8b5bec8bc4f3`
- 規則：[report/s8_s9_codebook_20261208.md](../../../report/s8_s9_codebook_20261208.md) 的「2026-12-12 補充規則」。
- 限制：單人編碼、未做一致性檢查；只依圖片與報導文字判斷，不靠長相辨識人物；圖片未保存，只記來源網址或頁面標題。
- 整理後資料：`data/processed/visual_s8_s9_20261212.csv`，由 `data/code/visual_s8_s9_20261212.ipynb` 產生。
