"""Build the Jillanna Lane (North Versailles, PA) case study and merge it into data/case_studies.json (other cases kept).
Facts come from Allegheny County Police / Minersville Police statements, the criminal complaints and court dockets as reported by
local outlets (KDKA-TV/CBS Pittsburgh, WPXI, Pittsburgh Post-Gazette, Coal Region Canary, Republican Herald), each with a URL.
National first-found dates: Google News site: searches (data/raw/jlane_gnews.json, scripts/jlane_gn_fetch.py) plus general Google News searches on Dec 16, 2026.
CBS News: every cbsnews.com item found is a KDKA-TV (CBS Pittsburgh) local-station page, so it is listed as local, not as national CBS News.
Race/ethnicity of the victim or the accused: not reported by police or prosecutors in the reports checked; not stated or guessed here.
No photos: no family-released or official photo was provided to this site; initials shown. No booking photo. The accused's juvenile sibling who found her is not named."""
import json, os
from datetime import datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]   # same 32 tracked national outlets
DAY0 = datetime.fromisoformat("2026-12-11T23:40:00-05:00").date()   # first local coverage found (KDKA-TV/CBS Pittsburgh), Fri Dec 11, 2026
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days
KDKA1 = "https://www.cbsnews.com/pittsburgh/news/man-arrested-fatal-shooting-north-versailles/"
KDKA2 = "https://www.cbsnews.com/pittsburgh/news/allegheny-county-non-monetary-bail-scrutiny-uber-driver-murder/"
KDKA3 = "https://www.cbsnews.com/pittsburgh/news/uber-driver-shot-killed-family/"
WPXI1 = "https://www.wpxi.com/news/local/man-arrested-after-woman-was-found-shot-killed-inside-north-versailles-home/H2NNX2GZGRA4BDNX7TRDFNP67I/"
WPXI2 = "https://www.wpxi.com/news/local/da-raises-concerns-over-decision-letting-isaiah-thomas-out-bond-month-before-uber-drivers-murder/V3G3NFF4E5ELHC4GCYW62S3D3Q/"
PG1 = "https://www.post-gazette.com/criminal-justice/homicide-north-versailles-man-arrested-schuylkill-CMX2Z37GDRGYZF474LER34MNCA/"
PG2 = "https://www.post-gazette.com/criminal-justice/north-versailles-uber-homicide-NO7QZMPC4JGMFNMCP3ARDKCOBU/"
CRC = "https://coalregioncanary.com/2026/12/13/minersville-arrest-uber-driver-killing-court-records/"
RH = "https://www.republicanherald.com/2026/12/14/man-accused-of-killing-uber-driver-in-western-pennsylvania-arrested-in-minersville/"
TRIB = "https://triblive.com/local/absolutely-heartbroken-family-mourns-uber-driver-killed-in-north-versailles/"
LOCAL = [
 ("KDKA-TV (CBS Pittsburgh)", "2026-12-11T23:40:00-05:00", "Man arrested after woman found shot to death inside North Versailles home", KDKA1, "article page (Dec. 11, 11:40 p.m. EST)"),
 ("Pittsburgh Post-Gazette", "2026-12-12T08:56:00-05:00", "North Versailles man charged with homicide in death of a woman", PG1, "article page (Dec. 12, 8:56 a.m. EST)"),
 ("WPXI-TV (Pittsburgh)", "2026-12-12T08:19:00-05:00", "Man arrested after woman was found shot and killed inside North Versailles home", WPXI1, "Google News time for the first WPXI headline at this URL (Dec. 12, 8:19 a.m. EST); later retitled"),
 ("Coal Region Canary (Schuylkill County)", "2026-12-13T08:44:00-05:00", "Court Records Trace Path From Western PA Murder to Schuylkill County Arrest at Gunpoint", CRC, "article page (Dec. 13, 8:44 a.m. EST); it says it first reported the arrest Dec. 12"),
 ("Republican Herald (Pottsville)", "2026-12-14T13:57:00-05:00", "Man accused of killing Uber driver in western Pennsylvania arrested in Minersville", RH, "article page (Dec. 14, 1:57 p.m. EST)"),
 ("TribLive (Pittsburgh)", "2026-12-14T15:09:00-05:00", "'Absolutely heartbroken': Family mourns Uber driver killed in North Versailles", TRIB, "article page (Dec. 14, 3:09 p.m.); an earlier TribLive story appears in Google News without a reliable time"),
]
LOCAL.sort(key=lambda x: x[1])
NOTE = ("Not found in Google News searches of the outlet's site (\"Jillanna\"; Uber driver \"North Versailles\"; \"Isaiah Thomas\" Uber) for Dec. 10 to Dec. 16, 2026, "
        "or in general Google News searches on the case run Dec. 16, 2026. Search indexes miss articles; this records what we could find and says nothing about why.")
CBS_NOTE = NOTE + " All cbsnews.com stories found are KDKA-TV (CBS Pittsburgh) local-station pages, listed above as local."
rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=CBS_NOTE if oid == "cbs" else NOTE))
case = {
 "id": "jillanna-lane",
 "times": True,
 "share": "Jillanna Lane, 62, a grandmother driving for Uber, was shot dead on Dec. 11, 2026 in North Versailles, Pa. The man charged had been let out of jail on nonmonetary bail weeks earlier in a strangulation case, after a judge first denied him bail. See who covered it:",
 "person": "Jillanna Lane",
 "late_after": 3,
 "score": False,
 "date": "2026-12-11",
 "title": "The 280-Foot Ride: Jillanna Lane",
 "hero": "Jillanna Lane, 62, of Wilkinsburg, Pa., a retired mother and grandmother who drove for Uber, was found shot in the head inside a North Versailles home on Dec. 11, 2026. The 22-year-old charged had been released on nonmonetary bail and electronic home monitoring in a November strangulation case, after a magisterial district judge first denied him bail as a danger to the victim.",
 "summary": "On Fri., Dec. 11, 2026, Jillanna Lane, 62, an Uber driver from Wilkinsburg, Pa., picked up a rider at his home on First Street in North Versailles Township shortly before 11 a.m.; the ride was canceled about 280 feet later, according to the criminal complaint. About 3:30 p.m. a member of the household found her shot in the head just inside the back door; she was pronounced dead at the scene. Allegheny County Police charged Isaiah Thomas, 22, who lived at the home, with criminal homicide, robbery, robbery of a motor vehicle and carrying a firearm without a license. He was arrested that night at a traffic stop in Minersville, Schuylkill County, driving her SUV with a loaded pistol, hours after police there say he threatened to kill his ex-girlfriend's family. He is held without bail and is presumed innocent. At the time, he was awaiting a hearing on November strangulation charges: a magisterial district judge denied bail on Nov. 9 as a danger to the victim, but on Nov. 16 the Court of Common Pleas changed it to nonmonetary bail with electronic home monitoring and an 11 a.m.-3 p.m. leave window. Pittsburgh-area outlets covered the case from Dec. 11; of the 32 tracked national outlets, we found no story through Dec. 16.",
 "facts": [
  {"text": "Official account: Allegheny County 911 was notified at 3:35 p.m. on Fri., Dec. 11, 2026 of a woman found dead inside a home in the 90 block of First Street, North Versailles. She had been shot and was pronounced dead at the scene; the medical examiner identified her as Jillanna Lane, 62, of Wilkinsburg, who did not live at the home. County homicide detectives determined a resident, Isaiah Thomas, 22, was responsible; he was located that evening in Schuylkill County by Minersville police and charged with criminal homicide, robbery, robbery of a motor vehicle and carrying a firearm without a license. Per Allegheny County Police (KDKA-TV; Pittsburgh Post-Gazette; WPXI).", "url": KDKA1, "label": "REPORTED"},
  {"text": "The ride: per the criminal complaint, Thomas requested an Uber from his home at 10:23 a.m.; Lane started the trip outside the house at 10:52 a.m., the same minute his home-monitoring device showed him leaving. At 11:08 a.m. the ride was canceled about 280 feet from the pickup point, and at 11:12 a.m. Lane's Toyota RAV4 passed a license-plate reader about four minutes away. Detectives found a bullet hole in a pillow and recovered a bullet and a 9mm casing in the home. (Coal Region Canary; WPXI)", "url": CRC, "label": "REPORTED"},
  {"text": "Statements: per the complaint, Thomas told a sister on Instagram that he \"did a bad thing\" and, asked who was in the house, \"I don't know her\"; he told his mother he had \"messed up\" and had taken a car from an Uber driver. A relative told police Thomas had taken the relative's 9mm Taurus pistol from a vehicle two days earlier. These are allegations; he is presumed innocent. (Pittsburgh Post-Gazette; Coal Region Canary)", "url": PG2, "label": "REPORTED"},
  {"text": "Arrest: Minersville police say Thomas went to his ex-girlfriend's family home that afternoon and told her father, \"I have every intention of killing every one of us.\" That night officers stopped the RAV4 (about 10 p.m., per the Republican Herald) in a high-risk felony stop and found a Taurus pistol with a round chambered, two magazines and a glove that appeared bloodstained. No one was hurt. Minersville Police Chief Jeffrey Bowers: \"I think our guys saved some lives today with their quick response and sound judgement.\" (Republican Herald; Coal Region Canary)", "url": RH, "label": "REPORTED"},
  {"text": "Earlier release: North Versailles police arrested Thomas Nov. 8 after his girlfriend said he choked her until she lost consciousness; he was charged with strangulation, simple assault, unauthorized use of a motor vehicle and harassment. A magisterial district judge denied bail on Nov. 9, finding him a danger to the victim. On Nov. 16, court records show, Common Pleas Judge Ed Borkowski changed it to nonmonetary bail with electronic home monitoring; the terms allowed him out of the house from 11 a.m. to 3 p.m. (Coal Region Canary; KDKA-TV; WPXI). Dates differ in reports: the docket shows his jail stay ended Nov. 16 (Coal Region Canary), while the Post-Gazette, citing the homicide complaint, says he was released Nov. 24 (KDKA-TV later wrote \"17 days earlier\"). The court's stated reasons for the bail change have not been reported; UNPROVEN.", "url": CRC, "label": "REPORTED"},
  {"text": "District Attorney: on Dec. 14, Allegheny County DA Stephen Zappala told WPXI his office had to seek a protective order to keep Thomas away from the strangulation victim's home: \"That bothers me. That, we could've done better or different.\" He said a Pennsylvania Supreme Court ruling requires prosecutors to show a defendant would likely be dangerous even with release conditions before bail can be denied on safety grounds, and that the county has not funded prosecutors at preliminary arraignments. (WPXI)", "url": WPXI2, "label": "REPORTED"},
  {"text": "Family: Lane's daughter, Tiffany Lane, said for the family: \"She always put everyone else ahead of herself. She didn't deserve this tragic ending.\" She told KDKA her parents were retired and married more than 40 years, her mother drove for Uber because she enjoyed talking with people, and the family tracked her location when she did not come home for Friday dinner. \"Her name needs to continue to be in people's mouths so people understand.\" Uber said Thomas is banned from the app and it is supporting the investigation. (KDKA-TV; Pittsburgh Post-Gazette; WPXI)", "url": KDKA3, "label": "REPORTED"},
  {"text": "Court: Thomas is held without bail in the Allegheny County Jail; the Post-Gazette reported a preliminary hearing set for Dec. 30, 2026, and no attorney listed as of Dec. 14. The November case's preliminary hearing was continued twice, to Jan. 14 (Coal Region Canary). He is presumed innocent.", "url": PG2, "label": "REPORTED"},
  {"text": "Race or ethnicity of the victim or the accused: not stated by police or prosecutors in the reports checked. This site does not state or guess it. No photos are shown: no family-released or official photo was provided to this site, and no booking photo is used. The accused's juvenile sibling who found Lane is not named.", "url": KDKA1, "label": "REPORTED"},
  {"text": "Media record: Pittsburgh-area and Schuylkill County outlets (KDKA-TV, WPXI, Post-Gazette, TribLive, WTAE, Coal Region Canary, Republican Herald) covered the case from Dec. 11. Of the 32 tracked national outlets, no story turned up in our searches through Dec. 16; every cbsnews.com story found is a KDKA-TV (CBS Pittsburgh) local page. Outside the tracked list, Law&Crime, Townhall, Patch and PennLive ran stories Dec. 14, and DailyVoice and The Root on Dec. 15. Why outlets did or did not cover it: UNPROVEN; this records what we found and says nothing about intent.", "url": KDKA1, "label": "REPORTED"},
 ],
 "developments": [
  {"date": "2026-11-08", "text": "North Versailles police arrest the man later charged in this case after his girlfriend says he choked her until she lost consciousness; he is charged with strangulation and other counts. (criminal complaint via Coal Region Canary)", "url": CRC},
  {"date": "2026-11-09", "text": "A magisterial district judge denies bail, finding him a danger to the victim. (docket via Coal Region Canary; KDKA-TV)", "url": CRC},
  {"date": "2026-11-16", "text": "The Court of Common Pleas changes bail to nonmonetary with electronic home monitoring and an 11 a.m.-3 p.m. leave window (court records via KDKA-TV, WPXI). The homicide complaint, per the Post-Gazette, gives Nov. 24 as his release date.", "url": KDKA1},
  {"date": "2026-12-11", "text": "10:52 a.m.: Lane, driving for Uber, picks him up; the ride is canceled 280 feet later. 3:35 p.m.: 911 is told a woman was found dead in the home. That night he is arrested in Minersville in her SUV. KDKA-TV reports it at 11:40 p.m. (first coverage we found). (Allegheny County Police; Minersville police)", "url": KDKA1},
  {"date": "2026-12-13", "text": "KDKA-TV reports renewed scrutiny of nonmonetary bail releases in Allegheny County; the court administrator declined to comment.", "url": KDKA2},
  {"date": "2026-12-14", "text": "DA Stephen Zappala tells WPXI \"we could've done better or different\"; the family speaks to KDKA-TV, TribLive and the Post-Gazette. A preliminary hearing is reported set for Dec. 30.", "url": WPXI2},
  {"date": "2026-12-30", "text": "Scheduled: preliminary hearing in the homicide case. (Pittsburgh Post-Gazette)", "url": PG2},
 ],
 "commentary": [
  {"label": "KDKA-TV / CBS Pittsburgh (Dec. 11, 2026): Man arrested after woman found shot to death inside North Versailles home", "url": KDKA1},
  {"label": "Coal Region Canary (Dec. 13, 2026): Court Records Trace Path From Western PA Murder to Schuylkill County Arrest at Gunpoint", "url": CRC},
  {"label": "KDKA-TV / CBS Pittsburgh (Dec. 13, 2026): Uber driver's killing renews scrutiny of non-monetary bond releases in Allegheny County", "url": KDKA2},
  {"label": "WPXI (Dec. 14, 2026): DA raises concerns over decision letting Isaiah Thomas out on bond month before Uber driver's murder", "url": WPXI2},
  {"label": "Pittsburgh Post-Gazette (Dec. 14, 2026): North Versailles man killed 62-year-old Uber driver before fleeing in her vehicle, police say", "url": PG2},
 ],
 "timeline": rows,
 "contacts": [
  {"id": "acpd", "org": "Allegheny County Police Department", "emails": [{"value": "ACPDMedia@alleghenycounty.us", "role": "media inquiries", "source_url": "https://www.alleghenycounty.us/Government/Police-and-Emergency-Services/Police", "checked": "2026-12-16"}], "phones": [{"value": "412-350-4636", "role": "main (INFO)", "source_url": "https://www.alleghenycounty.us/Government/Police-and-Emergency-Services/Police", "checked": "2026-12-16"}, {"value": "1-833-255-8477", "role": "anonymous tip line (1-833-ALL-TIPS)", "source_url": "https://www.alleghenycounty.us/Government/Police-and-Emergency-Services/Police", "checked": "2026-12-16"}], "web": "https://www.alleghenycounty.us/Government/Police-and-Emergency-Services/Police", "form_only": False},
  {"id": "allegheny-da", "org": "Allegheny County District Attorney's Office", "emails": [], "phones": [{"value": "412-350-4401", "role": "main office", "source_url": "https://alleghenycountyda.us/directory/", "checked": "2026-12-16"}], "web": "https://alleghenycountyda.us/directory/", "form_only": False},
 ],
 "action": {"text": "Lawful civil action: write your U.S. Representative and Senators, and your Pennsylvania state legislators if you live in Pennsylvania, and ask what is being done about pretrial release of people charged with violent crimes. Be polite and factual.",
            "links": [{"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
                      {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
                      {"label": "Find your PA legislators (palegis.us)", "url": "https://www.palegis.us/find-my-legislator"}]},
 "method": "Local first-found times come from the article pages (WPXI: Google News time). National outlets were checked with Google News site: searches (\"Jillanna\"; Uber driver \"North Versailles\"; \"Isaiah Thomas\" Uber) for Dec. 10 to Dec. 16, 2026, and with general Google News searches on the case on Dec. 16, 2026. 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 11, 2026, the first public coverage we found. The accused is presumed innocent. No photos are used.",
 "related": ["dm-law"],
 "clauses": ["preamble", "am14", "am5-due", "am6"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ok", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found")
