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
        time.sleep(0.25)
    extra_hits = []
    for eq in extra_queries:
        items, err = gn(eq)
        if not err and items:
            extra_hits.append({"query": eq, "items": items[:8]})
        time.sleep(0.25)
    res = {
        "checked_at": "2026-12-25",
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
    print(f"{out_name}: hits={len(hits)} errors={len(errors)}")
    for h in hits:
        print(f"  HIT {h['domain']} ({h['outlet_id']}): {h['items'][0]['title']} [{h['items'][0]['pubDate']}]")
    if errors:
        print("  ERRORS:", [e["domain"] + ":" + e["error"] for e in errors])

check_case(
    '("Wayne Thomas Miller" ("Sioux Falls" OR "Minnehaha" OR "domestic violence" OR "37"))',
    ['"Wayne Thomas Miller" "South Dakota"', '"Wayne Thomas Miller" "37"'],
    "miller_gnews.json"
)
check_case(
    '("Mordechai Mandelbaum" OR "Menachem Rosenbloom")',
    ['"Mordechai Mandelbaum" Baltimore', '"Menachem Rosenbloom" Baltimore'],
    "baltimore_officers_gnews.json"
)
check_case(
    '("Sherlyn Oplan" OR "Roberto Mercado Falero" OR "Mercado Falero")',
    ['"Sherlyn Oplan"'],
    "oplan_recheck_20261225b_gnews.json"
)
