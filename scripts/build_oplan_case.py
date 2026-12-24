"""Build the Sherlyn Oplan (Boston, MA — South End) case file (idempotent).
Day 0 = 2026-12-20 (fatal stabbing of 42-year-old LAZ Parking security guard Sherlyn Oplan at the Traveler Street & North Frontage Road lot under I-93).
32 tracked national outlets checked Dec. 24, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found nationally (the single cbsnews.com hit is local affiliate CBS Boston)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

BOSTON_COM_21 = "https://www.boston.com/news/local-news/2026/12/21/security-guard-was-fatally-stabbed-at-south-end-parking-lot-where-he-worked-da-says/"
GLOBE_23 = "https://www.bostonglobe.com/2026/12/23/metro/south-end-fatal-stabbing-arrest/"
NBCB_23 = "https://www.nbcboston.com/news/local/boston-parking-lot-stabbing-arrest/4068079/"
BH_23 = "https://www.bostonherald.com/2026/12/23/south-end-stabbing-murder-suspect-arrested-suffolk-da/"
MDN_23 = "https://www.massdailynews.com/2026/12/23/ricardo-mercado-falero-murder-charge-boston-security-guard"
BH_WU_24 = "https://www.bostonherald.com/2026/12/24/michelle-wu-confirms-south-end-stabbing-site-is-mass-and-cass-drug-market-spillover-hot-spot/"
B25_24 = "https://www.boston25news.com/news/local/suspect-boston-security-guards-killing-was-out-bail-wearing-gps-monitor-prosecutors-say/BTQVIJK5D5AWDNCGM4DUDVQE6E/"
BH_24 = "https://www.bostonherald.com/2026/12/24/suspect-in-fatal-boston-stabbing-held-without-bail-was-out-on-bail-for-unrelated-stabbing/"
WCVB_24 = "https://www.wcvb.com/article/south-end-parking-lot-stabbing-arrest-1798122453/74790081"
GLOBE_24 = "https://www.bostonglobe.com/2026/12/24/metro/south-end-stabbing-suspect-prior-stabbing-case/"
CBS_BOSTON_24 = "https://www.cbsnews.com/boston/video/man-charged-with-murder-in-stabbing-death-of-security-guard-in-boston-parking-lot/"
SUFFOLK_DA = "https://www.suffolkdistrictattorney.com/about-the-office/contact-directions"
BPD_CONTACT = "https://police.boston.gov/directory"

NOT_FOUND = 'Not found in Dec. 24, 2026 Google News site: searches ("Sherlyn Oplan" OR "Ricardo Mercado Falero" OR "Mercado Falero"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "Boston.com", "scope": "local", "first": "2026-12-21T16:00:00-05:00",
     "title": "Security guard was fatally stabbed at South End parking lot where he worked, DA says",
     "url": BOSTON_COM_21, "days_after": 1, "how": "article date (Dec. 21, 2026)"},
    {"outlet_id": None, "outlet": "NBC Boston", "scope": "local", "first": "2026-12-23T15:42:00-05:00",
     "title": "Man arrested in deadly stabbing of security guard in Boston parking lot",
     "url": NBCB_23, "days_after": 3, "how": "article publish/update timestamp (Dec. 23, 2026, 3:42 p.m. EST)"},
    {"outlet_id": None, "outlet": "Boston Herald", "scope": "local", "first": "2026-12-23T15:36:00-05:00",
     "title": "South End stabbing murder suspect arrested: Suffolk DA",
     "url": BH_23, "days_after": 3, "how": "article publish timestamp (Dec. 23, 2026, 3:36 p.m. EST)"},
    {"outlet_id": None, "outlet": "The Boston Globe", "scope": "local", "first": "2026-12-23T18:00:00-05:00",
     "title": "Man arrested in fatal stabbing of security guard at South End parking lot",
     "url": GLOBE_23, "days_after": 3, "how": "article date (Dec. 23, 2026)"},
    {"outlet_id": None, "outlet": "Boston 25 News", "scope": "local", "first": "2026-12-24T12:47:00-05:00",
     "title": "Suspect in Boston security guard's killing was out on bail, wearing GPS monitor, prosecutors say",
     "url": B25_24, "days_after": 4, "how": "article publish timestamp (Dec. 24, 2026, 12:47 p.m. EST)"},
    {"outlet_id": None, "outlet": "Boston Herald", "scope": "local", "first": "2026-12-24T14:41:00-05:00",
     "title": "Suspect in fatal Boston stabbing held without bail, was out on bail for unrelated stabbing",
     "url": BH_24, "days_after": 4, "how": "article publish timestamp (Dec. 24, 2026, 2:41 p.m. EST)"},
    {"outlet_id": None, "outlet": "WCVB Channel 5 Boston", "scope": "local", "first": "2026-12-24T17:31:00-05:00",
     "title": "Boston man arraigned in fatal stabbing of security guard",
     "url": WCVB_24, "days_after": 4, "how": "article update timestamp (Dec. 24, 2026, 5:31 p.m. EST)"},
    {"outlet_id": None, "outlet": "CBS Boston (local affiliate)", "scope": "local", "first": "2026-12-24T17:25:00-05:00",
     "title": "Man charged with murder in stabbing death of security guard in Boston parking lot",
     "url": CBS_BOSTON_24, "days_after": 4, "how": "Google News RSS pubDate (2026-12-24T22:25:00Z); local affiliate video, not CBS News national"},
]

nat_tl = []
for oid, name in NAT_LIST:
    how = NOT_FOUND
    if oid == "cbs":
        how = 'Local affiliate only (CBS Boston video, cbsnews.com/boston/, Dec. 24, 2026, 22:25Z); no CBS News national story found in Dec. 24, 2026 Google News site: searches. Not found is a data point, not proof, and says nothing about why.'
    nat_tl.append({"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": how})

entry = {
    "id": "sherlyn-oplan",
    "times": True,
    "share": "Boston security guard Sherlyn Oplan, 42, was fatally stabbed Dec. 20, 2026 at a South End parking lot near a Mass & Cass spillover zone. On Dec. 24, prosecutors revealed the accused (45, wearing a GPS monitor) was out on bail for an unrelated stabbing — a judge had denied prosecutors' request to revoke bail after an August default. 0 of 32 tracked national outlets covered it as of Dec. 24, 2026.",
    "person": "Sherlyn Oplan (victim); Mercado Falero, 45 (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-20",
    "title": "Out on Bail for Another Stabbing, Wearing a GPS Monitor: Sherlyn Oplan",
    "hero": "Around 3 p.m. on Sunday, Dec. 20, 2026, 42-year-old LAZ Parking security guard Sherlyn Oplan was fatally stabbed in the abdomen at a parking lot at Traveler Street and North Frontage Road under Interstate 93 in Boston's South End. Prosecutors say surveillance video showed Oplan asking people to leave the area before a physical confrontation broke out. On Dec. 24, 2026, the accused — a 45-year-old Boston man named in court coverage as Ricardo Mercado Falero (Boston Globe, NBC Boston, Boston 25) and Roberto Mercado Falero / Roberto Falero (WCVB, Boston Herald body, Mass Daily News) — pleaded not guilty to murder and was ordered held without bail. Prosecutors revealed he was already awaiting trial in Suffolk Superior Court for an unrelated stabbing (trial set for August 2027), had defaulted on bail in August, and was wearing a court-ordered GPS monitor after a judge denied prosecutors' request to revoke his bail. Checked Dec. 24, 2026: 0 of 32 tracked national outlets ran a national story (only local affiliate CBS Boston posted a video).",
    "summary": "A working security guard was fatally stabbed in broad daylight at a parking lot Mayor Michelle Wu's office confirmed is a major spillover hot spot for the Mass and Cass drug market. Four days later, at arraignment, Suffolk County prosecutors disclosed the suspect was wearing a GPS ankle monitor after a judge declined to revoke his bail in a pending non-fatal stabbing case. Seven Boston-area outlets covered the killing and arraignment; 0 of 32 tracked national outlets carried a national report as of Dec. 24, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The killing & arrest (Boston.com, Dec. 21; NBC Boston & Boston Herald, Dec. 23; WCVB, Dec. 24): Sherlyn Oplan, 42, a LAZ Parking security guard, was stabbed in the abdomen around 3 p.m. Sunday, Dec. 20, 2026 at the parking lot at Traveler Street and North Frontage Road under I-93 in Boston's South End and later died at Boston Medical Center. Note minor time discrepancy: Boston.com (citing the DA) reports 'shortly after 3 p.m.'; WCVB (citing ADA Julie Higgins) reports 'just before 3 p.m.' Massachusetts State Police detectives assigned to the Suffolk DA's Office arrested the suspect Wednesday, Dec. 23.",
            "url": WCVB_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prior stabbing, bail default & GPS monitor (WCVB, Boston 25 News, Boston Globe, Dec. 24, 2026): At arraignment in Boston Municipal Court on Dec. 24, prosecutors said the accused had an open Suffolk Superior Court case for allegedly stabbing another man at a homeless shelter (trial scheduled August 2027). Boston 25 reported he defaulted on bail in August; WCVB reported a judge denied prosecutors' request to revoke his bail and instead ordered him fitted with a GPS monitor, which he was wearing at the time of the Dec. 20 killing.",
            "url": B25_24,
        },
        {
            "label": "REPORTED",
            "text": "Video & alleged admission (WCVB & Boston 25 News, Dec. 24, 2026): Assistant District Attorney Julie Higgins told the court that surveillance video showed Oplan asking people to leave the walkway near the lot before a physical confrontation, and showed the suspect holding a large knife. Prosecutors said the suspect admitted to the stabbing when arrested by State Police on Dec. 23. He pleaded not guilty Dec. 24, was held without bail, and is due back in court Jan. 22, 2027. These are allegations; the defendant is charged, not convicted.",
            "url": WCVB_24,
        },
        {
            "label": "REPORTED",
            "text": "Mass & Cass spillover confirmation (Boston Herald, Dec. 24, 2026): Boston Mayor Michelle Wu's office confirmed the South End area under I-93 where Oplan was killed has become a major hot spot for Mass and Cass drug market spillover and encampments. City Councilor Ed Flynn proposed a city-state-federal task force on crime, homelessness, and treatment (NBC Boston, Dec. 23).",
            "url": BH_WU_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "Record / reporting discrepancy — defendant's first name & spelling: Boston Globe, NBC Boston, and Boston 25 News identify the accused as 'Ricardo Mercado Falero,' while WCVB, Mass Daily News, and the Boston Herald body/caption identify him as 'Roberto Mercado Falero' or 'Roberto Falero' (and the Boston Herald subheadline misspelled his surname 'Felaro'). Verify the spelling on the official court docket before republishing.",
            "url": BH_24,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 24, 2026): Google News RSS site: searches across 34 national domains covering all 32 tracked national outlets returned 0 errors and 0 national stories for 'Sherlyn Oplan' or 'Mercado Falero'. The single cbsnews.com result was a local affiliate video from CBS Boston (cbsnews.com/boston/). Not found is a data point, not proof, and says nothing about why.",
            "url": CBS_BOSTON_24,
        },
    ],
    "developments": [
        {
            "date": "2026-12-20",
            "text": "DOCUMENTED: Sherlyn Oplan, 42, a security guard at a LAZ Parking lot under I-93 in Boston's South End, is fatally stabbed around 3 p.m. and dies at Boston Medical Center. (Boston.com; WCVB)",
            "url": BOSTON_COM_21,
        },
        {
            "date": "2026-12-21",
            "text": "DOCUMENTED: Suffolk County DA Kevin Hayden's office identifies the victim as Sherlyn Oplan, 42; no arrest yet reported. (Boston.com)",
            "url": BOSTON_COM_21,
        },
        {
            "date": "2026-12-23",
            "text": "DOCUMENTED: Massachusetts State Police detectives assigned to the Suffolk DA arrest a 45-year-old Boston man on a murder charge in Oplan's killing. (NBC Boston; Boston Herald; Boston Globe)",
            "url": NBCB_23,
        },
        {
            "date": "2026-12-24",
            "text": "DOCUMENTED: At Boston Municipal Court arraignment, defendant pleads not guilty and is held without bail (next date Jan. 22, 2027). Prosecutors disclose he was out on bail in an open stabbing case, had defaulted in August, and was wearing a GPS monitor after a judge denied revocation. Mayor Wu's office confirms the site is a Mass & Cass spillover hot spot. (WCVB; Boston 25 News; Boston Herald; Boston Globe)",
            "url": B25_24,
        },
        {
            "date": "2027-01-22",
            "text": "Scheduled: next court date in Boston Municipal Court. (Boston 25 News)",
            "url": B25_24,
        },
    ],
    "commentary": [
        {"label": "Boston 25 News (Dec. 24, 2026): Suspect was out on bail, wearing GPS monitor, prosecutors say", "url": B25_24},
        {"label": "WCVB Channel 5 (Dec. 24, 2026): Judge denied bail revocation; defendant arraigned on murder", "url": WCVB_24},
        {"label": "Boston Herald (Dec. 24, 2026): Held without bail; out on bail for unrelated stabbing", "url": BH_24},
        {"label": "Boston Herald (Dec. 24, 2026): Mayor Wu confirms site is Mass and Cass spillover hot spot", "url": BH_WU_24},
        {"label": "The Boston Globe (Dec. 24, 2026): Suspect was out on bail for prior homeless shelter stabbing", "url": GLOBE_24},
        {"label": "NBC Boston (Dec. 23, 2026): Man arrested in deadly stabbing; Flynn proposes task force", "url": NBCB_23},
        {"label": "Boston.com (Dec. 21, 2026): DA identifies victim Sherlyn Oplan", "url": BOSTON_COM_21},
        {"label": "CBS Boston local affiliate (Dec. 24, 2026): Video report on murder charge", "url": CBS_BOSTON_24},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "suffolk-da",
            "org": "Suffolk County District Attorney's Office (Kevin Hayden)",
            "emails": [],
            "phones": [
                {"value": "617-619-4000", "role": "main / Superior Court", "source_url": SUFFOLK_DA, "checked": "2026-12-24"},
                {"value": "617-227-7849", "role": "Central Division, Boston Municipal Court", "source_url": SUFFOLK_DA, "checked": "2026-12-24"},
            ],
            "urls": [{"label": "Official contact & directions page", "url": SUFFOLK_DA}],
        },
        {
            "id": "bpd",
            "org": "Boston Police Department",
            "emails": [{"value": "mediarelations@pd.boston.gov", "role": "Office of Media Relations", "source_url": BPD_CONTACT, "checked": "2026-12-24"}],
            "phones": [
                {"value": "617-343-4520", "role": "Office of Media Relations", "source_url": BPD_CONTACT, "checked": "2026-12-24"},
                {"value": "617-343-4500", "role": "Office of the Police Commissioner", "source_url": BPD_CONTACT, "checked": "2026-12-24"},
            ],
            "urls": [{"label": "Official directory page", "url": BPD_CONTACT}],
        },
    ],
    "action": {
        "text": "Massachusetts residents may submit courteous public-records requests under the Massachusetts Public Records Law (M.G.L. c. 66, § 10) to the Suffolk County District Attorney's Office or Boston Municipal Court / Suffolk Superior Court Clerk for the prior-case bail order, August default record, GPS monitoring conditions, and the hearing record denying bail revocation. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Suffolk County District Attorney's Office — Contact", "url": SUFFOLK_DA},
            {"label": "Boston Police Department — Directory", "url": BPD_CONTACT},
        ],
    },
    "method": "Day 0 = Dec. 20, 2026 (fatal stabbing). Arraignment disclosed prior bail/GPS status Dec. 24, 2026. All 32 tracked national outlets (34 domains) were checked Dec. 24, 2026 via Google News RSS (0 errors, 0 national hits; 1 local affiliate hit at CBS Boston). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED sherlyn-oplan")
else:
    cs["cases"].append(entry)
    print("APPENDED sherlyn-oplan")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
