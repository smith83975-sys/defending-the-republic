"""Morning sweep Dec. 29, 2026 updates to existing cases (idempotent):
1. altamonte-mall-protection-order-stabbing: New York Post, Dec. 28. 1/32 -> 2/32.
2. jacqueline-inda-karlsen: Fox News, Dec. 28; upcoming court and school board dates. 1/32 -> 2/32.
3. patricia-kleinke: family interview and sheriff's response, WSAZ, Dec. 28.
4. ashley-travis: additional coverage outside the tracked national outlets.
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

def rep(obj, field, old, new, tag):
    if old in obj[field] and new not in obj[field]:
        obj[field] = obj[field].replace(old, new)
        changed.append(tag)

def append(obj, field, text, tag):
    if text not in obj[field]:
        obj[field] = obj[field].rstrip() + " " + text
        changed.append(tag)

def cover(c, oid, first, title, url, days, how):
    t = next(t for t in c["timeline"] if t.get("outlet_id") == oid)
    if not t.get("first"):
        t.update({"first": first, "title": title, "url": url, "days_after": days, "how": how})
        t.pop("note", None)
        changed.append(c["id"] + ":timeline_" + oid)

def media(c, prefix, text):
    f = next(f for f in c["facts"] if f["text"].startswith(prefix))
    if text not in f["text"]:
        marker = "Absence from Google News"
        if marker in f["text"]:
            f["text"] = f["text"].replace(marker, text + " " + marker, 1)
        else:
            f["text"] = f["text"].rstrip() + " " + text
        changed.append(c["id"] + ":media")

# ---------- Altamonte ----------
al = case("altamonte-mall-protection-order-stabbing")
NYP = "https://nypost.com/2026/12/28/us-news/florida-woman-stabbed-17-times-in-busy-mall-by-teen-she-had-protection-order-against/"
NYP_T = "Florida woman stabbed 17 times in busy mall by teen she had protection order against"
cover(al, "nypost", "2026-12-28T18:37:28-05:00", NYP_T, NYP, 1,
      "article page publish timestamp (datePublished 2026-12-28T23:37:28Z / 6:37 p.m. ET Dec. 28). The story reports the active protection order, the charges and that the suspect was held without bond. Found on Dec. 29, 2026 morning recheck.")
add(al["developments"], {"date":"2026-12-28","text":"REPORTED: New York Post (6:37 p.m. ET) publishes a report naming Nisbett-Ovesen and reporting the active protection order, the charges and that he was held without bond. National count moves from 1/32 to 2/32. (New York Post)","url":NYP}, "altamonte:dev")
add(al["commentary"], {"label":"New York Post (Dec. 28, 2026): "+NYP_T,"url":NYP}, "altamonte:comm", key="url")
media(al, "Media malfeasance", "Morning recheck Dec. 29, 2026: New York Post published a story on Dec. 28, 2026 at 6:37 p.m. ET, reporting the protection order and the charges; 2 of 32 tracked national outlets now found (USA Today and New York Post).")
rep(al,"share","1 of 32 tracked national outlets found (USA Today, same day).",
    "2 of 32 tracked national outlets found (USA Today, Dec. 27; New York Post, Dec. 28).","altamonte:share")
rep(al,"summary","1 of 32 tracked national outlets found (USA Today).",
    "2 of 32 tracked national outlets found (USA Today; New York Post).","altamonte:summary")
rep(al,"hero","Checked Dec. 28, 2026: 1 of 32 tracked national outlets found (USA Today, Dec. 27, 7:42 p.m. ET).",
    "Rechecked Dec. 29, 2026: 2 of 32 tracked national outlets found (USA Today, Dec. 27, 7:42 p.m. ET; New York Post, Dec. 28, 6:37 p.m. ET).","altamonte:hero")
rep(al,"method","Not found is a data point",
    "Morning recheck Dec. 29, 2026 found New York Post coverage from Dec. 28, 2026 -> 2/32 found (USA Today; New York Post). Not found is a data point","altamonte:method")
al["developments"].sort(key=lambda x:x["date"])

# ---------- Jacqueline Inda Karlsen ----------
ik = case("jacqueline-inda-karlsen")
FOX = "https://www.foxnews.com/media/california-school-board-member-who-campaigned-protecting-students-from-ice-resigns-amid-32-felony-charges"
FOX_T = "California school board member who campaigned on protecting students from ICE resigns amid 32 felony charges"
NP = "https://www.newspress.com/2026/12/23/who-will-replace-jacqueline-inda-karlsen-on-the-santa-barbara-unifed-school-board/"
cover(ik,"fox","2026-12-28T21:19:25-05:00",FOX_T,FOX,11,
      "article page publish timestamp (datePublished 2026-12-28T21:19:25-05:00 / 9:19 p.m. ET). Found on Dec. 29, 2026 morning recheck.")
add(ik["facts"],{"label":"REPORTED","text":"Upcoming dates and statements (Fox News, Dec. 28, 2026): Fox News reports that Inda Karlsen is scheduled to return to court Jan. 26, 2027, and that the school board is expected to decide Jan. 12, 2027 whether to appoint a replacement or hold a special election. The Santa Barbara News-Press also reported that the search for a replacement begins at the Jan. 12 board meeting. Santa Barbara County Democratic Party Chair Christian Alonso told Fox News that Inda Karlsen is presumed innocent and deserves due process, but that the party did not believe she could serve effectively while facing charges this serious. Fox News said it contacted the district and Inda Karlsen for comment and did not immediately receive a response. (Fox News; Santa Barbara News-Press)","url":FOX},"inda:fact")
add(ik["developments"],{"date":"2026-12-28","text":"REPORTED: Fox News (9:19 p.m. ET) reports on Inda Karlsen's resignation and the 32 felony charges, 11 days after her arrest. National count moves from 1/32 to 2/32. (Fox News)","url":FOX},"inda:dev_fox")
add(ik["developments"],{"date":"2027-01-12","text":"Scheduled: The Santa Barbara Unified school board is expected to decide whether to appoint a replacement or hold a special election. (Fox News; Santa Barbara News-Press)","url":FOX},"inda:dev_board")
add(ik["developments"],{"date":"2027-01-26","text":"Scheduled: Inda Karlsen's next court date. (Fox News)","url":FOX},"inda:dev_court")
add(ik["commentary"],{"label":"Fox News (Dec. 28, 2026): "+FOX_T,"url":FOX},"inda:comm_fox",key="url")
add(ik["commentary"],{"label":"Santa Barbara News-Press (Dec. 23, 2026): Who will replace Jacqueline Inda Karlsen on the Santa Barbara Unified School Board","url":NP}, "inda:comm_np",key="url")
media(ik,"National coverage check","Morning recheck Dec. 29, 2026: Fox News published a report on Dec. 28, 2026 at 9:19 p.m. ET, 11 days after the arrest. 2 of 32 tracked national outlets now found (New York Post and Fox News).")
rep(ik,"share","1 of 32 tracked national outlets covered it (New York Post, Dec. 21);","2 of 32 tracked national outlets covered it (New York Post, Dec. 21; Fox News, Dec. 28);","inda:share")
rep(ik,"summary","1 of 32 tracked national outlets found (New York Post, Dec. 21);","2 of 32 tracked national outlets found (New York Post, Dec. 21; Fox News, Dec. 28);","inda:summary")
rep(ik,"hero","Checked Dec. 23, 2026: 1 of 32 tracked national outlets (New York Post, Dec. 21)","Rechecked Dec. 29, 2026: 2 of 32 tracked national outlets (New York Post, Dec. 21; Fox News, Dec. 28)","inda:hero")
rep(ik,"method","Not found is a data point","Morning recheck Dec. 29, 2026 found Fox News coverage from Dec. 28, 2026 -> 2/32 found (New York Post; Fox News). Not found is a data point","inda:method")
ik["developments"].sort(key=lambda x:x["date"])

# ---------- Patricia Kleinke ----------
pk=case("patricia-kleinke")
WSAZ="https://www.wsaz.com/2026/12/29/domestic-violence-victims-family-calls-law-change/"
add(pk["facts"],{"label":"REPORTED","text":"Family interview (WSAZ, published Dec. 28, 2026 at 7:14 p.m. ET): Kleinke's family told WSAZ they have questions about how Daniel Kleinke was released on his own recognizance, how he was able to violate the protection order, and how he was able to access a firearm. They continue to call for 'Trish's Law'; WSAZ reports a Change.org petition for it had over 1,000 signatures. WSAZ asked Portsmouth Municipal Court about the judge's release decision and said the court had not responded. Asked by WSAZ whether Kleinke was notified when the ankle monitor was removed, Sheriff Thoroughman said that question is under investigation. (WSAZ)","url":WSAZ},"kleinke:fact")
add(pk["developments"],{"date":"2026-12-28","text":"REPORTED: Kleinke's family tells WSAZ it wants to know how Daniel Kleinke was released, how he violated the protection order and how he accessed a firearm. The Scioto County sheriff says whether Kleinke was notified of the monitor's removal is under investigation. (WSAZ)","url":WSAZ},"kleinke:dev")
add(pk["commentary"],{"label":"WSAZ (Dec. 28, 2026): Domestic violence victim's family calls for law change","url":WSAZ},"kleinke:comm",key="url")
pk["developments"].sort(key=lambda x:x["date"])

# ---------- Ashley Travis ----------
tr=case("ashley-travis")
PEOPLE="https://people.com/mom-and-son-allegedly-killed-by-boyfriend-after-argument-over-texts-12424503"
IND="https://www.independent.co.uk/news/world/americas/crime/florida-antwan-edwards-probation-mother-son-killed-b3109339.html"
add(tr["facts"],{"label":"DOCUMENTED","text":"Additional coverage outside the 32 tracked national outlets: People published a report on Dec. 28, 2026 at 2:57 p.m. ET, citing local reporting that Edwards was on probation and that his arraignment is Dec. 31. The Independent published a report at 8:30 p.m. ET on Dec. 28. These outlets are not among the tracked 32; the tracked national count remains 2 of 32 (Fox News and New York Post).","url":PEOPLE},"travis:fact")
add(tr["commentary"],{"label":"People (Dec. 28, 2026): Mom and Son Allegedly Killed by Boyfriend After Argument Over Texts","url":PEOPLE},"travis:people",key="url")
add(tr["commentary"],{"label":"The Independent (Dec. 28, 2026): Florida man with 12 felony convictions managed to avoid prison. Now he's accused of killing a mother and child","url":IND}, "travis:independent",key="url")
media(tr,"Media","Morning recheck Dec. 29, 2026: People and The Independent, which are outside the tracked 32, published reports on Dec. 28; tracked national count remains 2 of 32.")

for c in [al,ik,pk,tr]:
    assert "No Targets. Just Truth." in json.dumps(c,ensure_ascii=False)

json.dump(cs,open(P,"w"),indent=1,ensure_ascii=False)
print("CHANGED:",changed)
print("Total cases:",len(cs["cases"]))
