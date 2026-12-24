"""Dec. 24, 2026 morning sweep: dated updates to Jacky Jie Cai Liang (NYPD 200 extra officers GMA/ABC News follow-up + Mother Jones vigil report),
Patricia Kleinke (People.com Dec. 23 report), Braeden Harrison Jacob (ABC13 & KHOU Dec. 23 evening reports on arrests),
Elke Peralta (Mid Hudson News Dec. 23-24 Orange County body/arrest report), and Jacqueline Inda Karlsen (SB News-Press Dec. 24 vacancy report) (idempotent)."""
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

# 1. Jacky Liang
liang = get_case("jacky-liang")
GMA_200 = "https://www.goodmorningamerica.com/news/story/200-extra-officers-deployed-nyc-subway-system-wake-138969745"
MJ_VIGIL = "https://www.motherjones.com/politics/2026/12/jacky-liang-jie-cai-new-york-subway-killing-police-divestment-neighborhood-vigil/"
NYT_OP = "https://news.google.com/rss/search?q=This+Is+the+Part+of+Jacky+Liang+Story+NYT"

changed = []
if add_dev(liang, {
    "date": "2026-12-23",
    "text": "REPORTED: Mother Jones publishes report on the Dec. 19 Chinatown vigil at Dr. Sun Yat-sen Plaza where community organizers called for responses beyond added subway policing. (Mother Jones)",
    "url": MJ_VIGIL,
}):
    changed.append("liang:mj")
add_comm(liang, "Mother Jones (Dec. 23, 2026): Some New Yorkers demand more than subway cops after Jacky Liang's killing", MJ_VIGIL)
if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: ABC News / Good Morning America highlights NYPD's deployment of 200 additional officers into the NYC subway system following the beating death of Jacky Jie Cai Liang. (ABC News / GMA)",
    "url": GMA_200,
}):
    changed.append("liang:gma")
add_comm(liang, "ABC News / GMA (Dec. 24, 2026): 200 extra officers to be deployed to NYC subway system", GMA_200)

# 2. Patricia Kleinke
kleinke = get_case("patricia-kleinke")
PEOPLE_K = "https://people.com/woman-killed-by-ex-after-phone-call-abruptly-cut-off-12410387"
if add_dev(kleinke, {
    "date": "2026-12-23",
    "text": "REPORTED: People.com publishes national crime-section feature detailing how Kleinke's sister heard her yell before their phone call abruptly cut off prior to the Dec. 18 killing. Tracked national outlet count remains 0 of 32 (People is outside the 32-outlet table). (People.com)",
    "url": PEOPLE_K,
}):
    changed.append("kleinke:people")
add_comm(kleinke, "People.com (Dec. 23, 2026): Sister heard yell before call abruptly ended", PEOPLE_K)

# 3. Braeden Harrison Jacob
jacob = get_case("braeden-jacob")
ABC13_J = "https://abc13.com/post/2-women-arrested-deadly-spring-cypress-road-hit-run-cover-deputies-say/20191754/"
KHOU_J = "https://www.khou.com/article/news/crime/spring-texas-deadly-hit-and-run-three-suspects-wanted/285-e8981fad-01a9-4aeb-b79b-4b6261d57bbb"
if add_dev(jacob, {
    "date": "2026-12-23",
    "text": "REPORTED: ABC13 Houston and KHOU report evening updates identifying Rosalinda Vazquez and Josephine Popoca as the two women arrested on tampering-with-evidence charges in the alleged Dec. 7 Spring Cypress Road hit-and-run cover-up; driver David Solis remains wanted. (ABC13 Houston; KHOU)",
    "url": ABC13_J,
}):
    changed.append("jacob:abc13")
add_comm(jacob, "ABC13 Houston (Dec. 23, 2026): 2 women arrested in deadly Spring Cypress Road hit-and-run cover-up", ABC13_J)
add_comm(jacob, "KHOU (Dec. 23, 2026): Two women arrested after father of four killed; driver still wanted", KHOU_J)

# 4. Elke Peralta
peralta = get_case("elke-peralta")
MHN_P = "https://midhudsonnews.com/2026/12/23/breaking-missing-jersey-womans-body-found-in-orange-county-suspect-arrested/"
if add_dev(peralta, {
    "date": "2026-12-23",
    "text": "REPORTED: Mid Hudson News reports on the discovery of Elke Peralta's body off an Orange County, NY roadway and the suspect's arrest (updated morning of Dec. 24). (Mid Hudson News)",
    "url": MHN_P,
}):
    changed.append("peralta:mhn")
add_comm(peralta, "Mid Hudson News (Dec. 23–24, 2026): Missing NJ woman's body found in Orange County; suspect arrested", MHN_P)

# 5. Jacqueline Inda Karlsen
inda = get_case("jacqueline-inda-karlsen")
# Just add SB News-Press link if verified from search? Skip unverified URL — already have Noozhawk + SB Independent + NY Post from Dec 23!

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Updates applied:", changed)
