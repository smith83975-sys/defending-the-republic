"""Build the Hong Min (Koreatown, Los Angeles) case study and merge it into data/case_studies.json (other cases kept).
Facts come from the LAPD news release NR26329rc (primary) and local outlets (CBS News Los Angeles, The LA Local, MyNewsLA, KTLA, NBC Los Angeles), each with a URL.
National first-found dates: Google News site: searches (data/raw/hmin_gnews.json, scripts/hmin_gn_fetch.py) plus general Google News searches on Dec 17, 2026.
CBS News: the only cbsnews.com item found is a CBS News Los Angeles local-station page, so it is listed as local, not as national CBS News.
Race/ethnicity: LAPD has not stated the race of the victim or the accused. The victim's family statement and Korean outlets are cited for what they say; the accused's race is not stated here.
No photos: no family-released or official photo was provided to this site; initials shown. No booking photo."""
import json, os
from datetime import datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]   # same 32 tracked national outlets
DAY0 = datetime.fromisoformat("2026-12-15T00:00:00-05:00").date()   # LAPD release NR26329rc (dated Dec. 15 on lapdonline.org) and first local coverage found (CBS News Los Angeles)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days
LAPD = "https://www.lapdonline.org/newsroom/man-dies-from-his-injuries-days-later-suspect-arrested-nr26329rc/"
CBSLA = "https://www.cbsnews.com/losangeles/news/85-year-old-koreatown-security-guard-dies-punch/"
LAL = "https://thelalocal.org/neighborhoods/koreatown/koreatown-attack-suspect-85-year-old-security-guard-december-2026/"
MNLA = "https://mynewsla.com/crime/2026/12/15/85-year-old-security-guard-dies-15-days-after-being-assaulted-in-koreatown/"
KTLA = "https://ktla.com/news/local-news/85-year-old-security-guard-dies-la-assault/"
NBCLA = "https://www.nbclosangeles.com/news/local/security-guard-punched-attack-koreatown/3983504/"
HOOD = "https://hoodline.com/2026/12/koreatown-security-guard-85-dies-15-days-after-attack-suspect-now-charged-with-murder/"
MK = "https://www.mk.co.kr/jp/world/12236592"
LOCAL = [
 ("CBS News Los Angeles (local station)", "2026-12-15T15:17:00-05:00", "85-year-old Koreatown security guard dies after punch from 27-year-old man", CBSLA, "Google News time (Dec. 15, 3:17 p.m. EST); page shows an update at 6:54 p.m. PST"),
 ("Hoodline (Los Angeles)", "2026-12-15T17:56:00-05:00", "Koreatown Security Guard, 85, Dies 15 Days After Attack, Suspect Now Charged With Murder", HOOD, "Google News time (Dec. 15, 5:56 p.m. EST)"),
 ("MyNewsLA", "2026-12-15T22:42:00-05:00", "85-Year-Old Security Guard Dies 15 Days After Being Assaulted in Koreatown", MNLA, "Google News time (Dec. 15, 10:42 p.m. EST)"),
 ("KTLA 5 (Los Angeles)", "2026-12-16T00:46:00-05:00", "85-year-old security guard dies after violent assault in Los Angeles", KTLA, "article time (Dec. 16, 5:46 a.m. UTC = 12:46 a.m. EST)"),
 ("NBC Los Angeles (local station)", "2026-12-16T13:26:00-05:00", "85-year-old security employee dies after Koreatown altercation", NBCLA, "Google News time (Dec. 16, 1:26 p.m. EST)"),
 ("The LA Local", "2026-12-16T16:15:00-05:00", "85-year-old security guard dies after police say he was attacked at Koreatown shopping center", LAL, "Google News time (Dec. 16, 4:15 p.m. EST)"),
]
LOCAL.sort(key=lambda x: x[1])
NOTE = ("Not found in Google News searches of the outlet's site (Koreatown security guard; \"Anthony Chapman\"; \"Hong Min\") for Nov. 27 to Dec. 17, 2026, "
        "or in general Google News searches on the case run Dec. 17, 2026. Search indexes miss articles; this records what we could find and says nothing about why.")
CBS_NOTE = NOTE + " The only cbsnews.com story found is a CBS News Los Angeles local-station page, listed above as local."
NBC_NOTE = NOTE + " NBC Los Angeles (local station) is listed above as local."
rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=CBS_NOTE if oid == "cbs" else NBC_NOTE if oid == "nbc" else NOTE))
case = {
 "id": "hong-min",
 "times": True,
 "share": "Hong Min, 85, a part-time security guard in L.A.'s Koreatown, was punched on Nov. 28, 2026 while trying to stop a man causing a disturbance, hit his head on the concrete and died two weeks later. We found no news coverage until LAPD's Dec. 15 release. See who covered it:",
 "person": "Hong Min",
 "late_after": 3,
 "score": False,
 "date": "2026-11-28",
 "title": "The Guard at the Plaza: Hong Min",
 "hero": "Hong Min, 85, a husband, father of three and grandfather who worked part-time as a security guard at a Koreatown shopping center, was punched on Nov. 28, 2026 when he tried to stop a man causing a disturbance. He fell, hit the back of his head on the concrete and died in the hospital about two weeks later. The 27-year-old arrested at the scene is now charged with murder.",
 "summary": "On Sat., Nov. 28, 2026, about 6:55 p.m., an 85-year-old man working security at a shopping center in the 2800 block of W. Olympic Boulevard in Koreatown, Los Angeles, tried to intervene with a man causing a disturbance; he was punched, fell backward and hit the back of his head on the concrete, according to the LAPD. He was taken to a hospital in critical condition and died there; the LAPD gives the date as Dec. 13, while the county medical examiner, per The LA Local, gives Dec. 12. The medical examiner identified him as Hong Min. Anthony Chapman, 27, was arrested at the scene and first charged with battery causing serious bodily injury, assault by means of force likely to produce great bodily injury and elder abuse; after the death the LAPD said the charges would be amended to murder. He is presumed innocent. We found no news coverage of the attack before the LAPD's release dated Dec. 15, 17 days later. Los Angeles outlets covered it from Dec. 15; of the 32 tracked national outlets, we found no story through the morning of Dec. 17.",
 "facts": [
  {"text": "Official account (LAPD news release NR26329rc, dated Dec. 15, 2026): on Nov. 28, 2026, around 6:55 p.m., Olympic Area officers responded at the request of the Fire Department to the 2800 block of Olympic Boulevard. The victim, an 85-year-old man working security, attempted to intervene with a male causing a disturbance; this led to an altercation, and he was punched, fell backwards and hit the back of his head on the concrete. He was taken to a hospital in critical condition and, per the release, died Dec. 13. Anthony Chapman, 27, was arrested at the scene; he was initially charged under Penal Code 243(d), 245(a)(4) and 368(b)(1), and \"due to the victim's passing, the charges will be amended to 187(a)PC\" (murder). Robbery-Homicide Division is investigating.", "url": LAPD, "label": "DOCUMENTED"},
  {"text": "Identity: the Los Angeles County Department of Medical Examiner identified the victim as Hong Min (MyNewsLA; The LA Local). Merchants at the shopping center knew him as \"Mr. Min\" and said he had worked with them for years (CBS News Los Angeles). The LAPD release does not name him.", "url": MNLA, "label": "REPORTED"},
  {"text": "Date of death differs in official records: the LAPD release says he died Dec. 13 (Sunday); The LA Local reports the medical examiner said he died Saturday, Dec. 12, \"despite the LAPD's news advisory that said he died a day later.\" Which date is correct: UNPROVEN until the medical examiner's record is published.", "url": LAL, "label": "REPORTED"},
  {"text": "Earlier call: LAPD Officer Charles Miller told The LA Local that police were called to the same shopping center around 3 p.m. that day about a man causing a disturbance, and the man had left by the time officers arrived. Police did not say when officers arrived or whether that call involved Chapman (UNPROVEN). Frank Chavez, whose family runs a grocery at the center, told CBS News Los Angeles that Chapman had been harassing them for months, \"to the point where we had to call police.\" Another business owner, who was not named, told CBS LA he called 911 after seeing the punch and was told \"to stay out of it.\" These are witness accounts; the 911 exchange has not been confirmed by police.", "url": LAL, "label": "REPORTED"},
  {"text": "Family: Kenneth K. Yoo, an attorney for the family, which asked to remain anonymous, described Min as a loving husband, father of three and grandfather who lived in Koreatown with his wife and took the part-time job to be useful to his community. The family statement: \"They would like the public to know of the attack to prevent future incidents against the Asian elderly community and to push for the maximum penalty against the attacker.\" Yoo also cited the Jacky Liang case in New York. (CBS News Los Angeles; The LA Local)", "url": CBSLA, "label": "REPORTED"},
  {"text": "Hate crime: the LAPD told The LA Local it is not investigating the case as a hate crime. Any claim that he was targeted for his background is UNPROVEN.", "url": LAL, "label": "REPORTED"},
  {"text": "Court: jail records showed Chapman held at Pitchess Detention Center North Facility as of Dec. 16, with bail set at $105,000 and a next court date of Jan. 13, 2027 (The LA Local). The District Attorney's Office did not immediately respond to The LA Local. He is presumed innocent.", "url": LAL, "label": "REPORTED"},
  {"text": "Race or ethnicity: the LAPD has not stated the race of the victim or the accused. The family's statement speaks of the Asian elderly community (CBS News Los Angeles), and South Korea's Maeil Business Newspaper reported he was Korean American. This site does not state the accused's race. No photos are shown: no family-released or official photo was provided to this site, and no booking photo is used.", "url": MK, "label": "REPORTED"},
  {"text": "Media record: we found no news story about the Nov. 28 attack before the LAPD release dated Dec. 15 (17 days later) in English-language Google News searches; Korean-language local media were not fully searched. Los Angeles outlets (CBS News Los Angeles, Hoodline, MyNewsLA, KTLA, NBC Los Angeles, The LA Local) covered it from Dec. 15. Of the 32 tracked national outlets, no story turned up in our searches through the morning of Dec. 17; the cbsnews.com and NBC stories found are Los Angeles local-station pages. Outside the tracked list, South Korea's SBS and Maeil Business Newspaper (Dec. 16), Singapore's Mothership and IBTimes UK (Dec. 17) ran stories. Why outlets did or did not cover it: UNPROVEN; this records what we found and says nothing about intent.", "url": CBSLA, "label": "REPORTED"},
 ],
 "developments": [
  {"date": "2026-11-28", "text": "About 3 p.m.: police are called to the shopping center about a man causing a disturbance; he is gone when officers arrive (LAPD via The LA Local). About 6:55 p.m.: the 85-year-old guard is punched, falls and hits his head; Anthony Chapman, 27, is arrested at the scene. (LAPD)", "url": LAPD},
  {"date": "2026-12-12", "text": "Date of death per the county medical examiner, as reported by The LA Local.", "url": LAL},
  {"date": "2026-12-13", "text": "Date of death per the LAPD release.", "url": LAPD},
  {"date": "2026-12-15", "text": "LAPD release NR26329rc: the charges will be amended to murder. The medical examiner identifies the victim as Hong Min. CBS News Los Angeles runs the first media story we found (3:17 p.m. EST), with the family's statement.", "url": LAPD},
  {"date": "2026-12-16", "text": "The LA Local reports the LAPD is not investigating it as a hate crime, an earlier 3 p.m. disturbance call that day, and jail records showing bail of $105,000 and a Jan. 13 court date.", "url": LAL},
  {"date": "2027-01-13", "text": "Scheduled: next court date for the accused, per jail records. (The LA Local)", "url": LAL},
 ],
 "commentary": [
  {"label": "LAPD news release NR26329rc (Dec. 15, 2026): Man Dies from his Injuries Days Later; Suspect Arrested", "url": LAPD},
  {"label": "CBS News Los Angeles (Dec. 15, 2026): 85-year-old Koreatown security guard dies after punch from 27-year-old man", "url": CBSLA},
  {"label": "MyNewsLA (Dec. 15, 2026): 85-Year-Old Security Guard Dies 15 Days After Being Assaulted in Koreatown", "url": MNLA},
  {"label": "KTLA (Dec. 16, 2026): 85-year-old security guard dies after violent assault in Los Angeles", "url": KTLA},
  {"label": "The LA Local (Dec. 16, 2026): 85-year-old security guard dies after police say he was attacked at Koreatown shopping center", "url": LAL},
 ],
 "timeline": rows,
 "contacts": [
  {"id": "lapd-rhd", "org": "Los Angeles Police Department, Robbery-Homicide Division", "emails": [], "phones": [{"value": "213-382-9470", "role": "investigators (per LAPD release NR26329rc)", "source_url": LAPD, "checked": "2026-12-17"}, {"value": "1-877-527-3247", "role": "LAPD non-business hours (1-877-LAPD-24-7)", "source_url": LAPD, "checked": "2026-12-17"}, {"value": "1-800-222-8477", "role": "L.A. Regional Crime Stoppers (anonymous)", "source_url": LAPD, "checked": "2026-12-17"}], "web": "https://www.lapdonline.org/contact-us/", "form_only": False},
  {"id": "la-da", "org": "Los Angeles County District Attorney's Office", "emails": [], "phones": [{"value": "213-974-3512", "role": "main office", "source_url": "https://da.lacounty.gov/contact/email", "checked": "2026-12-17"}], "web": "https://da.lacounty.gov/contact/email", "form_only": False},
 ],
 "action": {"text": "Lawful civil action: write your U.S. Representative and Senators, and your California state legislators if you live in California, and ask what is being done to protect elderly workers and residents from violent attacks and how repeat disturbance calls are handled. Be polite and factual.",
            "links": [{"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
                      {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
                      {"label": "Find your California legislators (legislature.ca.gov)", "url": "https://findyourrep.legislature.ca.gov/"}]},
 "method": "Local first-found times come from Google News or the article pages, as noted per row. National outlets were checked with Google News site: searches (Koreatown security guard; \"Anthony Chapman\"; \"Hong Min\") for Nov. 27 to Dec. 17, 2026, and with general Google News searches on the case on Dec. 17, 2026. 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 15, 2026, the LAPD release and the first public coverage we found; the attack was Nov. 28. The accused is presumed innocent. No photos are used.",
 "related": ["dm-law"],
 "clauses": ["preamble", "am14", "am5-due", "am6"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ok", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found")
