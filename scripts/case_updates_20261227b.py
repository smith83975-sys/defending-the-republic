"""Evening sweep Dec. 27, 2026 update to existing case (idempotent):
jacky-liang: relatives including cousin Jiming 'Jimmy' Wu landed at Guangzhou Baiyun airport about 3:50 a.m. Sunday Dec. 27
(China time) and went to Shengtang town, Enping. Southern+ (southcn.com, Dec. 27, 2026, 21:19 China time) reports a village
cadre said Liang's mother has learned of her son's death; The Standard (HK) reports a village official confirmed the mother
had been informed that morning, and villagers told Red Star News the relatives arrived around 9:30 a.m.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")

SOUTH = "https://news.southcn.com/node_08203b6b14/a27246e08e.shtml"
STD = "https://www.thestandard.com.hk/world/article/352423/Family-of-slain-NYC-chef-Jacky-Liang-returns-to-Guangdong-to-tell-elderly-mother"
changed = []

dev = {
    "date": "2026-12-27",
    "text": "REPORTED: Seven relatives, including cousin Jiming 'Jimmy' Wu, landed at Guangzhou Baiyun International Airport at about 3:50 a.m. Sunday, Dec. 27 (China time) and traveled to Shengtang town in Enping, Guangdong. Southern+ reports a village cadre said Liang's 75-year-old mother has now learned of her son's death and that the family is in deep grief; The Standard (HK) reports a village official confirmed the mother had been informed that morning. Villagers told reporters the relatives arrived at the home around 9:30 a.m. and the mother was later taken away by relatives. (Southern+; The Standard HK, citing Xinmin Weekly and Red Star News)",
    "url": SOUTH,
}
if not any(x.get("url") == SOUTH for x in liang["developments"]):
    liang["developments"].append(dev)
    liang["developments"].sort(key=lambda x: x["date"])
    changed.append("liang:dev_mother_informed")

for label, url in [
    ("Southern+ (Dec. 27, 2026): Liang's mother has learned of her son's death, village cadre says", SOUTH),
    ("The Standard HK (Dec. 27, 2026): Family of slain NYC chef Jacky Liang returns to Guangdong to tell elderly mother", STD),
]:
    if not any(x["url"] == url for x in liang["commentary"]):
        liang["commentary"].append({"label": label, "url": url})
        changed.append("liang:comm:" + label[:20])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", changed)
print("Total cases:", len(cs["cases"]))
