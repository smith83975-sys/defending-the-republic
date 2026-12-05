"""Find the first story per outlet about Jacky Jie Cai Liang (Brooklyn, Nov 25, 2026) via Google News site: searches.
Writes data/raw/liang_gnews.json (raw; not published). Serialized with a pause to avoid 429s."""
import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, time, re, os
from email.utils import parsedate_to_datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_m = json.load(open(os.path.join(ROOT, "data/media_contacts.json"))); outs = _m["outlets"] if isinstance(_m, dict) else _m
sites = {o["google_news_site"]: o["id"] for o in outs if o.get("google_news_site")}
LOCAL = {"abc7ny.com": "L:ABC7 New York (WABC)", "nbcnewyork.com": "L:NBC New York", "gothamist.com": "L:Gothamist", "pix11.com": "L:PIX11", "nydailynews.com": "L:New York Daily News",
         "amny.com": "L:amNewYork", "documentedny.com": "L:Documented", "theguardian.com": "L:The Guardian", "thecity.nyc": "L:THE CITY", "nbcnews.com": "nbc", "cbsnews.com": "cbs",
         "sing tao": None}
LOCAL.pop("sing tao")
for k, v in LOCAL.items(): sites.setdefault(k, v)
EXTRA = {"nytimes.com": "nyt", "washingtonpost.com": "wapo", "wsj.com": "wsj", "foxnews.com": "fox", "nypost.com": "nypost", "abcnews.com": "abc", "abcnews.go.com": "abc", "npr.org": "npr", "pbs.org": "pbs",
         "latimes.com": "latimes", "politico.com": "politico", "thehill.com": "thehill", "axios.com": "axios", "bloomberg.com": "bloomberg", "time.com": "time", "businessinsider.com": "bi",
         "newsweek.com": "newsweek", "dailywire.com": "dailywire", "breitbart.com": "breitbart", "dailycaller.com": "dailycaller", "newsmax.com": "newsmax",
         "washingtonexaminer.com": "examiner", "washingtontimes.com": "washtimes", "msnbc.com": "msnow", "cnbc.com": "cnbc"}
for k, v in EXTRA.items(): sites.setdefault(k, v)
PREV = os.path.join(ROOT, "data/raw/liang_gnews.json")
prev = json.load(open(PREV)) if os.path.exists(PREV) else {}
def gn(q):
    u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    for i in range(5):
        try: return ET.fromstring(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())
        except Exception: time.sleep(4 * (i + 1))
out = dict(prev)
for site, oid in sites.items():
    if site in prev: continue
    res = []
    for q in [f'Liang subway Brooklyn chef site:{site} after:2026-11-24']:
        r = gn(q); time.sleep(1.3)
        if r is None: res.append({"error": q}); continue
        for it in r.iter("item"):
            t = it.findtext("title") or ""; pd = it.findtext("pubDate"); src = it.find("source")
            res.append(dict(title=t, link=it.findtext("link"), date=parsedate_to_datetime(pd).isoformat() if pd else None, src=src.get("url") if src is not None else None))
    ok = [x for x in res if x.get("date") and re.search(r"Liang|Jacky|chef|Fort Hamilton|subway (attack|beating|assault|station)|Sunset Park|Borough Park", x["title"], re.I)]
    ok.sort(key=lambda x: x["date"])
    out[site] = dict(oid=oid, n=len(ok), earliest=ok[:3], errors=[x for x in res if "error" in x])
    print(site, len(ok), ok[0]["date"][:16] if ok else "-", (ok[0]["title"][:80] if ok else ""), flush=True)
os.makedirs(os.path.join(ROOT, "data/raw"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "data/raw/liang_gnews.json"), "w"), indent=1)
