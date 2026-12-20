"""Build the Conroy High Bear Jr. (Sioux Falls, SD) case study and merge it into data/case_studies.json (other cases kept).
Facts come from Sioux Falls Police Department statements, Minnehaha County coroner findings, and Minnehaha County court records as reported by four local outlets (KELOLAND News, Dakota News Now, Sioux Falls Live, and the Sioux Falls Argus Leader), each with a URL.
National first-found dates: Google News site: searches (data/raw/highbear_gnews.json, scripts/highbear_gn_fetch.py) run Dec. 20, 2026.
Race/ethnicity: none of the four local sources cited state the race, ethnicity, or nationality of anyone involved, so none is stated here.
Minors: none named or pictured (the accused is 18, a legal adult; the victim was 27; the October stabbing victims were 33 and 38).
No photos: no family-released photo was provided to this site; initials shown."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-12-15T00:00:00-05:00").date()  # Killing (Tuesday, Dec. 15, 2026, ~12:30 a.m. CST)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

KELO_OCT = "https://www.keloland.com/news/local-news/18-year-old-arrested-for-thursday-stabbing-on-8th-street/"
SFLIVE_OCT = "https://www.siouxfallslive.com/news/sioux-falls/18-year-old-arrested-in-thursday-double-stabbing-near-downtown-sioux-falls"
KELO_DEC18 = "https://www.keloland.com/news/local-news/court-docs-sf-homicide-victim-suspect-tied-to-gang/"
DAKOTA_DEC18 = "https://www.dakotanewsnow.com/2026/12/18/man-27-killed-sioux-falls-stabbing-18-year-old-arrested-murder-charge/"
SFLIVE_DEC18 = "https://www.siouxfallslive.com/news/sioux-falls/while-on-1-000-bond-sioux-falls-man-charged-with-murder"
ARGUS_DEC18 = "https://www.argusleader.com/story/news/crime/non-emergency/2026/12/18/stabbing-dominic-redowl-sioux-falls/93296355007/"

LOCAL = [
    ("KELOLAND News", "2026-12-18T11:14:58-05:00", "Tuesday homicide suspect bonded out of jail in November (followed by: Court docs: SF homicide victim, suspect tied to gang)", KELO_DEC18, "Google News time (Dec. 18, 11:14 a.m. EST); court-docs story published 7:23 p.m. EST"),
    ("Dakota News Now", "2026-12-18T11:55:00-05:00", "Man, 27, killed in Sioux Falls stabbing, 18-year-old arrested on murder charge", DAKOTA_DEC18, "article publish time (Dec. 18, 11:55 a.m. EST; updated 6:19 p.m. EST)"),
    ("Sioux Falls Live", "2026-12-18T12:33:00-05:00", "While on $1,000 bond, Sioux Falls man charged with murder", SFLIVE_DEC18, "article publish time (Dec. 18, 11:33 a.m. CST / 12:33 p.m. EST)"),
    ("Sioux Falls Argus Leader", "2026-12-18T21:59:00-05:00", "Suspect in October stabbing arrested again for December Sioux Falls homicide", ARGUS_DEC18, "article update time (Dec. 18, 8:59 p.m. CST / 9:59 p.m. EST)"),
]

NAT_FOUND = {}

NOTE = (
    'Not found in Google News site: searches ("Conroy High Bear" OR "Dominic Red Owl") for Dec. 14 to Dec. 20, 2026. '
    "Search indexes miss articles; this records what we could find and says nothing about why."
)

rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in NAT_FOUND:
        t, ti, u, h = NAT_FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))

case = {
    "id": "conroy-high-bear",
    "times": True,
    "share": "Conroy High Bear Jr., 27, was fatally stabbed in Sioux Falls, South Dakota on Dec. 15, 2026. The 18-year-old charged with second-degree murder had bonded out of jail on $1,000 bond 22 days earlier after being arrested for allegedly stabbing two adults in October. 0 of %d tracked national outlets covered it. See the record:" % len(NAT),
    "person": "Conroy High Bear Jr.",
    "late_after": 3,
    "score": False,
    "date": "2026-12-15",
    "title": "Out on $1,000 Bond After a Double Stabbing: Conroy High Bear Jr.",
    "hero": "Conroy High Bear Jr., 27, of Sioux Falls, South Dakota, was found dead with multiple stab wounds in the road in a west Sioux Falls neighborhood early on Dec. 15, 2026. On Dec. 17, police arrested Dominic Red Owl, 18, on a warrant for second-degree murder and three counts of first-degree manslaughter. Minnehaha County court records show Red Owl had been arrested Oct. 29, 2026 on two Class 3 felony counts of aggravated assault for allegedly stabbing two adults, and had walked out of jail 22 days before the killing after paying a $1,000 bond on Nov. 23.",
    "summary": "Around 12:30 a.m. CST on Tuesday, Dec. 15, 2026, Sioux Falls police and emergency responders were called to the 6700 block of West 14th Place near South Newton Place in west Sioux Falls for a report of a bleeding man in the road. Officers found Conroy High Bear Jr., 27, dead at the scene with multiple stab wounds; an autopsy determined his death was a homicide caused by bleeding from a stab wound to the neck. Police said an altercation started inside a nearby residence and continued outside. Court documents cited by KELOLAND News say Dominic Red Owl, 18, lived at the residence with his mother, that the three had been drinking together, that a knife recovered at the scene carried Red Owl's DNA, and that court papers noted gang ties to the Gangster Disciples for both the victim and the suspect. Red Owl was arrested Thursday, Dec. 17 on a warrant and booked into the Minnehaha County Jail on charges including second-degree murder, three counts of first-degree manslaughter, three counts of aggravated assault, three counts of simple assault, and possession or consumption of alcohol by a minor (Red Owl is 18, below the legal drinking age of 21). At his initial court appearance on Dec. 18, a judge set bond at $250,000. Court records show that at the time of the Dec. 15 killing, Red Owl was free on a $1,000 bond paid Nov. 23, 2026 in a separate case in which he was arrested Oct. 29 and pleaded not guilty to two Class 3 felony counts of aggravated assault for allegedly stabbing a 33-year-old and a 38-year-old outside the Bishop Dudley Hospitality House near 8th Street and Indiana Avenue. Red Owl is charged, not convicted, and presumed innocent unless proven guilty. Four local South Dakota outlets covered the case; across all tracked national outlets, Google News site: searches found zero stories.",
    "facts": [
        {"text": "Killing (Sioux Falls Police Department Sgt. Cole German and Minnehaha County coroner, as reported by Sioux Falls Live, Dakota News Now, and KELOLAND News): around 12:30 a.m. CST on Tuesday, Dec. 15, 2026, officers responding to the 6700 block of West 14th Place near South Newton Place found Conroy High Bear Jr., 27, of Sioux Falls, lying in the road with multiple stab wounds. He was pronounced dead at the scene; an autopsy ruled his death a homicide caused by bleeding from a stab wound to the neck.", "url": KELO_DEC18, "label": "DOCUMENTED"},
        {"text": "Arrest and murder charges (SFPD and Minnehaha County Jail records, as reported by Sioux Falls Live and Dakota News Now): on Dec. 17, 2026, authorities arrested Dominic Red Owl, 18, of Sioux Falls, on a warrant. He was booked into the Minnehaha County Jail on charges of second-degree murder (a Class B felony carrying a mandatory life sentence upon conviction), three counts of first-degree manslaughter, three counts of aggravated assault, three counts of simple assault, and possession or consumption of alcohol by a minor. On Dec. 18, a judge set bond at $250,000. Red Owl is charged, not convicted, and presumed innocent.", "url": SFLIVE_DEC18, "label": "DOCUMENTED"},
        {"text": "Prior October double stabbing and $1,000 bond release (Minnehaha County court records, as reported by Sioux Falls Live and KELOLAND News): on Oct. 29, 2026, Sioux Falls police arrested Red Owl on two Class 3 felony counts of aggravated assault (each carrying up to 15 years in prison) for allegedly stabbing a 33-year-old and a 38-year-old near 8th Street and Indiana Avenue outside the Bishop Dudley Hospitality House; both victims had non-life-threatening injuries. Red Owl pleaded not guilty. Court records show his bond in that case was set at $1,000, which was paid Nov. 23, 2026 — 22 days before High Bear's death.", "url": SFLIVE_DEC18, "label": "DOCUMENTED"},
        {"text": "Court-filing details on the Dec. 15 altercation (Minnehaha County court documents cited by KELOLAND News): court papers say Red Owl lived at the scene with his mother, that the three had been drinking together, that Red Owl's mother told investigators her son accused High Bear of trying to be intimate with her (which she said did not happen), that a knife found at the scene had Red Owl's DNA on it, and that both men had ties to the Gangster Disciples gang.", "url": KELO_DEC18, "label": "REPORTED"},
        {"text": "Unanswered questions on the record: published reports do not name the judge who set the $1,000 bond in the October double-stabbing case, nor do they state what bond amount prosecutors requested or what factors the court weighed. Whether any official erred in setting the $1,000 bond is UNPROVEN; this site states only what court records and police releases show.", "url": SFLIVE_DEC18, "label": "UNPROVEN"},
        {"text": "Race, ethnicity, or nationality: none of the four local sources cited state the race, ethnicity, or nationality of anyone involved, so none is stated here. No minor is named or pictured (Red Owl is 18, a legal adult). No photos are shown: no family-released photo was provided to this site; initials are displayed.", "url": DAKOTA_DEC18, "label": "DOCUMENTED"},
        {"text": "Media record: four local South Dakota outlets (KELOLAND News, Dakota News Now, Sioux Falls Live, and the Sioux Falls Argus Leader) reported the Dec. 15 killing, the Dec. 17 arrest, and the Nov. 23 $1,000 bond release from the October double stabbing. Across all %d tracked national outlets, Google News site: searches from Dec. 14 through Dec. 20, 2026 found zero stories. Why national outlets did not cover the case: UNPROVEN; this records what we found and says nothing about intent." % len(NAT), "url": SFLIVE_DEC18, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2026-10-29", "text": "DOCUMENTED: Sioux Falls police respond around 11:15 a.m. to 8th Street and Indiana Avenue after a 33-year-old and a 38-year-old are stabbed outside the Bishop Dudley Hospitality House with non-life-threatening injuries; police arrest Dominic Red Owl, 18, about 4:30 p.m. on two Class 3 felony counts of aggravated assault. He later pleads not guilty. (Sioux Falls Live; KELOLAND News)", "url": SFLIVE_OCT},
        {"date": "2026-11-23", "text": "DOCUMENTED: Minnehaha County court records show Dominic Red Owl's $1,000 bond in the October double-stabbing case is paid and he is released from the Minnehaha County Jail. (Sioux Falls Live; KELOLAND News)", "url": SFLIVE_DEC18},
        {"date": "2026-12-15", "text": "DOCUMENTED: Around 12:30 a.m. CST, Sioux Falls police find Conroy High Bear Jr., 27, dead in the road in the 6700 block of West 14th Place with multiple stab wounds; an autopsy rules the death a homicide from a stab wound to the neck. (Dakota News Now; KELOLAND News)", "url": DAKOTA_DEC18},
        {"date": "2026-12-17", "text": "DOCUMENTED: Authorities arrest Dominic Red Owl, 18, on a warrant and lodge him at the Minnehaha County Jail on second-degree murder, three counts of first-degree manslaughter, three counts of aggravated assault, three counts of simple assault, and alcohol possession/consumption by a minor. (Sioux Falls Live; Dakota News Now)", "url": SFLIVE_DEC18},
        {"date": "2026-12-18", "text": "DOCUMENTED: Sioux Falls police announce the arrest; Red Owl appears in court and a judge sets bond at $250,000 in the homicide case. KELOLAND News, Dakota News Now, Sioux Falls Live, and the Sioux Falls Argus Leader report the arrest and the prior $1,000 bond release. Zero of %d tracked national outlets had covered the case as of Dec. 20. (KELOLAND News; Sioux Falls Live; Argus Leader)" % len(NAT), "url": KELO_DEC18},
    ],
    "commentary": [
        {"label": "Sioux Falls Live (Dec. 18, 2026): While on $1,000 bond, Sioux Falls man charged with murder", "url": SFLIVE_DEC18},
        {"label": "KELOLAND News (Dec. 18, 2026): Court docs: SF homicide victim, suspect tied to gang", "url": KELO_DEC18},
        {"label": "Dakota News Now (Dec. 18, 2026): Man, 27, killed in Sioux Falls stabbing, 18-year-old arrested on murder charge", "url": DAKOTA_DEC18},
        {"label": "Sioux Falls Argus Leader (Dec. 18, 2026): Suspect in October stabbing arrested again for December Sioux Falls homicide", "url": ARGUS_DEC18},
        {"label": "Sioux Falls Live (Oct. 30, 2026): 18-year-old arrested in Thursday double stabbing near downtown Sioux Falls", "url": SFLIVE_OCT},
        {"label": "KELOLAND News (Oct. 30, 2026): 18-year-old arrested for Thursday stabbing on 8th Street", "url": KELO_OCT},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "sioux-falls-pd", "org": "Sioux Falls Police Department", "emails": [], "phones": [{"value": "605-367-7000", "role": "non-emergency / urgent requests", "source_url": "https://www.siouxfalls.gov/health-safety/police/police-information/law-enforcement-center", "checked": "2026-12-20"}], "web": "https://www.siouxfalls.gov/health-safety/police/police-information/law-enforcement-center", "form_only": False},
        {"id": "minnehaha-sa", "org": "Minnehaha County State's Attorney's Office", "emails": [], "phones": [{"value": "605-367-4226", "role": "main office", "source_url": "https://www.minnehahacounty.gov/dept/sa/faqs/faqs.php", "checked": "2026-12-20"}], "web": "https://www.minnehahacounty.gov/dept/sa/faqs/faqs.php", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your South Dakota state legislators if you live in South Dakota, and ask how South Dakota courts set pretrial bond when a defendant is charged with two Class 3 felony counts of aggravated assault involving a stabbing. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Find My Legislators (sdlegislature.gov)", "url": "https://sdlegislature.gov/legislators/find"},
        ],
    },
    "method": 'Local first-found times come from article publish/update timestamps and Google News RSS times (data/raw/highbear_gnews.json). National outlets were checked with Google News site: searches ("Conroy High Bear" OR "Dominic Red Owl") for Dec. 14 to Dec. 20, 2026. \'Not found\' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 15, 2026, the date of the killing. The accused is charged, not convicted, and presumed innocent unless proven guilty. No photos are used, and no minor is named or pictured. No Targets. Just Truth.',
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("conroy-high-bear ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
