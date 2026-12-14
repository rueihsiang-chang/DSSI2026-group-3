# 海報素材

許以琳 2026-12-14 建立，用來存放海報要用的圖與文字素材。

## 圖（依海報順序）

| 順序 | 檔案 | 內容 | 來源 |
|---|---|---|---|
| 1 | [fig1_cluster_background.png](fig1_cluster_background.png) | 縣市長三群的雷達圖（2026-12-14 由長條圖改為雷達圖，版面比照圖 5）：首次參選、研究所、女性、直轄市長、60歲以上、49歲以下、政治家族的群內比例，灰色虛線為全體（N = 80）。和圖 5 相比，「當選」換成「直轄市長」（縣市長沒有當選資料），「39歲以下」換成「49歲以下」（縣市長 39 歲以下只有 2 人） | [head_party3_cluster_policy_20261214.ipynb](../../finding/head_party3_cluster_policy_20261214.ipynb) 表 5 |
| 2 | [fig2_topic_composition.png](fig2_topic_composition.png) | 三群的九大議題組成，突顯社福與治理（N = 77，有政見列點者） | 同上，表 9 |
| 3 | [fig3_major_vs_nonmajor_gap.png](fig3_major_vs_nonmajor_gap.png) | 藍綠與非藍綠（曾參選＋首次參選合併）的議題占比差距 | 同上，表 9 的候選人層級資料 |
| 4 | [fig4_ig_weekly_posts_k5.png](fig4_ig_weekly_posts_k5.png) | 議員 k=5 五群每人每週 IG 貼文數（當選且有 IG 帳號者 291 人，2026-08-28～11-26 共 13 週）；線尾括號為該群全體候選人中有 IG 帳號、有發文的比例 | **草稿**：2026-12-14 由 AI 暫存腳本產生（300 dpi），尚未寫入 `finding/` notebook；同日改用最新貼文檔重畫。資料：`data/processed/DSSI2026-six-metros-FB-IG-merged-deduplicated.csv`（IG 逐篇，2026-12-13 合併去重版，SHA-256 `26a295e7…b8875` 與 PROJECT.md 一致）、`data/processed/master_social_content_codex_20261214/candidate_platform_roster.csv`、`council_six_city_k5_labels_20261212.csv`；當選以 `ig_abc_candidates_20261212.csv` 判斷 |
| 5 | [fig5_council_k5_radar.png](fig5_council_k5_radar.png) | 議員 k=5 五群的雷達圖：女性、研究所、首次參選、政治家族、39歲以下、60歲以上、當選的群內比例，灰色虛線為全體（N = 594） | 草稿：2026-12-14 由 AI 暫存腳本產生（300 dpi），尚未寫入 `finding/` notebook。資料：`six_city_council_g1_g6_20261210.csv`、`council_six_city_k5_labels_20261212.csv`；當選以 `ig_abc_candidates_20261212.csv` 的當選議員名冊判斷 |
| 6 | [fig6_council_k5_rules.png](fig6_council_k5_rules.png) | 用四個問題（60 歲以上？首次參選？女性或政治家族？43 歲以下？）猜群別，可猜中 82%；每一步附實際落入各群的人數 | 草稿：2026-12-14 由 AI 暫存腳本產生（300 dpi），尚未寫入 `finding/` notebook。事後整理的簡化規則，不是 PAM 本身；資料同圖 5 |
| 7 | [fig7_social_content_types_k5.png](fig7_social_content_types_k5.png) | 五群社群貼文（FB＋IG＋Threads 合計）的內容組成：政策議題、行動／活動、個人生活、其他 | 草稿：2026-12-14 由 AI 暫存腳本產生（300 dpi），尚未寫入 `finding/` notebook。資料：`data/processed/master_social_content_codex_20261214/candidate_platform_roster.csv`；內容為 Codex 逐篇 AI 判讀，類別定義待組內確認 |
| 8 | [fig8_policy_wording_k5.png](fig8_policy_wording_k5.png) | 公報政見中五群有顯著差異的 6 種用語（Holm p < 0.05），右側各附一句公報原文例句 | 草稿：2026-12-14 由 AI 暫存腳本產生（300 dpi），尚未寫入 `finding/` notebook。資料：`candidate_policy_B_shares_20261212.csv`、`bulletin_policy_B_final_2026/02_全臺縣市首長與議員_政見.csv`；用語以關鍵字規則比對 |

- 圖 1–3 都由上述 notebook 的「海報用圖」cell 產生（300 dpi）。重新執行 notebook 會覆寫這三張圖；要改圖請改 notebook，不要直接編輯 PNG。
- 群別：主要政黨（國民黨＋民進黨，38 人）、非藍綠曾參選（25 人）、非藍綠首次參選（17 人）。三群一律用同一組顏色：藍＝主要政黨、橘＝非藍綠曾參選、綠＝首次參選。
- 圖 3 的「非藍綠」是兩群合併後的描述值，沒有另外做檢定。校正後顯著的差異（治理、生育與育兒、托育、捷運、議題集中度）見 notebook 結果說明。
- 圖 4 的「有帳號」＝名冊中 IG 帳號已核對或有歸名貼文；分母為該群全體候選人（83／120／124／127／140）。另有 6 位當選議員在名冊有 IG 貼文、但逐篇檔沒有日期，未納入折線。正式版要改由 notebook 產生並綁定 SHA-256。
- 圖 4–8 用議員 k=5 群別，顏色固定：藍＝年輕曾參選、橘＝首次參選、粉＝女性政治家族、綠＝50多歲曾參選、黃＝60歲以上（和圖 1–3 縣市長三群的配色不同）。圖 7 的內容類型另用紫／綠／紅／灰，與群別顏色分開。

## 縣市長三群版的圖 4、圖 7（2026-12-14 許以琳要求）

比照上方議員版圖 4、圖 7 的格式，改用縣市長三群（顏色同圖 1–3：藍＝主要政黨、橘＝非藍綠曾參選、綠＝首次參選）。全部由 [head_party3_social_poster_20261214.ipynb](../../finding/head_party3_social_poster_20261214.ipynb) 產生（300 dpi，輸入以 SHA-256 綁定）；每週資料來自 [head_weekly_posts_20261214.ipynb](../../data/code/head_weekly_posts_20261214.ipynb)。

| 檔案 | 內容 | 注意 |
|---|---|---|
| [fig4_head_weekly_posts_ig.png](fig4_head_weekly_posts_ig.png) | 三群每人每週 IG 貼文數（13 週） | 折線 36／9／4 人；首次參選只有 4 人；7 人在名冊有 IG 貼文但逐篇檔沒有，未納入 |
| [fig4_head_weekly_posts_fb.png](fig4_head_weekly_posts_fb.png) | 三群每人每週 FB 貼文數 | **不建議上海報**：逐篇檔只有名冊 FB 貼文的約 8%（557／6,786 篇），大幅低估，走勢可能來自蒐集方式 |
| [fig4_head_weekly_posts_all.png](fig4_head_weekly_posts_all.png) | 三平台合併（FB＋IG＋Threads）每人每週貼文數 | 因 FB 逐篇不全，主要反映 IG，並低估總量 |
| [fig7_head_social_content_types.png](fig7_head_social_content_types.png) | 三群內容類型組成（所有平台合併，貼文合計） | Threads 無全文，實際為 FB＋IG；Codex 判讀，類別定義待組內確認 |
