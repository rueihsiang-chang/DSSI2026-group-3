"""女性候選人故事線海報 A0 v3（草稿）。

一份版面定義，同時輸出：
  DSSI2026-group-3-A0-v3-female.tex   沿用 A0-v2 的巨集與配色，在 Mac 上用 XeLaTeX 編譯兩次
  DSSI2026-group-3-A0-v3-female-preview.png  Windows 預覽用（字型、斷行為近似，以 PDF 為準）
從 deliverable/poster 執行：python build_female_story_poster.py
座標單位 mm，原點在左上，y 向下（與 A0-v2 相同）。
標「【待補】」的文字是尚未確定的內容。
"""
from pathlib import Path
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle
from PIL import Image

HERE = Path(__file__).resolve().parent
TEX_OUT = HERE / "DSSI2026-group-3-A0-v3-female.tex"
PNG_OUT = HERE / "DSSI2026-group-3-A0-v3-female-preview.png"

# ---------------------------------------------------------------- 版面內容
LX, RX = 16, 425          # 左右欄外框 x
LT, RT = 26, 435          # 欄內文字 x
TW = 379                  # 欄內文字寬

E = []                    # 元素清單


def panel(x, y, h, t): E.append(("panel", x, y, h, t))
def sub(x, y, t): E.append(("sub", x, y, t))
def para(x, y, t, w=TW, size=23, lead=29): E.append(("para", x, y, w, size, lead, t))
def cap(x, y, b, t, w=TW): E.append(("cap", x, y, w, b, t))
def plot(x, y, w, h, name): E.append(("plot", x, y, w, h, name))   # x,y 為左上角
def mid(x, y, t, size=23, bold=False, color="ink"): E.append(("mid", x, y, t, size, bold, color))
def div(x, y): E.append(("div", x, y))
def todo(x, y, w, h, t): E.append(("todo", x, y, w, h, t))
def stat(x, y, w, big, small, color): E.append(("stat", x, y, w, big, small, color))
def verdict(x, y, color, label, hyp, result): E.append(("verdict", x, y, color, label, hyp, result))
def table(x, y, colx, head, rows, rh=11): E.append(("table", x, y, colx, head, rows, rh))
def raw(t): E.append(("raw", t))   # 直接寫入的 TikZ（雷達圖等；PNG 預覽不畫）


# ---- 左欄 ① 研究背景、問題與方法 -----------------------------------------
panel(LX, 155, 262, "① 研究背景與問題")
sub(LT, 190, "研究背景與動機")
para(LT, 199, r"2026 年 11 月舉行九合一地方選舉，六都議員候選人的背景與競選方式差異大。本研究原欲比較不同類型候選人的競選策略：依背景特徵將候選人分為五群，比較各群的公報政見與社群經營；對照選舉結果時發現，\accentdata{groupPink}{女性政治家族群}的當選率最高（83\%），此一現象值得深入探究。", size=21, lead=26)
sub(LT, 244, "研究問題與假設")
para(LT, 253, r"女性候選人為何較容易當選？控制家族、現任與保障名額後，優勢是否仍在？若仍在，優勢最大的年輕女性有什麼不同？我們檢驗四個解釋：", size=21, lead=26)
H = r"{\hei\bfseries\color{navy}"   # 假設代號用黑體粗體深藍
for i, (h, t) in enumerate([
        ("H1 條件篩選", "能參選的女性挑戰者本身條件較好"),
        ("H2 區隔效果", "同區女性少時，女性身分較為突出"),
        ("H3 個人品牌", "女性較會經營社群、獲得較多回應"),
        ("H4 年輕女性形象", "選民受年輕女性的外貌與整體印象吸引")]):
    para(LT, 282 + i * 10, H + h + r"}　" + t, w=379, size=20, lead=24)
sub(LT, 330, "資料與方法")
para(LT, 339, r"以年齡、性別、學歷、政黨、參選經驗與政治家族分群。因變數兼具連續、類別與二元型態，以 \textbf{Gower 距離}衡量背景差異：逐一比較兩位候選人在各變數上的差距（連續變數以全距標準化，類別變數以是否相同計分），再依權重加總為 0 至 1 的相異度。分群採 \textbf{PAM}（Partitioning Around Medoids），以實際存在的候選人作為各群中心，反覆調整使群內相異度總和最小，較不受極端值影響。得票取自中選會 2018–2026 年議員選舉，以選區固定效果進行同選區比較，並控制現任、政黨與年齡。社群資料以程式擷取候選人公開 IG 帳號 8/28–11/26 的貼文、按讚與留言；政見取自選舉公報 PDF（圖片以 OCR 辨識）並分類主題；長相以 AI 模型 Claude Opus 5.5 與 Google MediaPipe 分析（見 H4）。", size=20, lead=25)

# ---- 左欄 ② 前情提要：五群 ---------------------------------------------
panel(LX, 425, 218, "② 前情提要：六都議員五群")
sub(LT, 463, "五群的背景輪廓與當選率")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (405,463) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 議員候選人};")
raw(r"\weighttable{473}{58/變數/分群權重,112/年齡/2,162/性別/1,218/首次參選/1,272/政黨/0.5,322/學歷/0.5,374/政治家族/0.5}")
raw(r"""\draw[k5Family,line width=.8mm,fill=k5Family!7,rounded corners=3mm] (179,500) rectangle (253,612);
\midtext{64}{508}{\hei\fs{18}{21}\bfseries\color{k5Young!75!black} 年輕、曾參選（83 人）}
\midtext{64}{516}{\hei\fs{15}{18} 平均 37 歲}
\begin{scope}[shift={(64,555)}]
\radargrid
\radarpath{k5Young,fill=k5Young!27,line width=.95mm}{0}{55.4}{27.7}{0}{79.5}{10.8}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{64}{598}{\hei\fs{20}{23}\bfseries\color{k5Young!75!black} 當選率 73\%}
\midtext{140}{508}{\hei\fs{18}{21}\bfseries\color{k5First!75!black} 首次參選（120 人）}
\midtext{140}{516}{\hei\fs{15}{18} 平均 41 歲}
\begin{scope}[shift={(140,555)}]
\radargrid
\radarpath{k5First,fill=k5First!27,line width=.95mm}{100}{60}{26.7}{0}{45}{19.2}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{140}{598}{\hei\fs{20}{23}\bfseries\color{k5First!75!black} 當選率 39\%}
\midtext{216}{508}{\hei\fs{18}{21}\bfseries\color{k5Family!75!black} 女性政治家族（124 人）}
\midtext{216}{516}{\hei\fs{15}{18} 平均 45 歲}
\begin{scope}[shift={(216,555)}]
\radargrid
\radarpath{k5Family,fill=k5Family!27,line width=.95mm}{12.1}{73.4}{79}{4}{15.3}{83.1}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{216}{598}{\hei\fs{25}{28}\bfseries\color{k5Family!75!black} 當選率 83\%}
\node[anchor=center,fill=k5Family!85!black,text=white,inner xsep=2mm,inner ysep=1mm] at (216,607) {\hei\fs{15}{17}\bfseries 五群最高};
\midtext{292}{508}{\hei\fs{18}{21}\bfseries\color{k5Fifties!75!black} 50 多歲、曾參選（127 人）}
\midtext{292}{516}{\hei\fs{15}{18} 平均 53 歲}
\begin{scope}[shift={(292,555)}]
\radargrid
\radarpath{k5Fifties,fill=k5Fifties!27,line width=.95mm}{0}{70.9}{22}{0.8}{0}{11.8}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{292}{598}{\hei\fs{20}{23}\bfseries\color{k5Fifties!75!black} 當選率 67\%}
\midtext{368}{508}{\hei\fs{18}{21}\bfseries\color{k5Senior!75!black} 60 歲以上（140 人）}
\midtext{368}{516}{\hei\fs{15}{18} 平均 66 歲}
\begin{scope}[shift={(368,555)}]
\radargrid
\radarpath{k5Senior,fill=k5Senior!27,line width=.95mm}{10}{45}{34.3}{100}{0}{10.7}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{368}{598}{\hei\fs{20}{23}\bfseries\color{k5Senior!75!black} 當選率 59\%}""")
cap(LT, 616, r"圖 1　五群背景輪廓", r"色塊為群內比例、虛線為六都全體（每圈 25 個百分點）。女性政治家族群當選率 \accentdata{groupPink}{83\%} 最高，但現任比例也最高（73\%），需先控制現任與家族。")

# ---- 左欄 ③ 控制現任、政黨、年齡與保障名額 -----------------------------
panel(LX, 651, 163, "③ 控制現任、政黨、年齡與保障名額後呢？")
sub(LT, 688, "條件都控制之後，女性的當選機率仍多約 6 個百分點")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (405,688) {\hei\fs{17}{20}\bfseries 樣本：全國 2026 議員候選人};")
plot(LT, 698, TW, 66, "v3_fig2c_ladder3")
cap(LT, 767, r"圖 2　逐步加入控制變數", r"當選率＝當選人數 ÷ 候選人數，男女分開計算（女性 68.7\%，男性 57.5\%）；第一列為兩者之差，其餘各列為條件相同的男女候選人之間的當選機率差距。六都另控制政治家族、首次參選與學歷後，女性仍多 \accentdata{groupPink}{6.9} 個百分點（\(p=.045\)）。")

# ---- 左欄 ④ 年輕女性的優勢 ----------------------------------------------
panel(LX, 822, 158, "④ 女性當中，越年輕優勢越大")
plot(LT, 855, TW, 80, "v3_fig3c_age_curve")
raw(r"\node[anchor=north west,inner sep=0pt,text=ruleblue] at (26,936) {\hei\fs{17}{20}\bfseries 樣本：全國 2022、2026 議員候選人};")
cap(LT, 943, r"圖 3　女性當選優勢隨年齡的變化", r"縱軸為同年齡的女性與男性候選人之間的當選機率差距，在相同選區與屆別、現任、政黨下比較。多數年齡的女性都有優勢，但\textbf{越年輕越大}（每老 10 歲少 3.1 個百分點，\(p=.027\)）。因此接著看優勢最大的年輕女性有什麼不同（⑤）。")

# ---- 左欄 ⑤ 年輕女性的政見 ---------------------------------------------
panel(LX, 988, 185, "⑤ 年輕女性有什麼不同？")
# ⑤ 議題提到率表：數值依 finding/council_policy_gender_age_20261224.ipynb 的定義計算
# （提到＝至少一條政見屬於該子題或含關鍵字；六都議員候選人 592 人）
ROWS5 = [("女性較常提", None), ("性平（女性、婦女、性別等）", (16.4, 22.5, 9.4, 5.2)), ("生育育兒", (81.8, 82.5, 67.9, 63.7)),
         ("凍卵", (9.1, 10.0, 1.9, 1.4)), ("男性較常提", None), ("里長、志工、義警消", (1.8, 4.2, 5.7, 11.5)),
         ("觀光", (25.5, 35.8, 32.1, 38.7)), ("水利防洪", (27.3, 45.8, 52.8, 45.1))]
CX = [178, 243, 308, 373]        # 四欄中心
T5 = [r"\fill[pale] (26,1021) rectangle (405,1031);",
      r"\node[anchor=west,inner sep=0pt,text=navy] at (29,1026) {\hei\fs{18}{21}\bfseries 各年齡女性與男性全體：政見中提到下列議題的比例};",
      r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (402,1026) {\hei\fs{16}{19}\bfseries 樣本：六都 2026 議員候選人};",
      r"\fill[k5Family!18,rounded corners=1.5mm] (146,1033.5) rectangle (275,1041.5);",
      r"\node[text=k5Family!60!black] at (210.5,1037.5) {\hei\fs{16}{19}\bfseries 未滿 60 歲女性：彼此相近};",
      r"\fill[groupBlue!14,rounded corners=1.5mm] (276,1033.5) rectangle (405,1041.5);",
      r"\node[text=groupBlue!80!black] at (340.5,1037.5) {\hei\fs{16}{19}\bfseries 60 歲以上女性 ≈ 男性全體};"]
for cx, lab, col in zip(CX, ["女性 未滿 40 歲", "女性 40–59 歲", "女性 60 歲以上", "男性全體"],
                        ["k5Family!70!black", "k5Family!70!black", "groupBlue!80!black", "groupBlue!80!black"]):
    T5.append(rf"\node[text={col}] at ({cx},1047) {{\hei\fs{{16}}{{19}}\bfseries {lab}}};")
y = 1057
for lab, vals in ROWS5:
    if vals is None:
        c = "k5Family!70!black" if lab.startswith("女") else "groupBlue!80!black"
        T5.append(rf"\node[anchor=west,inner sep=0pt,text={c}] at (27,{y}) {{\hei\fs{{16}}{{19}}\bfseries {lab}}};")
        T5.append(rf"\draw[hair,line width=.3mm] (26,{y+4.3})--(405,{y+4.3});")
    else:
        T5.append(rf"\node[anchor=west,inner sep=0pt,text=ink] at (29,{y}) {{\hei\fs{{16}}{{19}}{lab}}};")
        mx = max(vals)
        for k, (cx, v) in enumerate(zip(CX, vals)):
            base = "k5Family" if k < 2 else "groupBlue"
            T5.append(rf"\fill[{base}!{int(8 + 42 * v / mx)}] ({cx-31.5},{y-4.2}) rectangle ++(63,8.4);")
            bold = r"\bfseries " if v == mx else ""   # 該列最高值加粗（寫在 f-string 外，Python 3.9 可執行）
            T5.append(rf"\node[text=ink] at ({cx},{y}) {{\hei\fs{{17}}{{20}}{bold}{v:.1f}\%}};")
    y += 9.4
T5.append(rf"\node[anchor=west,inner sep=0pt,text=ruleblue] at (29,{y}) {{\hei\fs{{15}}{{18}}人數}};")
for cx, n in zip(CX, [55, 120, 53, 364]):
    T5.append(rf"\node[text=ruleblue] at ({cx},{y}) {{\hei\fs{{15}}{{18}}{n}}};")
T5.append(r"\draw[ruleblue,line width=.4mm] (26,1052.3)--(405,1052.3);")
T5.append(rf"\draw[ruleblue,line width=.4mm] (26,{y+4.5})--(405,{y+4.5});")
T5.append(rf"\draw[white,line width=1.2mm] (275.5,1043)--(275.5,{y-4.5});")
raw("\n".join(T5))
cap(LT, 1141, r"圖 4　政見議題依年齡與性別", r"「提到」＝至少一條政見屬於該議題（性平、凍卵、里長志工依政見內文關鍵字判定）。未滿 40 歲與 40–59 歲女性的提到率相近，與男性差距大；\textbf{60 歲以上女性則與男性全體相近}（里長志工除外）。顏色越深表示該列比例越高，粗體為該列最高。")

# ---- 右欄 ---------------------------------------------------------------
panel(RX, 155, 1018, "⑥ 為什麼年輕女性比較容易當選？")
para(RT, 186, r"以下依序檢驗四個解釋。H1–H3 比較全體女性與男性，H4 聚焦年輕女性。皆為描述性關聯，不是因果推論。", size=21, lead=26)

# H1
sub(RT, 214, "H1　條件篩選：女性挑戰者的條件比較好？")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (814,214) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 非現任候選人};")
plot(RT, 224, 190, 111, "v3_fig4_h3_newcomers")
para(RT + 198, 226, r"學歷、首次參選比例、年齡分布，男女挑戰者都差不多；前次得票也沒有比較好。女性挑戰者的政治家族比例較高（29\% 對 16\%），但加入家族後女性優勢不變。", w=181, size=20, lead=25)
cap(RT + 198, 284, r"判斷：不支持", r"控制學歷、經驗、前次得票後，女性係數幾乎不變；人脈、口才等看不到的條件無法排除。", w=181)
div(RT, 342)

# H2
sub(RT, 355, "H2　區隔效果：同區女性少，女性比較突出？")
plot(RT, 365, TW, 90, "v4_h2_distinct")
raw(r"\node[anchor=north west,inner sep=0pt,text=ruleblue] at (435,456) {\hei\fs{17}{20}\bfseries 樣本：(a) 全國 2018–2026 議員候選人};")
raw(r"\node[anchor=north west,inner sep=0pt,text=ruleblue] at (640,456) {\hei\fs{17}{20}\bfseries 樣本：(b) 全國 2022、2026 區域選區的國民黨與民進黨非現任者};")
raw(r"""\begin{scope}[shift={(0,155)}]
\draw[hair,line width=.5mm,fill=pale,rounded corners=2.5mm] (435,310) rectangle ++(184,42);
\node[anchor=north west,inner sep=0pt,text=navy] at (439,313.5) {\hei\fs{18}{21}\bfseries 臺中市第 5 選舉區｜民進黨};
\node[anchor=west,inner sep=0pt] at (439,332) {\hei\fs{16}{18} 2022};
\fill[groupBlue] (459,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (459,332) {男};
\fill[groupBlue] (467,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (467,332) {男};
\fill[groupBlue] (475,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (475,332) {男};
\draw[-{Stealth[length=3mm]},ink,line width=.8mm] (483,332)--(495,332);
\node[anchor=west,inner sep=0pt] at (498,332) {\hei\fs{16}{18} 2026};
\fill[groupPink] (516,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (516,332) {女};
\fill[groupBlue] (524,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (524,332) {男};
\fill[groupBlue] (532,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (532,332) {男};
\node[anchor=west,inner sep=0pt,text=groupPink!80!black] at (542,332) {\hei\fs{17}{20}\bfseries 陳映辰 第 1 名};
\node[anchor=west,inner sep=0pt] at (439,345) {\hei\fs{15}{18} 藍＝男性、粉紅＝女性；人數為該黨在此區的提名數};
\draw[hair,line width=.5mm,fill=pale,rounded corners=2.5mm] (630,310) rectangle ++(184,42);
\node[anchor=north west,inner sep=0pt,text=navy] at (634,313.5) {\hei\fs{18}{21}\bfseries 臺南市第 5 選舉區｜國民黨};
\node[anchor=west,inner sep=0pt] at (634,332) {\hei\fs{16}{18} 2022};
\fill[groupBlue] (654,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (654,332) {男};
\fill[groupBlue] (662,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (662,332) {男};
\draw[-{Stealth[length=3mm]},ink,line width=.8mm] (670,332)--(682,332);
\node[anchor=west,inner sep=0pt] at (685,332) {\hei\fs{16}{18} 2026};
\fill[groupPink] (703,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (703,332) {女};
\fill[groupBlue] (711,332) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{13}{14}\bfseries] at (711,332) {男};
\node[anchor=west,inner sep=0pt,text=groupPink!80!black] at (721,332) {\hei\fs{17}{20}\bfseries 李佳蓉 第 1 名};
\node[anchor=west,inner sep=0pt] at (634,345) {\hei\fs{15}{18} 藍＝男性、粉紅＝女性；人數為該黨在此區的提名數};
\end{scope}""")
cap(RT, 512, r"判斷：部分支持", r"(a) 同區其他候選人中女性越多，女性的當選機率優勢越小（\(p=.019\)）；削弱優勢的主要是\textbf{同黨}女性（\(p=.020\)），他黨女性幾乎沒有影響。(b) 上屆該黨在此區只派男性、本屆首次改派女性的情形共 \textbf{27 個選區×屆別、30 位女性}，其中 25 人當選（\accentdata{groupPink}{83\%}）、9 人拿下選區第一，高於此區已有同黨女性時再派的女性（74\%）與男性新人（58\%）。上方為其中兩個六都案例。")
div(RT, 555)

# H3
sub(RT, 568, "H3　個人品牌：女性比較會經營社群嗎？")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (814,568) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 有 IG 貼文的候選人};")
plot(RT, 578, 185, 100, "v4_h3_brand")
para(RT + 193, 580, r"我們從\textbf{經營社群}的角度檢驗女性是否較會經營個人品牌。女性每人發文數與男性差不多（中位數 44 對 47 篇），發文天數與內容類型也沒有差異；但每篇得到的按讚較多（26 對 18）。控制選區、現任、政黨與年齡後，女性的按讚約多 \accentdata{groupPink}{71\%}（\(p=.001\)）。", w=186, size=20, lead=25)
cap(RT, 682, r"判斷：方向一致，因果不明", r"女性不是「做得比較多」，而是「得到比較多回應」；按讚多也可能反映候選人原本的知名度。")
div(RT, 708)

# H4 長相
sub(RT, 721, "H4　年輕女性形象：長相，還是整體印象？")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (814,721) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 議員候選人的公報大頭照};")
para(RT, 731, r"我們用兩種方式評估長相：\textbf{①} AI 模型 \textbf{Claude} 看公報大頭照，評\textbf{能幹、吸引力、親和力}三項印象（1–7 分，兩輪獨立評分，相關 0.82–0.87）；\textbf{②} \textbf{Google MediaPipe} 量測 15 項五官比例（臉型、眼睛大小、左右對稱、嘴角上揚等）。", size=20, lead=25)
plot(RT, 758, TW, 104, "v4_h5_appearance")
cap(RT, 865, r"判斷：整體印象，而非五官比例", r"(a) 未滿 40 歲女性的吸引力與親和力明顯高於同齡男性，能幹則相近。(b) 所有候選人中，AI 吸引力每高 1 分，當選率高 8.8 個百分點；同選區比較並控制現任、政黨、年齡後，仍高 4.2 個百分點（\(p=.014\)）。(c) 控制 15 項五官比例後，年輕女性的當選優勢不但沒有消失，還從 +14.3 增至 \accentdata{groupPink}{+17.4} 個百分點（以得票門檻比衡量則幾乎不變）。AI 評分可能帶模型偏誤。")
div(RT, 913)

# 結論
sub(RT, 927, "結論：年輕女性是特別鮮明的一群")
stat(RT, 938, 90, r"83\%", r"女性政治家族群當選率，五群最高", "groupPink")
stat(RT + 96.3, 938, 90, r"+15.0", r"25 歲女性比同齡男性多的當選機率（百分點）", "groupPink")
stat(RT + 192.6, 938, 90, r"24.4\%", r"年輕女性政見中育兒、教育、醫療的占比", "groupPink")
stat(RT + 288.9, 938, 90, r"+17.4", r"控制五官比例後，年輕女性的當選優勢（百分點）", "groupPink")
para(RT, 1008, r"控制政治家族、現任與保障名額後，女性仍較容易當選，而且\textbf{越年輕優勢越大}。年輕女性是特別鮮明的一群：她們的政見最偏向育兒、教育與醫療，與 60 歲以上女性明顯不同。她們的優勢\textbf{並非來自較好的條件}（H1 不支持：學歷、經驗、前次得票都沒有較好），部分來自\textbf{選區結構}（H2 部分支持：同區、尤其同黨女性少時，女性優勢較大），更多與\textbf{選民的反應}重疊：女性發文並不較多，卻得到較多回應（H3 方向一致）；年輕女性在照片上給人較高的親和力與吸引力，這種整體印象與得票相關，而五官比例本身並不能說明她們的優勢（H4 支持整體印象的解釋）。", size=23, lead=29)
cap(RT, 1103, r"研究限制", r"全部是關聯，不是因果。政治家族、IG、主視覺與長相只有六都；IG 互動可能反映原有知名度；長相為 AI 評分，可能帶模型偏誤；年齡分組的政見差異屬趨勢。")
cap(RT, 1138, r"資料來源", r"中選會 2018–2026 議員得票、2026 選舉公報（含候選人照片）、候選人公開 IG 帳號。")

# ---------------------------------------------------------------- TeX 輸出
PRE = r"""% XeLaTeX, two passes from deliverable/poster. All layout coordinates are mm.
% 由 build_female_story_poster.py 產生；請改 Python 再重新產生，不要直接改這份 .tex。
\documentclass{article}
\usepackage[paperwidth=841mm,paperheight=1189mm,margin=0mm]{geometry}
\usepackage[UTF8,fontset=none]{ctex}
\xeCJKsetcharclass{"2460}{"24FF}{1}% ①②③④ 用中文字型（Times New Roman 沒有這些字）
\usepackage{tikz,adjustbox,graphicx}
\usetikzlibrary{arrows.meta}
\setmainfont{Times New Roman}
\setCJKmainfont{STSongti-TC-Regular}[BoldFont=STSongti-TC-Bold]
\newCJKfontfamily\hei{STHeitiTC-Light}[BoldFont=FZLTZHB--B51-0]
\newfontfamily\latin{Avenir Next}[BoldFont=Avenir Next Bold]
\pagestyle{empty}
\definecolor{royal}{HTML}{174984}
\definecolor{navy}{HTML}{103463}
\definecolor{ink}{HTML}{142131}
\definecolor{ruleblue}{HTML}{5D7795}
\definecolor{hair}{HTML}{B3C3D3}
\definecolor{pale}{HTML}{EAF2FA}
\definecolor{groupBlue}{HTML}{00469F}
\definecolor{groupOrange}{HTML}{BB4200}
\definecolor{groupTeal}{HTML}{00755F}
\definecolor{groupPink}{HTML}{AC2367}
\definecolor{groupGold}{HTML}{976500}
\definecolor{k5Young}{HTML}{E9B600}
\definecolor{k5First}{HTML}{139D50}
\definecolor{k5Family}{HTML}{EE75A3}
\definecolor{k5Fifties}{HTML}{F47230}
\definecolor{k5Senior}{HTML}{257DE0}
\newcommand{\fs}[2]{\fontsize{#1}{#2}\selectfont}
\newcommand{\textat}[4]{%
  \node[anchor=north west,text=ink,inner sep=0pt,text width=#3mm]
    at (#1,#2) {#4\par};}
\newcommand{\midtext}[3]{%
  \node[anchor=center,inner sep=0pt,text=ink] at (#1,#2) {#3};}
\newcommand{\accentdata}[2]{{\color{#1!76!black}\bfseries #2}}
\newcommand{\panel}[4]{%
  \draw[ruleblue,line width=.56mm] (#1,#2) rectangle ++(400,#3);
  \node[anchor=north west,fill=royal,inner xsep=8mm,inner ysep=3.4mm,
        minimum height=23mm,text=white] at (#1,#2)
    {\fs{41}{47}\bfseries #4};}
\newcommand{\subtitleat}[3]{%
  \node[anchor=west,text=navy,inner sep=0pt] at (#1,#2)
    {\fs{31}{36}\hei\bfseries #3};}
\newcommand{\captionat}[5]{%
  \textat{#1}{#2}{#3}{\fs{21}{26}\hei
    {\color{navy}\bfseries #4}\quad #5}}
\newcommand{\divider}[2]{\draw[hair,line width=.42mm] (#1,#2)--++(379,0);}
\newcommand{\plotbox}[5]{%
  \node[anchor=north west,inner sep=0pt] at (#1,#2)
    {\includegraphics[width=#3mm,height=#4mm,keepaspectratio]{asset/#5.png}};}
\newcommand{\todobox}[5]{%
  \draw[groupOrange,line width=.5mm,dash pattern=on 3mm off 2mm,fill=groupOrange!6]
    (#1,#2) rectangle ++(#3,#4);
  \node[anchor=center,text=groupOrange!80!black,text width={#3mm-10mm},align=center]
    at ({#1+#3/2},{#2+#4/2}) {\fs{20}{25}\hei\bfseries #5};}
\newcommand{\statbox}[6]{%
  \fill[pale] (#1,#2) rectangle ++(#3,62);
  \draw[#6,line width=1.2mm] (#1,#2)--++(#3,0);
  \node[anchor=north,text=#6!80!black] at ({#1+#3/2},{#2+5}) {\fs{40}{44}\latin\bfseries #4};
  \node[anchor=north,text=ink,text width={#3mm-10mm},align=center]
    at ({#1+#3/2},{#2+25}) {\fs{18}{22}\hei #5};}
\newcommand{\verdictrow}[6]{%
  \node[anchor=west,fill=#3,text=white,minimum width=34mm,minimum height=9mm,
        inner sep=0pt] at (#1,#2) {\fs{19}{22}\hei\bfseries #4};
  \node[anchor=west,inner sep=0pt] at ({#1+40},#2) {\fs{21}{25}\hei\bfseries #5};
  \node[anchor=west,inner sep=0pt] at ({#1+150},#2) {\fs{21}{25}\hei #6};}
\newcommand{\weighttable}[2]{%
  \begin{scope}[shift={(0,#1)},font=\fs{20}{23}\hei]
  \fill[pale] (26,0) rectangle (405,11);
  \foreach \x/\a/\b in {#2}{\midtext{\x}{5.5}{\bfseries \a}\midtext{\x}{17}{\b}}
  \draw[ruleblue,line width=.4mm] (26,23)--(405,23);
  \end{scope}}
% 六軸雷達：首次參選、研究所、女性、60 歲以上、39 歲以下、政治家族（0–100%，每圈 25%）
\newcommand{\radarpath}[7]{%
  \draw[#1,line join=round]
    (90:{#2*.256mm})--(30:{#3*.256mm})--(-30:{#4*.256mm})--
    (-90:{#5*.256mm})--(-150:{#6*.256mm})--(150:{#7*.256mm})--cycle;}
\newcommand{\radargrid}{%
  \foreach \radius in {6.4,12.8,19.2,25.6} \draw[hair,line width=.24mm] (0,0) circle[radius=\radius mm];
  \foreach \topic [count=\i from 0] in {首次參選,研究所,女性,60 歲以上,39 歲以下,政治家族}{
    \pgfmathsetmacro{\ang}{90-60*\i}
    \draw[hair,line width=.2mm] (0,0)--(\ang:25.6mm);
    \node[inner sep=0pt,font=\hei\fs{13}{15}] at (\ang:30.5mm) {\topic};}}
\begin{document}
\null
\begin{tikzpicture}[remember picture,overlay,x=1mm,y=-1mm]
\begin{scope}[shift={(current page.north west)}]
\shade[left color=navy,middle color=royal,right color=navy] (16,16) rectangle (825,146);
\draw[white,opacity=.58,line width=.45mm] (19,19) rectangle (822,143);
\midtext{78}{81}{\includegraphics[width=74mm]{asset/ntu-emblem.png}}
\midtext{462}{46}{\color{white}\fs{84}{94}\bfseries 為什麼女性議員候選人比較容易當選？}
\midtext{462}{80}{\color{white}\fs{50}{60}\bfseries 從六都議員分群出發：家族、條件、選民反應與長相}
\draw[white,opacity=.55,line width=.45mm] (255.5,97)--(668.5,97);
\midtext{462}{111}{\color{white}\fs{32}{38}\bfseries
  張睿庠 \enspace B12303030\qquad 楊喬茵 \enspace B12303061\qquad 許以琳 \enspace B12303131}
\midtext{462}{131}{\color{white}\fs{26}{31}\latin ECON 5166\quad \hei 第三組期末研究}
"""
POST = r"""\end{scope}
\end{tikzpicture}
\end{document}
"""


def tex_line(e):
    k = e[0]
    if k == "raw":
        return e[1]
    if k == "panel":
        return rf"\panel{{{e[1]}}}{{{e[2]}}}{{{e[3]}}}{{{e[4]}}}"
    if k == "sub":
        return rf"\subtitleat{{{e[1]}}}{{{e[2]}}}{{{e[3]}}}"
    if k == "para":
        _, x, y, w, s, l, t = e
        return rf"\textat{{{x}}}{{{y}}}{{{w}}}{{\fs{{{s}}}{{{l}}}{t}}}"
    if k == "cap":
        _, x, y, w, b, t = e
        return rf"\captionat{{{x}}}{{{y}}}{{{w}}}{{{b}}}{{{t}}}"
    if k == "plot":
        _, x, y, w, h, n = e
        return rf"\plotbox{{{x}}}{{{y}}}{{{w}}}{{{h}}}{{{n}}}"
    if k == "div":
        return rf"\divider{{{e[1]}}}{{{e[2]}}}"
    if k == "todo":
        _, x, y, w, h, t = e
        tt = t.replace(chr(10), "\\\\")   # 換行改成 \\（寫在 f-string 外，Python 3.9 也能執行）
        return rf"\todobox{{{x}}}{{{y}}}{{{w}}}{{{h}}}{{{tt}}}"
    if k == "stat":
        _, x, y, w, big, small, c = e
        return rf"\statbox{{{x}}}{{{y}}}{{{w}}}{{{big}}}{{{small}}}{{{c}}}"
    if k == "verdict":
        _, x, y, c, lab, h, r = e
        return rf"\verdictrow{{{x}}}{{{y}}}{{{c}}}{{{lab}}}{{{h}}}{{{r}}}"
    if k == "table":
        _, x, y, colx, head, rows, rh = e
        w = colx[-1] + 10
        out = [rf"\fill[pale] ({x},{y - 6}) rectangle ++({w},{rh});",
               rf"\draw[royal,line width=.6mm] ({x},{y - 6})--++({w},0);"]
        for j, h in enumerate(head):
            out.append(rf"\node[anchor=west,inner sep=0pt] at ({x + colx[j] + (6 if j == 0 else 0)},{y - 0.5}) {{\fs{{20}}{{24}}\hei\bfseries {h}}};")
        for i, (c, cells) in enumerate(rows):
            yy = y + (i + 1) * rh
            out.append(rf"\fill[{c}] ({x + 2.5},{yy}) circle[radius=2.2mm];")
            for j, t in enumerate(cells):
                out.append(rf"\node[anchor=west,inner sep=0pt] at ({x + colx[j] + (6 if j == 0 else 0)},{yy}) {{\fs{{20}}{{24}}\hei {t}}};")
        out.append(rf"\draw[ruleblue,line width=.45mm] ({x},{y + len(rows) * rh + 6})--++({w},0);")
        return "\n".join(out)
    raise ValueError(k)


TEX_OUT.write_text(PRE + "\n".join(tex_line(e) for e in E) + "\n" + POST, encoding="utf-8")
print("wrote", TEX_OUT.name)

# ---------------------------------------------------------------- PNG 預覽
COL = {"royal": "#174984", "navy": "#103463", "ink": "#142131", "ruleblue": "#5D7795",
       "hair": "#B3C3D3", "pale": "#EAF2FA", "groupBlue": "#00469F", "groupOrange": "#BB4200",
       "groupTeal": "#00755F", "groupPink": "#AC2367", "groupGold": "#976500"}
for f in ["C:/Windows/Fonts/msjh.ttc", "C:/Windows/Fonts/msjhbd.ttc"]:
    if Path(f).exists():
        fm.fontManager.addfont(f)
_have = {f.name for f in fm.fontManager.ttflist}
FONT = next((n for n in ["Microsoft JhengHei", "Heiti TC", "PingFang TC"] if n in _have), "sans-serif")
PT = 25.4 / 72          # 1pt = 0.3528 mm


def plain(t):
    t = re.sub(r"\\accentdata\{[^}]*\}\{([^}]*)\}", r"\1", t)
    t = re.sub(r"\\textbf\{([^}]*)\}", r"\1", t)
    t = t.replace(r"\%", "%").replace(r"\(", "").replace(r"\)", "").replace(r"\quad", "  ").replace("−", "-")
    return t


def char_w(c, size):
    return size * PT * (1.0 if ord(c) > 0x2E80 else 0.55)


def wrap(t, w, size):
    lines, cur, cw = [], "", 0
    for ch in t:
        if ch == "\n":
            lines.append(cur); cur, cw = "", 0; continue
        x = char_w(ch, size)
        if cw + x > w and cur:
            lines.append(cur); cur, cw = "", 0
        cur += ch; cw += x
    lines.append(cur)
    return lines


W, H = 841, 1189
DPI = 2400 / (W / 25.4)
fig = plt.figure(figsize=(W / 25.4, H / 25.4), dpi=DPI)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")


def txt(x, y, s, size, color="ink", bold=False, ha="left", va="top"):
    ax.text(x, y, s, fontsize=size * 72 / 72, family=FONT, color=COL.get(color, color),
            fontweight="bold" if bold else "normal", ha=ha, va=va)


def lines_at(x, y, t, w, size, lead, color="ink", bold=False):
    ls = wrap(plain(t), w, size)
    for i, l in enumerate(ls):
        txt(x, y + i * lead * PT, l, size, color, bold)
    return y + len(ls) * lead * PT


# 頁首
ax.add_patch(Rectangle((16, 16), 809, 130, color=COL["royal"]))
ax.add_patch(Rectangle((19, 19), 803, 124, fill=False, ec="white", lw=1.2, alpha=.6))
emb = HERE / "asset" / "ntu-emblem.png"
if emb.exists():
    im = Image.open(emb); r = im.height / im.width
    ax.imshow(im, extent=(41, 115, 81 + 37 * r, 81 - 37 * r))
txt(462, 46, "為什麼女性議員候選人比較容易當選？", 84, "white", True, "center", "center")
txt(462, 80, "從六都議員分群出發：家族、條件、選民反應與長相", 50, "white", True, "center", "center")
txt(462, 111, "張睿庠  B12303030      楊喬茵  B12303061      許以琳  B12303131", 32, "white", True, "center", "center")
txt(462, 131, "ECON 5166   第三組期末研究", 26, "white", False, "center", "center")

bottoms = []
for e in E:
    k = e[0]
    if k == "panel":
        _, x, y, h, t = e
        ax.add_patch(Rectangle((x, y), 400, h, fill=False, ec=COL["ruleblue"], lw=1.6))
        tw = sum(char_w(c, 41) for c in t) + 16
        ax.add_patch(Rectangle((x, y), tw, 23, color=COL["royal"]))
        txt(x + 8, y + 11.5, t, 41, "white", True, va="center")
    elif k == "sub":
        txt(e[1], e[2], e[3], 31, "navy", True, va="center")
        bottoms.append((e[1], e[1] + sum(char_w(c, 31) for c in e[3]), e[2] - 6, e[2] + 6, e[3][:12]))
    elif k == "para":
        _, x, y, w, s, l, t = e
        bottoms.append((x, x + w, y, lines_at(x, y, t, w, s, l), plain(t)[:12]))
    elif k == "cap":
        _, x, y, w, b, t = e
        bottoms.append((x, x + w, y, lines_at(x, y, b + "　" + t, w, 20, 25), b))
        txt(x, y, plain(b), 20, "navy", True)
    elif k == "plot":
        _, x, y, w, h, n = e
        im = Image.open(HERE / "asset" / f"{n}.png")
        r = im.width / im.height
        pw, ph = (w, w / r) if w / r <= h else (h * r, h)
        ax.imshow(im, extent=(x, x + pw, y + ph, y), interpolation="antialiased")
        bottoms.append((x, x + pw, y, y + ph, n))
    elif k == "div":
        ax.plot([e[1], e[1] + 379], [e[2], e[2]], color=COL["hair"], lw=1.2)
    elif k == "todo":
        _, x, y, w, h, t = e
        ax.add_patch(Rectangle((x, y), w, h, fc="#FBEFE8", ec=COL["groupOrange"], lw=1.4, ls="--"))
        ls = wrap(t, w - 10, 20)
        for i, l in enumerate(ls):
            txt(x + w / 2, y + h / 2 + (i - (len(ls) - 1) / 2) * 25 * PT, l, 20, "groupOrange", True, "center", "center")
    elif k == "stat":
        _, x, y, w, big, small, c = e
        ax.add_patch(Rectangle((x, y), w, 62, color=COL["pale"]))
        ax.plot([x, x + w], [y, y], color=COL[c], lw=3.4)
        txt(x + w / 2, y + 5, plain(big), 40, c, True, "center")
        ls = wrap(plain(small), w - 10, 18)
        for i, l in enumerate(ls):
            txt(x + w / 2, y + 25 + i * 22 * PT, l, 18, "ink", False, "center")
    elif k == "table":
        _, x, y, colx, head, rows, rh = e
        w = colx[-1] + 10
        ax.add_patch(Rectangle((x, y - 6), w, rh, color=COL["pale"]))
        ax.plot([x, x + w], [y - 6, y - 6], color=COL["royal"], lw=1.8)
        for j, h in enumerate(head):
            txt(x + colx[j] + (6 if j == 0 else 0), y - 0.5, h, 20, "ink", True, va="center")
        for i, (c, cells) in enumerate(rows):
            yy = y + (i + 1) * rh
            ax.add_patch(plt.Circle((x + 2.5, yy), 2.2, color=COL[c]))
            for j, t in enumerate(cells):
                txt(x + colx[j] + (6 if j == 0 else 0), yy, plain(t), 20, "ink", False, va="center")
        ax.plot([x, x + w], [y + len(rows) * rh + 6] * 2, color=COL["ruleblue"], lw=1.3)
        bottoms.append((x, x + w, y - 6, y + len(rows) * rh + 6, "table"))
    elif k == "verdict":
        _, x, y, c, lab, h, r = e
        ax.add_patch(Rectangle((x, y - 4.5), 34, 9, color=COL[c]))
        txt(x + 17, y, lab, 19, "white", True, "center", "center")
        txt(x + 40, y, h, 21, "ink", True, va="center")
        txt(x + 150, y, r, 21, "ink", False, va="center")

fig.savefig(PNG_OUT, dpi=DPI, facecolor="white")
print("wrote", PNG_OUT.name)

# 檢查：文字或圖互相重疊、超出所屬面板
panels = [(e[1], e[2], e[3]) for e in E if e[0] == "panel"]
for i, a in enumerate(bottoms):
    for b in bottoms[i + 1:]:
        if a[0] < b[1] - 1 and b[0] < a[1] - 1 and a[2] < b[3] - 1 and b[2] < a[3] - 1:
            print(f"  重疊：[{a[4]}] y{a[2]:.0f}-{a[3]:.0f} 與 [{b[4]}] y{b[2]:.0f}-{b[3]:.0f}")
    for px, py, ph in panels:
        if px <= a[0] < px + 400 and py <= a[2] < py + ph and a[3] > py + ph - 2:
            print(f"  超出面板：[{a[4]}] 底 {a[3]:.0f} > 面板底 {py + ph}")
