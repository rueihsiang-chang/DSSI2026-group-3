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


# ---- 左欄 ① 研究問題與分群 --------------------------------------------
panel(LX, 155, 235, "① 分群：誰的當選率最高？")
sub(LT, 193, "六都議員分成五群，女性政治家族群當選率最高")
para(LT, 205, r"我們以年齡、性別、學歷、政黨、參選經驗與政治家族背景，用加權 Gower 距離與 PAM 把六都 594 位議員候選人分成五群（年齡權重最高）。分群只用背景變數，當選與否不參與分群。")
plot(LT, 250, 190, 95, "v3_fig1_k5_winrate")
table(LT + 200, 258, [0, 96, 128, 158], ["群別", "女性", "家族", "現任"], [
    ("groupPink", ["女性政治家族", "79\\%", "83\\%", "73\\%"]),
    ("groupBlue", ["年輕、曾參選", "28\\%", "11\\%", "59\\%"]),
    ("groupTeal", ["50 多歲、曾參選", "22\\%", "12\\%", "64\\%"]),
    ("groupGold", ["60 歲以上", "34\\%", "11\\%", "66\\%"]),
    ("groupOrange", ["首次參選", "27\\%", "19\\%", "1\\%"])])
cap(LT, 352, r"圖 1　五群當選率", r"女性政治家族群 \accentdata{groupPink}{83\%} 當選，首次參選群只有 39\%。黑色短線與右表為現任比例：女性政治家族群也是現任者最多的一群（73\%），所以要先排除現任與家族的影響。")

# ---- 左欄 ② 控制家族、現任與保障名額 -----------------------------------
panel(LX, 400, 315, "② 控制家族、現任與保障名額後呢？")
sub(LT, 438, "條件都控制之後，女性的當選機率仍多約 6 個百分點")
plot(LT, 449, TW, 112, "v3_fig2_family_incumbency")
cap(LT, 565, r"圖 2　原始當選率", r"有沒有政治家族、是不是現任，每一組都是女性較高。")
plot(LT, 584, TW, 101, "v3_fig2b_ladder")
cap(LT, 689, r"圖 3　逐步加入控制變數", r"同選區比較、加入現任、政黨與年齡後，女性仍多 \accentdata{groupPink}{5.8} 個百分點；排除靠保障名額當選的 1 人仍有 5.6；六都再加入政治家族、首次參選、學歷仍有 \accentdata{groupPink}{6.9}（\(p=.045\)）。")

# ---- 左欄 ③ 年輕女性的優勢 ----------------------------------------------
panel(LX, 725, 190, "③ 女性當中，越年輕優勢越大")
plot(LT + 10, 760, 359, 117, "v3_fig3b_age_advantage")
cap(LT, 881, r"圖 4　各年齡層的女性優勢", r"控制現任、政黨與選區後，六都未滿 40 歲的女性多 \accentdata{groupPink}{14.8} 個百分點，60 歲以上消失（−2.5）。優勢集中在非現任者（+12.2），且 2018 年起三屆都存在。")

# ---- 左欄 H3 ------------------------------------------------------------
panel(LX, 925, 248, "H3　女性挑戰者的條件比較好？")
plot(LT, 960, 212, 124, "v3_fig4_h3_newcomers")
para(LT + 220, 962, r"學歷、首次參選比例、年齡分布，男女挑戰者都差不多；前次得票也沒有比較好。", w=159, size=21, lead=27)
para(LT + 220, 1022, r"女性挑戰者的政治家族比例較高（29\% 對 16\%），但加入家族後女性優勢不變。", w=159, size=21, lead=27)
cap(LT, 1092, r"判斷：可觀察的條件上不支持", r"控制學歷、經驗、前次得票後，女性係數幾乎不變。人脈、口才等看不到的條件無法排除。")
para(LT, 1128, r"\textbf{女性挑戰者本身並沒有比較強，所以接著從選區競爭結構與選民反應找原因（右欄）。}", size=22, lead=28)

# ---- 右欄 標題 ----------------------------------------------------------
panel(RX, 155, 1018, "④ 為什麼女性挑戰者比較容易當選？")
para(RT, 186, r"我們依序檢驗候選人本身（H3，左下）、選區競爭結構（H2）、選民反應（H4、H5、外貌）。以下皆為描述性關聯，不是因果推論。", size=22, lead=28)

# H2
sub(RT, 232, "H2　區隔效果：同區女性少，女性比較突出？")
plot(RT, 243, 190, 108, "v3_fig5_h2_female_share")
para(RT + 198, 245, r"同區其他女性越多，女性優勢越小（交互作用 \(p=.019\)）。但削弱優勢的主要是\accentdata{groupPink}{同黨女性}（−0.58，\(p=.020\)），他黨女性幾乎沒有影響。「同區唯一女性」方向正確但不顯著（+6.8，89 人次）。", w=181, size=20, lead=26)
todo(RT + 198, 323, 181, 30, "【待補】符合情境的案例選區 1–2 個")
cap(RT, 357, r"判斷：部分支持", r"機制比較像「同黨支持者在同黨女性之間分票」，單純的辨識度證據較弱。")
div(RT, 383)

# H4
sub(RT, 396, "H4　個人品牌：女性比較會經營社群？")
plot(RT, 407, 180, 109, "v3_fig6_h4_ig_likes")
para(RT + 188, 409, r"女性發文的篇數、天數、內容類型和男性\textbf{沒有差異}，但每篇得到的回應較多：控制發文量後，非現任女性的按讚約為男性的 \accentdata{groupPink}{2.7 倍}。", w=191, size=20, lead=26)
para(RT + 188, 462, r"六都加入按讚數後，女性的得票優勢縮小約六成。", w=191, size=20, lead=26)
cap(RT, 521, r"判斷：方向一致，因果不明", r"按讚多可能是候選人本來就受歡迎的結果，無法推論社群互動轉成了選票。")
div(RT, 547)

# H5
sub(RT, 560, "H5　年輕女性形象：年輕女性呈現了什麼不同？")
para(RT, 572, r"③ 顯示優勢集中在年輕女性。年輕女性的優勢有一半以上和 IG 回應重疊；她們沒有更常用「女力」「母親」等身分詞，但政見內容明顯不同：", size=21, lead=27)
plot(RT, 613, TW, 105, "v3_fig8_h5_policy_age_sex")
cap(RT, 722, r"圖　六都公報政見，依性別與年齡", r"60 歲以下女性的政見偏社福、性平、生育與兒少；60 歲以上女性和男性收斂，改談水利與地方建設。男性各年齡層差異較小。性別×年齡交互作用未達顯著，屬趨勢。")
cap(RT, 767, r"判斷：部分支持", r"年輕女性的優勢與她們不同的政見形象一致，但照顧類用詞本身和得票無關。")
div(RT, 793)

# 外貌
sub(RT, 806, "延伸：外貌與選區特性")
todo(RT, 817, TW, 125, "【待補】外貌分析：評分方法（評分者人數、一致性）、外貌與當選的關係圖；\n是否在 65 歲以上人口比例較高（或學歷較低）的選區更明顯")
div(RT, 952)

# 結論
sub(RT, 966, "結論：女性挑戰者的優勢來自選民反應，而非條件")
verdict(RT, 981, "groupTeal", "不支持", "H3 條件較好", "學歷、經驗、前次得票沒有比較好")
verdict(RT, 994, "groupGold", "部分支持", "H2 區隔效果", "優勢被同黨女性分走")
verdict(RT, 1007, "groupGold", "方向一致", "H4 個人品牌", "IG 回應多，但因果不明")
verdict(RT, 1020, "groupGold", "部分支持", "H5 年輕女性", "優勢隨年齡遞減，政見形象不同")
verdict(RT, 1033, "hair", "待補", "外貌", "分析進行中")
para(RT, 1047, r"\textbf{控制家族、現任與保障名額後，女性仍較容易當選；優勢集中在年輕的女性挑戰者，60 歲以上消失。}", size=22, lead=28)
cap(RT, 1110, r"研究限制", r"全部是關聯，不是因果。政治家族、IG 與主視覺只有六都；IG 互動可能反映原有知名度。年齡分組的個別估計信賴區間寬，2026 單屆的年齡線性趨勢未達顯著。")
cap(RT, 1148, r"資料來源", r"中選會 2018–2026 議員得票、2026 選舉公報與候選人公開 IG 帳號。")

# ---------------------------------------------------------------- TeX 輸出
PRE = r"""% XeLaTeX, two passes from deliverable/poster. All layout coordinates are mm.
% 由 build_female_story_poster.py 產生；請改 Python 再重新產生，不要直接改這份 .tex。
\documentclass{article}
\usepackage[paperwidth=841mm,paperheight=1189mm,margin=0mm]{geometry}
\usepackage[UTF8,fontset=none]{ctex}
\usepackage{tikz,adjustbox,graphicx}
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
  \textat{#1}{#2}{#3}{\fs{20}{25}\hei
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
  \node[anchor=west,inner sep=0pt] at ({#1+135},#2) {\fs{21}{25}\hei #6};}
\begin{document}
\null
\begin{tikzpicture}[remember picture,overlay,x=1mm,y=-1mm]
\begin{scope}[shift={(current page.north west)}]
\shade[left color=navy,middle color=royal,right color=navy] (16,16) rectangle (825,146);
\draw[white,opacity=.58,line width=.45mm] (19,19) rectangle (822,143);
\midtext{78}{81}{\includegraphics[width=74mm]{asset/ntu-emblem.png}}
\midtext{462}{46}{\color{white}\fs{84}{94}\bfseries 為什麼女性議員候選人比較容易當選？}
\midtext{462}{80}{\color{white}\fs{50}{60}\bfseries 2026 六都議員分群、女性當選優勢與四個解釋}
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
        return rf"\todobox{{{x}}}{{{y}}}{{{w}}}{{{h}}}{{{t.replace(chr(10), r'\\')}}}"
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
txt(462, 80, "2026 六都議員分群、女性當選優勢與四個解釋", 50, "white", True, "center", "center")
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
        txt(x + 135, y, r, 21, "ink", False, va="center")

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
