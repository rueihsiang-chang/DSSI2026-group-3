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
\begin{scope}[shift={(64,555)},yscale=0.93998]
\radargrid
\radarpath{k5Young,fill=k5Young!27,line width=.95mm}{0}{55.4}{27.7}{0}{79.5}{10.8}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{64}{598}{\hei\fs{20}{23}\bfseries\color{k5Young!75!black} 當選率 73\%}
\midtext{140}{508}{\hei\fs{18}{21}\bfseries\color{k5First!75!black} 首次參選（120 人）}
\midtext{140}{516}{\hei\fs{15}{18} 平均 41 歲}
\begin{scope}[shift={(140,555)},yscale=0.93998]
\radargrid
\radarpath{k5First,fill=k5First!27,line width=.95mm}{100}{60}{26.7}{0}{45}{19.2}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{140}{598}{\hei\fs{20}{23}\bfseries\color{k5First!75!black} 當選率 39\%}
\midtext{216}{508}{\hei\fs{18}{21}\bfseries\color{k5Family!75!black} 女性政治家族（124 人）}
\midtext{216}{516}{\hei\fs{15}{18} 平均 45 歲}
\begin{scope}[shift={(216,555)},yscale=0.93998]
\radargrid
\radarpath{k5Family,fill=k5Family!27,line width=.95mm}{12.1}{73.4}{79}{4}{15.3}{83.1}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{216}{598}{\hei\fs{25}{28}\bfseries\color{k5Family!75!black} 當選率 83\%}
\node[anchor=center,fill=k5Family!85!black,text=white,inner xsep=2mm,inner ysep=1mm] at (216,607) {\hei\fs{15}{17}\bfseries 五群最高};
\midtext{292}{508}{\hei\fs{18}{21}\bfseries\color{k5Fifties!75!black} 50 多歲、曾參選（127 人）}
\midtext{292}{516}{\hei\fs{15}{18} 平均 53 歲}
\begin{scope}[shift={(292,555)},yscale=0.93998]
\radargrid
\radarpath{k5Fifties,fill=k5Fifties!27,line width=.95mm}{0}{70.9}{22}{0.8}{0}{11.8}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{292}{598}{\hei\fs{20}{23}\bfseries\color{k5Fifties!75!black} 當選率 67\%}
\midtext{368}{508}{\hei\fs{18}{21}\bfseries\color{k5Senior!75!black} 60 歲以上（140 人）}
\midtext{368}{516}{\hei\fs{15}{18} 平均 66 歲}
\begin{scope}[shift={(368,555)},yscale=0.93998]
\radargrid
\radarpath{k5Senior,fill=k5Senior!27,line width=.95mm}{10}{45}{34.3}{100}{0}{10.7}
\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}{25.1}{60.9}{38.6}{24.6}{23.4}{27.8}
\end{scope}
\midtext{368}{598}{\hei\fs{20}{23}\bfseries\color{k5Senior!75!black} 當選率 59\%}""")
cap(LT, 616, r"圖 1　五群背景輪廓", r"色塊為群內比例、虛線為六都全體（每圈 25 個百分點）。女性政治家族群當選率 \accentdata{groupPink}{83\%} 最高，但現任比例也最高（73\%），需先控制現任與家族。")

# ---- 左欄 ③ 控制現任、政黨、年齡與保障名額 -----------------------------
panel(LX, 651, 163, "③ 控制現任、政黨、年齡與家族後，女性仍具當選優勢")
sub(LT, 688, "條件都控制之後，女性的當選機率仍多約 7 個百分點")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (405,688) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 議員候選人};")
plot(LT, 697, TW, 76, "v3_fig2c_ladder3")
cap(LT, 775, r"圖 2　逐步加入控制變數", r"當選率＝當選人數 ÷ 候選人數（女性 72.6\%，男性 57.1\%）；第一列為兩者之差，其餘各列為條件相同的男女候選人之間的當選機率差距。加入政治家族、首次參選與學歷後，女性仍多 \accentdata{groupPink}{6.9} 個百分點（\(p=.045\)）。")

# ---- 左欄 ④ 年輕女性的優勢 ----------------------------------------------
panel(LX, 822, 158, "④ 女性當中，越年輕優勢越大")
raw(r"\node[anchor=north,inner sep=0pt] at (215.5,855) {\includegraphics[width=379mm,height=80mm,keepaspectratio]{asset/v3_fig3c_age_curve.png}};")   # 置中
raw(r"\node[anchor=north west,inner sep=0pt,text=ruleblue] at (26,936) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 議員候選人（605 人）};")
cap(LT, 943, r"圖 3　女性當選優勢隨年齡的變化", r"縱軸為同年齡的女性與男性候選人之間的當選機率差距，在相同選區、現任、政黨下比較。女性的優勢\textbf{越年輕越大}（每老 10 歲少 5.0 個百分點）；這個斜率只達 10\% 的邊際顯著（\(p=.098\)），宜視為趨勢。接著比較各年齡層女性的政見（⑤）。")

# ---- 左欄 ⑤ 年輕女性的政見 ---------------------------------------------
panel(LX, 988, 185, "⑤ 各年齡層女性的政見有何不同？")
# ⑤ 議題提到率表：數值依 finding/council_policy_gender_age_20261224.ipynb 的定義計算
# （提到＝至少一條政見屬於該子題或含關鍵字；六都議員候選人 592 人。2026-12-25 學生決定海報全部用六都，改回此版）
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
cap(LT, 1139, r"圖 4　政見議題依年齡與性別", r"「提到」＝至少一條政見屬於該議題（性平、凍卵、里長志工依關鍵字判定）。未滿 60 歲女性彼此相近、與男性差距大；\textbf{60 歲以上女性則與男性全體相近}。色深＝比例較高。")

# ---- 右欄 ---------------------------------------------------------------
panel(RX, 155, 1018, "⑥ 女性的當選優勢從何而來？")
para(RT, 186, r"以下依序檢驗四個可能的解釋。H1–H3 比較\textbf{全體女性}與男性；H4 再聚焦優勢最大的\textbf{年輕女性}。皆為描述性關聯，不是因果推論。", size=21, lead=26)

# H1
sub(RT, 214, "H1　條件篩選：女性挑戰者的條件比較好？")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (814,214) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 非現任候選人};")
para(RT, 222, r"\textbf{為什麼只看非現任？}現任者當選率 88.9\%，非現任只有 35.1\%：現任身分幾乎決定勝負，會蓋過其他條件的差異。在非現任者中，女性當選率 \accentdata{groupPink}{46.5\%}，男性 29.2\%。", size=20, lead=25)
plot(RT, 240, 190, 104, "v3_fig4_h3_newcomers")
para(RT + 198, 242, r"學歷、首次參選比例、年齡分布，男女挑戰者都差不多；前次得票也沒有比較好。唯一明顯較高的是\textbf{政治家族比例}（女 29\% 對 男 16\%，見圖中最上列）；但如 ③ 所示，控制家族後女性仍多 6.9 個百分點。", w=181, size=20, lead=25)
cap(RT + 198, 305, r"判斷：不支持", r"控制學歷、經驗、前次得票後，女性係數幾乎不變；人脈、口才等看不到的條件無法排除。", w=181)
div(RT, 351)

# H2
sub(RT, 364, "H2　區隔效果：同區女性越少，女性優勢越大（全國成立，六都不明顯）")
para(RT, 374, r"\textbf{區隔效果}指的是：同一選區的女性候選人很少時，「女性」本身就是讓選民注意、記住候選人的鮮明標記；同區女性越多，這個區隔越弱，女性優勢也可能隨之縮小。", size=20, lead=25)
plot(RT, 393, TW, 122, "v4_h2_distinct")
raw(r"\node[anchor=north west,inner sep=0pt,text=ruleblue] at (435,516) {\hei\fs{17}{20}\bfseries 樣本：(a) 全國與六都 2018–2026 議員候選人};")
raw(r"\node[anchor=north east,inner sep=0pt,text=ruleblue] at (814,516) {\hei\fs{17}{20}\bfseries 樣本：(b) 全國與六都 2022、2026 區域選區的國民黨與民進黨非現任者};")
para(RT, 526, r"\textbf{上屆該黨在此區只派男性、本屆首次改派女性}的情形，六都共 \accentdata{groupPink}{10 個選區×屆別、11 位女性}：8 人當選（73\%），2 人拿下選區第一。以下是這 2 位第一名所在選區的兩屆結果（藍＝男性、粉紅＝女性）：", size=20, lead=25)


def card(y, title, rows):
    """rows: [(year, [(sex, label, won), ...]), ...]"""
    out = [rf"\draw[hair,line width=.5mm,fill=pale,rounded corners=2.5mm] (435,{y}) rectangle ++(379,32);",
           rf"\node[anchor=west,inner sep=0pt,text=navy] at (440,{y+16}) {{\hei\fs{{19}}{{22}}\bfseries {title}}};"]
    for k, (yr, ppl) in enumerate(rows):
        yy = y + 9 + k * 14
        out.append(rf"\node[anchor=west,inner sep=0pt] at (532,{yy}) {{\hei\fs{{17}}{{20}}\bfseries {yr}}};")
        x = 552
        for sex, lab, won in ppl:
            col = "groupPink" if sex == "女" else "groupBlue"
            out.append(rf"\fill[{col}] ({x+3},{yy}) circle[radius=3.2mm]; \node[text=white,font=\hei\fs{{13}}{{14}}\bfseries] at ({x+3},{yy}) {{{sex}}};")
            tcol = "groupPink!80!black" if sex == "女" else ("ink" if won else "ruleblue")
            res = r"\bfseries 當選" if won else "落選"
            out.append(rf"\node[anchor=west,inner sep=0pt,text={tcol}] at ({x+8},{yy}) {{\hei\fs{{16}}{{19}} {lab}\ {res}}};")
            x += 88
    raw("\n".join(out))


card(547, r"臺中市第 5 選舉區｜民進黨", [("2022", [("男", "第 1 名", True), ("男", "第 2 名", True), ("男", "第 8 名", False)]),
                                     ("2026", [("女", r"\bfseries 陳映辰\ 第 1 名", True), ("男", "第 3 名", True), ("男", "第 6 名", True)])])
card(583, r"臺南市第 5 選舉區｜國民黨", [("2022", [("男", "第 1 名", True), ("男", "第 7 名", False)]),
                                     ("2026", [("女", r"\bfseries 李佳蓉\ 第 1 名", True), ("男", "第 7 名", False)])])
cap(RT, 620, r"判斷：全國支持，六都不明顯", r"(a) 全國：同區其他候選人中女性越多，女性優勢越小（\(p=.019\)）；六都則沒有明顯關係（\(p=.75\)）。深色＝95\% 信賴區間不含 0；灰字為各女性比例區間的選區×屆別數。(b) 全國首次改派的女性當選率 83\%，高於再派女性（74\%）與男性新人（58\%）；六都兩者相同（73\%）。")
div(RT, 656)

# H3
sub(RT, 669, "H3　個人品牌：女性比較會經營社群嗎？")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (814,669) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 有 IG 貼文的候選人};")
plot(RT, 679, 185, 86, "v4_h3_brand")
para(RT + 193, 681, r"我們從\textbf{經營社群}的角度檢驗女性是否較會經營個人品牌。女性每人發文數與男性差不多（中位數 44 對 47 篇），發文天數與內容類型也沒有差異；但每篇得到的按讚較多（26 對 18）。控制選區、現任、政黨與年齡後，女性的按讚約多 \accentdata{groupPink}{71\%}（\(p=.001\)）。", w=186, size=20, lead=25)
cap(RT, 769, r"判斷：方向一致，因果不明", r"女性不是「做得比較多」，而是「得到比較多回應」；按讚多也可能反映候選人原本的知名度。")
div(RT, 795)

# H4 長相
sub(RT, 808, "H4　年輕女性形象：整體形象，還是五官？")
raw(r"\node[anchor=east,inner sep=0pt,text=ruleblue] at (814,808) {\hei\fs{17}{20}\bfseries 樣本：六都 2026 議員候選人的公報大頭照};")
para(RT, 818, r"我們用兩種方式評估長相：\textbf{①} AI 模型 \textbf{Claude} 看公報大頭照，評\textbf{能力好、吸引力、親和力}三項印象（1–7 分，兩輪獨立評分，相關 0.82–0.87）；\textbf{②} \textbf{Google MediaPipe} 量測 15 項五官比例（臉型、眼睛大小、左右對稱、嘴角上揚等）。", size=20, lead=25)
plot(RT, 845, TW, 102, "v4_h5_appearance")
cap(RT, 950, r"判斷：整體印象，而非五官比例", r"(a) 未滿 40 歲女性的吸引力與親和力明顯高於同齡男性，能力好則相近。(b) 所有候選人中，AI 吸引力每高 1 分，當選率高 8.8 個百分點；同選區比較並控制現任、政黨、年齡後，仍高 4.2 個百分點（\(p=.014\)）。但 7 分只有 19 人，當選率（68\%）並未高於 4–6 分。(c) 控制 15 項五官比例後，年輕女性的當選優勢不但沒有消失，還從 +14.3 增至 \accentdata{groupPink}{+17.4} 個百分點。")
div(RT, 1000)

# 結論
sub(RT, 1012, "結論：年輕女性形象鮮明，且具有當選優勢")
para(RT, 1022, r"控制現任、政黨、年齡與政治家族後，女性仍較容易當選，而且\textbf{越年輕優勢越大}：25 歲女性比同齡男性多約 20 個百分點（年齡斜率邊際顯著）。年輕女性的政見最偏向性平、育兒與凍卵，60 歲以上女性則與男性相近。女性的優勢\textbf{並非來自較好的條件}（H1 不支持），\textbf{選區結構}的作用在全國可見、在六都不明顯（H2），而是與\textbf{選民的反應}重疊：女性發文並不較多，卻得到較多回應（H3 方向一致）；年輕女性在照片上給人較高的親和力與吸引力，這種整體印象與得票相關，而五官比例本身並不能說明她們的優勢（H4）。不過，本研究只涵蓋地方議員選舉，結論的\textbf{外部效度}仍無法確定。議員選舉採複數選區、單記不可讓渡投票制，候選人多、當選門檻相對低，並設有婦女保障名額；這些制度條件可能讓「女性」更容易成為選民辨識候選人的線索。到了立委、縣市長等單一席次、競爭更集中的選舉，女性的當選優勢是否仍然存在、方向是否相同，都需要另外檢驗。\textbf{未來方向}是追蹤同一批候選人在不同層級選舉的參選與當選紀錄，比較女性優勢是否隨選舉層級與制度而改變。", size=20, lead=25)
cap(RT, 1129, r"研究限制", r"全部是關聯，不是因果；IG 互動可能反映原有知名度；長相為 AI 評分，可能帶模型偏誤。")
cap(RT, 1149, r"資料來源", r"中選會 2018–2026 議員得票、2026 選舉公報（含候選人照片）、候選人公開 IG 帳號。")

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
        minimum height=20mm,text=white] at (#1,#2)
    {\fs{36}{41}\bfseries #4};}
\newcommand{\subtitleat}[3]{%
  \node[anchor=west,text=navy,inner sep=0pt] at (#1,#2)
    {\fs{28}{33}\hei\bfseries #3};}
\newcommand{\captionat}[5]{%
  \textat{#1}{#2}{#3}{\fs{22.5}{28}\hei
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
\shade[left color=navy,middle color=royal,right color=navy] (16,16) rectangle (825,81);
\draw[white,opacity=.58,line width=.45mm] (19,19) rectangle (822,78);
\midtext{58}{48.5}{\includegraphics[width=50mm]{asset/ntu-emblem.png}}
\midtext{420.5}{33}{\color{white}\fs{54}{62}\bfseries 女性議員候選人的當選優勢：2026 年六都議員選舉的實證分析}
\midtext{420.5}{53}{\color{white}\fs{34}{40}\bfseries 從六都議員分群出發：家族、條件、選民反應與長相}
\midtext{420.5}{70}{\color{white}\fs{23}{28}\bfseries
  張睿庠 \enspace B12303030\qquad 楊喬茵 \enspace B12303061\qquad 許以琳 \enspace B12303131\qquad\qquad
  2026 Fall 資料科學與社會研究\quad 第三組期末專題}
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
        return rf"\textat{{{x}}}{{{y}}}{{{w}}}{{\fs{{{s + 1.5}}}{{{l + 1.8}}}{t}}}"   # 2026-12-25：內文大一號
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


K_Y = 1.06385   # 2026-12-25：頁首縮一半，內容 y=155–1173 對應到 90–1173
BODY_OPEN = rf"\begin{{scope}}[cm={{1,0,0,{K_Y},(0mm,{155 * K_Y - 90:.3f}mm)}}]"
TEX_OUT.write_text(PRE + BODY_OPEN + "\n" + "\n".join(tex_line(e) for e in E) + "\n\\end{scope}\n" + POST, encoding="utf-8")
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
