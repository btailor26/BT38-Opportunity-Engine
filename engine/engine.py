#!/usr/bin/env python3
import json, re
from pathlib import Path
from datetime import datetime, timezone
try:
    from .intake import Memory, review
except ImportError:
    from intake import Memory, review

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"
INBOX=ROOT/"inbox"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def norm(s):
    return re.sub(r"[^a-z0-9]+","",str(s).lower())

def known_names(prospects):
    names=set()
    for p in prospects:
        names.add(norm(p.get("company","")))
        for a in p.get("aliases",[]): names.add(norm(a))
    return {x for x in names if x}

def gate(candidate,key):
    return str(candidate.get("gates",{}).get(key,"")).upper()=="PASS"

def process():
    policy=load(ROOT/"config/policy.json")
    state=load(DATA/"prospects.json")
    inbox=load(INBOX/"candidates.json")
    prospects=state["prospects"]
    memory=Memory.from_root(ROOT)
    results=[]
    pending=[]

    for c in inbox.get("candidates",[]):
        company=str(c.get("company","")).strip()
        if not company:
            results.append({"company":"","decision":"REJECTED","reason":"anonymous company"})
            continue
        decision=review(c,memory,policy,allow_recruitment=c.get("approved_route")=="recruiter_immediate_contract")
        if decision["decision"] != "READY_FOR_QUALIFICATION":
            results.append({"company":company,**decision})
            if decision["decision"] in ("HOLD","RESEARCH_REQUIRED","CONTENT_RESEARCH_ONLY"):
                pending.append(c)
            continue

        missing=[g for g in policy["gates"] if not gate(c,g)]
        due=c.get("due_diligence",{})
        # An explicit attempted/unknown record is required for every section;
        # absent research is never replaced by passing self-asserted gate flags.
        missing += ["due_diligence."+k for k in policy["mandatory_company_due_diligence"]["sections"]
                    if not isinstance(due,dict) or not isinstance(due.get(k),dict) or not due[k].get("status")]
        if not c.get("contact_source") or not c.get("contact_route_verified"):
            missing.append("verified_contact_evidence")
        if missing:
            c["status"]="RESEARCHED"
            c["qualification_missing"]=missing
            decision="HOLD"
        else:
            c["status"]="CONTACT_READY"
            c["qualification_missing"]=[]
            decision="CONTACT_READY"

        c["engine_checked_at"]=datetime.now(timezone.utc).isoformat()
        if missing:
            pending.append(c)
        else:
            prospects.append(c)
            memory.add(c)
        results.append({"company":company,"decision":decision,"missing":missing})

    state["prospects"]=prospects
    DATA.joinpath("prospects.json").write_text(json.dumps(state,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    INBOX.joinpath("candidates.json").write_text(json.dumps({"candidates":pending},indent=2)+"\n",encoding="utf-8")
    return results

if __name__=="__main__":
    for r in process():
        print(json.dumps(r,ensure_ascii=False))
