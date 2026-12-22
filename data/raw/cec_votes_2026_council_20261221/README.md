# 2026（115年）議員選舉候選人得票原始資料（中選會選舉資料庫）

- 來源：[中選會選舉資料庫](https://db.cec.gov.tw/)網站載入的公開靜態 JSON；各檔完整網址、下載時間（Asia/Taipei）、HTTP 狀態、位元組數與 SHA-256 見 [download_manifest.csv](download_manifest.csv)。
- 下載：2026-12-21 23:48，由 Claude Code 依學生（楊喬茵）要求以 Python `urllib` 下載，未修改內容；每檔下載後確認可解析為 JSON。
- 範圍（學生 2026-12-21 決定抓全國）：115年直轄市議員選舉與縣市議員選舉，各分區域、平地原住民、山地原住民三種選區，共 6 個子資料集；縣市層級（`C`）檔案。

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `list_ELC_T1.json`、`list_ELC_T2.json` | 中選會選舉清單（直轄市議員、縣市議員），用來查 115 年各子資料集的 `theme_id` |
| `tickets_<子資料集>.json` | 每位候選人一列：縣市（`area_name`）、原始選區碼 `ori_area_code`、號次、姓名、性別（1 男、2 女）、出生年、學歷、政黨、得票數 `ticket_num`、得票率 `ticket_percent`、當選標記 `is_victor`、現任 `is_current`、候選人 ID `cand_id` |
| `profiles_<子資料集>.json` | 縣市層級彙總：候選人數、當選人數、男女候選與當選人數、有效票、選舉人數等 |
| `download_manifest.csv` | 下載紀錄 |

子資料集：`municipal_regional`、`municipal_plains_indigenous`、`municipal_mountain_indigenous`、`county_regional`、`county_plains_indigenous`、`county_mountain_indigenous`。

## 已檢查（2026-12-21）

- 6 個 tickets 檔合計 1,493 位候選人、919 位當選（`*` 或 `!`），與組員[全國議員分區比較](../../../report/council_six_city_k5_descriptives_20261214.md)所用正式名冊的總數（1,493 人、919 人當選）相同（該名冊檔不在本 repo，只比對報告中的總數）；各縣市候選、當選與男女人數和 profiles 彙總一致（見處理筆記本）。
- `is_victor`：`*` 當選、空白未當選；`!` 全國僅 1 筆（雲林縣第 1 選舉區廖郁賢，得票排名第 11、應選 10 席），依規則推算為婦女保障名額當選，`!` 的官方定義未在網站說明中查到。
- 臺東縣第 1 選舉區有 2 人同票（3,041 票），兩人都在當選席次內。

## 限制

- 這是網站資料檔，不是中選會正式公告 PDF；中選會 12-18 曾公告更正部分得票數，本檔下載於更正後，但未逐筆與更正公告比對。
- 學歷為中選會登記欄位，與本專案 G3 分級不同。
- 原始資料說明筆記本（raw-data 範本）尚未建立；處理與檢查見 [data/code/council_votes_2026_20261221.ipynb](../../code/council_votes_2026_20261221.ipynb)。
