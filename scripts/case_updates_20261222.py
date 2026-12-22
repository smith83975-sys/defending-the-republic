"""Dec 22, 2026 morning sweep: dated updates to Patricia Kleinke and Tyler Sieber case files (idempotent)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

def add_dev(case, d):
    if any(x.get("url") == d["url"] and x["date"] == d["date"] for x in case["developments"]):
        return False
    case["developments"].append(d)
    case["developments"].sort(key=lambda x: x["date"])
    return True

def add_comm(case, label, url):
    if not any(x["url"] == url for x in case["commentary"]):
        case["commentary"].append({"label": label, "url": url})
        return True
    return False

# 1. Patricia Kleinke: WSAZ Dec. 21 evening family interview
pk = next(c for c in cs["cases"] if c["id"] == "patricia-kleinke")
WSAZ_URL = "https://www.wsaz.com/2026/12/22/family-remembers-murder-victim-killed-by-estranged-husband/"
pk_added = add_dev(pk, {
    "date": "2026-12-21",
    "text": "REPORTED: WSAZ airs and publishes an interview with Kleinke's niece Kelsey Swackhamer and brother Jonathan Matthews remembering Trish Kleinke, 48. The report reiterates the sheriff's office account that her estranged husband had previously been charged with domestic violence, is suspected in burning her house down in October, and allegedly cut off his ankle monitor after violating a protection order before killing her and himself. (WSAZ, published Dec. 21, 7:30 p.m. EST)",
    "url": WSAZ_URL,
})
add_comm(pk, "WSAZ (Dec. 21, 2026): Family remembers murder victim Trish Kleinke", WSAZ_URL)

# 2. Tyler Sieber: @ICEgov / @DHSgov X post Dec. 21 + Lake County IL 2016 warrant / felony details from Fox News
ts = next(c for c in cs["cases"] if c["id"] == "tyler-sieber")
ICE_X = "https://x.com/ICEgov/status/2135100806965985405"
ts_added = add_dev(ts, {
    "date": "2026-12-21",
    "text": "DOCUMENTED: U.S. Immigration and Customs Enforcement (@ICEgov, reposted by @DHSgov) posts a statement highlighting Tyler Sieber's killing, stating Raul Antonio Escobar-Paz was ordered removed in May 2016 before an immigration judge canceled the order, was released on cash bond in June 2026 after multiple DUI charges, and now has an ICE detainer lodged against him. (ICE / DHS official X account)",
    "url": ICE_X,
})
add_comm(ts, "ICE / DHS official statement on X (Dec. 21, 2026): Tyler Sieber / Escobar-Paz", ICE_X)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print(f"updates ok: patricia-kleinke={pk_added}, tyler-sieber={ts_added}")
