"""Dec 20, 2026 evening sweep: dated updates to existing case files (idempotent)."""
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

# Hong Min: LAPD 100-minute response to Nov. 28 disturbance call (priority 0)
DM_HONG = "https://www.dailymail.com/news/article-16380253/Outrage-police-took-100-minutes-respond-Asian-man-brutally-beaten-Koreatown-hate-crime.html"
add_dev("hong-min", {
    "date": "2026-12-18",
    "text": "REPORTED: The Korea Daily, as reported in English by the Daily Mail (Dec. 18, 10:04 p.m. EST), reports that LAPD spokesperson Jay Chavez confirmed police received Hong Min's Nov. 28 disturbance call at approximately 3:02 p.m. and officers did not arrive until 4:42 p.m. — a 100-minute wait — after LAPD spokesperson Tony Lim said the call was classified as priority 0, the lowest level on the department's 0-to-3 dispatch scale. By the time officers arrived, the man causing the disturbance was gone; police say the suspect later returned and fatally attacked Min around 6:55 p.m. (Daily Mail, citing The Korea Daily)",
    "url": DM_HONG,
})
add_comm("hong-min", {"label": "Daily Mail (Dec. 18, 2026, citing The Korea Daily): LAPD took 100 minutes to respond to Hong Min's 3:02 p.m. call (classified priority 0)", "url": DM_HONG})

# Jacky Jie Cai Liang: Dec. 20 Brooklyn DA interview on ABC7 NY Up Close
ABC7_DA = "https://abc7ny.com/post/close-liz-cho-brooklyn-da-eric-gonzalez-jacky-liang-case/20182304/"
add_dev("jacky-liang", {
    "date": "2026-12-20",
    "text": "REPORTED: Brooklyn District Attorney Eric Gonzalez discusses the prosecution on ABC7 New York's Up Close; the station reports that subway surveillance video played in court the previous week helped convince the judge to keep the 17-year-old defendant in adult court on a murder charge. (ABC7 New York)",
    "url": ABC7_DA,
})
add_comm("jacky-liang", {"label": "ABC7 New York (Dec. 20, 2026): Up Close with Liz Cho — Brooklyn DA Eric Gonzalez on Jacky Liang case", "url": ABC7_DA})

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("updates ok:", len(by["hong-min"]["developments"]), "hong-min devs;", len(by["jacky-liang"]["developments"]), "liang devs")
