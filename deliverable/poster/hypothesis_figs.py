"""女性候選人故事線海報（A0 v3）右欄 H2–H5 用圖。

從 deliverable/poster 執行：python hypothesis_figs.py
沿用 female_story_figs.py 的字型、配色與尺寸慣例（以實際 mm 輸出，300 dpi）。全部是描述性關聯。
- v4_h2_distinct：同區其他女性比例與女性優勢（2018–2026 全國與六都並列；模型同 finding/female_council_heterogeneity_20261222.ipynb 表 9）；
  黨內首次派女性的女性新人當選率（六都 2022、2026，國民黨與民進黨非現任者，席次不變的區域選區）。
- v4_h3_brand：六都 2026 有 IG 貼文者，男女的觀測貼文數與每篇按讚（中位數）。
- v4_h4_topics、v4_h4_converge：六都議員公報政見細項主題占比（男女差距最大的各 3 項），
  以及各年齡組男女政見輪廓差距（主題占比差的絕對值總和 ÷ 2）與隨機分組的對照。
- v4_h5_appearance：AI 三項評分（未滿 40 歲男女）、吸引力與相對門檻票數比、控制 15 項五官比例前後的年輕女性當選優勢。
"""
from pathlib import Path
import hashlib
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore", message=".*encountered in matmul")
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / "data" / "processed"
OUT = HERE / "asset"
SHA = {"council_votes_panel_2018_2026_20261222.csv": "6e8cf4f548f998af2bccaebc2caac6172738aedc5e70744d9f5ad73c68f4c5a1",
       "council_strategy_2026_20261222.csv": "e88088c0315017e0f89b9f324a7f4a4c7873c00f83d8d6b88552095144577b75",
       "council_face_ratings_2026_20261224.csv": "cd82f27ee2c9ca7e116a9c6b03303824ddbfdd8c54b9373d50f9e7813bbbb59e",
       "council_face_geometry_2026_20261224.csv": "645b28e0f3ce9699ddefc4f898e7c4dacd8e54f39bdb726c22d3831c35109c03"}
for n, s in SHA.items():
    assert hashlib.sha256((DATA / n).read_bytes()).hexdigest() == s, f"{n} 與登記的 SHA-256 不同"

for f in ["C:/Windows/Fonts/msjh.ttc", "C:/Windows/Fonts/msjhbd.ttc"]:
    if Path(f).exists():
        fm.fontManager.addfont(f)
_have = {f.name for f in fm.fontManager.ttflist}
CJK = next((n for n in ["Microsoft JhengHei", "Heiti TC", "PingFang TC", "Noto Sans CJK TC"] if n in _have), "sans-serif")
plt.rcParams.update({
    "font.family": CJK, "font.size": 17, "axes.titlesize": 18, "axes.labelsize": 16,
    "xtick.labelsize": 15, "ytick.labelsize": 15, "legend.fontsize": 15,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#5D7795", "axes.linewidth": 1.2,
    "axes.grid": True, "grid.color": "#D5DEE8", "grid.linewidth": 0.9, "axes.axisbelow": True,
    "savefig.dpi": 300, "axes.unicode_minus": False})
INK, NAVY, HAIR, GREY = "#142131", "#103463", "#B3C3D3", "#5D7795"
FEM, MALE = "#AC2367", "#00469F"
MM = 1 / 25.4
MAJOR = {"中國國民黨": "國民黨", "民主進步黨": "民進黨", "台灣民眾黨": "民眾黨", "無黨籍及未經政黨推薦": "無黨籍"}


def save(f, name):
    f.savefig(OUT / f"{name}.png", bbox_inches="tight", pad_inches=0.05, facecolor="white")
    plt.close(f)
    print("saved", name)


def cl(m, df, col):
    return m.fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(df.loc[m.data.row_labels, col])[0]})


# ====================================================================== H2
pall = pd.read_csv(DATA / "council_votes_panel_2018_2026_20261222.csv", keep_default_na=False, na_values=[""],
                   dtype={"cec_victor_flag": str, "education": str})
SIX = ["臺北市", "新北市", "桃園市", "臺中市", "臺南市", "高雄市"]
pall["female"] = pall["sex"].eq("女").astype(int); pall["incumbent"] = pall["is_incumbent"].astype(int); pall["elected_01"] = pall["elected"].astype(int)
pall["party5"] = pall["party_name"].map(MAJOR).fillna("其他政黨")
pall["age_group"] = pd.cut(pall["age"], [0, 39, 49, 59, 200], labels=["a", "b", "c", "d"])
pall["district_year"] = pall["year"].astype(str) + "|" + pall["council_type"] + "|" + pall["constituency_type"] + "|" + pall["county_city"] + "|" + pall["district_no"].astype(str)
g = pall.groupby("district_year")
pall["other_female_share"] = (g["female"].transform("sum") - pall["female"]) / (g["female"].transform("count") - 1).replace(0, np.nan)
CTRL = 'incumbent + C(party5, Treatment("無黨籍")) + C(age_group, Treatment("b")) + C(district_year)'
pts_ = [0, 20, 40, 60]


def curve(df):
    """女性 × 同區其他女性比例；回傳 0／20／40／60% 的女性優勢與 95% CI、交互作用 p、各比例附近的選區×屆別數。"""
    dd = df.dropna(subset=["other_female_share"])
    m = cl(smf.ols(f"elected_01 ~ female + female:other_female_share + {CTRL}", dd), dd, "district_year")
    out = []
    for x in pts_:
        tt = m.t_test(f"female + {x / 100}*female:other_female_share = 0")
        c = np.asarray(tt.conf_int()).ravel() * 100
        out.append((float(np.squeeze(tt.effect)) * 100, c[0], c[1]))
    dsh = df.groupby("district_year")["female"].mean()
    bins = pd.cut(dsh, [-0.01, 0.10, 0.30, 0.50, 1.01], labels=pts_, right=False).value_counts().reindex(pts_)
    return out, m.pvalues["female:other_female_share"], bins, int(m.nobs)


# 2026-12-25 學生決定：海報全部用六都；H2(a) 另疊上全國版，呈現「全國有、六都不明顯」
CUR = {"全國": curve(pall), "六都": curve(pall[pall["county_city"].isin(SIX)])}
PREV = {2022: 2018, 2026: 2022}


def nominations(df):
    """黨內首次派女性：席次不變的區域選區，國民黨與民進黨非現任者，2022、2026。回傳 (nm, bars)。"""
    df = df.copy()
    df["dist"] = df["council_type"] + "|" + df["constituency_type"] + "|" + df["electoral_district"]
    seats = df.groupby(["dist", "year"])["seats"].first().unstack()
    gp = df.groupby(["dist", "party_name", "year"]).agg(n=("female", "size"), nf=("female", "sum"))
    nm = df[df["party_name"].isin(["中國國民黨", "民主進步黨"]) & df["incumbent"].eq(0) & df["year"].isin([2022, 2026]) & df["constituency_type"].eq("區域")].copy()

    def hist(r):
        k = (r.dist, r.party_name, PREV[r.year])
        if k not in gp.index:
            return "new"
        return "male_only" if gp.loc[k, "nf"] == 0 else "had_women"

    nm["party_hist"] = nm.apply(hist, axis=1)
    nm["same_seats"] = [seats.loc[d_, PREV[y]] == seats.loc[d_, y] for d_, y in zip(nm["dist"], nm["year"])]
    nm = nm[nm["same_seats"] & nm["party_hist"].ne("new")]
    bars = [("該黨首次在此區\n派女性", nm[nm["party_hist"].eq("male_only") & nm["female"].eq(1)]["elected_01"]),
            ("此區已有同黨女性\n時再派女性", nm[nm["party_hist"].eq("had_women") & nm["female"].eq(1)]["elected_01"]),
            ("派男性新人", nm[nm.female == 0]["elected_01"])]
    return nm, bars


nm_nat, bars_nat = nominations(pall)
p = pall[pall["county_city"].isin(SIX)].copy()   # 案例與 (b) 的六都
nm, bars = nominations(p)
ORG, ORG_L, PUR, PUR_L = "#C8551B", "#F0B48F", "#6A3E9E", "#BDA8DA"   # 全國＝橘、六都＝紫（2026-12-25 學生指定）

f, axs = plt.subplots(1, 2, figsize=(379 * MM, 122 * MM), gridspec_kw={"width_ratios": [1.25, 1]})
ax = axs[0]
# 全國（橘）：寬長條；六都（紫）：窄長條疊在前面；CI 稍微錯開
for x, (e_, l_, h_) in zip(pts_, CUR["全國"][0]):
    sig = l_ > 0 or h_ < 0
    ax.bar(x, e_, width=13, color=ORG if sig else ORG_L, zorder=2)
    ax.errorbar(x - 3.2, e_, yerr=[[e_ - l_], [h_ - e_]], color=ORG, capsize=4, lw=1.6, zorder=4)
    ax.text(x - 3.2, h_ + 0.8, f"{round(e_, 1) + 0.0:+.1f}", ha="center", va="bottom", fontsize=13, color=ORG, fontweight="bold")
for x, (e_, l_, h_) in zip(pts_, CUR["六都"][0]):
    sig = l_ > 0 or h_ < 0
    ax.bar(x + 2.2, e_, width=5.5, color=PUR if sig else PUR_L, zorder=3, edgecolor="white", lw=0.8)
    ax.errorbar(x + 2.2, e_, yerr=[[e_ - l_], [h_ - e_]], color=PUR, capsize=4, lw=1.6, zorder=4)
    ax.text(x + 2.2, l_ - 0.8, f"{round(e_, 1) + 0.0:+.1f}", ha="center", va="top", fontsize=13, color=PUR, fontweight="bold")
for k, (out, pv, bins, n) in CUR.items():
    print("H2(a)", k, "N", n, "p", round(pv, 3), [tuple(round(v, 1) for v in o) for o in out], "選區分段", bins.to_dict(), "合計", int(bins.sum()))
y_lo = min(o[1] for v in CUR.values() for o in v[0]) - 17
bn, bs = CUR["全國"][2], CUR["六都"][2]
for x in pts_:
    ax.text(x, y_lo + 5.6, f"全國 {bn[x]} 區（{bn[x] / bn.sum() * 100:.0f}%）", ha="center", va="bottom", fontsize=11.5, color=ORG, fontweight="bold")
    ax.text(x, y_lo + 1.0, f"六都 {bs[x]} 區（{bs[x] / bs.sum() * 100:.0f}%）", ha="center", va="bottom", fontsize=11.5, color=PUR, fontweight="bold")
ax.set_ylim(y_lo, max(o[2] for v in CUR.values() for o in v[0]) + 10)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=ORG, label=f"全國（p={CUR['全國'][1]:.3f}）"), Patch(color=PUR_L, label=f"六都（p={CUR['六都'][1]:.2f}）")],
          frameon=False, fontsize=13, loc="upper right", ncol=2, handlelength=1.4, columnspacing=1.2)
ax.axhline(0, color=INK, lw=1.2)
ax.set_xlabel("同選區其他候選人中的女性比例（%）"); ax.set_ylabel("當選機率差距：女－男（百分點）", fontsize=14, labelpad=6)
ax.set_title("(a) 同區女性越多，女性優勢越小？全國與六都", color=NAVY, fontweight="bold", loc="left")
ax.set_xticks(pts_, ["0%", "20%", "40%", "60%"]); ax.set_xlim(-10, 70); ax.grid(axis="x", visible=False)
ax = axs[1]
for i, ((lab, sn), (_, ss)) in enumerate(zip(bars_nat, bars)):
    vn, vs = sn.mean() * 100, ss.mean() * 100
    ax.bar(i - 0.06, vn, width=0.62, color=ORG, zorder=2)
    ax.bar(i + 0.13, vs, width=0.30, color=PUR, zorder=3, edgecolor="white", lw=0.8)
    top = max(vn, vs) + 2
    ax.text(i - 0.2, top, f"{vn:.0f}%\n{len(sn)} 人", ha="center", va="bottom", fontsize=13, color=ORG, fontweight="bold", linespacing=1.0)
    ax.text(i + 0.2, top, f"{vs:.0f}%\n{len(ss)} 人", ha="center", va="bottom", fontsize=13, color=PUR, fontweight="bold", linespacing=1.0)
    print("H2(b)", lab.replace(chr(10), ""), "全國", len(sn), round(vn, 1), "六都", len(ss), round(vs, 1))
ax.set_xticks(range(3), [b[0] for b in bars], fontsize=13); ax.set_ylim(0, 122); ax.set_yticks(range(0, 101, 20))
ax.set_ylabel("當選率（%）＝當選人數 ÷ 提名人數", fontsize=13, labelpad=6)
ax.legend(handles=[Patch(color=ORG, label="全國"), Patch(color=PUR, label="六都")], frameon=False, fontsize=13, loc="upper right", ncol=2, handlelength=1.4)
ax.set_title("(b) 國民黨、民進黨新人的當選率，依提名類型", color=NAVY, fontweight="bold", loc="left", fontsize=16); ax.grid(axis="x", visible=False)
f.tight_layout(w_pad=2.5)
save(f, "v4_h2_distinct")
fo = nm[nm["party_hist"].eq("male_only") & nm["female"].eq(1)]
print("H2(b)", [(lab.replace(chr(10), ""), len(s), round(s.mean() * 100, 1)) for lab, s in bars],
      "首次派女性：選區×屆別", fo.groupby(["dist", "year"]).ngroups, "人", len(fo), "當選", int(fo["elected_01"].sum()), "第一名", int((fo["vote_rank"] == 1).sum()))

# ====================================================================== H3
st = pd.read_csv(DATA / "council_strategy_2026_20261222.csv", low_memory=False)
six = st[st["is_six_city"] & st["has_ig_row"]].copy()
igp = six[six["ig_has_posts"].eq(True) & six["ig_likes_median"].notna()]
f, axs = plt.subplots(1, 2, figsize=(185 * MM, 86 * MM))
for ax, (col, lab, tt) in zip(axs, [("ig_observed_posts", "每人貼文數（中位數）", "(a) 發文量：差不多"),
                                     ("ig_likes_median", "每篇按讚數（中位數）", "(b) 每篇按讚：女性較多")]):
    for i, (sx, c) in enumerate([("男", MALE), ("女", FEM)]):
        s = igp[igp["sex"].eq(sx)][col]; v = s.median()
        ax.bar(i, v, width=0.6, color=c)
        ax.text(i, v * 1.03 + 0.5, f"{v:.0f}", ha="center", fontsize=18, color=c, fontweight="bold")
        ax.text(i, v * 0.08, f"{len(s)} 人", ha="center", fontsize=13, color="white")
    ax.set_xticks([0, 1], ["男", "女"]); ax.set_ylabel(lab, fontsize=15)
    ax.set_title(tt, color=NAVY, fontweight="bold", loc="left", fontsize=16); ax.grid(axis="x", visible=False)
    ax.set_ylim(0, max(igp.groupby("sex")[col].median()) * 1.25)
f.tight_layout(w_pad=2)
save(f, "v4_h3_brand")
print(igp.groupby("sex")[["ig_observed_posts", "ig_likes_median"]].median())

# ====================================================================== H4
pol = pd.read_csv(DATA / "bulletin_policy_B_final_2026" / "02_全臺縣市首長與議員_政見.csv", low_memory=False)
pol = pol[(pol["record_type"] == "政見列點") & (pol["office_type"] == "直轄市議員")].assign(w=lambda q: q["B_weight"].fillna(1))
g16 = pd.read_csv(DATA / "six_city_council_g1_g6_20261210.csv")[["candidate_key", "G1_age_2026_minus_birth_year", "G2_sex"]].set_index("candidate_key")
sub = pol.pivot_table(index="candidate_key", columns="B_subtopic", values="w", aggfunc="sum", fill_value=0)
sub = (sub.div(sub.sum(1), axis=0) * 100).join(g16, how="inner")
TS = [c for c in sub.columns if c not in g16.columns]
Fm, Mm = sub[sub.G2_sex == "女"][TS].mean(), sub[sub.G2_sex == "男"][TS].mean()
diff = (Fm - Mm).sort_values()
pick = list(diff.index[-3:][::-1]) + list(diff.index[:3])
from scipy import stats
f, ax = plt.subplots(figsize=(185 * MM, 125 * MM))
y = np.arange(len(pick))[::-1]
for yi, t in zip(y, pick):
    pv = stats.ttest_ind(sub[sub.G2_sex == "女"][t], sub[sub.G2_sex == "男"][t], equal_var=False).pvalue
    ax.barh(yi + 0.19, Fm[t], height=0.36, color=FEM); ax.barh(yi - 0.19, Mm[t], height=0.36, color=MALE)
    ax.text(max(Fm[t], Mm[t]) + 0.3, yi, f"{Fm[t]-Mm[t]:+.1f}" + ("" if pv < .05 else "（ns）"), va="center", fontsize=14,
            color=FEM if Fm[t] > Mm[t] else MALE, fontweight="bold")
ax.axhline(2.5, color=HAIR, lw=1.5, ls="--")
ax.set_yticks(y, pick, fontsize=14); ax.set_xlabel("政見占比（%）"); ax.grid(axis="y", visible=False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=FEM, label="女"), Patch(color=MALE, label="男")], frameon=False, loc="lower right")
ax.set_xlim(0, max(Fm[pick].max(), Mm[pick].max()) * 1.3)
save(f, "v4_h4_topics")
print({t: (round(Fm[t], 2), round(Mm[t], 2)) for t in pick})

mt = pol.pivot_table(index="candidate_key", columns="B_main_topic", values="w", aggfunc="sum", fill_value=0)
mt = (mt.div(mt.sum(1), axis=0) * 100).join(g16, how="inner")
TM = [c for c in mt.columns if c not in g16.columns]
mt["ag"] = pd.cut(mt["G1_age_2026_minus_birth_year"], [0, 39, 59, 120], labels=["未滿 40", "40–59", "60+"])
rng = np.random.default_rng(20261224)
rows = []
for a in ["未滿 40", "40–59", "60+"]:
    Fa = mt[(mt.ag == a) & (mt.G2_sex == "女")][TM].values; Ma = mt[(mt.ag == a) & (mt.G2_sex == "男")][TM].values
    dist = np.abs(Fa.mean(0) - Ma.mean(0)).sum() / 2
    X = np.vstack([Fa, Ma]); null = []
    for _ in range(2000):
        idx = rng.permutation(len(X)); null.append(np.abs(X[idx[:len(Fa)]].mean(0) - X[idx[len(Fa):]].mean(0)).sum() / 2)
    null = np.array(null)
    rows.append((a, dist, np.percentile(null, 95), np.mean(null >= dist), len(Fa), len(Ma)))
cv = pd.DataFrame(rows, columns=["ag", "dist", "null95", "p", "nf", "nm"])
f, ax = plt.subplots(figsize=(185 * MM, 125 * MM))
x = np.arange(3)
for i, r in cv.iterrows():
    sig = r.p < .05
    ax.bar(i, r.dist, width=0.58, color=FEM if sig else "#E2B6CC")
    ax.text(i, r.dist + 0.4, f"{r.dist:.1f}", ha="center", fontsize=18, color=FEM, fontweight="bold")
    ax.plot([i - 0.34, i + 0.34], [r.null95] * 2, color=INK, lw=2, ls=":")
ax.text(2.42, cv.null95.iloc[2], "隨機分組\n95% 上限", va="center", fontsize=12, color=INK)
ax.set_xticks(x, [f"{r.ag}\n女{r.nf}／男{r.nm}" for _, r in cv.iterrows()], fontsize=14); ax.set_xlabel("年齡"); ax.set_ylabel("男女政見輪廓差距（%）")
ax.set_xlim(-0.5, 2.95); ax.set_ylim(0, cv.dist.max() * 1.25); ax.grid(axis="x", visible=False)
save(f, "v4_h4_converge")
print(cv.round(3))

# ====================================================================== H5
fr = pd.read_csv(DATA / "council_face_ratings_2026_20261224.csv"); geo = pd.read_csv(DATA / "council_face_geometry_2026_20261224.csv")
d = six.merge(fr, on="cand_id", validate="one_to_one").merge(geo.drop(columns=["photo_id"]), on="cand_id", validate="one_to_one")
d["female"] = d["sex"].eq("女").astype(int); d["incumbent"] = d["is_incumbent"].astype(int); d["elected_01"] = d["elected"].astype(int)
d["party5"] = d["party_name"].map(MAJOR).fillna("其他政黨")
d["age_group"] = pd.cut(d["age_2026"], [0, 39, 49, 59, 200], labels=["a", "b", "c", "d"])
d["district_id"] = d["council_type"] + "|" + d["constituency_type"] + "|" + d["county_city"] + "|" + d["district_no"].astype(str)
d["young"] = d["age_2026"].lt(40).astype(int); d["fy"] = d["female"] * d["young"]; d["fo"] = d["female"] * (1 - d["young"])
d["abs_yaw"] = d["yaw_deg"].abs(); d["log_face_px"] = np.log(d["face_width_px"])
FEATS = ["face_length_ratio", "fwhr", "eye_size", "eye_openness", "eye_spacing", "brow_height", "nose_width", "nose_length",
         "mouth_width", "lip_height", "lower_face_ratio", "jaw_width", "asymmetry", "distinctiveness", "smile_curve"]
for c in FEATS:
    d[c + "_s"] = (d[c] - d[c].mean()) / d[c].std()
d["attr_s"] = (d["attractiveness"] - d["attractiveness"].mean()) / d["attractiveness"].std()
C5 = 'incumbent + C(party5, Treatment("無黨籍")) + C(age_group, Treatment("b")) + C(district_id)'
m0 = cl(smf.ols(f"elected_01 ~ fy + fo + {C5}", d), d, "district_id")
m1 = cl(smf.ols(f"elected_01 ~ fy + fo + abs_yaw + pitch_deg + log_face_px + " + " + ".join(c + "_s" for c in FEATS) + f" + {C5}", d), d, "district_id")
ma = cl(smf.ols(f"votes_to_cutoff_ratio ~ female + attr_s + {C5}", d), d, "district_id")

f, axs = plt.subplots(1, 3, figsize=(379 * MM, 110 * MM), gridspec_kw={"width_ratios": [1.25, 0.95, 0.8]})
ax = axs[0]
y_ = d[d.young.eq(1)]
TR = [("competence", "能力好"), ("attractiveness", "吸引力"), ("approachability", "親和力")]
for i, (t, lab) in enumerate(TR):
    pv = stats.ttest_ind(y_[y_.female == 1][t], y_[y_.female == 0][t], equal_var=False).pvalue
    for sx, c, off in [(0, MALE, -0.19), (1, FEM, 0.19)]:
        s = y_[y_.female == sx][t]; v = s.mean(); se = s.std() / np.sqrt(len(s))
        ax.bar(i + off, v, width=0.36, color=c, label=("年輕男性" if sx == 0 else "年輕女性") if i == 0 else None)
        ax.errorbar(i + off, v, yerr=1.96 * se, color=INK, capsize=4, lw=1.3)
    ax.text(i, 6.45, "差異顯著" if pv < .05 else "差異不顯著", ha="center", fontsize=13, color=FEM if pv < .05 else GREY, fontweight="bold")
ax.set_xticks(range(3), [l for _, l in TR]); ax.set_ylim(1, 7.9); ax.set_yticks([1, 3, 5, 7]); ax.set_ylabel("AI 評分（1–7）")
ax.set_title("(a) 未滿 40 歲：Claude 評分", color=NAVY, fontweight="bold", loc="left")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=2, fontsize=14); ax.grid(axis="x", visible=False)
ax = axs[1]
d["lvl"] = d["attractiveness"].round().clip(2, 7)    # 1 分只有 1 人，併入 2 分
lv = d.groupby("lvl")["elected_01"].agg(["mean", "size"])
mr = smf.ols("elected_01 ~ attractiveness", d).fit(cov_type="HC1")
mrc = cl(smf.ols(f"elected_01 ~ attractiveness + {C5}", d), d, "district_id")
xx = np.linspace(1.5, 7, 50); pr = mr.get_prediction(pd.DataFrame({"attractiveness": xx})).summary_frame()
ax.fill_between(xx, pr["mean_ci_lower"] * 100, pr["mean_ci_upper"] * 100, color=FEM, alpha=.15)
ax.plot(xx, pr["mean"] * 100, color=FEM, lw=2.5)
ax.scatter(lv.index, lv["mean"] * 100, s=lv["size"] * 2.2, color=FEM, alpha=.85, edgecolor="white", zorder=3)
for k, r in lv.iterrows():
    ax.text(k, r["mean"] * 100 - 4 - np.sqrt(r["size"]) * 0.75, f"{r['size']:.0f}人", ha="center", va="top", fontsize=11, color=INK)
ax.text(1.7, 93, f"每 +1 分，當選率 +{mr.params['attractiveness']*100:.1f} 個百分點", fontsize=13, color=FEM, fontweight="bold")
# 2026-12-25 學生要求補充：7 分這群人數少，當選率並未高於 4–6 分
r7 = lv.loc[7.0]
ax.annotate(f"7 分只有 {r7['size']:.0f} 人，\n當選率 {r7['mean']*100:.0f}%，未較高", xy=(7, r7["mean"] * 100), xytext=(6.95, 32),
            ha="right", va="center", fontsize=12, color=GREY, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=GREY, lw=1.2))
ax.set_xlim(1.5, 7.4); ax.set_ylim(15, 100); ax.set_xticks(range(2, 8))
ax.set_xlabel("AI 吸引力評分（1–7，四捨五入）"); ax.set_ylabel("當選率（%）＝當選人數 ÷ 候選人數", fontsize=13, labelpad=6)
ax.set_title("(b) 越好看，越容易當選", color=NAVY, fontweight="bold", loc="left")
print("各分數當選率", (lv["mean"] * 100).round(1).to_dict(), "控制後每分", round(mrc.params["attractiveness"] * 100, 1), "p", round(mrc.pvalues["attractiveness"], 3))
print("吸引力每 1 分（原始）", round(mr.params["attractiveness"] * 100, 1), "p", mr.pvalues["attractiveness"])
ax = axs[2]
for i, (lab, m) in enumerate([("未控制\n五官", m0), ("控制 15 項\n五官比例", m1)]):
    b = m.params["fy"] * 100; lo_, hi_ = m.conf_int().loc["fy"] * 100
    ax.errorbar(i, b, yerr=[[b - lo_], [hi_ - b]], fmt="o", ms=11, color=FEM, capsize=6, lw=2.4)
    ax.text(i + 0.12, b, f"{b:+.1f}", va="center", fontsize=16, color=FEM, fontweight="bold")
ax.axhline(0, color=INK, lw=1.2, ls="--")
ax.set_xticks([0, 1], ["未控制\n五官", "控制 15 項\n五官比例"], fontsize=14); ax.set_xlim(-0.5, 1.6)
ax.set_ylabel("年輕女性比年輕男性多的\n當選機率（百分點）", fontsize=13)
ax.set_title("(c) Google 五官模型", color=NAVY, fontweight="bold", loc="left"); ax.grid(axis="x", visible=False)
f.tight_layout(w_pad=2)
save(f, "v4_h5_appearance")
print({"年輕女性（未控制）": round(m0.params["fy"] * 100, 1), "p0": round(m0.pvalues["fy"], 3),
       "年輕女性（控制五官）": round(m1.params["fy"] * 100, 1), "p1": round(m1.pvalues["fy"], 3),
       "吸引力（門檻比）": round(ma.params["attr_s"], 3), "p": round(ma.pvalues["attr_s"], 4)})
print(lv.round(3))

# ====================================================================== 政見：女性重視議題 × 年齡 × 性別
F3 = list(diff.index[-3:][::-1])
sub["f3"] = sub[F3].sum(1)
sub["ag"] = pd.cut(sub["G1_age_2026_minus_birth_year"], [0, 39, 59, 120], labels=["未滿 40", "40–59", "60+"])
ga = sub.groupby(["ag", "G2_sex"], observed=True)["f3"].agg(["mean", "std", "size"])
f, ax = plt.subplots(figsize=(185 * MM, 125 * MM))
x = np.arange(3)
for sx, c, off in [("男", MALE, -0.19), ("女", FEM, 0.19)]:
    for i, a in enumerate(["未滿 40", "40–59", "60+"]):
        r = ga.loc[(a, sx)]
        ax.bar(i + off, r["mean"], width=0.36, color=c, label=sx if i == 0 else None)
        ax.errorbar(i + off, r["mean"], yerr=1.96 * r["std"] / np.sqrt(r["size"]), color=INK, capsize=4, lw=1.3)
        ax.text(i + off, r["mean"] + 1.96 * r["std"] / np.sqrt(r["size"]) + 0.6, f"{r['mean']:.1f}", ha="center", fontsize=15, color=c, fontweight="bold")
ax.set_xticks(x, ["未滿 40", "40–59", "60+"]); ax.set_xlabel("年齡"); ax.set_ylabel("三項議題合計占比（%）")
ax.legend(frameon=False, loc="upper right"); ax.grid(axis="x", visible=False); ax.set_ylim(0, ga["mean"].max() * 1.4)
save(f, "v4_pol_agesex")
print(ga.round(2), F3)

# ====================================================================== ⑤ 六項議題：各年齡女性 vs 男性全體
T6 = list(diff.index[-3:][::-1]) + list(diff.index[:3])
sub["grp"] = np.where(sub["G2_sex"].eq("男"), "男性全體", sub["ag"].astype(str))
gm = sub.groupby("grp")[T6].mean()
ORDER = [("未滿 40", "女性 未滿 40 歲", "#7A1747", "o"), ("40–59", "女性 40–59 歲", "#C2467F", "o"), ("60+", "女性 60 歲以上", "#E9A7C6", "o"), ("男性全體", "男性全體", MALE, "D")]
f, axs = plt.subplots(1, 2, figsize=(379 * MM, 112 * MM), gridspec_kw={"width_ratios": [2.3, 1]})
ax = axs[0]
yy = np.arange(len(T6))[::-1]
for yi, t in zip(yy, T6):
    vals = [gm.loc[g_, t] for g_, *_ in ORDER]
    ax.plot([min(vals), max(vals)], [yi, yi], color=HAIR, lw=2, zorder=1)
for g_, lab, c, mk in ORDER:
    ax.scatter([gm.loc[g_, t] for t in T6], yy, s=170 if mk == "o" else 150, color=c, marker=mk, label=lab, zorder=3, edgecolor="white")
ax.axhline(2.5, color=HAIR, ls="--", lw=1.4)
ax.text(10.3, 2.75, "↑ 女性較常談", fontsize=14, color=FEM, fontweight="bold", ha="right", va="bottom")
ax.text(10.3, 2.25, "↓ 男性較常談", fontsize=14, color=MALE, fontweight="bold", ha="right", va="top")
ax.set_yticks(yy, T6, fontsize=15); ax.set_xlabel("該議題占個人政見的比例（%）"); ax.set_xlim(2.5, 10.4)
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=4, fontsize=13); ax.grid(axis="y", visible=False)
ax = axs[1]
gaps = [(lab.replace("女性 ", ""), np.abs(gm.loc[g_, T6] - gm.loc["男性全體", T6]).sum(), c) for g_, lab, c, _ in ORDER[:3]]
for i, (lab, v, c) in enumerate(gaps):
    ax.bar(i, v, width=0.6, color=c); ax.text(i, v + 0.3, f"{v:.1f}", ha="center", fontsize=17, color="#7A1747", fontweight="bold")
ax.set_xticks(range(3), [g[0] for g in gaps], fontsize=14); ax.set_ylabel("與男性全體的差距合計（百分點）", fontsize=13, labelpad=6)
ax.set_title("年紀越大，越接近男性", color=NAVY, fontweight="bold", loc="left", fontsize=16); ax.grid(axis="x", visible=False)
ax.set_ylim(0, max(g[1] for g in gaps) * 1.25)
f.tight_layout(w_pad=2.5)
save(f, "v4_pol_topics_age")
print(gm.round(2).T, [(g[0], round(g[1], 2)) for g in gaps])
