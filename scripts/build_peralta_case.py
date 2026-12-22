"""Build the Elke Peralta (South Hackensack, NJ / Woodbury, NY) case file (idempotent).
Day 0 = 2026-12-12 (last seen entering motel room). ICE detainer reported Dec. 21, 2026.
32 tracked national outlets checked Dec. 22, 2026 via Google News RSS (0 errors after retry) + web search cross-checks."""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

TAP_DEC18 = "https://www.tapinto.net/towns/hackensack/sections/the-demarco-report/articles/body-of-south-hackensack-motel-murder-victim-found-bf-from-hackensack-charged"
NJ1015_DEC18 = "https://nj1015.com/sanchez-cordova-murder-charge/"
NYP_DEC19 = "https://nypost.com/2026/12/19/us-news/illegal-immigrant-charged-with-killing-mother-of-his-child-in-nj-motel-room/"
NJCOM_DEC21 = "https://www.nj.com/bergen/2026/12/ice-targets-nj-murder-suspect-who-allegedly-killed-woman-in-motel-hid-body-in-ny-woods.html"
BCPO_ADDR = "https://www.bcpo.net/address/"

DAY0 = datetime.date(2026, 12, 12)
def da(d): return (datetime.date.fromisoformat(d[:10]) - DAY0).days

NOT_FOUND = 'Not found in Dec. 22, 2026 Google News site: searches ("Elke Peralta") and web search cross-checks ("Elke Peralta"; "Jose Sanchez Cordova"). Not found is a data point, not proof, and says nothing about why.'

NAT_LIST = [
    ("nypost","New York Post"),("fox","Fox News"),("cbs","CBS News"),("nyt","The New York Times"),
    ("usatoday","USA Today"),("abc","ABC News"),("newsweek","Newsweek"),("dailywire","The Daily Wire"),
    ("nbc","NBC News"),("washtimes","The Washington Times"),("guardian","The Guardian (US edition)"),("cnn","CNN"),
    ("breitbart","Breitbart News"),("ap","Associated Press"),("reuters","Reuters"),("msnow","MS NOW (formerly MSNBC)"),
    ("npr","NPR"),("pbs","PBS NewsHour"),("wsj","The Wall Street Journal"),("wapo","The Washington Post"),
    ("latimes","Los Angeles Times"),("politico","Politico"),("thehill","The Hill"),("axios","Axios"),
    ("bloomberg","Bloomberg"),("examiner","Washington Examiner"),("dailycaller","The Daily Caller"),("newsmax","Newsmax"),
    ("epoch","The Epoch Times"),("huffpost","HuffPost"),("time","TIME"),("bi","Business Insider"),
]

rows = [
    {"outlet_id": None, "outlet": "TAPinto Hackensack", "scope": "local", "first": "2026-12-18T16:43:00-05:00", "title": "Body Of South Hackensack Motel Murder Victim Found, BF From Hackensack Charged", "url": TAP_DEC18, "days_after": da("2026-12-18"), "how": "article page (Dec. 18, 2026, 4:43 p.m.)"},
    {"outlet_id": None, "outlet": "New Jersey 101.5", "scope": "local", "first": "2026-12-18T00:00:00-05:00", "title": "South Hackensack murder suspect faces ICE detainer (updated from Dec. 18 report)", "url": NJ1015_DEC18, "days_after": da("2026-12-18"), "how": "article page (published Dec. 18, 2026)"},
    {"outlet_id": None, "outlet": "NJ.com", "scope": "local", "first": "2026-12-21T09:37:00-05:00", "title": "ICE targets N.J. murder suspect who allegedly killed woman in motel, hid body in N.Y. woods", "url": NJCOM_DEC21, "days_after": da("2026-12-21"), "how": "search excerpt timestamp (Dec. 21, 2026, 2:37 p.m. UTC)"},
]
for oid, oname in NAT_LIST:
    if oid == "nypost":
        rows.append({"outlet_id": oid, "outlet": oname, "scope": "national", "first": "2026-12-19T14:56:00-05:00", "title": "Illegal immigrant accused of killing mother of his child in NJ motel room, dumping body in NY", "url": NYP_DEC19, "days_after": da("2026-12-19"), "how": "article page (Dec. 19, 2026, updated 2:56 p.m. ET); missed by Google News RSS, found via web search"})
    else:
        rows.append({"outlet_id": oid, "outlet": oname, "scope": "national", "first": None, "title": "", "url": "", "days_after": None, "note": NOT_FOUND})

case = {
    "id": "elke-peralta",
    "times": True,
    "share": "Elke Peralta, 42, was last seen entering a South Hackensack, N.J. motel on Dec. 12, 2026; her body was found in Woodbury, N.Y. woods Dec. 17. DHS says the accused is a Peruvian national who overstayed a 1996 temporary entry; ICE lodged a detainer Dec. 21. 1 of 32 tracked national outlets covered it. See the record:",
    "person": "Elke Peralta",
    "late_after": 3,
    "score": False,
    "date": "2026-12-12",
    "title": "Found Fifty Miles Away: Elke Peralta",
    "hero": "On Dec. 12, 2026, Elke Peralta, 42, of Elizabeth, New Jersey, was last seen entering a Knights Inn room in South Hackensack with her partner, Jose D. Sanchez Cordova, 42. Investigators found her body five days later in a wooded area of Woodbury, New York, nearly 50 miles away. DHS states Sanchez Cordova is a Peruvian national who overstayed a 1996 temporary entry; ICE lodged a detainer on Dec. 21.",
    "summary": "Elke Peralta, 42, of Elizabeth, New Jersey, was last seen entering a Knights Inn room in South Hackensack on Dec. 12, 2026, with Jose D. Sanchez Cordova, 42, of Hackensack. After a missing-person report and a multi-agency search involving 15 agencies including the FBI, investigators found her body on Dec. 17 in a wooded area of Woodbury, New York. Sanchez Cordova was arrested Dec. 16 and charged with first-degree murder, second-degree desecration of human remains, and two counts of hindering; he is charged, not convicted. DHS says he is a Peruvian national who entered through Newark in 1996 on a temporary stay and remained unlawfully; ICE lodged a detainer Dec. 21. Across 32 tracked national outlets checked Dec. 22, 2026, 1 had a story found (New York Post, Dec. 19) and 31 had no story found.",
    "facts": [
        {"label": "DOCUMENTED", "text": "Charges and body discovery (Bergen County Prosecutor Mark Musella, as reported by TAPinto Dec. 18, NJ 101.5 Dec. 18, and NY Post Dec. 19): Jose D. Sanchez Cordova, 42, of Hackensack, was arrested Dec. 16, 2026, and charged with first-degree murder, second-degree desecration of human remains, and two counts of hindering an investigation. Peralta's body was found Dec. 17 in a wooded area of Woodbury, New York, roughly 50 miles from the Knights Inn on Route 46 in South Hackensack. Charged, not convicted.", "url": TAP_DEC18},
        {"label": "REPORTED", "text": "Surveillance and investigation (affidavit cited by NJ 101.5, Dec. 18; prosecutors cited by NY Post, Dec. 19): surveillance footage showed Sanchez Cordova and Peralta entering a Knights Inn room on Dec. 12; hours later he was seen carrying a large object wrapped in a sheet out to a black Toyota Tacoma. Cellphone records and automated license plate readers were used to trace the vehicle's movements across New Jersey and New York.", "url": NJ1015_DEC18},
        {"label": "REPORTED", "text": "DHS nationality statement and ICE detainer (New York Post, Dec. 19; NJ.com, Dec. 21): a DHS spokesperson told the Post that Sanchez Cordova is a Peruvian national who entered the U.S. through Newark, New Jersey, in 1996 'with permission to stay for a temporary period' and remained unlawfully. On Dec. 21, 2026, NJ.com reported that ICE lodged a detainer against him at Bergen County Jail. No prior arrest or bail-release record is documented in these reports.", "url": NYP_DEC19},
        {"label": "UNPROVEN", "text": "Cause of death: prosecutors had not publicly released Peralta's cause of death as of Dec. 19, 2026. (New York Post)", "url": NYP_DEC19},
        {"label": "REPORTED", "text": "Media malfeasance: what the record shows — checked Dec. 22, 2026 across 32 tracked national outlets via Google News site: searches (0 errors after retrying MS NOW and Politico) and web search cross-checks. One tracked national outlet had a story found: the New York Post (Dec. 19, 2026, updated 2:56 p.m. ET). No story was found at the other 31 tracked national outlets. These are search results, not proof of absence, and say nothing about why.", "url": NYP_DEC19},
    ],
    "developments": [
        {"date": "2026-12-12", "text": "REPORTED: Elke Peralta, 42, is seen on surveillance entering a Knights Inn room in South Hackensack, N.J., with Jose D. Sanchez Cordova, 42; hours later he is seen carrying a large sheet-wrapped object to his truck. (NJ 101.5; NY Post)", "url": NJ1015_DEC18},
        {"date": "2026-12-16", "text": "REPORTED: Sanchez Cordova is arrested at a Weehawken home and charged with first-degree murder, second-degree desecration of human remains, and two counts of hindering. Charged, not convicted. (NY Post; TAPinto)", "url": NYP_DEC19},
        {"date": "2026-12-17", "text": "DOCUMENTED: Investigators discover Peralta's body in a wooded area of Woodbury, N.Y. (Bergen County Prosecutor, via TAPinto Dec. 18)", "url": TAP_DEC18},
        {"date": "2026-12-19", "text": "REPORTED: The New York Post publishes the first (and only) tracked national outlet story found, quoting DHS on Sanchez Cordova's 1996 temporary entry from Peru. (NY Post)", "url": NYP_DEC19},
        {"date": "2026-12-21", "text": "REPORTED: ICE lodges a detainer against Sanchez Cordova at Bergen County Jail. (NJ.com; NJ 101.5)", "url": NJCOM_DEC21},
    ],
    "commentary": [
        {"label": "TAPinto Hackensack (Dec. 18, 2026): Body Of South Hackensack Motel Murder Victim Found", "url": TAP_DEC18},
        {"label": "New Jersey 101.5 (Dec. 18, 2026): South Hackensack murder suspect faces ICE detainer", "url": NJ1015_DEC18},
        {"label": "New York Post (Dec. 19, 2026): Illegal immigrant accused of killing mother of his child in NJ motel room", "url": NYP_DEC19},
        {"label": "NJ.com (Dec. 21, 2026): ICE targets N.J. murder suspect", "url": NJCOM_DEC21},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "bergen-prosecutor", "org": "Bergen County Prosecutor's Office", "emails": [], "phones": [{"value": "201-226-5500", "role": "main", "source_url": BCPO_ADDR, "checked": "2026-12-22"}, {"value": "201-226-5532", "role": "crime tips", "source_url": BCPO_ADDR, "checked": "2026-12-22"}], "urls": [{"label": "Contact / address (Two Bergen County Plaza, Hackensack, NJ 07601)", "url": BCPO_ADDR}]},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and New Jersey state legislators if you live in New Jersey, and ask how ICE detainers are handled at county jails and what policies govern cooperation on serious felony arrests. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "New Jersey Legislature (njleg.state.nj.us)", "url": "https://www.njleg.state.nj.us/"},
        ],
    },
    "method": "Local first-found times come from article publish timestamps and search excerpt metadata. All 32 tracked national outlets were checked Dec. 22, 2026 via Google News site: searches (Elke Peralta; 0 errors after retrying MS NOW and Politico) and web search cross-checks. 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and says nothing about why. Day 0 = Dec. 12, 2026, when Peralta was last seen entering the South Hackensack motel. Jose D. Sanchez Cordova is charged, not convicted. Nationality is reported only from DHS statements quoted in published reports; race is not stated. No photos are used, and no minor is named or pictured. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("elke-peralta ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
