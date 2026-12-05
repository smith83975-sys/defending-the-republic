#!/usr/bin/env python3
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def L(f): return json.load(open(f"{R}/data/{f}"))
def has(x, k):
    v = x.get(k); return bool(v) if isinstance(v, list) else bool(v)
out = {}
o = L("media_contacts.json")["outlets"]
out["outlets"] = dict(total=len(o), email=sum(1 for x in o if x.get("emails")), phone=sum(1 for x in o if x.get("phones")), both=sum(1 for x in o if x.get("emails") and x.get("phones")))
c = L("contact_cards.json")["cards"]
em = lambda x: bool(x.get("emails") or x.get("email") or x.get("press_email")); ph = lambda x: bool(x.get("phones") or x.get("phone"))
out["cards"] = dict(total=len(c), email=sum(1 for x in c.values() if em(x)), phone=sum(1 for x in c.values() if ph(x)))
a = L("agency_contacts.json")["agencies"]
out["agencies"] = dict(total=len(a), email=sum(1 for x in a if x.get("emails")), phone=sum(1 for x in a if x.get("phones")))
cs = L("case_studies.json"); cs = cs["cases"] if isinstance(cs, dict) else cs
k = [y for x in cs for y in (x.get("contacts") or [])]
out["case_contacts"] = dict(total=len(k), email=sum(1 for y in k if y.get("emails") or y.get("email")), phone=sum(1 for y in k if y.get("phones") or y.get("phone")))
if os.path.exists(f"{R}/data/congress.json"):
    m = L("congress.json")["members"]; out["congress"] = dict(total=len(m), phone=sum(1 for x in m if x.get("phone")), email=0, form=sum(1 for x in m if x.get("form")))
# verified value counts
out["values"] = dict(outlet_emails=sum(len(x.get("emails", [])) for x in o), outlet_phones=sum(len(x.get("phones", [])) for x in o))
print(json.dumps(out, indent=1))
if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], "w"), indent=1)
