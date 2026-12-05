"""Daily 'Blackout Report': stories several tracked outlets carried that other major outlets did not.

How it works (transparent and reproducible):
 1. Load data/articles.json, the rolling index of every headline seen in tracked outlets' RSS and Google News site feeds.
 2. Cluster headlines published within 48h of each other into one story, using shared distinctive title words and named entities.
 3. A story is a candidate when 3+ distinct tracked outlets carried it, or 2+ including a wire service (AP/Reuters/UPI).
 4. For each major national outlet missing from the cluster, run a targeted Google News query ("site:<domain> <signature terms>")
    to double-check. An outlet is listed as 'not found' only if both checks come up empty.
 5. Relate the story to tracked goals/fronts by keyword, and through them to constitutional clauses.
 6. 'Coverage pattern' notes are plain counts from our own match data.
 7. Manual corrections in data/blackout_overrides.json win over automated results.
Wording rule: we state what we checked, e.g. 'Not found in X's RSS/top feeds or Google News index in the 48 hours after first report'. We never claim intent.
"""
import json, os, re, sys, time, hashlib, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data")
sys.path.insert(0, HERE)
from outlets_src import OUTLETS
from fetch_news import get, parse_feed, compile_terms, parse_time
now = datetime.now(timezone.utc)
WIRES = {"ap", "reuters", "upi"}
MAJORS = ["ap","reuters","abc","cbs","nbc","cnn","fox","msnow","npr","pbs","nyt","wsj","wapo","usatoday","latimes","politico","thehill","axios",
          "nypost","newsweek","bloomberg","washtimes","examiner","dailywire","breitbart","dailycaller","newsmax","epoch","huffpost","time","bi"]
EXTRA_DOMAINS = {"abc": ["abcnews.com", "abcnews.go.com"], "msnow": ["ms.now", "msnbc.com"], "fox": ["foxnews.com"], "nbc": ["nbcnews.com"]}
STOP = set("""a an the and or but of to in on at for with by from as is are was were be been being it its this that these those he she they his her their
we our you your i me my not no new says say said after before over into about up down out more most than amid will would could should can may might
just how why what who when where which while report reports video watch live update updates man woman people year years day days week first last two three""".split())
OUTLET = {o[0]: o for o in OUTLETS}
def domains(oid):
    o = OUTLET[oid]; d = [urllib.parse.urlparse(o[3]).netloc.replace("www.", "")]
    if o[5]: d.append(o[5])
    return list(dict.fromkeys(d + EXTRA_DOMAINS.get(oid, [])))

def toks(t):
    words = re.findall(r"[A-Za-z][A-Za-z'\-]+|\d+", t)
    return {w.lower().strip("'") for w in words if w.lower() not in STOP and len(w) > 2}
def ents(t):
    # capitalized words not at sentence start, plus multi-cap runs
    ws = re.findall(r"\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b", t)
    return {w.lower() for w in ws if w.lower() not in STOP and len(w) > 2}

def cluster(arts):
    arts = sorted(arts, key=lambda a: a["_t"])
    cl = []
    for a in arts:
        a["_tok"] = toks(a["title"] + " " + a.get("summary", "")[:120]); a["_ent"] = ents(a["title"])
        best, bs = None, 0
        for c in cl:
            if abs((a["_t"] - c["t0"]).total_seconds()) > 48 * 3600: continue
            inter = a["_tok"] & c["seed"]; ei = a["_ent"] & c["seed_ent"]
            jac = len(inter) / max(1, len(a["_tok"] | c["seed"]))
            score = jac + 0.15 * len(ei)
            ok = jac >= 0.3 or (len(ei) >= 2 and len(inter) >= 4)
            if ok and score > bs: best, bs = c, score
        if best:
            best["arts"].append(a); best["tok"] |= a["_tok"]; best["ent"] |= a["_ent"]
            best["df"].update({w: best["df"].get(w, 0) + 1 for w in a["_tok"] | a["_ent"]})
        else:
            cl.append(dict(arts=[a], tok=set(a["_tok"]), ent=set(a["_ent"]), seed=set(a["_tok"]), seed_ent=set(a["_ent"]), t0=a["_t"], df={w: 1 for w in a["_tok"] | a["_ent"]}))
    return cl

def signature(c, n=3):
    # words shared by the most articles; entities first
    ranked = sorted(c["df"].items(), key=lambda kv: (-kv[1], kv[0] not in c["ent"], -len(kv[0])))
    sig = [w for w, k in ranked if k >= 2 and " " not in w][:n]
    return sig or [w for w, _ in ranked[:n]]

def gn_site_check(oid, terms, t0, query=None, hit=None):
    hits = []
    for d in domains(oid):
        q = f"site:{d} " + (query or " ".join(f'"{t}"' if " " in t else t for t in terms)) + " when:5d"
        u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
        try:
            for it in parse_feed(get(u)):
                tt = it.get("time")
                if tt and tt < t0 - timedelta(hours=12): continue
                title = it["title"]; low = title.lower()
                if (hit(low) if hit else sum(1 for t in terms if t.lower() in low) >= max(1, len(terms) - 1)):
                    hits.append(dict(title=re.sub(r"\s+-\s+[^-]+$", "", title), url=it["link"], via="gnews-site-check"))
        except Exception as e:
            return None, f"{type(e).__name__}"
    return hits, None

def page_text(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"})
        with urllib.request.urlopen(req, timeout=20) as r: s = r.read().decode("utf-8", "ignore")
        s = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", s, flags=re.S); return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))
    except Exception: return None

def check_details(details, covered):
    """For each cited detail, record whether each covering article includes it (included / omitted / unknown when the page can't be fetched)."""
    res = []
    for det in details:
        row = dict(id=det["id"], label=det["label"], source_url=det["source_url"], by_outlet=[])
        for cv in covered:
            for it in cv["items"][:1]:
                if "news.google.com" in it["url"]: st = "unknown (Google News link)"
                else:
                    t = page_text(it["url"])
                    st = "unknown (page not readable)" if t is None or len(t) < 1500 else ("included" if re.search(det["regex"], t) else "omitted")
                row["by_outlet"].append(dict(outlet=cv["outlet"], url=it["url"], status=st))
        res.append(row)
    return res

def main():
    arts_all = json.load(open(os.path.join(DATA, "articles.json")))["items"]
    matches = json.load(open(os.path.join(DATA, "matches.json")))["items"]
    goals = json.load(open(os.path.join(DATA, "goals.json")))["goals"]
    areas = json.load(open(os.path.join(DATA, "demoralization.json")))["areas"]
    const = json.load(open(os.path.join(DATA, "constitution.json")))
    ov_path = os.path.join(DATA, "blackout_overrides.json")
    ov = json.load(open(ov_path)) if os.path.exists(ov_path) else {"corrections": [], "dossiers": []}
    targets = [(g["id"], compile_terms(g["keywords"]), compile_terms(g.get("context", []))) for g in goals]
    targets += [(a["id"], compile_terms(a["keywords"]), []) for a in areas]
    cutoff = now - timedelta(hours=72)
    arts = []
    for a in arts_all:
        a["_t"] = parse_time(a["time"])
        if a["_t"] and a["_t"] >= cutoff: arts.append(a)
    # pattern stats: matches per outlet per goal/area (14 days)
    per = {}; tot = {}
    for m in matches:
        for gid in m.get("goal_ids", []) + m.get("area_ids", []):
            per[(m["outlet_id"], gid)] = per.get((m["outlet_id"], gid), 0) + 1; tot[gid] = tot.get(gid, 0) + 1
    n_out = len(OUTLETS)
    clusters = cluster(arts)
    # dossiers: editor-supplied seed stories (URLs verified) are merged into the matching cluster
    for d in ov.get("dossiers", []):
        hit = lambda t: all(w in t for w in d["match_all"]) and any(w in t for w in d["match_any"])
        host = dict(arts=[a for a in arts if hit(a["title"].lower())], tok=set(), ent=set(), t0=parse_time(d["first_report"]), df={})
        ids = {id(a) for a in host["arts"]}
        for c in clusters: c["arts"] = [a for a in c["arts"] if id(a) not in ids]
        host["dossier"] = d; clusters.append(host)
    out = []
    for c in clusters:
        outlets = {}
        for a in c["arts"]: outlets.setdefault(a["outlet_id"], []).append(a)
        d = c.get("dossier")
        confirmed = {}
        for cc in (d or {}).get("confirmed_coverage", []):
            confirmed.setdefault(cc.get("outlet_id") or ("ext:" + cc["outlet"]), []).append(dict(title=cc.get("title", ""), url=cc["url"], via="editor-confirmed (URL verified)", outlet=cc["outlet"]))
        tracked_cov = set(outlets) | {k for k in confirmed if not k.startswith("ext:")}
        wire = bool(tracked_cov & WIRES)
        if not d and not (len(tracked_cov) >= 3 or (len(tracked_cov) >= 2 and wire)): continue
        text = " ".join(a["title"] + " " + a.get("summary", "") for a in c["arts"]) + " " + (d or {}).get("summary", "")
        rel = []
        for gid, kw, ctx in targets:
            if any(rx.search(text) for _, rx in kw) and (not ctx or any(rx.search(text) for _, rx in ctx)): rel.append(gid)
        rel = list(dict.fromkeys((d or {}).get("related", []) + rel))
        clauses = list(dict.fromkeys((d or {}).get("clauses", []) + [cl for r in rel for cl in (const["goal_map"].get(r) or const["area_map"].get(r) or {}).get("clauses", [])]))[:5]
        if not d and not rel and len(tracked_cov) < 4: continue  # untracked topics need wider pickup to qualify
        gap = len([m for m in MAJORS if m not in tracked_cov])
        if not d and gap < 8: continue  # nearly everyone carried it: not buried
        out.append(dict(c=c, outlets=outlets, confirmed=confirmed, rel=rel, clauses=clauses, dossier=d, score=(100 if d else 0) + 3 * bool(rel) + min(len(tracked_cov), 10) + gap / 5))
    out.sort(key=lambda x: -x["score"])
    out = out[:7]
    stories = []
    for s in out:
        c = s["c"]; d = s["dossier"]
        sig = (d["match_all"] + d["match_any"][:2]) if d else signature(c)
        dq = d.get("gnews_query") if d else None
        dhit = (lambda t, d=d: all(w in t for w in d["match_all"]) and any(w in t for w in d["match_any"])) if d else None
        t0 = min([a["_t"] for a in c["arts"]] + ([parse_time(d["first_report"])] if d else []))
        covered = []
        for oid, lst in s["outlets"].items():
            covered.append(dict(outlet_id=oid, outlet=OUTLET[oid][1], items=[dict(title=a["title"], url=a["url"], via=a["via"], time=a["time"]) for a in lst]))
        for k, lst in s["confirmed"].items():
            ex = next((x for x in covered if x["outlet_id"] == k), None)
            if ex: ex["items"] += [i for i in lst if i["url"] not in {j["url"] for j in ex["items"]}]
            else: covered.append(dict(outlet_id=None if k.startswith("ext:") else k, outlet=lst[0]["outlet"], tracked=not k.startswith("ext:"), items=lst))
        have = {x["outlet_id"] for x in covered if x.get("outlet_id")}
        missing = []
        for oid in MAJORS:
            if oid in have: continue
            hits, err = gn_site_check(oid, sig[:3], t0, dq, dhit)
            if hits:
                covered.append(dict(outlet_id=oid, outlet=OUTLET[oid][1], items=hits[:2])); have.add(oid); continue
            pat = "; ".join(f"{per.get((oid, r), 0)} headline(s) matched to '{(next((g['title'] for g in goals if g['id']==r), None) or next((a['name'] for a in areas if a['id']==r), r))}' in our 14-day data (tracked-outlet average {tot.get(r,0)/n_out:.1f})" for r in s["rel"][:2])
            missing.append(dict(outlet_id=oid, outlet=OUTLET[oid][1], status="check failed: " + err if err else "not found",
                                checked="RSS/top feeds + Google News site index, " + t0.strftime("%b %d %H:%M UTC") + " to " + now.strftime("%b %d %H:%M UTC"),
                                pattern=pat or "No related goal/front matched, so there is no coverage-pattern signal."))
        for corr in ov.get("corrections", []):  # manual 'outlet did cover it'
            if corr.get("story_key") in (d or {}).get("key", "") or any(t in " ".join(sig) for t in corr.get("terms", [])):
                missing = [m for m in missing if m["outlet_id"] != corr["outlet_id"]]
                covered.append(dict(outlet_id=corr["outlet_id"], outlet=OUTLET[corr["outlet_id"]][1], items=[dict(title=corr.get("title", ""), url=corr["url"], via="manual correction")]))
        missing = [m for m in missing if not m["status"].startswith("check failed")] + [m for m in missing if m["status"].startswith("check failed")]
        title = (d or {}).get("headline") or max(c["arts"], key=lambda a: len(toks(a["title"]) & set(sig)))["title"]
        sid = (d or {}).get("key") or hashlib.sha1((title + t0.isoformat()).encode()).hexdigest()[:10]
        stories.append(dict(id=sid, headline=title, first_report=t0.strftime("%Y-%m-%dT%H:%M:%SZ"), signature=sig,
                            summary=(d or {}).get("summary", ""), facts=(d or {}).get("facts", []), details=check_details((d or {}).get("details", []), covered) if d else [],
                            related=s["rel"], clauses=s["clauses"], covered=sorted(covered, key=lambda x: x["outlet"]),
                            not_found=missing, buried=len([m for m in missing if m["status"] == "not found"]) > 0,
                            n_covered=len(covered), n_not_found=len([m for m in missing if m["status"] == "not found"])))
    day = now.astimezone(timezone(timedelta(hours=-5))).strftime("%Y-%m-%d")
    rep = dict(date=day, generated=now.strftime("%Y-%m-%dT%H:%M:%SZ"), title="What They Didn't Tell You Today",
               method=("Stories carried by 3+ tracked outlets (or 2+ including a wire service) are checked against the major national outlets' RSS/top feeds "
                       "and a targeted Google News site search. 'Not found' means it was not found in what we checked in the window shown. RSS feeds do not capture "
                       "every article an outlet publishes, so absence is a data point, not proof, and never a claim about intent. Corrections: data/blackout_overrides.json."),
               stories=stories)
    os.makedirs(os.path.join(DATA, "blackout"), exist_ok=True)
    json.dump(rep, open(os.path.join(DATA, "blackout", day + ".json"), "w"), indent=1, ensure_ascii=False)
    idx = sorted({f[:-5] for f in os.listdir(os.path.join(DATA, "blackout")) if f.endswith(".json") and f != "index.json"}, reverse=True)
    json.dump(dict(dates=idx, latest=idx[0] if idx else None), open(os.path.join(DATA, "blackout", "index.json"), "w"), indent=1)
    print(json.dumps(dict(date=day, stories=len(stories), headlines=[s["headline"] for s in stories]), indent=1, ensure_ascii=False))

if __name__ == "__main__": main()
