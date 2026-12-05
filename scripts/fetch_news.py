#!/usr/bin/env python3
"""Fetch free RSS/Atom feeds from US outlets + Google News RSS keyword searches, match headlines to
party goals and demoralization areas by keyword/phrase, and write data/matches.json + data/feed_status.json.
Standard library only (no paid APIs, no API keys). Matches are KEYWORD-BASED 'related coverage' only."""
import json, re, os, sys, html, hashlib, time, urllib.request, urllib.parse, concurrent.futures as cf
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data")
sys.path.insert(0, HERE)
from outlets_src import OUTLETS
UA = "Mozilla/5.0 (compatible; PartyTrackerBot/1.0; RSS reader)"
KEEP_DAYS = 14; MAX_ITEMS = 4000
now = datetime.now(timezone.utc)

import threading
GN_LOCK = threading.Lock()

FEED_CACHE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "feed_cache.json")
try: FEED_CACHE = json.load(open(FEED_CACHE_PATH))
except Exception: FEED_CACHE = {}
import atexit
atexit.register(lambda: json.dump(FEED_CACHE, open(FEED_CACHE_PATH, "w"), indent=0, sort_keys=True))
def get(u, t=25, tries=3):
    """Polite fetch with retry/backoff for 429/5xx, timeouts and truncated reads."""
    import time, http.client
    if "news.google.com" in u:
        with GN_LOCK: time.sleep(1.2)  # serialize + space out Google News RSS requests
    last = None
    for i in range(tries):
        h = {"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*"}
        c = FEED_CACHE.get(u, {})
        if c.get("etag"): h["If-None-Match"] = c["etag"]
        if c.get("lm"): h["If-Modified-Since"] = c["lm"]
        req = urllib.request.Request(u, headers=h)
        try:
            with urllib.request.urlopen(req, timeout=t) as r:
                FEED_CACHE[u] = {"etag": r.headers.get("ETag"), "lm": r.headers.get("Last-Modified")}
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 304: return b"<rss><channel></channel></rss>"  # unchanged since last check: nothing new
            last = e
            if e.code not in (429, 500, 502, 503, 504): raise
            time.sleep(8 * (i + 1) if e.code == 429 else 3 * (i + 1))
        except (TimeoutError, http.client.IncompleteRead, ConnectionError) as e:
            last = e; time.sleep(2 * (i + 1))
    raise last

def strip(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def lname(tag): return tag.rsplit("}", 1)[-1].lower()

def parse_time(s):
    if not s: return None
    s = s.strip()
    try: d = parsedate_to_datetime(s)
    except Exception:
        try: d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        except Exception: return None
    if d.tzinfo is None: d = d.replace(tzinfo=timezone.utc)
    return d.astimezone(timezone.utc)

def parse_feed(raw):
    root = ET.fromstring(raw)
    out = []
    for el in root.iter():
        if lname(el.tag) not in ("item", "entry"): continue
        d = {"title": "", "link": "", "summary": "", "time": None, "source": None, "source_url": None}
        for c in el:
            n = lname(c.tag)
            if n == "title": d["title"] = strip(c.text)
            elif n == "link":
                if c.text and c.text.strip(): d["link"] = c.text.strip()
                elif c.get("href") and (c.get("rel") in (None, "alternate")): d["link"] = c.get("href")
            elif n in ("description", "summary", "content") and not d["summary"]: d["summary"] = strip(c.text)[:600]
            elif n in ("pubdate", "published", "updated", "date") and not d["time"]: d["time"] = parse_time(c.text)
            elif n == "source": d["source"] = strip(c.text); d["source_url"] = c.get("url")
        if d["title"] and d["link"]: out.append(d)
    return out

def norm_url(u):
    p = urllib.parse.urlsplit(u)
    q = "&".join(x for x in p.query.split("&") if x and not x.startswith(("utm_", "cmpid", "taid", "ref=", "smid", "partner")))
    return urllib.parse.urlunsplit((p.scheme, p.netloc.lower(), p.path.rstrip("/"), q, ""))
def norm_title(t): return re.sub(r"[^a-z0-9 ]", "", t.lower()).strip()[:140]

def compile_terms(terms):
    out = []
    for t in terms:
        cs = (t.isupper() and len(t) <= 5) or t in ("ICE", "EVs", "DeepSeek")  # acronyms are case-sensitive
        pat = r"(?<![A-Za-z0-9])" + re.escape(t).replace(r"\ ", r"[\s-]+") + r"(?![A-Za-z0-9])"
        out.append((t, re.compile(pat, 0 if cs else re.I)))
    return out

def main():
    goals = json.load(open(os.path.join(DATA, "goals.json")))["goals"]
    demo = json.load(open(os.path.join(DATA, "demoralization.json")))["areas"]
    targets = [dict(id=g["id"], kw=compile_terms(g["keywords"]), ctx=compile_terms(g.get("context", []))) for g in goals]
    targets += [dict(id=a["id"], kw=compile_terms(a["keywords"]), ctx=[]) for a in demo]
    dom2outlet = {}
    for o in OUTLETS:
        dom2outlet[urllib.parse.urlparse(o[3]).netloc.replace("www.", "")] = (o[0], o[1])
        if o[5]: dom2outlet[o[5]] = (o[0], o[1])
    jobs = []  # (kind, outlet_id, outlet_name, url)
    for oid, name, typ, home, feeds, gn, extra in OUTLETS:
        for f in feeds: jobs.append(("rss", oid, name, f))
        if gn: jobs.append(("gnews-site", oid, name, f"https://news.google.com/rss/search?q=site:{gn}+when:2d&hl=en-US&gl=US&ceid=US:en"))
    # Google News keyword searches (one per goal / area, first 3 keywords, US edition, last 2 days)
    for g in goals:
        kws = g["keywords"][:3]
        q = "(" + " OR ".join(f'"{k}"' for k in kws) + ")"
        if g.get("context"): q += " (China OR Chinese OR Beijing)"
        jobs.append(("gnews-search", None, None, "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:2d", "hl": "en-US", "gl": "US", "ceid": "US:en"})))
    for a in demo:
        q = "(" + " OR ".join(f'"{k}"' for k in a["keywords"][:3]) + ")"
        jobs.append(("gnews-search", None, None, "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:2d", "hl": "en-US", "gl": "US", "ceid": "US:en"})))

    def run(j):
        kind, oid, name, u = j
        try: items = parse_feed(get(u)); return j, "ok", items, None
        except Exception as e: return j, "fail", [], f"{type(e).__name__}: {str(e)[:120]}"
    with cf.ThreadPoolExecutor(16) as ex: results = list(ex.map(run, jobs))

    status = []; fresh = []
    for (kind, oid, name, u), st, items, err in results:
        if kind != "gnews-search": status.append(dict(outlet_id=oid, outlet=name, kind=kind, url=u, status=st, items=len(items), error=err))
        for it in items:
            o_id, o_name = oid, name
            link = it["link"]; title = it["title"]
            if kind.startswith("gnews"):
                src = it.get("source") or ""
                sdom = urllib.parse.urlparse(it.get("source_url") or "").netloc.replace("www.", "")
                sdom2 = ".".join(sdom.split(".")[-2:]) if sdom else ""
                if sdom in dom2outlet: o_id, o_name = dom2outlet[sdom]
                elif sdom2 in dom2outlet: o_id, o_name = dom2outlet[sdom2]
                elif kind == "gnews-search": continue  # only tracked US outlets
                if src and title.endswith(" - " + src): title = title[: -len(src) - 3]
            t = it["time"] or now
            if t < now - timedelta(days=KEEP_DAYS) or t > now + timedelta(hours=2): continue
            fresh.append(dict(title=title, url=link, outlet_id=o_id, outlet=o_name, summary=it["summary"], time=t, via=kind))

    # rolling article index (all tracked-outlet headlines, last 4 days) for the Blackout Report
    apath = os.path.join(DATA, "articles.json")
    aprev = json.load(open(apath))["items"] if os.path.exists(apath) else []
    abys = {}
    for x in aprev:
        tt = parse_time(x["time"])
        if tt and tt >= now - timedelta(days=4): abys[norm_url(x["url"])] = x
    for a in fresh:
        if not a["outlet_id"] or a["time"] < now - timedelta(days=4): continue
        k = norm_url(a["url"])
        if k in abys: continue
        abys[k] = dict(title=a["title"], url=a["url"], outlet_id=a["outlet_id"], outlet=a["outlet"], time=a["time"].strftime("%Y-%m-%dT%H:%M:%SZ"),
                       summary=a["summary"][:240], via=a["via"], first_seen=now.strftime("%Y-%m-%dT%H:%M:%SZ"))
    json.dump(dict(last_updated=now.strftime("%Y-%m-%dT%H:%M:%SZ"), items=sorted(abys.values(), key=lambda x: x["time"], reverse=True)),
              open(apath, "w"), indent=0, ensure_ascii=False)

    # match
    matched = []
    for a in fresh:
        text = a["title"] + " . " + a["summary"]
        gids, terms = [], set()
        for tg in targets:
            hit = [t for t, rx in tg["kw"] if rx.search(text)]
            if not hit: continue
            if tg["ctx"] and not any(rx.search(text) for t, rx in tg["ctx"]): continue
            gids.append(tg["id"]); terms.update(hit)
        if gids:
            a.update(goal_ids=[g for g in gids if not g.startswith("dm-")], area_ids=[g for g in gids if g.startswith("dm-")], terms=sorted(terms))
            matched.append(a)

    # merge with previous + dedupe (by URL and by outlet+title)
    path = os.path.join(DATA, "matches.json")
    prev = json.load(open(path))["items"] if os.path.exists(path) else []
    by = {}
    def key(x): return norm_url(x["url"])
    for x in prev:
        x["_t"] = parse_time(x["time"]) or now
        if x["_t"] >= now - timedelta(days=KEEP_DAYS): by[key(x)] = x
    seen_titles = {(x["outlet_id"], norm_title(x["title"])): k for k, x in by.items()}
    for a in matched:
        k = key(a); tk = (a["outlet_id"], norm_title(a["title"]))
        if tk in seen_titles and seen_titles[tk] != k: k = seen_titles[tk]
        item = dict(id=hashlib.sha1(k.encode()).hexdigest()[:12], title=a["title"], outlet=a["outlet"], outlet_id=a["outlet_id"], url=a["url"],
                    time=a["time"].strftime("%Y-%m-%dT%H:%M:%SZ"), summary=a["summary"][:300], goal_ids=a["goal_ids"], area_ids=a["area_ids"],
                    terms=a["terms"], via=a["via"], _t=a["time"])
        if k in by:  # keep earliest id/time, union of goals
            old = by[k]; item["id"] = old["id"]; item["time"] = old["time"]; item["_t"] = old["_t"]
            item["goal_ids"] = sorted(set(old.get("goal_ids", [])) | set(item["goal_ids"]))
            item["area_ids"] = sorted(set(old.get("area_ids", [])) | set(item["area_ids"]))
            item["terms"] = sorted(set(old.get("terms", [])) | set(item["terms"]))
        by[k] = item; seen_titles[tk] = k
    items = sorted(by.values(), key=lambda x: x["_t"], reverse=True)[:MAX_ITEMS]
    for x in items: x.pop("_t", None)
    meta = dict(last_updated=now.strftime("%Y-%m-%dT%H:%M:%SZ"), items=len(items), articles_scanned=len(fresh),
                feeds_ok=sum(1 for s in status if s["status"] == "ok"), feeds_failed=sum(1 for s in status if s["status"] != "ok"),
                note="Keyword/phrase matches only: 'related coverage'. A match does not mean an outlet or journalist supports, opposes, or acts for any party.")
    json.dump(dict(meta=meta, items=items), open(path, "w"), indent=0, ensure_ascii=False)
    json.dump(dict(last_updated=meta["last_updated"], feeds=status), open(os.path.join(DATA, "feed_status.json"), "w"), indent=1)
    print(json.dumps(meta, indent=1))
    for s in status:
        if s["status"] != "ok": print("FAILED:", s["outlet"], s["kind"], s["url"], s["error"])

if __name__ == "__main__": main()
