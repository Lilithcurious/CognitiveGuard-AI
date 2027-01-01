import unicodedata, re, math
from collections import defaultdict
def normalize(s):
    return " ".join(re.findall(r"\w+",unicodedata.normalize("NFKC",str(s)).casefold()))
def run(data):
    topics=defaultdict(list); records=[]; seen=set()
    for item in data["attempts"]:
        ident=item["id"]
        if ident in seen: raise ValueError("Tentativa duplicada")
        seen.add(ident)
        confidence=float(item["confidence"])
        if not math.isfinite(confidence) or not 0<=confidence<=1: raise ValueError("Confiança deve estar entre 0 e 1")
        expected=[normalize(x) for x in item["accepted"] if normalize(x)]
        if not expected: raise ValueError("Gabarito vazio")
        correct=normalize(item["answer"]) in expected
        brier=(confidence-int(correct))**2
        priority="high" if not correct and confidence>=0.75 else "review" if not correct or confidence<0.5 else "maintain"
        record={"id":ident,"topic":item["topic"],"correct":correct,"confidence":confidence,"brier":round(brier,6),"priority":priority}
        records.append(record); topics[item["topic"]].append(record)
    summary=[{"topic":k,"accuracy":round(sum(r["correct"] for r in v)/len(v),4),"mean_confidence":round(sum(r["confidence"] for r in v)/len(v),4),"attempts":len(v)} for k,v in sorted(topics.items())]
    queue=[r["id"] for r in sorted(records,key=lambda r:({"high":0,"review":1,"maintain":2}[r["priority"]],-r["brier"],r["id"])) if r["priority"]!="maintain"]
    return {"attempts":records,"topics":summary,"brier_score":round(sum(r["brier"] for r in records)/len(records),6) if records else None,"review_queue":queue,"scope":"Learning feedback only, not psychological assessment."}
