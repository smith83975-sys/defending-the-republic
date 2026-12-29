"""Evening sweep Dec. 29, 2026 updates to existing cases (idempotent)."""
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

def rep(obj, field, old, new, tag):
    if old in obj[field] and new not in obj[field]:
        obj[field] = obj[field].replace(old, new)
        changed.append(tag)
    elif new not in obj[field]:
        raise AssertionError((tag, field, old))

def cover(c, oid, first, title, url, days, how):
    t = next(t for t in c["timeline"] if t.get("outlet_id") == oid)
    if not t.get("first"):
        t.update({"first": first, "title": title, "url": url, "days_after": days, "how": how})
        t.pop("note", None)
        changed.append(c["id"] + ":timeline_" + oid)

def media(c, prefix, text):
    f = next(f for f in c["facts"] if f["text"].startswith(prefix))
    if text not in f["text"]:
        inserted = False
        for marker in ["Absence from Google News", "Not found is a data point"]:
            if marker in f["text"]:
                f["text"] = f["text"].replace(marker, text + " " + marker, 1)
                inserted = True
                break
        if not inserted:
            f["text"] = f["text"].rstrip() + " " + text
        changed.append(c["id"] + ":media")

def fact(c, label, text, url):
    add(c["facts"], {"label": label, "text": text, "url": url}, c["id"] + ":fact")

def dev(c, date, text, url):
    add(c["developments"], {"date": date, "text": text, "url": url}, c["id"] + ":dev")

def comm(c, label, url):
    add(c["commentary"], {"label": label, "url": url}, c["id"] + ":comm", key="url")

touched = []

# Altamonte
c = case("altamonte-mall-protection-order-stabbing"); touched.append(c)
WESH = "https://www.wesh.com/article/altamonte-mall-stabbing-suspect-traffic-control-operator-us-army/74812441"
WFTV = "https://www.wftv.com/news/local/army-confirms-altamonte-mall-stabbing-suspect-is-soldier-assigned-fort-riley/WHLGTEHO35GBBLY2GHWZR5BMA4/"
fact(c, "REPORTED", "U.S. Army service: Fort Riley officials confirmed on Dec. 29, 2026 that Zion Malik Nisbett-Ovesen, 19, is a soldier assigned to Fort Riley, Kansas. WFTV reports officials identified him as a private. He has served as an air traffic control operator since February 2026 and arrived at Fort Riley on Dec. 4, 2026. Officials told WFTV the base is cooperating with law enforcement and referred further questions to Altamonte Springs police. (WESH; WFTV)", WFTV)
dev(c, "2026-12-29", "REPORTED: Fort Riley confirms Nisbett-Ovesen is an Army air traffic control operator assigned to the base since Dec. 4. (WESH; WFTV)", WESH)
comm(c, "WESH (Dec. 29, 2026): Altamonte Mall stabbing suspect was US Army soldier", WESH)
comm(c, "WFTV (Dec. 29, 2026): Army soldier charged with attempted murder at Altamonte Mall", WFTV)

# Cheryl Wilson
c = case("cheryl-wilson-georgetown-ky"); touched.append(c)
K1 = "https://www.wkyt.com/2026/12/29/georgetown-murder-suspect-arraigned-bond-set-5-million/"
K2 = "https://www.wkyt.com/2026/12/29/wkyt-investigatesgeorgetown-man-posted-reduced-bond-days-before-murder-charge/"
fact(c, "REPORTED", "Arraignment: Thomas Williams was arraigned Tuesday, Dec. 29, 2026, in Scott County court, where a judge set his bond at $5 million. He will be appointed a public defender. His preliminary hearing in the murder case is scheduled for Jan. 5, 2027. (WKYT)", K1)
fact(c, "REPORTED", "Earlier bond hearing video: WKYT Investigates obtained video of the Dec. 22 hearing, which lasted three minutes and 19 seconds. The prosecutor told the judge the Commonwealth did not agree with a $250 bond and said Williams was on felony probation out of Jessamine County. Williams denied the assault allegations. Judge Sarah Hays Spedding reduced his bond to $1,000 cash and ordered no contact with the victim. (WKYT)", K2)
fact(c, "REPORTED", "Probation report: A probation violation report signed Dec. 18, four days before the bond hearing, shows a Jessamine County probation officer recommended revoking Williams's probation. The report was entered in Jessamine Circuit Court records on Dec. 29. WKYT reports that the report does not establish whether the judge at the Dec. 22 hearing had seen the recommendation. (WKYT)", K2)
dev(c, "2026-12-29", "REPORTED: Williams is arraigned; bond is set at $5 million. WKYT publishes details from video of the Dec. 22 bond hearing and a Dec. 18 probation report recommending revocation. (WKYT)", K1)
dev(c, "2027-01-05", "Scheduled: Williams's preliminary hearing in the murder case. (WKYT)", K1)
comm(c, "WKYT (Dec. 29, 2026): Georgetown murder suspect arraigned, bond set at $5 million", K1)
comm(c, "WKYT (Dec. 29, 2026): WKYT Investigates | Georgetown man posted reduced bond days before murder charge", K2)

# Hawn / Tyndall
c = case("ozzy-tyndall-wilson"); touched.append(c)
WT = "https://www.wilsontimes.com/news/hawn-given-no-bond-in-murder-charge-4c06ac8c"
fact(c, "REPORTED", "First court appearance: At Aaron Brock Hawn's first appearance on Tuesday, Dec. 29, 2026, District Court Judge Ed Brown denied him bond on the felony murder charge. Hawn requested a court-appointed lawyer. (The Wilson Times)", WT)
dev(c, "2026-12-29", "REPORTED: At his first appearance, Hawn is denied bond by District Court Judge Ed Brown and requests a court-appointed lawyer. (The Wilson Times)", WT)
comm(c, "The Wilson Times (Dec. 29, 2026): Hawn receives no bond in murder charge", WT)

# Mance
c = case("corletra-mance"); touched.append(c)
NP = "https://nypost.com/2026/12/29/us-news/nashville-family-court-judge-charged-with-domestic-assault-for-allegedly-attacking-boyfriend/"
NPT = "Nashville family court judge charged with domestic assault for allegedly attacking boyfriend"
cover(c, "nypost", "2026-12-29T17:50:06-05:00", NPT, NP, 9,
      "article page publish timestamp (datePublished 2026-12-29T22:50:06Z / 5:50 p.m. ET). Found on Dec. 29, 2026 evening recheck.")
fact(c, "REPORTED", "Next court date: The New York Post reported Dec. 29, 2026 that Mance's next court appearance is scheduled for Jan. 25, 2027. The Post said details from a Tuesday court hearing and Mance's employment status were not immediately clear. The article first referred to her as 'Judge Coletra Mance'; other cited sources spell her first name Corletra. (New York Post)", NP)
dev(c, "2026-12-29", "REPORTED: New York Post (5:50 p.m. ET) publishes a report on the domestic assault charge against Mance, citing the police affidavit. National count moves from 1/32 to 2/32. (New York Post)", NP)
dev(c, "2027-01-25", "Scheduled: Mance's next court appearance. (New York Post)", NP)
comm(c, "New York Post (Dec. 29, 2026): " + NPT, NP)
media(c, "National coverage check", "Evening recheck Dec. 29, 2026: New York Post published a report on Dec. 29, 2026 at 5:50 p.m. ET, 9 days after the arrest. 2 of 32 tracked national outlets now found (USA Today and New York Post).")
rep(c, "share", "1 of 32 tracked national outlets covered it (USA Today, Dec. 21, via its Tennessean sister paper).",
    "2 of 32 tracked national outlets covered it (USA Today, Dec. 21, via its Tennessean sister paper; New York Post, Dec. 29).", "mance")
rep(c, "summary", "1 of 32 tracked national outlets found (USA Today, Dec. 21, via USA TODAY Network).",
    "2 of 32 tracked national outlets found (USA Today, Dec. 21, via USA TODAY Network; New York Post, Dec. 29).", "mance")
rep(c, "hero", "Checked Dec. 23, 2026: 1 of 32 tracked national outlets (USA Today, Dec. 21 — part of the same Gannett/USA TODAY Network as The Tennessean).",
    "Rechecked Dec. 29, 2026: 2 of 32 tracked national outlets (USA Today, Dec. 21 — part of the same Gannett/USA TODAY Network as The Tennessean; New York Post, Dec. 29).", "mance")
rep(c, "method", "Not found is a data point",
    "Evening recheck Dec. 29, 2026 found New York Post coverage from Dec. 29, 2026 -> 2/32 found (USA Today; New York Post). Not found is a data point", "mance")

# Inda Karlsen
c = case("jacqueline-inda-karlsen"); touched.append(c)
WTS = "https://www.washingtontimes.com/news/2026/dec/29/anti-ice-california-school-board-member-resigns-32-felony-charges/"
WTST = "Anti-ICE California school board member resigns after 32 felony charges"
cover(c, "washtimes", "2026-12-29T09:53:00-05:00", WTST, WTS, 12,
      "Google News RSS timestamp (Dec. 29, 2026, 14:53 GMT / 9:53 a.m. ET); the article page could not be opened directly, and a search excerpt confirmed the story concerns Inda Karlsen's resignation. Found on Dec. 29, 2026 evening recheck.")
dev(c, "2026-12-29", "REPORTED: The Washington Times publishes a report on Inda Karlsen's resignation amid 32 felony charges, 12 days after her arrest. National count moves from 2/32 to 3/32. (The Washington Times)", WTS)
comm(c, "The Washington Times (Dec. 29, 2026): " + WTST, WTS)
media(c, "National coverage check", "Evening recheck Dec. 29, 2026: The Washington Times published a report on Dec. 29, 2026 (Google News timestamp 9:53 a.m. ET). 3 of 32 tracked national outlets now found (New York Post, Fox News and The Washington Times).")
for fld in ["share", "summary", "hero"]:
    rep(c, fld, "2 of 32 tracked national outlets", "3 of 32 tracked national outlets", "inda")
    rep(c, fld, "(New York Post, Dec. 21; Fox News, Dec. 28)", "(New York Post, Dec. 21; Fox News, Dec. 28; The Washington Times, Dec. 29)", "inda")
rep(c, "method", "Not found is a data point",
    "Evening recheck Dec. 29, 2026 found The Washington Times coverage from Dec. 29, 2026 -> 3/32 found (New York Post; Fox News; The Washington Times). Not found is a data point", "inda")

# Lavana Sanz
c = case("yeiber-lavana-sanz-chicago"); touched.append(c)
BR = "https://www.breitbart.com/pre-viral/2026/12/29/illegal-alien-accused-of-kidnapping-texas-man-and-demanding-ransom-from-victims-wife/"
BRT = "Illegal Alien Accused of Kidnapping Texas Man and Demanding Ransom from Victim's Wife"
cover(c, "breitbart", "2026-12-29T14:07:14-05:00", BRT, BR, 2,
      "article page publish timestamp (datePublished 2026-12-29T19:07:14Z / 2:07 p.m. ET). Cites CWB Chicago. Found on Dec. 29, 2026 evening recheck.")
dev(c, "2026-12-29", "REPORTED: Breitbart News (2:07 p.m. ET) publishes a report on the kidnapping charges against Lavana Sanz, citing CWB Chicago. National count moves from 0/32 to 1/32. (Breitbart News)", BR)
comm(c, "Breitbart News (Dec. 29, 2026): " + BRT, BR)
media(c, "Media malfeasance", "Evening recheck Dec. 29, 2026: Breitbart News published a report on Dec. 29, 2026 at 2:07 p.m. ET, citing CWB Chicago. 1 of 32 tracked national outlets now found.")
for fld in ["share", "summary"]:
    rep(c, fld, "0 of 32 tracked national outlets found.", "1 of 32 tracked national outlets found (Breitbart News).", "lavana")
rep(c, "hero", "Checked Dec. 27, 2026: 0 of 32 tracked national outlets found.",
    "Rechecked Dec. 29, 2026: 1 of 32 tracked national outlets found (Breitbart News, Dec. 29).", "lavana")
rep(c, "method", "Not found is a data point",
    "Evening recheck Dec. 29, 2026 found Breitbart News coverage from Dec. 29, 2026 -> 1/32 found. Not found is a data point", "lavana")

for c in touched:
    c["developments"].sort(key=lambda x: x["date"])
    assert "No Targets. Just Truth." in json.dumps(c, ensure_ascii=False)

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("CHANGED:", len(changed))
print("Total cases:", len(cs["cases"]))
