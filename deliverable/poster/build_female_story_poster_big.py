"""女性候選人故事線海報 A0 v4：內文與圖內文字放大版。

由 build_female_story_poster.py 改寫（2026-12-28）；原檔與 v3 海報不動。
- 文字內容沿用 v3，只改字級與位置；圖改用 asset/big/（由 *_big.py 產生，圖內字級放大）。
- 版面改為「由上往下自動排」：每欄依序堆疊，文字段落的高度由上一次 XeLaTeX 編譯量得
  （.log 中的 MEAS 行），所以字級改變後不必手調座標。

從 deliverable/poster 執行（需要 Pillow）：
  python build_female_story_poster_big.py      # 第一次：用估計高度
  xelatex DSSI2026-group-3-A0-v4-female.tex    # 量出實際高度
  python build_female_story_poster_big.py      # 依量得高度重排
  xelatex DSSI2026-group-3-A0-v4-female.tex    # 編譯兩次（remember picture）
  xelatex DSSI2026-group-3-A0-v4-female.tex
座標單位 mm，原點在左上，y 向下。
"""
from pathlib import Path
import re
from PIL import Image

HERE = Path(__file__).resolve().parent
STEM = "DSSI2026-group-3-A0-v4-female"
TEX_OUT = HERE / f"{STEM}.tex"
LOG = HERE / f"{STEM}.log"
FIG = "asset/big"

TITLE = r"女性議員候選人的當選優勢：2026 年六都議員選舉的實證分析"
SUBTITLE = r"年輕女性的優勢從何而來？背景、選區、社群與形象"   # 2026-12-28 學生選定

# ---------------------------------------------------------------- 字級（pt）
BODY, BODY_L = 24, 30      # 內文（v3：21.5–22.5）
CAP, CAP_L = 23.5, 29.5            # 圖說（v3：22.5）
SUB = 31                       # 小標（v3：28）
PANEL = 40                     # 面板標題（v3：36）
LABEL = 19.5                   # 「樣本：…」等小字（v3：16–17）

LX, RX = 16, 425               # 左右欄外框 x
LT, RT = 26, 435               # 欄內文字 x
TW = 379                       # 欄內文字寬
TOP, BOTTOM = 90, 1173         # 內容區上下界

# 上一次編譯量得的文字高度（mm）
MEAS = {}
if LOG.exists():
    for m in re.finditer(r"MEAS (\S+) ([\d.]+)", LOG.read_text(encoding="utf-8", errors="ignore")):
        MEAS[m.group(1)] = float(m.group(2)) * 25.4 / 72.27


def est_h(t, w, size, lead):
    """尚未量測時的高度估計：中文字寬 = 字級，其他字元約一半。"""
    t = re.sub(r"\\[a-zA-Z]+|[{}]", "", t)
    n, cur = 1, 0.0
    for ch in t:
        x = size * 25.4 / 72.27 * (1.0 if ord(ch) > 0x2E80 else 0.5)
        if cur + x > w:
            n, cur = n + 1, 0.0
        cur += x
    return n * lead * 25.4 / 72.27


def img_h(name, w):
    im = Image.open(HERE / FIG / f"{name}.png")
    return w * im.height / im.width


OUT = []           # TeX 指令
_id = [0]


def nid():
    _id[0] += 1
    return f"t{_id[0]}"


class Col:
    def __init__(s, x, tx):
        s.x, s.tx, s.y = x, tx, TOP
        s.first = True

    # --- 面板
    def panel(s, title):
        s.ptop = s.y
        s.pidx = len(OUT)
        OUT.append(None)                       # 之後填入面板框（高度要排完才知道）
        s.ptitle = title
        s.y += 30
        s.first = True

    def end(s, pad=6):
        s.y += pad
        h = s.y - s.ptop
        OUT[s.pidx] = rf"\panel{{{s.x}}}{{{s.ptop}}}{{{h:.1f}}}{{{s.ptitle}}}"
        s.last = (s.pidx, s.ptop, s.ptitle)
        s.y += 6

    def stretch_to(s, bottom):
        """把這欄最後一個面板拉長到 bottom，讓左右欄底部對齊。"""
        i, top, title = s.last
        OUT[i] = rf"\panel{{{s.x}}}{{{top}}}{{{bottom - top:.1f}}}{{{title}}}"

    # --- 小標（可在右側放「樣本：…」）
    def sub(s, t, right=None, x=None):
        if not s.first:
            s.y += 6
        s.first = False
        x = s.tx if x is None else x
        c = s.y + 5.5
        OUT.append(rf"\subtitleat{{{x}}}{{{c:.1f}}}{{{t}}}")
        if right:
            OUT.append(rf"\node[anchor=east,inner sep=0pt,text=ruleblue] at ({x + TW},{c:.1f}) {{\hei\fs{{{LABEL}}}{{{LABEL + 3}}}\bfseries {right}}};")
        s.y += 14

    # --- 文字段落與圖說（量測高度）
    def text(s, body, w=TW, x=None, size=BODY, lead=BODY_L, gap=4, kind="para", bold=None):
        x = s.tx if x is None else x
        i = nid()
        if kind == "cap":
            OUT.append(rf"\captionat{{{i}}}{{{x}}}{{{s.y:.1f}}}{{{w}}}{{{bold}}}{{{body}}}")
            h = MEAS.get(i, est_h(bold + "　" + body, w, CAP, CAP_L))
        else:
            OUT.append(rf"\textat{{{i}}}{{{x}}}{{{s.y:.1f}}}{{{w}}}{{\fs{{{size}}}{{{lead}}}{body}}}")
            h = MEAS.get(i, est_h(body, w, size, lead))
        s.first = False
        s.y += h + gap
        return h + gap

    def para(s, t, **k):
        return s.text(t, **k)

    def cap(s, b, t, **k):
        k.setdefault("gap", 4)
        return s.text(t, kind="cap", bold=b, **k)

    def label(s, t, anchor="north west", x=None):
        x = s.tx if x is None else x
        OUT.append(rf"\node[anchor={anchor},inner sep=0pt,text=ruleblue] at ({x},{s.y:.1f}) {{\hei\fs{{{LABEL}}}{{{LABEL + 3}}}\bfseries {t}}};")
        s.y += LABEL * 25.4 / 72.27 + 3

    def plot(s, name, w=TW, x=None, center=False, gap=3):
        x = s.tx if x is None else x
        h = img_h(name, w)
        if center:
            OUT.append(rf"\node[anchor=north,inner sep=0pt] at ({x + TW / 2},{s.y:.1f}) {{\includegraphics[width={w}mm]{{{FIG}/{name}.png}}}};")
        else:
            OUT.append(rf"\node[anchor=north west,inner sep=0pt] at ({x},{s.y:.1f}) {{\includegraphics[width={w}mm]{{{FIG}/{name}.png}}}};")
        s.first = False
        s.y += h + gap
        return h + gap

    def raw(s, h, code):
        """code(y0)：回傳以 y0 為頂端的 TikZ。"""
        OUT.append(code(s.y))
        s.first = False
        s.y += h

    def div(s):
        s.y += 6
        OUT.append(rf"\divider{{{s.tx}}}{{{s.y:.1f}}}")
        s.y += 4

    def gap(s, g):
        s.y += g


# =============================================================== 左欄
L = Col(LX, LT)

# ---- ① 研究背景與問題
L.panel("① 研究背景與問題")
L.sub("研究背景與動機")
L.para(r"2026 年 11 月舉行九合一地方選舉，六都議員候選人的背景與競選方式差異大。本研究原欲比較不同類型候選人的競選策略：依背景特徵將候選人分為五群，比較各群的公報政見與社群經營；對照選舉結果時發現，\accentdata{groupPink}{女性政治家族群}的當選率最高（83\%），此一現象值得深入探究。")
L.sub("研究問題與假設")
L.para(r"女性候選人為何較容易當選？控制家族、現任與保障名額後，優勢是否仍在？若仍在，優勢最大的年輕女性有什麼不同？我們檢驗四個解釋：")
H = r"{\hei\bfseries\color{navy}"
for h, t in [("H1 條件篩選", "能參選的女性挑戰者本身條件較好"),
             ("H2 區隔效果", "同區女性少時，女性身分較為突出"),
             ("H3 個人品牌", "女性較會經營社群、獲得較多回應"),
             ("H4 年輕女性形象", "選民受年輕女性的外貌與整體印象吸引")]:
    L.para(H + h + r"}　" + t, size=BODY - 0.5, lead=BODY_L - 1, gap=1.5)
L.sub("資料與方法")
L.para(r"以年齡、性別、學歷、政黨、參選經驗與政治家族分群。因變數兼具連續、類別與二元型態，以 \textbf{Gower 距離}衡量背景差異：逐一比較兩位候選人在各變數上的差距（連續變數以全距標準化，類別變數以是否相同計分），再依權重加總為 0 至 1 的相異度。分群採 \textbf{PAM}（Partitioning Around Medoids），以實際存在的候選人作為各群中心，反覆調整使群內相異度總和最小，較不受極端值影響。得票取自中選會 2018–2026 年議員選舉，以選區固定效果進行同選區比較，並控制現任、政黨與年齡。社群資料以程式擷取候選人公開 IG 帳號 8/28–11/26 的貼文、按讚與留言；政見取自選舉公報 PDF（圖片以 OCR 辨識）並分類主題；長相以 AI 模型 Claude Opus 5.5 與 Google MediaPipe 分析（見 H4）。", gap=0)
L.end()

# ---- ② 前情提要：五群
L.panel("② 前情提要：六都議員五群")
L.sub("五群的背景輪廓與當選率", right="樣本：六都 2026 議員候選人")
WT = "58/變數/分群權重,112/年齡/2,162/性別/1,218/首次參選/1,272/政黨/0.5,322/學歷/0.5,374/政治家族/0.5"
L.raw(29, lambda y: rf"\weighttable{{{y:.1f}}}{{{WT}}}")
# 五群雷達：名稱（粗）、人數與平均年齡、雷達、當選率
K5 = [(64, "k5Young", "年輕、曾參選", 83, 37, (0, 55.4, 27.7, 0, 79.5, 10.8), "73"),
      (140, "k5First", "首次參選", 120, 41, (100, 60, 26.7, 0, 45, 19.2), "39"),
      (216, "k5Family", "女性政治家族", 124, 45, (12.1, 73.4, 79, 4, 15.3, 83.1), "83"),
      (292, "k5Fifties", "50 多歲、曾參選", 127, 53, (0, 70.9, 22, 0.8, 0, 11.8), "67"),
      (368, "k5Senior", "60 歲以上", 140, 66, (10, 45, 34.3, 100, 0, 10.7), "59")]
ALL = (25.1, 60.9, 38.6, 24.6, 23.4, 27.8)


def radar_block(y):
    out = [rf"\draw[k5Family,line width=.8mm,fill=k5Family!7,rounded corners=3mm] (179,{y:.1f}) rectangle (253,{y + 124:.1f});"]
    for cx, col, name, n, age, v, win in K5:
        big = col == "k5Family"
        out.append(rf"\midtext{{{cx}}}{{{y + 8:.1f}}}{{\hei\fs{{20}}{{23}}\bfseries\color{{{col}!75!black}} {name}}}")
        out.append(rf"\midtext{{{cx}}}{{{y + 16.5:.1f}}}{{\hei\fs{{17.5}}{{20}} {n} 人，平均 {age} 歲}}")
        out.append(rf"\begin{{scope}}[shift={{({cx},{y + 58:.1f})}}]")
        out.append(r"\radargrid")
        out.append(rf"\radarpath{{{col},fill={col}!27,line width=.95mm}}" + "".join(f"{{{a}}}" for a in v))
        out.append(r"\radarpath{ink!75,line width=.45mm,dash pattern=on 1.3mm off 1mm}" + "".join(f"{{{a}}}" for a in ALL))
        out.append(r"\end{scope}")
        out.append(rf"\midtext{{{cx}}}{{{y + 101:.1f}}}{{\hei\fs{{{27 if big else 22}}}{{30}}\bfseries\color{{{col}!75!black}} 當選率 {win}\%}}")
    out.append(rf"\node[anchor=center,fill=k5Family!85!black,text=white,inner xsep=2mm,inner ysep=1mm] at (216,{y + 112:.1f}) {{\hei\fs{{17}}{{19}}\bfseries 五群最高}};")
    return "\n".join(out)


L.raw(126, radar_block)
L.cap(r"圖 1　五群背景輪廓", r"色塊為群內比例、虛線為六都全體（每圈 25 個百分點）。女性政治家族群當選率 \accentdata{groupPink}{83\%} 最高，但現任比例也最高（73\%），需先控制現任與家族。", gap=0)
L.end()

# ---- ③ 控制後女性仍具優勢
L.panel("③ 控制現任、政黨、年齡與家族後，女性仍具當選優勢")
L.sub("條件都控制之後，女性的當選機率仍多約 7 個百分點", right="樣本：六都 2026 議員候選人")
L.plot("v3_fig2c_ladder3")
L.cap(r"圖 2　逐步加入控制變數", r"當選率＝當選人數 ÷ 候選人數（女性 72.6\%，男性 57.1\%）；第一列為兩者之差，其餘各列為條件相同的男女候選人之間的當選機率差距。加入政治家族、首次參選與學歷後，女性仍多 \accentdata{groupPink}{6.9} 個百分點（\(p=.045\)）。", gap=0)
L.end()

# ---- ④ 年輕女性的優勢
L.panel("④ 女性當中，越年輕優勢越大")
L.y -= 2
_y4 = L.y
L.plot("v3_fig3c_age_curve", w=TW, gap=5)
# 樣本標籤放在圖的右上角（與圖頂端的縱軸說明同一行）；畫在圖之後，免得被圖的白底蓋住
OUT.append(rf"\node[anchor=north east,inner sep=0pt,text=ruleblue] at ({LT + TW},{_y4 + 1:.1f}) {{\hei\fs{{{LABEL}}}{{{LABEL + 3}}}\bfseries 樣本：六都 2026 議員候選人（605 人）}};")
L.cap(r"圖 3　女性當選優勢隨年齡的變化", r"縱軸為同年齡的女性與男性候選人之間的當選機率差距，在相同選區、現任、政黨下比較。女性的優勢\textbf{越年輕越大}（每老 10 歲少 5.0 個百分點）；這個斜率只達 10\% 的邊際顯著（\(p=.098\)），宜視為趨勢。接著比較各年齡層女性的政見（⑤）。", gap=0)
L.end()

# ---- ⑤ 各年齡層女性的政見（表）
# 數值依 finding/council_policy_gender_age_20261224.ipynb 的定義計算（六都議員候選人 592 人）；與 v3 相同
ROWS5 = [("女性較常提", None), ("性平（女性、婦女、性別等）", (16.4, 22.5, 9.4, 5.2)), ("生育育兒", (81.8, 82.5, 67.9, 63.7)),
         ("凍卵", (9.1, 10.0, 1.9, 1.4)), ("男性較常提", None), ("里長、志工、義警消", (1.8, 4.2, 5.7, 11.5)),
         ("觀光", (25.5, 35.8, 32.1, 38.7)), ("水利防洪", (27.3, 45.8, 52.8, 45.1))]
CX = [178, 243, 308, 373]
RS = 10.2                                  # 列高（v3：9.4）
T_FS = 19                                  # 表內字級（v3：16–17）


def table5(y0):
    T = [rf"\fill[pale] (26,{y0}) rectangle (405,{y0 + 11.5});",
         rf"\node[anchor=west,inner sep=0pt,text=navy] at (29,{y0 + 5.75}) {{\hei\fs{{{T_FS + 1}}}{{{T_FS + 4}}}\bfseries 各年齡女性與男性全體：政見中提到下列議題的比例}};",
         rf"\node[anchor=east,inner sep=0pt,text=ruleblue] at (402,{y0 + 5.75}) {{\hei\fs{{{T_FS - 1}}}{{{T_FS + 2}}}\bfseries 樣本：六都 2026 議員候選人}};",
         rf"\fill[k5Family!18,rounded corners=1.5mm] (146,{y0 + 13.5}) rectangle (275,{y0 + 22.5});",
         rf"\node[text=k5Family!60!black] at (210.5,{y0 + 18}) {{\hei\fs{{{T_FS - 1}}}{{{T_FS + 2}}}\bfseries 未滿 60 歲女性：彼此相近}};",
         rf"\fill[groupBlue!14,rounded corners=1.5mm] (276,{y0 + 13.5}) rectangle (405,{y0 + 22.5});",
         rf"\node[text=groupBlue!80!black] at (340.5,{y0 + 18}) {{\hei\fs{{{T_FS - 1}}}{{{T_FS + 2}}}\bfseries 60 歲以上女性 ≈ 男性全體}};"]
    for cx, lab, col in zip(CX, ["女性 未滿 40 歲", "女性 40–59 歲", "女性 60 歲以上", "男性全體"],
                            ["k5Family!70!black", "k5Family!70!black", "groupBlue!80!black", "groupBlue!80!black"]):
        T.append(rf"\node[text={col}] at ({cx},{y0 + 29}) {{\hei\fs{{{T_FS - 1}}}{{{T_FS + 2}}}\bfseries {lab}}};")
    T.append(rf"\draw[ruleblue,line width=.4mm] (26,{y0 + 35})--(405,{y0 + 35});")
    y = y0 + 41
    for lab, vals in ROWS5:
        if vals is None:
            c = "k5Family!70!black" if lab.startswith("女") else "groupBlue!80!black"
            T.append(rf"\node[anchor=west,inner sep=0pt,text={c}] at (27,{y:.1f}) {{\hei\fs{{{T_FS}}}{{{T_FS + 3}}}\bfseries {lab}}};")
            T.append(rf"\draw[hair,line width=.3mm] (26,{y + 4.8:.1f})--(405,{y + 4.8:.1f});")
        else:
            T.append(rf"\node[anchor=west,inner sep=0pt,text=ink] at (29,{y:.1f}) {{\hei\fs{{{T_FS}}}{{{T_FS + 3}}}{lab}}};")
            mx = max(vals)
            for k, (cx, v) in enumerate(zip(CX, vals)):
                base = "k5Family" if k < 2 else "groupBlue"
                T.append(rf"\fill[{base}!{int(8 + 42 * v / mx)}] ({cx - 31.5},{y - 4.8:.1f}) rectangle ++(63,9.6);")
                bold = r"\bfseries " if v == mx else ""
                T.append(rf"\node[text=ink] at ({cx},{y:.1f}) {{\hei\fs{{{T_FS + 1}}}{{{T_FS + 4}}}{bold}{v:.1f}\%}};")
        y += RS
    T.append(rf"\node[anchor=west,inner sep=0pt,text=ruleblue] at (29,{y:.1f}) {{\hei\fs{{{T_FS - 2}}}{{{T_FS + 1}}}人數}};")
    for cx, n in zip(CX, [55, 120, 53, 364]):
        T.append(rf"\node[text=ruleblue] at ({cx},{y:.1f}) {{\hei\fs{{{T_FS - 2}}}{{{T_FS + 1}}}{n}}};")
    T.append(rf"\draw[ruleblue,line width=.4mm] (26,{y + 5:.1f})--(405,{y + 5:.1f});")
    T.append(rf"\draw[white,line width=1.2mm] (275.5,{y0 + 23.5})--(275.5,{y - 5:.1f});")
    return "\n".join(T)


T5_H = 41 + RS * (len(ROWS5) + 1) - RS + 5 + 3     # 表的總高（含底線與間距）

# =============================================================== 右欄
R = Col(RX, RT)


def section5(c):
    c.panel("⑤ 各年齡層女性的政見有何不同？")
    c.raw(T5_H, table5)
    c.cap(r"圖 4　政見議題依年齡與性別", r"「提到」＝至少一條政見屬於該議題（性平、凍卵、里長志工依關鍵字判定）。未滿 60 歲女性彼此相近、與男性差距大；\textbf{60 歲以上女性則與男性全體相近}。色深＝比例較高。", gap=0)
    c.end()


def section6(c):
    c.panel("⑥ 女性的當選優勢從何而來？")
    c.para(r"以下依序檢驗四個可能的解釋。H1–H3 比較\textbf{全體女性}與男性；H4 再聚焦優勢最大的\textbf{年輕女性}。皆為描述性關聯，不是因果推論。", gap=0)

    # H1
    c.sub("H1　條件篩選：女性挑戰者的條件比較好？", right="樣本：六都 2026 非現任候選人")
    c.para(r"\textbf{為什麼只看非現任？}現任者當選率 88.9\%，非現任只有 35.1\%：現任身分幾乎決定勝負，會蓋過其他條件的差異。在非現任者中，女性當選率 \accentdata{groupPink}{46.5\%}，男性 29.2\%。")
    y0 = c.y
    hl = c.plot("v3_fig4_h3_newcomers", w=200)
    c.y = y0 + 1
    hr = c.para(r"學歷、首次參選比例、年齡分布，男女挑戰者都差不多；前次得票也沒有比較好。唯一明顯較高的是\textbf{政治家族比例}（女 29\% 對 男 16\%，見圖中最上列）；但如 ③ 所示，控制家族後女性仍多 6.9 個百分點。", w=171, x=c.tx + 208, gap=5)
    hr += c.cap(r"判斷：不支持", r"控制學歷、經驗、前次得票後，女性係數幾乎不變；人脈、口才等看不到的條件無法排除。", w=171, x=c.tx + 208, gap=0)
    c.y = y0 + max(hl, hr + 1)
    c.div()

    # H2
    c.sub("H2　區隔效果：同區女性越少，女性優勢越大（全國成立，六都不明顯）")
    c.para(r"\textbf{區隔效果}指的是：同一選區的女性候選人很少時，「女性」本身就是讓選民注意、記住候選人的鮮明標記；同區女性越多，這個區隔越弱，女性優勢也可能隨之縮小。", gap=8)          # 圖與上方文字留空
    c.plot("v4_h2_distinct", gap=3)
    OUT.append(rf"\node[anchor=north west,inner sep=0pt,text=ruleblue] at ({c.tx},{c.y:.1f}) {{\hei\fs{{{LABEL - 1}}}{{{LABEL + 2}}}\bfseries 樣本：(a) 全國與六都 2018–2026 議員候選人}};")
    OUT.append(rf"\node[anchor=north east,inner sep=0pt,text=ruleblue] at ({c.tx + TW},{c.y:.1f}) {{\hei\fs{{{LABEL - 1}}}{{{LABEL + 2}}}\bfseries 樣本：(b) 全國與六都 2022、2026 區域選區的國民黨與民進黨非現任者}};")
    c.y += 13                    # 圖與下方文字留空
    c.cap(r"判斷：全國支持，六都不明顯", r"(a) 全國：同區其他候選人中女性越多，女性優勢越小（\(p=.019\)）；六都則沒有明顯關係（\(p=.75\)）。深色長條＝95\% 信賴區間不含 0，淺色＝含 0；長條下方為各女性比例區間的選區×屆別數（橘＝全國、紫＝六都）。(b) 全國首次改派的女性當選率 83\%，高於再派女性（74\%）與男性新人（58\%）；六都兩者相同（73\%）。", gap=3)
    c.para(r"\textbf{上屆該黨在此區只派男性、本屆首次改派女性}的情形，六都共 \accentdata{groupPink}{10 個選區×屆別、11 位女性}：8 人當選（73\%），2 人拿下選區第一。以下是這 2 位第一名所在選區的兩屆結果（藍＝男性、粉紅＝女性）：", gap=3)

    def card(title, rows):
        def code(y):
            out = [rf"\draw[hair,line width=.5mm,fill=pale,rounded corners=2.5mm] ({c.tx},{y:.1f}) rectangle ++(379,31);",
                   rf"\node[anchor=west,inner sep=0pt,text=navy] at ({c.tx + 5},{y + 15.5:.1f}) {{\hei\fs{{20}}{{23}}\bfseries {title}}};"]
            for k, (yr, ppl) in enumerate(rows):
                yy = y + 8.5 + k * 14
                out.append(rf"\node[anchor=west,inner sep=0pt] at ({c.tx + 97},{yy:.1f}) {{\hei\fs{{19}}{{22}}\bfseries {yr}}};")
                x = c.tx + 118
                for sx, lab, won in ppl:
                    col = "groupPink" if sx == "女" else "groupBlue"
                    out.append(rf"\fill[{col}] ({x + 3.5},{yy:.1f}) circle[radius=3.7mm]; \node[text=white,font=\hei\fs{{15}}{{16}}\bfseries] at ({x + 3.5},{yy:.1f}) {{{sx}}};")
                    tcol = "groupPink!80!black" if sx == "女" else ("ink" if won else "ruleblue")
                    res = r"\bfseries 當選" if won else "落選"
                    out.append(rf"\node[anchor=west,inner sep=0pt,text={tcol}] at ({x + 9},{yy:.1f}) {{\hei\fs{{18}}{{21}} {lab}\ {res}}};")
                    x += 88
            return "\n".join(out)
        c.raw(34, code)

    card(r"臺中市第 5 選舉區｜民進黨", [("2022", [("男", "第 1 名", True), ("男", "第 2 名", True), ("男", "第 8 名", False)]),
                                     ("2026", [("女", r"\bfseries 陳映辰\ 第 1 名", True), ("男", "第 3 名", True), ("男", "第 6 名", True)])])
    card(r"臺南市第 5 選舉區｜國民黨", [("2022", [("男", "第 1 名", True), ("男", "第 7 名", False)]),
                                     ("2026", [("女", r"\bfseries 李佳蓉\ 第 1 名", True), ("男", "第 7 名", False)])])
    c.y -= 1
    c.div()

    # H3
    c.sub("H3　個人品牌：女性比較會經營社群嗎？", right="樣本：六都 2026 有 IG 貼文的候選人")
    y0 = c.y
    hl = c.plot("v4_h3_brand", w=172)
    c.y = y0 + 1
    hr = c.para(r"我們從\textbf{經營社群}的角度檢驗女性是否較會經營個人品牌。女性每人發文數與男性差不多（中位數 44 對 47 篇），發文天數與內容類型也沒有差異；但每篇得到的按讚較多（26 對 18）。控制選區、現任、政黨與年齡後，女性的按讚約多 \accentdata{groupPink}{71\%}（\(p=.001\)）。", w=199, x=c.tx + 180, gap=0)
    c.y = y0 + max(hl, hr + 1) + 2
    c.cap(r"判斷：方向一致，因果不明", r"女性不是「做得比較多」，而是「得到比較多回應」；按讚多也可能反映候選人原本的知名度。", gap=0)
    c.div()

    # H4
    c.sub("H4　年輕女性形象：整體形象，還是五官？", right="樣本：六都 2026 議員候選人的公報大頭照")
    c.para(r"我們用兩種方式評估形象：\textbf{①} AI 模型 \textbf{Claude} 看公報大頭照，評\textbf{能力好、吸引力、親和力}三項印象（1–7 分，兩輪獨立評分，相關 0.82–0.87）；\textbf{②} \textbf{Google MediaPipe} 量測 15 項五官比例（臉型、眼睛大小、左右對稱、嘴角上揚等）。", gap=7)          # 圖與上方文字留空
    c.plot("v4_h5_appearance", gap=6)
    c.cap(r"判斷：整體印象，而非五官比例", r"(a) 未滿 40 歲女性的吸引力與親和力明顯高於同齡男性，能力好則相近。(b) 所有候選人中，AI 吸引力每高 1 分，當選率高 8.8 個百分點；同選區比較並控制現任、政黨、年齡後，仍高 4.2 個百分點（\(p=.014\)）。但 7 分只有 19 人，當選率（68\%）並未高於 4–6 分。(c) 控制 15 項五官比例後，年輕女性的當選優勢不但沒有消失，還從 +14.3 增至 \accentdata{groupPink}{+17.4} 個百分點。", gap=0)
    c.div()

    # 結論
    c.sub("結論：年輕女性形象鮮明，且具有當選優勢")
    c.para(
           r"控制現任、政黨、年齡與政治家族後，女性仍較容易當選，且\textbf{越年輕優勢越大}（25 歲女性約多 20 個百分點，年齡斜率邊際顯著），年輕女性的政見也最偏向性平、育兒與凍卵；"
           r"這份優勢\textbf{並非來自較好的條件}（H1），選區結構的作用只在全國可見（H2），而是與\textbf{選民的反應}重疊——女性得到較多社群回應（H3），年輕女性的整體形象較具親和力與吸引力，而非五官比例使然（H4）。"
           r"這意味著女性在地方議員選舉中的優勢不只是保障名額或政治家族的延伸，選民對年輕女性可能抱持較正面的評價；在資訊有限的地方選舉中，社群互動與公共形象可能是選民判斷的重要線索。"
           r"不過，議員選舉採複數選區並設有婦女保障名額，結論能否推及立委、縣市長等單一席次選舉仍待檢驗；\textbf{未來方向}是追蹤同一批候選人在不同層級選舉的參選與當選紀錄。",
           gap=3)
    c.cap(r"研究限制", r"本研究結果皆屬描述性關聯，無法據以推論因果；IG 互動指標可能反映候選人既有的知名度，而非社群經營本身的效果；外貌與形象評分來自 AI 模型，可能帶有模型本身的評分偏誤。", gap=3)
    c.cap(r"資料來源", r"中選會 2018–2026 議員得票、2026 選舉公報（含候選人照片）、候選人公開 IG 帳號。", gap=0)
    c.end()


# ⑤ 放哪一欄：放得下就留在左欄（同 v3），否則移到右欄最上方（閱讀順序仍是 ①–④ 左、⑤⑥ 右）
FIVE_IN_RIGHT = False
if FIVE_IN_RIGHT:
    section5(R)
else:
    section5(L)
section6(R)

# 左右欄底部對齊：較短的一欄把最後一個面板拉長
_bot = max(L.y, R.y) - 6
for _c in (L, R):
    if _c.y - 6 < _bot - 0.5 and _bot <= BOTTOM + 0.5:
        _c.stretch_to(_bot)
for name, col in [("左欄", L), ("右欄", R)]:
    print(f"{name}底：{col.y - 8:.1f} mm（上限 {BOTTOM}）" + ("  ← 超出！" if col.y - 8 > BOTTOM + 0.5 else ""))

# =============================================================== TeX 輸出
PRE = r"""% XeLaTeX，從 deliverable/poster 編譯。座標單位 mm。
% 由 build_female_story_poster_big.py 產生；請改 Python 再重新產生，不要直接改這份 .tex。
\documentclass{article}
\usepackage[paperwidth=841mm,paperheight=1189mm,margin=0mm]{geometry}
\usepackage[UTF8,fontset=none]{ctex}
\xeCJKDeclareCharClass{CJK}{"2460 -> "24FF}% ①②③④ 用中文字型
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
\makeatletter
\newcommand{\measure}[1]{\pgfpointdiff{\pgfpointanchor{#1}{south}}{\pgfpointanchor{#1}{north}}\typeout{MEAS #1 \strip@pt\pgf@y}}
\makeatother
\newcommand{\textat}[5]{%
  \node[name=#1,anchor=north west,text=ink,inner sep=0pt,text width=#4mm]
    at (#2,#3) {#5\par};\measure{#1}}
\newcommand{\midtext}[3]{%
  \node[anchor=center,inner sep=0pt,text=ink] at (#1,#2) {#3};}
\newcommand{\accentdata}[2]{{\color{#1!76!black}\bfseries #2}}
\newcommand{\panel}[4]{%
  \draw[ruleblue,line width=.56mm] (#1,#2) rectangle ++(400,#3);
  \node[anchor=north west,fill=royal,inner xsep=8mm,inner ysep=3.4mm,
        minimum height=21mm,text=white] at (#1,#2)
    {\fs{""" + str(PANEL) + r"""}{""" + str(PANEL + 5) + r"""}\bfseries #4};}
\newcommand{\subtitleat}[3]{%
  \node[anchor=west,text=navy,inner sep=0pt] at (#1,#2)
    {\fs{""" + str(SUB) + r"""}{""" + str(SUB + 5) + r"""}\hei\bfseries #3};}
\newcommand{\captionat}[6]{%
  \textat{#1}{#2}{#3}{#4}{\fs{""" + str(CAP) + r"""}{""" + str(CAP_L) + r"""}\hei
    {\color{navy}\bfseries #5}\quad #6}}
\newcommand{\divider}[2]{\draw[hair,line width=.42mm] (#1,#2)--++(379,0);}
\newcommand{\weighttable}[2]{%
  \begin{scope}[shift={(0,#1)},font=\fs{22}{25}\hei]
  \fill[pale] (26,0) rectangle (405,12);
  \foreach \x/\a/\b in {#2}{\midtext{\x}{6}{\bfseries \a}\midtext{\x}{18.5}{\b}}
  \draw[ruleblue,line width=.4mm] (26,25)--(405,25);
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
    \node[inner sep=0pt,font=\hei\fs{15}{17}] at (\ang:31mm) {\topic};}}
\begin{document}
\null
\begin{tikzpicture}[remember picture,overlay,x=1mm,y=-1mm]
\begin{scope}[shift={(current page.north west)}]
\shade[left color=navy,middle color=royal,right color=navy] (16,16) rectangle (825,81);
\draw[white,opacity=.58,line width=.45mm] (19,19) rectangle (822,78);
\midtext{58}{48.5}{\includegraphics[width=50mm]{asset/ntu-emblem.png}}
\midtext{420.5}{33}{\color{white}\fs{54}{62}\bfseries """ + TITLE + r"""}
\midtext{420.5}{53}{\color{white}\fs{34}{40}\bfseries """ + SUBTITLE + r"""}
\midtext{420.5}{70}{\color{white}\fs{23}{28}\bfseries
  張睿庠 \enspace B12303030\qquad 楊喬茵 \enspace B12303061\qquad 許以琳 \enspace B12303131\qquad\qquad
  2026 Fall 資料科學與社會研究\quad 第三組期末專題}
"""
POST = r"""\end{scope}
\end{tikzpicture}
\end{document}
"""
TEX_OUT.write_text(PRE + "\n".join(OUT) + "\n" + POST, encoding="utf-8")
print("wrote", TEX_OUT.name, "（量測高度", "已套用" if MEAS else "尚無，請編譯後再執行一次", "）")
