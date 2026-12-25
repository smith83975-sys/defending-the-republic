"""Dec. 25, 2026 morning sweep: dated updates to Jacky Jie Cai Liang (NY Post Christmas Eve family message,
WSJ Opinion on Raise the Age / juvenile justice), Chevelle Lassai (Atlanta Black Star Dec. 24 report),
and Sherlyn Oplan (Universal Hub Dec. 23 jurisdiction note) (idempotent)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

def get_case(cid):
    return next(c for c in cs["cases"] if c["id"] == cid)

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

changed = []

# 1. Jacky Liang
liang = get_case("jacky-liang")
NYP_XMAS = "https://nypost.com/2026/12/24/us-news/jacky-liangs-family-vows-to-continue-fighting-for-justice-in-christmas-eve-message/"
WSJ_RTA = "https://www.wsj.com/opinion/free-expression/a-broken-juvenile-justice-system-led-to-jacky-liangs-murder-e46389d8"

if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: In a Christmas Eve message obtained by the New York Post (11:31 p.m. ET), cousin Jiming 'Jimmy' Wu says the family will travel to their ancestral village in Enping, China to tell Liang's 75-year-old mother in person of his death and place his memorial tablet beside their ancestors, vowing to continue seeking justice. (New York Post)",
    "url": NYP_XMAS,
}):
    changed.append("liang:nyp_xmas_message")
add_comm(liang, "New York Post (Dec. 24, 2026): Family vows to continue fighting for justice in Christmas Eve message", NYP_XMAS)

if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: The Wall Street Journal publishes an opinion column examining New York's Raise the Age law and juvenile justice system in the wake of Liang's killing (indexed Dec. 25, 2026 00:13 UTC / Dec. 24, 7:13 p.m. ET). (WSJ Opinion)",
    "url": WSJ_RTA,
}):
    changed.append("liang:wsj_opinion_rta")
add_comm(liang, "The Wall Street Journal Opinion (Dec. 24, 2026): From New York's 'Raise the Age' Law to Jacky Liang's Murder", WSJ_RTA)

# 2. Chevelle Lassai
lassai = get_case("chevelle-lassai")
ABS_LASSAI = "https://atlantablackstar.com/2026/12/24/texas-mother-killed-after-deputy-leaves-scene/"
if add_dev(lassai, {
    "date": "2026-12-24",
    "text": "REPORTED: Atlanta Black Star publishes a follow-up report examining the Fort Bend County deputy's departure before Lassai's killing. Tracked national outlet count remains 1 of 32 (New York Post). (Atlanta Black Star)",
    "url": ABS_LASSAI,
}):
    changed.append("lassai:atlanta_black_star")
add_comm(lassai, "Atlanta Black Star (Dec. 24, 2026): Texas mother killed after deputy leaves scene", ABS_LASSAI)

# 3. Sherlyn Oplan
oplan = get_case("sherlyn-oplan")
UH_OPLAN = "https://www.universalhub.com/2026/man-charged-murder-parking-lot-under-i-93-south-end"
if add_dev(oplan, {
    "date": "2026-12-23",
    "text": "DOCUMENTED: Universal Hub notes Massachusetts State Police detectives — rather than Boston Police alone — handled the arrest because the Traveler Street parking lot sits under Interstate 93, which falls under State Police jurisdiction. Tracked national outlet count remains 0 of 32. (Universal Hub)",
    "url": UH_OPLAN,
}):
    changed.append("oplan:universal_hub_jurisdiction")
add_comm(oplan, "Universal Hub (Dec. 23, 2026): Man charged with murder in parking lot under I-93 in the South End", UH_OPLAN)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Updates applied:", changed)
