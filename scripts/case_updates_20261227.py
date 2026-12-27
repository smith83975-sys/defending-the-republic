"""Morning sweep Dec. 27, 2026 updates to existing cases (idempotent):
1. braeden-jacob: Breitbart News (Dec. 26, 2026, 11:05 a.m. ET; article:published_time 2026-12-26T16:05:19Z)
   published "VIDEO -- Texas Constable: Previously Deported Illegal Alien Wanted After Crash that Killed Dad of Four".
   The Dec. 26 evening sweep recorded Breitbart as not found; found on the Dec. 27 morning recheck.
   National count moves from 2/32 to 3/32 (Fox News, New York Post, Breitbart News).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

jacob = next(c for c in cs["cases"] if c["id"] == "braeden-jacob")
BB = "https://www.breitbart.com/crime/2026/12/26/video-texas-constable-previously-deported-illegal-alien-wanted-after-crash-that-killed-dad-of-four/"
BB_TITLE = "VIDEO \u2014 Texas Constable: Previously Deported Illegal Alien Wanted After Crash that Killed Dad of Four"

changed = []

for t in jacob["timeline"]:
    if t.get("outlet_id") == "breitbart" and not t.get("first"):
        t["first"] = "2026-12-26T11:05:19-05:00"
        t["title"] = BB_TITLE
        t["url"] = BB
        t["days_after"] = 19
        t["how"] = "article page publish timestamp (article:published_time 2026-12-26T16:05:19Z / 11:05 a.m. ET); found on Dec. 27, 2026 morning recheck (missed by Dec. 26 evening sweep)"
        t.pop("note", None)
        changed.append("jacob:timeline_breitbart")

def rep(field, old, new):
    if old in jacob[field]:
        jacob[field] = jacob[field].replace(old, new)
        changed.append(f"jacob:{field}")

rep("share", "On Dec. 26 (day 19), Fox News and New York Post became the first 2 of 32 tracked national outlets to cover the case.",
    "On Dec. 26 (day 19), Fox News and New York Post became the first tracked national outlets to cover the case; Breitbart News followed the same day (11:05 a.m. ET). Rechecked Dec. 27, 2026: 3 of 32 tracked national outlets found.")
rep("hero", "Rechecked Dec. 26, 2026 (day 19): 2 of 32 tracked national outlets found \u2014 Fox News (2:30 a.m. ET) and New York Post (6:54 a.m. ET) both broke national stories, citing authorities that Solis was previously deported in 2018.",
    "Rechecked Dec. 27, 2026 (day 20): 3 of 32 tracked national outlets found \u2014 Fox News (Dec. 26, 2:30 a.m. ET), New York Post (Dec. 26, 6:54 a.m. ET) and Breitbart News (Dec. 26, 11:05 a.m. ET), all citing reports that Solis was previously deported in 2018.")
rep("summary", "Rechecked Dec. 26, 2026 (day 19): 2 of 32 tracked national outlets found (Fox News and New York Post; first national coverage 19 days after the crash).",
    "Rechecked Dec. 27, 2026 (day 20): 3 of 32 tracked national outlets found (Fox News, New York Post and Breitbart News, all Dec. 26; first national coverage 19 days after the crash).")
rep("method", "rechecked Dec. 26, 2026 (day 19) via Google News RSS (0 errors) -> 2/32 found (Fox News at 2:30 a.m. ET and New York Post at 6:54 a.m. ET).",
    "rechecked Dec. 26, 2026 (day 19) via Google News RSS (0 errors) -> 2/32 found (Fox News at 2:30 a.m. ET and New York Post at 6:54 a.m. ET); rechecked Dec. 27, 2026 (day 20) -> 3/32 found (Breitbart News, Dec. 26, 11:05 a.m. ET, found on this recheck).")

for f in jacob["facts"]:
    if f["text"].startswith("DOCUMENTED National coverage check") or "National coverage check" in f["text"][:40]:
        old = "Fox News also reports Solis was deported from the U.S. in 2018 and refers to Josephine Popoca as his daughter (earlier local reports wrote stepdaughter)."
        new = old + " Rechecked Dec. 27, 2026 (day 20): 3 of 32 tracked national outlets found \u2014 Breitbart News published a video story on Dec. 26, 2026 (11:05 a.m. ET) recounting the constable's statements and citing Fox News and Click2Houston; it was recorded as not found in the Dec. 26 evening sweep."
        if "Breitbart News published a video story" not in f["text"] and old in f["text"]:
            f["text"] = f["text"].replace(old, new)
            changed.append("jacob:fact_national")

dev = {
    "date": "2026-12-26",
    "text": "REPORTED: Breitbart News (11:05 a.m. ET) publishes a video story, 'Texas Constable: Previously Deported Illegal Alien Wanted After Crash that Killed Dad of Four,' recounting Constable Mark Herman's statements, the Dec. 23 tampering arrests and the felony warrant for David Vazquez Solis, citing Fox News and Click2Houston. Found on the Dec. 27 morning recheck. National count moves from 2/32 to 3/32. (Breitbart News)",
    "url": BB,
}
if not any(x.get("url") == BB for x in jacob["developments"]):
    jacob["developments"].append(dev)
    jacob["developments"].sort(key=lambda x: x["date"])
    changed.append("jacob:dev_breitbart")

if not any(x["url"] == BB for x in jacob["commentary"]):
    jacob["commentary"].append({"label": "Breitbart News (Dec. 26, 2026): Video \u2014 Texas Constable: Previously deported illegal alien wanted after crash that killed dad of four", "url": BB})
    changed.append("jacob:comm_breitbart")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", changed)
print("Total cases:", len(cs["cases"]))
