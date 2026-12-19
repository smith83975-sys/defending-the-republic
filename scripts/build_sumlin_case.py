"""Build the Duran Wayne Sumlin (Oakland, Alameda County, CA) case study and merge it into data/case_studies.json (other cases kept).
Facts come from the Alameda County District Attorney's Office press release (Dec. 18, 2026) and Bay Area local outlets (The Mercury News, East Bay Times, SFGATE, San Francisco Chronicle, OaklandFeed), each with a URL.
National first-found dates: Google News site: searches (data/raw/sumlin_gnews.json, scripts/sumlin_gn_fetch.py) run Dec. 19, 2026.
Race/ethnicity: none of the official or local sources cited state the race or ethnicity of the victim or the accused, so race is not stated here.
Minors: none involved.
No photos: no family-released or official photo was provided to this site; initials shown. No booking photo."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-11-05T00:00:00-08:00").date()  # Attack date (Thursday, Nov. 5, 2026, ~11:09 p.m. PST)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

DA_URL = "https://da.alamedacountyca.gov/oakland-man-charged-in-connection-with-fatal-stabbing-in-oakland/"
MERC_NOV = "https://www.mercurynews.com/2026/11/06/oakland-stabbing-leaves-man-in-critical-condition/"
MERC_DEC = "https://www.mercurynews.com/2026/12/18/murder-charge-filed-against-ex-convict-in-oakland-stabbing-death/"
SFCHRON = "https://www.sfchronicle.com/bayarea/article/oakland-man-charged-with-murder-fatal-stabbing-22588399.php"
SFGATE = "https://www.sfgate.com/news/bayarea/article/oakland-50-year-old-is-charged-with-fatally-22588622.php"
OAKFEED = "https://oaklandfeed.com/man-charged-with-murder-in-oakland-stabbing-das-office-says/"

LOCAL = [
    ("The Mercury News", "2026-11-06T08:02:00-08:00", "Oakland stabbing leaves man in critical condition", MERC_NOV, "article publish time (Nov. 6, 8:02 a.m. PST)"),
    ("Alameda County DA (official release)", "2026-12-18T13:37:00-08:00", "OAKLAND MAN CHARGED IN CONNECTION WITH FATAL STABBING IN OAKLAND", DA_URL, "DA press release date (Dec. 18, 2026)"),
    ("OaklandFeed", "2026-12-18T13:37:00-08:00", "Man Charged with Murder in Oakland Stabbing, DA's Office Says", OAKFEED, "article publish time (Dec. 18, 1:37 p.m. PST)"),
    ("East Bay Times", "2026-12-18T15:52:39-08:00", "Murder charge filed against ex-convict in Oakland stabbing death", MERC_DEC, "Google News date (Dec. 18, 3:52 p.m. PST)"),
    ("SFGATE", "2026-12-18T18:19:00-08:00", "Oakland: 50-Year-Old Is Charged With Fatally Stabbing Man In November", SFGATE, "Google News date (Dec. 18, 6:19 p.m. PST)"),
    ("San Francisco Chronicle", "2026-12-18T20:33:05-08:00", "East Bay man faces murder charge in fatal Oakland stabbing", SFCHRON, "Google News date (Dec. 18, 8:33 p.m. PST)"),
]

NAT_FOUND = {}

NOTE = (
    'Not found in Google News site: searches ("Duran Wayne Sumlin" OR "Duran Sumlin" OR ("Juan Barajas" Oakland) '
    'OR ("Croxton" "Piedmont" stabbing Oakland)) for Nov. 5 to Dec. 19, 2026. Search indexes miss articles; '
    "this records what we could find and says nothing about why."
)

rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in NAT_FOUND:
        t, ti, u, h = NAT_FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))

case = {
    "id": "duran-wayne-sumlin",
    "times": True,
    "share": "Duran Wayne Sumlin, 65, was fatally stabbed in Oakland, CA on Nov. 5, 2026. Prosecutors say the accused had been released on his own recognizance — over the DA's objection — in two felony cases and a parole case. 0 of 32 tracked national outlets covered it. See the record:",
    "person": "Duran Wayne Sumlin",
    "late_after": 3,
    "score": False,
    "date": "2026-11-05",
    "title": "Released Over the DA's Objection: Duran Wayne Sumlin",
    "hero": "Duran Wayne Sumlin, 65, was fatally stabbed near Croxton and Piedmont avenues in Oakland, California, on Nov. 5, 2026, and died after emergency surgery at Highland Hospital. On Dec. 18, 2026, the Alameda County District Attorney's Office charged Juan Barajas, 50, with murder with the use of a knife — stating that at the time of the killing, a court had released Barajas on his own recognizance over the DA's objection in two felony cases and the case for which he was on parole.",
    "summary": "Around 11:09 p.m. on Thursday, Nov. 5, 2026, Oakland Police Department officers responded to a stabbing near Croxton Avenue and Piedmont Avenue in Oakland, California, where they found Duran Wayne Sumlin, 65 — described by The Mercury News and East Bay Times as an unhoused man. Sumlin was taken to Highland Hospital, underwent emergency surgery, and later died from his injuries. On Friday, Dec. 18, 2026, Alameda County District Attorney Ursula Jones Dickson announced murder charges with the use of a knife against Juan Barajas, 50; he is presumed innocent. In its official press release, the DA's office stated that at the time of the Nov. 5 murder, Barajas had been released by the court on his own recognizance — over the objection of the District Attorney's office — in other criminal matters, including two felony cases and the case for which he was on parole. Barajas was scheduled for arraignment on Dec. 18 in Department 112 of the Wiley W. Manuel Courthouse; The San Francisco Chronicle reported he is held without bail at Santa Rita Jail with a plea hearing set for Jan. 11, 2027. Bay Area local outlets covered the stabbing and the Dec. 18 murder charge; across all 32 tracked national outlets, Google News site: searches found zero stories.",
    "facts": [
        {"text": "Attack and death (Alameda County District Attorney's Office press release, Dec. 18, 2026): on Thursday, Nov. 5, 2026, at approximately 11:09 p.m., Oakland Police Department officers responded to a report of a stabbing near Croxton Avenue and Piedmont Avenue in Oakland. Officers located Duran Wayne Sumlin, 65, who was transported to Highland Hospital, underwent emergency surgery, and later succumbed to his injuries. The Mercury News reported the stabbing on Nov. 6, 2026, and described Sumlin on Dec. 18 as an unhoused man.", "url": DA_URL, "label": "DOCUMENTED"},
        {"text": "Charges and court status (Alameda County DA press release, Dec. 18, 2026; San Francisco Chronicle; The Mercury News): on Dec. 18, 2026, Alameda County District Attorney Ursula Jones Dickson announced that Juan Barajas, 50, was charged with murder with the use of a knife and scheduled for arraignment that day in Department 112 of the Alameda County Superior Court, Wiley W. Manuel Courthouse in Oakland. The San Francisco Chronicle reported Barajas is held without bail at Santa Rita Jail with a plea hearing set for Jan. 11, 2027; The Mercury News reported no motive has been released. Barajas is presumed innocent.", "url": DA_URL, "label": "DOCUMENTED"},
        {"text": "Prior own-recognizance release over DA objection (Alameda County DA press release, Dec. 18, 2026): the District Attorney's office stated that at the time of the Nov. 5 murder, Barajas — over the objection of the District Attorney's office — had been released by the court on his own recognizance in other criminal matters, including two felony cases and the case for which he was on parole. Which judge ordered the release and the full prior court docket are not published in the press release or local articles cited (UNPROVEN).", "url": DA_URL, "label": "DOCUMENTED"},
        {"text": "Race or ethnicity: none of the official or local sources cited state the race or ethnicity of the victim or the accused, so race is not stated here. Minors: none involved. No photos are shown: no family-released or official photo was provided to this site, and no booking photo is used.", "url": DA_URL, "label": "DOCUMENTED"},
        {"text": "Media record: Bay Area local outlets (The Mercury News, East Bay Times, SFGATE, San Francisco Chronicle, and OaklandFeed) reported the Nov. 5 stabbing and/or the Dec. 18 murder charge and prior own-recognizance release over DA objection. Across all 32 tracked national outlets, Google News site: searches from Nov. 5 through Dec. 19, 2026 found zero stories (0 of 32). Why national outlets did not cover the case: UNPROVEN; this records what we found and says nothing about intent.", "url": MERC_DEC, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2026-11-05", "text": "At approximately 11:09 p.m., Oakland police respond to a stabbing near Croxton Avenue and Piedmont Avenue and find Duran Wayne Sumlin, 65; he is taken to Highland Hospital, undergoes emergency surgery, and later dies of his injuries. (Alameda County DA press release)", "url": DA_URL},
        {"date": "2026-11-06", "text": "The Mercury News publishes an initial local report on the Thursday night stabbing leaving a man in critical condition, with no arrests yet made. (The Mercury News)", "url": MERC_NOV},
        {"date": "2026-12-18", "text": "Alameda County DA Ursula Jones Dickson announces murder charges (with use of a knife) against Juan Barajas, 50, noting that at the time of the Nov. 5 killing a court had released Barajas on his own recognizance over the DA's objection in two felony cases and the case for which he was on parole. Arraignment is set for Dec. 18 in Dept. 112 (Wiley W. Manuel Courthouse); The San Francisco Chronicle reports he is held without bail at Santa Rita Jail with a plea hearing scheduled for Jan. 11, 2027. Zero of 32 tracked national outlets had covered the case as of Dec. 19. (Alameda County DA; San Francisco Chronicle; The Mercury News; SFGATE)", "url": DA_URL},
    ],
    "commentary": [
        {"label": "Alameda County District Attorney's Office (Dec. 18, 2026): Oakland Man Charged in Connection With Fatal Stabbing in Oakland", "url": DA_URL},
        {"label": "The Mercury News (Dec. 18, 2026): Murder charge filed against ex-convict in Oakland stabbing death", "url": MERC_DEC},
        {"label": "San Francisco Chronicle (Dec. 18, 2026): East Bay man faces murder charge in fatal Oakland stabbing", "url": SFCHRON},
        {"label": "SFGATE (Dec. 18, 2026): Oakland: 50-Year-Old Is Charged With Fatally Stabbing Man In November", "url": SFGATE},
        {"label": "OaklandFeed (Dec. 18, 2026): Man Charged with Murder in Oakland Stabbing, DA's Office Says", "url": OAKFEED},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "alameda-da", "org": "Alameda County District Attorney's Office", "emails": [{"value": "alcoda@acgov.org", "role": "general office", "source_url": DA_URL, "checked": "2026-12-19"}, {"value": "damedia@acgov.org", "role": "media inquiries", "source_url": DA_URL, "checked": "2026-12-19"}], "phones": [{"value": "510-272-6222", "role": "main office", "source_url": DA_URL, "checked": "2026-12-19"}], "web": DA_URL, "form_only": False},
        {"id": "oakland-pd", "org": "Oakland Police Department", "emails": [], "phones": [{"value": "510-777-3333", "role": "non-emergency (24/7)", "source_url": "https://www.oaklandca.gov/Public-Safety-Streets/Report-a-Crime/Report-a-Crime-in-Person-or-Phone", "checked": "2026-12-19"}], "web": "https://www.oaklandca.gov/Public-Safety-Streets/Report-a-Crime/Report-a-Crime-in-Person-or-Phone", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your California state legislators if you live in California, and ask how California pretrial own-recognizance release and parole-revocation rules apply when a defendant on parole with two pending felony cases is released over prosecutorial objection. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Find your California legislators (legislature.ca.gov)", "url": "https://findyourrep.legislature.ca.gov/"},
        ],
    },
    "method": 'Local first-found times come from official releases, article publish timestamps, and Google News RSS site: searches (data/raw/sumlin_gnews.json). National outlets were checked with Google News site: searches ("Duran Wayne Sumlin" OR "Duran Sumlin" OR ("Juan Barajas" Oakland) OR ("Croxton" "Piedmont" stabbing Oakland)) for Nov. 5 to Dec. 19, 2026. \'Not found\' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Nov. 5, 2026, the date of the stabbing. The accused is presumed innocent. No photos are used, and no minors are involved. No Targets. Just Truth.',
    "related": ["dm-law"],
    "clauses": ["preamble", "am14", "am5-due", "am6"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("duran-wayne-sumlin ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
