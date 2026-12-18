"""Build the Eugene Wong & Suzanne "Sue" Brown (Haight-Ashbury, San Francisco) case study and merge it into data/case_studies.json (other cases kept).
Facts come from the San Francisco District Attorney's Office Dec. 16, 2026 charging release (primary) and local/national outlets (ABC7 San Francisco, NBC Bay Area, The San Francisco Standard, San Francisco Chronicle, KTVU, CBS News Bay Area, ABC News, USA Today), each with a URL.
National first-found dates: Google News site: searches (data/raw/wong_brown_gnews.json, scripts/wong_brown_gn_fetch.py) run Dec. 18, 2026.
CBS News: the only cbsnews.com item found is a CBS News Bay Area local-station video page, so it is listed as local, not as national CBS News.
Race/ethnicity: neither the SF DA release nor the local outlets cited state the race of the victims or the accused; race is not stated here.
No photos: no family-released or official photo was provided to this site; initials shown. No booking photo."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-12-11T00:00:00-05:00").date()  # Attack date (Friday, Dec. 11, 2026, ~5:18 p.m. PT)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

SFDA = "https://sfdistrictattorney.org/man-charged-with-murder-attempted-murder-and-arson-following-deadly-incident-in-haight-ashbury-neighborhood/"
ABC7_1 = "https://abc7news.com/post/4-hurt-house-fire-police-shooting-san-franciscos-upper-haight-neighborhood-officials-say/20150499/"
ABC7_REC = "https://abc7news.com/post/suspect-san-francisco-haight-ashbury-bible-study-killings-has-history-death-threats-court-records-show/20173757/"
CBSBA = "https://www.cbsnews.com/sanfrancisco/video/san-francisco-bible-study-turns-deadly-after-altercation-fire-set-inside-building/"
SFCHRON = "https://www.sfchronicle.com/sf/article/haight-double-homicide-arrest-22581334.php"
KTVU = "https://www.ktvu.com/news/2-victims-killed-sf-haight-ashbury-home-during-bible-study-remembered-giving-people-2nd-chances"
SFSTD = "https://sfstandard.com/2026/12/16/navy-vet-charged-murdering-2-haight-ashbury-bible-study/"
SFGATE = "https://www.sfgate.com/bayarea/article/suspect-sf-hostage-standoff-22584699.php"
NBCBA = "https://www.nbcbayarea.com/news/local/man-charged-deadly-attack-arson-san-francisco/4192189/"
ABC_NAT = "https://abcnews.com/US/murder-charges-brought-man-allegedly-killed-2-san/story?id=139007065"
USAT = "https://www.usatoday.com/story/news/crime/2026/12/17/san-francisco-bible-study-attack/93281190007/"

LOCAL = [
    ("ABC7 San Francisco (KGO)", "2026-12-12T02:47:21-05:00", "Woman killed, 3 injured in San Francisco Haight-Ashbury hostage situation, house fire; suspect shot by police", ABC7_1, "Google News time (Dec. 12, 2:47 a.m. EST)"),
    ("CBS News Bay Area (local station)", "2026-12-13T23:44:00-05:00", "San Francisco bible study turns deadly after altercation, fire set inside building", CBSBA, "Google News time (Dec. 13, 11:44 p.m. EST)"),
    ("San Francisco Chronicle", "2026-12-15T00:21:40-05:00", "Navy veteran arrested in Haight-Ashbury killings had troubling past, records show", SFCHRON, "Google News time (Dec. 15, 12:21 a.m. EST)"),
    ("KTVU FOX 2 (Bay Area)", "2026-12-16T08:40:41-05:00", "Victims killed at Haight-Ashbury home during Bible study gave second chances", KTVU, "Google News time (Dec. 16, 8:40 a.m. EST)"),
    ("The San Francisco Standard", "2026-12-16T15:40:24-05:00", "Navy vet charged with murdering 2 at Bible study in Haight-Ashbury", SFSTD, "Google News time (Dec. 16, 3:40 p.m. EST; 12:40 p.m. PST)"),
    ("SFGATE", "2026-12-16T17:16:09-05:00", "New details emerge on suspect in deadly SF Bible study hostage standoff", SFGATE, "Google News time (Dec. 16, 5:16 p.m. EST)"),
    ("NBC Bay Area (local station)", "2026-12-16T20:08:28-05:00", "Attorney for suspect in deadly SF Bible study attack to seek mental evaluation", NBCBA, "Google News time (Dec. 16, 8:08 p.m. EST; updated Dec. 17)"),
]
LOCAL.sort(key=lambda x: x[1])

NAT_FOUND = {
    "abc": ("2026-12-17T15:35:41-05:00", "Murder charges brought against man who allegedly killed 2 at San Francisco Bible study", ABC_NAT, "Google News time (Dec. 17, 3:35 p.m. EST)"),
    "usatoday": ("2026-12-17T15:59:00-05:00", "Man shot by police after killing 2 at San Francisco Bible study, DA says", USAT, "article & Google News time (Dec. 17, 3:59 p.m. EST)"),
}

NOTE = (
    'Not found in Google News site: searches ("Ronald Lafaye" OR "Eugene Wong" OR "Haight-Ashbury" "Bible study") '
    "for Dec. 10 to Dec. 18, 2026. Search indexes miss articles; this records what we could find and says nothing about why."
)
CBS_NOTE = NOTE + " The only cbsnews.com item found is a CBS News Bay Area local-station video page, listed above as local."
NBC_NOTE = NOTE + " NBC Bay Area (local station) is listed above as local."

rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in NAT_FOUND:
        t, ti, u, h = NAT_FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=CBS_NOTE if oid == "cbs" else NBC_NOTE if oid == "nbc" else NOTE))

case = {
    "id": "wong-brown",
    "times": True,
    "share": 'Eugene Wong, 71, and Suzanne "Sue" Brown, 73, were killed during a weekly Bible study at Wong\'s San Francisco home on Dec. 11, 2026; the accused had prior felony death-threat convictions and an FBI prison-threat investigation. Only 2 of 32 tracked national outlets covered it (6 days later). See who covered it:',
    "person": "Eugene Wong & Sue Brown",
    "late_after": 3,
    "score": False,
    "date": "2026-12-11",
    "title": "The Weekly Bible Study: Eugene Wong & Sue Brown",
    "hero": 'Eugene Wong, 71, and Suzanne "Sue" Brown, 73, longtime members of Vietnamese Alliance Church San Francisco who hosted a weekly Bible study at Wong\'s Haight-Ashbury apartment, were fatally attacked on Dec. 11, 2026; officers found the accused holding a knife to Wong\'s sister\'s throat while a fire burned inside. Court records show the accused had felony death-threat convictions dating to 2004, including against a former congresswoman\'s staff, and an FBI investigation into death threats mailed from prison.',
    "summary": 'On Friday, Dec. 11, 2026, around 5:18 p.m. PT, San Francisco police responded to an assault report at 142 Central Avenue in Haight-Ashbury, where Eugene Wong, 71, Suzanne Elizabeth "Sue" Brown, 73, and Wong\'s sister Sylvia Wong had gathered for their weekly Bible study. Prosecutors say Ronald Joseph Lafaye, 64, fatally bludgeoned Eugene Wong, fatally stabbed Brown, set the apartment on fire, and held a knife to Sylvia Wong\'s throat until an officer shot and detained him. On Dec. 16, San Francisco District Attorney Brooke Jenkins charged Lafaye with two counts of murder with a multiple-murder special circumstance, attempted murder, and arson of an inhabited structure; he is presumed innocent. Court records reported by ABC7 San Francisco on Dec. 18 show felony death-threat convictions in 2004 (Sonoma County) and 2019 (against former U.S. Rep. Jackie Speier\'s San Mateo staff, resulting in a 28-month prison sentence), a 2018 federal indictment, and a 2022-2023 FBI investigation into threats he allegedly mailed from prison. Bay Area outlets covered the attack from Dec. 12; of the 32 tracked national outlets, only ABC News and USA Today turned up in our searches, both on Dec. 17 - six days after the killings.',
    "facts": [
        {"text": "Official account (San Francisco District Attorney charging release, Dec. 16, 2026): on Dec. 11, 2026, three individuals gathered for their weekly Bible study at 142 Central Avenue. Around 5:18 p.m., SFPD responded to a report of a male assaulting a female, saw Ronald Joseph Lafaye (64) throwing objects from a window and starting a fire inside, and after de-escalation failed entered to find him holding a knife to a female victim's throat. An officer shot Lafaye, who was detained. Officers found a second female victim unresponsive with severe head and neck injuries and a male victim in the kitchen with multiple severe injuries; both later died at the hospital. Lafaye is charged with two counts of murder (PC 187(a)) with a multiple-murder special circumstance and deadly-weapon allegations (knife and unknown blunt hard object), attempted murder (PC 664/187(a)), and arson of an inhabited structure (PC 451(b)). He is presumed innocent.", "url": SFDA, "label": "DOCUMENTED"},
        {"text": 'Victims: NBC Bay Area and The San Francisco Standard identified the two people killed as homeowner Eugene Wong, 71 (who died Dec. 12), and his friend Suzanne Elizabeth "Sue" Brown, 73 (who died Dec. 11). Both were longtime members of Vietnamese Alliance Church San Francisco who had led weekly Bible studies at Wong\'s home for years, according to Wong\'s daughter, Michelle Wong (ABC7 San Francisco). The surviving third victim is Eugene Wong\'s sister, Sylvia Wong, who has dementia and was cared for by her brother; she was hospitalized for smoke inhalation (The San Francisco Standard; ABC7 San Francisco).', "url": NBCBA, "label": "REPORTED"},
        {"text": 'Prior criminal record and prison threats: court records reviewed by ABC7 San Francisco show Lafaye was convicted in Sonoma County of felony death threats (2004) and misdemeanor obscene/threatening phone calls (2010), and in San Mateo County of felony death threats (2019) against staff of former U.S. Rep. Jackie Speier, receiving a 28-month state prison sentence (confirmed by San Mateo County DA Steve Wagstaffe). NBC Bay Area reports he was also federally indicted in 2018 for threats to federal officials, per the U.S. DOJ. ABC7 San Francisco further reports FBI investigation records from 2022-2023 alleging he mailed death threats from prison promising that after release he would go to a VA facility and "kill every last person in the building," counting down "two more years" and "one year to go."', "url": ABC7_REC, "label": "REPORTED"},
        {"text": "Post-release supervision: after leaving prison, Lafaye participated in the Harbor Light Treatment program in San Francisco. As of Sept. 2, 2026, records showed no issues with program staff, though a court had ordered him evaluated for mental health treatment and whether he needed a chaperone on passes to leave the facility (ABC7 San Francisco). Whether he was under active supervision or had a chaperone on Dec. 11 is UNPROVEN from public records cited so far.", "url": ABC7_REC, "label": "REPORTED"},
        {"text": "Manifesto: District Attorney Brooke Jenkins said investigators recovered a manifesto believed to be Lafaye's inside the home and that Brown appeared to be the focus of his animus; Jenkins did not release its contents (The San Francisco Standard; NBC Bay Area). What the manifesto says and whether the killings were premeditated remain under investigation (UNPROVEN).", "url": SFSTD, "label": "REPORTED"},
        {"text": "Court status & defense statement: Lafaye remained hospitalized with life-threatening injuries after the officer-involved shooting; his arraignment was continued on Dec. 17 until Monday, Dec. 21, 2026, with victims' family members attending via Zoom (NBC Bay Area). San Francisco Public Defender Diamond Ward said she plans to request a court-ordered mental health evaluation, noted his Navy service and history of mental health issues, and urged the public not to prejudge him. The DA's Office said it will move to detain him pending trial.", "url": NBCBA, "label": "REPORTED"},
        {"text": "Race or ethnicity: neither the San Francisco District Attorney's release nor the local outlets cited state the race of the victims or the accused, so race is not stated here. No photos are shown: no family-released or official photo was provided to this site, and no booking photo is used.", "url": SFDA, "label": "DOCUMENTED"},
        {"text": "Media record: Bay Area outlets (ABC7 San Francisco, CBS News Bay Area, San Francisco Chronicle, KTVU, The San Francisco Standard, SFGATE, NBC Bay Area) covered the killings from Dec. 12 through Dec. 18. Across the 32 tracked national outlets, Google News site: searches through the morning of Dec. 18 found only two stories - ABC News (Dec. 17, 3:35 p.m. EST) and USA Today (Dec. 17, 3:59 p.m. EST), both six days after the Dec. 11 attack and one day after the DA's press conference; 30 of 32 tracked national outlets had no story found. Why outlets covered it late or did not cover it: UNPROVEN; this records what we found and says nothing about intent.", "url": USAT, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2026-12-11", "text": 'About 5:18 p.m. PT: SFPD responds to 142 Central Ave. in Haight-Ashbury during a weekly Bible study; officers shoot and detain Ronald Joseph Lafaye, 64, after finding him holding a knife to Sylvia Wong\'s throat amid a fire. Suzanne "Sue" Brown, 73, dies at the hospital that night. (SF DA; The San Francisco Standard)', "url": SFDA},
        {"date": "2026-12-12", "text": "Eugene Wong, 71, dies at the hospital from his injuries. ABC7 San Francisco publishes the first local story we found (2:47 a.m. EST). (The San Francisco Standard; ABC7 San Francisco)", "url": ABC7_1},
        {"date": "2026-12-16", "text": "San Francisco DA Brooke Jenkins charges Lafaye with two counts of murder (multiple-murder special circumstance), attempted murder, and arson of an inhabited structure, moving to detain him pending trial; prosecutors confirm investigators found a manifesto at the scene. (SF DA; The San Francisco Standard)", "url": SFDA},
        {"date": "2026-12-17", "text": "Lafaye remains hospitalized; arraignment continued to Monday, Dec. 21. Public Defender Diamond Ward says she will request a mental health evaluation. ABC News (3:35 p.m. EST) and USA Today (3:59 p.m. EST) run the first national stories we found - six days after the attack. (NBC Bay Area; ABC News; USA Today)", "url": NBCBA},
        {"date": "2026-12-18", "text": "ABC7 San Francisco reports court and FBI records detailing Lafaye's 2004 and 2019 felony death-threat convictions (including against former U.S. Rep. Jackie Speier's staff), 28-month prison sentence, and 2022-2023 prison-mailed threats against a VA facility. (ABC7 San Francisco)", "url": ABC7_REC},
        {"date": "2026-12-21", "text": "Scheduled: continued arraignment hearing for Ronald Joseph Lafaye in San Francisco Superior Court. (NBC Bay Area)", "url": NBCBA},
    ],
    "commentary": [
        {"label": "San Francisco District Attorney (Dec. 16, 2026): Charging release (two counts of murder, attempted murder, arson)", "url": SFDA},
        {"label": "ABC7 San Francisco (Dec. 18, 2026): Suspect in deadly SF Bible study attack has history of death threats, court records show", "url": ABC7_REC},
        {"label": "NBC Bay Area (Dec. 17, 2026): Attorney for suspect in deadly SF Bible study attack to seek mental evaluation", "url": NBCBA},
        {"label": "The San Francisco Standard (Dec. 16, 2026): Navy vet charged with murdering 2 at Bible study in Haight-Ashbury", "url": SFSTD},
        {"label": "USA Today (Dec. 17, 2026): Man shot by police after killing 2 at San Francisco Bible study, DA says", "url": USAT},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "sfpd", "org": "San Francisco Police Department", "emails": [], "phones": [{"value": "415-553-0123", "role": "non-emergency", "source_url": "https://www.sanfranciscopolice.org/contact-and-directory", "checked": "2026-12-18"}, {"value": "415-575-4444", "role": "anonymous tip line", "source_url": SFDA, "checked": "2026-12-18"}], "web": "https://www.sanfranciscopolice.org/contact-and-directory", "form_only": False},
        {"id": "sf-da", "org": "San Francisco District Attorney's Office", "emails": [{"value": "districtattorney@sfgov.org", "role": "general office", "source_url": "https://sfdistrictattorney.org/contact/", "checked": "2026-12-18"}], "phones": [{"value": "628-652-4000", "role": "main office", "source_url": "https://sfdistrictattorney.org/contact/", "checked": "2026-12-18"}], "web": "https://sfdistrictattorney.org/contact/", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your California state legislators if you live in California, and ask how courts, prisons, and post-release treatment programs track and supervise repeat felony threat offenders after release. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Find your California legislators (legislature.ca.gov)", "url": "https://findyourrep.legislature.ca.gov/"},
        ],
    },
    "method": 'Local first-found times come from Google News RSS site: searches (data/raw/wong_brown_gnews.json). National outlets were checked with Google News site: searches ("Ronald Lafaye" OR "Eugene Wong" OR "Haight-Ashbury" "Bible study") for Dec. 10 to Dec. 18, 2026. \'Not found\' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 11, 2026, the date of the attack. The accused is presumed innocent. No photos are used. No Targets. Just Truth.',
    "related": ["dm-law"],
    "clauses": ["preamble", "am14", "am5-due", "am6"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("wong-brown ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found")
