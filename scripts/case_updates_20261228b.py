"""Evening sweep Dec. 28, 2026 updates to existing cases (idempotent):
1. altamonte-mall-protection-order-stabbing: arrest report details (WFTV) and Dec. 28 first appearance;
   held without bond, next court date Feb. 2, 2027 (WKMG). National count remains 1/32.
2. ashley-travis: New York Post republishes the Fox News report Dec. 28, 2026, 8:41 a.m. ET. 1/32 -> 2/32.
3. elke-peralta: family fundraiser to return her remains to Nicaragua and seek custody of her infant son
   (News 12; People, Dec. 28).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
changed = []

def case(cid):
    return next(c for c in cs["cases"] if c["id"] == cid)

def add(lst, item, tag, key="text"):
    if not any(x.get(key) == item[key] for x in lst):
        lst.append(item)
        changed.append(tag)

def append(obj, field, text, tag):
    if text not in obj[field]:
        obj[field] = obj[field].rstrip() + " " + text
        changed.append(tag)

# ---------- Altamonte ----------
al = case("altamonte-mall-protection-order-stabbing")
WFTV2 = "https://www.wftv.com/news/local/altamonte-mall-victim-stabbed-17-times-bystanders-stopped-attack/5X3EEPUUE5EUZCREZZCNPNOIHI/"
WKMG2 = "https://www.clickorlando.com/news/local/2026/12/28/altamonte-mall-stabbing-suspect-held-without-bond-on-attempted-murder-charge/"

add(al["facts"], {"label": "REPORTED", "text": "Arrest report details (reported Dec. 28, 2026): A temporary protection order was issued Dec. 3 and extended Dec. 21 through March 1, 2027; it barred Nisbett-Ovesen from contacting his ex-girlfriend or coming within 500 feet of her workplace, the Mrs. Fields kiosk at Altamonte Mall. According to the arrest report obtained by WFTV, he told detectives he attended the Dec. 21 hearing and understood he could not contact her, and told them, 'I pulled out a knife and attacked her.' He said he had not gone there intending to see or attack her. WFTV reports the woman suffered 17 stab wounds; her injuries were initially considered life-threatening, and she was later stable and out of intensive care. Bystanders detained him before officers arrived. (WFTV, Dec. 28; WKMG, Dec. 28)", "url": WFTV2}, "altamonte:fact_report")
add(al["facts"], {"label": "REPORTED", "text": "First court appearance: On Dec. 28, 2026, Seminole County Judge James DeKleva found probable cause and said Nisbett-Ovesen is not eligible for bond on the charges he now faces. The public defender objected, arguing the case is not capital because there was no homicide. His next court date is Feb. 2, 2027. He is charged, not convicted, and is presumed innocent. (WKMG)", "url": WKMG2}, "altamonte:fact_court")
add(al["developments"], {"date": "2026-12-28", "text": "REPORTED: WFTV reports details from the arrest report: the protection order had been extended on Dec. 21, six days before the attack at the woman's workplace, and the woman suffered 17 stab wounds. (WFTV)", "url": WFTV2}, "altamonte:dev_report")
add(al["developments"], {"date": "2026-12-28", "text": "REPORTED: At his first court appearance, Judge James DeKleva finds probable cause; Nisbett-Ovesen is held without bond. The Altamonte Mall reopens at 11 a.m. (WKMG)", "url": WKMG2}, "altamonte:dev_court")
add(al["developments"], {"date": "2027-02-02", "text": "Scheduled: Nisbett-Ovesen's next court date. (WKMG)", "url": WKMG2}, "altamonte:dev_next")
add(al["commentary"], {"label": "WFTV (Dec. 28, 2026): Altamonte Mall victim stabbed 17 times, bystanders stopped attack", "url": WFTV2}, "altamonte:comm_wftv", key="url")
add(al["commentary"], {"label": "WKMG News 6 (Dec. 28, 2026): Altamonte Mall stabbing suspect held without bond on attempted murder charge", "url": WKMG2}, "altamonte:comm_wkmg", key="url")

media = next(f for f in al["facts"] if f["text"].startswith("Media malfeasance"))
addition = "Evening recheck Dec. 28, 2026 (34 domains, 0 errors after retrying MS NOW): still 1 of 32; USA Today remains the only tracked national outlet found. "
if addition not in media["text"]:
    media["text"] = media["text"].replace("Absence from Google News", addition + "Absence from Google News")
    changed.append("altamonte:media")
if "Evening recheck Dec. 28, 2026" not in al["method"]:
    al["method"] = al["method"].replace("Not found is a data point", "Evening recheck Dec. 28, 2026 via Google News RSS site: searches (0 errors after retrying MS NOW) -> 1/32 found (USA Today). Not found is a data point", 1)
    changed.append("altamonte:method")
al["developments"].sort(key=lambda x: x["date"])

# ---------- ashley-travis ----------
tr = case("ashley-travis")
NYP = "https://nypost.com/2026/12/28/us-news/florida-man-allegedly-murders-mom-son/"
NYP_T = "Florida repeat offender allegedly murdered mom, 10-year-old son after dodging prison time"
for t in tr["timeline"]:
    if t.get("outlet_id") == "nypost" and not t.get("first"):
        t["first"] = "2026-12-28T08:41:44-05:00"
        t["title"] = NYP_T
        t["url"] = NYP
        t["days_after"] = 19
        t["how"] = "article page byline (Published Dec. 28, 2026, 8:41 a.m. ET); byline credits Fox News. Found on Dec. 28, 2026 evening recheck."
        t.pop("note", None)
        changed.append("travis:timeline_nypost")

def rep(obj, field, old, new, tag):
    if old in obj[field] and new not in obj[field]:
        obj[field] = obj[field].replace(old, new)
        changed.append(tag)

rep(tr, "share", "Rechecked Dec. 28, 2026: 1 of 32 tracked national outlets found.",
    "New York Post published the Fox News report on Dec. 28 at 8:41 a.m. ET. Rechecked Dec. 28, 2026 evening: 2 of 32 tracked national outlets found.", "travis:share")
rep(tr, "summary", "on the Dec. 28, 2026 recheck, Fox News had covered the case (1 of 32), 18 days after the shootings.",
    "on the Dec. 28, 2026 recheck, Fox News had covered the case (1 of 32), 18 days after the shootings; by the evening recheck, New York Post had also published the Fox News report (2 of 32).", "travis:summary")
if "Evening recheck Dec. 28, 2026" not in tr["method"]:
    marker = "The accused is presumed innocent."
    tr["method"] = tr["method"].replace(marker, "Evening recheck Dec. 28, 2026 via Google News RSS site: searches (0 errors) -> 2/32 found (Fox News; New York Post, Dec. 28, 8:41 a.m. ET). " + marker, 1)
    changed.append("travis:method")

for f in tr["facts"]:
    if f["text"].startswith("Media record:"):
        rep(f, "text", "Why national outlets did not cover the case:",
            "On Dec. 28, 2026 at 8:41 a.m. ET, 19 days after the shootings, New York Post published '" + NYP_T + "', with a byline crediting Fox News; that article also describes Edwards as having 12 prior felony convictions (2 of 32). Why national outlets did not cover the case:",
            "travis:fact_media")

add(tr["developments"], {"date": "2026-12-28", "text": "REPORTED: New York Post (8:41 a.m. ET) publishes a report on the case with a byline crediting Fox News. National count moves from 1/32 to 2/32, 19 days after the shootings. (New York Post)", "url": NYP}, "travis:dev_nypost")
add(tr["commentary"], {"label": "New York Post (Dec. 28, 2026): " + NYP_T, "url": NYP}, "travis:comm_nypost", key="url")
tr["developments"].sort(key=lambda x: x["date"])

# ---------- elke-peralta ----------
pe = case("elke-peralta")
N12 = "https://newjersey.news12.com/2026/12/28/missing-new-jersey-mother-of-three-found-dead-in-woodbury-man-charged-with-murder/6zLqR1Eg3Rn5EvLjtCYmau"
PEOPLE = "https://people.com/new-jersey-mother-killed-by-father-of-her-infant-daughter-in-motel-police-12425073"
add(pe["facts"], {"label": "REPORTED", "text": "Family statement (Dec. 28, 2026): Peralta's relatives started a GoFundMe campaign to return her remains to Nicaragua and to cover legal expenses involving her infant son. News 12 reports the family is seeking custody of the infant; People describes the expenses as maintaining custody. The family wrote: 'This Christmas, we are not asking for gifts, only the chance to give Elke a dignified farewell and protect the children she loved so dearly.' News 12 reports that authorities had not publicly disclosed who currently has custody, a motive, or Peralta's cause of death. (News 12; People)", "url": N12}, "peralta:fact_family")
add(pe["developments"], {"date": "2026-12-28", "text": "REPORTED: Peralta's family says in a GoFundMe campaign that it is raising money to return her remains to Nicaragua and to cover legal expenses concerning her infant son. (News 12; People)", "url": N12}, "peralta:dev_family")
add(pe["commentary"], {"label": "News 12 (Dec. 28, 2026): Missing New Jersey mother of three found dead in Woodbury; man charged with murder", "url": N12}, "peralta:comm_n12", key="url")
add(pe["commentary"], {"label": "People (Dec. 28, 2026): Report on Elke Peralta's family's fundraiser to return her remains to Nicaragua", "url": PEOPLE}, "peralta:comm_people", key="url")
pe["developments"].sort(key=lambda x: x["date"])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", changed)
print("Total cases:", len(cs["cases"]))
