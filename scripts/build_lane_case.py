"""Build the Brittany Lane (Tacoma, WA) case study and merge it into data/case_studies.json (other cases kept).
Facts come from the City of Tacoma / Tacoma Police release (Dec 10, 2026) and court records as reported by local outlets, each with a URL.
National first-found dates: Google News site: searches (data/raw/lane_gnews.json) plus general Google News searches on Dec 16, 2026.
Race/ethnicity of the victim or the accused: not reported by police, prosecutors or the outlets checked; not stated or guessed here.
No photos: the victim's photos come from a family GoFundMe republished by outlets (not released to this site); initials shown. No booking photo."""
import json, os
from datetime import datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]   # same 32 tracked national outlets
DAY0 = datetime.fromisoformat("2026-11-28T19:41:00-08:00").date()   # first local coverage found (KIRO 7), Sat Nov 28, 2026
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days
CITY = "https://tacoma.gov/news/carjacking-and-assault-investigation-upgraded-to-homicide/"
KING = "https://www.king5.com/article/news/crime/tacoma-attempted-murder-suspect-released-theft-case-16-days-earlier/281-3ad4ddfa-ee01-4681-a803-01a9c9664661"
KIRO28 = "https://www.kiro7.com/news/local/tacoma-pd-suspect-custody-after-attacking-man-with-wrench-woman-with-baseball-bat/YFV67FEZMRB5VHVWM2UH5GH6MA/"
KIRO30 = "https://www.kiro7.com/news/local/tacoma-man-accused-nearly-beating-woman-death-released-custody-16-days-before-attack/KXEQLA3NZZCQVIFN4W4AMMD2XU/"
KIRO11 = "https://www.kiro7.com/news/local/tacoma-woman-dies-injuries-violent-metal-bat-attack-death-investigated-homicide/5OCLXKTMEJGVJA35YC23GRGVKI/"
TNT1 = "https://www.thenewstribune.com/news/local/crime/article318325539.html"
TNT10 = "https://www.thenewstribune.com/news/local/crime/article318499783.html"
TNT12 = "https://www.thenewstribune.com/news/local/crime/article318517374.html"
KOMO = "https://komonews.com/news/local/tacoma-assault-investigation-upgraded-to-homicide-after-woman-dies-pierce-county-jail-custody-carjacking-911-first-degree-murder"
FOX13 = "https://www.fox13seattle.com/news/tacoma-wa-baseball-bat-attack"
MNW = "https://mynorthwest.com/crime-blotter/tacoma-wrench-baseball-attack/4306293"
LOCAL = [
 ("KIRO 7 (Seattle)", "2026-11-28T19:41:00-08:00", "Tacoma PD: Suspect in custody after attacking man with wrench, woman with baseball bat", KIRO28, "article page (Nov. 28, 7:41 p.m. PST)"),
 ("KING 5 (Seattle)", "2026-11-30T11:28:00-08:00", "Tacoma attempted murder suspect was released in theft case 16 days earlier, records show", KING, "article page (Nov. 30, 11:28 a.m. PST)"),
 ("MyNorthwest (KIRO Newsradio)", "2026-11-30T18:42:00-08:00", "Tacoma man arrested after alleged wrench attack, car theft and baseball bat assault", MNW, "article page (Nov. 30, 6:42 p.m.)"),
 ("The News Tribune (Tacoma)", "2026-12-01T05:00:00-08:00", "Released from jail without bail, Tacoma man's back inside for attempted murder", TNT1, "article page (Dec. 1, 5:00 a.m.)"),
 ("KOMO 4 (Seattle)", "2026-12-10T16:17:00-08:00", "Tacoma woman dies after baseball bat assault; case investigated as homicide", KOMO, "first KOMO story found (Dec. 10, 4:17 p.m.)"),
 ("FOX 13 Seattle", "2026-12-15T17:33:00-08:00", "Tacoma, WA mother mourns daughter killed in random baseball bat attack", FOX13, "first FOX 13 story found (Dec. 15, 5:33 p.m. PST)"),
]
NOTE = ("Not found in Google News searches of the outlet's site (\"Brittany Lane\"; Tacoma bat Jenkins) for Nov. 27 to Dec. 16, 2026, "
        "or in general Google News searches on the case run Dec. 16, 2026. Search indexes miss articles; this records what we could find and says nothing about why.")
rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))
case = {
 "id": "brittany-lane",
 "times": True,
 "share": "Brittany Lane, 37, was struck in the head with a metal baseball bat on a Tacoma, Wash. street on Nov. 28, 2026 and died Dec. 10. The man charged with her murder had been released without bail 16 days earlier. See who covered it:",
 "person": "Brittany Lane",
 "late_after": 3,
 "score": False,
 "date": "2026-11-28",
 "title": "Sixteen Days Out: Brittany Lane",
 "hero": "Brittany Lane, 37, was struck in the head with a metal baseball bat on South G Street in Tacoma, Wash. on Nov. 28, 2026 and died Dec. 10. The man charged with her murder had been released on personal recognizance in a theft case 16 days before the attack, after prosecutors asked for $25,000 bail.",
 "summary": "About 11:30 a.m. on Sat., Nov. 28, 2026, a man ran up to a woman on South G Street in Tacoma's South End and struck her in the head with a metal baseball bat, a witness told police; she was hospitalized with life-threatening head injuries and died Dec. 10. Her family identified her as Brittany Lane, 37. About an hour earlier, police say, the same man hit a man in the head with a wrench outside a Pacific Avenue pawn shop and drove off in his SUV. Dayjuan Jenkins, 29, was arrested that day and charged Nov. 30 with attempted first-degree murder, first-degree assault, first-degree robbery and second-degree assault; after Lane died, first-degree murder was added and his bail was raised to $1.5 million. He has pleaded not guilty and is presumed innocent. On Nov. 12, 16 days before the attacks, a judge had released him on personal recognizance in a theft case in which prosecutors had asked for $25,000 bail. Seattle-area outlets covered the case from Nov. 28; of the 32 tracked national outlets, we found no story through Dec. 16.",
 "facts": [
  {"text": "Official account: on Nov. 28, 2026, Tacoma Police responded to an armed robbery and carjacking in the 3800 block of Pacific Avenue (victim struck in the head with a wrench, non-life-threatening injuries), then to the 7000 block of South G Street, where an adult male struck an adult female in the head with a metal baseball bat, rendering her unconscious. Officers found the suspect nearby and booked him for both incidents. The woman died Dec. 10; detectives are investigating it as a homicide and a first-degree murder charge would be added. Per City of Tacoma / Tacoma Police release, Dec. 10.", "url": CITY, "label": "DOCUMENTED"},
  {"text": "Witness: a U.S. Postal Service driver told officers she saw a man run up to the woman and hit her about five times with a baseball bat, and recorded video from her vehicle as he walked away. Officers then found a man walking through a Fred Meyer parking lot using a metal bat as a walking stick. Per police reports and court records (KING 5; The News Tribune).", "url": KING, "label": "REPORTED"},
  {"text": "Charges: Pierce County prosecutors charged Dayjuan Jenkins, 29, on Nov. 30 with attempted first-degree murder, first-degree assault, first-degree robbery and second-degree assault; he pleaded not guilty and bail was set at $600,000. After Lane's death, first-degree murder was added; a court commissioner entered a not-guilty plea for him and raised bail to $1.5 million. He is presumed innocent; no trial date has been published. (KING 5; KIRO 7; The News Tribune; FOX 13)", "url": TNT12, "label": "REPORTED"},
  {"text": "Earlier release: police arrested Jenkins on Nov. 11 on suspicion of first-degree robbery after two South Tacoma incidents; prosecutors instead charged attempted theft of a motor vehicle, two counts of third-degree theft, obstructing an officer and possession of another person's identification, and recommended $25,000 bail. A Superior Court judge released him on personal recognizance on Nov. 12, 16 days before the Nov. 28 attacks. The court's stated reasons for the release have not been reported; UNPROVEN. (KING 5; KIRO 7; The News Tribune)", "url": KING, "label": "REPORTED"},
  {"text": "Record: prosecutors said Jenkins has five prior felony convictions in Washington and has been arrested 18 times in the state (KIRO 7); court documents say he was under state Department of Corrections supervision at the time (KING 5; FOX 13). In the new case, prosecutors described him as \"both an extreme danger to the community and a flight risk\" (KING 5).", "url": KIRO30, "label": "REPORTED"},
  {"text": "Family: Lane's mother, Sandra, told FOX 13 that no one in the family recognized the accused: \"I've never seen him before.\" Her aunt told The News Tribune: \"Our family is frustrated that [Lane's assailant] was even out on the streets to begin with. How many times does someone have to break the law before they're held accountable?\" The family set up a GoFundMe for funeral costs.", "url": FOX13, "label": "REPORTED"},
  {"text": "Race or ethnicity of the victim or the accused: not reported by police, prosecutors or the outlets checked. This site does not state or guess it. No photos are shown: the victim's photos come from a family fundraiser republished by outlets, and no booking photo is used.", "url": CITY, "label": "DOCUMENTED"},
  {"text": "Media record: Seattle-area outlets (KIRO 7, KING 5, MyNorthwest, The News Tribune, KOMO, FOX 13) covered the case from Nov. 28 through Dec. 15. Of the 32 tracked national outlets, no story turned up in our searches through Dec. 16. Outside the tracked list, Hoodline ran a story Dec. 13. Why outlets did or did not cover it: UNPROVEN; this records what we found and says nothing about intent.", "url": KIRO11, "label": "REPORTED"},
 ],
 "developments": [
  {"date": "2026-11-11", "text": "Police arrest the man later charged in this case after two South Tacoma incidents; prosecutors charge theft-related counts and ask for $25,000 bail. (court records via KING 5)", "url": KING},
  {"date": "2026-11-12", "text": "A judge releases him on personal recognizance. (KING 5; The News Tribune)", "url": KING},
  {"date": "2026-11-28", "text": "About 10:15-10:35 a.m., a man is hit with a wrench and his SUV stolen outside a Pacific Avenue pawn shop; about 11:30 a.m., a woman is struck in the head with a metal bat on South G Street. A suspect is arrested that day. KIRO 7 reports it that evening (first coverage we found). (Tacoma PD)", "url": KIRO28},
  {"date": "2026-11-30", "text": "Jenkins, 29, is charged with attempted first-degree murder, assault and robbery; he pleads not guilty and bail is set at $600,000. KING 5 and KIRO 7 report he was released 16 days before. (Pierce County prosecutors)", "url": KIRO30},
  {"date": "2026-12-10", "text": "The woman dies; Tacoma Police say the case is now a homicide and a first-degree murder charge will be added. (City of Tacoma)", "url": CITY},
  {"date": "2026-12-11", "text": "First-degree murder is added; a not-guilty plea is entered and bail is raised to $1.5 million. (The News Tribune)", "url": TNT12},
  {"date": "2026-12-12", "text": "The family's GoFundMe identifies her as Brittany Lane, 37. (The News Tribune)", "url": TNT12},
  {"date": "2026-12-15", "text": "Lane's mother speaks to FOX 13; she says no one in the family had seen the accused before. No next court date has been published.", "url": FOX13},
 ],
 "commentary": [
  {"label": "City of Tacoma (Dec. 10, 2026): Carjacking and Assault Investigation Upgraded to Homicide", "url": CITY},
  {"label": "KING 5 (Nov. 30, 2026): Tacoma attempted murder suspect was released in theft case 16 days earlier, records show", "url": KING},
  {"label": "KIRO 7 (Nov. 30, 2026): Tacoma man accused of nearly beating a woman to death released from custody 16 days before attack", "url": KIRO30},
  {"label": "The News Tribune (Dec. 12, 2026): 'Free-spirited person.' Tacoma homicide victim's family creates GoFundMe", "url": TNT12},
  {"label": "FOX 13 Seattle (Dec. 15, 2026): Tacoma, WA mother mourns daughter killed in random baseball bat attack", "url": FOX13},
 ],
 "timeline": rows,
 "contacts": [
  {"id": "tacoma-pd", "org": "Tacoma Police Department", "emails": [], "phones": [{"value": "253-591-5950", "role": "main information line", "source_url": "https://tacoma.gov/government/departments/police/", "checked": "2026-12-16"}], "web": "https://tacoma.gov/government/departments/police/", "form_only": False},
  {"id": "pierce-pa", "org": "Pierce County Prosecuting Attorney's Office", "emails": [], "phones": [{"value": "253-798-7400", "role": "main office", "source_url": "https://www.piercecountywa.gov/Directory.aspx?did=29", "checked": "2026-12-16"}], "web": "https://www.piercecountywa.gov/Directory.aspx?did=29", "form_only": False},
 ],
 "action": {"text": "Lawful civil action: write your U.S. Representative and Senators, and your Washington state legislators if you live in Washington, and ask what is being done about pretrial release of people with violent records. Be polite and factual.",
            "links": [{"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
                      {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
                      {"label": "Find your WA legislators (leg.wa.gov District Finder)", "url": "https://app.leg.wa.gov/districtfinder/"}]},
 "method": "Local first-found times come from the article pages. National outlets were checked with Google News site: searches (\"Brittany Lane\"; Tacoma bat Jenkins) for Nov. 27 to Dec. 16, 2026, and with general Google News searches on the case on Dec. 16, 2026. 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Nov. 28, 2026, the first public coverage we found. The accused is presumed innocent. No photos are used.",
 "related": ["dm-law"],
 "clauses": ["preamble", "am14", "am5-due", "am6"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ok", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found")
