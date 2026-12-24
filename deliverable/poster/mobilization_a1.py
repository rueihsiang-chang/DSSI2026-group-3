"""Run from repository root. Rebuild the two A1 charts from the original poster cohort."""

import csv, collections, glob, re
from pathlib import Path


def rows(f):
    return csv.DictReader(open(glob.glob(f)[0], encoding="utf-8-sig"))


g = {}
for f, c, p in [
    ("finding/head_party3_cl*/cluster_labels*", "cluster_head_party3", "H"),
    ("data/processed/council_six_city_k5*", "cluster_k5", "C"),
]:
    g.update({r["candidate_key"]: p + r[c] for r in rows(f)})
base = "data/processed/master_social_content_codex_20261214/"


def good(r):
    return r["candidate_key"] in g and r["platform"] in ["Instagram", "Facebook"]


rs = [r for r in rows(base + "post_codes.csv") if good(r)]
rs = [
    r
    for r in rs
    if r["kind"] != "4"
    and (g[r["candidate_key"]].startswith("H") or r["evidence_kind"] == "主檔完整內文")
]
import hashlib, unicodedata

texts = {
    hashlib.sha256(r["caption_full"].encode()).hexdigest(): r["caption_full"]
    for r in rows("data/processed/master.csv")
}
print(
    "unmatched",
    [
        (r["candidate_key"], r["review_note"])
        for r in rs
        if r["caption_sha256"] not in texts
    ][:10],
)


# Non-exclusive indicators. Require electoral context for ambiguous calls to action.
def norm(t):
    return re.sub(r"[\s#_｜|，、：!！。]+", "", unicodedata.normalize("NFKC", t))


vote = re.compile(
    r"催票|拉票|固票|顧票|護票|搶票支持|集票|求票|集中.{0,4}選票|票投|投給|投下.{0,6}一票|投票支持|出門投票|返鄉投票|回家投票|(?:請|呼籲|號召|鼓勵|籲請|邀請|記得|一定要).{0,7}投票|票票入匭|(?:懇託|懇托|拜託|請託|懇請|懇求|惠賜|請大家|請您|敬請|呼籲|求).{0,8}(?:支持(?!者)|相挺|賜票|一票|投下|投票|牽票|選票)|唯一支持|賜票|牽票|支持[一二三四五六七八九十0-9]+號|(?:懇託|懇托|請託)(?:$|連任|選民|鄉親)|支持.{0,6}(?:當選|連任)|凍蒜|凍算"
)
endorse = re.compile(
    r"助選|輔選|站[台臺](?!灣|北|中|南|東|電|鐵|車)|公開力挺|公開支持|表態支持|聯合推薦|推薦影片|推薦短片|(?:議員|市長|縣長|立委|總統|黨主席|名人|藝人|候選人|鄉長|主席|委員|院長|前部長|里長).{0,8}(?:推薦|相挺|力挺|背書|支持我)|(?:推薦|力挺|背書).{0,8}(?:當選|連任|候選人|參選人)|(?:感謝|謝謝|感恩).{1,14}(?:現身力挺|錄製推薦|大力推薦|公開相挺|跨黨相挺|親自推薦)"
)
race = re.compile(
    r"選情|選戰.{0,6}(?:告急|緊繃|膠著)|(?:票數|選票|選舉|勝選|領先|落後|支持度|對手|選前|選戰|封關).{0,12}民調|民調.{0,12}(?:領先|落後|支持度|差距|勝負|數字|選情|封關|勝選|棄保|對手)|棄保|分票|配票|票源|告急搶救|(?:搶救|守住|力拚|拚|爭取|保住|搶下).{0,6}(?:席次|過半|議席|[一二三四五六七八九十0-9]席)|穩上|穩當選|選票集中|席次最大化|關鍵一席|選區告急|搶救.{0,4}(?:新人|候選人|議員)"
)
promo = re.compile(
    r"選戰.{0,6}倒數|競選(?:號碼|號次|口號|標語|主視覺|廣告|文宣|影片|短片|歌曲|主題曲|看板|旗幟|小物|背心|海報|宣傳|布條|公報|飄帶|貼紙|戰車|車隊|宣傳車|CF)|選舉(?:號碼|號次|口號|文宣|廣告|影片|歌曲|看板|公報|宣傳)|候選(?:人)?號(?:次|碼)|抽(?:中|到|出).{0,4}號|抽籤.{0,6}號|號次|競總文宣|宣傳.{0,4}號碼|(?:競選|參選|選戰)發表會|(?:宣布|宣佈|正式|登記|投入|宣布登記)參選|參選宣言|(?:市長|縣長|議員|候選人|請投|票投|支持|圈選|記住|認明|認清|投給|選票|選舉|拜託|選區|我是|連任)(?:候選人)?(?:第)?[0-9一二三四五六七八九十]{1,3}號|(?<![0-9月])[0-9一二三四五六七八九十]{1,2}號(?:市議員|市長|縣長|議員|候選人|凍蒜)"
)
mobilize = re.compile(
    r"(?:邀請|邀您|誠邀|號召|歡迎|一起來|作伙來|相約|請參加|出席相挺|集合|邀約|相見|不見不散).{0,20}(?:造勢|選前之夜|競總成立|競選總部成立|後援會成立|掃街|車掃|團結大會|誓師大會|助選|挺進議會)|(?:造勢|選前之夜|競總成立|競選總部成立|後援會成立|掃街|車掃|誓師大會).{0,20}(?:相見|不見不散|邀請|邀您|歡迎|集合|站出來|一起來|來相挺|等你|等您)|(?:招募|加入|徵求|募集).{0,6}(?:競選志工|助選員|助選團|監票|催票團|後援會|志工團隊|掃街團隊)|(?:競選|選舉|競總|助選|監票).{0,6}(?:志工招募|徵求志工|招募志工)|(?:幫忙|協助|請|拜託|懇請).{0,5}(?:分享|轉發|轉傳).{0,10}(?:選舉|競選|政見|文宣|催票|拉票|候選人|號次|支持)"
)
names = {
    r["candidate_name"]
    for r in rows(base + "candidate_platform_roster.csv")
    if good(r) and len(r["candidate_name"]) >= 3
}
persons = re.compile(
    "(?:推薦|力挺|背書|票投|相挺)(?:"
    + "|".join(map(re.escape, names))
    + ")|(?:"
    + "|".join(map(re.escape, names))
    + ")(?:推薦|力挺|背書|相挺)"
)


def code(r):
    note = norm(r["review_note"])
    t = norm(texts[r["caption_sha256"]])
    # Preserve the boundary between the full text and coding note.
    z = note + "\n" + t
    a = bool(
        vote.search(z)
        or re.search(
            "求支持|請求支持|拜託支持|請支持|請託支持|呼籲支持|爭取選票|投票動員|呼籲投票|支持連任",
            note,
        )
    )
    if re.search("罷免|公投", note) and not re.search(
        "號次|連任|候選人|選舉|選戰", note
    ):
        a = False
    b = bool(
        endorse.search(z)
        or persons.search(note)
        or any(n in names for n in re.findall(r"(?:推薦|力挺|相挺|背書)(...)", t))
        or re.search(
            "(?:感謝|轉述|分享|引述|引用|刊登|宣傳|致謝|傳達).{1,8}推薦|他人推薦|推薦.{0,5}參選|政治人物背書",
            note,
        )
        and not re.search("年輕藝人|美食|景點|店家|小吃|展覽|餐廳|遊程", note)
    )
    c = bool(race.search(z) or re.search("民調|選舉告急|席次布局|搶救新人", note))
    d = bool(
        promo.search(z)
        or re.search(
            "宣傳.{0,6}號|候選人自介|競選口號|選戰口號|宣傳參選|選號|選舉標語|號碼宣傳",
            note,
        )
    )
    e = bool(
        mobilize.search(z)
        or (a or b or c or d)
        and re.search(
            "(?:請|拜託|煩請|幫忙|協助|懇請|邀請).{0,5}(?:轉傳|分享出去|轉發|廣傳|分享這支影片)|(?:加入|招募|募集).{0,4}志工",
            z,
        )
    )
    return any((a, b, c, d, e))


# Only split original Other posts.
assert len(rs) == 41117 and all(r["caption_sha256"] in texts for r in rs)
assert len({(r["candidate_key"], r["platform"], r["post_url"]) for r in rs}) == len(rs)
labels = [
    "藍綠",
    "非藍綠曾參選",
    "非藍綠首次參選",
    "年輕曾參選",
    "首次參選",
    "女性政治家族",
    "50 多歲曾參選",
    "60 歲以上",
]
colors = [
    "policy!75!black",
    "activity!75!black",
    "red!75!black",
    "appeal",
    "gray!75!black",
]
out = []
for i, k in enumerate("H1 H2 H3 C5 C4 C3 C2 C1".split()):
    if i in (0, 3):
        y = 735 if i == 0 else 863
        out.append(rf"\fill[pale] (435,{y-6}) rectangle (814,{y+6});")
        for x, col, name in zip(
            [460, 533, 612, 685, 758],
            colors,
            ["政策議題", "行動／活動", "個人生活", "選舉動員", "其他"],
        ):
            out.append(
                rf"\fill[{col}] ({x},{y-3}) rectangle ++(8,6);\node[anchor=west] at ({x+9},{y}) {{\hei\bfseries\fs{{19}}{{22}}{name}}};"
            )
    q = [r for r in rs if g[r["candidate_key"]] == k]
    n = len(q)
    people = len({r["candidate_key"] for r in q})
    c = collections.Counter(r["kind"] for r in q)
    m = sum(code(r) for r in q if r["kind"] == "3")
    counts = [c["1"], c["0"], c["2"], m, c["3"] - m]
    assert (
        min(counts) >= 0
        and sum(counts) == n == [11011, 2263, 609, 5351, 6158, 7000, 5300, 3425][i]
    )
    print(k, n, counts, round(100 * m / n, 2))
    y = [752, 771, 790, 880, 899, 918, 937, 956][i]
    if i >= 3:
        group_color = ["cYoung", "cFirst", "cFamily", "cFifties", "cSenior"][i-3]
        out.append(rf"\fill[{group_color}] (435,{y-5}) rectangle ++(2,10);")

    out.append(
        rf"\node[anchor=east] at (501,{y}) {{\hei\fs{{20}}{{23}}{labels[i]}}};\node[anchor=west] at (758,{y}) {{\hei\fs{{19}}{{22}}{n:,} 篇／{people} 人}};"
    )
    x = 502
    for col, num in zip(colors, counts):
        w = 255 * num / n
        font = 15 if w < 12 else 20
        out.append(
            rf"\fill[{col},draw=white] ({x:.4f},{y-6}) rectangle ++({w:.4f},12);\node[white,inner sep=0pt] at ({x+w/2:.4f},{y}) {{\latin\bfseries\fs{{{font}}}{{22}}{100*num/n:.0f}\%}};"
        )
        x += w
Path(__file__).with_name("mobilization-a1.tex").write_text("\n".join(out) + "\n")
