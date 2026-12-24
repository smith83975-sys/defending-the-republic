import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, time, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
    for i in range(3):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                raw = r.read()
            root = ET.fromstring(raw)
            items = []
            for it in root.findall("./channel/item"):
                t = (it.findtext("title") or "").strip()
                l = (it.findtext("link") or "").strip()
                p = (it.findtext("pubDate") or "").strip()
                s = (it.findtext("source") or "").strip()
                items.append({"title": t, "link": l, "pubDate": p, "source": s})
            return items, None
        except Exception as e:
            if "429" in str(e):
                time.sleep(2.0 * (i + 1))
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
        if not err and items:
            extra_hits.append({"query": eq, "items": items[:8]})
        time.sleep(0.18)
    res = {
        "checked_at": "2026-12-24",
        "query": query,
        "domains_checked": len(NAT_DOMAINS),
        "outlets_tracked": 32,
        "errors": len(errors),
        "error_details": errors,
        "hits": hits,
        "extra_domain_hits": extra_hits,
    }
    p = os.path.join(ROOT, "data", "raw", out_name)
    with open(p, "w") as f:
        json.dump(res, f, indent=2)
    print(f"=== {out_name}: {len(hits)} domain hits, {len(errors)} errors ===")
    for h in hits:
        print(f"  HIT [{h['outlet_id']} / {h['domain']}]: {[(x['pubDate'][:16], x['title']) for x in h['items']]}")
    if errors:
        print(f"  ERRS: {errors}")

check_case('"Heaven Gulley"', ['"Alameda County" "four separate felony cases"', '"31st Avenue" "International Boulevard" "attempted murder"'], "gulley_gnews.json")
check_case('"Anthony Cuthbert"', ['"St. Augustine" "Police Benevolent"', '"Anthony Cuthbert" "probation"'], "cuthbert_gnews.json")
