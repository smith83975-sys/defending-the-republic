"""Build the Raleigh, NC / Alexander Paten Root case file (idempotent).
Day 0 = 2026-12-19 (fatal shooting of 41-year-old Shane Smith outside a Food Lion on Capital Boulevard in Raleigh, NC).
PRIVACY RULE: Never name or picture any minor (4-year-old child referred to by age only).
32 tracked national outlets checked Dec. 25, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found nationally."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

ABC11_23A = "https://abc11.com/post/nc-food-lion-shooting-former-sc-officer-charged-deadly-outside-raleigh/20188762/"
ABC11_23B = "https://abc11.com/post/alexander-root-defendant-claims-he-acted-defense-others-food-lion-shooting/20191519/"
WRAL_22 = "https://www.wral.com/news/local/former-south-carolina-deputy-charged-murder-capital-blvd-shooting-dec-2026/"
WSPA_22 = "https://www.wspa.com/news/local-news/greenville-county-deputy-involved-shooting-lawsuit/"
GREENVILLE_24 = "https://www.greenvilleonline.com/story/news/crime/2026/12/24/former-greenville-deputy-charged-with-murder-in-raleigh-shooting/93374594007/"
FOXCAR_24 = "https://www.foxcarolina.com/2026/12/24/former-greenville-co-deputy-held-without-bond-nc-murder-charge/"
LAWCRIME_24 = "https://lawandcrime.com/crime/ex-deputy-driving-by-food-lion-after-date-night-claims-man-started-to-tighten-his-grip-on-4-year-old-before-blasting-him-in-the-head-4-seconds-later-prosecutors/"
WAKE_DIR = "https://www.nccourts.gov/locations/wake-county/contact-directory"
RPD_DIR = "https://raleighnc.gov/police/services/police-districts-divisions-and-contacts"
GCSO_DIR = "https://gcso.org/contact-us/"

NOT_FOUND = 'Not found in Dec. 25, 2026 Google News site: searches ("Alexander Root" OR "Alexander Paten Root") ("Raleigh" OR "Food Lion" OR "Shane Smith" OR "Greenville"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "WRAL-TV (Raleigh)", "scope": "local", "first": "2026-12-22T22:47:00-05:00",
     "title": "Former South Carolina deputy charged with murder in Raleigh shooting",
     "url": WRAL_22, "days_after": 3, "how": "article publish timestamp (Dec. 22, 2026, 10:47 p.m. EST; updated Dec. 23, 11:05 p.m. EST)"},
    {"outlet_id": None, "outlet": "WSPA 7News (Greenville, SC)", "scope": "local", "first": "2026-12-22T22:29:00-05:00",
     "title": "Wrongful death lawsuit over Greenville County deputy-involved shooting moves to federal court",
     "url": WSPA_22, "days_after": 3, "how": "article publish timestamp (Dec. 22, 2026, 10:29 p.m. EST)"},
    {"outlet_id": None, "outlet": "ABC11 / WTVD (Raleigh-Durham)", "scope": "local", "first": "2026-12-23T04:29:00-05:00",
     "title": "Former SC deputy charged in deadly shooting outside Raleigh Food Lion",
     "url": ABC11_23A, "days_after": 4, "how": "article publish timestamp (Dec. 23, 2026, 4:29 a.m. EST)"},
    {"outlet_id": None, "outlet": "ABC11 / WTVD (Raleigh-Durham)", "scope": "local", "first": "2026-12-23T23:45:00-05:00",
     "title": "Defendant claims he acted in defense of others in Food Lion shooting",
     "url": ABC11_23B, "days_after": 4, "how": "article publish timestamp (Dec. 23, 2026, 11:45 p.m. EST)"},
    {"outlet_id": None, "outlet": "FOX Carolina (Greenville, SC)", "scope": "local", "first": "2026-12-24T10:15:00-05:00",
     "title": "Former Greenville Co. deputy held without bond on NC murder charge",
     "url": FOXCAR_24, "days_after": 5, "how": "article publish timestamp (Dec. 24, 2026, 10:15 a.m. EST)"},
    {"outlet_id": None, "outlet": "Law & Crime (specialty legal site)", "scope": "local", "first": "2026-12-24T17:27:00-05:00",
     "title": "Ex-deputy driving by Food Lion after date night claims man started to tighten grip on 4-year-old before shooting",
     "url": LAWCRIME_24, "days_after": 5, "how": "article publish timestamp (Dec. 24, 2026, 5:27 p.m. EST); not one of 32 tracked national outlets"},
    {"outlet_id": None, "outlet": "The Greenville News", "scope": "local", "first": "2026-12-24T18:17:00-05:00",
     "title": "Ex-Greenville deputy involved in 2024 shooting charged with murder",
     "url": GREENVILLE_24, "days_after": 5, "how": "article update timestamp (Dec. 24, 2026, 6:17 p.m. EST)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
     "days_after": None, "how": NOT_FOUND}
    for oid, name in NAT_LIST
]

entry = {
    "id": "alexander-root",
    "times": True,
    "share": "Former Greenville County, SC sheriff's deputy Alexander Paten Root, 25, is held without bond on a murder charge in the Dec. 19, 2026 shooting of Shane Smith, 41, outside a Raleigh Food Lion — prosecutors say he fired 4 seconds after drawing, while his attorney claims defense of a woman and 4-year-old child. He was previously cleared internally in a fatal 2024 deputy shooting whose wrongful-death lawsuit moved to federal court the same week. 0 of 32 tracked national outlets covered it as of Dec. 25, 2026.",
    "person": "Shane Smith, 41 (victim); Alexander Paten Root, 25 (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-19",
    "title": "Former Deputy Cleared in 2024 Shooting Charged with Murder Outside Raleigh Food Lion",
    "hero": "Around 9:07 p.m. on Saturday, Dec. 19, 2026, 41-year-old Shane Smith was shot and killed outside a Food Lion grocery store at 4510 Capital Blvd. in Raleigh, NC. Raleigh police say 25-year-old Alexander Paten Root — a former Greenville County, SC sheriff's deputy (Oct. 2023–Apr. 2026), former Clinton, SC police officer, former Vermont officer, and Army veteran — did not know Smith. Prosecutors told Wake County court Dec. 23 that video captured Root getting out of his vehicle, commanding Smith at gunpoint to let go of a 4-year-old child (name withheld), and firing a fatal shot to the head about four seconds later; Root's attorney argued defense of others, saying Smith was tightening his grip on the child's throat. Root is held without bond on an unassigned murder charge (next court date Jan. 13, 2027). The same week, a federal wrongful-death lawsuit naming Root over a fatal Dec. 28, 2024 Greenville County mental-health shooting moved to U.S. District Court. Checked Dec. 25, 2026: 0 of 32 tracked national outlets covered the case.",
    "summary": "A former South Carolina deputy cleared internally after firing 16–17 rounds during a 2024 mental-health call (discrepancy across cited outlets) was charged with murder Dec. 22 in a separate fatal shooting outside a Raleigh, NC Food Lion. Prosecutors cite video showing four seconds from command to gunshot; defense counsel asserts lawful defense of a 4-year-old child. Local NC/SC stations reported both cases; 0 of 32 tracked national outlets carried a story as of Dec. 25, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The Raleigh shooting and murder charge (ABC11 & WRAL, Dec. 22–23; FOX Carolina, Dec. 24, 2026): Around 9:07 p.m. Saturday, Dec. 19, 2026, Raleigh police responded to a shooting outside the Food Lion at 4510 Capital Blvd. Shane Smith, 41, died at the scene. Police say Alexander Paten Root, 25, and Smith did not know each other. Root was booked into the Wake County Detention Center Tuesday, Dec. 22, on an unassigned murder charge (prosecutors have not yet decided first- vs. second-degree murder) and denied bond Wednesday, Dec. 23. Next court appearance: Jan. 13, 2027. Note minor custody-timing discrepancy across reports: WRAL reports police took Root into custody Saturday night and charged him Tuesday; FOX Carolina says he surrendered at the scene and was detained; ABC11's Dec. 23 court report says he remained at the scene and later turned himself in Tuesday when formally charged. Root is charged, not convicted.",
            "url": ABC11_23B,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prosecutors' courtroom account (ABC11 & WRAL, Dec. 23, 2026): Prosecutors said Smith was in an altercation with another individual in the presence of a 4-year-old child (name withheld), possibly tied to a custody dispute. On video, prosecutors said Root drove by, exited his vehicle, ordered Smith at gunpoint to let go of the child, and fired about four seconds later, striking Smith in the head.",
            "url": ABC11_23B,
        },
        {
            "label": "REPORTED",
            "text": "Defense account — defense of others (ABC11 & WRAL, Dec. 23, 2026): Defense attorney Seth Blum argued Root was returning from a date night with his wife, saw an assault involving a woman and child, told Smith to let go, tried to pull him off, and fired only after Smith allegedly tightened his grip on the child's throat. Blum cited eyewitness accounts and Root's background (Army combat engineer, former Vermont officer, South Carolina deputy/officer). Whether deadly force was justified has not been adjudicated.",
            "url": WRAL_22,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prior 2024 Greenville County fatal shooting & internal clearance (ABC11, Dec. 23; FOX Carolina & Greenville News, Dec. 24; WSPA, Dec. 22, 2026): The Greenville County Sheriff's Office confirmed Root served as a deputy from October 2023 until resigning in April 2026, after which he worked for the Clinton Police Department. On Dec. 28, 2024, deputies responded to a Travelers Rest home after Robyn Mason called 911 seeking help for her husband, Joseph Dominic Mason, 66, during a mental-health crisis (armed and intoxicated, per reporting). GCSO's internal review cleared Root in February 2025. Note minor round-count discrepancy across sources: ABC11 quotes Robyn Mason saying 16 bullets were fired (3 hitting her husband); WRAL and FOX Carolina, citing the wrongful-death lawsuit, report 17 rounds.",
            "url": FOXCAR_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "Wrongful-death lawsuit removed to federal court (WSPA 7News, Dec. 22, 2026): In October 2026, Robyn Mason filed a wrongful-death lawsuit against Greenville County, GCSO, Sheriff Hobart Lewis, and Root alleging excessive force/negligence. In documents filed Dec. 4, 2026 and reported Dec. 22, defendants requested removal to the U.S. District Court for South Carolina citing federal civil rights claims.",
            "url": WSPA_22,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 25, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published a story on Alexander Root or the Raleigh Food Lion shooting. Coverage came from local North Carolina and South Carolina outlets plus specialty legal site Law & Crime. Absence from Google News is a data point, not proof, and does not establish why an outlet did not publish. No race, ethnicity, or nationality was stated in the cited reports, so none is stated here. No Targets. Just Truth.",
            "url": WRAL_22,
        },
    ],
    "developments": [
        {
            "date": "2024-12-28",
            "text": "DOCUMENTED: Then-Greenville County deputy Alexander Root fatally shoots Joseph Dominic Mason, 66, during a mental-health 911 response in Travelers Rest, SC. (ABC11; FOX Carolina; WSPA)",
            "url": FOXCAR_24,
        },
        {
            "date": "2025-02-01",
            "text": "DOCUMENTED: Greenville County Sheriff's Office internal review clears Root of wrongdoing (exact day in February 2025 not stated in FOX Carolina summary). (FOX Carolina)",
            "url": FOXCAR_24,
        },
        {
            "date": "2026-04-01",
            "text": "DOCUMENTED: Root resigns from Greenville County Sheriff's Office (exact day in April 2026 not stated) and later joins Clinton Police Department. (FOX Carolina)",
            "url": FOXCAR_24,
        },
        {
            "date": "2026-12-04",
            "text": "DOCUMENTED: Defendants move to remove Robyn Mason's October 2026 wrongful-death lawsuit to the U.S. District Court for South Carolina. (WSPA 7News, reported Dec. 22)",
            "url": WSPA_22,
        },
        {
            "date": "2026-12-19",
            "text": "DOCUMENTED: Shane Smith, 41, is fatally shot outside the Food Lion at 4510 Capital Blvd., Raleigh, NC, around 9:07 p.m. (WRAL; ABC11; FOX Carolina)",
            "url": ABC11_23A,
        },
        {
            "date": "2026-12-22",
            "text": "DOCUMENTED: Root booked into Wake County Detention Center on an unassigned murder charge; WSPA reports removal of the 2024 SC wrongful-death lawsuit to federal court. (WRAL; FOX Carolina; WSPA)",
            "url": WRAL_22,
        },
        {
            "date": "2026-12-23",
            "text": "DOCUMENTED: Wake County judge denies bond after competing accounts (prosecutors cite 4-second interval on video; defense counsel Seth Blum asserts defense of a woman and 4-year-old child). (ABC11; WRAL)",
            "url": ABC11_23B,
        },
        {
            "date": "2027-01-13",
            "text": "Scheduled: next court appearance in Wake County court. (ABC11; FOX Carolina)",
            "url": FOXCAR_24,
        },
    ],
    "commentary": [
        {"label": "ABC11 / WTVD (Dec. 23, 2026): Defendant claims defense of others in Food Lion shooting", "url": ABC11_23B},
        {"label": "ABC11 / WTVD (Dec. 23, 2026): Former SC deputy charged in deadly Raleigh Food Lion shooting", "url": ABC11_23A},
        {"label": "WRAL-TV (Dec. 22–23, 2026): Former South Carolina deputy charged with murder, held without bond", "url": WRAL_22},
        {"label": "FOX Carolina (Dec. 24, 2026): Former Greenville Co. deputy held without bond on NC murder charge", "url": FOXCAR_24},
        {"label": "WSPA 7News (Dec. 22, 2026): Greenville County wrongful death lawsuit moves to federal court", "url": WSPA_22},
        {"label": "The Greenville News (Dec. 24, 2026): Ex-Greenville deputy involved in 2024 shooting charged with murder", "url": GREENVILLE_24},
        {"label": "Law & Crime (Dec. 24, 2026): Courtroom report on Food Lion shooting and defense claim", "url": LAWCRIME_24},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "wake-da",
            "org": "Wake County District Attorney's Office",
            "emails": [],
            "phones": [
                {"value": "919-792-5000", "role": "District Attorney main line", "source_url": WAKE_DIR, "checked": "2026-12-25"},
                {"value": "919-792-4000", "role": "Wake County Justice Center / Clerk of Superior Court", "source_url": WAKE_DIR, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Wake County Contact Directory (NC Judicial Branch)", "url": WAKE_DIR}],
        },
        {
            "id": "raleigh-pd",
            "org": "Raleigh Police Department",
            "emails": [],
            "phones": [],
            "urls": [{"label": "Official Police Districts, Divisions & Contacts", "url": RPD_DIR}],
        },
        {
            "id": "greenville-so",
            "org": "Greenville County Sheriff's Office (SC)",
            "emails": [],
            "phones": [
                {"value": "864-271-5210", "role": "non-emergency", "source_url": GCSO_DIR, "checked": "2026-12-25"},
                {"value": "864-467-5300", "role": "front desk (4 McGee St., Greenville, SC 29601)", "source_url": GCSO_DIR, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Official Contact Us page", "url": GCSO_DIR}],
        },
    ],
    "action": {
        "text": "North Carolina residents may request releasable incident records under the North Carolina Public Records Law (N.C.G.S. Ch. 132) or follow Wake County court dockets ahead of the Jan. 13, 2027 hearing. South Carolina residents may request public records on the 2025 internal review under the S.C. Freedom of Information Act (S.C. Code § 30-4-10 et seq.). Never contact witnesses, victims' families, or minors. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Wake County Contact Directory (NC Judicial Branch)", "url": WAKE_DIR},
            {"label": "Raleigh Police Department — Contacts", "url": RPD_DIR},
            {"label": "Greenville County Sheriff's Office — Contact Us", "url": GCSO_DIR},
        ],
    },
    "method": "Day 0 = Dec. 19, 2026 (fatal Food Lion shooting in Raleigh, NC). Charges filed Dec. 22; bond hearing Dec. 23, 2026. All 32 tracked national outlets (34 domains) were checked Dec. 25, 2026 via Google News RSS (0 errors, 0 hits). Not found is a data point, not proof, and says nothing about why. Minor's name strictly withheld per site policy. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED alexander-root")
else:
    cs["cases"].append(entry)
    print("APPENDED alexander-root")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
