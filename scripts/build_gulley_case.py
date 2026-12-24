"""Build the Heaven Gulley (Oakland / Fruitvale, CA) case file (idempotent).
Day 0 = 2026-11-20 (alleged shooting of a woman near 31st Ave. & International Blvd., Oakland, CA).
Charged Dec. 18, 2026 while free on own recognizance in FOUR separate felony cases over DA objection.
32 tracked national outlets checked Dec. 24, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

DA_URL = "https://da.alamedacountyca.gov/alameda-county-district-attorney-announces-felony-charges-in-shooting-and-related-stolen-vehicle-cases-in-oakland/"
PATCH_URL = "https://patch.com/california/alameda/woman-released-over-das-objections-now-charged-east-bay-shooting"
SFGATE_URL = "https://www.sfgate.com/news/bayarea/article/oakland-woman-faces-attempted-murder-charge-in-22590010.php"
HOOD_URL = "https://hoodline.com/2026/12/fruitvale-shooting-suspect-was-free-on-own-recognizance-in-four-felony-cases/"
TBS_URL = "https://www.berkeleyscanner.com/2023/10/09/uc-berkeley-crime/uc-berkeley-armed-robberies-trio-charged/"
OPD_URL = "https://www.oaklandca.gov/Public-Safety-Streets/Report-a-Crime/Report-a-Crime-in-Person-or-Phone"
DA_CONTACT = "https://da.alamedacountyca.gov/"

NOT_FOUND = 'Not found in Dec. 24, 2026 Google News site: searches ("Heaven Gulley"). Not found is a data point, not proof, and says nothing about why.'

NAT_LIST = [
    ("nypost","New York Post"),("fox","Fox News"),("cbs","CBS News"),("nyt","The New York Times"),
    ("usatoday","USA Today"),("abc","ABC News"),("newsweek","Newsweek"),("dailywire","The Daily Wire"),
    ("nbc","NBC News"),("washtimes","The Washington Times"),("guardian","The Guardian (US edition)"),("cnn","CNN"),
    ("breitbart","Breitbart News"),("ap","Associated Press"),("reuters","Reuters"),("msnow","MS NOW (formerly MSNBC)"),
    ("npr","NPR"),("pbs","PBS NewsHour"),("wsj","The Wall Street Journal"),("wapo","The Washington Post"),
    ("latimes","Los Angeles Times"),("politico","POLITICO"),("thehill","The Hill"),("axios","Axios"),
    ("bloomberg","Bloomberg"),("examiner","Washington Examiner"),("dailycaller","Daily Caller"),("newsmax","Newsmax"),
    ("epoch","The Epoch Times"),("huffpost","HuffPost"),("time","TIME"),("bi","Business Insider"),
]

local_tl = [
    {"outlet_id": None, "outlet": "Alameda County District Attorney's Office", "scope": "local", "first": "2026-12-18T12:00:00-08:00",
     "title": "Alameda County District Attorney Announces Felony Charges in Shooting and Related Stolen Vehicle Cases in Oakland",
     "url": DA_URL, "days_after": 28, "how": "official DA press release dated Dec. 18, 2026"},
    {"outlet_id": None, "outlet": "Alameda, CA Patch", "scope": "local", "first": "2026-12-18T13:34:00-08:00",
     "title": "Woman Released Over DA Objections In Hit-And-Run Rampage Now Charged In East Bay Shooting",
     "url": PATCH_URL, "days_after": 28, "how": "article publish timestamp (Dec. 18, 2026, 1:34 p.m. PT)"},
    {"outlet_id": None, "outlet": "SFGATE", "scope": "local", "first": "2026-12-19T21:04:00-08:00",
     "title": "Oakland: Woman Faces Attempted Murder Charge In Shooting",
     "url": SFGATE_URL, "days_after": 29, "how": "Google News RSS pubDate (2026-12-20T05:04Z)"},
    {"outlet_id": None, "outlet": "Hoodline", "scope": "local", "first": "2026-12-20T11:31:00-08:00",
     "title": "Fruitvale Shooting Suspect Was Free on Own Recognizance in Four Felony Cases",
     "url": HOOD_URL, "days_after": 30, "how": "Google News RSS pubDate (2026-12-20T19:31Z)"},
]

nat_tl = [{"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND} for oid, name in NAT_LIST]

entry = {
    "id": "heaven-gulley",
    "times": True,
    "share": "Heaven Gulley, 23, was charged Dec. 18, 2026 in Oakland, CA with attempted murder, shooting from a motor vehicle, felon with a firearm, assault on a firefighter, and stolen-vehicle offenses after allegedly shooting a woman Nov. 20. Per the Alameda County DA, she was out on her own recognizance in FOUR separate felony cases over prosecutors' objection. 0 of 32 tracked national outlets covered it as of Dec. 24, 2026.",
    "person": "Heaven Gulley (accused; victim unnamed in public releases)",
    "late_after": 3,
    "score": False,
    "date": "2026-11-20",
    "title": "Free on Own Recognizance in Four Felony Cases, Charged with Attempted Murder: Oakland, CA",
    "hero": "On Nov. 20, 2026, around 5:00 p.m., Oakland police found a woman suffering from a gunshot wound near 31st Avenue and International Boulevard in the Fruitvale neighborhood; she was taken to a hospital. On Dec. 18, 2026, Alameda County District Attorney Ursula Jones Dickson announced felony charges against Heaven Gulley, 23, including attempted murder, shooting from a motor vehicle, assault with a semi-automatic handgun, possession of a firearm by a felon, assault on a firefighter, and possession of a stolen car. According to the DA's official release, at the time of the shooting Gulley had been released on her own recognizance by the court in FOUR separate felony cases — over the objection of the district attorney's office. Charged, not convicted. Checked Dec. 24, 2026: 0 of 32 tracked national outlets found covering the case.",
    "summary": "An official Alameda County District Attorney press release (Dec. 18, 2026) documents that a 23-year-old defendant charged with attempted murder in a Nov. 20 Oakland shooting was free on her own recognizance in four separate felony cases over the DA's objection. Local outlets (Patch, SFGATE, Hoodline) reported it Dec. 18–20, while 0 of 32 tracked national outlets had any story indexed as of Dec. 24, 2026. The public record also does not show any national follow-up on the Dec. 22 scheduled arraignment in Department 112 of the Wiley W. Manuel Courthouse. Charged, not convicted.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Nov. 20, 2026 shooting (Alameda County DA release, Dec. 18, 2026): At approximately 5:00 p.m., Oakland Police Department officers responded near 31st Avenue and International Boulevard and found a female victim with a gunshot wound. She was transported to a local hospital for treatment.",
            "url": DA_URL,
        },
        {
            "label": "DOCUMENTED",
            "text": "Charges filed (Alameda County DA release, Dec. 18, 2026): Heaven Gulley, 23, is charged with multiple felonies, including attempted murder, shooting from a motor vehicle, assault with a semi-automatic handgun, possession of a firearm by a felon, assault on a firefighter, and possession of a stolen car. Charged, not convicted.",
            "url": DA_URL,
        },
        {
            "label": "DOCUMENTED",
            "text": "Four prior own-recognizance releases over DA objection (Alameda County DA release, Dec. 18, 2026): 'At the time of the shooting, the defendant had been released on her own recognizance by the court in four separate felony cases, over the objection of the district attorney's office.'",
            "url": DA_URL,
        },
        {
            "label": "REPORTED",
            "text": "Prior record (Alameda, CA Patch, Dec. 18, 2026; The Berkeley Scanner, Oct. 9, 2023): Patch reports Gulley had a 2022 vehicle-theft conviction and prior arrests involving robbery, ID theft, and gun possession, and was out on her own recognizance in a separate felony hit-and-run case alleging she rammed multiple vehicles including a police squad car. In October 2023, The Berkeley Scanner reported a trio robbery case near UC Berkeley involving stolen cellphones and firearms.",
            "url": PATCH_URL,
        },
        {
            "label": "UNPROVEN",
            "text": "Specific case numbers, individual judges who granted the four own-recognizance releases, the victim's current medical condition, and the outcome of the Dec. 22, 2026 scheduled arraignment in Department 112 of the Wiley W. Manuel Courthouse have not been published in the cited releases as of Dec. 24, 2026. No race, ethnicity, or nationality is stated here because cited primary/local reports do not report it as a relevant verified fact.",
            "url": DA_URL,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 24, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and 0 hits for 'Heaven Gulley'. Not found is a data point, not proof, and says nothing about why.",
            "url": DA_URL,
        },
    ],
    "developments": [
        {
            "date": "2026-11-20",
            "text": "DOCUMENTED: Woman found shot near 31st Avenue and International Boulevard in Oakland's Fruitvale neighborhood at ~5:00 p.m. and hospitalized. (Alameda County DA)",
            "url": DA_URL,
        },
        {
            "date": "2026-12-18",
            "text": "DOCUMENTED: Alameda County DA Ursula Jones Dickson announces felony charges against Heaven Gulley, 23, including attempted murder, noting she was out on own recognizance in four separate felony cases over the DA's objection. Patch Alameda publishes the same day. (Alameda County DA; Patch)",
            "url": DA_URL,
        },
        {
            "date": "2026-12-19",
            "text": "REPORTED: SFGATE publishes report on the attempted murder charge (Dec. 19 PT / Dec. 20 UTC); Hoodline publishes follow-up Dec. 20. (SFGATE; Hoodline)",
            "url": SFGATE_URL,
        },
        {
            "date": "2026-12-22",
            "text": "Scheduled: arraignment in Department 112, Alameda County Superior Court, Wiley W. Manuel Courthouse, Oakland. Public outcome not yet indexed as of Dec. 24, 2026. (Alameda County DA)",
            "url": DA_URL,
        },
    ],
    "commentary": [
        {"label": "Alameda County DA (Dec. 18, 2026): Felony charges announced in Oakland shooting & stolen vehicle cases", "url": DA_URL},
        {"label": "Patch Alameda (Dec. 18, 2026): Woman released over DA objections now charged in East Bay shooting", "url": PATCH_URL},
        {"label": "SFGATE (Dec. 19, 2026): Oakland woman faces attempted murder charge in shooting", "url": SFGATE_URL},
        {"label": "Hoodline (Dec. 20, 2026): Fruitvale shooting suspect free on OR in four felony cases", "url": HOOD_URL},
        {"label": "The Berkeley Scanner (Oct. 9, 2023): Prior UC Berkeley robbery series reporting", "url": TBS_URL},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "alameda-da",
            "org": "Alameda County District Attorney's Office",
            "emails": [{"value": "damedia@acgov.org", "role": "media inquiries", "source_url": DA_URL, "checked": "2026-12-24"},
                       {"value": "alcoda@acgov.org", "role": "general office", "source_url": DA_URL, "checked": "2026-12-24"}],
            "phones": [{"value": "510-272-6222", "role": "main office", "source_url": DA_URL, "checked": "2026-12-24"}],
            "urls": [{"label": "Official website (1225 Fallon St., Suite 900, Oakland, CA 94612)", "url": DA_CONTACT}],
        },
        {
            "id": "oakland-pd",
            "org": "Oakland Police Department",
            "emails": [],
            "phones": [],
            "urls": [{"label": "Official contact & reporting page", "url": OPD_URL}],
        },
    ],
    "action": {
        "text": "Alameda County residents may lawfully request public court dockets and pretrial release orders for the four prior felony cases and the Dec. 22 arraignment via Alameda County Superior Court, or submit courteous inquiries to the District Attorney's Office regarding pretrial detention policies. All defendants are presumed innocent unless proven guilty. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Alameda County District Attorney's Office", "url": DA_CONTACT},
            {"label": "Oakland Police Department — Official Contact", "url": OPD_URL},
        ],
    },
    "method": "Day 0 = Nov. 20, 2026 (shooting). Charges announced Dec. 18, 2026. All 32 tracked national outlets (34 domains) were checked Dec. 24, 2026 via Google News RSS (0 errors, 0 hits). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No minors named. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED heaven-gulley")
else:
    cs["cases"].append(entry)
    print("APPENDED heaven-gulley")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
