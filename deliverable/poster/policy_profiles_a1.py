import csv, glob, collections
from pathlib import Path


def read(f):
    return csv.DictReader(open(glob.glob(f)[0], encoding="utf-8-sig"))


g = {
    r["candidate_key"]: "C" + r["cluster_k5"]
    for r in read("data/processed/council_six_city_k5*")
}
g.update(
    {
        r["candidate_key"]: "H" + r["cluster_head_party3"]
        for r in read("finding/head_party3_cl*/cluster_labels*")
    }
)
d = {
    r["candidate_key"]: collections.Counter()
    for r in read("data/processed/candidate_policy_B_sh*")
    if r["has_points"] == "1" and r["candidate_key"] in g
}
for r in read("data/processed/bulletin_policy_B_final*/02*"):
    k = r["candidate_key"]
    if k in d:
        d[k][r["B_subtopic"]] += float(r["B_weight"])


def profile(keys):
    groups = [[v for k, v in d.items() if g[k] == i] for i in keys]
    a = {
        t: [sum(v[t] / sum(v.values()) for v in grp) * 100 / len(grp) for grp in groups]
        for t in set.union(*(set(v) for v in d.values()))
    }
    return groups, a


import re

# Same 14 keyword sets as council_six_city_age_party_policy_language_20261214.
LANG = {
    "推動": "推動",
    "爭取": "爭取",
    "監督／把關": "監督|把關|督促|嚴格",
    "打造": "打造",
    "增設／擴大／提高": "增設|擴大|提高|增加|普設",
    "持續／已完成（政績）": "持續|繼續|成功爭取|已完成|完工|已推動|已爭取|延續",
    "具體數字或金額": r"\d|[一二三四五六七八九十兩百千萬]+(?:元|億|萬|座|處|條|所|班|點|%)",
    "第一人稱": "我|咱|阮|本人",
    "台語用詞": "咱|阮|老大人|少年家|囡仔|鬥陣|厝|毋|佇|攏",
    "驚嘆號": "[!！]",
    "口號式符號（｜•・）": "[｜|•・]",
    "反對／批評": "反對|拒絕|不合理|弊|崩壞|掏空|浪費|失能|亂象|黑箱",
    "英文／AI／智慧": "[A-Za-z]|智慧",
    "感性詞（安心、友善、幸福…）": "安心|友善|幸福|溫暖|貼心|有感|放心|共好",
}
points = collections.defaultdict(dict)
for r in read("data/processed/bulletin_policy_B_final*/02*"):
    k = r["candidate_key"]
    if k in d and g[k].startswith("C"):
        points[k][r["point_id"]] = re.sub(r"\s+", "", r["point_text"])
assert len(points) == 592
assert all(abs(sum(d[k].values()) - len(v)) < 1e-4 for k, v in points.items())
rates = {
    k: [
        sum(bool(re.search(p, t)) for t in v.values()) * 100 / len(v)
        for p in LANG.values()
    ]
    for k, v in points.items()
}
order = "C5 C4 C3 C2 C1".split()
ling = [
    [
        sum(v[j] for k, v in rates.items() if g[k] == key)
        / sum(g[k] == key for k in rates)
        for key in order
    ]
    for j in range(len(LANG))
]
for label, vs in zip(LANG, ling):
    print(label, *[round(v, 1) for v in vs])
out = []


def emit(s):
    out.append(s)


def txt(x, y, s, size=18, bold=False, color="ink", align="center"):
    style = r"\bfseries " if bold else ""
    emit(
        rf"\node[anchor={align},inner sep=0pt,text={color}] at ({x},{y}) {{\hei\fs{{{size}}}{{{size+3}}}{style}{s}}};"
    )


def box(x, y, w, h, color):
    emit(rf"\fill[{color}] ({x},{y}) rectangle ++({w},{h});")


def section(y, s, scale):
    box(26, y - 5.2, 379, 10.4, "pale")
    txt(29, y, s, 18, True, "navy", "west")
    txt(402, y, scale, 16, False, "navy", "east")


def table(head):
    keys = ["H1", "H2", "H3"] if head else order
    groups, a = profile(keys)
    names = (
        ["藍綠", "非藍綠曾參選", "非藍綠首次參選"]
        if head
        else ["年輕曾參選", "首次參選", "女性政治家族", "50 多歲曾參選", "60 歲以上"]
    )
    colors = (
        ["groupBlue", "groupOrange", "groupTeal"]
        if head
        else ["cYoung", "cFirst", "cFamily", "cFifties", "cSenior"]
    )
    cols = len(names)
    w = 303 / cols

    assert sum(map(len, groups)) == (77 if head else 592)
    base = {
        t: sum(v * len(gr) for v, gr in zip(values, groups)) / sum(map(len, groups))
        for t, values in a.items()
        if t and t != "待判"
    }
    summaries = (
        ["較重育兒和住房", "多談施政和教育", "聚焦施政與兩岸"]
        if head
        else [
            "重視行人與生活環境",
            "多談施政和教育",
            "重視育兒與休憩空間",
            "較常談市政與藝文",
            "重視防洪與道路安全",
        ]
    )
    short = {
        "產業、商業與招商": "產業與招商",
        "公共行政與財政": "行政與財政",
        "法律保障與司法": "法律與司法",
        "住宅供給與租賃": "住宅與租賃",
        "醫療與公共衛生": "醫療與公衛",
        "生育與育兒福利": "生育與育兒",
        "教學與學生支持": "教學與學生支持",
        "兩岸與國防政策": "兩岸與國防",
        "道路與行人安全": "道路與行人安全",
        "勞動、就業與創業": "就業與創業",
        "公園、生態與動物保護": "公園與生態保育",
        "水利、防洪與環境品質": "水利防洪與環境",
        "藝文、歷史與傳承": "藝文與歷史傳承",
    }
    top = 809 if head else 950
    step = 27 if head else 23
    box(26, top - 6, 379, 12, "pale")
    txt(53, top, "圖 3　縣市長" if head else "圖 4　六都議員", 17, True, "navy")
    origin = 208
    scale = 12 if head else 28
    txt(105, top, "低於平均的議題", 18, True, "lessTopic")
    txt(
        origin,
        top,
        "白字為全體平均（%）　｜　長條外為差距（百分點）".replace("%", r"\%"),
        17,
        True,
        "navy",
    )
    txt(311, top, "高於平均的議題", 18, True, "moreTopic")
    txt(372, top, "各群重點", 18, True, "navy")
    box(80, top + 6, 0.3, step * len(groups) + 1, "hair")
    for j, (name, group) in enumerate(zip(names, groups)):
        y = top + 7 + step * (j + 0.5)
        diffs = sorted((a[t][j] - base[t], t) for t in base)
        if j % 2:
            box(26, y - step / 2, 379, step, "pale!48")
        box(26, y - step / 2 + 2, 1.5, step - 4, colors[j])
        txt(54, y - 3.8, name, 18, True)
        txt(54, y + 4, f"{len(group)} 人", 16, False, "ink!80")
        box(338, y - step / 2, 0.3, step, "hair")
        txt(372, y, summaries[j], 18, True, "navy")
        for num in (0, 1):
            yy = y + (-5 if num == 0 else 5)
            for sign, (delta, t), col in [
                (-1, diffs[num], "lessTopic"),
                (1, diffs[-1 - num], "moreTopic"),
            ]:
                left = sign < 0
                txt(83 if left else 290, yy, short.get(t, t), 18, False, "ink", "west")
                length = abs(delta) * scale
                assert 14 < length < 87
                box(origin - length if left else origin, yy - 3.75, length, 7.5, col)
                txt(
                    origin + sign * 7.25,
                    yy,
                    f"{base[t]:.1f}" + r"\%",
                    15,
                    True,
                    "white",
                )
                txt(
                    origin + sign * (length + 2),
                    yy,
                    f"{delta:+.1f}",
                    17,
                    True,
                    col,
                    "east" if left else "west",
                )
        box(origin - 0.2, y - step / 2, 0.4, step, "ink!65")
    if head:
        emit(
            r"""\captionat{26}{901}{以行政與財政為例}{全體縣市長候選人的行政與財政政見平均占 9.3\%，藍綠群占 4.2\%，比全體平均低 \accentdata{lessTopic}{5.1 個百分點}。}"""
        )
        return
    section(1081, "怎麼寫　各群政見中使用下列字詞的比例", "每條可含多種用語")
    for i, (name, col) in enumerate(zip(names, colors)):
        x = 102 + i * w
        txt(x + (w - 2) / 2, 1093, name, 17, True, col + "!65!black")
    for j, (ix, label) in enumerate(
        [
            (5, "政績用語（持續、完工）"),
            (13, "感性詞（安心、友善）"),
            (4, "增設、擴大、提高"),
            (12, "英文字母或「智慧」"),
            (10, "口號分隔符號（｜、•）"),
            (7, "第一人稱（我、咱）"),
        ]
    ):
        y = 1103 + j * 9.2
        txt(27, y, label, 16, False, "ink", "west")
        for i, v in enumerate(ling[ix]):
            x = 102 + i * w
            box(x, y - 4.2, w - 2, 8.4, colors[i] + f"!{round(v*1.4+4)}")
            txt(x + (w - 2) / 2, y, f"{v:.1f}" + r"\%", 17, v == max(ling[ix]))
    emit(
        r"""\captionat{26}{1156}{用語差異}{年輕曾參選群最常寫政績，首次參選群最常用感性詞。六類用語的群間差異經 Holm 校正後均達顯著。}"""
    )


emit(
    r"""\definecolor{lessTopic}{HTML}{B5491B}
\definecolor{moreTopic}{HTML}{106785}
\subtitleat{26}{770}{縣市長三群：非藍綠兩群更常談政府怎麼管、錢怎麼用}
\captionat{26}{781}{政見輪廓怎麼讀}{各群依占比相差的百分點選出偏高、偏低各兩項。長條外的數字表示該群比同一公職全體平均高或低幾個百分點。兩圖刻度不同，請在同一圖內比較長條長度。}"""
)
table(True)
emit(r"""\divider{26}{925}
\subtitleat{26}{937}{六都議員五群：年輕曾參選群多談路安，女性政治家族群多談育兒}""")
table(False)
Path(__file__).with_name("policy-profiles-a1.tex").write_text("\n".join(out) + "\n")
