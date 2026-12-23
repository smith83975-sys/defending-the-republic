"""Build the Braeden Harrison Jacob (Spring, TX) case file (idempotent).
Day 0 = 2026-12-07 (fatal wrong-way hit-and-run motorcycle crash, Spring Cypress Road).
32 tracked national outlets checked Dec. 23, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

KPRC_COVER = "https://www.click2houston.com/news/local/2026/12/23/court-records-detail-alleged-family-cover-up-following-deadly-spring-hit-and-run/"
KPRC_FIRST = "https://www.click2houston.com/news/local/2026/12/23/father-of-4-killed-in-spring-hit-and-run-driver-wanted-by-ice-two-others-accused-of-hiding-vehicle/"
FOX26 = "https://www.fox26houston.com/news/spring-texas-crash-braeden-jacob-arrests"
LEGAL_ADV = "https://www.thelegaladvocate.com/news/breaking/braeden-harrison-jacob-killed-hit-and-run-motorcycle-crash-spring-cypress-road"
PCT4_URL = "https://www.constablepct4.com/contact-us.html"
HCDA_URL = "https://dao.harriscountytx.gov/Contact-Us"

NOT_FOUND = 'Not found in Dec. 23, 2026 Google News site: searches ("Braeden Jacob" OR "David Vazquez Solis" OR "Rosalinda Benitez Vazquez" OR "Josephine Isabel Popoca") and extra domain cross-checks. Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "The Legal Advocate", "scope": "local", "first": "2026-12-09T00:00:00-06:00",
     "title": "Braeden Harrison Jacob dies in Spring hit-and-run motorcycle crash",
     "url": LEGAL_ADV, "days_after": 2, "how": "search index / article date (Dec. 9, 2026)"},
    {"outlet_id": None, "outlet": "KPRC 2 Click2Houston", "scope": "local", "first": "2026-12-23T06:40:00-06:00",
     "title": "Father of 4 killed in Spring hit-and-run; driver wanted by ICE, two others accused of hiding vehicle arrested",
     "url": KPRC_FIRST, "days_after": 16, "how": "Google News RSS pubDate (2026-12-23T12:40Z)"},
    {"outlet_id": None, "outlet": "KPRC 2 Click2Houston", "scope": "local", "first": "2026-12-23T15:36:00-06:00",
     "title": "Court records detail alleged family cover-up following deadly Spring hit-and-run",
     "url": KPRC_COVER, "days_after": 16, "how": "article page publish timestamp (Dec. 23, 2026, 3:36 p.m. CST)"},
    {"outlet_id": None, "outlet": "FOX 26 Houston", "scope": "local", "first": "2026-12-23T16:02:00-06:00",
     "title": "Mother, daughter arrested for fatal Spring hit-and-run; mother's husband still wanted",
     "url": FOX26, "days_after": 16, "how": "article page publish timestamp (Dec. 23, 2026, 4:02 p.m. CST)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national",
     "first": None, "title": "", "url": "", "days_after": None, "note": NOT_FOUND}
    for oid, name in NAT_LIST
]

entry = {
    "id": "braeden-jacob",
    "times": True,
    "share": "Braeden Harrison Jacob, 32, a father of four including a one-month-old baby, was killed Dec. 7, 2026, in a wrong-way hit-and-run motorcycle crash in Spring, TX. On Dec. 23, deputies arrested the wanted driver's wife and adult stepdaughter on felony tampering-with-evidence charges; court records allege they wore gloves to hide the car and the wife drove him to a bus stop to catch a bus to Mexico. Wanted suspect David Vazquez Solis, 33, is also wanted by ICE, per Constable Mark Herman. 0 of 32 tracked national outlets covered it.",
    "person": "Braeden Harrison Jacob",
    "late_after": 3,
    "score": False,
    "date": "2026-12-07",
    "title": "Wrong-Way Hit-and-Run, Alleged Family Cover-Up, Driver Wanted by ICE: Braeden Harrison Jacob",
    "hero": "On Dec. 7, 2026, shortly before 6 p.m., 32-year-old Braeden Harrison Jacob — a father of four, including a one-month-old baby — was struck and killed while riding his motorcycle in Spring, Texas, by a white 2009 Toyota Corolla traveling the wrong way on Spring Cypress Road. On Dec. 23, Harris County Precinct 4 Constable Mark Herman announced two felony arrests: Rosalinda Benitez Vazquez, 43 (wife of the wanted suspect), and Josephine Isabel Popoca, 26 (his adult stepdaughter), both charged with tampering with physical evidence. Court records allege they wore gloves to move and hide the damaged car at two locations, and that Vazquez told investigators she drove her husband to a bus stop so he could catch a bus to Mexico. The wanted driver, David Vazquez Solis, 33, faces a felony warrant for failure to stop and render aid causing death and is also wanted by U.S. Immigration and Customs Enforcement, according to Herman. All defendants are presumed innocent; charged, not convicted. Checked Dec. 23, 2026: 0 of 32 tracked national outlets found.",
    "summary": "Father of four Braeden Harrison Jacob, 32, was killed Dec. 7, 2026, in a Spring, TX wrong-way hit-and-run. Wanted driver David Vazquez Solis, 33 (also wanted by ICE, per Constable Mark Herman), remains at large; on Dec. 23, his wife and adult stepdaughter were arrested for felony tampering with physical evidence after allegedly wearing gloves to hide the car and helping him flee toward Mexico. 0 of 32 tracked national outlets found.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Fatal crash (KPRC 2 Click2Houston & FOX 26 Houston, Dec. 23, 2026, citing Harris County Precinct 4 Constable's Office and court records): Shortly before 6 p.m. on Dec. 7, 2026, 32-year-old Braeden Harrison Jacob was riding his motorcycle in the 4700 block of Spring Cypress Road (near Kuykendahl) when he encountered a wrong-way white 2009 Toyota Corolla. Surveillance video from a nearby Jack in the Box showed Jacob fall off his motorcycle before the sedan struck the bike and ran over him; the driver fled without rendering aid. Jacob was pronounced dead at HCA Houston Healthcare Northwest at 8:32 p.m. He leaves behind four children, including a one-month-old baby (children unnamed).",
            "url": KPRC_COVER,
        },
        {
            "label": "DOCUMENTED",
            "text": "Wanted suspect and ICE status (KPRC 2 Click2Houston & FOX 26 Houston, Dec. 23, 2026): Investigators used debris and Flock license plate readers to trace the Corolla. Harris County Precinct 4 Constable Mark Herman identified the wanted driver as David Vazquez Solis, 33 (captioned 'Solid' once by FOX 26), charged by felony warrant with failure to stop and render aid causing death. Herman stated Solis is also wanted by U.S. Immigration and Customs Enforcement (ICE), and said his office is working with the FBI and Homeland Security to locate him. No race, ethnicity, or nationality is stated here beyond the official report that Solis is wanted by ICE and his wife said he planned to take a bus to Mexico. Charged, not convicted.",
            "url": KPRC_COVER,
        },
        {
            "label": "DOCUMENTED",
            "text": "Alleged family cover-up arrests (KPRC 2 Click2Houston & FOX 26 Houston, Dec. 23, 2026, citing court records): On Dec. 23, Precinct 4 deputies arrested Rosalinda Benitez Vazquez, 43 (Solis's wife; spelled 'Vasquez' by FOX 26), and Josephine Isabel Popoca, 26 (his adult stepdaughter), charging both with felony tampering with physical evidence. Court records state Vazquez initially denied owning the Corolla when interviewed Dec. 8, then later admitted her husband used it, that she and Popoca wore gloves while moving it (captured one second apart with a Jeep on Flock cameras), first to a relative's home and then to the La Casita apartment complex on Sunnyside Street in Houston, where it was left with keys inside and the door open. Popoca admitted knowing about the crash, moving the car, and wearing gloves, per court documents. Charged, not convicted.",
            "url": KPRC_COVER,
        },
        {
            "label": "REPORTED",
            "text": "Bus stop to Mexico statement (KPRC 2 Click2Houston & FOX 26 Houston, Dec. 23, 2026, citing criminal complaints): Vazquez told investigators her husband had fled to Mexico and that she personally drove him to a bus stop so he could catch a bus to Mexico. At a Dec. 23 news conference, Constable Herman said authorities believe Solis 'is possibly still in our area,' and said if confirmed he left for Mexico, they will work to track him there.",
            "url": KPRC_COVER,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 23, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and found 0 of 32 national outlets covering the case (0 of 22 legacy national outlets). Not found is a data point, not proof, and says nothing about why.",
            "url": KPRC_COVER,
        },
    ],
    "developments": [
        {
            "date": "2026-12-07",
            "text": "DOCUMENTED: Braeden Harrison Jacob, 32, father of four (including a one-month-old baby), is struck and killed in a wrong-way hit-and-run motorcycle crash on Spring Cypress Road in Spring, TX. Pronounced dead at 8:32 p.m. (KPRC 2 Click2Houston; FOX 26 Houston)",
            "url": KPRC_COVER,
        },
        {
            "date": "2026-12-08",
            "text": "DOCUMENTED: Investigators interview the Corolla's registered owner, Rosalinda Benitez Vazquez, who initially denies owning or using the vehicle, per court records. (KPRC 2 Click2Houston)",
            "url": KPRC_COVER,
        },
        {
            "date": "2026-12-23",
            "text": "DOCUMENTED: Harris County Precinct 4 Constable Mark Herman announces felony tampering-with-evidence arrests of Rosalinda Benitez Vazquez, 43, and Josephine Isabel Popoca, 26, and releases the identity and felony warrant for wanted driver David Vazquez Solis, 33 — reported wanted by ICE. Court records detail the alleged gloved vehicle concealment and Vazquez's statement that she drove Solis to a bus stop for Mexico. (KPRC 2 Click2Houston; FOX 26 Houston)",
            "url": KPRC_COVER,
        },
    ],
    "commentary": [
        {"label": "KPRC 2 Click2Houston (Dec. 23, 2026): Court records detail alleged family cover-up following deadly Spring hit-and-run", "url": KPRC_COVER},
        {"label": "KPRC 2 Click2Houston (Dec. 23, 2026): Father of 4 killed in Spring hit-and-run; driver wanted by ICE", "url": KPRC_FIRST},
        {"label": "FOX 26 Houston (Dec. 23, 2026): Mother, daughter arrested for fatal Spring hit-and-run; mother's husband still wanted", "url": FOX26},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "hc-pct4",
            "org": "Harris County Precinct 4 Constable's Office",
            "emails": [],
            "phones": [
                {"value": "281-376-3472", "role": "non-emergency dispatch", "source_url": PCT4_URL, "checked": "2026-12-23"},
                {"value": "832-927-6205", "role": "administration office", "source_url": PCT4_URL, "checked": "2026-12-23"},
            ],
            "urls": [{"label": "Official website (6831 Cypresswood Dr., Spring, TX 77379)", "url": PCT4_URL}],
        },
        {
            "id": "hc-da",
            "org": "Harris County District Attorney's Office",
            "emails": ["da@dao.hctx.net"],
            "phones": [{"value": "713-274-5800", "role": "main office", "source_url": HCDA_URL, "checked": "2026-12-23"}],
            "urls": [{"label": "Official website (1201 Franklin, Suite 600, Houston, TX)", "url": HCDA_URL}],
        },
    ],
    "action": {
        "text": "Anyone with lawful information on the whereabouts of wanted suspect David Vazquez Solis should contact Harris County Precinct 4 Constable's Office (281-376-3472) or local law enforcement — do not approach him. Citizens may also submit Texas Public Information Act requests or contact local representatives regarding hit-and-run enforcement, ICE detainer coordination, and felony tampering prosecution. All defendants are presumed innocent unless proven guilty. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Harris County Precinct 4 Constable's Office", "url": PCT4_URL},
            {"label": "Harris County District Attorney's Office", "url": HCDA_URL},
        ],
    },
    "method": "Day 0 = Dec. 7, 2026 (fatal crash). Local first-found times come from article publish timestamps and Google News RSS pubDate. All 32 tracked national outlets (34 domains) were checked Dec. 23, 2026 via Google News RSS (0 errors) plus extra domain cross-checks. Not found is a data point, not proof, and says nothing about why. No minor names or photos. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED braeden-jacob")
else:
    cs["cases"].append(entry)
    print("APPENDED braeden-jacob")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
