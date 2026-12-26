"""Evening sweep Dec. 26, 2026 updates to existing cases (idempotent):
1. jacky-liang: Adds 4 verified Fox News / New York Post developments (Dec. 24–26, 2026):
   - Fox News (Dec. 24, 9:36 a.m. ET): Democratic lawmakers split on hate-crime question.
   - NY Post (Dec. 26, 7:58 a.m. ET): Queens Councilman Phil Wong demands DOE discipline overhaul (minors NOT named).
   - NY Post (Dec. 26, updated 8:44 a.m. ET): DNI Jay Clayton warns feds will 'step in' if NYC can't keep subways safe.
   - Fox News (Dec. 26, 10:02 a.m. ET): Cousin Jiming 'Jimmy' Wu says family will travel to China to tell Liang's 75-year-old mother; attorney Hugh H. Mo calls for juvenile-justice law changes.
"""
import json, os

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

changed = []
jl = get_case("jacky-liang")

FOX_HATE = "https://www.foxnews.com/politics/fatal-subway-beating-jacky-liang-hate-crime-dems-weigh"
NYP_DOE = "https://nypost.com/2026/12/26/us-news/nyc-councilman-demands-doe-discipline-overhaul-after-jacky-liang-subway-stomping-murder/"
NYP_DNI = "https://nypost.com/2026/12/26/us-news/trumps-intelligence-chief-jay-clayton-warns-feds-will-step-in-if-nyc-cant-keep-subways-safe/"
FOX_MOM = "https://www.foxnews.com/us/jacky-liangs-family-travel-china-tell-his-mother-his-death-cousin"

items = [
    ("2026-12-24", "REPORTED: Fox News (9:36 a.m. ET) reports Democratic lawmakers are split on whether the fatal beating of Jacky Liang should be treated as a hate crime and whether more federal assistance is needed. (Fox News)", FOX_HATE, "Fox News (Dec. 24, 2026): Was the fatal subway beating of Jacky Liang a hate crime? Dems weigh in"),
    ("2026-12-26", "REPORTED: Queens City Councilman Phil Wong (D-Queens) sends a letter to NYC Schools Chancellor Kamar Samuels demanding an investigation and overhaul of Department of Education discipline policies after reports on the school histories of two teens accused in the subway killing (minors not named here). (New York Post, 7:58 a.m. ET)", NYP_DOE, "New York Post (Dec. 26, 2026): NYC councilman demands DOE discipline overhaul after Jacky Liang killing"),
    ("2026-12-26", "REPORTED: Director of National Intelligence Jay Clayton says on 77 WABC Radio (Dec. 25) that federal officials 'will step in' if NYC leaders cannot 'deliver safety' on the subway, the same day President Trump addressed NYC subway crime on Truth Social. (New York Post, updated 8:44 a.m. ET)", NYP_DNI, "New York Post (Dec. 26, 2026): DNI Jay Clayton warns feds will 'step in' if NYC can't keep subways safe"),
    ("2026-12-26", "REPORTED: Cousin Jiming 'Jimmy' Wu tells Fox News (10:02 a.m. ET) the family will soon travel to China to inform Liang's 75-year-old mother in Guangdong (previously withheld due to her heart condition). Family attorney Hugh H. Mo calls for changes to juvenile-violence laws. (Fox News)", FOX_MOM, "Fox News (Dec. 26, 2026): Jacky Liang's family to travel to China to tell his mother of his death"),
]

for dt, txt, url, clabel in items:
    if add_dev(jl, {"date": dt, "text": txt, "url": url}):
        changed.append(f"liang:dev:{url.split('/')[-2] or url.split('/')[-1]}")
    if add_comm(jl, clabel, url):
        changed.append(f"liang:comm:{url.split('/')[-2] or url.split('/')[-1]}")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", changed)
