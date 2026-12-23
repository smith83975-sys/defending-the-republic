"""Build the Judge Corletra Mance (Davidson County, TN) case file (idempotent).
Day 0 = 2026-12-20 (arrest of newly elected domestic relations judge on misdemeanor domestic assault charge).
32 tracked national outlets checked Dec. 23, 2026 via Google News RSS (34 domains, 0 errors) -> 1 found (USA Today)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

TENN_URL = "https://www.tennessean.com/story/news/crime/2026/12/21/domestic-violence-charge-nashville-judge/93332427007/"
WKRN_URL = "https://www.wkrn.com/news/local-news/nashville/davidson-county-domestic-relations-judge-charged-with-domestic-assault/"
USA_URL = "https://www.usatoday.com/story/news/crime/2026/12/21/domestic-relations-judge-charged-domestic-assault-nashville/93335251007/"
TNC_URL = "https://tennesseeconservativenews.com/nashville-family-court-judge-arrested-on-domestic-assault-charge/"
MNPD_URL = "https://www.nashville.gov/departments/police/online-resources"
DA_URL = "https://da.nashville.gov/office-information/frequently-asked-questions/"
BJC_URL = "https://www.tncourts.gov/boards-commissions/court-judiciary/file-complaint"

NOT_FOUND = 'Not found in Dec. 23, 2026 Google News site: searches ("Corletra Mance") and extra domain cross-checks (note: May 5, 2026 Axios hit covered an earlier primary race, not the Dec. 20 arrest). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "The Tennessean", "scope": "local", "first": "2026-12-21T11:00:00-06:00",
     "title": "Domestic relations judge in Nashville charged with domestic assault",
     "url": TENN_URL, "days_after": 1, "how": "article page / Google News RSS (Dec. 21, 2026, 11:00 a.m. CST)"},
    {"outlet_id": None, "outlet": "WKRN News 2", "scope": "local", "first": "2026-12-21T18:17:00-06:00",
     "title": "Davidson County, TN domestic relations judge charged with domestic assault",
     "url": WKRN_URL, "days_after": 1, "how": "article page publish timestamp (Dec. 21, 2026, 6:17 p.m. CST)"},
    {"outlet_id": None, "outlet": "Tennessee Conservative News", "scope": "local", "first": "2026-12-23T00:00:00-06:00",
     "title": "Nashville Family Court Judge Arrested On Domestic Assault Charge",
     "url": TNC_URL, "days_after": 3, "how": "article page (republished from Nashville Banner)"},
]

nat_tl = []
for oid, name in NAT_LIST:
    if oid == "usatoday":
        nat_tl.append({
            "outlet_id": oid, "outlet": name, "scope": "national",
            "first": "2026-12-21T15:32:00-05:00",
            "title": "Domestic relations judge arrested on domestic assault charge",
            "url": USA_URL, "days_after": 1,
            "how": "article page publish timestamp (Dec. 21, 2026, 3:32 p.m. ET; USA TODAY Network syndication with The Tennessean)",
        })
    else:
        nat_tl.append({
            "outlet_id": oid, "outlet": name, "scope": "national",
            "first": None, "title": "", "url": "", "days_after": None, "note": NOT_FOUND,
        })

entry = {
    "id": "corletra-mance",
    "times": True,
    "share": "Davidson County, TN Third Circuit Court Judge Corletra Mance — who presides over divorces and orders of protection after taking office Sept. 1, 2026 — was arrested Dec. 20 on a misdemeanor domestic assault charge. Per an MNPD affidavit, living-room video captured her striking her boyfriend multiple times after an argument; she maintains her innocence through counsel and is free on $1,000 bond pending a Dec. 29 court date. 1 of 32 tracked national outlets covered it (USA Today, Dec. 21, via its Tennessean sister paper).",
    "person": "Judge Corletra Mance (public official charged)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-20",
    "title": "Domestic Relations Judge Arrested on Domestic Assault Charge: Nashville, TN",
    "hero": "On Dec. 20, 2026, Davidson County Third Circuit Court Judge Corletra Mance — who presides over divorces, civil domestic violence matters, and orders of protection in Nashville — was arrested and charged with misdemeanor domestic assault causing bodily injury. Mance won her May primary and ran unopposed in August, taking the bench Sept. 1, 2026. According to a Metro Nashville Police Department arrest affidavit cited by The Tennessean, WKRN, and USA Today, living-room camera footage captured Mance striking her boyfriend multiple times after an album release party; the boyfriend suffered scratches on his arm and cheek and was treated at a hospital. Mance told police she threw water (the affidavit alleges liquor) and injured her shoulder when he pinned her against a couch. Her attorney, David King, stated she is maintaining her innocence. Released on $1,000 bond; court date Dec. 29, 2026. Charged, not convicted. Checked Dec. 23, 2026: 1 of 32 tracked national outlets (USA Today, Dec. 21 — part of the same Gannett/USA TODAY Network as The Tennessean).",
    "summary": "Nashville domestic relations judge Corletra Mance (took office Sept. 1, 2026) was arrested Dec. 20 on misdemeanor domestic assault causing bodily injury. Court filings cite living-room video; her attorney says she maintains her innocence. Free on $1,000 bond, due in court Dec. 29. 1 of 32 tracked national outlets found (USA Today, Dec. 21, via USA TODAY Network).",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Arrest and charge (USA Today & WKRN, Dec. 21, 2026, citing Davidson County Sheriff's Office and Criminal Court records): Corletra Mance, Third Circuit Court Judge for Tennessee's 20th Judicial District (Division III, domestic relations), was arrested early Dec. 20, 2026, and charged with misdemeanor domestic assault causing bodily injury. She was booked at 6:43 a.m. CT and released at 7:20 p.m. CT the same day on $1,000 bond after Tennessee's mandatory 12-hour cooling-off hold. Next court date: Dec. 29, 2026. If convicted, she faces up to one year in jail, among other potential discipline. Charged, not convicted.",
            "url": USA_URL,
        },
        {
            "label": "DOCUMENTED",
            "text": "Affidavit allegations and defendant's account (USA Today & WKRN, Dec. 21, 2026, citing MNPD arrest affidavit): After an album release party Dec. 19, both had been drinking and argued over an interaction with a mutual female acquaintance. The affidavit states living-room video showed Mance striking her boyfriend multiple times while he pushed her and held her down against a couch without appearing to strike her, and that he suffered scratches on his arm and cheek and was taken to a hospital. Mance told police she threw water (the affidavit alleges liquor) and said he lunged at her and hurt her shoulder when pinning her; officers noted she had no visible injuries.",
            "url": WKRN_URL,
        },
        {
            "label": "REPORTED",
            "text": "Defense statement (USA Today, Dec. 21, 2026): Mance deferred comment to attorney David King, who said: 'Judge Mance is maintaining her innocence in this situation and will have the opportunity to work it out with the proper authorities. We'll just follow the standard course, and hopefully the matter can be resolved by all parties amicably.'",
            "url": USA_URL,
        },
        {
            "label": "REPORTED",
            "text": "Judicial role (USA Today & Nashville Banner): Circuit Court Division III is one of two trial-level courts in Nashville handling domestic relations, including divorces and orders of protection. Mance won a three-way May 2026 primary, ran unopposed in August, and took office Sept. 1, 2026. No race, ethnicity, or nationality is stated here because cited primary/local reports do not report it as a relevant verified fact.",
            "url": USA_URL,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 23, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and found 1 outlet covering the arrest: USA Today (Dec. 21, 2026, 3:32 p.m. ET, shared byline with sister paper The Tennessean). An Axios hit dated May 5, 2026 covered an earlier primary race, not the Dec. 20 arrest. Not found is a data point, not proof, and says nothing about why.",
            "url": USA_URL,
        },
    ],
    "developments": [
        {
            "date": "2026-09-01",
            "text": "REPORTED: Corletra Mance takes office as Third Circuit Court Judge (Division III, domestic relations) in Davidson County, TN, handling divorces and orders of protection. (USA Today; Nashville Banner)",
            "url": USA_URL,
        },
        {
            "date": "2026-12-20",
            "text": "DOCUMENTED: Arrested early Sunday morning by Metro Nashville Police Department and charged with misdemeanor domestic assault causing bodily injury; booked 6:43 a.m. CT and released 7:20 p.m. CT on $1,000 bond. (USA Today; WKRN)",
            "url": USA_URL,
        },
        {
            "date": "2026-12-21",
            "text": "REPORTED: The Tennessean, WKRN News 2, and USA Today (syndicated via USA TODAY Network, 3:32 p.m. ET) report the arrest affidavit and defense attorney statement. (The Tennessean; WKRN; USA Today)",
            "url": USA_URL,
        },
        {
            "date": "2026-12-29",
            "text": "Scheduled: court appearance for Judge Corletra Mance in Davidson County Criminal Court. (USA Today)",
            "url": USA_URL,
        },
    ],
    "commentary": [
        {"label": "The Tennessean (Dec. 21, 2026): Domestic relations judge in Nashville charged with domestic assault", "url": TENN_URL},
        {"label": "WKRN News 2 (Dec. 21, 2026): Davidson County domestic relations judge charged with domestic assault", "url": WKRN_URL},
        {"label": "USA Today (Dec. 21, 2026): Domestic relations judge arrested on domestic assault charge", "url": USA_URL},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "mnpd",
            "org": "Metro Nashville Police Department",
            "emails": [],
            "phones": [{"value": "615-862-8600", "role": "non-emergency", "source_url": MNPD_URL, "checked": "2026-12-23"}],
            "urls": [{"label": "Official website (600 Murfreesboro Pike, Nashville, TN 37210)", "url": MNPD_URL}],
        },
        {
            "id": "davidson-da",
            "org": "Davidson County District Attorney's Office",
            "emails": [],
            "phones": [{"value": "615-862-5500", "role": "main office", "source_url": DA_URL, "checked": "2026-12-23"}],
            "urls": [{"label": "Official website", "url": DA_URL}],
        },
        {
            "id": "tn-bjc",
            "org": "Tennessee Board of Judicial Conduct",
            "emails": [],
            "phones": [],
            "urls": [{"label": "Official complaint portal", "url": BJC_URL}],
        },
    ],
    "action": {
        "text": "Tennessee residents may submit lawful inquiries or public-records requests regarding court administration and conflict/recusal procedures, or review judicial conduct procedures through the Tennessee Board of Judicial Conduct. All defendants are presumed innocent unless proven guilty. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Tennessee Board of Judicial Conduct — File a Complaint", "url": BJC_URL},
            {"label": "Davidson County District Attorney's Office", "url": DA_URL},
        ],
    },
    "method": "Day 0 = Dec. 20, 2026 (arrest). Local and national first-found times come from article publish timestamps. All 32 tracked national outlets (34 domains) were checked Dec. 23, 2026 via Google News RSS (0 errors) plus extra domain cross-checks. Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED corletra-mance")
else:
    cs["cases"].append(entry)
    print("APPENDED corletra-mance")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
