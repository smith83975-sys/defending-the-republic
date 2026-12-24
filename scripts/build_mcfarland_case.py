"""Build the Antonio McFarland (Raleigh, NC) case file (idempotent).
Day 0 = 2026-12-20 (Antonio McFarland found dead near Lark Circle & Marsh Creek Road in northeast Raleigh).
32 tracked national outlets checked Dec. 24, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

WRAL_20 = "https://www.wral.com/news/local/death-investigation-raleigh-december-2026/"
NO_22 = "https://www.newsobserver.com/news/local/crime/article318681000.html"
WPTF_24 = "https://www.wptf.com/2026/12/24/20223/"
WRAL_24 = "https://www.wral.com/news/local/convicted-murderer-charged-killing-raleigh-man-stealing-iphone-december-2026/"
GOVINFO_12 = "https://www.govinfo.gov/app/details/USCOURTS-ca4-12-06530"
RPD_HOMICIDE = "https://raleighnc.gov/police/services/police-detective-division/homicide-unit"
WAKE_COURTS = "https://www.nccourts.gov/locations/wake-county/contact-directory"

NOT_FOUND = 'Not found in Dec. 24, 2026 Google News site: searches ("Derrick Quentin McFadden" OR "Derrick McFadden" "Antonio McFarland"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "WRAL", "scope": "local", "first": "2026-12-20T16:56:56-05:00",
     "title": "Death investigation underway in Raleigh",
     "url": WRAL_20, "days_after": 0, "how": "article publish timestamp (Dec. 20, 2026, 4:56 p.m. EST)"},
    {"outlet_id": None, "outlet": "The News & Observer / ABC11", "scope": "local", "first": "2026-12-22T08:04:00-05:00",
     "title": "Man found dead in Raleigh neighborhood after reported weekend party, gunfire",
     "url": NO_22, "days_after": 2, "how": "article publish timestamp (Dec. 22, 2026, 8:04 a.m. EST)"},
    {"outlet_id": None, "outlet": "WPTF FM 92.9 / AM 680", "scope": "local", "first": "2026-12-24T16:34:00-05:00",
     "title": "Convicted murderer charged with multiple felonies in Raleigh",
     "url": WPTF_24, "days_after": 4, "how": "article publish timestamp (Dec. 24, 2026, 4:34 p.m. EST)"},
    {"outlet_id": None, "outlet": "WRAL", "scope": "local", "first": "2026-12-24T17:15:31-05:00",
     "title": "Convicted murderer charged with killing man in Raleigh, stealing his iPhone",
     "url": WRAL_24, "days_after": 4, "how": "article publish timestamp (Dec. 24, 2026, 5:15 p.m. EST; updated 10:28 p.m.)"},
]

nat_tl = [{"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND} for oid, name in NAT_LIST]

entry = {
    "id": "antonio-mcfarland",
    "times": True,
    "share": "A man previously convicted of second-degree murder in Wake County, NC — Derrick Quentin McFadden, 40, released from prison in 2023 — was arrested Dec. 23, 2026 and charged with murdering Antonio McFarland, robbing him of an iPhone 17 and Samsung Galaxy S23 at gunpoint, possession of a firearm by a felon, and violating probation. 0 of 32 tracked national outlets covered it as of Dec. 24, 2026.",
    "person": "Antonio McFarland (victim); Derrick Quentin McFadden, 40 (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-20",
    "title": "Convicted Murderer Charged With Killing Man & Probation Violation: Raleigh, NC",
    "hero": "Antonio McFarland was found dead Sunday morning, Dec. 20, 2026, near Marsh Creek Road and Lark Circle in northeast Raleigh, North Carolina, after neighbors reported a weekend party and gunfire. On Wednesday, Dec. 23, police arrested Derrick Quentin McFadden, 40, charging him with murder, robbery with a dangerous weapon, possession of a firearm by a felon, and violating probation. Arrest warrants allege McFadden threatened McFarland with a firearm and stole an iPhone 17 and a Samsung Galaxy S23. According to WRAL and WPTF, McFadden was previously charged with first-degree murder in Wake County, pleaded guilty to lesser second-degree murder in 2009 (corroborated by a federal Fourth Circuit habeas record), and was released from prison in 2023. Checked Dec. 24, 2026: 0 of 32 tracked national outlets had any story indexed.",
    "summary": "Three years after leaving prison following a prior Wake County murder conviction, a 40-year-old man is charged with murder, armed robbery for two cellphones, firearm possession by a felon, and violating probation. Three local newsrooms covered the death investigation and arrest; 0 of 32 tracked national outlets covered it as of Dec. 24, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The killing & arrest (WRAL, Dec. 20 & Dec. 24; News & Observer / ABC11, Dec. 22; WPTF, Dec. 24, 2026): Antonio McFarland was found dead Sunday morning, Dec. 20, 2026 near Marsh Creek Road and Lark Circle (near New Hope Church Road) in northeast Raleigh. Derrick Quentin McFadden, 40, was arrested Wednesday, Dec. 23, 2026 and charged with murder, robbery with a dangerous weapon, possession of a firearm by a felon, and violating probation. These are allegations; the defendant is charged, not convicted.",
            "url": WRAL_24,
        },
        {
            "label": "REPORTED",
            "text": "Warrant allegations (WRAL & WPTF, Dec. 24, 2026): Arrest warrants allege McFadden threatened McFarland with a firearm and stole an iPhone 17 and a Samsung Galaxy S23 from him.",
            "url": WRAL_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prior murder case — federal court record (U.S. Court of Appeals for the Fourth Circuit, No. 12-6530 via GovInfo): Confirms appellate habeas corpus litigation titled 'Derrick McFadden v. State of North Carolina' (Derrick Q. McFadden, Appellant; State of North Carolina, Appellee).",
            "url": GOVINFO_12,
        },
        {
            "label": "REPORTED",
            "text": "Prior conviction & 2023 release — arithmetic note (WRAL & WPTF, Dec. 24, 2026): Both outlets report McFadden was originally charged with first-degree murder in Wake County, pleaded guilty to lesser second-degree murder in 2009, and was released in 2023 'after spending 22 years in prison.' Note: 2023 minus 2009 is 14 years; neither article explains whether the 22-year figure reflects pre-plea jail time / credit for time served since ~2001 or an error. Official NC Department of Adult Correction records were not directly accessible here; marked REPORTED pending primary verification.",
            "url": WPTF_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 24, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and 0 hits for 'Derrick Quentin McFadden' or 'Derrick McFadden' with 'Antonio McFarland'. Not found is a data point, not proof, and says nothing about why.",
            "url": WRAL_24,
        },
    ],
    "developments": [
        {
            "date": "2026-12-20",
            "text": "DOCUMENTED: Antonio McFarland is found dead Sunday morning near Marsh Creek Road and Lark Circle in northeast Raleigh; police open a death investigation. (WRAL)",
            "url": WRAL_20,
        },
        {
            "date": "2026-12-22",
            "text": "REPORTED: News & Observer / ABC11 reports neighbors heard a weekend party and gunfire near Lark Circle and Marsh Creek Road prior to the discovery of the body. (News & Observer / ABC11)",
            "url": NO_22,
        },
        {
            "date": "2026-12-23",
            "text": "DOCUMENTED: Raleigh police arrest Derrick Quentin McFadden, 40, on charges of murder, robbery with a dangerous weapon, possession of a firearm by a felon, and violating probation. (WRAL; WPTF, Dec. 24)",
            "url": WRAL_24,
        },
        {
            "date": "2026-12-24",
            "text": "REPORTED: WRAL and WPTF report McFadden's prior 2009 Wake County second-degree murder guilty plea, 2023 release, and warrant allegations involving an iPhone 17 and Samsung Galaxy S23. (WRAL; WPTF)",
            "url": WRAL_24,
        },
    ],
    "commentary": [
        {"label": "WRAL (Dec. 24, 2026): Convicted murderer charged with killing man in Raleigh, stealing his iPhone", "url": WRAL_24},
        {"label": "WPTF FM 92.9 / AM 680 (Dec. 24, 2026): Convicted murderer charged with multiple felonies in Raleigh", "url": WPTF_24},
        {"label": "The News & Observer / ABC11 (Dec. 22, 2026): Man found dead after reported weekend party, gunfire", "url": NO_22},
        {"label": "WRAL (Dec. 20, 2026): Initial death investigation near Marsh Creek Road", "url": WRAL_20},
        {"label": "U.S. Court of Appeals for the 4th Circuit via GovInfo: Derrick McFadden v. State of North Carolina (No. 12-6530)", "url": GOVINFO_12},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "rpd-homicide",
            "org": "Raleigh Police Department — Homicide Unit",
            "emails": [],
            "phones": [],
            "urls": [{"label": "RPD Homicide Unit page", "url": RPD_HOMICIDE}],
        },
        {
            "id": "wake-courts",
            "org": "Wake County Courthouse / Justice Center (Clerk of Superior Court)",
            "emails": [],
            "phones": [
                {"value": "919-792-4000", "role": "main / Clerk of Superior Court", "source_url": WAKE_COURTS, "checked": "2026-12-24"},
                {"value": "919-792-4300", "role": "Felonies — Superior Court", "source_url": WAKE_COURTS, "checked": "2026-12-24"},
            ],
            "urls": [{"label": "Wake County Contact Directory (NC Judicial Branch)", "url": WAKE_COURTS}],
        },
    ],
    "action": {
        "text": "North Carolina residents may submit courteous public-records requests under the North Carolina Public Records Law (N.C.G.S. Ch. 132) to the Wake County Clerk of Superior Court or NC Department of Adult Correction for McFadden's 2009 sentencing order, exact incarceration/credit-for-time-served dates, 2023 release terms, and active probation conditions. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Wake County Courts Contact Directory", "url": WAKE_COURTS},
            {"label": "Raleigh PD Homicide Unit", "url": RPD_HOMICIDE},
        ],
    },
    "method": "Day 0 = Dec. 20, 2026 (victim found dead). Arrest Dec. 23, 2026; reported Dec. 24, 2026. All 32 tracked national outlets (34 domains) were checked Dec. 24, 2026 via Google News RSS (0 errors, 0 hits). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED antonio-mcfarland")
else:
    cs["cases"].append(entry)
    print("APPENDED antonio-mcfarland")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
