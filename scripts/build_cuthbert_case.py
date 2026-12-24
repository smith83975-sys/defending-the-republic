"""Build the Anthony Cuthbert (St. Augustine / St. Johns County, FL) case file (idempotent).
Day 0 = 2026-12-23 (sentencing of former Assistant Police Chief to 5 years probation — zero jail time — for felony grand theft of $40,354 from officer-funded Police Benevolent Organization).
32 tracked national outlets checked Dec. 24, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

SJC_SENT = "https://sjcitizen.com/anthony-cuthbert-sentenced-probation/"
JAX_SENT = "https://jaxtoday.org/2026/12/23/police-fuind-theft-st-augustine/"
JAXTU_SENT = "https://www.jacksonville.com/story/news/crime/2026/12/23/ex-st-augustine-assistant-police-chief-gets-probation-for-fraud/93365389007/"
FCN_SENT = "https://www.firstcoastnews.com/article/news/crime/former-assistant-police-chief-anthony-cuthbert-probation-grand-theft-st-augustine/77-3c8d6985-5f3d-4ad1-b9e5-9cbb554fc633"
SJC_SGT = "https://sjcitizen.com/a-cancer-within-the-department-st-augustine-police-sergeant-urges-max-sentence-for-former-assistant-chief/"
JAX_ARREST = "https://jaxtoday.org/2026/02/06/former-assistant-police-chief-arrested-in-st-augustine/"
SAPD_CONTACT = "https://www.citystaug.com/304/Contact-SAPD"
SAO7_CONTACT = "https://sao7.com/st-augustine-office/"

NOT_FOUND = 'Not found in Dec. 24, 2026 Google News site: searches ("Anthony Cuthbert"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "Jacksonville Today", "scope": "local", "first": "2026-02-06T12:05:00-05:00",
     "title": "Former assistant police chief arrested in St. Augustine",
     "url": JAX_ARREST, "days_after": -320, "how": "article publish timestamp (Feb. 6, 2026, 12:05 p.m. EST)"},
    {"outlet_id": None, "outlet": "St. Johns Citizen", "scope": "local", "first": "2026-12-10T08:45:00-05:00",
     "title": "'A cancer within the department': St. Augustine police sergeant urges max sentence for former assistant chief",
     "url": SJC_SGT, "days_after": -13, "how": "article publish timestamp (Dec. 10, 2026, 8:45 a.m. EST)"},
    {"outlet_id": None, "outlet": "St. Johns Citizen", "scope": "local", "first": "2026-12-23T12:20:00-05:00",
     "title": "Judge Sentences Former St. Augustine Assistant Chief in Police Charity Case",
     "url": SJC_SENT, "days_after": 0, "how": "article publish timestamp (Dec. 23, 2026, 12:20 p.m. EST)"},
    {"outlet_id": None, "outlet": "Jacksonville Today / News4JAX", "scope": "local", "first": "2026-12-23T12:57:00-05:00",
     "title": "Former St. Augustine assistant chief sentenced for theft from police fund",
     "url": JAX_SENT, "days_after": 0, "how": "article publish timestamp (Dec. 23, 2026, 12:57 p.m. EST)"},
    {"outlet_id": None, "outlet": "First Coast News", "scope": "local", "first": "2026-12-23T14:27:00-05:00",
     "title": "Former St. Augustine assistant police chief given 5 years of probation for grand theft",
     "url": FCN_SENT, "days_after": 0, "how": "Google News RSS pubDate (2026-12-23T19:27Z)"},
    {"outlet_id": None, "outlet": "The Florida Times-Union", "scope": "local", "first": "2026-12-23T16:21:00-05:00",
     "title": "Former assistant police chief avoids prison for ripping off union",
     "url": JAXTU_SENT, "days_after": 0, "how": "Google News RSS pubDate (2026-12-23T21:21Z)"},
]

nat_tl = [{"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND} for oid, name in NAT_LIST]

entry = {
    "id": "anthony-cuthbert",
    "times": True,
    "share": "Former St. Augustine, FL Assistant Police Chief Anthony Cuthbert, 57, was sentenced Dec. 23, 2026 to five years of probation — zero jail time — after pleading no contest to felony grand theft of $40,354 from the officer-funded St. Augustine Police Benevolent Organization (177 checks plus suspected cash deposits, 2020–2025). Prosecutors agreed to probation despite a police sergeant urging the max sentence. 0 of 32 tracked national outlets covered it as of Dec. 24, 2026.",
    "person": "Anthony Cuthbert (former public official, adjudicated guilty)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-23",
    "title": "Stole $40,354 from Officer Charity, Sentenced to Probation: St. Augustine, FL",
    "hero": "On Dec. 23, 2026, Seventh Judicial Circuit Judge Christopher Ferebee sentenced former St. Augustine Assistant Police Chief Anthony Cuthbert, 57, to five years of probation — no jail or prison time — after Cuthbert pleaded no contest Oct. 28 to third-degree felony grand theft of nonprofit funds. The adjudication leaves a felony conviction on his record. According to court affidavits reported by St. Johns Citizen and Jacksonville Today / News4JAX, between Jan. 1, 2020 and Dec. 2, 2025 Cuthbert took $40,354 from the private, officer-funded St. Augustine Police Benevolent Organization while serving as its treasurer (a post he held since 2003), including 177 checks totaling $22,722 deposited into his personal account and $17,632 in suspected cash deposits. Prosecutors and the defense agreed to probation in the plea deal, even though St. Augustine Sgt. Wayne Ferrell filed a letter on department letterhead urging the maximum five-year prison sentence. Checked Dec. 24, 2026: 0 of 32 tracked national outlets found covering the sentencing.",
    "summary": "A senior municipal police official (retired November 2025 after 25+ years) admitted by no-contest plea to felony grand theft of $40,354 from an officer-funded charity over five years and received five years of probation with no incarceration under a plea agreement with prosecutors. Multiple Northeast Florida outlets covered the Feb. 2026 arrest, Dec. 10 sergeant letter, and Dec. 23 sentencing; 0 of 32 tracked national outlets had any story indexed as of Dec. 24, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Sentence (St. Johns Citizen, Dec. 23, 2026): Circuit Judge Christopher Ferebee adjudicated Anthony Cuthbert, 57, guilty of third-degree felony grand theft and sentenced him to five years of probation (zero jail time). The plea form signed Oct. 28, 2026 reflected an agreement between prosecutors and the defense for probation. Third-degree grand theft carries up to five years in prison in Florida.",
            "url": SJC_SENT,
        },
        {
            "label": "DOCUMENTED",
            "text": "Alleged amount and method (7th Circuit arrest affidavit via Jacksonville Today / News4JAX & St. Johns Citizen): Between Jan. 1, 2020 and Dec. 2, 2025, investigators documented 177 checks totaling $22,722 made out to Cuthbert and deposited into his personal bank account, plus $17,632 in cash deposits suspected to come from the St. Augustine Police Benevolent Organization ($40,354 total). The organization is a private, officer-funded nonprofit independent of the city and police department.",
            "url": JAX_SENT,
        },
        {
            "label": "DOCUMENTED",
            "text": "Department reaction on court docket (St. Johns Citizen, Dec. 10, 2026): St. Augustine Police Sgt. Wayne Ferrell filed a letter on department letterhead urging the maximum sentence, calling Cuthbert 'a cancer within the department' who 'fostered division.' An unsigned letter from 'Current and Former Members of the SAPD' asked for leniency.",
            "url": SJC_SGT,
        },
        {
            "label": "REPORTED",
            "text": "Defendant's explanation & restitution claim (St. Johns Citizen, Dec. 23, 2026): In a January 2026 interview documented in the arrest affidavit, Cuthbert told investigators he supplemented his monthly income with 'loans to self' that he intended to repay. Defense attorney Terry Shoemaker told St. Johns Citizen that Cuthbert repaid the money before being asked to return it.",
            "url": SJC_SENT,
        },
        {
            "label": "DOCUMENTED",
            "text": "Timeline of retirement and arrest (Jacksonville Today, Feb. 6, 2026): Cuthbert retired in late 2025 (November 2025 per St. Johns Citizen) after more than 25 years with SAPD. Financial discrepancies were discovered during a post-retirement review of the nonprofit's accounts. He was arrested in February 2026 in Putnam County on warrants for grand theft and organized scheme to defraud.",
            "url": JAX_ARREST,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 24, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and 0 hits for 'Anthony Cuthbert'. Local/regional coverage came from St. Johns Citizen, Jacksonville Today/News4JAX, First Coast News, and The Florida Times-Union. Not found is a data point, not proof, and says nothing about why.",
            "url": SJC_SENT,
        },
    ],
    "developments": [
        {
            "date": "2025-11-01",
            "text": "REPORTED: Anthony Cuthbert retires from the St. Augustine Police Department after more than 25 years; post-retirement account review uncovers discrepancies in Police Benevolent Organization funds. (St. Johns Citizen; Jacksonville Today)",
            "url": JAX_ARREST,
        },
        {
            "date": "2026-02-03",
            "text": "DOCUMENTED: Arrested in Putnam County on warrants for grand theft and organized scheme to defraud following State Attorney's Office investigation. (Jacksonville Today, Feb. 6, 2026)",
            "url": JAX_ARREST,
        },
        {
            "date": "2026-10-28",
            "text": "DOCUMENTED: Enters no-contest plea to one count of third-degree felony grand theft under plea agreement calling for probation. (St. Johns Citizen)",
            "url": SJC_SENT,
        },
        {
            "date": "2026-12-10",
            "text": "DOCUMENTED: St. Augustine Police Sgt. Wayne Ferrell files letter on department letterhead urging the maximum five-year prison sentence. (St. Johns Citizen)",
            "url": SJC_SGT,
        },
        {
            "date": "2026-12-23",
            "text": "DOCUMENTED: Circuit Judge Christopher Ferebee adjudicates Cuthbert guilty of third-degree felony grand theft and sentences him to five years of probation (zero jail time). (St. Johns Citizen; News4JAX; First Coast News; Florida Times-Union)",
            "url": SJC_SENT,
        },
    ],
    "commentary": [
        {"label": "St. Johns Citizen (Dec. 23, 2026): Judge sentences former St. Augustine assistant chief to 5 years probation", "url": SJC_SENT},
        {"label": "Jacksonville Today / News4JAX (Dec. 23, 2026): Former assistant chief sentenced for theft from police fund", "url": JAX_SENT},
        {"label": "First Coast News (Dec. 23, 2026): Former assistant police chief given 5 years probation for grand theft", "url": FCN_SENT},
        {"label": "The Florida Times-Union (Dec. 23, 2026): Former assistant police chief avoids prison", "url": JAXTU_SENT},
        {"label": "St. Johns Citizen (Dec. 10, 2026): Sergeant urges max sentence in filed letter", "url": SJC_SGT},
        {"label": "Jacksonville Today (Feb. 6, 2026): Former assistant police chief arrested in St. Augustine", "url": JAX_ARREST},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "sapd",
            "org": "St. Augustine Police Department",
            "emails": [{"value": "citypolice@staugpd.com", "role": "general email", "source_url": SAPD_CONTACT, "checked": "2026-12-24"}],
            "phones": [{"value": "904-824-8304", "role": "non-emergency", "source_url": SAPD_CONTACT, "checked": "2026-12-24"}],
            "urls": [{"label": "Official contact page (151 King St., St. Augustine, FL 32084)", "url": SAPD_CONTACT}],
        },
        {
            "id": "sao7",
            "org": "Office of the State Attorney, 7th Judicial Circuit (R.J. Larizza)",
            "emails": [],
            "phones": [{"value": "904-209-1620", "role": "St. Augustine office", "source_url": SAO7_CONTACT, "checked": "2026-12-24"}],
            "urls": [{"label": "St. Augustine office (4010 Lewis Speedway, Suite 2022, Bldg A)", "url": SAO7_CONTACT}],
        },
    ],
    "action": {
        "text": "Florida residents may submit courteous public-records requests under Florida Statutes Chapter 119 to the Seventh Judicial Circuit State Attorney's Office or St. Johns County Clerk for the plea agreement, restitution records, and sentencing transcript. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "State Attorney, 7th Judicial Circuit — St. Augustine Office", "url": SAO7_CONTACT},
            {"label": "St. Augustine Police Department — Contact", "url": SAPD_CONTACT},
        ],
    },
    "method": "Day 0 = Dec. 23, 2026 (sentencing). Arrest reported Feb. 6, 2026. All 32 tracked national outlets (34 domains) were checked Dec. 24, 2026 via Google News RSS (0 errors, 0 hits). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED anthony-cuthbert")
else:
    cs["cases"].append(entry)
    print("APPENDED anthony-cuthbert")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
