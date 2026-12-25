"""Dec. 25, 2026 evening sweep: dated updates to Sherlyn Oplan (Boston Globe court-record details naming
Judge Cathleen E. Campbell and Nov. 3 bail-revocation denial + CBS Boston local affiliate note; 0/32 national confirmed)
and Jacky Jie Cai Liang (Washington Times Dec. 25 on Chevalier remarks, Amsterdam News Dec. 24 MLK healing summit,
Bushwick Daily Dec. 25 on $2M anti-hate ad campaign, WTNH Hartford vigil) (idempotent)."""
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

# 1. Sherlyn Oplan
oplan = get_case("sherlyn-oplan")
GLOBE_24 = "https://www.bostonglobe.com/2026/12/24/metro/south-end-stabbing-suspect-prior-stabbing-case/"
MASSLIVE_24 = "https://www.masslive.com/boston/2026/12/more-details-released-on-boston-stabbing-death-as-suspect-held-without-bail.html"
CBS_BOS_24 = "https://www.cbsnews.com/boston/video/man-charged-with-murder-in-stabbing-death-of-security-guard-in-boston-parking-lot/"

if oplan["person"] != "Sherlyn Oplan, 42 (victim); Roberto Mercado Falero, 45 (charged, not convicted)":
    oplan["person"] = "Sherlyn Oplan, 42 (victim); Roberto Mercado Falero, 45 (charged, not convicted)"
    changed.append("oplan:person_full_name")

if add_dev(oplan, {
    "date": "2026-11-03",
    "text": "DOCUMENTED: Suffolk Superior Court Judge Cathleen E. Campbell denies prosecutors' motion to revoke Roberto Mercado Falero's $2,500 bail in his June 2025 homeless-shelter stabbing case — despite filings stating he had removed his tracker and been unreachable by probation since August — and instead orders him to wear a GPS monitor. Suffolk DA spokesperson James Borghesani confirms the ruling by email Dec. 24. (The Boston Globe, citing court records)",
    "url": GLOBE_24,
}):
    changed.append("oplan:nov3_campbell_ruling")

if add_dev(oplan, {
    "date": "2026-12-24",
    "text": "DOCUMENTED: The Boston Globe publishes full court-record and police-report details naming defendant Roberto Mercado Falero, 45 (held without bail by Judge James Stanton pending Jan. 22, 2027), noting his June 2025 alleged shelter-stabbing victim was kept on a liquid diet for months, and reporting witness statements that the Dec. 20 fight began after Oplan argued with a man and woman and struck the woman before a crowd armed with knives intervened. Local CBS Boston affiliate posts video (Dec. 24, 5:25 p.m. ET). Dec. 25 re-check of all 32 tracked national outlets (34 domains, 0 errors): still 0 of 32 national. (The Boston Globe; MassLive; CBS Boston)",
    "url": GLOBE_24,
}):
    changed.append("oplan:globe_details_and_recheck")

add_comm(oplan, "The Boston Globe (Dec. 24, 2026): Held without bail; Judge Cathleen E. Campbell denied Nov. 3 bail revocation", GLOBE_24)
add_comm(oplan, "MassLive (Dec. 24, 2026): More details released as Roberto Mercado Falero held without bail", MASSLIVE_24)
add_comm(oplan, "CBS Boston local affiliate (Dec. 24, 2026): Video report on murder charge", CBS_BOS_24)

# Note CBS Boston affiliate on cbs national timeline row if not already noted
for t in oplan.get("timeline", []):
    if t.get("outlet_id") == "cbs" and "CBS Boston" not in (t.get("how") or ""):
        t["how"] = (t.get("how") or "") + " (Dec. 25 re-check: single cbsnews.com hit is local CBS Boston affiliate video, counted as local.)"
        changed.append("oplan:cbs_affiliate_note")

# 2. Jacky Liang
liang = get_case("jacky-liang")
WT_CHEVALIER = "https://www.washingtontimes.com/news/2026/dec/25/rep-elect-darializa-chevalier-says-nypd-partly-blame-death-jacky/"
AMNEWS_24 = "https://amsterdamnews.com/news/2026/12/24/mlk-weekend-healing-summit-for-black-asian-communities-jacky-liang-death/"
BUSHWICK_2M = "https://bushwickdaily.com/politics/mamdani-taps-2-million-for-nyc-anti-hate-ad-campaign-after-jacky-liang-killing/"
WTNH_HARTFORD = "https://www.wtnh.com/news/connecticut/hartford/hartford-community-holding-vigil-in-honor-of-jacky-liang/"

if add_dev(liang, {
    "date": "2026-12-24",
    "text": "REPORTED: New York Amsterdam News reports community leaders are planning a Martin Luther King Jr. weekend healing summit for Black and Asian communities following Liang's death. (New York Amsterdam News)",
    "url": AMNEWS_24,
}):
    changed.append("liang:amsterdam_news_summit")
add_comm(liang, "New York Amsterdam News (Dec. 24, 2026): Leaders plan MLK weekend healing summit after Liang death", AMNEWS_24)

if add_dev(liang, {
    "date": "2026-12-25",
    "text": "REPORTED: The Washington Times reports Rep.-elect Darializa Avila Chevalier's remarks saying law enforcement was partly to blame for Liang's killing, expanding national coverage following the Dec. 24 New York Post report. (The Washington Times)",
    "url": WT_CHEVALIER,
}):
    changed.append("liang:washtimes_chevalier")
add_comm(liang, "The Washington Times (Dec. 25, 2026): Rep.-elect Darializa Chevalier says NYPD partly to blame", WT_CHEVALIER)

if add_dev(liang, {
    "date": "2026-12-25",
    "text": "REPORTED: Bushwick Daily reports on Mayor Mamdani allocating $2 million for an NYC anti-hate ad campaign following the killing. (Bushwick Daily)",
    "url": BUSHWICK_2M,
}):
    changed.append("liang:bushwick_2m")
add_comm(liang, "Bushwick Daily (Dec. 25, 2026): Mamdani taps $2M for anti-hate ad campaign", BUSHWICK_2M)

if add_dev(liang, {
    "date": "2026-12-25",
    "text": "REPORTED: Hartford, Connecticut community members hold a vigil in honor of Jacky Liang (indexed Dec. 25, 2026). (WTNH)",
    "url": WTNH_HARTFORD,
}):
    changed.append("liang:wtnh_hartford_vigil")
add_comm(liang, "WTNH News 8 (Dec. 25, 2026): Hartford community holds vigil in honor of Jacky Liang", WTNH_HARTFORD)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Updates applied:", changed)
