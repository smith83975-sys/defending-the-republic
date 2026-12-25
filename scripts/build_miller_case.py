"""Build the Sioux Falls, SD / Wayne Thomas Miller case file (idempotent).
Day 0 = 2026-12-16 (South Dakota News Watch investigation published Dec. 16, 2026; syndicated via Mitchell Republic Dec. 24, 2026).
PRIVACY RULE: Victim's name is withheld by South Dakota News Watch and withheld here.
32 tracked national outlets checked Dec. 25, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found nationally."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

SDNW_16 = "https://www.sdnewswatch.org/south-dakota-domestic-violence-cycle-of-abuse/"
KTIV_16 = "https://www.ktiv.com/2026/12/16/cycle-abuse-man-charged-with-37-domestic-violence-cases-repeatedly-set-free/"
KOTA_17 = "https://www.kotatv.com/2026/12/17/cycle-abuse/"
MITCHELL_24 = "https://www.mitchellrepublic.com/south-dakota-man-charged-with-37-domestic-violence-cases-continually-set-free"
MINNEHAHA_SA_URL = "https://www.minnehahacounty.gov/dept/sa/faqs/faqs.php"
SFPD_URL = "https://www.siouxfalls.gov/health-safety/police/police-information/law-enforcement-center"

NOT_FOUND = 'Not found in Dec. 25, 2026 Google News site: searches ("Wayne Thomas Miller" ("Sioux Falls" OR "Minnehaha" OR "domestic violence" OR "37")). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "South Dakota News Watch", "scope": "local", "first": "2026-12-16T05:03:24-05:00",
     "title": "The cycle of abuse",
     "url": SDNW_16, "days_after": 0, "how": "Google News RSS pubDate (2026-12-16 10:03:24 UTC / 5:03 a.m. ET); original investigative report"},
    {"outlet_id": None, "outlet": "KTIV (Sioux City, IA / Dakota News Now)", "scope": "local", "first": "2026-12-16T13:15:00-05:00",
     "title": "The cycle of abuse: Man charged with 37 domestic violence cases repeatedly set free",
     "url": KTIV_16, "days_after": 0, "how": "article publish timestamp (Dec. 16, 2026, 1:15 p.m. EST); syndication of SD News Watch"},
    {"outlet_id": None, "outlet": "KOTA Territory News (Rapid City, SD)", "scope": "local", "first": "2026-12-17T00:00:00-05:00",
     "title": "Investigation Examines Repeated Domestic Violence Cases",
     "url": KOTA_17, "days_after": 1, "how": "article date (Dec. 17, 2026); syndication of SD News Watch"},
    {"outlet_id": None, "outlet": "Mitchell Republic / Sioux Falls Live", "scope": "local", "first": "2026-12-24T09:09:00-05:00",
     "title": "South Dakota man charged with 37 domestic violence cases continually set free",
     "url": MITCHELL_24, "days_after": 8, "how": "article date (Dec. 24, 2026, 9:09 a.m. CST / 10:09 a.m. EST reported; Google News indexed 04:15 UTC)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
     "days_after": None, "how": NOT_FOUND}
    for oid, name in NAT_LIST
]

entry = {
    "id": "wayne-thomas-miller",
    "times": True,
    "share": "A South Dakota News Watch investigation (syndicated Dec. 24, 2026) documented 37 domestic violence-related criminal cases against Wayne Thomas Miller, 37, in Minnehaha County over eight years — the most of any defendant in recent state history — with 10 felonies dismissed in five years and 96% of his 480 jail days suspended. 0 of 32 tracked national outlets covered it as of Dec. 25, 2026.",
    "person": "Unnamed adult victim (name withheld by source); Wayne Thomas Miller, 37 (convicted on prior pleas; pending sentencing & new misdemeanor trial, charged not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-16",
    "title": "37 Domestic Violence Cases, 4% of Jail Time Served: Sioux Falls, SD",
    "hero": "A South Dakota News Watch review of more than 57,000 rows of state Unified Judicial System domestic-abuse charge data (2021–2025) and hundreds of pages of court records identified Wayne Thomas Miller, 37, of Sioux Falls as facing 37 domestic violence-related criminal cases in Minnehaha County over eight years — the most of any defendant in recent South Dakota history — all involving the same woman (name withheld). Over five years, prosecutors charged and dismissed 10 domestic violence felonies, including a felony strangulation charge. Across guilty pleas, judges sentenced Miller to 480 total jail days and suspended all but 20 days (4%), with zero court-ordered domestic violence intervention classes or evaluations. In November 2026 he pleaded guilty to a fifth felony protection-order violation (sentencing scheduled January 2027) and awaits a January 2027 jury trial on three misdemeanor simple assault charges filed after he allegedly punched the victim while out on bond. Checked Dec. 25, 2026: 0 of 32 tracked national outlets covered the investigation.",
    "summary": "Court records reviewed by South Dakota News Watch (published Dec. 16; syndicated by Mitchell Republic Dec. 24, 2026) show a Sioux Falls man accumulated 37 domestic violence-related cases over eight years, had 10 felonies dismissed in five years, and served just 20 of 480 sentenced jail days (4%). Only South Dakota and regional outlets reported the investigation; 0 of 32 tracked national outlets carried a report as of Dec. 25, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Scale of record from state court data (South Dakota News Watch, Dec. 16, 2026): Analyzing 57,000+ rows of South Dakota Unified Judicial System domestic-abuse charge data (Jan. 1, 2021 – Dec. 23, 2025) plus hundreds of pages of purchased court records, News Watch found Wayne Thomas Miller, 37, ranked #1 in the state with 25 individual cases inside that five-year window and 12 additional cases outside it — 37 domestic violence-related cases over eight years in Minnehaha County, all involving the same woman (name withheld).",
            "url": SDNW_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Dismissals, plea deals, and suspended sentences (South Dakota News Watch, Dec. 16, 2026): In the past five years, prosecutors charged and dismissed 10 domestic violence felonies against Miller, including a felony strangulation charge and an allegation that he head-butted the victim until she lost consciousness. Over eight years he pleaded guilty four times to misdemeanor no-contact order violations under plea deals dropping other pending cases (plus 2019 convictions for disorderly conduct and interfering with emergency communications). Judges sentenced him to 480 total jail days and suspended all but 20 days (4%) — his longest time ordered served was for a second DUI (120 days sentenced, 20 served). Zero judges ordered domestic violence intervention classes or evaluations. In four of 37 cases, judges ordered twice-daily breathalyzers as a bond condition; all four cases were dismissed, ending testing.",
            "url": SDNW_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Complicating court record involving the alleged victim (South Dakota News Watch, Dec. 16, 2026): Court files also show the alleged victim repeatedly wrote letters to judges blaming alcohol and requesting dismissal or leniency, and declined to cooperate with prosecution. Prosecutors charged her twice in 2021 with false reporting (one guilty plea, 30 days suspended; one dismissed), twice with obstructing law enforcement (one guilty plea; one plea to disorderly conduct; all suspended), and once with simple assault listing Miller as victim (90 days suspended). Chief Criminal Deputy State's Attorney Amy Folsom wrote in an email that such convictions 'do NOT mean subsequent allegations are untrue' but 'may be effectively used by the defense to challenge credibility and can significantly impact the State's ability to prove a case beyond a reasonable doubt.'",
            "url": SDNW_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Pending felony sentencing and 37th case (South Dakota News Watch & KTIV, Dec. 16, 2026): Miller pleaded guilty in November 2026 to a fifth felony violation of a protection order (sentencing set for January 2027). Prosecutors charged him with three new misdemeanor counts of simple assault for allegedly punching the victim while free on bond from the felony case — his 37th domestic violence case, with a jury trial set for January 2027. A judge raised Miller's bond to $5,000 cash. He remains in the Minnehaha County Jail awaiting sentencing and trial. On the new misdemeanor counts he is charged, not convicted.",
            "url": SDNW_16,
        },
        {
            "label": "REPORTED",
            "text": "Police and defendant statements (South Dakota News Watch, Dec. 16, 2026): Sioux Falls Police Detective Melinda Mitchell declined to discuss Miller specifically but said officers must take repeat calls seriously. Sioux Falls Police Labor Council's Logan Eilers called the suspended-sentence record 'insane.' In jail messages to News Watch, Miller said alcohol was involved in each alleged incident and that he hoped to enter addiction treatment. The Minnehaha County State's Attorney's Office declined to comment on Miller's open cases.",
            "url": SDNW_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 25, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published a report on the investigation. Coverage appeared in South Dakota News Watch (Dec. 16), KTIV / Dakota News Now (Dec. 16), KOTA Territory News (Dec. 17), Mitchell Republic / Sioux Falls Live (Dec. 24), and Rapid City Journal (Dec. 25). Absence from Google News is a data point, not proof, and does not establish why an outlet did not publish. No race, ethnicity, or nationality was stated in the cited reports, so none is stated here. No Targets. Just Truth.",
            "url": SDNW_16,
        },
    ],
    "developments": [
        {
            "date": "2019-01-01",
            "text": "DOCUMENTED: Court records show convictions for disorderly conduct and interfering with emergency communications in two domestic violence-related cases (exact month/day not specified in SD News Watch summary). (South Dakota News Watch)",
            "url": SDNW_16,
        },
        {
            "date": "2026-11-01",
            "text": "DOCUMENTED: Miller pleads guilty to a fifth felony violation of a protection order (exact day in November not specified in SD News Watch summary). Sentencing is set for January 2027. (South Dakota News Watch; KTIV)",
            "url": SDNW_16,
        },
        {
            "date": "2026-12-16",
            "text": "DOCUMENTED: South Dakota News Watch publishes its investigation documenting 37 domestic violence-related cases, 10 dismissed felonies in five years, and 20 of 480 jail days ordered served. Syndicated same day by KTIV / Dakota News Now and next day by KOTA Territory News. (South Dakota News Watch; KTIV; KOTA)",
            "url": SDNW_16,
        },
        {
            "date": "2026-12-24",
            "text": "REPORTED: Mitchell Republic / Sioux Falls Live republishes the investigation (Dec. 24, 2026). Tracked national outlet count remains 0 of 32. (Mitchell Republic)",
            "url": MITCHELL_24,
        },
        {
            "date": "2027-01-01",
            "text": "Scheduled: Sentencing on fifth felony protection-order violation and jury trial on three misdemeanor simple assault charges (37th DV case) are both reported as set for January 2027 (exact dates not specified in source). (South Dakota News Watch; KTIV)",
            "url": SDNW_16,
        },
    ],
    "commentary": [
        {"label": "South Dakota News Watch (Dec. 16, 2026): The cycle of abuse", "url": SDNW_16},
        {"label": "KTIV / Dakota News Now (Dec. 16, 2026): Man charged with 37 domestic violence cases repeatedly set free", "url": KTIV_16},
        {"label": "KOTA Territory News (Dec. 17, 2026): Investigation Examines Repeated Domestic Violence Cases", "url": KOTA_17},
        {"label": "Mitchell Republic / Sioux Falls Live (Dec. 24, 2026): South Dakota man charged with 37 domestic violence cases continually set free", "url": MITCHELL_24},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "minnehaha-sa",
            "org": "Minnehaha County State's Attorney's Office",
            "emails": [],
            "phones": [
                {"value": "605-367-4226", "role": "main office (Mon–Fri 8 a.m.–5 p.m. CT)", "source_url": MINNEHAHA_SA_URL, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Official State's Attorney FAQs & Info", "url": MINNEHAHA_SA_URL}],
        },
        {
            "id": "sfpd",
            "org": "Sioux Falls Police Department (Law Enforcement Center)",
            "emails": [],
            "phones": [
                {"value": "605-367-7000", "role": "urgent / non-emergency", "source_url": SFPD_URL, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Official Police Law Enforcement Center", "url": SFPD_URL}],
        },
    ],
    "action": {
        "text": "South Dakota residents may submit courteous open-records requests under SDCL Chapter 1-27 to the South Dakota Unified Judicial System or Minnehaha County for aggregate domestic-violence dismissal, suspended-sentence, and bond-violation data, and contact state legislators regarding repeat-offender evaluation and sentencing policies. Never contact alleged victims, witnesses, or private individuals. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Minnehaha County State's Attorney", "url": MINNEHAHA_SA_URL},
            {"label": "Sioux Falls Police Department", "url": SFPD_URL},
        ],
    },
    "method": "Day 0 = Dec. 16, 2026 (original South Dakota News Watch investigative report). Syndicated Dec. 16–25 across local/regional outlets. All 32 tracked national outlets (34 domains) were checked Dec. 25, 2026 via Google News RSS (0 errors, 0 national hits). Not found is a data point, not proof, and says nothing about why. Victim name strictly withheld per source policy. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED wayne-thomas-miller")
else:
    cs["cases"].append(entry)
    print("APPENDED wayne-thomas-miller")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
