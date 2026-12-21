"""Dec 21, 2026 morning sweep: dated update to the Brittany Lane case file (idempotent).
Fox News ran its first story we found on the case on Dec. 21, 2026 (6:00 a.m. EST).
National outlets re-checked Dec. 21, 2026 with Google News site: searches ("Brittany Lane"; Tacoma bat Jenkins;
"Dayjuan Anthony Jenkins") for Nov. 27 onward: Fox News was the only tracked national outlet with a hit."""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
by = {c["id"]: c for c in cs["cases"]}

def add_dev(cid, d):
    devs = by[cid]["developments"]
    if any(x.get("url") == d["url"] and x["date"] == d["date"] for x in devs):
        return
    devs.append(d)
    devs.sort(key=lambda x: x["date"])

def add_comm(cid, c):
    if not any(x["url"] == c["url"] for x in by[cid]["commentary"]):
        by[cid]["commentary"].append(c)

FOX = "https://www.foxnews.com/us/repeat-offender-18-convictions-freed-without-bail-blue-state-16-days-before-alleged-fatal-rampage"
b = by["brittany-lane"]

add_dev("brittany-lane", {
    "date": "2026-12-21",
    "text": "REPORTED: Fox News runs its first story we found on the case (Dec. 21, 6:00 a.m. EST), 23 days after the Nov. 28 attack and 11 days after Lane died. It quotes Pierce County Prosecuting Attorney Mary Robnett, who told Fox News Digital that prosecutors are weighing aggravated murder charges and that Jenkins is expected to be re-arraigned on upgraded murder charges in the coming days; Robnett said the strong presumption in Washington is that people are released without bail and that prosecutors had asked for $25,000 bail at the Nov. 12 hearing. Fox News reports Jenkins had five felony convictions and 13 misdemeanor convictions, and names Pierce County Superior Court Judge Andre M. Penalver as the judge who released him without bail on Nov. 12. Fox News says it reached out to the judge, the Pierce County Department of Assigned Counsel, the Washington Department of Corrections and Tacoma police for comment. Fox News also states Jenkins is held on $600,000 bail, while The News Tribune reported on Dec. 11 that bail was raised to $1.5 million after first-degree murder was added; the current bail amount is not resolved here. Google News site: searches of the 32 tracked national outlets on Dec. 21 found this Fox News story and no story from the other 31. (Fox News)",
    "url": FOX,
})
add_comm("brittany-lane", {"label": "Fox News (Dec. 21, 2026): Repeat offender with 18 convictions freed without bail in blue state 16 days before alleged fatal rampage", "url": FOX})

fox = next(t for t in b["timeline"] if t["outlet_id"] == "fox")
if not fox.get("first"):
    fox.update(first="2026-12-21T06:00:00-05:00",
               title="Repeat offender with 18 convictions freed without bail in blue state 16 days before alleged fatal rampage",
               url=FOX, days_after=(datetime.date(2026, 12, 21) - datetime.date(2026, 11, 28)).days,
               how="article page (Dec. 21, 6:00 a.m. EST); Google News site: search")
    fox.pop("note", None)

for f in b["facts"]:
    if f["text"].startswith("Media record:") and "Fox News" not in f["text"]:
        f["text"] = f["text"].replace(
            "Of the 32 tracked national outlets, no story turned up in our searches through Dec. 16.",
            "Of the 32 tracked national outlets, no story turned up in our searches through Dec. 16. On Dec. 21, 2026, Fox News ran its first story we found on the case (6:00 a.m. EST); re-checking all 32 tracked national outlets with Google News site: searches that morning found the Fox News story and no story from the other 31.")

if "Fox News" not in b["summary"]:
    b["summary"] = b["summary"].replace(
        "of the 32 tracked national outlets, we found no story through Dec. 16.",
        "of the 32 tracked national outlets, we found no story through Dec. 16; Fox News ran its first story we found on Dec. 21, 2026, and the other 31 had no story found when re-checked that morning.")

if "Dec. 21" not in b["method"]:
    b["method"] = b["method"].replace(
        "and with general Google News searches on the case on Dec. 16, 2026.",
        "and with general Google News searches on the case on Dec. 16, 2026; re-checked Dec. 21, 2026 with Google News site: searches (\"Brittany Lane\"; Tacoma bat Jenkins; \"Dayjuan Anthony Jenkins\").")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
nat = [t for t in b["timeline"] if t["scope"] == "national"]
print("brittany-lane ok; national found:", sum(1 for t in nat if t.get("first")), "of", len(nat), "; devs:", len(b["developments"]))
