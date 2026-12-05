#!/usr/bin/env python3
"""Turn media_contacts_raw.json into the published directory data/media_contacts.json.
Keeps only desk/role emails (no individual reporters' addresses) and main/desk phone lines whose
surrounding text on the outlet's own page identifies them as newsroom/tips/corrections/main lines."""
import json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data")
sys.path.insert(0, HERE); from outlets_src import OUTLETS
GEN = re.compile(r'^(letters?|tips?|newstips?|sendtips|corrections?|news|newsroom|newsdesk|metrodesk|citydesk|editors?|editorial|feedback|info|press|pr|media|communications|publiceditor|public\.editor|ombuds\w*|opinion|oped|contact|contactus|standards|nytnews|readers?|accuracy|viewer|viewers|audience|community|readers\.rep|readerrep|ethics|letterstoeditor|wsjcontact|wsj\.ltrs)$', re.I)
def erole(local, ctx):
    l = local.lower()
    if re.search(r'correct|accura|standard|ombuds|publiceditor|public\.editor|readers?\.?rep|ethics', l): return "corrections"
    if re.search(r'letter|ltrs|opinion|oped', l): return "letters"
    if re.search(r'tip|desk|newsroom|^news$', l): return "tips"
    if re.search(r'^(press|pr|media|communications)$', l): return "press"
    if re.search(r'feedback|viewer|audience|readers?|community|contact|info|editors?|editorial', l): return "feedback"
    return "general"
PHONE_OK = re.compile(r'newsroom|news ?desk|city desk|metro desk|switchboard|main (number|line|office)|general (number|inquir)|tips?\b|tip line|editorial|correction|reader|newsroom|news department|assignment desk|story idea', re.I)
def prole(ctx):
    if re.search(r'correction|reader', ctx, re.I): return "corrections"
    if re.search(r'tip|story idea|assignment', ctx, re.I): return "tips"
    return "newsroom"
# Official X accounts for outlets whose homepage could not be machine-read (or linked a non-outlet account).
# These are the outlets' well-known official accounts; the profile URL itself is the source.
CURATED_X = {"ap":"AP","reuters":"Reuters","upi":"UPI","npr":"NPR","nyt":"nytimes","wsj":"WSJ","wapo":"washingtonpost","usatoday":"USATODAY",
 "politico":"politico","thehill":"thehill","axios":"axios","washtimes":"WashTimes","bloomberg":"business","forbes":"Forbes","semafor":"semafor",
 "dailysignal":"DailySignal","oan":"OANN","bostonglobe":"BostonGlobe","startribune":"StarTribune","orlandosentinel":"OrlandoSentinel","ajc":"ajc",
 "miamiherald":"MiamiHerald","freep":"freep","azcentral":"azcentral","baltsun":"baltimoresun","jaxtu":"jaxdotcom","staugrecord":"staugrecord",
 "newsmax":"newsmax","msnow":"MSNOW","cnbc":"CNBC","cbs":"CBSNews","abc":"ABC","pbs":"NewsHour","nbc":"NBCNews","cnn":"CNN","fox":"FoxNews"}
raw = {r["id"]: r for r in json.load(open(os.path.join(DATA, "media_contacts_raw.json")))}
out = []
for oid, name, typ, home, feeds, gn, extra in OUTLETS:
    r = raw.get(oid, {})
    emails, phones = [], []
    for c in r.get("contacts", []):
        if c["kind"] == "email":
            local, dom = c["value"].split("@", 1)
            if GEN.match(local) and not re.search(r'buzzfeed|gmail|yahoo|hotmail', dom):
                emails.append(dict(value=c["value"], role=erole(local, c["context"]), source_url=c["source_url"]))
        elif c["kind"] == "phone" and PHONE_OK.search(c["context"]):
            phones.append(dict(value=c["value"], role=prole(c["context"]), source_url=c["source_url"], context=c["context"][:160]))
    phones = phones[:3]
    xh = CURATED_X.get(oid) or r.get("x_handle")
    xsrc = ("curated: outlet's official account" if oid in CURATED_X else r.get("x_source_url"))
    pages = r.get("pages", [])
    out.append(dict(id=oid, name=name, type=typ, homepage=home, feeds=feeds, google_news_site=gn,
        x_handle=xh, x_url=f"https://x.com/{xh}" if xh else None, x_source=xsrc,
        emails=emails, phones=phones, pages=pages,
        verified_note=("Contacts machine-extracted from the outlet's own pages listed in source_url." if (emails or phones or pages)
                       else "Outlet's site blocks automated checks; use its homepage/contact page directly.")))
json.dump(dict(note="Official, published business contacts only (desk/role emails, main/desk lines, contact & tips & corrections & letters pages, official X account). No personal contacts.",
               outlets=out), open(os.path.join(DATA, "media_contacts.json"), "w"), indent=1)
print("outlets", len(out), "emails", sum(len(o["emails"]) for o in out), "phones", sum(len(o["phones"]) for o in out),
      "pages", sum(len(o["pages"]) for o in out), "with_any_direct", sum(1 for o in out if o["emails"] or o["phones"]))

# re-apply hand-verified contacts after any regeneration
import subprocess as _sp, sys as _sys, os as _os
_sp.run([_sys.executable, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "apply_verified_contacts.py")], check=False)
