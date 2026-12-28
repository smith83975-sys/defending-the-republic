"""Build the Altamonte Springs, FL / Altamonte Mall protection-order stabbing case file (idempotent).
Day 0 = 2026-12-27 (stabbing and first local reports). 32 tracked national outlets checked Dec. 28, 2026 morning
via Google News RSS site: searches -> USA Today (Dec. 27, 7:42 p.m. ET) found; 1 of 32.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

FOX35 = "https://www.fox35orlando.com/news/suspect-identified-man-violates-protection-order-stabs-woman-altamonte-mall-police-say"
FOX35_TITLE = "Suspect identified: Man violates protection order, stabs woman at Altamonte Mall, police say"
WKMG = "https://www.clickorlando.com/news/local/2026/12/27/woman-stabbed-man-in-custody-after-stabbing-at-altamonte-mall-police-say/"
WKMG_TITLE = "Man charged after woman stabbed at Altamonte Mall"
WFTV = "https://www.wftv.com/news/local/suspect-identified-stabbing-altamonte-mall-facing-multiple-charges-victim-stable-condition/A7HZGTZKXRB35JUW6RMHLOEPUQ/"
WFTV_TITLE = "Suspect identified in stabbing at Altamonte Mall facing multiple charges, victim in stable condition"
USAT = "https://www.usatoday.com/story/news/crime/2026/12/27/altamonte-mall-stabbing-florida/93390400007/"
USAT_TITLE = "'Blood-curdling scream': Alleged stabbing at mall leaves woman injured"
PD = "https://www.altamonte.org/421/Police-Department"
PD_QC = "https://www.altamonte.org/319/Quick-Contacts"
SA18 = "https://sa18.org/"

Q = 'Google News site: searches ("Nisbett-Ovesen" OR "Nisbett" OR "Altamonte Mall" OR "Altamonte Springs" stabbing OR Altamonte stabbing)'
NOT_FOUND = "Not found in Dec. 28, 2026 " + Q + ". Not found is a data point, not proof, and says nothing about why."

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
    {"outlet_id": None, "outlet": "FOX 35 Orlando (local TV)", "scope": "local", "first": "2026-12-27T13:43:22-05:00",
     "title": FOX35_TITLE, "url": FOX35, "days_after": 0, "how": "article page publish timestamp (datePublished 2026-12-27T13:43:22-05:00 / 1:43 p.m. ET)"},
    {"outlet_id": None, "outlet": "WKMG News 6 ClickOrlando (local TV)", "scope": "local", "first": "2026-12-27T13:50:00-05:00",
     "title": WKMG_TITLE, "url": WKMG, "days_after": 0, "how": "article page byline (Published Dec. 27, 2026 at 1:50 PM; updated 8:25 PM)"},
    {"outlet_id": None, "outlet": "WFTV Channel 9 (local TV)", "scope": "local", "first": "2026-12-27T13:07:00-05:00",
     "title": WFTV_TITLE, "url": WFTV, "days_after": 0, "how": "article page byline (December 27, 2026 at 1:07 pm EST); page metadata shows a later update at 7:26 p.m. ET"},
]
nat_tl = []
for oid, name in NAT_LIST:
    if oid == "usatoday":
        nat_tl.append({"outlet_id": oid, "outlet": name, "scope": "national", "first": "2026-12-27T19:42:00-05:00",
            "title": USAT_TITLE, "url": USAT, "days_after": 0,
            "how": "article page byline (Updated Dec. 27, 2026, 7:42 p.m. ET); Google News pubDate 00:42 GMT Dec. 28. The story reports the stabbing, the victim's hospitalization and witness accounts; the text we read did not name the suspect or mention the protection order or the charges."})
    else:
        nat_tl.append({"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND})

entry = {
    "id": "altamonte-mall-protection-order-stabbing",
    "times": True,
    "share": "Altamonte Springs police say a woman who had an active protection order was stabbed multiple times at Altamonte Mall on Dec. 27, 2026, and was hospitalized in stable condition. Zion Nisbett-Ovesen, 19, is charged with attempted first-degree murder with a weapon, aggravated stalking and violation of a protection order. Local TV stations FOX 35, WKMG and WFTV reported it. 1 of 32 tracked national outlets found (USA Today, same day).",
    "person": "Unnamed adult woman (victim); Zion Nisbett-Ovesen, 19 (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-27",
    "title": "Stabbed at the Mall Despite an Active Protection Order: Altamonte Springs, FL",
    "hero": "At about 12:39 p.m. on Sunday, Dec. 27, 2026, Altamonte Springs police responded to a report that a woman had been stabbed at Altamonte Mall. Police say the woman had an active protection order against Zion Nisbett-Ovesen, 19, and that he violated the order and attacked her with a knife, stabbing her multiple times. She was taken to a hospital and listed in stable condition. Nisbett-Ovesen was arrested and charged with attempted first-degree murder with a weapon, aggravated stalking and violation of a protection order. FOX 35 Orlando, WKMG and WFTV reported the case, citing the police department. Checked Dec. 28, 2026: 1 of 32 tracked national outlets found (USA Today, Dec. 27, 7:42 p.m. ET).",
    "summary": "Altamonte Springs police say that on Dec. 27, 2026, a woman with an active protection order was stabbed multiple times at Altamonte Mall by Zion Nisbett-Ovesen, 19, who police say violated that order. She was hospitalized in stable condition. He is charged with attempted first-degree murder with a weapon, aggravated stalking and violation of a protection order. Reported by local TV stations FOX 35 Orlando, WKMG and WFTV. 1 of 32 tracked national outlets found (USA Today).",
    "facts": [
        {"label": "REPORTED", "text": "The stabbing (Altamonte Springs Police Department news release, as reported by FOX 35 Orlando, WKMG and WFTV): officers responded to Altamonte Mall at about 12:39 p.m. on Sunday, Dec. 27, 2026, after a report that an adult woman had been stabbed. She was taken to a local hospital and listed in stable condition. Police said the incident was isolated and there was no ongoing threat to the public; the mall closed for the rest of the day.", "url": FOX35},
        {"label": "REPORTED", "text": "Protection order: detectives determined the woman had an active protection order against Nisbett-Ovesen, and police say he violated that order and attacked her with a knife, stabbing her multiple times (WKMG; WFTV; FOX 35 Orlando). Police said it was unclear how the woman and Nisbett-Ovesen knew each other or what led up to the stabbing (FOX 35 Orlando).", "url": WKMG},
        {"label": "REPORTED", "text": "Charges: Zion Nisbett-Ovesen, 19, was arrested and charged with attempted first-degree murder with a weapon, aggravated stalking and violation of a protection order (FOX 35 Orlando; WKMG; WFTV, citing police). He is charged, not convicted, and is presumed innocent.", "url": WFTV},
        {"label": "DOCUMENTED", "text": "Media malfeasance: what the record shows (Dec. 28, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 1 of 32 tracked national outlets published coverage. USA Today published 'Blood-curdling scream': Alleged stabbing at mall leaves woman injured (updated Dec. 27, 7:42 p.m. ET), reporting the stabbing, the hospitalization and witness accounts; the text we read did not name the suspect or mention the protection order or the charges. Local coverage came from FOX 35 Orlando (Dec. 27, 1:43 p.m. ET), WKMG (1:50 p.m. ET) and WFTV. The Daily Mail also published a story (outside the 32 tracked national outlets). Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No Targets. Just Truth.", "url": USAT},
        {"label": "DOCUMENTED", "text": "Race or ethnicity: none of the sources cited state the race or ethnicity of the victim or the accused, so race is not stated here. The victim is not named in the reports. No photos are used.", "url": FOX35},
    ],
    "developments": [
        {"date": "2026-12-27", "text": "REPORTED: About 12:39 p.m., Altamonte Springs police respond to a stabbing at Altamonte Mall. The woman is hospitalized in stable condition. Police say she had an active protection order against Zion Nisbett-Ovesen, 19, who is arrested and charged with attempted first-degree murder with a weapon, aggravated stalking and violation of a protection order. (FOX 35 Orlando; WKMG; WFTV, citing police)", "url": FOX35},
        {"date": "2026-12-27", "text": "REPORTED: USA Today (updated 7:42 p.m. ET) reports the stabbing, citing a statement from Altamonte Springs police and witness accounts given to WESH. It is the only one of the 32 tracked national outlets found. (USA Today)", "url": USAT},
    ],
    "commentary": [
        {"label": "FOX 35 Orlando (Dec. 27, 2026): Suspect identified: Man violates protection order, stabs woman at Altamonte Mall, police say", "url": FOX35},
        {"label": "WKMG News 6 (Dec. 27, 2026): Man charged after woman stabbed at Altamonte Mall", "url": WKMG},
        {"label": "WFTV (Dec. 27, 2026): Suspect identified in stabbing at Altamonte Mall facing multiple charges, victim in stable condition", "url": WFTV},
        {"label": "USA Today (Dec. 27, 2026): 'Blood-curdling scream': Alleged stabbing at mall leaves woman injured", "url": USAT},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {"id": "altamonte-springs-pd", "org": "Altamonte Springs Police Department", "emails": [],
         "phones": [{"value": "407-339-2441", "role": "Police Department non-emergency (city Quick Contacts page)", "source_url": PD_QC, "checked": "2026-12-28"}],
         "urls": [{"label": "Official Police Department page", "url": PD}, {"label": "City Quick Contacts", "url": PD_QC}]},
        {"id": "sao-18", "org": "Office of the State Attorney, 18th Judicial Circuit (Brevard and Seminole counties)", "emails": [],
         "phones": [{"value": "321-617-7510", "role": "Viera office main line (2725 Judge Fran Jamieson Way, Building D, Viera, FL 32940)", "source_url": SA18, "checked": "2026-12-28"}],
         "urls": [{"label": "Official website", "url": SA18}]},
    ],
    "action": {
        "text": "Florida residents may lawfully request public records, including the police news release and court filings, from the Altamonte Springs Police Department or the Seminole County Clerk of Court, or send courteous inquiries to the Office of the State Attorney for the 18th Judicial Circuit about the case status. The defendant is presumed innocent unless proven guilty. Never harass or threaten any victim, witness, defendant, officer or attorney. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Altamonte Springs Police Department (altamonte.org)", "url": PD},
            {"label": "State Attorney, 18th Judicial Circuit", "url": SA18},
        ],
    },
    "method": "Day 0 = Dec. 27, 2026 (the stabbing and first local reports). All 32 tracked national outlets (34 domains) were checked Dec. 28, 2026 via Google News RSS site: searches (0 errors); 1/32 found (USA Today, Dec. 27, 7:42 p.m. ET). Not found is a data point, not proof, and says nothing about why. Victim unnamed in sources. Charged, not convicted. No photos used. No Targets. Just Truth.",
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
