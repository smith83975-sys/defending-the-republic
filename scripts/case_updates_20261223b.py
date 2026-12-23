"""Dec. 23, 2026 evening sweep: dated updates to Jacqueline Inda Karlsen (resigned from school board + NY Post follow-up),
Jacky Jie Cai Liang (Rep. Grace Meng / Mayor Mamdani 'Get Home Safe' agenda + NY Post $25M fund coverage),
Patricia Kleinke (family launches 'Trish's Law' campaign), and Tyler Sieber (Fox News father interview video) (idempotent)."""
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

# 1. Jacqueline Inda Karlsen: RESIGNED Dec. 23 + NY Post follow-up
inda = get_case("jacqueline-inda-karlsen")
NOOZ_RESIGN = "https://www.noozhawk.com/jacqueline-inda-karlsen-resigns-from-santa-barbara-school-board-following-felony-charges/"
INDEP_RESIGN = "https://www.independent.com/posts/new-santa-barbara-school-boardmember-resigns-after-being-charged-with-32-felonie-1"
NYP_DEC23 = "https://nypost.com/2026/12/23/us-news/inside-santa-barbara-school-board-members-fraud-web-after-felony-charges/"

add_dev(inda, {
    "date": "2026-12-23",
    "text": "DOCUMENTED: Jacqueline Inda Karlsen resigns from the Santa Barbara Unified School District Board of Trustees, eight days after being sworn in on Dec. 15 and six days after her Dec. 17 arrest on 32 felony counts. District spokesperson Ed Zuchelli announced the resignation; the board has 60 days to fill the Trustee Area 1 vacancy. (Noozhawk; Santa Barbara Independent)",
    "url": NOOZ_RESIGN,
})
add_dev(inda, {
    "date": "2026-12-23",
    "text": "REPORTED: The New York Post publishes a follow-up (Dec. 23, 5:21 p.m. ET) detailing allegations of bogus invoices, forged pay stubs, and fake insurance certificates. Charged, not convicted. (New York Post)",
    "url": NYP_DEC23,
})
add_comm(inda, "Noozhawk (Dec. 23, 2026): Jacqueline Inda Karlsen resigns from Santa Barbara school board", NOOZ_RESIGN)
add_comm(inda, "Santa Barbara Independent (Dec. 23, 2026): New school boardmember resigns after 32 felony charges", INDEP_RESIGN)
add_comm(inda, "New York Post (Dec. 23, 2026): Inside Santa Barbara school board member's alleged fraud web", NYP_DEC23)

if "resigned Dec. 23" not in inda.get("summary", ""):
    inda["summary"] = inda["summary"].replace(
        "the county Democratic Party called for her resignation Dec. 22.",
        "the county Democratic Party called for her resignation Dec. 22, and she resigned Dec. 23 — eight days after taking office."
    )
if "resigned Dec. 23" not in inda.get("share", ""):
    inda["share"] = inda["share"].replace(
        "the county Democratic Party called for her resignation Dec. 22.",
        "the county Democratic Party called for her resignation Dec. 22, and she resigned Dec. 23."
    )

# 2. Jacky Jie Cai Liang: 'Get Home Safe' agenda + NY Post $25M fund coverage
liang = get_case("jacky-liang")
CBS_GHS = "https://www.cbsnews.com/newyork/news/get-home-safe-legislation-zohran-mamdani-grace-meng-nyc-jacky-liang/"
NYP_FUND = "https://nypost.com/2026/12/23/us-news/asian-american-foundation-launches-25m-safety-fund-after-jacky-liang-murder/"
CSPAN_GHS = "https://www.c-span.org/program/news-conference/nyc-mayor-mamdani-rep-grace-meng-make-public-safety-announcement/689367"

add_dev(liang, {
    "date": "2026-12-23",
    "text": "REPORTED: Rep. Grace Meng, joined by NYC Mayor Zohran Mamdani, introduces the federal 'Get Home Safe' agenda in the wake of Jacky Liang's subway killing, calling for youth violence prevention, hate-crime prevention, transit safety modernization, and community policing ahead of the Jan. 3 Congress. The New York Post also reports on TAAF's $25M Asian American Safety Fund. (CBS New York; C-SPAN; New York Post)",
    "url": CBS_GHS,
})
add_comm(liang, "CBS New York (Dec. 23, 2026): Federal 'Get Home Safe' legislation aims to reduce crime after Jacky Liang's murder", CBS_GHS)
add_comm(liang, "C-SPAN (Dec. 23, 2026): NYC Mayor Mamdani & Rep. Grace Meng public safety announcement", CSPAN_GHS)
add_comm(liang, "New York Post (Dec. 23, 2026): Asian American Foundation launches $25M safety fund after Jacky Liang murder", NYP_FUND)

# 3. Patricia Kleinke: family campaign for 'TRISH'S LAW'
kleinke = get_case("patricia-kleinke")
SCDN_LAW = "https://sciotocountydailynews.com/she-asked-for-protection-now-family-wants-trishs-law/"

add_dev(kleinke, {
    "date": "2026-12-23",
    "text": "REPORTED: Scioto County Daily News reports Patricia Kleinke's family and supporters have launched a campaign for 'TRISH'S LAW,' seeking stronger Ohio protections for domestic-violence victims facing escalating threats and repeated protection-order violations. (Scioto County Daily News)",
    "url": SCDN_LAW,
})
add_comm(kleinke, "Scioto County Daily News (Dec. 23, 2026): She asked for protection. Now family wants 'Trish's Law'", SCDN_LAW)

# 4. Tyler Sieber: Fox News Dec. 23 video segment featuring father
sieber = get_case("tyler-sieber")
FOX_VID = "https://www.foxnews.com/video/6410105444112"

add_dev(sieber, {
    "date": "2026-12-23",
    "text": "REPORTED: Fox News posts a follow-up video segment featuring Tyler Sieber's father speaking out after the arrest and ICE statement. (Fox News Video; already counted as 1 of 32 national outlets from Dec. 21)",
    "url": FOX_VID,
})
add_comm(sieber, "Fox News Video (Dec. 23, 2026): Father speaks out after illegal immigrant charged in son's road rage killing", FOX_VID)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("UPDATED inda, liang, kleinke, sieber. Total cases:", len(cs["cases"]))
