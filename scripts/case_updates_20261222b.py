"""Dec. 22, 2026 evening sweep: dated updates to Chevelle Lassai, Brittany Lane,
Eugene Wong & Sue Brown, Patricia Kleinke, and Jacky Liang (idempotent)."""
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

# 1. Chevelle Lassai: NY Post (Dec. 22, 2:38 p.m. ET) — 1st tracked national outlet! + People.com (Dec. 22, 1:52 p.m. ET)
cl = get_case("chevelle-lassai")
CL_NYP = "https://nypost.com/2026/12/22/us-news/texas-mom-begged-911-for-protection-from-ex-husband-who-killed-her-minutes-after-cops-left/"
CL_PEOPLE = "https://people.com/man-killed-ex-wife-and-self-as-she-begged-police-for-protection-12407068"
add_dev(cl, {
    "date": "2026-12-22",
    "text": "REPORTED: The New York Post publishes its first story we found on the case (Dec. 22, 2:38 p.m. ET), 20 days after the Dec. 2 killing, reporting on the 911 audio obtained by Click2Houston. It is the first tracked national outlet we found covering the case (1 of 32; 31 not found in Dec. 22 web cross-checks). Outside the tracked list, People.com also published a story Dec. 22 (1:52 p.m. EST). (New York Post; People.com)",
    "url": CL_NYP,
})
add_comm(cl, "New York Post (Dec. 22, 2026): 911 call shows mom begging for protection against ex", CL_NYP)
add_comm(cl, "People.com (Dec. 22, 2026): Texas woman begged police to protect her while moving out", CL_PEOPLE)

np_cl = next(t for t in cl["timeline"] if t["outlet_id"] == "nypost")
if not np_cl.get("first"):
    np_cl.update(
        first="2026-12-22T14:38:00-05:00",
        title="911 call shows mom begging for protection against ex — who killed her minutes after deputies left her",
        url=CL_NYP,
        days_after=(datetime.date(2026, 12, 22) - datetime.date(2026, 12, 2)).days,
        how="article page (Dec. 22, 2026, 2:38 p.m. ET); web search cross-check",
    )
    np_cl.pop("note", None)

cl["share"] = cl["share"].replace("0 of 32 tracked national outlets covered it.", "1 of 32 tracked national outlets covered it (New York Post, Dec. 22).")
if "New York Post" not in cl["summary"]:
    cl["summary"] = cl["summary"].replace(
        "across all 32 tracked national outlets, Google News searches on Dec. 21, 2026 found zero stories.",
        "across all 32 tracked national outlets, Google News searches on Dec. 21, 2026 found zero stories; on Dec. 22, 2026 (2:38 p.m. ET), the New York Post published the first tracked national story found (1 of 32)."
    )
for f in cl["facts"]:
    if f["text"].startswith("Media record:") and "New York Post" not in f["text"]:
        f["text"] = f["text"].replace(
            "found zero stories. Why national outlets",
            "found zero stories; on Dec. 22, 2026 (2:38 p.m. ET, day 20), the New York Post published the first tracked national story found (1 of 32; 31 not found in web cross-checks). Why the other national outlets"
        )
cl["method"] = cl["method"].replace(" No Targets. Just Truth. Re-checked Dec. 22, 2026 via web search cross-checks: New York Post added (1/32).", " Re-checked Dec. 22, 2026 via web search cross-checks: New York Post added (1/32). No Targets. Just Truth.")
if "Dec. 22, 2026" not in cl["method"]:
    cl["method"] = cl["method"].replace("No Targets. Just Truth.", "Re-checked Dec. 22, 2026 via web search cross-checks: New York Post added (1/32). No Targets. Just Truth.")

# 2. Brittany Lane: People.com (Dec. 22, 4:41 p.m. EST, outside tracked 32)
bl = get_case("brittany-lane")
BL_PEOPLE = "https://people.com/mom-fatally-beaten-baseball-bat-by-man-just-released-jail-12407569"
add_dev(bl, {
    "date": "2026-12-22",
    "text": "REPORTED: People.com publishes a story on the case (Dec. 22, 4:41 p.m. EST), 24 days after the Nov. 28 attack. People.com is outside the 32 tracked national outlets; tracked national count remains 2 of 32 (Fox News and New York Post, Dec. 21). (People.com)",
    "url": BL_PEOPLE,
})
add_comm(bl, "People.com (Dec. 22, 2026): Mom, 37, beaten to death with baseball bat", BL_PEOPLE)

# 3. Eugene Wong & Sue Brown: SFPD Dec. 21 virtual town hall & bodycam video release
wb = get_case("wong-brown")
WB_CBS = "https://www.cbsnews.com/sanfrancisco/news/san-francisco-police-shooting-bible-study-hostage-arson-haight-ashbury/"
add_dev(wb, {
    "date": "2026-12-21",
    "text": "DOCUMENTED: During a virtual town hall meeting on Monday, Dec. 21, SFPD Capt. Thomas Harvey presents and the department releases officer body-camera video of the Dec. 11 Haight-Ashbury Bible study attack, hostage situation, arson, and officer-involved shooting of accused Ronald Joseph Lafaye, 64. (CBS San Francisco, updated Dec. 21, 7:35 p.m. PST; also reported by SF Chronicle, NBC Bay Area, ABC7 Bay Area)",
    "url": WB_CBS,
})
add_comm(wb, "CBS San Francisco (Dec. 21, 2026): SFPD releases bodycam video of officer shooting after Bible study rampage", WB_CBS)

# 4. Patricia Kleinke: WOWK 13 News Dec. 21 sheriff interview
pk = get_case("patricia-kleinke")
PK_WOWK = "https://www.wowktv.com/news/ohio/scioto-county-oh/scioto-county-sheriff-discusses-domestic-violence-following-apparent-murder-suicide/"
add_dev(pk, {
    "date": "2026-12-21",
    "text": "REPORTED: WOWK 13 News publishes an interview with Scioto County Sheriff David Thoroughman discussing domestic violence resources following the apparent murder-suicide and reviewing the Dec. 18 8:38 a.m. call from Kleinke's sister and the prior Oct. 22 fire and shots-fired incident. (WOWK 13 News, Dec. 21, 9:59 p.m. EST)",
    "url": PK_WOWK,
})
add_comm(pk, "WOWK 13 News (Dec. 21, 2026): Scioto County sheriff discusses domestic violence following apparent murder-suicide", PK_WOWK)

# 5. Jacky Liang: The Guardian Dec. 22 feature on night subway workers
jl = get_case("jacky-liang")
JL_GUARD = "https://www.theguardian.com/us-news/2026/dec/22/night-workers-subway-jacky-jie-cai-liang"
add_dev(jl, {
    "date": "2026-12-22",
    "text": "REPORTED: The Guardian publishes a follow-up interviewing overnight New York City workers about taking the subway after Liang's killing. No court ruling naming the 17-year-old or unsealing his booking photo was reported. (The Guardian)",
    "url": JL_GUARD,
})
add_comm(jl, "The Guardian (Dec. 22, 2026): Night workers on taking the subway after Jacky Jie Cai Liang killing", JL_GUARD)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("case_updates_20261222b ok; total cases:", len(cs["cases"]))
