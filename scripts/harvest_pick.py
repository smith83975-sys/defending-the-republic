#!/usr/bin/env python3
"""Pick newsroom-relevant values from contact_harvest.json. Rules only; every value keeps the URL of the page where it was read."""
import json, re, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = json.load(open(f"{R}/data/raw/contact_harvest.json"))["rows"]
OK = re.compile(r"^(tips?|news|newsroom|news\.tips|newstips|newsdesk|corrections?|correction|editor|editors|letters?|ltrs|feedback|standards|ethics|ombudsman|publiceditor|readersrep|readers?|press|media|mediarelations|pressoffice|contact|info|contactus|comments|desk|city|metro|local|nationaldesk|newsmanager|inquiries|inquiry\d*|contact\.[a-z]+|[a-z]+\.tips|tips\.[a-z]+|news[a-z]*|newsroom[a-z]*)$", re.I)
NO = re.compile(r"advert|classified|subscri|help|support|android|ipad|iphone|licens|donate|legacy|career|jobs|hr$|privacy|legal|billing|sales|circulation|obit|death|delivery|customer|sentry|protonmail|gmail|yahoo|@(wix|example)|pitch|marketing|events|sponsor|permission|reprint|syndic|archive|photo|vendor|payroll|ads@|partner|membership", re.I)
ROLE = [("corrections?|standards|ethics|ombud|publiceditor|readersrep|readers?$", "corrections"), ("letters?|ltrs", "letters"), ("tips?|\\.tips|tips\\.", "tips"), ("press|media|inquir|comms", "press"), ("feedback|comments|contact|info", "feedback")]
PHOK = re.compile(r"newsroom|news desk|main|switchboard|general|headquarters|tips|hotline|press|media|phone|tel\b|call us|contact", re.I)
PHNO = re.compile(r"advertis|classified|subscri|delivery|customer|circulation|fax|obit|death|technical|billing|sales|donat|member|pledge|reader service|account|print or digital|business office", re.I)
out = {}
for r in h:
    ems = {}; phs = {}
    for p in r["pages"]:
        dom = re.sub(r"^https?://(www\.)?", "", p["url"]).split("/")[0]
        for e in p["emails"]:
            e = e.strip().lower(); lp = e.split("@")[0]
            if NO.search(e) or not OK.match(lp): continue
            role = next((v for k, v in ROLE if re.search(k, lp)), "feedback")
            ems.setdefault(e, dict(value=e, role=role, source_url=p["url"]))
        for x in p["phones"]:
            c = x["context"]
            if PHNO.search(c) or not PHOK.search(c): continue
            ph = x["value"]; phs.setdefault(ph, dict(value=ph, role=("newsroom" if re.search("newsroom|news desk|tips|hotline", c, re.I) else "main"), source_url=p["url"], context=c.strip()))
        for t in p["tel_links"]:
            d = re.sub(r"\D", "", t); d = d[1:] if len(d) == 11 and d[0] == "1" else d
            if len(d) == 10: pass
    out[r["id"]] = dict(emails=list(ems.values()), phones=list(phs.values()))
json.dump(out, open(f"{R}/data/raw/harvest_picked.json", "w"), indent=1)
for k, v in out.items():
    if v["emails"] or v["phones"]:
        print(k, "|", ", ".join(f"{e['value']}({e['role']})" for e in v["emails"][:6]), "|", ", ".join(f"{p['value']}[{p['context'][-30:]}]" for p in v["phones"][:3]))
