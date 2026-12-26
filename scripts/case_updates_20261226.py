"""Morning sweep Dec. 26, 2026 updates to existing cases (idempotent):
1. braeden-jacob: FLIPS 0/32 -> 2/32 national after Fox News (Dec. 26, 2:30 a.m. ET) and New York Post (Dec. 26, 6:54 a.m. ET)
   both published national reports on wanted driver David Vazquez Solis (rechecked via data/raw/jacob_recheck_20261226_gnews.json).
2. jacky-liang: Adds Dec. 25, 2026 New York Daily News report (and Dec. 26 SCMP follow-up) on family traveling to China
   to break the news to Jacky's mother.
"""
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

# 1. Braeden Harrison Jacob — 0/32 -> 2/32 national on Dec. 26, 2026 (day 19)
jacob = get_case("braeden-jacob")
FOX_26 = "https://www.foxnews.com/us/previously-deported-illegal-migrant-wanted-fatal-hit-and-run-killed-father-four-texas"
NYP_26_GNEWS = "https://news.google.com/rss/articles/CBMi1AFBVV95cUxPM3gyNzFqY3BVeV8xWXI4ZF9iUFJrWmNyeTU5RnA1dzFnb1BQQ2FmZ2stUUVKemZKc0k5NmtKYzc1d1dlZEI1YnVQYlZhMlNMcFdGdS1NMWFFV1dGdTh4MUJ6THBfSXdMRFZ0TTloS1ZKbjhUeGViRDZvbzhYNXVxN3pKU1c5LTRwNkRlYThIbnUyTkpQTXQ5Qi1vVC02cVEwVnlRT1FhU0lHYjVyOExQLXc1MkhfV1NxWW1nclpTV3pYS1U5aUNOZ1dlQXpvU25fdEgtQw?oc=5"

new_share = "Braeden Harrison Jacob, 32, a father of four including a one-month-old baby, was killed Dec. 7, 2026, in a wrong-way hit-and-run motorcycle crash in Spring, TX. On Dec. 23, deputies arrested the wanted driver's wife and adult stepdaughter (Fox News writes 'daughter') on felony tampering-with-evidence charges. Wanted suspect David Vazquez Solis, 33 — deported in 2018 and wanted by ICE, per Constable Mark Herman — remains at large. On Dec. 26 (day 19), Fox News and New York Post became the first 2 of 32 tracked national outlets to cover the case."
new_summary = "Father of four Braeden Harrison Jacob, 32, was killed Dec. 7, 2026, in a Spring, TX wrong-way hit-and-run. Wanted driver David Vazquez Solis, 33 (deported in 2018 and wanted by ICE, per Constable Mark Herman), remains at large after his wife and adult stepdaughter were arrested Dec. 23 for felony tampering with evidence. Rechecked Dec. 26, 2026 (day 19): 2 of 32 tracked national outlets found (Fox News and New York Post; first national coverage 19 days after the crash)."
new_hero = jacob["hero"].replace(
    "Checked Dec. 23, 2026: 0 of 32 tracked national outlets found.",
    "Rechecked Dec. 26, 2026 (day 19): 2 of 32 tracked national outlets found — Fox News (2:30 a.m. ET) and New York Post (6:54 a.m. ET) both broke national stories, citing authorities that Solis was previously deported in 2018."
)
if jacob["share"] != new_share:
    jacob["share"] = new_share
    changed.append("jacob:share")
if jacob["summary"] != new_summary:
    jacob["summary"] = new_summary
    changed.append("jacob:summary")
if jacob["hero"] != new_hero:
    jacob["hero"] = new_hero
    changed.append("jacob:hero")

for row in jacob["timeline"]:
    if row.get("outlet_id") == "fox" and row.get("scope") == "national":
        if row.get("first") is None:
            row["first"] = "2026-12-26T02:30:24-05:00"
            row["title"] = "Previously deported illegal migrant wanted in fatal hit-and-run that killed father of four in Texas"
            row["url"] = FOX_26
            row["days_after"] = 19
            row["how"] = "Google News RSS pubDate (2026-12-26 07:30 UTC / 2:30 a.m. ET); direct article verified (notes 2018 deportation; refers to Josephine Popoca as 'daughter' while local reports say 'stepdaughter')"
            row.pop("note", None)
            changed.append("jacob:tl_fox")
    elif row.get("outlet_id") == "nypost" and row.get("scope") == "national":
        if row.get("first") is None:
            row["first"] = "2026-12-26T06:54:00-05:00"
            row["title"] = "Previously deported illegal migrant wanted in fatal hit-and-run that killed dad of four in Texas"
            row["url"] = NYP_26_GNEWS
            row["days_after"] = 19
            row["how"] = "Google News RSS pubDate (2026-12-26 11:54 UTC / 6:54 a.m. ET); rechecked Dec. 26, 2026"
            row.pop("note", None)
            changed.append("jacob:tl_nypost")
    elif row.get("scope") == "national" and row.get("first") is None:
        row["note"] = 'Not found in Dec. 26, 2026 Google News site: searches (("Braeden Jacob" OR "David Vazquez Solis" OR "Rosalinda Benitez Vazquez" OR "Josephine Isabel Popoca" OR "Josephine Popoca" OR "Rosalinda Vazquez")). Not found is a data point, not proof, and says nothing about why.'

if add_dev(jacob, {
    "date": "2026-12-26",
    "text": "REPORTED: First tracked national coverage arrives on day 19: Fox News (2:30 a.m. ET) and New York Post (6:54 a.m. ET) publish national stories reporting that wanted driver David Vazquez Solis was deported from the U.S. in 2018 (Fox News also notes Flock cameras tracked the vehicle; writes 'daughter' for Josephine Popoca where local outlets wrote 'stepdaughter'). National count moves from 0/32 to 2/32. (Fox News; New York Post)",
    "url": FOX_26,
}):
    changed.append("jacob:dev_dec26")

if add_comm(jacob, "Fox News (Dec. 26, 2026): Previously deported illegal migrant wanted in fatal hit-and-run that killed father of four in Texas", FOX_26):
    changed.append("jacob:comm_fox")
if add_comm(jacob, "New York Post (Dec. 26, 2026): Previously deported illegal migrant wanted in fatal hit-and-run that killed dad of four in Texas", NYP_26_GNEWS):
    changed.append("jacob:comm_nypost")

# 2. Jacky Jie Cai Liang — Dec. 25–26 family travel to China updates
liang = get_case("jacky-liang")
NYDN_25 = "https://www.nydailynews.com/2026/12/25/jacky-liangs-family-break-news-death-mom-in-china/"
SCMP_26 = "https://www.scmp.com/news/china/article/3379404/cousin-slain-chef-jacky-liang-break-news-victims-mother-china"

if add_dev(liang, {
    "date": "2026-12-25",
    "text": "REPORTED: New York Daily News reports Jacky Liang's family is traveling to China to break the news of his death in person to his elderly mother (followed Dec. 26 by South China Morning Post reporting Liang's cousin is traveling to tell her). (New York Daily News; South China Morning Post)",
    "url": NYDN_25,
}):
    changed.append("liang:dev_china_trip")

if add_comm(liang, "New York Daily News (Dec. 25, 2026): Family traveling to China to break news to victim's mom", NYDN_25):
    changed.append("liang:comm_nydn")
if add_comm(liang, "South China Morning Post (Dec. 26, 2026): Cousin of slain chef Jacky Liang to break news to victim's mother in China", SCMP_26):
    changed.append("liang:comm_scmp")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", changed)
print("Total cases:", len(cs["cases"]))
