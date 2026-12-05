#!/usr/bin/env python3
"""Idempotent merge of hand-verified contacts (scripts/contacts_curated.py) into the site data.
Run after any builder that regenerates contacts. Every value keeps the official page it came from."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import contacts_curated as C
D = os.path.join(HERE, "..", "data")
def L(f, default=None):
    try: return json.load(open(os.path.join(D, f)))
    except Exception: return default
def W(f, o): json.dump(o, open(os.path.join(D, f), "w"), indent=1, ensure_ascii=False)
CASE_AGENCIES = {"iryna-zarutska": ["cmpd", "meck-da", "usao-wdnc", "cats"], "jacky-liang": ["nypd-dcpi", "bk-da", "mta"]}

# outlets
m = L("media_contacts.json")
for o in m["outlets"]:
    have = {e["value"].lower() for e in o.get("emails", [])}
    for e in C.OUT_EMAILS.get(o["id"], []):
        if e["value"].lower() not in have: o.setdefault("emails", []).append(dict(e, checked=C.CHECKED)); have.add(e["value"].lower())
    o["phones"] = [dict(p, checked=C.CHECKED) for p in C.OUT_PHONES.get(o["id"], [])]
    o["form_only"] = not o.get("emails")
W("media_contacts.json", m)

# agencies
a = L("agency_contacts.json"); by = {x["id"]: x for x in a["agencies"]}
for aid, v in C.A.items():
    if aid in by:
        by[aid]["emails"] = [dict(x, checked=C.CHECKED) for x in v["emails"]]
        by[aid]["phones"] = [dict(x, checked=C.CHECKED) for x in v["phones"]]
for n in C.NEWA:
    x = by.get(n["id"], {}); x.update(n); x.setdefault("social", []); x["checked"] = C.CHECKED
    x["emails"] = [dict(y, checked=C.CHECKED) for y in n["emails"]]; x["phones"] = [dict(y, checked=C.CHECKED) for y in n["phones"]]
    by[n["id"]] = x
a["agencies"] = list(by.values()); W("agency_contacts.json", a)

# cards: company press/IR and Congress phones from official directories
cards = L("contact_cards.json"); cg = (L("congress.json") or {}).get("members", [])
def mem(last, st): return next((x for x in cg if x["last"] == last and x["state"] == st), None)
for key, (last, st) in {"rep-luna": ("Luna", "FL"), "rep-comer": ("Comer", "KY")}.items():
    x = mem(last, st); c = cards["cards"].get(key)
    if x and c: c["phone"] = x["phone"]; c["phone_source"] = x["source"]; c["office"] = x["office"]; c["email"] = None; c["form_only"] = True
for key, add in C.CARD_ADD.items():
    c = cards["cards"].get(key)
    if c and add: c.update(add)
W("contact_cards.json", cards)

# cases
cs = L("case_studies.json"); by = {x["id"]: x for x in a["agencies"]}
for case in cs["cases"]:
    ids = CASE_AGENCIES.get(case["id"])
    if not ids: continue
    case["contacts"] = []
    for i in ids:
        g = by[i]; pg = (g.get("pages") or [{}])[0]
        case["contacts"].append(dict(id=i, org=g["name"], emails=g["emails"], phones=g["phones"], web=pg.get("url"), form_only=not g["emails"]))
W("case_studies.json", cs)
print("applied", len(C.OUT_EMAILS), "outlet email sets;", len(C.OUT_PHONES), "outlet phone sets;", len(C.A) + len(C.NEWA), "agencies")
