"""Morning sweep Dec. 28, 2026 updates to existing cases (idempotent):
1. ashley-travis: Fox News Video (Dec. 27, 2026, 10:33 p.m. ET; datePublished 2026-12-28T03:33:51Z) posted
   "Former Florida prosecutor questions plea deal that spared repeat offender prison before double murder",
   and Fox News published "Florida repeat offender spared prison time before allegedly murdering mother,
   10-year-old son" (Dec. 28, 2026, 6:00 a.m. ET; datePublished 2026-12-28T06:00:29-05:00).
   National count moves from 0/32 to 1/32 (Fox News), 18 days after the Dec. 9 shootings.
2. jacky-liang: family statement of Thursday, Dec. 24, 2026: setting up the We Are Jacky Foundation and
   retaining attorney Hugh H. Mo's firm to assess possible civil claims (HK01, Dec. 26; Bushwick Daily, Dec. 28,
   citing World Journal).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
changed = []

# ---------- ashley-travis ----------
tr = next(c for c in cs["cases"] if c["id"] == "ashley-travis")
FOXVID = "https://www.foxnews.com/video/6410107354112"
FOXART = "https://www.foxnews.com/us/florida-repeat-offender-spared-prison-time-before-allegedly-murdering-mother-10-year-old-son"
FOXVID_TITLE = "Former Florida prosecutor questions plea deal that spared repeat offender prison before double murder"
FOXART_TITLE = "Florida repeat offender spared prison time before allegedly murdering mother, 10-year-old son"

for t in tr["timeline"]:
    if t.get("outlet_id") == "fox" and not t.get("first"):
        t["first"] = "2026-12-27T22:33:51-05:00"
        t["title"] = FOXVID_TITLE + " (Fox News Video)"
        t["url"] = FOXVID
        t["days_after"] = 18
        t["how"] = ("Fox News Video page timestamp (datePublished 2026-12-28T03:33:51Z / Dec. 27, 10:33 p.m. ET); "
                    "Fox News article '" + FOXART_TITLE + "' followed Dec. 28, 2026, 6:00 a.m. ET (" + FOXART + "). "
                    "Found on Dec. 28, 2026 morning recheck.")
        t.pop("note", None)
        changed.append("travis:timeline_fox")

def rep(obj, field, old, new, tag):
    if old in obj[field]:
        obj[field] = obj[field].replace(old, new)
        changed.append(tag)

rep(tr, "share", "0 of 32 tracked national outlets covered it.",
    "Fox News became the first tracked national outlet to cover it (Fox News Video, Dec. 27, 10:33 p.m. ET, and a Fox News article, Dec. 28, 6:00 a.m. ET), 18 days after the shootings. Rechecked Dec. 28, 2026: 1 of 32 tracked national outlets found.",
    "travis:share")
rep(tr, "summary", "across all 32 tracked national outlets, Google News site: searches found zero stories.",
    "Google News site: searches through Dec. 19, 2026 found zero stories across all 32 tracked national outlets; on the Dec. 28, 2026 recheck, Fox News had covered the case (1 of 32), 18 days after the shootings.",
    "travis:summary")
if "Rechecked Dec. 28, 2026 via Google News RSS" not in tr["method"]:
    rep(tr, "method", "Day 0 = Dec. 9, 2026, the date of the shootings.",
        "Day 0 = Dec. 9, 2026, the date of the shootings. Rechecked Dec. 28, 2026 via Google News RSS site: searches (0 errors) -> 1/32 found (Fox News Video, Dec. 27, 10:33 p.m. ET; Fox News article, Dec. 28, 6:00 a.m. ET).",
        "travis:method")

for f in tr["facts"]:
    if f["text"].startswith("Media record:") and "Fox News" not in f["text"]:
        f["text"] = f["text"].replace(
            "Google News site: searches from Dec. 9 through Dec. 19, 2026 found zero stories (0 of 32).",
            "Google News site: searches from Dec. 9 through Dec. 19, 2026 found zero stories (0 of 32). Rechecked Dec. 28, 2026: Fox News became the first tracked national outlet to cover the case, with a Fox News Video segment posted Dec. 27, 2026 at 10:33 p.m. ET and an article published Dec. 28, 2026 at 6:00 a.m. ET, 18 days after the shootings (1 of 32). The Fox News article describes Edwards as having 12 prior felony convictions; local outlets WEAR TV and the Pensacola News Journal reported 13.")
        f["url"] = FOXART
        changed.append("travis:fact_media")

dev = {
    "date": "2026-12-27",
    "text": "REPORTED: Fox News Video posts 'Former Florida prosecutor questions plea deal that spared repeat offender prison before double murder' (10:33 p.m. ET), in which Pensacola defense attorney and former prosecutor Gregory Whibbs discusses the 2025 plea deal. Fox News publishes an article on the case Dec. 28 at 6:00 a.m. ET. First tracked national coverage found, 18 days after the shootings; national count moves from 0/32 to 1/32. (Fox News)",
    "url": FOXVID,
}
if not any(x.get("url") == FOXVID for x in tr["developments"]):
    tr["developments"].append(dev)
    tr["developments"].sort(key=lambda x: x["date"])
    changed.append("travis:dev_fox")

for label, url in [
    ("Fox News Video (Dec. 27, 2026): Former Florida prosecutor questions plea deal that spared repeat offender prison before double murder", FOXVID),
    ("Fox News (Dec. 28, 2026): Florida repeat offender spared prison time before allegedly murdering mother, 10-year-old son", FOXART),
]:
    if not any(x["url"] == url for x in tr["commentary"]):
        tr["commentary"].append({"label": label, "url": url})
        changed.append("travis:comm:" + label[:18])

# ---------- jacky-liang ----------
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
HK01 = "https://www.hk01.com/%E5%8D%B3%E6%99%82%E5%9C%8B%E9%9A%9B/60426067/%E6%A2%81%E5%82%91%E8%B2%A1%E6%A1%88-%E5%AE%B6%E5%B1%AC%E7%B1%8C%E8%A8%AD%E5%9F%BA%E9%87%91%E6%9C%83-%E5%A7%94%E8%A8%97%E5%BE%8B%E5%B8%AB%E8%A9%95%E4%BC%B0%E8%BF%BD%E7%A9%B6%E6%B0%91%E4%BA%8B%E8%B2%AC%E4%BB%BB"
BUSH = "https://bushwickdaily.com/news/slain-chef-jacky-liangs-family-hires-new-lawyers-to-weigh-civil-suit/"
dev2 = {
    "date": "2026-12-24",
    "text": "REPORTED: In a statement issued Thursday, Dec. 24, Liang's family said it is setting up a nonprofit foundation in his name, the We Are Jacky Foundation, and has retained attorney Hugh H. Mo and Elizabeth Mo to lead a new legal team that will assess possible civil liability and other legal options, including federal ones. Cousin Jiming 'Jimmy' Wu said two lawyers from Charles Russell Speechlys are assisting with the foundation, and that both firms are providing their services free of charge. The statement did not name any party the family might pursue. (HK01, Dec. 26; Bushwick Daily, Dec. 28, citing World Journal)",
    "url": HK01,
}
if not any(x.get("url") == HK01 for x in liang["developments"]):
    liang["developments"].append(dev2)
    liang["developments"].sort(key=lambda x: x["date"])
    changed.append("liang:dev_foundation")

for label, url in [
    ("HK01 (Dec. 26, 2026): Liang case: family preparing to set up foundation, retains lawyers to assess civil liability", HK01),
    ("Bushwick Daily (Dec. 28, 2026): Slain chef Jacky Liang's family hires new lawyers to weigh civil suit", BUSH),
]:
    if not any(x["url"] == url for x in liang["commentary"]):
        liang["commentary"].append({"label": label, "url": url})
        changed.append("liang:comm:" + label[:12])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", changed)
print("Total cases:", len(cs["cases"]))
