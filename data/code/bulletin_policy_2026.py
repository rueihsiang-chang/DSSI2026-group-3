"""Build candidate-level measures from the frozen 2026 bulletin coding decisions."""
from collections import Counter
from difflib import SequenceMatcher
from functools import lru_cache
import re
import unicodedata

TOPICS = {"T":"交通","H":"住宅","W":"社福","E":"教育","B":"經濟","V":"環境",
          "G":"治理","D":"兩岸國防","O":"其他"}
SCOPES = {"地方","全國","待判"}
MODEL_TOPIC = {v:k for k,v in TOPICS.items()}
ALT_TOPICS = {"社福與健康":"社福","社會福利":"社福","經濟與農業":"經濟","環境與能源":"環境",
              "两岸国防":"兩岸國防","兩岸與國防":"兩岸國防","醫療":"社福","農業":"經濟","產業":"經濟","觀光":"經濟","文化":"其他","勞動":"經濟","生育":"社福","托育":"社福","養育":"社福","就學":"教育","財政":"治理","體育":"其他","健康":"社福","能源":"環境","國防":"兩岸國防","社會福利與醫療":"社福"}
TOPIC_COLS = ["S10_"+k for k in TOPICS]

@lru_cache(maxsize=256)
def fold_with_map(text):
    characters = []
    offsets = []
    for i,original in enumerate(text):
        for char in unicodedata.normalize("NFKC",original).casefold():
            if char.isalnum():
                characters.append(char.replace("台","臺"))
                offsets.append(i)
    return "".join(characters), offsets

@lru_cache(maxsize=768)
def locate(text, raw):
    """Return the actual OCR/text-layer span, never substitute model wording for evidence."""
    source, offsets = fold_with_map(text)
    query, _ = fold_with_map(raw)
    if not query or not source:
        return "",None,None,0.0
    start=source.find(query)
    if start>=0:
        lo,hi=offsets[start],offsets[start+len(query)-1]+1
        return text[lo:hi],lo,hi,1.0
    # OCR line wraps and inserted/deleted characters are common. Rank anchored
    # windows and expose both strings for audit whenever the match is inexact.
    matcher=SequenceMatcher(None,query,source,autojunk=False)
    anchor=matcher.find_longest_match()
    if anchor.size<min(3,len(query)):
        return "",None,None,0.0
    origin=anchor.b-anchor.a
    best=(0.0,0,0)
    wiggle=min(8,max(2,len(query)//3))
    for start in range(max(0,origin-wiggle), min(len(source),origin+wiggle+1)):
        for end in range(max(start+1,start+len(query)-wiggle),min(len(source),start+len(query)+wiggle)+1):
            ratio=SequenceMatcher(None,query,source[start:end],autojunk=False).ratio()
            if ratio>best[0]:
                best=ratio,start,end
    score,start,end=best
    if not end: return "",None,None,0.0
    lo,hi=offsets[start],offsets[end-1]+1
    return text[lo:hi],lo,hi,score

def parse_model(text):
    entries=[]
    for line in text.strip().splitlines():
        line=line.strip().strip("\x60").strip()
        if not line or line in {"無政見","待核","NONE"}:continue
        parts = [p.strip().strip("*") for p in re.split(r"[|｜]",line.strip("|｜"))]
        if len(parts)>3 and parts[-1] in SCOPES:
            parts=["｜".join(parts[:-2]),*parts[-2:]]
        if len(parts)!=3:
            entries.append(dict(anchor=line,topic="",scope="",format_ok=False))
            continue
        quote,topic,scope=parts
        quote=re.sub(r"^(?:[-*•]\s+|\d+[.、)]\s*)","",quote).strip().strip("「」“”\"")
        tag=MODEL_TOPIC.get(ALT_TOPICS.get(topic,topic),"")
        entries.append(dict(anchor=quote,topic=tag,scope=scope,format_ok=bool(tag and scope in SCOPES)))
    return entries

def accepted_record(topic,scope,anchor,evidence,method,lo=None,hi=None,score=None):
    if topic not in TOPICS or scope not in SCOPES or not evidence.strip():raise ValueError((topic,scope,evidence))
    return dict(topic_code=topic,S10_topic=TOPICS[topic],S10_scope=scope,coding_anchor=anchor,
                source_evidence=evidence,source_start=lo,source_end=hi,match_score=score,
                decision=method)

def code_record(record):
    text=record["source_text"]
    if record.get("direct_claims") is not None:
        return record["direct_claims"],[]
    accepted=[]; unresolved=[]; seen=set()
    if record.get("done_reason")=="length":unresolved.append({"reason":"模型輸出長度上限"})
    if not record.get("model_response","").strip() or record["model_response"].strip()=="待核":
        unresolved.append({"reason":"來源或模型待核"});return [],unresolved
    for pos,entry in enumerate(parse_model(record["model_response"]),1):
        correction=record.get("edits",{}).get(str(pos))
        if correction=="drop":continue
        if correction:
            entry={**entry,**correction,"format_ok":True}
        quote=entry["anchor"]
        if not entry["format_ok"]:
            unresolved.append({"line":pos,"reason":"格式或標籤待核","text":quote});continue
        evidence,lo,hi,score=locate(text,quote)
        if not evidence or (score<0.84 and not (correction and correction.get("allow_match"))):
            unresolved.append({"line":pos,"reason":"原文未定位","text":quote,"nearest":evidence,"score":round(score,3)});continue
        key=fold_with_map(evidence)[0]
        if key in seen:continue
        seen.add(key)
        method="文字複核" if correction else ("模型＋原文吻合" if score==1 else "模型＋近似定位")
        accepted.append(accepted_record(entry["topic"],entry["scope"],quote,evidence,method,lo,hi,round(score,4)))
    return accepted,unresolved

def aggregate(corpus, annotation):
    import pandas as pd
    source={r["candidate_key"]:r for r in annotation["cards"]}
    if len(source)!=len(annotation["cards"]):raise ValueError("Duplicate coding key")
    if set(source)!=set(corpus.loc[corpus.card_id.ne(""),"candidate_key"]):raise ValueError("Bulletin coverage changed")
    ledger=[];candidates=[];queue=[]
    for row in corpus.to_dict("records"):
        key=row["candidate_key"]
        common={k:row[k] for k in ("candidate_key","candidate_name","county_city","office_type","card_id","file","page","source_url")}
        record=source.get(key)
        claims,pending=code_record(record) if record else ([],[])
        if record and record["card_id"]!=row["card_id"]:raise ValueError(key)
        if record and record.get("limited"):pending.append({"reason":record["limited"]})
        topics=Counter(c["topic_code"] for c in claims)
        levels=Counter(c["S10_scope"] for c in claims)
        n=len(claims)
        status=("無公報" if not record else "部分待核" if pending else "已編碼" if n else "未辨認出獨立主張")
        complete=bool(record) and not pending
        ties=[TOPICS[k] for k in TOPICS if n and topics[k]==max(topics.values())]
        # Only whole-card denominators produce primary measures.
        values=dict(coding_status=status,accepted_claims=n if record else None,unresolved_items=len(pending) if record else None,
                    S5_promise_count=n if complete else None,
                    S6_largest_topic_share=max(topics.values())/n if complete and n else None,
                    S7_national_issue_share=levels["全國"]/n if complete and n and not levels["待判"] else None,
                    S7_lower=levels["全國"]/n if complete and n else None,
                    S7_upper=(levels["全國"]+levels["待判"])/n if complete and n else None,
                    national_claims=levels["全國"] if record else None,scope_unknown=levels["待判"] if record else None,
                    largest_topics="、".join(ties) if complete else "",
                    text_source=record["source_method"] if record else "",upstream_review=row["review_priority"],
                    review_note=(record.get("layout_note","") if record else ""))
        for k in TOPICS:values["S10_"+k]=topics[k] if complete else None
        candidates.append({**common,**values})
        for i,c in enumerate(claims,1):
            ledger.append({**common,"claim_id":key+"::p"+str(i).zfill(3),**c})
        queue.extend({"candidate_key":key,"candidate_name":row["candidate_name"],**item} for item in pending)
    return pd.DataFrame(candidates),pd.DataFrame(ledger),queue
