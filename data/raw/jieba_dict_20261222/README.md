# jieba 斷詞詞典（用詞分析用）

- `dict.txt.big`：jieba 官方繁體支援大詞典，2026-12-22 由 Claude Code 自 <https://raw.githubusercontent.com/fxsjy/jieba/master/extra_dict/dict.txt.big> 下載，未修改；584,429 行，8,583,143 bytes。SHA-256：`b16011275c42955ccd81fc1adecc93a59dbb7926af69d93fc95d4943d40f6aad`。授權依 jieba 專案（MIT）。
- `user_dict_tw_local_politics.txt`：Claude Code 2026-12-22 自訂的 42 個臺灣地方政治常用複合詞（格式：詞 詞頻 詞性），用來避免 jieba 把「長照」「毛小孩」「交流道」「地下化」等詞切開。詞表涵蓋照顧、育兒、住宅、交通、建設、防災、選舉活動等各類，不偏向特定主題；只影響斷詞，不是分析用的詞類。SHA-256：`b372f9f03aec2d9427fce6ce810f4cc9970c06f15137d9330ce7114e34238082`。
- 使用套件：jieba 0.42.1（安裝於專案環境 `~/.venvs/econ5166`，2026-12-22 學生同意安裝）。
- 使用處：[data/code/council_text_terms_2026_20261222.ipynb](../../code/council_text_terms_2026_20261222.ipynb)。
