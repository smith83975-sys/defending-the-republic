import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, time, sys, re
from email.utils import parsedate_to_datetime
SITES = {"nytimes.com":"nyt","washingtonpost.com":"wapo","cnn.com":"cnn","apnews.com":"ap","reuters.com":"reuters","nbcnews.com":"nbc","abcnews.go.com":"abc","abcnews.com":"abc","cbsnews.com":"cbs",
 "npr.org":"npr","pbs.org":"pbs","usatoday.com":"usatoday","wsj.com":"wsj","foxnews.com":"fox","nypost.com":"nypost","axios.com":"axios","newsweek.com":"newsweek","thehill.com":"thehill",
 "msnbc.com":"msnow","ms.now":"msnow","politico.com":"politico","latimes.com":"latimes","bloomberg.com":"bloomberg","time.com":"time","dailywire.com":"dailywire","breitbart.com":"breitbart",
 "washingtonexaminer.com":"examiner","washingtontimes.com":"washtimes","dailycaller.com":"dailycaller","newsmax.com":"newsmax","theepochtimes.com":"epoch","cnbc.com":"cnbc","huffpost.com":"huffpost",
 "charlotteobserver.com":"L:Charlotte Observer","wfae.org":"L:WFAE","wbtv.com":"L:WBTV","wcnc.com":"L:WCNC","wccbcharlotte.com":"L:WCCB","fox46.com":"L:WJZY (Queen City News)","qcnews.com":"L:WJZY (Queen City News)","wsoctv.com":"L:WSOC","newsnationnow.com":"N:NewsNation","spectrumlocalnews.com":"L:Spectrum News 1"}
def gn(q):
    u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    for i in range(4):
        try:
            return ET.fromstring(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read())
        except Exception as e:
            time.sleep(5 * (i + 1))
    return None
out = {}
for site, oid in SITES.items():
    res = []
    for q in [f'Zarutska site:{site} after:2025-08-21 before:2025-10-15', f'Charlotte "light rail" stabbing site:{site} after:2025-08-21 before:2025-09-12']:
        r = gn(q); time.sleep(1.5)
        if r is None: res.append({"error": q}); continue
        for it in r.iter("item"):
            t = it.findtext("title") or ""; pd = it.findtext("pubDate"); src = it.find("source")
            res.append(dict(title=t, link=it.findtext("link"), date=parsedate_to_datetime(pd).isoformat() if pd else None, src=src.get("url") if src is not None else None, q=q[:20]))
    ok = [x for x in res if x.get("date") and re.search(r"stab|light rail|Zarutska|Iryna|Blue Line|Brown|CATS|train", x["title"], re.I)]
    ok.sort(key=lambda x: x["date"])
    out[site] = dict(oid=oid, n=len(ok), earliest=ok[:3], errors=[x for x in res if "error" in x])
    print(site, len(ok), ok[0]["date"][:10] if ok else "-", (ok[0]["title"][:90] if ok else ""), flush=True)
json.dump(out, open("/tmp/pt/iryna_gn.json", "w"), indent=1)
