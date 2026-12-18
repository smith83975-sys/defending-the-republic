"""Find the first story per outlet about the Haight-Ashbury Bible study killings (Eugene Wong & Sue Brown; accused Ronald Joseph Lafaye; Dec 11, 2026) via Google News site: searches.
Writes data/raw/wong_brown_gnews.json (raw; not published). Serialized with a pause to avoid 429s."""
import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, time, re, os
from email.utils import parsedate_to_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_m = json.load(open(os.path.join(ROOT, "data/media_contacts.json")))
outs = _m["outlets"] if isinstance(_m, dict) else _m
sites = {o["google_news_site"]: o["id"] for o in outs if o.get("google_news_site")}
LOCAL = {
    "sfstandard.com": "L:The San Francisco Standard",
    "sfchronicle.com": "L:San Francisco Chronicle",
    "sfgate.com": "L:SFGATE",
    "abc7news.com": "L:ABC7 San Francisco (KGO)",
    "nbcbayarea.com": "L:NBC Bay Area",
    "ktvu.com": "L:KTVU FOX 2",
    "kron4.com": "L:KRON4",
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

PREV = os.path.join(ROOT, "data/raw/wong_brown_gnews.json")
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
        f'("Ronald Lafaye" OR "Eugene Wong" OR "Haight-Ashbury" "Bible study") site:{site} after:2026-12-10',
    ]
    for q in queries:
        r = gn(q)
        time.sleep(1.5)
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
    ok = [x for x in res if x.get("date") and re.search(r"Lafaye|Bible study|Haight-Ashbury|Haight|Central Avenue|Eugene Wong|Sue Brown", x["title"], re.I)]
    ok.sort(key=lambda x: x["date"])
    out[site] = dict(oid=oid, n=len(ok), earliest=ok[:3], errors=[x for x in res if "error" in x])
    if ok or out[site]["errors"]:
        print(site, oid, len(ok), ok[0]["date"][:16] if ok else "ERR", (ok[0]["title"][:75] if ok else ""), flush=True)

os.makedirs(os.path.join(ROOT, "data/raw"), exist_ok=True)
json.dump(out, open(PREV, "w"), indent=1)
print("TOTAL SITES CHECKED:", len(out), "WITH HITS:", sum(1 for v in out.values() if v["n"] > 0), "ERRORS:", sum(1 for v in out.values() if v["errors"]))
