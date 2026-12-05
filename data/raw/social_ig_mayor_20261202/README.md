# 首長候選人 IG 抓取紀錄（2026-12-01 至 12-02）

由 Claude 在楊喬茵的 Chrome 中逐頁讀取 IG 公開頁面所得（Claude in Chrome，未用 API）。原始工作紀錄與操作細節見 `data/temp/account_verification_20261201/README.md`。本資料夾檔案保持原樣，整理由 `data/code/mayor_ig_social_20261202.ipynb` 完成。

- 窗口：2026-07-01 至 2026-11-28（台北時間）。
- 讀取時間：2026-12-02；讚數、留言數、觀看數為當下累計值。

| 檔案 | 內容 |
|---|---|
| `mayor_ig_list.json` | 55 個首長 IG 帳號與本人判定（規則：窗口內貼文提到自己的參選＝本人） |
| `mayor_ig_s1_s2_20261202.csv` | 每帳號的窗口貼文數（主頁格子＋只在 Reels 分頁的影片）、每月分布、Reels 觀看數、抽樣代碼（`r:` 前綴＝Reels）與抽樣觀看數 |
| `mayor_ig_sample_posts_20261202.csv` | 446 篇抽樣貼文：讚數、留言數、日期（og:description；欄名寫 date_utc，實為美國太平洋時間的日期）、內文前約 200 字 |
| `mayor_ig_s3s4_manual_codes_20261202.csv` | 446 篇的 S3／S4 編碼（Claude 單人編碼，規則見 `report/s3_s4_codebook_draft_20261202.md`） |
| `ig_s2_scan.txt`、`ig_reels_views.txt`、`ig_s2_summary.txt` | 主頁與 Reels 分頁的掃描紀錄 |
| `sample_queue.txt`、`ig_sample_posts.txt` | 抽樣清單與逐篇讀取的原始輸出 |

限制：IG 分享數不公開；抽樣只涵蓋主頁格子，不含只在 Reels 分頁的影片；2 篇隱藏讚數；8 篇無內文。
