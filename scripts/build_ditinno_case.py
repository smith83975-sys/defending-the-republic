"""Build the Mountain City / Johnson County, TN / Dennis Ditinno case file (idempotent).
Day 0 = 2026-12-12 (fatal shooting of wife Katherine 'Kate' Bailey-Ditinno).
32 tracked national outlets checked Dec. 26, 2026 via Google News RSS (34 domains, 0 errors) -> 0 found."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

WCYB_25 = "https://wcyb.com/news/local/johnson-county-man-accused-of-killing-wife-now-out-on-bond"
WCYB_21 = "https://wcyb.com/news/local/man-accused-of-killing-wife-in-johnson-county-heads-to-grand-jury"
WJHL_21 = "https://www.wjhl.com/news/crime/judge-reduces-murder-charge-for-johnson-co-man-accused-of-killing-wife/"
WJHL_16 = "https://www.wjhl.com/news/crime/affidavit-johnson-co-man-called-911-after-fatally-shooting-wife/"
WCYB_16 = "https://wcyb.com/news/local/affidavit-reveals-new-details-in-johnson-county-murder-case"
LC_16 = "https://lawandcrime.com/crime/couple-who-co-owned-a-wedding-venue-argued-throughout-the-evening-until-husband-shot-wife-in-the-head-police/"
DA_CONTACT = "https://tennesseeda.gov/district-1/"
JCSO_CONTACT = "https://www.johnsoncountytn.gov/county-officials"

NOT_FOUND = 'Not found in Dec. 26, 2026 Google News site: searches ("Dennis Ditinno" OR "Kathryn Bailey-Ditinno" OR "Kate Bailey-Ditinno" OR "Katherine Ditinno"). Not found is a data point, not proof, and says nothing about why.'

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
    {"outlet_id": None, "outlet": "WJHL 11 (Tri-Cities, TN)", "scope": "local", "first": "2026-12-16T10:59:00-05:00",
     "title": "Affidavit: Johnson Co. man called 911 after fatally shooting wife",
     "url": WJHL_16, "days_after": 4, "how": "article publish timestamp (Dec. 16, 2026, 10:59 a.m. EST; updated 12:13 p.m. EST)"},
    {"outlet_id": None, "outlet": "WCYB News 5 (Tri-Cities, TN)", "scope": "local", "first": "2026-12-16T11:16:00-05:00",
     "title": "Affidavit reveals new details in Johnson County murder case",
     "url": WCYB_16, "days_after": 4, "how": "article publish timestamp (Dec. 16, 2026, 11:16 a.m. EST)"},
    {"outlet_id": None, "outlet": "Law&Crime (specialty)", "scope": "local", "first": "2026-12-16T17:13:00-05:00",
     "title": "Couple who co-owned a wedding venue argued 'throughout the evening' until husband shot wife in the head: Police",
     "url": LC_16, "days_after": 4, "how": "article publish timestamp (Dec. 16, 2026, 5:13 p.m.); specialty legal outlet, not among 32 tracked national outlets"},
    {"outlet_id": None, "outlet": "WJHL 11 (Tri-Cities, TN)", "scope": "local", "first": "2026-12-21T17:21:00-05:00",
     "title": "Judge reduces murder charge for Johnson Co. man accused of killing wife",
     "url": WJHL_21, "days_after": 9, "how": "article publish timestamp (Dec. 21, 2026, 5:21 p.m. EST; updated 11:22 p.m. EST)"},
    {"outlet_id": None, "outlet": "WCYB News 5 (Tri-Cities, TN)", "scope": "local", "first": "2026-12-21T20:25:00-05:00",
     "title": "Case of man accused of killing wife in Johnson County heads to grand jury",
     "url": WCYB_21, "days_after": 9, "how": "article publish timestamp (Dec. 21, 2026, 8:25 p.m. EST)"},
    {"outlet_id": None, "outlet": "WCYB News 5 (Tri-Cities, TN)", "scope": "local", "first": "2026-12-25T20:46:00-05:00",
     "title": "Johnson County man accused of killing wife now out on bond",
     "url": WCYB_25, "days_after": 13, "how": "article publish timestamp (Dec. 25, 2026, 8:46 p.m. EST)"},
]

nat_tl = [
    {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
     "days_after": None, "how": NOT_FOUND}
    for oid, name in NAT_LIST
]

entry = {
    "id": "dennis-ditinno-mountain-city",
    "times": True,
    "share": "A Johnson County, TN judge reduced Dennis Ditinno's murder charge from first-degree to second-degree despite barn-camera audio that prosecutors say captured 'I'll kill you' before gunshots killed his wife Katherine 'Kate' Bailey-Ditinno, and set $500,000 bond. Ditinno posted bond Dec. 22 and is out on an ankle monitor. 0 of 32 tracked national outlets found.",
    "person": "Katherine 'Kate' Bailey-Ditinno (victim; spelling varies as Kathryn/Katherine across local filings); Dennis Ditinno (charged, not convicted)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-12",
    "title": "Charge Reduced After 'I'll Kill You' Audio; Out on $500,000 Bond: Mountain City, TN",
    "hero": "On Dec. 12, 2026, Katherine 'Kate' Bailey-Ditinno was found fatally shot in the head in the driver's seat of a truck on Stage Coach Loop in Mountain City, Tennessee. Her husband, Dennis Ditinno, called 911 and was initially charged with first-degree murder. At a Dec. 21 preliminary hearing, prosecutors played barn-camera audio that Investigator Doug McGlamery testified captured Ditinno saying 'I'll kill you' before gunshots were heard — yet the judge reduced the charge to second-degree murder citing lack of evidence of premeditation and set $500,000 bond. The Johnson County Sheriff's Office confirmed Ditinno posted bond Dec. 22 and was released with an ankle monitor and passport surrender. Next court date: April 6, 2027. Charged, not convicted; presumed innocent. Checked Dec. 26, 2026: 0 of 32 tracked national outlets found.",
    "summary": "Johnson County, TN husband Dennis Ditinno was initially charged with first-degree murder in the Dec. 12, 2026 shooting death of his wife, Katherine 'Kate' Bailey-Ditinno. On Dec. 21 — despite barn-camera audio that prosecutors say captured 'I'll kill you' before gunshots — a judge reduced the charge to second-degree murder citing lack of premeditation and set $500,000 bond; Ditinno posted bond Dec. 22 and was released on an ankle monitor. 0 of 32 tracked national outlets found.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "The Dec. 12, 2026 shooting and sworn affidavit (WJHL, WCYB & Law&Crime): Deputies responded to Stage Coach Loop in Mountain City, TN after Dennis Ditinno called 911 saying he had shot his wife and needed help. Deputies found her in the driver's seat of her truck with an apparent gunshot wound to the head; EMS pronounced her dead at the scene. The affidavit states Ditinno told investigators they argued 'throughout the evening,' she said she was scared and tried to leave, he followed her outside, retrieved a handgun (a Taurus Judge .44 Magnum per Law&Crime), fired a 'warning shot into the air,' and 'fired another shot and then she wrecked the truck into a tree.' (Note: local reports vary in spelling her first name as Kathryn, Katherine, or Kate.)",
            "url": WJHL_16,
        },
        {
            "label": "REPORTED",
            "text": "Dec. 21, 2026 preliminary hearing testimony and barn-camera audio (WJHL & WCYB): Johnson County Sheriff's Office Investigator Doug McGlamery testified Ditinno told investigators he fired four shots — two into the air and two toward a tree — and claimed the shooting was accidental. Prosecutors played audio from a barn camera on the property in which McGlamery and prosecutors said Ditinno can be heard stating, 'I'll kill you,' before gunshots are heard. McGlamery also confirmed Ditinno called 911 and was distraught when deputies arrived.",
            "url": WJHL_21,
        },
        {
            "label": "DOCUMENTED",
            "text": "Charge reduction and Dec. 22 bond release (WJHL & WCYB, Dec. 21 & Dec. 25, 2026): Citing a lack of evidence of premeditation, the judge reduced the charge from first-degree murder to second-degree murder, bound the case over to a Johnson County grand jury, and set bond at $500,000. On Dec. 25, WCYB reported a Johnson County Sheriff's Office spokesperson confirmed Ditinno posted the $500,000 bond on Tuesday, Dec. 22, 2026. Conditions of release require an ankle monitor and surrender of his passport. Next court appearance is scheduled for April 6, 2027. Note: the cited local reports do not name the presiding judge.",
            "url": WCYB_25,
        },
        {
            "label": "DOCUMENTED",
            "text": "Media malfeasance: what the record shows (Dec. 26, 2026 Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published coverage. Coverage appeared from Tri-Cities local stations WJHL and WCYB, WBIR (Knoxville), and specialty/entertainment outlets Law&Crime and People.com (neither in the 32 tracked national outlets). Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No race, ethnicity, or nationality is stated here. No Targets. Just Truth.",
            "url": WCYB_25,
        },
    ],
    "developments": [
        {
            "date": "2026-12-12",
            "text": "DOCUMENTED: Katherine 'Kate' Bailey-Ditinno fatally shot in the head in a truck at Stage Coach Loop in Mountain City, TN; husband Dennis Ditinno calls 911 and is arrested and charged with first-degree murder. (WJHL; WCYB)",
            "url": WJHL_16,
        },
        {
            "date": "2026-12-16",
            "text": "DOCUMENTED: Affidavit filed in Johnson County General Sessions Court details Ditinno's statement to deputies that his wife said she was scared and tried to leave before he retrieved a handgun and fired. (WJHL; WCYB; Law&Crime)",
            "url": LC_16,
        },
        {
            "date": "2026-12-21",
            "text": "REPORTED: At preliminary hearing, prosecutors play barn-camera audio allegedly capturing 'I'll kill you' before gunshots. Judge reduces charge from first-degree to second-degree murder citing lack of evidence of premeditation, binds case over to grand jury, and sets $500,000 bond. (WJHL; WCYB)",
            "url": WJHL_21,
        },
        {
            "date": "2026-12-22",
            "text": "DOCUMENTED: Dennis Ditinno posts $500,000 bond and is released from jail with conditions requiring an ankle monitor and passport surrender, confirmed by Johnson County Sheriff's Office spokesperson Dec. 25. (WCYB)",
            "url": WCYB_25,
        },
        {
            "date": "2027-04-06",
            "text": "REPORTED: Next scheduled court appearance (WCYB, Dec. 25, 2026).",
            "url": WCYB_25,
        },
    ],
    "commentary": [
        {"label": "WCYB News 5 (Dec. 25, 2026): Johnson County man accused of killing wife now out on bond", "url": WCYB_25},
        {"label": "WJHL 11 (Dec. 21, 2026): Judge reduces murder charge for Johnson Co. man accused of killing wife", "url": WJHL_21},
        {"label": "WCYB News 5 (Dec. 21, 2026): Case of man accused of killing wife heads to grand jury", "url": WCYB_21},
        {"label": "WJHL 11 (Dec. 16, 2026): Affidavit: Johnson Co. man called 911 after fatally shooting wife", "url": WJHL_16},
        {"label": "Law&Crime (Dec. 16, 2026): Wedding venue co-owners argued until husband shot wife: Police", "url": LC_16},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "tn-da-1st",
            "org": "Tennessee 1st Judicial District Attorney General's Office (Mountain City Office — DA Steven R. Finney)",
            "emails": [],
            "phones": [
                {"value": "423-727-3959", "role": "Mountain City Criminal Office (301 West Main Street, Mountain City, TN 37683)", "source_url": DA_CONTACT, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "Official 1st Judicial District DA Page", "url": DA_CONTACT}],
        },
        {
            "id": "johnson-county-sheriff",
            "org": "Johnson County Sheriff's Office (TN)",
            "emails": [],
            "phones": [
                {"value": "423-727-7761", "role": "main office (216 Honeysuckle St., Mountain City, TN 37683)", "source_url": JCSO_CONTACT, "checked": "2026-12-26"},
            ],
            "urls": [{"label": "Johnson County Officials Directory", "url": JCSO_CONTACT}],
        },
    ],
    "action": {
        "text": "Tennessee citizens may submit courteous public-records requests under the Tennessee Public Records Act (Tenn. Code Ann. § 10-7-503 et seq.) to the Johnson County Court Clerk or District Attorney General's Office regarding the Dec. 21 preliminary-hearing order and grand jury schedule, or contact their state legislators regarding pretrial-release and premeditation standards in domestic homicide cases. Never harass or threaten any individual. Lawful civil action only. No Targets. Just Truth.",
        "links": [
            {"label": "1st Judicial District DA — Mountain City", "url": DA_CONTACT},
            {"label": "Johnson County Officials", "url": JCSO_CONTACT},
        ],
    },
    "method": "Day 0 = Dec. 12, 2026 (shooting date). All 32 tracked national outlets (34 domains) were checked Dec. 26, 2026 via Google News RSS (0 errors, 0 national hits). Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated. No Targets. Just Truth.",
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
