# 由 female_story_figs.py 複製（2026-12-28）：圖內字級放大約 1.15 倍，輸出到 asset/big/；原檔與原圖不動。
"""女性候選人故事線海報（A0 v3 草稿）用圖。

從 deliverable/poster 執行：python female_story_figs.py [資料夾]
資料夾預設為專案的 data/processed；女性分析的資料表若尚未 pull 到本機，
可傳入另存的資料夾。圖以實際 mm 尺寸輸出（300 dpi），字級與海報內文一致。
全部是原始描述統計；迴歸係數只寫在海報說明文字，數字取自
finding/female_council_*_20261222.ipynb。
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "processed"
LOCAL = ROOT / "data" / "processed"
OUT = HERE / "asset" / "big"   # 海報 v4 放大字級版：輸出到 asset/big，不覆蓋原圖

for f in ["C:/Windows/Fonts/msjh.ttc", "C:/Windows/Fonts/msjhbd.ttc"]:
    if Path(f).exists():
        fm.fontManager.addfont(f)
_have = {f.name for f in fm.fontManager.ttflist}
CJK = next((n for n in ["Microsoft JhengHei", "Heiti TC", "PingFang TC", "Noto Sans CJK TC"] if n in _have), "sans-serif")
plt.rcParams.update({
    "font.family": CJK,
    "font.size": 19, "axes.titlesize": 21, "axes.labelsize": 19,
    "xtick.labelsize": 18, "ytick.labelsize": 18, "legend.fontsize": 18,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#5D7795", "axes.linewidth": 1.2,
    "axes.grid": True, "grid.color": "#D5DEE8", "grid.linewidth": 0.9,
    "axes.axisbelow": True, "savefig.dpi": 300, "axes.unicode_minus": False,
})
INK, NAVY, HAIR = "#142131", "#103463", "#B3C3D3"
FEM, MALE = "#AC2367", "#00469F"
K5 = {"年輕、曾參選": "#00469F", "首次參選": "#BB4200", "女性政治家族": "#AC2367",
      "50多歲、曾參選": "#00755F", "60歲以上": "#976500"}
MM = 1 / 25.4


def fig(w_mm, h_mm, **kw):
    return plt.subplots(figsize=(w_mm * MM, h_mm * MM), **kw)


# 2026-12-28：海報同層級文字一致——每張圖以 1:1 放上海報，字級即印出大小
FS_TITLE, FS_LABEL, FS_TICK, FS_VALUE, FS_NOTE = 21, 19, 18, 17, 16


def save(f, name, target_mm=None, **tl):
    """target_mm：海報上的放置寬度。裁邊後的寬度若不同，調整圖寬重排，直到等於 target_mm。"""
    if target_mm:
        import io
        from PIL import Image as _Im
        for _ in range(6):
            if tl:
                f.tight_layout(**tl)
            buf = io.BytesIO()
            f.savefig(buf, format="png", bbox_inches="tight", pad_inches=0.05, dpi=100)
            w_mm = _Im.open(buf).width / 100 * 25.4
            if abs(w_mm - target_mm) < 0.3:
                break
            W, H = f.get_size_inches()
            f.set_size_inches(W + (target_mm - w_mm) / 25.4, H)
    f.savefig(OUT / f"{name}.png", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(f)
    print("saved", name)


six = pd.read_csv(DATA / "council_votes_2026_six_city_g1g6_20261221.csv")
nat = pd.read_csv(DATA / "council_votes_2026_national_20261221.csv")
pan = pd.read_csv(DATA / "council_votes_panel_2018_2026_20261222.csv")
stg = pd.read_csv(DATA / "council_strategy_2026_20261222.csv", low_memory=False)
for d in (six, nat, pan, stg):
    d["female"] = (d["sex"] == "女").astype(int)
    d["inc"] = d["is_incumbent"].astype(str).str.lower().isin(["true", "1", "1.0"]).astype(int)

# ---------- v3_fig1：五群當選率與現任比例 ----------
g = six.dropna(subset=["cluster_k5_label"]).groupby("cluster_k5_label").agg(
    n=("elected", "size"), win=("elected", "mean"), inc=("inc", "mean")).sort_values("win")
f, ax = fig(185, 105)
y = np.arange(len(g))
ax.barh(y, g.win * 100, color=[K5[k] for k in g.index], height=0.62)
ax.scatter(g.inc * 100, y, marker="|", s=900, color=INK, linewidths=3, zorder=3)
for i, (k, r) in enumerate(g.iterrows()):
    ax.text(r.win * 100 + 1.5, i, f"{r.win*100:.0f}%", va="center", fontsize=22, color=K5[k], fontweight="bold")
ax.set_yticks(y, [f"{k}（{int(r.n)}）" for k, r in g.iterrows()])
ax.set_xlim(0, 100); ax.set_xlabel("當選率（%）；黑色短線＝該群現任比例"); ax.grid(axis="y", visible=False)
save(f, "v3_fig1_k5_winrate")

# ---------- v3_fig2：家族 × 性別、現任 × 性別 ----------
f, axs = fig(379, 100, ncols=2)
fam = six.dropna(subset=["G6_political_family"]).groupby(["G6_political_family", "female"]).elected.agg(["mean", "size"])
nat2 = nat.groupby(["inc", "female"]).elected.agg(["mean", "size"])
for ax, tab, labels, title in [
        (axs[0], fam, ["無政治家族", "有政治家族"], "六都：政治家族 × 性別"),
        (axs[1], nat2, ["非現任", "現任"], "全國：是否現任 × 性別")]:
    x = np.arange(2)
    for j, (sex, col, off) in enumerate([(0, MALE, -0.19), (1, FEM, 0.19)]):
        vals = [tab.loc[(k, sex), "mean"] * 100 for k in (0, 1)]
        ns = [int(tab.loc[(k, sex), "size"]) for k in (0, 1)]
        ax.bar(x + off, vals, width=0.36, color=col, label="男" if sex == 0 else "女")
        for xi, v, nn in zip(x + off, vals, ns):
            ax.text(xi, v + 1.5, f"{v:.0f}%", ha="center", fontsize=20.5, color=col, fontweight="bold")
            ax.text(xi, 3, f"n={nn}", ha="center", fontsize=16, color="white")
    ax.set_xticks(x, labels); ax.set_ylim(0, 105); ax.set_title(title, color=NAVY, fontweight="bold")
    ax.grid(axis="x", visible=False)
axs[0].set_ylabel("當選率（%）"); axs[1].legend(frameon=False, loc="upper left", ncol=2)
save(f, "v3_fig2_family_incumbency")

# ---------- v3_fig3：三屆女性減男性當選率差距 ----------
rows = []
for yr, d in pan.groupby("year"):
    r = {"year": yr}
    for lab, dd in [("全體", d), ("非現任", d[d.inc == 0]), ("現任", d[d.inc == 1])]:
        m = dd.groupby("female").elected.mean()
        r[lab] = (m.get(1, np.nan) - m.get(0, np.nan)) * 100
    rows.append(r)
tr = pd.DataFrame(rows)
f, ax = fig(185, 100)
for lab, col, ls, dy, va in [("非現任", FEM, "-", 0.9, "bottom"), ("全體", NAVY, "-", -0.9, "top"), ("現任", "#5D7795", "--", 0.9, "bottom")]:
    ax.plot(tr.year, tr[lab], ls, color=col, lw=3.5, marker="o", ms=10, label=lab)
    for xx, yy in zip(tr.year, tr[lab]):
        ax.text(xx, yy + dy, f"{yy:+.1f}", ha="center", va=va, fontsize=18.5, color=col)
ax.axhline(0, color=INK, lw=1.2)
ax.set_xticks(tr.year); ax.set_ylabel("女性減男性（百分點）"); ax.set_xlim(2016.5, 2027.5); ax.set_ylim(-1, 19)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=3, fontsize=18.5); ax.grid(axis="x", visible=False)
save(f, "v3_fig3_gap_by_year")

# ---------- v3_fig4（H3）：非現任新人的條件 ----------
ch = six[(six.inc == 0) & six.has_g1g6.astype(bool)].copy()
ch["grad"] = ch.G3_education_level.astype(str).str.contains("研究所|碩士|博士").astype(int)
ch["first"] = ch.G5_first_time_any_elected_office
ch["fam"] = ch.G6_political_family
ch["young"] = (ch.G1_age_2026_minus_birth_year < 40).astype(int)
items = [("研究所學歷", "grad"), ("首次參選", "first"), ("政治家族", "fam"), ("未滿 40 歲", "young")]
f, ax = fig(185, 95)
for i, (lab, c) in enumerate(items):
    m = ch.groupby("female")[c].mean() * 100
    ax.plot([m[0], m[1]], [i, i], color=HAIR, lw=6, zorder=1)
    ax.scatter(m[0], i, s=260, color=MALE, zorder=2, label="男" if i == 0 else None)
    ax.scatter(m[1], i, s=260, color=FEM, zorder=2, label="女" if i == 0 else None)
    lo_is_m = m[0] <= m[1]
    for v, col, left in [(m[0], MALE, lo_is_m), (m[1], FEM, not lo_is_m)]:
        ax.text(v + (-2.5 if left else 2.5), i, f"{v:.0f}%", ha="right" if left else "left", va="center", fontsize=FS_VALUE, color=col, fontweight="bold")
ax.set_yticks(range(len(items)), [l for l, _ in items]); ax.set_ylim(-0.6, len(items) - 0.2)
ax.set_xlim(0, 100); ax.set_xlabel(f"非現任候選人中的比例（%）；女 {int(ch.female.sum())}、男 {int((1-ch.female).sum())} 人")
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2); ax.grid(axis="y", visible=False)
save(f, "v3_fig4_h3_newcomers", target_mm=200)

# ---------- v3_fig5（H2）：同區其他女性比例與女性優勢 ----------
d = nat.copy()
grp = d.groupby("electoral_district")
d["n_other"] = grp.cand_no.transform("size") - 1
d["f_other"] = (grp.female.transform("sum") - d.female) / d.n_other.replace(0, np.nan)
d["bin"] = pd.cut(d.f_other, [-0.01, 0.2, 0.4, 1.0], labels=["20% 以下", "20–40%", "40% 以上"])
gap = []
for b, dd in d[d.inc == 0].groupby("bin", observed=True):
    m = dd.groupby("female").elected.agg(["mean", "size"])
    gap.append((b, (m.loc[1, "mean"] - m.loc[0, "mean"]) * 100, int(m.loc[1, "size"]), int(m.loc[0, "size"])))
f, ax = fig(185, 95)
x = np.arange(len(gap))
ax.bar(x, [g_[1] for g_ in gap], color=[FEM, "#C85A8E", "#E3A3C2"], width=0.6)
for xi, (b, v, nf, nm) in zip(x, gap):
    ax.text(xi, v + (1 if v >= 0 else -3), f"{v:+.1f}", ha="center", fontsize=22, color=FEM, fontweight="bold")
    ax.text(xi, -6.5, f"女{nf}／男{nm}", ha="center", fontsize=16, color=INK)
ax.axhline(0, color=INK, lw=1.2)
ax.set_xticks(x, [g_[0] for g_ in gap]); ax.set_xlabel("同選區其他候選人中的女性比例")
ax.set_ylabel("女減男（百分點）"); ax.set_ylim(-9, max(g_[1] for g_ in gap) + 6); ax.grid(axis="x", visible=False)
save(f, "v3_fig5_h2_female_share")

# ---------- v3_fig6（H4）：IG 每篇按讚中位數 ----------
ig = stg[(stg.is_six_city.astype(bool)) & stg.ig_likes_median.notna()]
t = ig.groupby(["inc", "female"]).ig_likes_median.agg(["median", "size"])
f, ax = fig(185, 95)
x = np.arange(2)
for sex, col, off in [(0, MALE, -0.19), (1, FEM, 0.19)]:
    vals = [t.loc[(k, sex), "median"] for k in (0, 1)]
    ns = [int(t.loc[(k, sex), "size"]) for k in (0, 1)]
    ax.bar(x + off, vals, width=0.36, color=col, label="男" if sex == 0 else "女")
    for xi, v, nn in zip(x + off, vals, ns):
        ax.text(xi, v * 1.03 + 1, f"{v:.0f}", ha="center", fontsize=20.5, color=col, fontweight="bold")
        ax.text(xi, 1.5, f"n={nn}", ha="center", fontsize=16, color="white")
ax.set_xticks(x, ["非現任", "現任"]); ax.set_ylabel("每篇按讚（中位數）")
ax.set_ylim(0, t["median"].max() * 1.22)
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2); ax.grid(axis="x", visible=False)
save(f, "v3_fig6_h4_ig_likes")

# ---------- v3_fig7（H5）：年齡 × 性別當選率（全國） ----------
nat["ag"] = pd.cut(nat.age_2026, [0, 39, 49, 59, 120], labels=["未滿 40", "40–49", "50–59", "60+"])
t = nat.groupby(["ag", "female"], observed=True).elected.agg(["mean", "size"])
f, ax = fig(185, 95)
x = np.arange(4)
for sex, col, off in [(0, MALE, -0.19), (1, FEM, 0.19)]:
    vals = [t.loc[(a, sex), "mean"] * 100 for a in t.index.levels[0]]
    ax.bar(x + off, vals, width=0.36, color=col, label="男" if sex == 0 else "女")
for xi, a in zip(x, t.index.levels[0]):
    gp = (t.loc[(a, 1), "mean"] - t.loc[(a, 0), "mean"]) * 100
    ax.text(xi, 92, f"女減男 {gp:+.0f}", ha="center", fontsize=18.5, color=FEM, fontweight="bold")
ax.set_xticks(x, list(t.index.levels[0])); ax.set_ylim(0, 105); ax.set_ylabel("當選率（%）")
ax.set_xlabel("年齡（全國議員候選人）"); ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
ax.grid(axis="x", visible=False)
save(f, "v3_fig7_h5_age")

# ---------- v3_fig8（H5）：性別 × 年齡的政見差異（六都公報） ----------
pol = pd.read_csv(LOCAL / "bulletin_policy_B_final_2026" / "02_全臺縣市首長與議員_政見.csv", low_memory=False)
pol = pol[(pol.record_type == "政見列點") & (pol.office_type == "直轄市議員")].assign(w=lambda q: q.B_weight.fillna(1))
g16 = pd.read_csv(LOCAL / "six_city_council_g1_g6_20261210.csv")[["candidate_key", "G1_age_2026_minus_birth_year", "G2_sex"]]
main = pol.pivot_table(index="candidate_key", columns="B_main_topic", values="w", aggfunc="sum", fill_value=0)
main = main.div(main.sum(1), axis=0)
sub = pol.pivot_table(index="candidate_key", columns="B_subtopic", values="w", aggfunc="sum", fill_value=0)
txt = pol.groupby("candidate_key").point_text.apply(lambda s: " ".join(s.astype(str)))
cand = pd.DataFrame({
    "社福占比": main["社福"] * 100,
    "提到性平": txt.str.contains("女性|婦女|性別|月經|生理用品").astype(int) * 100,
    "提到生育育兒": (sub["生育與育兒福利"] > 0).astype(int) * 100,
    "提到兒少保護": (sub["兒少保護"] > 0).astype(int) * 100,
    "提到水利防洪": (sub["水利、防洪與環境品質"] > 0).astype(int) * 100,
    "提到地方建設": (sub["地方建設與社區服務"] > 0).astype(int) * 100,
}).join(g16.set_index("candidate_key"), how="inner")
cand["ag"] = pd.cut(cand.G1_age_2026_minus_birth_year, [0, 39, 59, 120], labels=["未滿 40", "40–59", "60+"])
cols = ["社福占比", "提到性平", "提到生育育兒", "提到兒少保護", "提到水利防洪", "提到地方建設"]
fem = cand[cand.G2_sex == "女"].groupby("ag", observed=True)[cols].mean()
mal = cand[cand.G2_sex == "男"].groupby("ag", observed=True)[cols].mean()
f, axs = fig(379, 92, ncols=len(cols), sharey=False)
for ax, c in zip(axs, cols):
    xx = np.arange(3)
    ax.plot(xx, mal[c].values, "-o", color=MALE, lw=3, ms=9, label="男")
    ax.plot(xx, fem[c].values, "-o", color=FEM, lw=3, ms=9, label="女")
    ax.set_title(c, fontsize=22, color=NAVY, fontweight="bold")
    ax.set_xticks(xx, ["<40", "40–59", "60+"], fontsize=17); ax.tick_params(axis="y", labelsize=16)
    lo, hi = min(fem[c].min(), mal[c].min()), max(fem[c].max(), mal[c].max())
    pad = (hi - lo) * 0.35 + 1
    ax.set_ylim(max(0, lo - pad), hi + pad); ax.grid(axis="x", visible=False)
axs[0].set_ylabel("%"); axs[0].legend(frameon=False, fontsize=17, loc="lower left")
f.subplots_adjust(wspace=0.45)
save(f, "v3_fig8_h5_policy_age_sex")
print(f"N policy sample: 女 {int((cand.G2_sex=='女').sum())}、男 {int((cand.G2_sex=='男').sum())}")

# ======================================================================
# 迴歸版圖（2026-12-24 新增）：控制條件後的女性優勢
# 線性機率模型，選區固定效果，標準誤以選區叢集；全部是描述性關聯。
# ======================================================================
import statsmodels.formula.api as smf


def tob(s):
    return s.astype(str).str.lower().isin(["true", "1", "1.0"]).astype(int)


def prep(d):
    d = d.copy()
    d["female"] = (d.sex == "女").astype(int); d["inc"] = tob(d.is_incumbent); d["elected"] = tob(d.elected)
    d["quota"] = tob(d.quota_elected.fillna(False))
    d["party"] = np.where(d.party_name.isin(["中國國民黨", "民主進步黨", "台灣民眾黨"]), d.party_name, "其他／無黨")
    d["agegrp"] = pd.cut(d.age_2026, [0, 39, 49, 59, 120], labels=["未滿 40", "40–49", "50–59", "60+"])
    d["elected_noquota"] = np.where(d.quota == 1, 0, d.elected)
    return d


def ols(f, d, cols=()):
    d = d.dropna(subset=list(cols))
    return smf.ols(f, data=d).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d.electoral_district)[0]}), len(d)


sixr, natr = prep(six), prep(nat)
FE = " + C(electoral_district)"
BASE = "inc + C(party) + C(agegrp)"
FAM = "G6_political_family + G5_first_time_any_elected_office + C(G3_education_level)"
FAMC = ("G6_political_family", "G5_first_time_any_elected_office", "G3_education_level")
steps = [("原始差距", "elected ~ female", natr, ()),
         ("＋同選區互相比較", "elected ~ female" + FE, natr, ()),
         ("＋是否現任", "elected ~ female + inc" + FE, natr, ()),
         ("＋政黨、年齡", "elected ~ female + " + BASE + FE, natr, ()),
         ("＋排除保障名額當選", "elected_noquota ~ female + " + BASE + FE, natr, ()),
         ("＋政治家族、首次參選、學歷", "elected ~ female + " + BASE + " + " + FAM + FE, sixr, FAMC)]
lad = []
for lab, f, d, c in steps:
    r, n = ols(f, d, c)
    lad.append((lab, r.params["female"] * 100, r.bse["female"] * 100, r.pvalues["female"], n))
lad = pd.DataFrame(lad, columns=["label", "b", "se", "p", "n"])
lad.to_csv(OUT / "v3_fig2b_ladder.csv", index=False)
print(lad.round(3).to_string())

f, ax = fig(379, 112)
y = np.arange(len(lad))[::-1]
for yi, (_, r) in zip(y, lad.iterrows()):
    col = FEM if r.label != "原始差距" else "#5D7795"
    ax.plot([r.b - 1.96 * r.se, r.b + 1.96 * r.se], [yi, yi], color=col, lw=4, solid_capstyle="round")
    ax.scatter(r.b, yi, s=230, color=col, zorder=3)
    star = "***" if r.p < .01 else "**" if r.p < .05 else "*" if r.p < .1 else ""
    ax.text(r.b + 1.96 * r.se + 0.6, yi, f"{r.b:+.1f}{star}", va="center", fontsize=20.5, color=col, fontweight="bold")
ax.axvline(0, color=INK, lw=1.4)
ax.set_yticks(y, [("六都｜" if "家族" in l else "全國｜") + l for l in lad.label])
ax.set_xlabel("女性比男性多的當選機率（百分點，95% 信賴區間）")
ax.set_xlim(-2, 22); ax.grid(axis="y", visible=False)
save(f, "v3_fig2b_ladder")

rows = []
for nm, d in [("六都", sixr), ("全國", natr)]:
    r, _ = ols("elected ~ female:C(agegrp) + C(agegrp) + inc + C(party)" + FE, d)
    for g in d.agegrp.cat.categories:
        k = f"female:C(agegrp)[{g}]"
        rows.append((nm, g, r.params[k] * 100, r.bse[k] * 100, r.pvalues[k], int(((d.agegrp == g) & (d.female == 1)).sum())))
ah = pd.DataFrame(rows, columns=["scope", "agegrp", "b", "se", "p", "n_female"])
ah.to_csv(OUT / "v3_fig3b_age_advantage.csv", index=False)
print(ah.round(3).to_string())

f, ax = fig(379, 108)
xs = np.arange(4)
for nm, col, off in [("六都", FEM, -0.15), ("全國", NAVY, 0.15)]:
    q = ah[ah.scope == nm]
    ax.errorbar(xs + off, q.b, yerr=1.96 * q.se, fmt="o-", color=col, lw=3, ms=13, capsize=7, elinewidth=2.5, label=nm)
    for xi, (_, r) in zip(xs + off, q.iterrows()):
        star = "**" if r.p < .05 else "*" if r.p < .1 else ""
        ax.text(xi + (-0.06 if nm == "六都" else 0.06), r.b + 1.96 * r.se + 1.2, f"{r.b:+.1f}{star}",
                ha="right" if nm == "六都" else "left", va="bottom", fontsize=19.5, color=col, fontweight="bold")
ax.axhline(0, color=INK, lw=1.4)
ax.set_xticks(xs, list(ah[ah.scope == "六都"].agegrp)); ax.set_xlabel("年齡")
ax.set_ylabel("女性優勢（百分點）"); ax.set_xlim(-0.6, 3.6); ax.set_ylim(-20, 36)
ax.legend(frameon=False, loc="lower left", ncol=2); ax.grid(axis="x", visible=False)
save(f, "v3_fig3b_age_advantage")
