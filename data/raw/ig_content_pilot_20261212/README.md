# IG 貼文內容類型試編碼（2026-12-12）

- 檔案：`pilot_codes_20261212.csv`（148 列，鍵 `post_id`）
- 性質：raw source（AI 人工判讀）。由 Claude Code（Claude Opus 5.5）逐篇讀完全文後判讀，**單人編碼，尚未經學生抽查**。
- 編碼規則：[report/ig_post_content_codebook_20261212.md](../../../report/ig_post_content_codebook_20261212.md)。本檔依第一版類別判讀（含批評、其他子類）；第二版類別由 data/code/ig_abc_indicators_20261212.ipynb 轉換，本檔不改。
- 抽樣清單與完整內文：[data/processed/ig_content_pilot_sample_20261212.csv](../../processed/ig_content_pilot_sample_20261212.csv)，由 [data/code/ig_posts_abc_prep_20261212.ipynb](../../code/ig_posts_abc_prep_20261212.ipynb) 以固定亂數種子 20261212 抽出。判讀依據的全文存在該檔的 `caption_full` 欄，原文來自 `data/raw/2026-*-IG發文-20260828-20261128.md`。

## 欄位

| 欄位 | 說明 |
|---|---|
| `post_id` | candidate_key＋`#`＋IG shortcode |
| `code_T`／`code_P`／`code_A`／`code_L` | 實體行程／議題政見／批評對手／個人生活，1＝符合 |
| `code_O` | 其他；只有前四類都是 0 時才為 1 |
| `other_subtype` | 「其他」的子類：拉票、服務公告、宣傳品、媒體節目、選情評論、選後感謝、無內文 |
| `attack_target` | 批評的對象 |
| `coder_note` | 邊界判斷的說明 |

## 實際讀過的內容與限制

- 148 篇的完整內文都讀過。其中 5 篇內文是空白的，只有圖片或影片，記為「其他／無內文」。
- 圖片和影片都沒看，內文沒提到的內容不判斷。
- 這份資料只是用來測試規則的試編碼樣本，不是全部 21,082 篇。
