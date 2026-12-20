"""Dec 20, 2026 morning sweep: dated updates to existing case files (idempotent)."""
import json, os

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

# Jacky Jie Cai Liang: school disciplinary records of the youngest defendant (minor: never named here)
NYP_DEC12 = "https://nypost.com/2026/12/12/us-news/nyc-teen-accused-in-jacky-liangs-murder-pointed-knife-at-girl-when-he-was-10-school-never-called-police/"
NYP_DEC19 = "https://nypost.com/2026/12/19/us-news/nyc-doe-knew-jacky-liangs-accused-killer-attacked-girl-with-knife-but-kept-it-secret-parents/"
LT_DEC16 = "https://www.latintimes.com/jacky-liang-suspect-school-records-suspensions-threats-602851"
add_dev("jacky-liang", {
    "date": "2026-12-12",
    "text": "REPORTED: the New York Post, citing NYC Department of Education records it reviewed, reports that the youngest boy charged (12 at the time of the attack; the Post says he is now 13) brought a 3-inch knife to his Brooklyn elementary school on Jan. 19, 2024, at age 10, pointed it at a female classmate and said he would use it; he was suspended 10 days, and NYPD sources told the Post the school never reported it to police. The Post also reports four suspensions in 2026. Latin Times (Dec. 16) reports the records show no sign ACS was alerted. The DOE records themselves are not public; this site does not name the minor. (New York Post; Latin Times)",
    "url": NYP_DEC12,
})
add_dev("jacky-liang", {
    "date": "2026-12-19",
    "text": "REPORTED: the parents of the girl in the 2024 knife incident tell the New York Post the Department of Education never informed them, and that they would have pressed charges had they known. The DOE's response, if any, is not stated in the article. (New York Post)",
    "url": NYP_DEC19,
})
add_comm("jacky-liang", {"label": "New York Post (Dec. 19, 2026): parents say NYC DOE never told them of 2024 knife threat by youngest accused", "url": NYP_DEC19})
add_comm("jacky-liang", {"label": "Latin Times (Dec. 16, 2026): Why the Jacky Liang case is raising questions about how NYC schools report violence", "url": LT_DEC16})

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("updates ok:", len(by["jacky-liang"]["developments"]), "liang devs")
