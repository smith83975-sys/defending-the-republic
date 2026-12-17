"""Dec 17, 2026 evening sweep: dated updates to existing case files (idempotent)."""
import json, os, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P)); by = {c["id"]: c for c in cs["cases"]}
def add_dev(cid, d):
    devs = by[cid]["developments"]
    if any(x.get("url") == d["url"] and x["date"] == d["date"] for x in devs): return
    devs.append(d); devs.sort(key=lambda x: x["date"])
def add_comm(cid, c):
    if not any(x["url"] == c["url"] for x in by[cid]["commentary"]): by[cid]["commentary"].append(c)
IND = "https://www.independent.co.uk/news/world/americas/crime/jacky-liang-suspect-released-subway-killing-nyc-b3104909.html"
NBCNY = "https://www.nbcnewyork.com/brooklyn/jacky-liang-case-update-girl-release-subway-beating-death/6585843/"
add_dev("jacky-liang", {"date": "2026-12-17", "text": "Brooklyn Family Court: Judge Raymi Ramseur-Usher ordered the 15-year-old girl released to her mother's custody pending trial, with home-schooling, regular check-ins, monitoring and no contact with Liang's family; city lawyers had argued for continued custody. She faces misdemeanor charges (attempted assault, menacing, riding without paying) and is not accused of taking part in the beating. She had been held since surrendering Dec. 2. Next court date: Jan. 11. (AP via The Independent; NBC New York)", "url": IND})
add_dev("jacky-liang", {"date": "2027-01-11", "text": "Scheduled: the 15-year-old girl's next Family Court date. (AP via The Independent)", "url": IND})
add_comm("jacky-liang", {"label": "NBC New York / AP (Dec. 17, 2026): 15-year-old girl tied to Jacky Liang subway death released to her mother's custody", "url": NBCNY})
FOX = "https://www.foxnews.com/us/prosecutors-say-5-teens-who-allegedly-beat-homeless-man-death-filmed-social-media-stunt"
b = by["peter-bennedum"]
add_dev("peter-bennedum", {"date": "2026-12-17", "text": "Fox News runs its first story we found on the case (4:51 p.m. EST), on the indictment, citing WBNG; it is six days after the DA's Dec. 11 announcement and 234 days after the Apr. 27 attack. (Fox News)", "url": FOX})
ny = next(t for t in b["timeline"] if t["outlet_id"] == "nypost")
day0 = datetime.date.fromisoformat(ny["first"][:10]) - datetime.timedelta(days=ny["days_after"])
for t in b["timeline"]:
    if t["outlet_id"] == "fox" and not t.get("first"):
        t.update(first="2026-12-17T16:51:00-05:00", title="Prosecutors say 5 teens who allegedly beat homeless man to death filmed it for social media stunt", url=FOX, days_after=(datetime.date(2026,12,17)-day0).days, how="article page (Dec. 17, 4:51 p.m. EST)")
        t.pop("note", None)
for f in b["facts"]:
    if f["text"].startswith("Media record:") and "Fox News ran" not in f["text"]:
        f["text"] = f["text"].replace("(six days after the DA's announcement).", "(six days after the DA's announcement), and Fox News ran its first story we found, also on the indictment (4:51 p.m. EST).")
b["summary"] = b["summary"].replace("we found one story (New York Post, May 1).", "we found one story (New York Post, May 1) until the Dec. 11 indictment news; the New York Post and Fox News ran indictment stories on Dec. 17.")
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ok")
