import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, time, os

ROOT = "/workspace/party-tracker"
NAT_DOMAINS = [
    ("nypost.com","nypost"),("foxnews.com","fox"),("cbsnews.com","cbs"),("nytimes.com","nyt"),
    ("usatoday.com","usatoday"),("abcnews.go.com","abc"),("abcnews.com","abc"),("newsweek.com","newsweek"),
    ("dailywire.com","dailywire"),("nbcnews.com","nbc"),("washingtontimes.com","washtimes"),("theguardian.com","guardian"),
    ("cnn.com","cnn"),("breitbart.com","breitbart"),("apnews.com","ap"),("reuters.com","reuters"),
    ("msnow.com","msnow"),("msnbc.com","msnow"),("npr.org","npr"),("pbs.org","pbs"),
    ("wsj.com","wsj"),("washingtonpost.com","wapo"),("latimes.com","latimes"),("politico.com","politico"),
    ("thehill.com","thehill"),("axios.com","axios"),("bloomberg.com","bloomberg"),("washingtonexaminer.com","examiner"),
    ("dailycaller.com","dailycaller"),("newsmax.com","newsmax"),("theepochtimes.com","epoch"),("huffpost.com","huffpost"),
    ("time.com","time"),("businessinsider.com","bi"),
]

def gn(q):
    u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    for i in range(4):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                raw = r.read()
            root = ET.fromstring(raw)
            items = []
            for it in root.findall("./channel/item"):
                items.append({
                    "title": (it.findtext("title") or "").strip(),
                    "link": (it.findtext("link") or "").strip(),
                    "pubDate": (it.findtext("pubDate") or "").strip(),
                    "source": (it.findtext("source") or "").strip(),
                })
            return items, None
        except Exception as e:
            if "429" in str(e):
                time.sleep(2.5 * (i + 1))
                continue
            return [], str(e)
    return [], "429 retries exhausted"

def check_case(query, extra_queries, out_name):
    hits = []
    errors = []
    for d, oid in NAT_DOMAINS:
        items, err = gn(f"site:{d} {query}")
        if err:
            errors.append({"domain": d, "outlet_id": oid, "error": err})
        elif items:
            hits.append({"domain": d, "outlet_id": oid, "items": items[:5]})
        time.sleep(0.18)
    extra_hits = []
    for eq in extra_queries:
        items, err = gn(eq)
        extra_hits.append({"query": eq, "error": err, "count": len(items), "items": items[:15]})
        time.sleep(0.18)
    res = {"query": query, "checked_domains": len(NAT_DOMAINS), "errors": errors, "national_hits": hits, "extra_hits": extra_hits}
    out_p = os.path.join(ROOT, "data", "raw", out_name)
    os.makedirs(os.path.dirname(out_p), exist_ok=True)
    with open(out_p, "w") as f:
        json.dump(res, f, indent=2)
    print(f"{out_name}: {len(hits)} national hits, {len(errors)} errors")
    for h in hits:
        print("  HIT:", h["domain"], "->", [x["title"][:80] + " (" + x["pubDate"][5:22] + ")" for x in h["items"][:2]])
    for eh in extra_hits:
        print("  EXTRA:", eh["query"], "->", eh["count"], "err:", eh["error"])
        for x in eh["items"][:6]:
            print("    ", x["pubDate"][5:22], "|", x["source"], "|", x["title"][:85])

check_case(
    '("Daniel Jacob Santillana" OR "Daniel Santillana" OR ("Gustavo Aquino" "Pismo"))',
    ['"Daniel Jacob Santillana" OR "Daniel Santillana" Pismo', '"Gustavo Aquino" "Pismo Beach"'],
    "santillana_gnews.json"
)
check_case(
    '("Christopher Munds" OR ("Todd Hilbig" "child"))',
    ['"Christopher Munds" Utah', '"Todd Hilbig" Munds OR "sexual exploitation"'],
    "munds_gnews.json"
)
# Also quick recheck for new national coverage on recent 0/32 or active cases
for name, q in [
    ("oplan", '"Sherlyn Oplan" OR "Emmanuel Mensah" Boston'),
    ("mcfarland", '"Antonio McFarland" Raleigh'),
    ("blanton", '"LaDameon Blanton" Hutchins'),
    ("ditinno", '"Dennis Ditinno" OR "Bailey-Ditinno"'),
    ("wilson", '"Daniel James Wilson" "Wichita Falls"'),
    ("root", '"Alexander Paten Root" OR "Alexander Root" Raleigh'),
    ("liang", '"Jacky Liang" OR "Jacky Jie Cai Liang" when:2d'),
    ("jacob", '"David Vazquez Solis" OR "Braeden Jacob" when:2d'),
]:
    items, err = gn(f'{q} (site:foxnews.com OR site:nypost.com OR site:cnn.com OR site:nbcnews.com OR site:cbsnews.com OR site:abcnews.go.com OR site:nytimes.com OR site:washingtonpost.com OR site:usatoday.com OR site:apnews.com OR site:reuters.com OR site:newsweek.com OR site:theguardian.com OR site:wsj.com OR site:dailywire.com OR site:breitbart.com OR site:washingtontimes.com)')
    print(f"RECHECK {name}: count={len(items)} err={err}")
    for x in items[:5]:
        print("  ", x["pubDate"][5:22], "|", x["source"], "|", x["title"][:85])
    time.sleep(0.2)
