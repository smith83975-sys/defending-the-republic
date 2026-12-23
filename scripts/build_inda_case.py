"""Build the Jacqueline Inda Karlsen (Santa Barbara, CA) case file (idempotent).
Day 0 = 2026-12-17 (arrest two days after being sworn in to Santa Barbara Unified School District board).
32 tracked national outlets checked Dec. 23, 2026 via Google News RSS (34 domains, 0 errors) + web search cross-checks."""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

INDEP_DEC18 = "https://www.independent.com/posts/jaqueline-inda-karlsen-new-santa-barbara-school-boardmember-is-arrested"
NOOZ_DEC18 = "https://www.noozhawk.com/santa-barbara-school-board-member-arrest/"
NOOZ_DEC21 = "https://www.noozhawk.com/santa-barbara-school-trustee-jacqueline-inda-karlsen-pleads-not-guilty-to-grand-theft-insurance-fraud-charges/"
NYP_DEC21 = "https://nypost.com/2026/12/21/us-news/new-santa-barbara-trustee-arrested-on-32-felony-charges/"
NYP_DEC22 = "https://nypost.com/2026/12/22/us-news/santa-barbara-school-board-member-urged-to-resign-after-felony-charges/"
KEYT_DEC22 = "https://keyt.com/news/top-stories/2026/12/22/newly-elected-santa-barbara-school-board-member-jaqueline-inda-karlsen-pleads-not-guilty-to-32-felony-charges/"
INDEP_DEC22 = "https://www.independent.com/posts/jacqueline-inda-released-from-custody-monday-as-democratic-party-asks-her-to-resign-from-school-board"
SB_DA = "https://www.countyofsb.org/da/"

DAY0 = datetime.date(2026, 12, 17)
def da(d): return (datetime.date.fromisoformat(d[:10]) - DAY0).days

NOT_FOUND = 'Not found in Dec. 23, 2026 Google News site: searches ("Jacqueline Inda" OR "Jaqueline Inda" OR "Inda Karlsen") and web search cross-checks. Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "Santa Barbara Independent", "scope": "local", "first": "2026-12-18T19:20:00-08:00",
     "title": "Jaqueline Inda Karlsen Arrested on 32 Felony Charges of Forgery, Misappropriation of Public Funds, and Identity Theft",
     "url": INDEP_DEC18, "days_after": 1, "how": "article page (updated 7:20 p.m. PST Dec. 18, 2026)"},
    {"outlet_id": None, "outlet": "Noozhawk", "scope": "local", "first": "2026-12-18T00:00:00-08:00",
     "title": "New Santa Barbara School Board Member Jacqueline Inda Karlsen Charged with 32 Felonies",
     "url": NOOZ_DEC18, "days_after": 1, "how": "Google News RSS + article page (Dec. 18, 2026)"},
    {"outlet_id": None, "outlet": "Noozhawk", "scope": "local", "first": "2026-12-21T15:35:00-08:00",
     "title": "Santa Barbara School Trustee Jacqueline Inda Karlsen Pleads Not Guilty to Grand Theft, Insurance Fraud",
     "url": NOOZ_DEC21, "days_after": 4, "how": "article page (Dec. 21, 2026, 3:35 p.m. PST)"},
    {"outlet_id": None, "outlet": "KEYT News Channel 3-12", "scope": "local", "first": "2026-12-22T18:10:00-08:00",
     "title": "Newly Elected Santa Barbara School Board Member Jaqueline Inda Karlsen Pleads Not Guilty to 32 Felony Charges",
     "url": KEYT_DEC22, "days_after": 5, "how": "article page (Dec. 22, 2026, 6:10 p.m. PST)"},
]

nat_tl = []
for oid, name in NAT_LIST:
    if oid == "nypost":
        nat_tl.append({
            "outlet_id": oid, "outlet": name, "scope": "national",
            "first": "2026-12-21T18:08:47-05:00",
            "title": "New Santa Barbara school board member arrested on 32 felony charges is immigration rights activist",
            "url": NYP_DEC21, "days_after": 4,
            "how": "Google News RSS + article page metadata (2026-12-21T23:08:47Z)",
        })
    else:
        nat_tl.append({
            "outlet_id": oid, "outlet": name, "scope": "national",
            "first": None, "title": "", "url": "", "days_after": None, "note": NOT_FOUND,
        })

entry = {
    "id": "jacqueline-inda-karlsen",
    "times": True,
    "share": "Newly sworn-in Santa Barbara Unified school board member Jacqueline Inda Karlsen was arrested Dec. 17, 2026 — two days after taking office — on 32 felony counts alleging fraudulent invoices to county behavioral health programs. She pleaded not guilty Dec. 21 and was released with a fiduciary restriction; the county Democratic Party called for her resignation Dec. 22. 1 of 32 tracked national outlets covered it (New York Post, Dec. 21); 0 of 22 legacy national outlets found.",
    "person": "Jacqueline Inda Karlsen (public official charged)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-17",
    "title": "32 Felony Charges Two Days After Taking Office: Santa Barbara School Board",
    "hero": "On Dec. 15, 2026, Jacqueline Inda Karlsen (reported as 47 by Noozhawk and 46 by the New York Post) was sworn in to the Santa Barbara Unified School District Board of Trustees. Two days later, on Dec. 17, she was arrested on 32 felony counts — including forgery, grand theft, identity theft, failure to file an income tax return, and misappropriation of public funds — alongside two adult co-defendants. Prosecutors allege nearly $65,000 in fraudulent invoices were submitted to the Santa Barbara County Behavioral Wellness Department, with more than $40,000 paid out. She pleaded not guilty Dec. 21 and was released under a court order barring her from acting in a fiduciary capacity. On Dec. 22, the local Democratic Party asked her to resign weeks after endorsing her. Charged, not convicted. Checked Dec. 23, 2026: 1 of 32 tracked national outlets (New York Post, Dec. 21) and 0 of 22 legacy national outlets found.",
    "summary": "Newly elected Santa Barbara Unified school board member Jacqueline Inda Karlsen was arrested Dec. 17, 2026, on 32 felony counts involving alleged fraudulent county invoices (~$65,000 billed, >$40,000 paid out). She pleaded not guilty Dec. 21 and was released pending trial; the county Democratic Party called for her resignation Dec. 22. 1 of 32 tracked national outlets found (New York Post, Dec. 21); 0 of 22 legacy national outlets found.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Arrest and 32 felony counts (Santa Barbara County DA John T. Savrnoch, as reported by Santa Barbara Independent Dec. 18, Noozhawk Dec. 18 & 21, and KEYT Dec. 22): Arrested Thursday, Dec. 17, 2026 — two days after being sworn in on Dec. 15 — on 32 felony counts including misappropriation of public funds, grand theft, identity theft, failure to file an income tax return, insurance fraud, and 12 counts of forgery. Two adult co-defendants were also charged: Jennifer Marie Sanchez (16 felony counts) and Gerardo F. Menchaca (one felony count, accessory after the fact). All defendants are presumed innocent; charged, not convicted.",
            "url": INDEP_DEC18,
        },
        {
            "label": "REPORTED",
            "text": "Alleged public-funds scheme (KEYT, Dec. 22, 2026, quoting Deputy DA Brian Cota): Prosecutors allege nearly $65,000 in fraudulent invoices were submitted to the Santa Barbara County Behavioral Wellness Department in 2023–2024, resulting in more than $40,000 in county payments. The investigation began after a referral from the Santa Barbara County Auditor-Controller's Office.",
            "url": KEYT_DEC22,
        },
        {
            "label": "REPORTED",
            "text": "Arraignment, release, and age note (Noozhawk, Dec. 21; KEYT, Dec. 22; New York Post, Dec. 21): Booked on $70,000 bail per Sheriff's logs cited by Noozhawk. On Monday, Dec. 21, Inda Karlsen pleaded not guilty to all 32 felony counts. Following a pretrial services recommendation, Superior Court Judge Stephen Foley ordered her released with a condition prohibiting her from acting in a fiduciary capacity for any person or entity while the case is pending. Age is reported as 47 by Noozhawk and 46 by the New York Post.",
            "url": NOOZ_DEC21,
        },
        {
            "label": "REPORTED",
            "text": "Resignation call (Santa Barbara Independent & New York Post, Dec. 22, 2026): On Dec. 22, the Santa Barbara County Democratic Party urged Inda Karlsen to resign from the school board, weeks after endorsing her candidacy. No race, ethnicity, or nationality is stated here because no credible outlet checked reported it as a verified fact.",
            "url": NYP_DEC22,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 23, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and found 1 outlet covering the case: New York Post (Dec. 21, 2026, 6:08 p.m. ET; follow-up Dec. 22, 3:14 p.m. ET). Zero of 22 legacy national outlets — including the Los Angeles Times — were found. Not found is a data point, not proof, and says nothing about why.",
            "url": NYP_DEC21,
        },
    ],
    "developments": [
        {
            "date": "2026-12-15",
            "text": "REPORTED: Jacqueline Inda Karlsen is sworn in to the Santa Barbara Unified School District Board of Trustees. (Noozhawk; Santa Barbara Independent)",
            "url": NOOZ_DEC21,
        },
        {
            "date": "2026-12-17",
            "text": "DOCUMENTED: Arrested alongside two adult co-defendants (Jennifer Marie Sanchez and Gerardo F. Menchaca) on 32 felony counts involving alleged public-funds misappropriation, forgery, grand theft, identity theft, insurance fraud, and failure to file an income tax return. Booked into Santa Barbara County Main Jail on $70,000 bail. (Santa Barbara Independent; Noozhawk)",
            "url": INDEP_DEC18,
        },
        {
            "date": "2026-12-18",
            "text": "REPORTED: Local outlets (Santa Barbara Independent, Noozhawk, Santa Barbara News-Press) report the arrest and 32 felony charges. (Santa Barbara Independent; Noozhawk)",
            "url": INDEP_DEC18,
        },
        {
            "date": "2026-12-21",
            "text": "REPORTED: Inda Karlsen pleads not guilty to all 32 felony counts and is released from custody with a court condition barring her from acting in a fiduciary capacity. The New York Post publishes the first — and only — story found among the 32 tracked national outlets (6:08 p.m. ET). (Noozhawk; KEYT; New York Post)",
            "url": NYP_DEC21,
        },
        {
            "date": "2026-12-22",
            "text": "REPORTED: The Santa Barbara County Democratic Party calls on Inda Karlsen to resign from the school board; KEYT airs details from Deputy DA Brian Cota on the nearly $65,000 in alleged fraudulent invoices and >$40,000 paid out. New York Post publishes a follow-up (3:14 p.m. ET). (KEYT; New York Post; Santa Barbara Independent)",
            "url": KEYT_DEC22,
        },
    ],
    "commentary": [
        {"label": "Santa Barbara Independent (Dec. 18, 2026): Arrested on 32 Felony Charges", "url": INDEP_DEC18},
        {"label": "Noozhawk (Dec. 21, 2026): Pleads Not Guilty to Grand Theft, Insurance Fraud", "url": NOOZ_DEC21},
        {"label": "New York Post (Dec. 21, 2026): New Santa Barbara trustee arrested on 32 felony charges", "url": NYP_DEC21},
        {"label": "KEYT News Channel 3-12 (Dec. 22, 2026): Pleads Not Guilty to 32 Felony Charges", "url": KEYT_DEC22},
        {"label": "New York Post (Dec. 22, 2026): School board member urged to resign after felony charges", "url": NYP_DEC22},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "sb-da",
            "org": "Santa Barbara County District Attorney's Office",
            "emails": [],
            "phones": [{"value": "(805) 568-2300", "role": "main / victim services", "source_url": SB_DA, "checked": "2026-12-23"}],
            "urls": [{"label": "Official website (1112 Santa Barbara St., Santa Barbara, CA 93101)", "url": SB_DA}],
        },
    ],
    "action": {
        "text": "Submit lawful public-records requests (California Public Records Act) or attend public Santa Barbara Unified School District board meetings to ask about fiduciary oversight, conflict-of-interest policies, and the county Behavioral Wellness vendor-auditing process. All defendants are presumed innocent unless proven guilty. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Santa Barbara County District Attorney's Office", "url": SB_DA},
        ],
    },
    "method": "Day 0 = Dec. 17, 2026 (arrest). Local first-found times come from article publish timestamps. All 32 tracked national outlets (34 domains) were checked Dec. 23, 2026 via Google News RSS (0 errors) plus web search cross-checks. Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED jacqueline-inda-karlsen")
else:
    cs["cases"].append(entry)
    print("APPENDED jacqueline-inda-karlsen")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
