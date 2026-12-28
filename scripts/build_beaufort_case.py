"""Build the Beaufort, SC / Waffle House shooting case file (idempotent).
Day 0 = 2026-12-27 (shooting and first local reports).
32 tracked national outlets checked Dec. 28, 2026 evening via Google News RSS site: searches (34 domains, 0 errors) -> 0 found.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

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

LIVE = "https://www.live5news.com/2026/12/27/arrest-made-after-man-fatally-shot-beaufort-waffle-house/"
WTOC = "https://www.wtoc.com/2026/12/27/man-custody-following-fatal-shooting-beaufort/"
IP1 = "https://www.islandpacket.com/news/local/community/beaufort-news/article318748324.html"
IP2 = "https://www.islandpacket.com/news/local/crime/article318758155.html"
IP3 = "https://www.islandpacket.com/news/local/crime/article318762756.html"
OLD = "https://www.live5news.com/2019/12/30/deputies-one-dead-two-injured-beaufort-co-shooting/"
LIVE_T = "Arrest made after man fatally shot at Beaufort Waffle House early Sunday"
WTOC_T = "Man in custody following fatal shooting in Beaufort"
IP2_T = "Waffle House shooter suspect has two prior murder charges. What we know"
PD = "https://cityofbeaufort.org/189/Police-Department"
SOL = "https://scsolicitor14.org/contact/"

Q = 'Google News site: searches ("Terrence Morgan" OR "Terrance Morgan" OR ("Waffle House" "Beaufort" shooting)) when:3d'
NOT_FOUND = "Not found in Dec. 28, 2026 " + Q + ". Not found is a data point, not proof, and says nothing about why."

local_tl = [
 {"outlet_id": None, "outlet": "WCSC Live 5 News (local TV)", "scope": "local", "first": "2026-12-27T08:48:00-05:00",
  "title": LIVE_T, "url": LIVE, "days_after": 0, "how": "article page byline (Published: Dec. 27, 2026 at 8:48 AM EST)"},
 {"outlet_id": None, "outlet": "WTOC (local TV)", "scope": "local", "first": "2026-12-27T09:47:13-05:00",
  "title": WTOC_T, "url": WTOC, "days_after": 0, "how": "article page publish timestamp (article:published_time 2026-12-27T14:47:13Z / 9:47 a.m. ET)"},
 {"outlet_id": None, "outlet": "Hilton Head Island Packet (local newspaper)", "scope": "local", "first": "2026-12-27T13:40:00-05:00",
  "title": "Shooting leaves one dead at Waffle House in Beaufort. Police render aid but man succumbs", "url": IP1, "days_after": 0,
  "how": "article page note (originally published December 27, 2026 at 1:40 PM); the newspaper published its report on the prior charges Dec. 28, 2026 at 12:01 PM"},
]
nat_tl = [
 {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND}
 for oid, name in NAT_LIST
]

entry = {
 "id": "andre-wilson-beaufort-waffle-house",
 "times": True,
 "share": "Beaufort, S.C. police charged a 37-year-old man with murder after Andre' Wilson Jr., 25, was fatally shot at a Waffle House on Dec. 27, 2026. Local reports say the accused had previously been charged with murder in 2019; the disposition of that charge is not clear from the reports. 0 of 32 tracked national outlets found.",
 "person": "Andre' Wilson Jr., 25 (victim); Terrence Morgan, 37, also spelled Terrance Morgan (charged, not convicted)",
 "late_after": 3,
 "score": False,
 "date": "2026-12-27",
 "title": "Fatal Waffle House Shooting; Suspect Previously Faced a Murder Charge: Beaufort, SC",
 "hero": "Just after 2 a.m. on Sunday, Dec. 27, 2026, Beaufort, S.C. police responded to the Waffle House on Boundary Street, where a man had been shot. The Beaufort County Coroner's Office identified him as Andre' Wilson Jr., 25, of Jacksonville, Florida. Police arrested a 37-year-old man, identified by most local reports as Terrence Morgan (also spelled Terrance Morgan), at the scene and charged him with murder and other offenses. The Hilton Head Island Packet reported Dec. 28 that in 2019 he was charged with murder in another Beaufort County death, and that the earlier murder charge does not appear in the Fourteenth Judicial Circuit Public Index; a spokesperson said he could not legally say why. Checked Dec. 28, 2026: 0 of 32 tracked national outlets found.",
 "summary": "Andre' Wilson Jr., 25, was fatally shot at a Waffle House in Beaufort, S.C. on Dec. 27, 2026. Police charged Terrence Morgan (also spelled Terrance Morgan), 37, with murder and other offenses. The Hilton Head Island Packet reports he was previously charged with murder in 2019 and with two counts of attempted murder in 2011; it says the 2011 charges were dropped in 2013 and the 2019 murder charge does not appear on the public index. 0 of 32 tracked national outlets found.",
 "facts": [
  {"label": "REPORTED", "text": "The shooting: Beaufort police were dispatched to the Waffle House at 2344 Boundary Street at about 2:04 a.m. on Sunday, Dec. 27, 2026. Officers found a man with a gunshot wound, unconscious and not breathing, and gave aid; he was pronounced dead at the scene. The Beaufort County Coroner's Office identified him as Andre' Wilson Jr., 25, of Jacksonville, Florida. (WCSC Live 5 News; WTOC; Hilton Head Island Packet)", "url": WTOC},
  {"label": "REPORTED", "text": "Charges: Police arrested the 37-year-old suspect at the scene on charges of murder, possession of a firearm during the commission of a violent crime, aggravated breach of peace, discharging a firearm in city limits, possession of a firearm by a prohibited person, and pointing and presenting a firearm. WTOC, WCSC Live 5 News and the Island Packet's first report spell his name Terrence Morgan; two later Island Packet stories spell it Terrance Morgan. (WTOC; WCSC Live 5 News; Hilton Head Island Packet) He is charged, not convicted, and is presumed innocent.", "url": LIVE},
  {"label": "REPORTED", "text": "2019 charge: In December 2019, the Beaufort County Sheriff's Office announced the arrest of Terrance Morgan, then 30, of Grays Hill, on charges including murder after the shooting death of Medicus Watson, 26, in a dispute on Roberts Lane in Burton. (WCSC Live 5 News, Dec. 30, 2019) The Island Packet identifies this as a prior case involving the man charged in December 2026. It reports that the 2019 murder charge does not show up in the Fourteenth Judicial Circuit Public Index and that spokesperson Jeff Kidd said he could not legally say why. (Hilton Head Island Packet)", "url": IP2},
  {"label": "REPORTED", "text": "2011 charges: The Island Packet reports that in 2011 Morgan was arrested and charged with two counts of attempted murder for shooting two 20-year-old women, his neighbors, on Lady's Island, and that those charges were dropped in March 2013. (Hilton Head Island Packet)", "url": IP2},
  {"label": "UNPROVEN", "text": "Disposition of the 2019 charge: not established by the sources read. The sources also do not report a motive for the Dec. 27, 2026 shooting or any bond or supervision status Morgan may have had before it.", "url": IP2},
  {"label": "DOCUMENTED", "text": "Media malfeasance: what the record shows (Dec. 28, 2026 evening Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published a story found on the case. Local coverage began Dec. 27, 2026 with WCSC Live 5 News, WTOC and the Island Packet. The Island Packet's Dec. 28 coverage describes Morgan's earlier record inconsistently: one article's headline says he 'has two prior murder charges,' its text alternates between that description and 'two prior attempted murder charges,' and its detailed account lists one 2019 murder charge and two 2011 attempted murder charges that were dropped; a later Island Packet article the same day repeats that he 'has two prior murder charges.' None of those passages reports a conviction in the earlier cases. Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No Targets. Just Truth.", "url": IP2},
  {"label": "DOCUMENTED", "text": "Race or ethnicity: none of the sources cited state the race or ethnicity of the victim or the accused, so race is not stated here. No photos are used.", "url": LIVE},
 ],
 "developments": [
  {"date": "2019-12-30", "text": "REPORTED: The Beaufort County Sheriff's Office announces that Terrance Morgan, then 30, was arrested on charges including murder in the shooting death of Medicus Watson in Burton. (WCSC Live 5 News)", "url": OLD},
  {"date": "2026-12-27", "text": "REPORTED: Just after 2 a.m., Beaufort police respond to a shooting at the Boundary Street Waffle House. The victim dies at the scene. Police arrest Terrence Morgan, 37, at the scene and charge him with murder and five other offenses. (WCSC Live 5 News; WTOC)", "url": LIVE},
  {"date": "2026-12-28", "text": "REPORTED: The Hilton Head Island Packet reports Morgan's earlier charges. (Hilton Head Island Packet, 12:01 p.m. ET)", "url": IP2},
  {"date": "2026-12-28", "text": "REPORTED: Local outlets report that the Beaufort County Coroner's Office identified the victim as Andre' Wilson Jr., 25, of Jacksonville, Florida. (Hilton Head Island Packet; WTOC)", "url": IP3},
 ],
 "commentary": [
  {"label": "WCSC Live 5 News (Dec. 27, 2026): " + LIVE_T, "url": LIVE},
  {"label": "WTOC (Dec. 27, 2026): " + WTOC_T, "url": WTOC},
  {"label": "Hilton Head Island Packet (Dec. 27, 2026): Shooting leaves one dead at Waffle House in Beaufort. Police render aid but man succumbs", "url": IP1},
  {"label": "Hilton Head Island Packet (Dec. 28, 2026): " + IP2_T, "url": IP2},
  {"label": "Hilton Head Island Packet (Dec. 28, 2026): Jacksonville man identified as victim in Waffle House shooting", "url": IP3},
  {"label": "WCSC Live 5 News (Dec. 30, 2019): Deputies charge man after gun battle kills one man, injures another in Beaufort Co.", "url": OLD},
 ],
 "timeline": local_tl + nat_tl,
 "contacts": [
  {"id": "beaufort-sc-pd", "org": "Beaufort Police Department (Beaufort, S.C.)", "emails": [],
   "phones": [
    {"value": "843-322-7900", "role": "Administrative main line during normal business hours", "source_url": PD, "checked": "2026-12-28"},
    {"value": "843-524-2777", "role": "Dispatch / non-emergency", "source_url": PD, "checked": "2026-12-28"}],
   "urls": [{"label": "Official Police Department page", "url": PD}]},
  {"id": "sc-14th-circuit-solicitor", "org": "South Carolina Fourteenth Circuit Solicitor's Office (Beaufort)", "emails": [],
   "phones": [{"value": "843-779-8477", "role": "Beaufort office (102 Ribaut Road, Beaufort, SC 29902)", "source_url": SOL, "checked": "2026-12-28"}],
   "urls": [{"label": "Official contact page", "url": SOL}]},
 ],
 "action": {
  "text": "South Carolina residents may lawfully submit a written public-records request under the S.C. Freedom of Information Act (S.C. Code § 30-4-10 et seq.) to the Beaufort Police Department or the Fourteenth Circuit Solicitor's Office, or send a courteous inquiry to the Solicitor's Office about the public disposition of the earlier and current cases. The defendant is presumed innocent unless proven guilty. Never harass or threaten any victim, witness, defendant, officer or attorney. Lawful civil action only. No Targets. Just Truth.",
  "links": [
   {"label": "Beaufort Police Department", "url": PD},
   {"label": "Fourteenth Circuit Solicitor's Office", "url": SOL},
  ],
 },
 "method": "Day 0 = Dec. 27, 2026 (the shooting and first local reports). All 32 tracked national outlets (34 domains) were checked Dec. 28, 2026 evening via Google News RSS site: searches (0 errors); 0/32 found. Not found is a data point, not proof, and says nothing about why. Charged, not convicted. No photos used. No Targets. Just Truth.",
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
