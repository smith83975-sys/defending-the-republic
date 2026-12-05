"""Daily: search news + Google News RSS for possible race-misrecording cases and QUEUE them for human review.
Nothing here is published automatically. Reviewed, verified cases are added by hand to scripts/build_records_watch.py."""
import json, os, sys, urllib.parse, hashlib
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from fetch_news import get, parse_feed
D = os.path.join(HERE, "..", "data"); P = os.path.join(D, "records_watch_candidates.json")
QUERIES = ['"race listed incorrectly"', '"misidentified as white"', '"booking" race error police', '"recorded as white" police',
           '"listed as white" police report', '"Hispanic drivers" "as white"', '"race data" police audit inaccurate', '"wrong race" mugshot sheriff']
now = datetime.now(timezone.utc)
db = json.load(open(P)) if os.path.exists(P) else {"note": "Candidates for human review only, NOT published. Verify against official records or credible reporting before adding a case.", "items": []}
seen = {x["id"] for x in db["items"]}; new = 0
for q in QUERIES:
    u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:7d", "hl": "en-US", "gl": "US", "ceid": "US:en"})
    try: items = parse_feed(get(u))
    except Exception as e: print("fail", q, e); continue
    for it in items[:25]:
        i = hashlib.sha1(it["link"].encode()).hexdigest()[:12]
        if i in seen: continue
        seen.add(i); new += 1
        db["items"].append(dict(id=i, query=q, title=it["title"], url=it["link"], source=it.get("source"), published=(it["time"] or now).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                found=now.strftime("%Y-%m-%dT%H:%M:%SZ"), status="needs_review"))
db["items"] = db["items"][-500:]
db["last_run"] = now.strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(db, open(P, "w"), indent=1, ensure_ascii=False)
print("new candidates", new, "total", len(db["items"]))
