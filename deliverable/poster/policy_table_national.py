"""女性故事線海報 ⑤ 政見議題提到率表（全國 2026 議員候選人）。

從 deliverable/poster 執行：python policy_table_national.py
議題定義與 finding/council_policy_gender_age_20261224.ipynb 相同：
- 只取「政見列點」；生育育兒、觀光、水利防洪依 B_subtopic；
- 性平、凍卵、里長志工依政見內文關鍵字（至少一條含關鍵字即算提到）。
差別在樣本：notebook 只用六都（直轄市議員，並需在 G1–G6 分群檔內），這裡用全國直轄市與縣市議員。
性別與年齡由三屆合併表的 2026 列，以「縣市＋姓名」對應（姓名去除空白、間隔號與撇號；
政見檔「洪建興」即開票資料「洪健興」，同縣市同選區唯一）。印出的數值寫入 build_female_story_poster.py 的 ROWS5。
"""
from pathlib import Path
import hashlib
import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data" / "processed"
POL = DATA / "bulletin_policy_B_final_2026" / "02_全臺縣市首長與議員_政見.csv"
assert hashlib.sha256(POL.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == "d856a9f969be1bb0969e9cbcb0989e572cec15bc555812a1648e16c47fa56c9b", "政見檔與登記的 SHA-256 不同"
PANEL = DATA / "council_votes_panel_2018_2026_20261222.csv"
assert hashlib.sha256(PANEL.read_bytes()).hexdigest() == "6e8cf4f548f998af2bccaebc2caac6172738aedc5e70744d9f5ad73c68f4c5a1", "三屆合併表與登記的 SHA-256 不同"
pol = pd.read_csv(POL, low_memory=False)
p=pd.read_csv(PANEL,keep_default_na=False,na_values=[""],low_memory=False); p=p[p.year==2026]
pts=pol[(pol.record_type=="政見列點")&pol.office_type.isin(["直轄市議員","縣市議員"])].copy()
c=pts.drop_duplicates('candidate_key')[['candidate_key','candidate_name','county_city','electoral_district','office_type']].copy()
norm=lambda s: s.astype(str).str.replace(r"[\s‧．・·ʼ’']","",regex=True).replace({"洪建興":"洪健興"})
c['nm']=norm(c.candidate_name); p=p.copy(); p['nm']=norm(p.candidate_name)
m=c.merge(p[['county_city','nm','sex','age','is_incumbent','electoral_district']].rename(columns={'electoral_district':'ed_p'}),on=['county_city','nm'],how='left')
assert not m.candidate_key.duplicated().any()

assert m.sex.notna().all(), m[m.sex.isna()]
w=pts.assign(w=pts.B_weight.fillna(1))
txt=w.groupby('candidate_key').point_text.apply(lambda s:" ".join(s.astype(str)))
def sub(s): return (w[w.B_subtopic==s].groupby('candidate_key').size().reindex(m.candidate_key).fillna(0)>0).values*100
def kw(pat): return txt.reindex(m.candidate_key).str.contains(pat).values*100
m['性平']=kw("女性|婦女|性別|月經|生理用品"); m['凍卵']=kw("凍卵"); m['里長志工']=kw("里長|鄰長|志工|義警|義消|巡守")
m['生育育兒']=sub("生育與育兒福利"); m['觀光']=sub("觀光與旅宿"); m['水利防洪']=sub("水利、防洪與環境品質")
m['grp']=["男性全體" if s=="男" else ("女<40" if a<=39 else "女40-59" if a<=59 else "女60+") for s,a in zip(m.sex,m.age)]
COLS=['性平','生育育兒','凍卵','里長志工','觀光','水利防洪']; ORD=['女<40','女40-59','女60+','男性全體']
for lab,d in [("六都",m[m.office_type=="直轄市議員"]),("全國",m)]:
    print(lab, len(d), d.grp.value_counts().reindex(ORD).tolist())
    print(d.groupby('grp')[COLS].mean().reindex(ORD).T.round(1).to_string())
