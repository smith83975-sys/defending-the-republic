"""Build the Baltimore, MD / Former Officers Mordechai Mandelbaum & Menachem Rosenbloom case file (idempotent).
Day 0 = 2026-12-16 (sentencing date; State's Attorney press release published Dec. 16, 2026; Davis Vanguard pickup Dec. 24, 2026).
32 tracked national outlets checked Dec. 25, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found nationally (the single cbsnews.com hit is local affiliate CBS Baltimore)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

SA_PR_16 = "https://www.stattorney.org/news-media/press-releases/former-baltimore-police-officers-sentenced-incarceration-charges"
BANNER_16 = "https://www.thebanner.com/community/criminal-justice/baltimore-police-officers-misconduct-sentencing-GMR424PDANBMDNAQGY4LR6RNKI/"
WBAL_17 = "https://www.wbal.com/baltimore-police-terminates-two-officers-after-judge-sentences-them-in-false-report-case"
CBS_BALT_OCT = "https://www.cbsnews.com/baltimore/news/baltimore-police-officers-convicted-assault-false-statements-misconduct/"
DAVIS_24 = "https://davisvanguard.org/2026/12/baltimore-ex-officers-sentenced/"
SA_CONTACT = "https://www.stattorney.org/office/contact"
BPD_COMPLAINT = "https://www.baltimorepolice.org/how-to-file-police-complaint"

NOT_FOUND = 'Not found in Dec. 25, 2026 Google News site: searches ("Mordechai Mandelbaum" OR "Menachem Rosenbloom"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "Baltimore City State's Attorney's Office (primary)", "scope": "local", "first": "2026-12-16T00:00:00-05:00",
     "title": "Former Baltimore Police Officers Sentenced to Incarceration for Charges Including Assault, False Report, False Statement, and Misconduct",
     "url": SA_PR_16, "days_after": 0, "how": "official press release dated Dec. 16, 2026"},
    {"outlet_id": None, "outlet": "CBS Baltimore (local affiliate)", "scope": "local", "first": "2026-12-16T12:41:00-05:00",
     "title": "Baltimore police officers sentenced to prison time and fired for falsely reporting assault during chase",
     "url": CBS_BALT_OCT, "days_after": 0, "how": "Google News RSS pubDate (2026-12-16 17:41 UTC / 12:41 p.m. ET); local CBS Baltimore affiliate (linked URL is Oct. 14 conviction coverage)"},
    {"outlet_id": None, "outlet": "The Baltimore Banner", "scope": "local", "first": "2026-12-16T16:36:00-05:00",
     "title": "2 Baltimore Police officers receive rare jail sentences in excessive force cover-up",
     "url": BANNER_16, "days_after": 0, "how": "article publish timestamp (Dec. 16, 2026, 4:36 p.m. EST; updated Dec. 17, 6:25 p.m. EST)"},
    {"outlet_id": None, "outlet": "WBAL-TV 11 (Baltimore)", "scope": "local", "first": "2026-12-16T18:15:00-05:00",
     "title": "Baltimore police terminates 2 officers after judge sentences them in false report case",
     "url": WBAL_17, "days_after": 0, "how": "Google News RSS pubDate (2026-12-16 23:15 UTC / 6:15 p.m. ET); article dated Dec. 17, 2026"},
    {"outlet_id": None, "outlet": "Davis Vanguard", "scope": "local", "first": "2026-12-24T06:10:00-05:00",
     "title": "Former Baltimore Police Officers Sentenced to Jail for Assault and False Reporting",
     "url": DAVIS_24, "days_after": 8, "how": "Google News RSS pubDate (2026-12-24 11:10 UTC / 6:10 a.m. ET); specialty justice publication"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
     "days_after": None, "how": NOT_FOUND + (" (Note: the cbsnews.com Google News hits are local CBS Baltimore affiliate reports, counted under local coverage above.)" if oid == "cbs" else "")}
    for oid, name in NAT_LIST
]

entry = {
    "id": "baltimore-false-report-officers",
    "times": True,
    "share": "Two former Baltimore Police officers were sentenced to jail Dec. 16, 2026 and fired after body-camera footage contradicted their official reports — one fell on his own during a foot chase and falsely claimed the suspect tripped and kicked him; the other pepper-sprayed the surrendering man four times and filed a false Use of Force statement. 0 of 32 tracked national outlets covered it nationally as of Dec. 25, 2026.",
    "person": "Former BPD Officers Mordechai Mandelbaum & Menachem Rosenbloom (convicted Oct. 14, 2026; sentenced Dec. 16, 2026)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-16",
    "title": "Tripped, Lied, Pepper-Sprayed: Two Baltimore Officers Jailed for False Reports",
    "hero": "On Dec. 16, 2026, Baltimore Circuit Judge Lynn Stewart Mays sentenced two Baltimore Police officers to incarceration for filing false official reports and assaulting a surrendering man during a June 26, 2025 East Baltimore incident. According to the Baltimore City State's Attorney's Office, Officer Mordechai Mandelbaum lost his balance and fell on a sidewalk during a foot chase, then falsely told his partner, a sergeant (at least three times), and a medic that the man tripped and kicked him. Officer Menachem Rosenbloom broadcast an assault-on-police call, pepper-sprayed the man directly in the face while both hands were raised in surrender and three more times on the ground, and filed a Use of Force Statement claiming the man tried to scale a 20-foot wall and had been reported as kicking/tripping Mandelbaum. Both were convicted Oct. 14, 2026, sentenced Dec. 16, and moved to termination by BPD Commissioner Richard Worley. Checked Dec. 25, 2026: 0 of 32 tracked national outlets ran a national report (the cbsnews.com hits are local CBS Baltimore affiliate reports).",
    "summary": "Official court records and a Dec. 16, 2026 Baltimore City State's Attorney press release document two police officers convicted of filing false assault claims, lying in a Use of Force Statement, and pepper-spraying a surrendering man four times. Both were sentenced to jail and terminated. Local Baltimore media covered the sentencing; Davis Vanguard picked it up Dec. 24; 0 of 32 tracked national outlets published a national story as of Dec. 25, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The June 26, 2025 false-report incident (Baltimore City State's Attorney press release, Dec. 16, 2026): In the 700 block of E. Chase Street, Officers Mordechai Mandelbaum and Menachem Rosenbloom pursued a man on foot after noticing he had left two young children unattended. Court documents state Mandelbaum ran a few steps, lost his balance, and fell onto the sidewalk — then falsely told Rosenbloom the man 'tripped' him and 'kicked' his foot. Rosenbloom radioed that the man would be charged with '10-30 for assault on police.'",
            "url": SA_PR_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Assault on a surrendering man and false official paperwork (Baltimore City State's Attorney press release, Dec. 16, 2026): When Rosenbloom located the man standing behind residential buildings with both hands raised in surrender, he deployed OC pepper spray directly into the man's face and sprayed him three more times after he complied and got on the ground. Relying on the false radio call, arriving Officer William Miller drew his service weapon and wrote in his Use of Force Review Statement: 'The man had already assaulted another officer previously when trying to flee on foot on East Chase Street.' Afterwards, Mandelbaum told Rosenbloom, 'On camera, I appreciate you for avenging me.' Mandelbaum repeated the false 'kicked him' claim to Sgt. Steven Langher at least three times and to an on-scene medic. Rosenbloom's written Use of Force Statement falsely claimed the man tried to climb a 20-foot wall and noted Mandelbaum's report of being kicked and tripped.",
            "url": SA_PR_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Convictions, sentences, and termination (State's Attorney press release & WBAL-TV, Dec. 16–17, 2026): Indicted in March 2026, both officers were convicted in a bench trial before Circuit Court Judge Lynn Stewart Mays on Oct. 14, 2026. On Dec. 16, 2026, Judge Mays sentenced Mandelbaum to six months of incarceration plus two years of probation (False Statement, False Report, two counts of Misconduct in Office) and Rosenbloom to two years with all but nine months suspended plus four years of probation (Second-Degree Assault, one count of Misconduct in Office). BPD Commissioner Richard Worley moved to terminate both officers following sentencing.",
            "url": SA_PR_16,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 25, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published a national report. The hits on cbsnews.com are local CBS Baltimore affiliate reports, counted under local coverage. Coverage appeared from the Baltimore City State's Attorney's Office, The Baltimore Banner, WBAL-TV 11, WBFF, CBS Baltimore, Daily Voice (Dec. 17), and Davis Vanguard (Dec. 24). Absence from Google News is a data point, not proof, and does not establish why an outlet did not publish. No race, ethnicity, or nationality is stated here. No Targets. Just Truth.",
            "url": SA_PR_16,
        },
    ],
    "developments": [
        {
            "date": "2025-06-26",
            "text": "DOCUMENTED: Incident in the 700 block of E. Chase Street, East Baltimore. Mandelbaum falls during foot pursuit and falsely reports being tripped and kicked; Rosenbloom pepper-sprays the surrendering man four times and files a false Use of Force Statement. (Baltimore City State's Attorney)",
            "url": SA_PR_16,
        },
        {
            "date": "2026-03-01",
            "text": "DOCUMENTED: Officers indicted in March 2026 on assault, false report, and misconduct charges (exact day cited as March 30, 2026 in CBS Baltimore archive headline). (WBAL-TV; CBS Baltimore)",
            "url": WBAL_17,
        },
        {
            "date": "2026-10-14",
            "text": "DOCUMENTED: Circuit Court Judge Lynn Stewart Mays convicts both officers in a bench trial on charges including false statement, false report, second-degree assault, and misconduct in office. (Baltimore City State's Attorney; CBS Baltimore)",
            "url": SA_PR_16,
        },
        {
            "date": "2026-12-16",
            "text": "DOCUMENTED: Judge Mays sentences Mandelbaum to 6 months incarceration + 2 years probation and Rosenbloom to 2 years (all but 9 months suspended) + 4 years probation. BPD Commissioner Richard Worley moves to terminate both officers. (Baltimore City State's Attorney; The Baltimore Banner; WBAL-TV)",
            "url": BANNER_16,
        },
        {
            "date": "2026-12-24",
            "text": "REPORTED: Davis Vanguard publishes a follow-up report highlighting the jail sentences for assault and false reporting. Tracked national outlet count remains 0 of 32. (Davis Vanguard)",
            "url": DAVIS_24,
        },
    ],
    "commentary": [
        {"label": "Baltimore City State's Attorney (Dec. 16, 2026): Official sentencing press release", "url": SA_PR_16},
        {"label": "The Baltimore Banner (Dec. 16, 2026): 2 Baltimore Police officers receive rare jail sentences in excessive force cover-up", "url": BANNER_16},
        {"label": "WBAL-TV 11 (Dec. 17, 2026): Baltimore police terminates 2 officers after judge sentences them in false report case", "url": WBAL_17},
        {"label": "CBS Baltimore local affiliate (Oct. 14, 2026): Officers convicted of misconduct charges", "url": CBS_BALT_OCT},
        {"label": "Davis Vanguard (Dec. 24, 2026): Former Baltimore Police Officers Sentenced to Jail for Assault and False Reporting", "url": DAVIS_24},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "baltimore-sa",
            "org": "Office of the State's Attorney for Baltimore City",
            "emails": [
                {"value": "mail@stattorney.org", "role": "general office", "source_url": SA_CONTACT, "checked": "2026-12-25"},
            ],
            "phones": [
                {"value": "443-984-6000", "role": "main office (Mon–Fri 8:30 a.m.–4:30 p.m. ET)", "source_url": SA_CONTACT, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Official Contact Page", "url": SA_CONTACT}],
        },
        {
            "id": "bpd-complaints",
            "org": "Baltimore Police Department — Public Integrity / Complaint Portal",
            "emails": [],
            "phones": [],
            "urls": [{"label": "How to File a Police Complaint", "url": BPD_COMPLAINT}],
        },
    ],
    "action": {
        "text": "Maryland residents may submit courteous requests under the Maryland Public Information Act (Md. Code, Gen. Prov. § 4-101 et seq.) to the Baltimore Police Department or the Baltimore City State's Attorney's Office regarding Brady/Giglio disclosure reviews of prior cases handled by convicted officers. Never harass or threaten any individual. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Baltimore City State's Attorney — Contact", "url": SA_CONTACT},
            {"label": "Baltimore Police Department — Complaint Portal", "url": BPD_COMPLAINT},
        ],
    },
    "method": "Day 0 = Dec. 16, 2026 (sentencing and official State's Attorney press release). All 32 tracked national outlets (34 domains) were checked Dec. 25, 2026 via Google News RSS (0 errors, 0 national hits; cbsnews.com hits are local CBS Baltimore affiliate reports). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am4", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED baltimore-false-report-officers")
else:
    cs["cases"].append(entry)
    print("APPENDED baltimore-false-report-officers")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
