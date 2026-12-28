"""Build the Wilson, NC / Ozzy Tyndall case file (idempotent).
Day 0 = 2026-12-27 (stabbing). First local reports Dec. 28, 2026.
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

WT = "https://www.wilsontimes.com/news/man-faces-murder-charge-in-stabbing-death-4d0d05f2"
WRAL = "https://www.wral.com/news/local/wilson-stabbing-murder-investigation-aaron-hawn-arrest-december-2026/"
WITN = "https://www.witn.com/2026/12/28/wilson-stabbing-suspect-charged-with-murder/"
WT_T = "Man faces murder charge in stabbing death"
WRAL_T = "Wilson man killed in Sunday morning stabbing; man arrested on murder charge"
WITN_T = "Wilson stabbing suspect charged with murder"
PD = "https://www.wilsonnc.org/police"
COURT = "https://www.nccourts.gov/locations/wilson-county/contact-directory"
DAC = "https://www.dac.nc.gov/dac-services/criminal-offender-searches"

Q = 'Google News site: searches ("Aaron Hawn" OR "Aaron Brock Hawn" OR "Ozzy Tyndall" OR (Wilson stabbing Tyndall))'
NOT_FOUND = "Not found in Dec. 28, 2026 " + Q + ". Not found is a data point, not proof, and says nothing about why."

local_tl = [
 {"outlet_id": None, "outlet": "The Wilson Times (local newspaper)", "scope": "local", "first": "2026-12-28T10:40:54-05:00",
  "title": WT_T, "url": WT, "days_after": 1, "how": "article page publish timestamp (datePublished 2026-12-28T15:40:54Z / 10:40 a.m. ET)"},
 {"outlet_id": None, "outlet": "WRAL (regional TV)", "scope": "local", "first": "2026-12-28T11:05:29-05:00",
  "title": WRAL_T, "url": WRAL, "days_after": 1, "how": "article page publish timestamp (datePublished 2026-12-28T16:05:29Z / 11:05 a.m. ET)"},
 {"outlet_id": None, "outlet": "WITN (local TV)", "scope": "local", "first": "2026-12-28T12:03:50-05:00",
  "title": WITN_T, "url": WITN, "days_after": 1, "how": "article page byline (Published: Dec. 28, 2026 at 12:03 PM EST)"},
]
nat_tl = [
 {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND}
 for oid, name in NAT_LIST
]

entry = {
 "id": "ozzy-tyndall-wilson",
 "times": True,
 "share": "Wilson, N.C. police charged Aaron Brock Hawn, 34, with murder after Ozzy Tyndall, 26, died following a Dec. 27, 2026 stabbing. The Wilson Times, citing the N.C. Department of Adult Correction, reports Hawn was convicted in 2018 of sex offenses, was released in April 2023, and was on probation at the time of the new charge. 0 of 32 tracked national outlets found.",
 "person": "Ozzy Tyndall, 26 (victim); Aaron Brock Hawn, 34 (charged, not convicted in this case)",
 "late_after": 3,
 "score": False,
 "date": "2026-12-27",
 "title": "Killed in Wilson, N.C.; Suspect Was on Probation After 2018 Sex-Offense Convictions: Ozzy Tyndall",
 "hero": "On the morning of Sunday, Dec. 27, 2026, Wilson, N.C. police responded to a reported stabbing in the Five Points area and found Ozzy Tyndall, 26, with stab wounds. He died while being transported to a hospital. Police charged Aaron Brock Hawn, 34, with one count of felony murder; he is held without bond. The Wilson Times reports, citing the N.C. Department of Adult Correction, that Hawn was convicted in January 2018 of offenses including indecent liberties with a child, second-degree rape and second-degree sexual offense, was released from prison on April 17, 2023, and was on probation when charged in Tyndall's death. Checked Dec. 28, 2026: 0 of 32 tracked national outlets found.",
 "summary": "Ozzy Tyndall, 26, died after a Dec. 27, 2026 stabbing in Wilson, N.C. Wilson police charged Aaron Brock Hawn, 34, with murder. The Wilson Times reports that Hawn, who was convicted of sex offenses in 2018 and released from prison in 2023, was on probation. Reported by The Wilson Times, WRAL and WITN. 0 of 32 tracked national outlets found.",
 "facts": [
  {"label": "REPORTED", "text": "The stabbing: Wilson police responded to the area of Downing Street and Fairview in the Five Points area of Wilson on Sunday, Dec. 27, 2026, and found Ozzy Tyndall, 26, with stab wounds. He died during transport. The Wilson Times, citing a release from Wilson Police Capt. Jason Corprew, gives the time as about 10:43 a.m. and the cross street as Fairview Avenue; WRAL and WITN give about 10:45 a.m. and Fairview Street. (The Wilson Times; WRAL; WITN)", "url": WT},
  {"label": "REPORTED", "text": "Charge: Police identified Aaron Brock Hawn, 34, as the suspect. He is charged with one count of felony murder and held without bond in the Wilson County jail. Police said on Dec. 28 that the investigation was ongoing. (The Wilson Times; WRAL; WITN) He is charged, not convicted, in Tyndall's death and is presumed innocent.", "url": WRAL},
  {"label": "REPORTED", "text": "Prior convictions: According to the N.C. Department of Adult Correction, as reported by The Wilson Times, Hawn was convicted on Jan. 5, 2018, of five counts of indecent liberties with a child arising from incidents in 2012 and 2013 in Johnston County. Arising from the same incidents, he was also convicted of two counts of second-degree rape and second-degree sexual offense. He was sentenced to a minimum of six years and a maximum of 12 years and three months in state prison and was released on April 17, 2023. The paper reports he is on the North Carolina Sex Offender Registry for life. (The Wilson Times)", "url": WT},
  {"label": "REPORTED", "text": "Supervision: The Wilson Times reports that the murder charge came while Hawn was on probation. The reports read do not state the specific conditions of that supervision. (The Wilson Times)", "url": WT},
  {"label": "UNPROVEN", "text": "The sources read do not report a motive or a relationship between Tyndall and Hawn.", "url": WRAL},
  {"label": "DOCUMENTED", "text": "Media malfeasance: what the record shows (Dec. 28, 2026 evening Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): 0 of 32 tracked national outlets published a story found on the case. Local coverage began Dec. 28, 2026 with The Wilson Times (10:40 a.m. ET), which reported the prior convictions and probation; WRAL (11:05 a.m. ET) and WITN (12:03 p.m. ET) reported the killing and the charge without mentioning Hawn's prior record in the text we read. Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No Targets. Just Truth.", "url": WT},
  {"label": "DOCUMENTED", "text": "Race or ethnicity: none of the sources cited state the race or ethnicity of the victim or the accused, so race is not stated here. The earlier offenses involved child victims; no minor is named or pictured here. No home address is published. No photos are used.", "url": WT},
 ],
 "developments": [
  {"date": "2018-01-05", "text": "REPORTED: Hawn is convicted on sex-offense charges arising from 2012 and 2013 incidents in Johnston County and begins a state prison sentence. (The Wilson Times, citing N.C. Department of Adult Correction)", "url": WT},
  {"date": "2023-04-17", "text": "REPORTED: Hawn is released from prison. (The Wilson Times, citing N.C. Department of Adult Correction)", "url": WT},
  {"date": "2026-12-27", "text": "REPORTED: Wilson police find Ozzy Tyndall, 26, with stab wounds; he dies during transport to a hospital. Police charge Aaron Brock Hawn, 34, with felony murder and he is held without bond. (The Wilson Times; WRAL; WITN)", "url": WT},
  {"date": "2026-12-28", "text": "REPORTED: The Wilson Times reports Hawn's prior convictions and that he was on probation. Police say the investigation is ongoing. (The Wilson Times)", "url": WT},
  {"date": "2026-12-29", "text": "Scheduled: Hawn's first appearance hearing in Wilson County Criminal District Court. (The Wilson Times)", "url": WT},
 ],
 "commentary": [
  {"label": "The Wilson Times (Dec. 28, 2026): " + WT_T, "url": WT},
  {"label": "WRAL (Dec. 28, 2026): " + WRAL_T, "url": WRAL},
  {"label": "WITN (Dec. 28, 2026): " + WITN_T, "url": WITN},
 ],
 "timeline": local_tl + nat_tl,
 "contacts": [
  {"id": "wilson-nc-pd", "org": "Wilson Police Department (Wilson, N.C.)", "emails": [],
   "phones": [{"value": "252-399-2323", "role": "Police main line", "source_url": PD, "checked": "2026-12-28"}],
   "urls": [{"label": "Official Police Department page", "url": PD}]},
  {"id": "wilson-nc-da", "org": "Wilson County District Attorney (North Carolina)", "emails": [],
   "phones": [{"value": "252-206-3010", "role": "District Attorney", "source_url": COURT, "checked": "2026-12-28"}],
   "urls": [{"label": "Wilson County Contact Directory (NC Judicial Branch)", "url": COURT}]},
  {"id": "wilson-nc-clerk", "org": "Wilson County Clerk of Superior Court (North Carolina)", "emails": [],
   "phones": [{"value": "252-206-3000", "role": "Clerk of Superior Court", "source_url": COURT, "checked": "2026-12-28"}],
   "urls": [{"label": "Wilson County Contact Directory (NC Judicial Branch)", "url": COURT}]},
 ],
 "action": {
  "text": "North Carolina residents may lawfully request releasable public records under the North Carolina Public Records Law (N.C.G.S. Ch. 132), including court filings from the Wilson County Clerk of Superior Court, check public offender information with the N.C. Department of Adult Correction, or send courteous inquiries to the Wilson County District Attorney about the case status. The defendant is presumed innocent of the new charge unless proven guilty. Never harass or threaten any victim, witness, defendant, officer or attorney. Lawful civil action only. No Targets. Just Truth.",
  "links": [
   {"label": "Wilson County Contact Directory (NC Judicial Branch)", "url": COURT},
   {"label": "Wilson Police Department", "url": PD},
   {"label": "N.C. Department of Adult Correction offender search", "url": DAC},
  ],
 },
 "method": "Day 0 = Dec. 27, 2026 (the stabbing). All 32 tracked national outlets (34 domains) were checked Dec. 28, 2026 evening via Google News RSS site: searches (0 errors); 0/32 found. Not found is a data point, not proof, and says nothing about why. Charged, not convicted. No photos used. No Targets. Just Truth.",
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
