"""Dec 21, 2026 evening sweep: dated update to the Brittany Lane case file (idempotent).
The New York Post published the Fox News story on the case on Dec. 21, 2026 (10:23 a.m. ET), bylined "Fox News".
National outlets re-checked Dec. 21, 2026 (evening) with Google News site: searches ("Brittany Lane"; "Dayjuan"; Tacoma bat Jenkins):
Fox News and the New York Post were the only tracked national outlets with a hit."""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
b = next(c for c in cs["cases"] if c["id"] == "brittany-lane")

NYP = "https://nypost.com/2026/12/21/us-news/repeat-offender-fatally-beats-woman-with-bat-during-brutal-rampage/"

def add_dev(d):
    if any(x.get("url") == d["url"] and x["date"] == d["date"] for x in b["developments"]):
        return
    b["developments"].append(d)
    b["developments"].sort(key=lambda x: x["date"])

add_dev({
    "date": "2026-12-21",
    "text": "REPORTED: The New York Post publishes a story on the case (Dec. 21, 10:23 a.m. ET), 23 days after the Nov. 28 attack and 11 days after Lane died. The story is bylined \"Fox News\" and carries the same account as the Fox News story published that morning (6:00 a.m. ET), including Pierce County Prosecuting Attorney Mary Robnett's statement that prosecutors are weighing aggravated murder charges. It is the second tracked national outlet we found with a story on the case. Google News site: searches of the 32 tracked national outlets on the evening of Dec. 21 found the Fox News story and this New York Post story, and no story from the other 30. Outside the tracked list, the Western Journal, BizPac Review and Law Officer also carried versions of the Fox News story on Dec. 21. (New York Post)",
    "url": NYP,
})
if not any(x["url"] == NYP for x in b["commentary"]):
    b["commentary"].append({"label": "New York Post (Dec. 21, 2026; bylined Fox News): Repeat offender fatally beats woman with bat during brutal rampage — just 16 days after release", "url": NYP})

np_ = next(t for t in b["timeline"] if t["outlet_id"] == "nypost")
if not np_.get("first"):
    np_.update(first="2026-12-21T10:23:00-05:00",
               title="Repeat offender fatally beats woman with bat during brutal rampage — just 16 days after release",
               url=NYP, days_after=(datetime.date(2026, 12, 21) - datetime.date(2026, 11, 28)).days,
               how="article page (Dec. 21, 10:23 a.m. ET; bylined Fox News); Google News site: search")
    np_.pop("note", None)

for f in b["facts"]:
    if f["text"].startswith("Media record:") and "New York Post" not in f["text"]:
        f["text"] = f["text"].replace(
            "re-checking all 32 tracked national outlets with Google News site: searches that morning found the Fox News story and no story from the other 31.",
            "re-checking all 32 tracked national outlets with Google News site: searches that morning found the Fox News story and no story from the other 31. Later on Dec. 21, the New York Post published the Fox News story (10:23 a.m. ET, bylined Fox News); re-checking all 32 tracked national outlets that evening found the Fox News and New York Post stories and no story from the other 30.")

if "New York Post" not in b["summary"]:
    b["summary"] = b["summary"].replace(
        "and the other 31 had no story found when re-checked that morning.",
        "and the other 31 had no story found when re-checked that morning; the New York Post published the Fox News story later that day (10:23 a.m. ET, bylined Fox News), and the other 30 had no story found when re-checked that evening.")

if "evening" not in b["method"]:
    b["method"] += " Re-checked again Dec. 21, 2026 (evening) with Google News site: searches (\"Brittany Lane\"; \"Dayjuan\"; Tacoma bat Jenkins)."

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
nat = [t for t in b["timeline"] if t["scope"] == "national"]
print("brittany-lane ok; national found:", sum(1 for t in nat if t.get("first")), "of", len(nat), "; devs:", len(b["developments"]))
