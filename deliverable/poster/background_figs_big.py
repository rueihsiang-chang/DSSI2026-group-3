# 由 background_figs.py 複製（2026-12-28）：圖內字級放大約 1.15 倍，輸出到 asset/big/；原檔與原圖不動。
"""女性候選人故事線海報（A0 v3）左欄用圖：v3_fig2c_ladder3、v3_fig3c_age_curve。

從 deliverable/poster 執行：python background_figs.py
沿用 female_story_figs.py 的字型、配色與尺寸慣例（以實際 mm 輸出，300 dpi）。
- v3_fig2c_ladder3：取 female_story_figs.py 產生的 asset/v3_fig2b_ladder.csv 中三列
  （未控制、控制同選區與現任、再控制政黨與年齡並排除保障名額當選），標籤寫明各列控制的變數。
- v3_fig3c_age_curve：與 finding/female_council_hypotheses_20261222.ipynb 圖 2 相同的模型與畫法
  （女性 × 年齡交互作用；控制現任、政黨、年齡組與選區×屆別；以選區×屆別為叢集），
  但依學生 2026-12-25 指示只用 2026 全國議員候選人（notebook 為 2022＋2026），並以海報解析度輸出。
"""
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import statsmodels.formula.api as smf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "data" / "processed"
OUT = HERE / "asset" / "big"   # 海報 v4 放大字級版：輸出到 asset/big，不覆蓋原圖
PANEL, PANEL_SHA = DATA / "council_votes_panel_2018_2026_20261222.csv", "6e8cf4f548f998af2bccaebc2caac6172738aedc5e70744d9f5ad73c68f4c5a1"
assert hashlib.sha256(PANEL.read_bytes()).hexdigest() == PANEL_SHA, "三屆合併表與登記的 SHA-256 不同"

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
INK, FEM, GREY = "#142131", "#AC2367", "#5D7795"
MM = 1 / 25.4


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


# ---------- v3_fig2c_ladder3 ----------
# 2026-12-25 學生決定海報全部用六都：改在這裡以六都 2026 議員候選人重估（同 female_story_figs.py 的模型）
SIXF, SIXF_SHA = DATA / "council_votes_2026_six_city_g1g6_20261221.csv", "52625fd675a491d5126c0c6d6328e67ff60bac67be6cf4088ac3d2606ef4aec3"
assert hashlib.sha256(SIXF.read_bytes()).hexdigest() == SIXF_SHA, "六都得票檔與登記的 SHA-256 不同"
import statsmodels.formula.api as smf0
sx = pd.read_csv(SIXF)
tob = lambda c: c.astype(str).str.lower().isin(["true", "1", "1.0"]).astype(int)
sx["female"] = sx.sex.eq("女").astype(int); sx["inc"] = tob(sx.is_incumbent); sx["elected"] = tob(sx.elected)
sx["quota"] = tob(sx.quota_elected.fillna(False)); sx["elected_noquota"] = np.where(sx.quota == 1, 0, sx.elected)
sx["party"] = np.where(sx.party_name.isin(["中國國民黨", "民主進步黨", "台灣民眾黨"]), sx.party_name, "其他／無黨")
sx["agegrp"] = pd.cut(sx.age_2026, [0, 39, 49, 59, 120], labels=["未滿 40", "40–49", "50–59", "60+"])
FE = " + C(electoral_district)"
FAM = " + G6_political_family + G5_first_time_any_elected_office + C(G3_education_level)"
L = []
for key, fml, cols in [("原始差距", "elected ~ female", ()), ("＋是否現任", "elected ~ female + inc" + FE, ()),
                       ("＋排除保障名額當選", "elected_noquota ~ female + inc + C(party) + C(agegrp)" + FE, ()),
                       ("＋家族", "elected ~ female + inc + C(party) + C(agegrp)" + FAM + FE,
                        ("G6_political_family", "G5_first_time_any_elected_office", "G3_education_level"))]:
    dd_ = sx.dropna(subset=list(cols))
    r_ = smf0.ols(fml, dd_).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(dd_.electoral_district)[0]})
    L.append((key, r_.params["female"] * 100, r_.bse["female"] * 100, r_.pvalues["female"], len(dd_)))
lad = pd.DataFrame(L, columns=["label", "b", "se", "p", "n"]).set_index("label")
print(lad.round(3).to_string())
print("六都當選率：女", round(sx[sx.female == 1].elected.mean() * 100, 1), "男", round(sx[sx.female == 0].elected.mean() * 100, 1),
      "保障名額當選", int(sx.quota.sum()), "N", len(sx))
rows = [("原始差距", "未控制任何變數"),
        ("＋是否現任", "控制：同選區比較、現任"),
        ("＋排除保障名額當選", "控制：同選區比較、現任、政黨、年齡"),
        ("＋家族", "控制：同選區比較、現任、政黨、年齡、\n政治家族、首次參選、學歷")]
f, ax = plt.subplots(figsize=(379 * MM, 74 * MM))
y = np.arange(len(rows))[::-1]
for yi, (key, lab) in zip(y, rows):
    r = lad.loc[key]
    col = GREY if key == "原始差距" else FEM
    ax.plot([r.b - 1.96 * r.se, r.b + 1.96 * r.se], [yi, yi], color=col, lw=4, solid_capstyle="round")
    ax.scatter(r.b, yi, s=230, color=col, zorder=3)
    star = "***" if r.p < .01 else "**" if r.p < .05 else "*" if r.p < .1 else ""
    ax.text(r.b + 1.96 * r.se + 0.6, yi, f"{r.b:+.1f}{star}", va="center", fontsize=FS_VALUE, color=col, fontweight="bold")
ax.axvline(0, color=INK, lw=1.4)
ax.set_yticks(y, [lab for _, lab in rows])
ax.set_xlabel("當選率差距：女性－男性（百分點，95% 信賴區間；六都 605 人，最後一列 593 人）")
ax.set_xlim(-2, 26); ax.set_ylim(-0.6, len(rows) - 0.4); ax.grid(axis="y", visible=False)
save(f, "v3_fig2c_ladder3", target_mm=379)

# ---------- v3_fig3c_age_curve ----------
p = pd.read_csv(PANEL, keep_default_na=False, na_values=[""], dtype={"cec_victor_flag": str, "education": str})
MAJOR = {"中國國民黨": "國民黨", "民主進步黨": "民進黨", "台灣民眾黨": "民眾黨", "無黨籍及未經政黨推薦": "無黨籍"}
p["female"] = p["sex"].eq("女").astype(int); p["incumbent"] = p["is_incumbent"].astype(int); p["elected_01"] = p["elected"].astype(int)
p["party5"] = p["party_name"].map(MAJOR).fillna("其他政黨")
p["age_group"] = pd.cut(p["age"], [0, 39, 49, 59, 200], labels=["未滿40歲", "40–49歲", "50–59歲", "60歲以上"])
p["district_year"] = p["year"].astype(str) + "|" + p["council_type"] + "|" + p["constituency_type"] + "|" + p["county_city"] + "|" + p["district_no"].astype(str)
p["age10c"] = (p["age"] - 45) / 10
q = p[p["year"].eq(2026) & p["county_city"].isin(["臺北市", "新北市", "桃園市", "臺中市", "臺南市", "高雄市"])].copy()   # 2026-12-25：海報全部用六都
CTRL_P = 'incumbent + C(party5, Treatment("無黨籍")) + C(age_group, Treatment("40–49歲")) + C(district_year)'
m = smf.ols(f"elected_01 ~ female + female:age10c + {CTRL_P}", q).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(q["district_year"])[0]})
ages = np.arange(25, 71)
eff, lo, hi = [], [], []
for a in ages:
    t = m.t_test(f"female + {(a - 45) / 10}*female:age10c = 0")
    eff.append(float(np.squeeze(t.effect))); c = np.asarray(t.conf_int()).ravel(); lo.append(c[0]); hi.append(c[1])
f, ax = plt.subplots(figsize=(379 * MM, 116 * MM))
pp = lambda v: np.array(v) * 100   # 轉成百分點
ax.plot(ages, pp(eff), color=FEM, lw=3)
ax.fill_between(ages, pp(lo), pp(hi), color=FEM, alpha=.2, label="95% 信賴區間")
ax.axhline(0, color="grey", ls="--", lw=1.4)
cross = ages[np.argmax(np.array(lo) < 0)]
top = max(pp(hi)) * 1.12
ax.axvspan(25, 39.5, color=FEM, alpha=.10, lw=0)
ax.text(32.25, top * 0.97, "未滿 40 歲\n優勢最大", ha="center", va="top", fontsize=FS_VALUE, color=FEM, fontweight="bold", linespacing=1.1)
for a_ in (25, 45):
    v = pp(eff)[list(ages).index(a_)]
    ax.scatter(a_, v, s=90, color=FEM, zorder=3); ax.text(a_ + 0.6, v + 1.2, f"{v:+.1f}", fontsize=FS_VALUE, color=FEM, fontweight="bold")
ax.set_ylim(min(pp(lo)) * 1.15, top); ax.set_xlim(25, 70)
ax.set_xlabel("候選人年齡"); ax.legend(frameon=False, loc="lower left")
# 2026-12-28 學生要求：縱軸文字改橫排，放在縱軸上方
ax.text(0, 1.03, "當選機率差距：女－男（百分點）", transform=ax.transAxes, ha="left", va="bottom", fontsize=FS_LABEL)
save(f, "v3_fig3c_age_curve", target_mm=379)
print({"N": int(m.nobs), "女性（45 歲）": round(m.params["female"], 4), "女性×年齡（每 10 歲）": round(m.params["female:age10c"], 4),
       "p": round(m.pvalues["female:age10c"], 4), "顯著消失年齡": int(ages[np.argmax(np.array(lo) < 0)])})
