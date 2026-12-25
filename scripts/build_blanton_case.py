"""Build the Hutchins, TX / LaDameon Blanton case file (idempotent).
Day 0 = 2026-12-18 (fatal shooting of a 14-year-old girl and wounding of her mother inside a Hutchins apartment).
PRIVACY RULE: Never name or picture any minor. Ages only (14-year-old daughter; three other children including a 5-year-old boy).
32 tracked national outlets checked Dec. 25, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found nationally (the single cbsnews.com hit is local affiliate CBS Texas)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

FOX4_22 = "https://www.fox4news.com/news/hutchins-shooting-suspect-killed-teen-months-after-dallas-swat-hostage-standoff"
DALLAS_EXP_22 = "https://dallasexpress.com/crime/man-faces-capital-murder-charge-in-hutchins-teens-killing/"
CBS_TX_22 = "https://www.cbsnews.com/texas/video/man-charged-with-shooting-ex-girlfriend-killing-her-14-year-old-daughter/"
HUTCHINS_PD_URL = "https://www.cityofhutchinstx.gov/police/page/resource-directory"
DALLAS_DA_URL = "https://www.dallascounty.org/government/district-attorney/contact-us.php"

NOT_FOUND = 'Not found in Dec. 25, 2026 Google News site: searches ("LaDameon Blanton" OR ("Hutchins" "Nacoreyia Speed")). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "CBS Texas (local affiliate)", "scope": "local", "first": "2026-12-21T20:17:00-05:00",
     "title": "Man charged with shooting ex-girlfriend, killing her 14-year-old daughter",
     "url": CBS_TX_22, "days_after": 3, "how": "Google News RSS pubDate (2026-12-22 01:17 UTC / Dec. 21, 8:17 p.m. ET); local CBS Texas affiliate video"},
    {"outlet_id": None, "outlet": "FOX 4 News Dallas-Fort Worth", "scope": "local", "first": "2026-12-22T13:40:00-05:00",
     "title": "Hutchins shooting suspect killed teen months after Dallas SWAT hostage standoff",
     "url": FOX4_22, "days_after": 4, "how": "article publish timestamp (Dec. 22, 2026, 12:40 p.m. CST / 1:40 p.m. EST)"},
    {"outlet_id": None, "outlet": "Dallas Express", "scope": "local", "first": "2026-12-22T14:00:00-05:00",
     "title": "Man Faces Capital Murder Charge In Hutchins Teen's Killing",
     "url": DALLAS_EXP_22, "days_after": 4, "how": "article date (Dec. 22, 2026)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
     "days_after": None, "how": NOT_FOUND + (" (Note: the single cbsnews.com Google News hit is a local CBS Texas affiliate video, counted under local coverage above.)" if oid == "cbs" else "")}
    for oid, name in NAT_LIST
]

entry = {
    "id": "ladameon-blanton",
    "times": True,
    "share": "A 14-year-old girl was shot and killed and her mother wounded in Hutchins, TX on Dec. 18, 2026. Police charged LaDameon Blanton, 33 — who had been out on bond since September 2026 after a July Dallas SWAT hostage standoff involving the same family, with prior felony arrests dating back to 2013. Minor's name withheld. 0 of 32 tracked national outlets covered it as of Dec. 25, 2026.",
    "person": "14-year-old daughter (victim, name withheld) & Nacoreyia Speed (mother, wounded); LaDameon Blanton, 33 (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-18",
    "title": "Out on Bond After a July SWAT Hostage Standoff: Hutchins, TX",
    "hero": "Around 2:50 a.m. on Friday, Dec. 18, 2026, Hutchins police responded to a shooting at the Hutchins Gateway Apartments (700 N. J.J. Lemmon Road) and found Nacoreyia Speed and her 14-year-old daughter each suffering from gunshot wounds; the 14-year-old later died at Children's Medical Center Dallas. Three other children, including a 5-year-old boy who ran outside to call 911, were inside the apartment and escaped injury. Police charged Speed's ex-boyfriend, 33-year-old LaDameon Blanton, with capital murder and aggravated assault with a deadly weapon after a crash and brief chase on eastbound Interstate 20. Dallas County arrest records cited by FOX 4 News show Blanton had been out on bond since September 2026 after a July 26, 2026 Dallas SWAT hostage standoff involving the same mother and children, on top of prior arrests spanning 2013–2023. Minor's name is withheld per site policy. Checked Dec. 25, 2026: 0 of 32 tracked national outlets ran a national report (only local affiliate CBS Texas posted a video).",
    "summary": "Five months after a Dallas SWAT hostage standoff in which arrest records say he aimed a handgun with a green laser at his ex-girlfriend and held her children inside an apartment, 33-year-old LaDameon Blanton was free on bond and charged Dec. 18 with shooting her and fatally shooting her 14-year-old daughter (name withheld). Local North Texas outlets covered the killing and prior SWAT standoff; 0 of 32 tracked national outlets carried a national report as of Dec. 25, 2026.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The shooting and charges (FOX 4 News & Dallas Express, Dec. 22, 2026): Around 2:50 a.m. on Friday, Dec. 18, 2026, Hutchins police responded to the Hutchins Gateway Apartments at 700 N. J.J. Lemmon Road. Nacoreyia Speed and her 14-year-old daughter (name withheld per site policy) were found with gunshot wounds; each suffered two gunshot wounds, and the 14-year-old died at Children's Medical Center Dallas. Note minor age discrepancy: FOX 4 reports Speed's age as 35; Dallas Express reports 36. Three other children — including a 5-year-old boy who ran outside to call 911 — were placed with their grandmother, and Child Protective Services was notified. LaDameon Blanton, 33, faces one count of capital murder and one count of aggravated assault with a deadly weapon; court records showed no bond amount as of Tuesday morning, Dec. 22. Blanton is charged, not convicted.",
            "url": DALLAS_EXP_22,
        },
        {
            "label": "DOCUMENTED",
            "text": "Pursuit and arrest (Dallas Express, citing arrest warrant affidavit & WFAA, Dec. 22, 2026): Police say Blanton fled before officers arrived in a Chevrolet Equinox registered to Speed. Dallas police later located the SUV after a crash on eastbound Interstate 20 near Bonnie View Road; Blanton fled on foot before being apprehended with the help of a police K-9 and treated at a hospital for K-9 injuries.",
            "url": DALLAS_EXP_22,
        },
        {
            "label": "DOCUMENTED",
            "text": "July 2026 Dallas SWAT hostage standoff and bond release (FOX 4 News, citing Dallas County arrest records, Dec. 22, 2026): Five months earlier, on July 26, 2026, Speed reported a green laser shone on her from her apartment balcony around 1 a.m. and saw Blanton aiming a handgun with an extended magazine and green laser at her car when she returned around 3:30 a.m. Three of Speed's children were inside; during a FaceTime call with officers, the children silently warned police Blanton was armed and trapping them. After roughly 90 minutes of SWAT negotiations, Blanton surrendered. FOX 4 reports Blanton had been out of jail on bond since September 2026 in connection with that incident and was due back in court in January 2027.",
            "url": FOX4_22,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prior North Texas arrest history (FOX 4 News, Dec. 22, 2026): Records cited by FOX 4 show prior arrests for aggravated robbery (Dallas PD, 2013), aggravated robbery and parole violations (Dallas PD, 2016), family aggravated assault (Dallas PD, 2022), failure to identify a fugitive (Lancaster PD, 2022), and unlawful possession of a firearm by a convicted felon (Mesquite PD, 2023). Neither FOX 4 nor Dallas Express reports disposition sentences for each prior arrest.",
            "url": FOX4_22,
        },
        {
            "label": "REPORTED",
            "text": "Family account of the night of the shooting (FOX 4 News, Dec. 22, 2026): Speed's mother, Rolanda Emerson, told FOX 4 her daughter called late Thursday saying Blanton was beating on the door demanding toys from a recent toy drive, and Emerson recalled hearing Blanton say, 'It\'s not gonna be like it was the last time,' before she hung up and called 911. Police have not officially confirmed what sparked the argument.",
            "url": FOX4_22,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 25, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published a national report. The single hit on cbsnews.com is a local CBS Texas affiliate video (Dec. 21, 8:17 p.m. ET). Absence from Google News is a data point, not proof, and does not establish why an outlet did not publish. No race, ethnicity, or nationality was stated in the cited FOX 4 or Dallas Express reports, so none is stated here. No Targets. Just Truth.",
            "url": FOX4_22,
        },
    ],
    "developments": [
        {
            "date": "2026-07-26",
            "text": "DOCUMENTED: Dallas police arrest LaDameon Blanton after a ~90-minute SWAT hostage standoff involving Nacoreyia Speed and three of her children. (FOX 4 News, citing Dallas County arrest records)",
            "url": FOX4_22,
        },
        {
            "date": "2026-09-01",
            "text": "REPORTED: Blanton released on bond in connection with the July 2026 standoff case (exact day in September not specified in FOX 4 summary; next court date reported as January 2027). (FOX 4 News)",
            "url": FOX4_22,
        },
        {
            "date": "2026-12-18",
            "text": "DOCUMENTED: Around 2:50 a.m., Hutchins police find Nacoreyia Speed and her 14-year-old daughter (name withheld) shot inside Hutchins Gateway Apartments; the teen dies at Children's Medical Center Dallas. Blanton arrested after an I-20 crash and brief chase. (FOX 4 News; Dallas Express)",
            "url": DALLAS_EXP_22,
        },
        {
            "date": "2026-12-21",
            "text": "REPORTED: Local CBS Texas affiliate posts video report on the shooting and charges (Dec. 21, 8:17 p.m. ET). (CBS Texas)",
            "url": CBS_TX_22,
        },
        {
            "date": "2026-12-22",
            "text": "DOCUMENTED: FOX 4 News publishes Dallas County arrest records detailing the July SWAT standoff, September bond release, and 2013–2023 prior arrests. Dallas Express reports capital murder and aggravated assault charges with no bond amount shown in court records as of Tuesday morning. (FOX 4 News; Dallas Express)",
            "url": FOX4_22,
        },
    ],
    "commentary": [
        {"label": "FOX 4 News Dallas-Fort Worth (Dec. 22, 2026): Suspect killed teen months after Dallas SWAT hostage standoff", "url": FOX4_22},
        {"label": "Dallas Express (Dec. 22, 2026): Man faces capital murder charge in Hutchins teen's killing", "url": DALLAS_EXP_22},
        {"label": "CBS Texas local affiliate (Dec. 21, 2026): Video report on charges", "url": CBS_TX_22},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "hutchins-pd",
            "org": "Hutchins Police Department",
            "emails": [],
            "phones": [
                {"value": "972-225-2225", "role": "non-emergency", "source_url": HUTCHINS_PD_URL, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Official Police Resource Directory", "url": HUTCHINS_PD_URL}],
        },
        {
            "id": "dallas-da",
            "org": "Dallas County District Attorney's Office",
            "emails": [],
            "phones": [
                {"value": "214-653-3600", "role": "main (Frank Crowley Courts Building, 133 N. Riverfront Blvd, LB 19, Dallas, TX 75207)", "source_url": DALLAS_DA_URL, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Official Contact Us page", "url": DALLAS_DA_URL}],
        },
        {
            "id": "dallas-so",
            "org": "Dallas County Sheriff's Office",
            "emails": [],
            "phones": [
                {"value": "214-749-8641", "role": "main / listed on Hutchins PD directory", "source_url": HUTCHINS_PD_URL, "checked": "2026-12-25"},
            ],
            "urls": [{"label": "Hutchins PD Resource Directory", "url": HUTCHINS_PD_URL}],
        },
    ],
    "action": {
        "text": "Texas residents may submit courteous public-information requests under the Texas Public Information Act (Tex. Gov't Code Ch. 552) to Dallas County or the Dallas County District Attorney's Office regarding bond settings, release conditions, and any protective-order terms entered after the July 26, 2026 SWAT standoff arrest. Never contact witnesses, victims' families, or minors. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "Dallas County District Attorney — Contact Us", "url": DALLAS_DA_URL},
            {"label": "Hutchins Police Department — Resource Directory", "url": HUTCHINS_PD_URL},
        ],
    },
    "method": "Day 0 = Dec. 18, 2026 (fatal apartment shooting in Hutchins, TX). Local reports published Dec. 21–22, 2026. All 32 tracked national outlets (34 domains) were checked Dec. 25, 2026 via Google News RSS (0 errors, 0 national hits; 1 local affiliate hit at CBS Texas). Not found is a data point, not proof, and says nothing about why. Minor's name strictly withheld per site policy. No race/ethnicity/nationality stated. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED ladameon-blanton")
else:
    cs["cases"].append(entry)
    print("APPENDED ladameon-blanton")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
