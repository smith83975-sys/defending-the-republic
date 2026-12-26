"""Build the Pismo Beach Pier / San Luis Obispo County, CA / Daniel Jacob Santillana case file (idempotent).
Day 0 = 2026-12-21 (sentencing day; judge stayed 5-year jury-found gang enhancement in fatal shooting of Gustavo Aquino).
32 tracked national outlets checked Dec. 26, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

DA_SENT = "https://www.slocounty.ca.gov/departments/district-attorney/latest-news/2026/december-2026/hanford-gang-member-sentenced-to-three-years-in-fatal-pismo-beach-pier-shooting-of-gustavo-aquino-af"
DA_NOV = "https://www.slocounty.ca.gov/departments/district-attorney/latest-news/2026/november/jury-convicts-hanford-gang-member-in-fatal-pismo-beach-pier-shooting-of-gustavo-aquino"
DA_HOME = "https://www.slocounty.ca.gov/departments/district-attorney"
KMPH_21 = "https://kmph.com/news/local/hanford-man-gets-3-years-for-aiding-pismo-pier-fatal-shooting-gang-enhancements-denied"
SACBEE_21 = "https://www.sacbee.com/news/california/article318666291.html"
EDHAT_25 = "https://www.edhat.com/slo/news/daniel-jacob-santillana-pismo-beach-shooting-sentenced/"
KSBY_NOV = "https://www.ksby.com/pismo-beach/jury-convicts-hanford-gang-member-in-pismo-beach-pier-shooting-case"
PISMO_PD = "https://pismobeach.org/Directory.aspx?did=7"
SLO_COURT = "https://www.slo.courts.ca.gov/general-information/location-contact-info"

NOT_FOUND = 'Not found in Dec. 26, 2026 Google News site: searches ("Daniel Jacob Santillana" OR "Daniel Santillana" OR ("Gustavo Aquino" "Pismo")). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "San Luis Obispo County DA (official .gov)", "scope": "local", "first": "2026-11-19T16:26:00-08:00",
     "title": "Jury Convicts Hanford Gang Member in Fatal Pismo Beach Pier Shooting of Gustavo Aquino",
     "url": DA_NOV, "days_after": -32, "how": "official press release timestamp (Nov. 19, 2026, 4:26 p.m. PST)"},
    {"outlet_id": None, "outlet": "San Luis Obispo County DA (official .gov)", "scope": "local", "first": "2026-12-21T12:37:00-08:00",
     "title": "Hanford Gang Member Sentenced to Three Years in Fatal Pismo Beach Pier Shooting of Gustavo Aquino After Judge Stays Gang Enhancement Punishment",
     "url": DA_SENT, "days_after": 0, "how": "official press release timestamp (Dec. 21, 2026, 12:37 p.m. PST)"},
    {"outlet_id": None, "outlet": "KMPH Fox 26 (Fresno, CA)", "scope": "local", "first": "2026-12-21T16:11:00-08:00",
     "title": "Hanford man gets 3 years for aiding Pismo Pier fatal shooting; gang enhancements denied",
     "url": KMPH_21, "days_after": 0, "how": "article publish timestamp (Dec. 21, 2026, 4:11 p.m. PST)"},
    {"outlet_id": None, "outlet": "The Sacramento Bee (regional CA daily)", "scope": "local", "first": "2026-12-21",
     "title": "SLO County DA criticizes lenient sentence in gang shooting",
     "url": SACBEE_21, "days_after": 0, "how": "search index publish date (Dec. 21, 2026)"},
    {"outlet_id": None, "outlet": "edhat (Santa Barbara / SLO, CA)", "scope": "local", "first": "2026-12-25",
     "title": "Hanford Man Gets 3 Years in Pismo Beach Pier Shooting as Judge Stays Gang Term",
     "url": EDHAT_25, "days_after": 4, "how": "republished official SLO DA press release (Dec. 25, 2026)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND}
    for oid, name in NAT_LIST
]

entry = {
    "id": "daniel-santillana-pismo-beach",
    "times": True,
    "share": "A jury unanimously convicted Hanford gang member Daniel Jacob Santillana of felony assault with a semiautomatic firearm and a gang enhancement for aiding the fatal 2023 Pismo Beach Pier shooting of Gustavo Aquino — while on probation for a gun felony, before two more felony gun convictions. On Dec. 21, 2026, Judge Rita C. Federman stayed the 5-year gang term despite both the DA and Probation recommending 8 years, imposing 3 years (312 days credited). 0 of 32 tracked national outlets found.",
    "person": "Gustavo Aquino (victim); Daniel Jacob Santillana, 22 (convicted; DOB 03/19/2004); juvenile shooter unnamed (adjudicated separately)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-21",
    "title": "Three Years After Jury Found Gang Enhancement True in Fatal Pier Shooting: Pismo Beach, CA",
    "hero": "On Feb. 18, 2023, Gustavo Aquino was sitting near the Pismo Beach Pier restrooms with his wife when a group confronted him and a juvenile companion retrieved a handgun and fatally shot him. A San Luis Obispo County jury convicted Daniel Jacob Santillana — who aided the attack while on probation for a 2022 gun felony, then racked up two more felony gun convictions in 2025 — of assault with a semiautomatic firearm and unanimously found a Norteño criminal street gang enhancement true. Both the District Attorney and the Probation Department (which rated Santillana high-risk to reoffend) independently recommended 8 years in prison. On Dec. 21, 2026, Judge Rita C. Federman stayed the 5-year gang enhancement and imposed the 3-year low term, with 312 days credit for time served. Juvenile shooter unnamed. Checked Dec. 26, 2026: 0 of 32 tracked national outlets found.",
    "summary": "On Dec. 21, 2026, SLO County Superior Court Judge Rita C. Federman sentenced convicted Hanford gang member Daniel Jacob Santillana, 22, to 3 years in state prison (312 days credited) for aiding and abetting the fatal Feb. 18, 2023 Pismo Beach Pier shooting of Gustavo Aquino. Both the District Attorney and Probation Department independently recommended 8 years (3-year base plus the jury-found 5-year gang enhancement). 0 of 32 tracked national outlets found.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The Feb. 18, 2023 fatal shooting (SLO County DA official releases & KMPH Fox 26): Shortly before 11:45 p.m. on Feb. 18, 2023, Santillana (then 18) and others traveled from the Central Valley to Pismo Beach. Santillana and two others approached Gustavo Aquino, who was sitting with his wife and others near the pier promenade restrooms. After a verbal argument, a juvenile companion retrieved a semiautomatic handgun from their pickup truck and fired. After the first shot, Santillana advanced and threw a punch at Aquino; the juvenile fired additional shots, and the group fled. Aquino died early Feb. 19, 2023. The juvenile shooter — not named here — was held accountable in separate juvenile court proceedings.",
            "url": DA_SENT,
        },
        {
            "label": "DOCUMENTED",
            "text": "Conviction and prior/subsequent gun felonies (SLO County DA Dec. 21 release): Jurors convicted Santillana of assault with a semiautomatic firearm (Nov. 16, 2026) and unanimously found true the Norteño criminal street gang enhancement under Cal. Penal Code § 186.22(b)(1)(B) and great violence/great bodily harm (Nov. 19, 2026; note: the DA's Nov. 19 press release announced the verdict). Official record lists three felony firearm-possession convictions: Aug. 8, 2022 (Hanford, concealed firearm, 2 yrs probation — active during the 2023 shooting); June 9, 2025 (Hanford, felon in possession, probation); and Aug. 21, 2025 (Hanford, felon in possession, 16 months state prison). Two occurred after he was released from custody in this case. Probation's LS/CMI risk assessment placed him in the high-risk range to reoffend.",
            "url": DA_SENT,
        },
        {
            "label": "DOCUMENTED",
            "text": "Dec. 21, 2026 sentencing vs. DA & Probation recommendations (SLO County DA & KMPH): Assault with a semiautomatic firearm carries a 3-, 6-, or 9-year state prison range. Deputy DA Cameron M. Simoes and the Probation Department independently recommended 8 years (3-year low term plus the 5-year gang enhancement). Under Cal. Penal Code § 186.22(h), a court may withhold a gang enhancement only in 'an unusual case where the interests of justice would be served.' Judge Rita C. Federman relied on Santillana's youth (18 at the time) and defense-provided statements regarding childhood trauma to impose the 3-year low term and relied on those same factors again to stay the 5-year enhancement. Credit: 312 days served; remanded to CDCR. Defense counsel: court-appointed attorney Scott Taylor. Restitution hearing set for Feb. 23, 2027. DA Dan Dow said he was 'deeply disappointed and respectfully but firmly disagree[s].'",
            "url": DA_SENT,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 26, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published coverage. Coverage appeared from the SLO County DA (.gov), KMPH Fox 26 (Fresno), KSBY News, YourCentralValley.com, San Luis Obispo Tribune, News Channel 3-12, edhat, and regional California daily The Sacramento Bee (none in the 32 tracked national outlets). Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No race, ethnicity, or nationality is stated in the cited official releases or local reports. No Targets. Just Truth.",
            "url": KMPH_21,
        },
    ],
    "developments": [
        {
            "date": "2022-08-08",
            "text": "DOCUMENTED: Daniel Jacob Santillana convicted in Hanford of felony carrying a concealed firearm (Cal. Penal Code § 25400); placed on 2 years of probation. (SLO County DA)",
            "url": DA_SENT,
        },
        {
            "date": "2023-02-18",
            "text": "DOCUMENTED: While on probation, Santillana (then 18) confronts Gustavo Aquino on the Pismo Beach Pier promenade; juvenile companion (unnamed) fires a semiautomatic handgun. Aquino dies early Feb. 19, 2023. (SLO County DA)",
            "url": DA_SENT,
        },
        {
            "date": "2025-06-09",
            "text": "DOCUMENTED: Santillana convicted in Hanford of felony possession of a firearm by a convicted felon; granted probation. (SLO County DA)",
            "url": DA_SENT,
        },
        {
            "date": "2025-08-21",
            "text": "DOCUMENTED: Santillana convicted a third time (Hanford) of felony possession of a firearm by a convicted felon; sentenced to 16 months in state prison. (SLO County DA)",
            "url": DA_SENT,
        },
        {
            "date": "2026-11-19",
            "text": "DOCUMENTED: SLO County jury convicts Santillana of assault with a semiautomatic firearm (verdict date Nov. 16 per Dec. 21 DA release) and unanimously finds Norteño gang enhancement true (Nov. 19). (SLO County DA; KSBY)",
            "url": DA_NOV,
        },
        {
            "date": "2026-12-21",
            "text": "DOCUMENTED: Judge Rita C. Federman imposes 3-year low term and stays the 5-year gang enhancement despite DA and Probation both recommending 8 years; 312 days credited; remanded to CDCR. (SLO County DA; KMPH; Sacramento Bee)",
            "url": DA_SENT,
        },
        {
            "date": "2027-02-23",
            "text": "DOCUMENTED: Scheduled restitution hearing in San Luis Obispo County Superior Court. (SLO County DA Dec. 21 release)",
            "url": DA_SENT,
        },
    ],
    "commentary": [
        {"label": "SLO County DA (.gov, Dec. 21, 2026): Hanford gang member sentenced to 3 years after judge stays gang enhancement", "url": DA_SENT},
        {"label": "KMPH Fox 26 (Dec. 21, 2026): Hanford man gets 3 years for aiding Pismo Pier fatal shooting; gang enhancements denied", "url": KMPH_21},
        {"label": "The Sacramento Bee (Dec. 21, 2026): SLO County DA criticizes lenient sentence in gang shooting", "url": SACBEE_21},
        {"label": "edhat (Dec. 25, 2026): Republished SLO County DA sentencing release", "url": EDHAT_25},
        {"label": "SLO County DA (.gov, Nov. 19, 2026): Jury convicts Hanford gang member in fatal Pismo Beach Pier shooting", "url": DA_NOV},
        {"label": "KSBY News (Nov. 2026): Jury convicts Hanford gang member in Pismo Beach pier shooting case", "url": KSBY_NOV},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "slo-county-da",
            "org": "San Luis Obispo County District Attorney's Office (DA Dan Dow; ADA Eric J. Dobroth)",
            "emails": [],
            "phones": [
                {"value": "805-781-5819", "role": "Assistant District Attorney Eric J. Dobroth (listed media/case contact in Dec. 21 release)", "source_url": DA_SENT, "checked": "2026-12-26"},
                {"value": "805-781-5821", "role": "Victim Witness Assistance Center (toll-free 866-781-5821)", "source_url": DA_SENT, "checked": "2026-12-26"},
                {"value": "805-781-5000", "role": "County Phone Directory (1055 Monterey Street, San Luis Obispo, CA 93408)", "source_url": DA_HOME, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "Official SLO County DA Page", "url": DA_HOME}],
        },
        {
            "id": "slo-superior-court",
            "org": "San Luis Obispo County Superior Court (Criminal Branch)",
            "emails": [],
            "phones": [
                {"value": "805-706-3600", "role": "Criminal Branch (1050 Monterey Street, Rm 220, San Luis Obispo, CA 93408; phones Mon–Fri 8:30 a.m.–12 p.m.)", "source_url": SLO_COURT, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "SLO Superior Court Locations & Contact", "url": SLO_COURT}],
        },
        {
            "id": "pismo-beach-pd",
            "org": "Pismo Beach Police Department",
            "emails": [{"value": "pbpdadmin@pismobeach.org", "role": "Police Administration", "source_url": PISMO_PD, "checked": "2026-12-26"}],
            "phones": [
                {"value": "805-773-2208", "role": "Main / Non-Emergency Dispatch (1000 Bello Street, Pismo Beach, CA 93449)", "source_url": PISMO_PD, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "Pismo Beach PD Directory", "url": PISMO_PD}],
        },
    ],
    "action": {
        "text": "California citizens may submit courteous public-records requests regarding the sentencing minute order, court-approved gang-enhancement stay findings under Cal. Penal Code § 186.22(h), and the Feb. 23, 2027 restitution hearing schedule through the SLO County Superior Court Clerk, or contact their state legislators regarding California's sentencing and gang-enhancement statutes. Never harass or threaten any judge, attorney, or individual. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "SLO County DA (.gov)", "url": DA_HOME},
            {"label": "SLO Superior Court (.gov)", "url": SLO_COURT},
            {"label": "Pismo Beach PD (.gov)", "url": PISMO_PD},
        ],
    },
    "method": "Day 0 = Dec. 21, 2026 (sentencing date). All 32 tracked national outlets (34 domains) were checked Dec. 26, 2026 via Google News RSS (0 errors, 0 national hits). Not found is a data point, not proof, and says nothing about why. Juvenile shooter strictly unnamed. No race/ethnicity/nationality stated in cited official sources. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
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
