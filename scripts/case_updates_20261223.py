"""Dec. 23, 2026 morning sweep: dated updates to Eugene Wong & Sue Brown (NY Post + CBS News national video),
Jacky Jie Cai Liang (Citadel Securities CEO Peng Zhao / TAAF $25M Asian American Safety Fund),
and Jin Yu (amNewYork + Townhall coverage of widowed husband's homelessness) (idempotent)."""
import json, os, datetime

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

# 1. Eugene Wong & Sue Brown: NY Post (Dec. 22, 2:52 p.m. ET) + CBS News national video (Dec. 22, 7:09 p.m. EST) -> 4 of 32 national!
wb = get_case("wong-brown")
WB_NYP = "https://nypost.com/2026/12/22/us-news/bodycam-shows-bay-area-police-rescue-hostage-from-bible-study-attack/"
WB_CBS = "https://www.cbsnews.com/video/inside-deadly-san-francisco-bible-study-hostage-situation/"

add_dev(wb, {
    "date": "2026-12-22",
    "text": "REPORTED: Following SFPD's Dec. 21 bodycam release, the New York Post publishes its first story we found on the case (Dec. 22, 2:52 p.m. ET) and CBS News posts a national broadcast video segment by Jonathan Vigliotti (Dec. 22, 7:09 p.m. EST), 11 days after the Dec. 11 attack. Tracked national coverage rises from 2 to 4 of 32 outlets (USA Today, ABC News, New York Post, CBS News). (New York Post; CBS News)",
    "url": WB_NYP,
})
add_comm(wb, "New York Post (Dec. 22, 2026): Bodycam shows cop shoot murder suspect holding knife to hostage", WB_NYP)
add_comm(wb, "CBS News national video (Dec. 22, 2026): Inside the deadly San Francisco Bible study hostage situation", WB_CBS)

for oid, first, title, url, how in [
    ("nypost", "2026-12-22T14:52:41-05:00",
     "Dramatic bodycam footage shows California cop shoot murder suspect as he holds knife to hostage's throat",
     WB_NYP, "article page metadata (2026-12-22T19:52:41Z)"),
    ("cbs", "2026-12-22T19:09:00-05:00",
     "Inside the deadly San Francisco Bible study hostage situation (national video)",
     WB_CBS, "CBS News video page metadata (2026-12-22T19:09:00-0500)"),
]:
    row = next(t for t in wb["timeline"] if t["outlet_id"] == oid)
    if not row.get("first"):
        row.update(
            first=first, title=title, url=url,
            days_after=(datetime.date(2026, 12, 22) - datetime.date(2026, 12, 11)).days,
            how=how,
        )
        row.pop("note", None)

wb["share"] = wb["share"].replace("2 of 32", "4 of 32")

# 2. Jacky Jie Cai Liang: Citadel Securities CEO Peng Zhao & TAAF launch $25M Asian American Safety Fund (Dec. 22, 2026)
jl = get_case("jacky-liang")
JL_CITADEL = "https://www.citadelsecurities.com/news-and-insights/peng-zhao/peng-zhao-and-taaf-announce-the-asian-american-safety-fund/"
JL_SCMP = "https://www.scmp.com/business/article/3379151/citadel-securities-ceo-leads-donors-us25-million-safety-fund-after-jacky-liang-death"

add_dev(jl, {
    "date": "2026-12-22",
    "text": "DOCUMENTED: Citadel Securities CEO Peng Zhao and The Asian American Foundation (TAAF) announce the launch of the Asian American Safety Fund with an initial $25 million commitment in response to Jacky Liang's death. Five stated priorities include direct support for victims' families, working with NYPD/MTA to increase subway patrols, public-safety accountability metrics for the Mayor's Office, criminal-justice reforms targeting repeat-offender gaps, and youth violence-prevention programs. Also reported Dec. 23 by South China Morning Post. (Citadel Securities; SCMP)",
    "url": JL_CITADEL,
})
add_comm(jl, "Citadel Securities (Dec. 22, 2026): Peng Zhao and TAAF announce $25M Asian American Safety Fund", JL_CITADEL)
add_comm(jl, "South China Morning Post (Dec. 23, 2026): Citadel Securities CEO leads donors for US$25M fund", JL_SCMP)

# 3. Jin Yu: amNewYork & Townhall follow-ups on widowed husband's homelessness (outside tracked 32 national list)
jy = get_case("jin-yu")
JY_AMNY = "https://www.amny.com/news/husband-woman-murdered-chinatown-homeless/"
JY_TH = "https://townhall.com/news/amy-curtis/2026/12/22/chinese-man-slept-on-subway-after-wife-murdered-by-illegal-alien-n2688488"

add_comm(jy, "amNewYork (Dec. 22, 2026): Devastated husband of woman murdered in Chinatown left homeless", JY_AMNY)
add_comm(jy, "Townhall (Dec. 22, 2026): Wife murdered by career criminal; NYC waited weeks to help husband", JY_TH)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("APPLIED Dec. 23 updates: wong-brown (4/32), jacky-liang ($25M fund), jin-yu (amNY/Townhall commentary)")
