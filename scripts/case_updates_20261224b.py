"""Dec. 24, 2026 evening sweep: dated updates to Jacky Jie Cai Liang (NY Post report on Darializa Avila Chevalier remarks,
Fox News video on hate-crime debate, WMNF 88.5 FM St. Petersburg vigil) and Anthony Cuthbert (Action News Jax Dec. 24 report) (idempotent)."""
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
NYP_CHEVALIER = "https://nypost.com/2026/12/24/us-news/darializa-avila-chevalier-uses-fuzzy-logic-to-claim-cops-failed-jacky-liangs-alleged-killers/"
FOX_VID = "https://www.foxnews.com/video/6410104421112"
WMNF_VIGIL = "https://www.wmnf.org/st-petersburg-asian-community-holds-vigil-christmas-eve-for-jie-cai-jacky-liang/"

if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: New York Post reports incoming U.S. Rep. Darializa Avila Chevalier's NY1 remarks asserting police failed the teens accused in Liang's killing because they had 'prior police contact and that didn't stop them.' (New York Post, 4:27 p.m. ET)",
    "url": NYP_CHEVALIER,
}):
    changed.append("liang:nyp_chevalier")
add_comm(liang, "New York Post (Dec. 24, 2026): Incoming Rep. Darializa Avila Chevalier remarks on police and accused teens", NYP_CHEVALIER)

if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: Fox News posts video segment examining Democrats' responses to whether the fatal subway beating of Jacky Liang was a hate crime. (Fox News Video)",
    "url": FOX_VID,
}):
    changed.append("liang:fox_vid")
add_comm(liang, "Fox News Video (Dec. 24, 2026): Dems respond to questions over whether fatal subway beating was a hate crime", FOX_VID)

if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: WMNF 88.5 FM reports St. Petersburg, FL Asian community held a Christmas Eve vigil honoring Jie Cai (Jacky) Liang. (WMNF 88.5 FM)",
    "url": WMNF_VIGIL,
}):
    changed.append("liang:wmnf_vigil")
add_comm(liang, "WMNF 88.5 FM (Dec. 24, 2026): St. Petersburg Asian community holds Christmas Eve vigil for Jacky Liang", WMNF_VIGIL)

# 2. Anthony Cuthbert
cuthbert = get_case("anthony-cuthbert")
ANJ_C = "https://www.actionnewsjax.com/news/local/former-st-augustine-police-assistant-chief-sentenced-5-years-probation-grand-theft-charge/T2QGDDDOCBFGFEAM7M2L4N4IRM/"
if add_dev(cuthbert, {
    "date": "2026-12-24",
    "text": "REPORTED: Action News Jax publishes regional TV report on Cuthbert's five-year probation sentence for grand theft (10:43 a.m. EST). Tracked national outlet count remains 0 of 32. (Action News Jax)",
    "url": ANJ_C,
}):
    changed.append("cuthbert:anj")
add_comm(cuthbert, "Action News Jax (Dec. 24, 2026): Former St. Augustine assistant chief sentenced to 5 years probation", ANJ_C)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Updates applied:", changed)
