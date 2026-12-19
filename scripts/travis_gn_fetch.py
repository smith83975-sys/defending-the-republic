"""Find the first story per outlet about the Pensacola, FL killing of Ashley Travis (38) and her 10-year-old son (accused Antwan Edwards, 48; Dec. 9, 2026; pretrial detention ordered Dec. 18, 2026) via Google News site: searches.
Writes data/raw/travis_gnews.json (raw; not published). Serialized with a pause to avoid 429s."""
import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, time, re, os
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_m = json.load(open(os.path.join(ROOT, "data/media_contacts.json")))
outs = _m["outlets"] if isinstance(_m, dict) else _m
sites = {o["google_news_site"]: o["id"] for o in outs if o.get("google_news_site")}
LOCAL = {
    "weartv.com": "L:WEAR TV (ABC 3)",
    "pnj.com": "L:Pensacola News Journal",
    "fox10tv.com": "L:FOX10 News (WALA)",
    "wkrg.com": "L:WKRG News 5",
    "northescambia.com": "L:NorthEscambia.com",
    "mynbc15.com": "L:NBC 15 (WPMI)",
    "cbsnews.com": "cbs",
    "nbcnews.com": "nbc",
}
for k, v in LOCAL.items():
    sites.setdefault(k, v)
EXTRA = {
    "nytimes.com": "nyt", "washingtonpost.com": "wapo", "wsj.com": "wsj", "foxnews.com": "fox",
    "nypost.com": "nypost", "abcnews.com": "abc", "abcnews.go.com": "abc", "npr.org": "npr", "pbs.org": "pbs",
    "latimes.com": "latimes", "politico.com": "politico", "thehill.com": "thehill", "axios.com": "axios",
    "bloomberg.com": "bloomberg", "time.com": "time", "businessinsider.com": "bi",
    "newsweek.com": "newsweek", "dailywire.com": "dailywire", "breitbart.com": "breitbart",
    "dailycaller.com": "dailycaller", "newsmax.com": "newsmax",
    "washingtonexaminer.com": "examiner", "washingtontimes.com": "washtimes",
    "msnbc.com": "msnow", "cnbc.com": "cnbc",
}
for k, v in EXTRA.items():
    sites.setdefault(k, v)

PREV = os.path.join(ROOT, "data/raw/travis_gnews.json")
prev = json.load(open(PREV)) if os.path.exists(PREV) else {}

def gn(q):
    u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    for i in range(4):
        try:
            return ET.fromstring(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=25).read())
        except Exception:
            time.sleep(3 * (i + 1))
    return None

out = dict(prev)
for site, oid in sites.items():
    if site in prev and not prev[site].get("errors"):
        continue
    res = []
    queries = [
        f'("Antwan Edwards" OR "Ashley Travis" Pensacola OR ("Hernandez Street" Pensacola shooting) OR ("Escambia County" "13 prior felonies")) site:{site} after:2026-12-08',
    ]
    for q in queries:
        r = gn(q)
        time.sleep(0.9)
        if r is None:
            res.append({"error": q})
            continue
        for it in r.iter("item"):
            t = it.findtext("title") or ""
            pd = it.findtext("pubDate")
            src = it.find("source")
            res.append(dict(
                title=t,
                link=it.findtext("link"),
                date=parsedate_to_datetime(pd).isoformat() if pd else None,
                src=src.get("url") if src is not None else None,
            ))
    ok = [x for x in res if x.get("date") and re.search(r"Antwan Edwards|Ashley Travis|Hernandez Street|Escambia.*double|Pensacola.*double|mom.*son.*Pensacola|mother.*son.*Escambia|13 prior felonies", x["title"], re.I)]
    ok.sort(key=lambda x: x["date"])
    out[site] = dict(oid=oid, n=len(ok), earliest=ok[:5], errors=[x for x in res if "error" in x])
    if ok or out[site]["errors"]:
        print(site, oid, len(ok), ok[0]["date"][:16] if ok else "ERR", (ok[0]["title"][:75] if ok else ""), flush=True)

os.makedirs(os.path.join(ROOT, "data/raw"), exist_ok=True)
json.dump(out, open(PREV, "w"), indent=1)
print("TOTAL SITES CHECKED:", len(out), "WITH HITS:", sum(1 for v in out.values() if v["n"] > 0), "ERRORS:", sum(1 for v in out.values() if v["errors"]))
