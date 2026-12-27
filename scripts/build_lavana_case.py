"""Build the Chicago, IL / Yeiber Lavana Sanz case file (idempotent).
Day 0 = 2026-12-27 (first local report: CWB Chicago, 3:48 a.m. ET). Crime itself: Nov. 14, 2026.
32 tracked national outlets checked Dec. 27, 2026 evening via Google News RSS site: searches (34 domains, 0 errors) -> 0 relevant found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

CWB = "https://cwbchicago.com/2026/12/texas-man-flew-to-chicago-to-buy-a-246k-lamborghini-an-illegal-migrant-kidnapped-and-robbed-him-instead-prosecutors-say.html"
CWB_TITLE = "Texas man flew to Chicago to buy a $246K Lamborghini. An illegal migrant kidnapped and robbed him instead, prosecutors say"
UNI = "https://www.univision.com/local/chicago-wgbo/chicago-texas-lamborghini-secuestro-chicago-lamborghini-urus-yeiber-lavana-sanz"
UNI_TITLE = "Hombre de Texas viaja a Chicago para comprar un Lamborghini y termina secuestrado"
CCSAO = "https://www.cookcountystatesattorney.org/contact-us"
CPD = "https://www.chicagopolice.org/contact-us/"

Q = 'Google News site: searches ("Lavana Sanz" OR "Yeiber Lavana" OR "Lavana" OR ("Lamborghini Urus" kidnapping) OR (Lamborghini kidnapped Chicago))'
NOT_FOUND = "Not found in Dec. 27, 2026 " + Q + ". Not found is a data point, not proof, and says nothing about why."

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
    {"outlet_id": None, "outlet": "CWB Chicago (local Chicago crime news)", "scope": "local", "first": "2026-12-27T03:48:22-05:00",
     "title": CWB_TITLE, "url": CWB, "days_after": 0, "how": "article page publish timestamp (article:published_time 2026-12-27T08:48:22Z / 3:48 a.m. ET)"},
    {"outlet_id": None, "outlet": "Univision Chicago WGBO (local Spanish-language TV)", "scope": "local", "first": "2026-12-27T14:40:08-05:00",
     "title": UNI_TITLE, "url": UNI, "days_after": 0, "how": "article page publish timestamp (datePublished 2026-12-27T14:40:08-05:00 / 2:40 p.m. ET)"},
]
nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND}
    for oid, name in NAT_LIST
]

entry = {
    "id": "yeiber-lavana-sanz-chicago",
    "times": True,
    "share": "Prosecutors say a Texas man who flew to Chicago to buy a Lamborghini Urus was kidnapped at gunpoint on Nov. 14, 2026, pistol-whipped with a companion, and held in a basement while his wife handed over about $48,000-$50,000. Yeiber Lavana Sanz, 25, is charged with armed kidnapping, armed robbery and unlawful restraint and was ordered detained. Local outlets CWB Chicago and Univision Chicago reported it Dec. 27, 2026. 0 of 32 tracked national outlets found.",
    "person": "Unnamed 25-year-old Texas buyer and unnamed 20-year-old companion (victims); Yeiber Lavana Sanz, 25 (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-27",
    "title": "Flew In to Buy a Lamborghini, Kidnapped at Gunpoint: Chicago, IL",
    "hero": "On Nov. 14, 2026, a 25-year-old man flew from Dallas to Chicago to buy a Lamborghini Urus through a car broker he had been in contact with since July. According to a Cook County detention filing cited by CWB Chicago and court documents cited by Univision Chicago, he and a 20-year-old friend were picked up, threatened with guns, pistol-whipped and taken to a basement, where armed men demanded money; the buyer's wife handed over between $48,000 and $50,000 to accomplices in Texas. Yeiber Lavana Sanz, 25, is charged with multiple counts of armed kidnapping, armed robbery and unlawful restraint. Judge Susan Ortiz ordered him detained. CWB Chicago describes him as a Venezuelan man who entered the United States illegally in 2023. Checked Dec. 27, 2026: 0 of 32 tracked national outlets found.",
    "summary": "Cook County prosecutors allege that on Nov. 14, 2026, a Texas man who came to Chicago to buy a Lamborghini Urus and his companion were kidnapped at gunpoint, pistol-whipped and held in a basement while about $48,000-$50,000 was extorted from the buyer's wife. Yeiber Lavana Sanz, 25, faces armed kidnapping, armed robbery and unlawful restraint charges and was ordered detained. Reported locally by CWB Chicago and Univision Chicago on Dec. 27, 2026. 0 of 32 tracked national outlets found.",
    "facts": [
        {"label": "REPORTED", "text": "The Nov. 14, 2026 kidnapping (Cook County detention filing, as reported by CWB Chicago and Univision Chicago): The 25-year-old Texas man flew from Dallas to Chicago to buy a Lamborghini Urus (listed starting price about $246,000) through a car broker. He and a 20-year-old friend took an Uber arranged by the broker to a grocery store in the 2200 block of South Western Avenue, where Lavana Sanz and another man met them in a white SUV whose sunroof had been replaced with cardboard. Prosecutors allege the two were threatened with firearms, pistol-whipped, and had their phones taken. A third person who was following them was shot at from another car and called police.", "url": CWB},
        {"label": "REPORTED", "text": "Basement and extortion (same filing, both outlets): The victims were taken to an alley where a large group of armed men waited, then ordered into the basement of a nearby building, struck with guns and told to pay. Prosecutors say the 'car broker' told the buyer by phone that he had been 'played' and demanded $200,000, saying someone was outside his wife's home. His wife handed over between $48,000 and $50,000 to accomplices in Texas. The victims were tied up, freed themselves and escaped.", "url": CWB},
        {"label": "REPORTED", "text": "Identification and charges: Police found the victims' phones in an alley; surveillance video showed the SUV and its license plate, which prosecutors say was registered to Lavana Sanz. He is charged with multiple counts of armed kidnapping, armed robbery and unlawful restraint. Judge Susan Ortiz ordered him detained, citing, according to court records reported by CWB Chicago, his unlawful entry via El Paso in 2023 and the allegation that he conspired with a network of criminals. He is charged, not convicted, and is presumed innocent.", "url": CWB},
        {"label": "REPORTED", "text": "Nationality and immigration status: CWB Chicago describes Lavana Sanz as 'a Venezuelan man who entered the United States illegally in 2023.' Univision Chicago reports that court documents say he entered the United States illegally through El Paso, Texas, in 2023, and does not state a nationality.", "url": CWB},
        {"label": "DOCUMENTED", "text": "Media malfeasance: what the record shows (Dec. 27, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published coverage. Coverage appeared from CWB Chicago (Dec. 27, 3:48 a.m. ET) and Univision Chicago (Dec. 27, 2:40 p.m. ET). The Daily Mail also listed a story on Dec. 27 (outside the 32 tracked national outlets). Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No Targets. Just Truth.", "url": UNI},
    ],
    "developments": [
        {"date": "2026-11-14", "text": "REPORTED: A 25-year-old Texas man and a 20-year-old companion are kidnapped at gunpoint in Chicago after arriving to buy a Lamborghini Urus; prosecutors say they were held in a basement and about $48,000-$50,000 was paid by the buyer's wife. (CWB Chicago; Univision Chicago, citing Cook County court records)", "url": CWB},
        {"date": "2026-12-27", "text": "REPORTED: CWB Chicago (3:48 a.m. ET) reports Yeiber Lavana Sanz, 25, is charged with armed kidnapping, armed robbery and unlawful restraint and was ordered detained by Judge Susan Ortiz. (CWB Chicago)", "url": CWB},
        {"date": "2026-12-27", "text": "REPORTED: Univision Chicago (2:40 p.m. ET) reports the same allegations from Cook County court documents, including that a judge ordered Lavana Sanz held while the case continues. (Univision Chicago)", "url": UNI},
    ],
    "commentary": [
        {"label": "CWB Chicago (Dec. 27, 2026): Texas man flew to Chicago to buy a $246K Lamborghini. An illegal migrant kidnapped and robbed him instead, prosecutors say", "url": CWB},
        {"label": "Univision Chicago (Dec. 27, 2026): Hombre de Texas viaja a Chicago para comprar un Lamborghini y termina secuestrado", "url": UNI},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {"id": "cook-county-sao", "org": "Cook County State's Attorney's Office", "emails": [
            {"value": "sao.media@cookcountysao.org", "role": "media inquiries", "source_url": CCSAO, "checked": "2026-12-27"},
            {"value": "statesattorney@cookcountysao.org", "role": "general inquiries", "source_url": CCSAO, "checked": "2026-12-27"}],
         "phones": [], "urls": [{"label": "Official contact page", "url": CCSAO}]},
        {"id": "chicago-pd", "org": "Chicago Police Department", "emails": [
            {"value": "CLEARPATH@chicagopolice.org", "role": "listed email", "source_url": CPD, "checked": "2026-12-27"}],
         "phones": [{"value": "312-746-6000", "role": "non-emergency (Public Safety Headquarters, 3510 S. Michigan Ave., Chicago, IL 60653)", "source_url": CPD, "checked": "2026-12-27"}],
         "urls": [{"label": "Official contact page", "url": CPD}]},
    ],
    "action": {
        "text": "Illinois residents may lawfully request public court records, including the detention filing, through the Clerk of the Circuit Court of Cook County, or send courteous inquiries to the Cook County State's Attorney's Office about the case status. The defendant is presumed innocent unless proven guilty. Never harass or threaten any judge, attorney, victim or defendant. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Cook County State's Attorney's Office (.gov)", "url": CCSAO},
            {"label": "Chicago Police Department (.gov)", "url": CPD},
        ],
    },
    "method": "Day 0 = Dec. 27, 2026 (first local report, CWB Chicago). All 32 tracked national outlets (34 domains) were checked Dec. 27, 2026 via Google News RSS site: searches (0 errors, 0 relevant national hits). Not found is a data point, not proof, and says nothing about why. Victims unnamed in sources. Nationality stated only as reported by CWB Chicago. Charged, not convicted. No Targets. Just Truth.",
    "related": [],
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
