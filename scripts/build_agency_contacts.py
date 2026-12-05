"""Scrape OFFICIAL agency pages for published contact points. Every value keeps its source page and the date checked.
Only role/desk emails, main/desk phone lines, web contact pages and official social links. No personal info."""
import json, os, re, sys, urllib.request, html, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from agency_pages import AGENCIES
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
TODAY = datetime.date.today().isoformat()
PHONE = re.compile(r"(?:\(\d{3}\)\s?|\b\d{3}[-.\s])\d{3}[-.\s]\d{4}\b")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(?:gov|us|org|com|net)\b")
ROLE = re.compile(r"media|press|pio|public ?information|records|open ?records|foia|internal|professional|standards|complaint|oversight|inspector|accountab|commission|council|clerk|main|general|info|contact|office|headquarters|communications|attorney|ucr|cjis|help|ask|dispatch|non-emergency", re.I)
def fetch(u):
    req = urllib.request.Request(u, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as r: return r.geturl(), r.read().decode("utf-8", "ignore")
out = []
for aid, name, jur, pages in AGENCIES:
    a = dict(id=aid, name=name, jurisdiction=jur, emails=[], phones=[], pages=[], social=[], checked=TODAY, failed=[])
    for role, u in pages:
        try: final, s = fetch(u)
        except Exception as e: a["failed"].append(dict(url=u, role=role, error=type(e).__name__ + ":" + str(e)[:60])); continue
        a["pages"].append(dict(role=role, url=final, checked=TODAY))
        for m in re.finditer(r'href="(https?://(?:www\.)?(?:x|twitter|facebook)\.com/[A-Za-z0-9_.\-]+)/?"', s):
            v = m.group(1)
            if re.search(r"/(share|sharer|intent|home|login|dialog|tr|plugins)\b", v): continue
            if v not in [x["value"] for x in a["social"]]: a["social"].append(dict(value=v, source_url=final, checked=TODAY))
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S))))
        for m in EMAIL.finditer(text + " " + " ".join(re.findall(r'mailto:([^"?]+)', s))):
            v = m.group(0).lower()
            if not ROLE.search(v.split("@")[0]): continue
            if v not in [x["value"] for x in a["emails"]]: a["emails"].append(dict(value=v, role=role, source_url=final, checked=TODAY))
        for m in PHONE.finditer(text):
            ctx = text[max(0, m.start() - 70): m.start()]
            if not ROLE.search(ctx): continue
            v = re.sub(r"[^\d]", "", m.group(0)); v = f"({v[:3]}) {v[3:6]}-{v[6:]}"
            if v not in [x["value"] for x in a["phones"]] and len(a["phones"]) < 6:
                a["phones"].append(dict(value=v, role=role, context=ctx.strip()[-60:], source_url=final, checked=TODAY))
    out.append(a)
    print(aid, "pages", len(a["pages"]), "emails", len(a["emails"]), "phones", len(a["phones"]), "social", len(a["social"]), "failed", [f["url"] for f in a["failed"]], flush=True)
json.dump(dict(note="Official published agency contact points only, scraped from each agency's own website. Every value lists its source_url and the date checked. No personal or home information.",
               checked=TODAY, agencies=out), open(os.path.join(HERE, "..", "data", "agency_contacts.json"), "w"), indent=1)

# re-apply hand-verified contacts after any regeneration
import subprocess as _sp, sys as _sys, os as _os
_sp.run([_sys.executable, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "apply_verified_contacts.py")], check=False)
# daily: refresh the Accused panels (new Blackout stories get an auto entry; hand-checked entries win)
for _s in ("build_accused.py",):
    _sp.run([_sys.executable, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), _s)], check=False)
