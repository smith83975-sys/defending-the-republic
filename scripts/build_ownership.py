#!/usr/bin/env python3
"""Build data/ownership.json from scripts/ownership_src.py, verifying every source URL.
Run monthly (see .github/workflows/ownership.yml). Stdlib only."""
import json, os, sys, urllib.request, concurrent.futures as cf
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(__file__))
from ownership_src import OWNERS, OUTLET_OWNER, FARA, CONTROLLER, FAMILIES
import outlets_src
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (FrontLines ownership checker; research contact: see README)", "Accept": "text/html,*/*"}
SEC_UA = {"User-Agent": "FrontLines research admin@frontlines.example", "Accept": "text/html,*/*"}

def check(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=SEC_UA if "sec.gov" in u else UA), timeout=25)
        return u, r.status
    except urllib.error.HTTPError as e:
        return u, e.code
    except Exception as e:
        return u, str(e)[:60]

def main():
    urls = set()
    for o in OWNERS.values():
        for _, u in o.get("sources", []): urls.add(u)
        for f in o.get("foreign", []): urls.add(f["url"])
    for f in FARA: urls.add(f["url"])
    for fam in FAMILIES.values():
        for m in fam["members"]:
            for _, u in m["sources"]: urls.add(u)
    with cf.ThreadPoolExecutor(12) as ex: st = dict(ex.map(check, sorted(urls)))
    # 401/403/429 = site blocks bots; recorded as "exists, blocks automated check"
    def v(u):
        s = st.get(u); return "ok" if s == 200 else ("blocked-bot" if s in (401, 403, 429) else f"fail:{s}")
    owners = {}
    for k, o in OWNERS.items():
        d = dict(o); d["id"] = k
        d["sources"] = [dict(title=t, url=u, check=v(u)) for t, u in o.get("sources", [])]
        d["foreign"] = [dict(f, check=v(f["url"])) for f in o.get("foreign", [])]
        d["people"] = o.get("people", [])
        d["fec_links"] = [dict(name=p["name"], url="https://www.fec.gov/data/receipts/individual-contributions/?contributor_name=" + urllib.parse.quote(p["name"]))
                          for p in d["people"] if "family" not in p["name"].lower()]
        d["holders_note"] = ("Institutional holders (Vanguard, BlackRock, State Street, etc.) are listed in the company's latest proxy statement (DEF 14A) "
                             "and in 13F filings. See the EDGAR link. Percentages are not shown until checked against the filing.") if o.get("ticker") else ""
        d["outlets"] = []
        fam = FAMILIES.get(k)
        d["family"] = dict(family=fam["family"], note=fam["note"], members=[dict(m, sources=[dict(title=t, url=u, check=v(u)) for t, u in m["sources"]]) for m in fam["members"]]) if fam else None
        owners[k] = d
    names = {o[0]: o[1] for o in outlets_src.OUTLETS}
    outlets = []
    for oid, (own, mid) in OUTLET_OWNER.items():
        owners[own]["outlets"].append(oid)
        outlets.append(dict(outlet_id=oid, outlet=names.get(oid, oid), parent=mid, owner_id=own, owner=owners[own]["name"],
                            foreign=bool(owners[own]["foreign"])))
    missing = [o[0] for o in outlets_src.OUTLETS if o[0] not in OUTLET_OWNER]
    # stats
    commercial = [o for o in outlets if OWNERS[o["owner_id"]]["type"].split()[0] not in ("nonprofit",) and o["owner_id"] not in ("nonprofit-misc", "private-misc", "pubmedia", "ap")]
    by = {}
    for o in outlets: by.setdefault(o["owner_id"], []).append(o["outlet_id"])
    ranked = sorted(by.items(), key=lambda kv: -len(kv[1]))
    top = [(k, n) for k, n in ranked if k not in ("nonprofit-misc", "private-misc")][:8]
    n_top8 = sum(len(n) for _, n in top)
    foreign_outlets = [o["outlet_id"] for o in outlets if o["foreign"]]
    stats = dict(tracked_outlets=len(outlets), distinct_owners=len([k for k in by if k not in ("nonprofit-misc", "private-misc")]) + sum(len(by.get(k, [])) for k in ("nonprofit-misc", "private-misc")),
                 top8_owners=[dict(owner_id=k, owner=OWNERS[k]["name"], outlets=n) for k, n in top], top8_share=n_top8,
                 outlets_with_foreign_stake=foreign_outlets,
                 platforms_with_foreign_stake=[k for k, o in OWNERS.items() if o.get("platform") and o.get("foreign")],
                 dual_class_controlled=[k for k, o in OWNERS.items() if "dual-class" in o["type"] or "multi-class" in o["type"]],
                 hedge_fund_owned=[o["outlet_id"] for o in outlets if o["owner_id"] in ("alden", "chatham")])
    ctrl = {}
    for o in outlets:
        c = CONTROLLER.get(o["owner_id"])
        if c: ctrl.setdefault(c, set()).add(o["outlet_id"])
    stats["controllers"] = sorted([dict(controller=c, outlets=sorted(v)) for c, v in ctrl.items()], key=lambda x: -len(x["outlets"]))
    tvnews = ["abc", "cbs", "nbc", "cnn", "fox", "msnow", "cnbc"]
    stats["tv_news_networks"] = dict(networks=tvnews, parents=sorted({OWNERS[OUTLET_OWNER[t][0]]["name"] for t in tvnews}))
    for o in outlets: o["controller"] = CONTROLLER.get(o["owner_id"])
    out = dict(last_updated=datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               method="Ownership chains come from company filings (SEC EDGAR), FCC rulings, company about pages and major-outlet reporting. Each fact links its source. "
                      "'Foreign tie' means a documented equity stake held by a foreign company, family or sovereign fund. It does not mean control or editorial influence unless the source says so.",
               stats=stats, owners=owners, outlets=outlets, fara=FARA, url_check={u: str(s) for u, s in st.items()}, unmapped=missing)
    json.dump(out, open(os.path.join(ROOT, "data", "ownership.json"), "w"), indent=1, ensure_ascii=False)
    bad = {u: s for u, s in st.items() if s != 200}
    print("owners", len(owners), "outlets", len(outlets), "unmapped", missing, "foreign outlets", foreign_outlets)
    print("top8", [(t["owner"], len(t["outlets"])) for t in stats["top8_owners"]], "=", n_top8)
    print("non-200:", json.dumps(bad, indent=0))

if __name__ == "__main__":
    import urllib.parse; main()
