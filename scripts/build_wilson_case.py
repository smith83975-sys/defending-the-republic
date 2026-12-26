"""Build the Wichita Falls, TX / Former Officer Daniel James Wilson case file (idempotent).
Day 0 = 2026-12-16 (grand jury aggravated perjury indictments; local booking reports Dec. 23–24, 2026).
32 tracked national outlets checked Dec. 26, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found
(1 unrelated 2021 USA Today Afghanistan tribute false positive excluded)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

KAUZ_24 = "https://www.newschannel6now.com/2026/12/24/wf-police-officer-lang-incident-booked-new-perjury-charges/"
KFDX_24 = "https://www.texomashomepage.com/news/crime/ex-wfpd-officer-daniel-wilson-facing-additional-criminal-charges/"
TRN_24 = "https://www.timesrecordnews.com/story/news/local/2026/12/24/new-indictments-against-former-wichita-falls-police-officer/93371197007/"
KFDX_TRIAL = "https://www.texomashomepage.com/news/crime/trial-date-set-for-former-wichita-falls-police-officer-daniel-wilson/"
TRN_MAY = "https://www.timesrecordnews.com/story/news/local/2026/05/08/ex-wichita-falls-officer-arrested-on-abuse-charges-booked-into-archer-county-jail/89992055007/"
TRN_DISC = "https://www.timesrecordnews.com/story/news/local/2026/04/09/wfpd-officer-fired-had-prior-discipline-issues/89520574007/"
DA_CONTACT = "https://wichitacountytx.com/locations/district-attorney/"
WFPD_DIR = "http://www.wichitafallstx.gov/Directory/Home/DepartmentListing?DID=3"

NOT_FOUND = 'Not found in Dec. 26, 2026 Google News site: searches (("Daniel Wilson" ("Wichita Falls" OR "Victoria Lang" OR "aggravated perjury" OR "official oppression")) OR "Daniel James Wilson"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "Texoma's Homepage (KFDX/KJTL)", "scope": "local", "first": "2026-12-24T02:18:00-05:00",
     "title": "Ex-WFPD officer Daniel Wilson facing additional criminal charges",
     "url": KFDX_24, "days_after": 8, "how": "Google News RSS pubDate (2026-12-24 07:18 UTC); updated Dec. 24, 9:08 a.m. CT"},
    {"outlet_id": None, "outlet": "Wichita Falls Times Record News", "scope": "local", "first": "2026-12-24T11:38:00-05:00",
     "title": "New indictments filed against fired Wichita Falls police officer",
     "url": TRN_24, "days_after": 8, "how": "article publish timestamp (Dec. 24, 2026, 10:38 a.m. CT)"},
    {"outlet_id": None, "outlet": "News Channel 6 (KAUZ, Wichita Falls)", "scope": "local", "first": "2026-12-24T12:43:00-05:00",
     "title": "WF police officer from Lang incident booked on new perjury charges",
     "url": KAUZ_24, "days_after": 8, "how": "article publish timestamp (Dec. 24, 2026, 12:43 p.m. EST)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
     "days_after": None, "how": NOT_FOUND + (" (Note: one 2021 USA Today Afghanistan tribute article matched a broad name token and was excluded as unrelated.)" if oid == "usatoday" else "")}
    for oid, name in NAT_LIST
]

entry = {
    "id": "daniel-wilson-wichita-falls",
    "times": True,
    "share": "A fired Wichita Falls, TX police officer already indicted for official oppression was indicted Dec. 16, 2026 on two felony aggravated perjury counts alleging false statements under oath in the probable-cause affidavits used to arrest a 19-year-old woman whose charges were later dismissed. Local outlets covered it Dec. 24; 0 of 32 tracked national outlets found.",
    "person": "Daniel James Wilson, 43 (former WFPD officer; charged, not convicted); Victoria Lang, 19 (arrested Aug. 2025; all charges dismissed)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-16",
    "title": "Sworn Statements Contradicted: Former Wichita Falls Officer Indicted for Aggravated Perjury",
    "hero": "On Dec. 16, 2026, a Wichita County, Texas grand jury returned two felony aggravated perjury indictments against former Wichita Falls Police Officer Daniel James Wilson, 43, alleging he made false reports under oath in the probable-cause affidavits for the Aug. 26, 2025 arrest of Victoria Lang, 19, at a McDonald's restaurant. All charges against Lang were later dismissed. Wilson was already facing two counts of official oppression after two district judges recused themselves and Taylor County DA James Hicks was appointed special prosecutor. Wilson was booked into Archer County Jail and released the same day on $10,000 combined bond. All charges are allegations; Wilson is presumed innocent unless proven guilty. Checked Dec. 26, 2026: 0 of 32 tracked national outlets found covering the new perjury indictments.",
    "summary": "Former Wichita Falls, TX police officer Daniel James Wilson, 43 — fired after the Aug. 26, 2025 arrest of Victoria Lang, 19, and already indicted on two counts of official oppression — was indicted Dec. 16, 2026 on two third-degree felony counts of aggravated perjury alleging false statements under oath in her probable-cause affidavits. Local outlets reported the indictments Dec. 24; 0 of 32 tracked national outlets found.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The Dec. 16, 2026 aggravated perjury indictments (KAUZ & KFDX/KJTL, citing court indictment records): A Wichita County grand jury indicted former WFPD officer Daniel James Wilson, 43, on two third-degree felony counts of aggravated perjury (each carrying 2–10 years in prison and up to a $10,000 fine if convicted). Indictments allege he made false reports under oath 'with the intent to deceive and with the knowledge of the statement's meaning' in the probable-cause affidavits charging Victoria Lang with interfering with public duties and resisting arrest.",
            "url": KFDX_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "What the indictments say the sworn affidavit misstated (KAUZ & KFDX/KJTL): Wilson's affidavit alleged Lang 'continued to refuse to give officers her name and we were unable to gain the necessary information to complete the report.' The indictment states Lang 'had no legal obligation to identify herself nor was there any legal duty imposed or granted by law to identify her,' noting she had been trespass-warned and asked to leave and officers refused to let her leave. It further alleges Lang 'offered both hands to the officer... indicating her submission to authority' before being placed on the bathroom floor, dragged to a patrol vehicle, tangled in seatbelts, and forcefully loaded into the back seat.",
            "url": KAUZ_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prior official oppression case, recusals, and dismissal of Lang's charges (KFDX/KJTL & Times Record News): Following an investigation and Jan. 8, 2026 press conference, WFPD fired Wilson. In February 2026, 30th District Judge Jeff McKnight appointed Taylor County DA James Hicks as attorney pro tem at the Wichita County DA's request. A grand jury indicted Wilson in April/May 2026 on two Class A misdemeanor counts of official oppression (up to 1 year jail and $4,000 fine each, plus loss of Texas peace officer license). Judges Dobie Kosub (89th District) and Meredith Kennedy (78th District) both voluntarily recused themselves; retired Judge Bob Brotherton was assigned June 17, 2026. A Dec. 7, 2026 trial date was postponed at the request of both sides. All charges against Lang were dismissed.",
            "url": KFDX_TRIAL,
        },
        {
            "label": "REPORTED",
            "text": "Local booking-date discrepancy flagged for transparency: KFDX/KJTL reported online Archer County Jail records showed Wilson was booked Wednesday, Dec. 23, 2026 and released the same day on $10,000 combined bond; KAUZ reported an arrest/booking date of Dec. 17, 2026 and same-day release on $10,000 bond. Times Record News confirmed on Dec. 24 that Wilson was free from Archer County Jail on $10,000 bail. We flag the discrepancy and state both reported dates without guessing.",
            "url": TRN_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 26, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published coverage of the Dec. 16 aggravated perjury indictments. One USA Today hit matched a broad name token for an unrelated 2021 Afghanistan tribute article and was excluded. Local reporting came from KFDX/KJTL (Texoma's Homepage), Wichita Falls Times Record News, and News Channel 6 (KAUZ). Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No race, ethnicity, or nationality is stated here. No Targets. Just Truth.",
            "url": TRN_24,
        },
    ],
    "developments": [
        {
            "date": "2025-08-26",
            "text": "DOCUMENTED: Arrest of Victoria Lang, 19, at McDonald's on Holliday Road in Wichita Falls, TX; probable-cause affidavits filed by Officer Daniel Wilson. (KFDX/KJTL; KAUZ)",
            "url": KFDX_24,
        },
        {
            "date": "2026-01-08",
            "text": "REPORTED: WFPD and city officials hold press conference discussing allegations; Wilson terminated from WFPD following internal investigation. (Times Record News; KFDX/KJTL)",
            "url": KFDX_24,
        },
        {
            "date": "2026-02-01",
            "text": "DOCUMENTED: 30th District Court Judge Jeff McKnight appoints Taylor County DA James Hicks as attorney pro tem at Wichita County DA's request. (KFDX/KJTL)",
            "url": KFDX_TRIAL,
        },
        {
            "date": "2026-04-09",
            "text": "REPORTED: Times Record News reports city records show fired Officer Wilson had prior disciplinary cases on his record. (Times Record News)",
            "url": TRN_DISC,
        },
        {
            "date": "2026-05-08",
            "text": "DOCUMENTED: Wilson processed into Archer County Jail on two Class A misdemeanor counts of official oppression following April/May 2026 grand jury indictment. (Times Record News; KAUZ)",
            "url": TRN_MAY,
        },
        {
            "date": "2026-06-17",
            "text": "DOCUMENTED: After voluntary recusals by Judges Dobie Kosub and Meredith Kennedy, retired 30th District Judge Bob Brotherton is assigned to preside. (KFDX/KJTL)",
            "url": KFDX_TRIAL,
        },
        {
            "date": "2026-12-07",
            "text": "DOCUMENTED: Scheduled trial date on official oppression counts postponed shortly before jury selection at request of both prosecution and defense. (KFDX/KJTL)",
            "url": KFDX_24,
        },
        {
            "date": "2026-12-16",
            "text": "DOCUMENTED: Wichita County grand jury returns two third-degree felony aggravated perjury indictments against Wilson alleging false statements under oath in Lang's probable-cause affidavits. (KFDX/KJTL; Times Record News)",
            "url": KFDX_24,
        },
        {
            "date": "2026-12-23",
            "text": "REPORTED: Wilson booked into Archer County Jail and released same day on $10,000 combined bond (KFDX/KJTL; KAUZ separately listed arrest date as Dec. 17). No new trial date yet set. (KFDX/KJTL; KAUZ; Times Record News)",
            "url": TRN_24,
        },
    ],
    "commentary": [
        {"label": "Texoma's Homepage / KFDX (Dec. 24, 2026): Ex-WFPD officer Daniel Wilson facing additional criminal charges", "url": KFDX_24},
        {"label": "Wichita Falls Times Record News (Dec. 24, 2026): New indictments filed against fired Wichita Falls police officer", "url": TRN_24},
        {"label": "News Channel 6 / KAUZ (Dec. 24, 2026): WF police officer from Lang incident booked on new perjury charges", "url": KAUZ_24},
        {"label": "Texoma's Homepage / KFDX (Aug. 21, updated Dec. 24, 2026): Trial date set & procedural history", "url": KFDX_TRIAL},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "wichita-county-da",
            "org": "Wichita County District Attorney's Office",
            "emails": [],
            "phones": [
                {"value": "940-766-8113", "role": "main office (900 7th Street, Rm 351, Wichita Falls, TX 76301)", "source_url": DA_CONTACT, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "Official Directory Page", "url": DA_CONTACT}],
        },
        {
            "id": "wichita-falls-pd",
            "org": "Wichita Falls Police Department",
            "emails": [],
            "phones": [
                {"value": "940-761-7792", "role": "main office (610 Holliday Street, Wichita Falls, TX 76301)", "source_url": WFPD_DIR, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "Official Department Directory", "url": WFPD_DIR}],
        },
    ],
    "action": {
        "text": "Texas residents may submit courteous requests under the Texas Public Information Act (Tex. Gov't Code ch. 552) to the City of Wichita Falls or Wichita County District Clerk for public indictment records and Brady/Giglio review policies for prior cases involving indicted officers. Never harass or threaten any individual. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Wichita County District Attorney", "url": DA_CONTACT},
            {"label": "Wichita Falls Police Department", "url": WFPD_DIR},
        ],
    },
    "method": "Day 0 = Dec. 16, 2026 (grand jury aggravated perjury indictments). All 32 tracked national outlets (34 domains) were checked Dec. 26, 2026 via Google News RSS (0 errors, 0 relevant national hits; one unrelated 2021 USA Today Afghanistan tribute article excluded). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am4", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED", entry["id"])
else:
    cs["cases"].append(entry)
    print("APPENDED", entry["id"])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
