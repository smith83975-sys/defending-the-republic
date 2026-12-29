"""Build three case files from the evening sweep of Dec. 29, 2026 (idempotent)."""
import json, os, ast

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

tree = ast.parse(open(os.path.join(ROOT, "scripts", "build_naples_fraud_case.py")).read())
NAT_LIST = next(ast.literal_eval(n.value) for n in tree.body
                if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "NAT_LIST" for t in n.targets))

def F(label, text, url):
    return {"label": label, "text": text, "url": url}

def D(date, text, url):
    return {"date": date, "text": text, "url": url}

def C(label, url):
    return {"label": label, "url": url}

def contact(cid, org, phone, role, label, url):
    return {"id": cid, "org": org, "emails": [],
            "phones": [{"value": phone, "role": role, "source_url": url, "checked": "2026-12-29"}] if phone else [],
            "urls": [{"label": label, "url": url}]}

def local(outlet, first, title, url, days, how):
    return {"outlet_id": None, "outlet": outlet, "scope": "local", "first": first,
            "title": title, "url": url, "days_after": days, "how": how}

TAIL = " Never harass or threaten any victim, witness, defendant, officer or attorney. Lawful civil action only. No Targets. Just Truth."
PRIV = "Race or ethnicity: none of the sources cited state the race or ethnicity of the people involved, so race is not stated here. No minor is named or pictured. No home address is published. No photos are used."

def finish(e, q, local_rows, day0, media_detail, extra_media=""):
    main = e["facts"][0]["url"]
    e["facts"].append(F("DOCUMENTED",
        "Media malfeasance: what the record shows (Dec. 29, 2026 evening Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 errors): "
        "0 of 32 tracked national outlets published a story found on the case. " + media_detail + " " + extra_media +
        (" " if extra_media and not extra_media.endswith(" ") else "") +
        "Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No Targets. Just Truth.", main))
    e["facts"].append(F("DOCUMENTED", PRIV, main))
    nf = "Not found in Dec. 29, 2026 Google News site: searches (" + q + "). Not found is a data point, not proof, and says nothing about why."
    e["timeline"] = local_rows + [
        {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None,
         "days_after": None, "how": nf} for oid, name in NAT_LIST]
    e["method"] = (day0 + " All 32 tracked national outlets (34 domains) were checked Dec. 29, 2026 evening via Google News RSS site: searches "
                   "(0 errors); 0/32 found. Not found is a data point, not proof, and says nothing about why. No photos used. No Targets. Just Truth.")
    e.setdefault("related", [])
    e["clauses"] = ["preamble", "am14"]
    e["developments"].sort(key=lambda x: x["date"])
    order = ["id","times","share","person","late_after","score","date","title","hero","summary","facts","developments",
             "commentary","timeline","contacts","action","method","related","clauses"]
    return {k: e[k] for k in order}

NC_LAW = {"label": "North Carolina Public Records Law, Chapter 132",
          "url": "https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByChapter/Chapter_132.html"}

entries = []

# ---------------- Charlotte ----------------
WB = "https://www.wbtv.com/2026/12/29/man-charged-with-murder-after-charlotte-bus-attack-paralyzed-veteran/"
WS = "https://www.wsoctv.com/news/local/man-charged-with-murder-after-cats-bus-attack-victim-dies/AW4EY3WBIBGFBES5DHPCI6QTCA/"
CMPD = "https://www.charlottenc.gov/cmpd/Our-Organization"
MDA = "https://charmeckda.com/"
e = {
 "id": "james-godfrey-charlotte-bus", "times": True,
 "share": "Moses Luther Early II, 31, was charged Dec. 28, 2026 with second-degree murder after James Godfrey, a 64-year-old veteran paralyzed in a March 2025 attack on a Charlotte CATS bus, died from his injuries. Early had been released on bond in June 2025. 0 of 32 tracked national outlets found.",
 "person": "James Markham Godfrey, 64 at the time of the attack (victim); Moses Luther Early II, 31 (charged, not convicted)",
 "late_after": 3, "score": False, "date": "2026-12-28",
 "title": "Murder Charge After Veteran Paralyzed in 2025 Bus Attack Dies: Charlotte, NC",
 "hero": "On March 6, 2025, James Markham Godfrey, then 64, a veteran, was attacked on a Charlotte Area Transit System (CATS) bus and left paralyzed. Moses Luther Early II was initially charged with attempted first-degree murder and other offenses and was released in June 2025 after posting a $200,000 bond. After Godfrey died, Early, 31, was charged on Dec. 28, 2026 with second-degree murder. Checked Dec. 29, 2026: 0 of 32 tracked national outlets found.",
 "summary": "Charlotte authorities charged Moses Luther Early II with second-degree murder after veteran James Godfrey died from injuries suffered in a March 2025 CATS bus attack. Early had been released on bond in June 2025 and was arrested again in March 2026 in an unrelated incident. Reported by WBTV and WSOC. 0 of 32 tracked national outlets found.",
 "facts": [
  F("REPORTED", "New charge: Moses Luther Early II, 31, was charged on Dec. 28, 2026 with second-degree murder without regard in the death of James Markham Godfrey and is being held in the Mecklenburg County jail. He was initially denied bond and was scheduled to appear in court Dec. 29. (WBTV; WSOC) He is charged, not convicted, and is presumed innocent.", WB),
  F("REPORTED", "The attack: The attack happened March 6, 2025, on a CATS bus in north Charlotte, near Statesville Road. An affidavit cited by WBTV said bus video showed Godfrey and Early arguing before Godfrey reached for Early's bookbag; it said Early struck Godfrey in the head with his knee, knocking him to the floor, and then allegedly kicked and stomped him. WSOC reports that detectives said video showed Godfrey lunging for a bag before he was punched and attacked. (WBTV; WSOC)", WB),
  F("REPORTED", "Injuries and death: According to the affidavit, doctors told detectives Godfrey had a broken neck and a severe spinal cord injury. His family told WBTV he was paralyzed. Police said his death was caused by the injuries he suffered on the bus. (WBTV; WSOC)", WS),
  F("REPORTED", "Earlier charges and release: Early was initially charged with attempted first-degree murder, assault with a deadly weapon with intent to kill inflicting serious injury, and assault inflicting serious bodily injury. Court records showed he was released from the Mecklenburg County jail in June 2025 after posting a $200,000 bond. (WBTV)", WB),
  F("REPORTED", "Later arrest: Early was arrested again in March 2026 following an unrelated incident and charged with resisting a public officer and second-degree trespassing. (WBTV)", WB),
  F("REPORTED", "Response on the bus: WSOC reports that, in the video, the driver waited at least 10 minutes before calling for help, until she arrived at the transit center in Uptown. CATS officials told WSOC that when an incident occurs, drivers should pull over, open the doors, call the Bus Operations Control Center and wait for assistance. (WSOC)", WS),
  F("REPORTED", "Family statement: A month after the attack, Godfrey's sister, Angelia Adams, told WSOC that he had suffered severe injuries, was paralyzed and was confined to a hospital bed. (WSOC)", WS),
  F("REPORTED", "Earlier charge status: WSOC reports that the previous attempted murder charge could be dropped following the new murder charge. (WSOC)", WS),
  F("UNPROVEN", "The sources read do not report the exact date of Godfrey's death, the outcome of the scheduled Dec. 29 court appearance, or defense counsel's response to the new charge.", WB),
 ],
 "developments": [
  D("2025-03-06", "REPORTED: James Godfrey is attacked on a Charlotte CATS bus and suffers severe injuries that leave him paralyzed. Early is arrested after the attack. (WBTV; WSOC)", WB),
  D("2025-06-01", "REPORTED: Court records show Early was released from the Mecklenburg County jail in June 2025 (exact day not stated) after posting a $200,000 bond. (WBTV)", WB),
  D("2026-03-01", "REPORTED: Early is arrested in March 2026 (exact day not stated) in an unrelated incident and charged with resisting a public officer and second-degree trespassing. (WBTV)", WB),
  D("2026-12-28", "REPORTED: After Godfrey's death, Early is charged with second-degree murder without regard. (WBTV; WSOC)", WB),
  D("2026-12-29", "REPORTED: WBTV and WSOC report the murder charge. WBTV reports Early was scheduled to appear in court this day. (WBTV; WSOC)", WS),
 ],
 "commentary": [
  C("WBTV (Dec. 29, 2026): Man charged with murder after Charlotte bus attack paralyzed veteran", WB),
  C("WSOC TV (Dec. 29, 2026): Man charged with murder after CATS bus attack victim dies", WS),
 ],
 "contacts": [
  contact("charlotte-cmpd-godfrey", "Charlotte-Mecklenburg Police Department", "704-432-6296", "Public Records Unit", "CMPD organization and contacts", CMPD),
  contact("charlotte-meck-da-godfrey", "Mecklenburg County District Attorney's Office (NC Prosecutorial District 26)", "704-686-0700", "Main line", "Official District Attorney website", MDA),
 ],
 "action": {"text": "Any person may lawfully request releasable public records from the Charlotte-Mecklenburg Police Department or the Charlotte Area Transit System under the North Carolina Public Records Law (N.C. Gen. Stat. Ch. 132), subject to exemptions, or send a courteous inquiry to the Mecklenburg County District Attorney's Office about the case status. The defendant is presumed innocent unless proven guilty." + TAIL,
            "links": [C("Charlotte-Mecklenburg Police Department", CMPD), C("Mecklenburg County District Attorney", MDA), NC_LAW]},
}
entries.append(finish(e, '"Moses Luther Early" OR "Moses Early" OR "James Godfrey" OR "James Markham Godfrey"',
 [local("WBTV (local TV)", "2026-12-29T10:51:48-05:00", "Man charged with murder after Charlotte bus attack paralyzed veteran", WB, 1,
        "article page publish timestamp (datePublished 2026-12-29T15:51:48Z / 10:51 a.m. ET)"),
  local("WSOC TV (local TV)", "2026-12-29T15:31:14-05:00", "Man charged with murder after CATS bus attack victim dies", WS, 1,
        "article page publish timestamp (datePublished 2026-12-29T20:31:14Z / 3:31 p.m. ET)")],
 "Day 0 = Dec. 28, 2026 (second-degree murder charge). Approximate development dates (2025-06-01 and 2026-03-01) mark the month reported.",
 "Local reporting on Dec. 29, 2026 included WCNC and Queen City News, listed by Google News, as well as WBTV at 10:51 a.m. ET and WSOC at 3:31 p.m. ET."))

# ---------------- Mocksville ----------------
DE = "https://ourdavie.com/2026/12/28/two-dead-after-monday-morning-shooting/"
AB = "https://abc45.com/news/local/two-dead-four-children-unharmed-following-shooting-in-mocksville"
US = "https://www.usmagazine.com/crime-news/news/mom-shot-after-protective-order-against-husband-expired/"
DC = "https://dcsonc.com/contacts.htm"
DK = "https://www.nccourts.gov/locations/davie-county/contact-directory"
e = {
 "id": "leah-clubb-mocksville", "times": True,
 "share": "Leah Camille Clubb, 30, was fatally shot in Mocksville, North Carolina, on Dec. 28, 2026, while her four children were with her. A domestic violence protective order she had obtained against Christopher Michael Clubb, 33, who also died at the scene, had been dismissed by a court on Nov. 16. 0 of 32 tracked national outlets found.",
 "person": "Leah Camille Clubb, 30 (victim); Christopher Michael Clubb, 33 (died at the scene; investigation ongoing)",
 "late_after": 3, "score": False, "date": "2026-12-28",
 "title": "Mother of Four Fatally Shot Six Weeks After Court Dismissed Protective Order: Mocksville, NC",
 "hero": "On the morning of Dec. 28, 2026, Davie County deputies found Leah Camille Clubb, 30, fatally shot in a Mocksville parking lot; her four children were present and were not physically injured. Christopher Michael Clubb, 33, the children's father, also died at the scene. Sheriff's records show a domestic violence protective order was issued Aug. 28 and dismissed by the court Nov. 16, 2026. Checked Dec. 29, 2026: 0 of 32 tracked national outlets found.",
 "summary": "Leah Camille Clubb, 30, was fatally shot in Mocksville on Dec. 28, 2026, in the presence of her four children. A court had dismissed a protective order against Christopher Clubb on Nov. 16; he also died at the scene. Reported by the Davie County Enterprise Record and ABC45. 0 of 32 tracked national outlets found.",
 "facts": [
  F("REPORTED", "Initial call: Davie County Sheriff's Office deputies responded around 6:34 a.m. on Dec. 28, 2026, to calls reporting gunshots near East Lexington Road and East Lake Drive in Mocksville. They found Leah Camille Clubb, 30, with a gunshot wound. (Davie County Enterprise Record; ABC45)", DE),
  F("REPORTED", "Children: Four children were present. None were physically injured, and all four were placed in the care of the Davie County Department of Social Services. Investigators identified Christopher Clubb as their father. (Davie County Enterprise Record; ABC45)", AB),
  F("REPORTED", "Second death: While deputies were at the scene, Christopher Michael Clubb, 33, exited an apartment armed with a firearm. A deputy fired one round toward him; the sheriff's office said he then died at the scene by suicide. Both were pronounced dead. (Davie County Enterprise Record; ABC45)", DE),
  F("DOCUMENTED", "Earlier call and protective order: The sheriff's office release, quoted by the Davie County Enterprise Record, states that deputies responded Aug. 27, 2026 to a reported misdemeanor crime of domestic violence involving the two. A domestic violence protective order listing Leah Clubb as complainant and Christopher Clubb as defendant was issued Aug. 28, 2026, and the court dismissed it on Nov. 16, 2026. ABC45 reports the same sequence. (Davie County Enterprise Record; ABC45)", DE),
  F("REPORTED", "Investigation: The N.C. State Bureau of Investigation is investigating the deputy's use of force. The North Carolina Office of the Chief Medical Examiner is to conduct autopsies to determine the cause and manner of both deaths. ABC45 reported that authorities had not determined a motive. (Davie County Enterprise Record; ABC45)", AB),
  F("REPORTED", "Family statement, as relayed by Us Weekly: Citing WFMY News 2, Us Weekly reported that Leah Clubb's father, Tim West, said the couple was estranged and that she had told him several times she was scared. (Us Weekly)", US),
  F("UNPROVEN", "The sources read do not give the court's reason for dismissing the protective order or the results of the autopsies. Us Weekly reported on Dec. 29 that the sheriff's statement did not confirm that Christopher Clubb shot Leah Clubb; no charges were reported in the sources read.", US),
  F("DOCUMENTED", "If you or someone you know is in crisis, call or text 988. The National Domestic Violence Hotline is 1-800-799-7233 (text START to 88788). (ABC45; Us Weekly)", AB),
 ],
 "developments": [
  D("2026-08-27", "DOCUMENTED: Davie County deputies respond to a reported misdemeanor domestic violence incident involving Leah and Christopher Clubb. (Davie County Enterprise Record; ABC45)", DE),
  D("2026-08-28", "DOCUMENTED: A domestic violence protective order is issued, with Leah Clubb as complainant and Christopher Clubb as defendant. (Davie County Enterprise Record; ABC45)", DE),
  D("2026-11-16", "DOCUMENTED: The court dismisses the protective order. (Davie County Enterprise Record; ABC45)", DE),
  D("2026-12-28", "REPORTED: Leah Clubb is fatally shot in Mocksville; Christopher Clubb dies at the scene. The State Bureau of Investigation is contacted to investigate the deputy's use of force. (Davie County Enterprise Record; ABC45)", AB),
  D("2026-12-29", "REPORTED: Us Weekly, outside the 32 tracked national outlets, publishes a report citing the sheriff's office and WFMY News 2. (Us Weekly)", US),
 ],
 "commentary": [
  C("Davie County Enterprise Record (Dec. 28, 2026): Two dead after Monday morning shooting", DE),
  C("ABC45 (Dec. 28, 2026): Two dead, four children unharmed following shooting in Mocksville", AB),
  C("Us Weekly (Dec. 29, 2026): Mom of 4 Fatally Shot in Front of Children After Protective Order Against Estranged Husband Expired", US),
 ],
 "contacts": [
  contact("davie-nc-so", "Davie County Sheriff's Office (North Carolina)", "336-751-6238", "Sheriff's Office non-emergency line", "Sheriff's Office contacts", DC),
  contact("davie-nc-da", "Davie County District Attorney, Mocksville (North Carolina)", "336-936-3010", "District Attorney", "Davie County Contact Directory (NC Judicial Branch)", DK),
  contact("davie-nc-clerk", "Davie County Clerk of Superior Court (North Carolina)", "336-936-3000", "Clerk of Superior Court", "Davie County Contact Directory (NC Judicial Branch)", DK),
 ],
 "action": {"text": "Any person may lawfully request releasable public records from the Davie County Sheriff's Office under the North Carolina Public Records Law (N.C. Gen. Stat. Ch. 132), subject to exemptions for active investigations, or ask the Davie County Clerk of Superior Court about public court records. A courteous inquiry may be sent to the District Attorney's Office about the status of the investigation. Please respect the privacy of the surviving children." + TAIL,
            "links": [C("Davie County Sheriff's Office", DC), C("Davie County Court Directory", DK), NC_LAW]},
}
entries.append(finish(e, '"Leah Clubb" OR "Christopher Clubb" OR "Leah Camille Clubb" OR "Christopher Michael Clubb"',
 [local("Davie County Enterprise Record (local newspaper)", "2026-12-28T09:35:00-05:00", "Two dead after Monday morning shooting", DE, 0,
        "article page publish timestamp (datePublished 2026-12-28T14:35:00Z / 9:35 a.m. ET)"),
  local("ABC45 (local TV)", "2026-12-28T18:16:35-05:00", "Two dead, four children unharmed following shooting in Mocksville", AB, 0,
        "article page publish timestamp (datePublished 2026-12-28T18:16:35-05:00)")],
 "Day 0 = Dec. 28, 2026 (the shooting).",
 "Local reports on Dec. 28, 2026 included the Davie County Enterprise Record at 9:35 a.m. ET and ABC45 at 6:16 p.m. ET.",
 "Us Weekly's Dec. 29 headline said the protective order had 'expired'; its article text, like the two local reports, said the court dismissed it in November."))

# ---------------- Iaeger ----------------
VA = "https://www.wvva.com/2026/12/29/iaeger-mayor-town-recorder-arrested/"
VN = "https://www.wvnstv.com/news/crime/mcdowell-county-crime/mayor-of-iager-arrested-on-counts-of-embezzlement-falsifying-accounts/"
LP = "https://www.lootpress.com/mcdowell-county-mayor-town-recorder-charged-with-embezzlement-of-municipal-funds/"
MC = "https://mcdowellcountycommission.com/county-directory/"
MP = "https://pai.wv.gov/offices/mcdowell-county-prosecutor-offices"
WVFOIA = "https://code.wvlegislature.gov/29B/"
e = {
 "id": "iaeger-wv-mayor-recorder-embezzlement", "times": True,
 "share": "McDowell County, West Virginia deputies arrested Iaeger Mayor Joe David Ford, 71, and Town Recorder Robert Bowles, 45, on Dec. 29, 2026, on charges including embezzlement and falsifying accounts. Ford denied misappropriating town money. 0 of 32 tracked national outlets found.",
 "person": "Joe David Ford, 71 (Iaeger mayor; charged, not convicted); Robert Bowles, 45 (town recorder; charged, not convicted)",
 "late_after": 3, "score": False, "date": "2026-12-29",
 "title": "Mayor and Town Recorder Arrested on Embezzlement and Falsifying Accounts Charges: Iaeger, WV",
 "hero": "On Dec. 29, 2026, McDowell County Sheriff's deputies arrested Iaeger Mayor Joe David Ford, 71, and Town Recorder Robert Bowles, 45. Both are charged with embezzlement and falsifying accounts, among other charges. Deputies found more than 50 town reimbursements to Ford, totaling more than $100,000, without receipts or documentation. Ford denied misappropriating the town's money. Checked Dec. 29, 2026: 0 of 32 tracked national outlets found.",
 "summary": "Iaeger, West Virginia's mayor and town recorder were arrested Dec. 29, 2026 on charges including embezzlement and falsifying accounts. The mayor denied misappropriating town money. Reported by WVVA and WVNS. 0 of 32 tracked national outlets found.",
 "facts": [
  F("REPORTED", "Arrests and charges: McDowell County Sheriff's deputies arrested Mayor Joe David Ford, 71, and Robert Bowles, 45, on the afternoon of Dec. 29, 2026, Chief Deputy Dalton Martin told WVVA. Both are charged with embezzlement and falsifying accounts. WVNS reports that McDowell County Magistrate Court records also list a charge against Ford concerning itemized statements of claims. (WVVA; WVNS) Both men are charged, not convicted, and are presumed innocent.", VA),
  F("REPORTED", "Payments to the mayor: Deputies found more than 50 reimbursements from the town to Ford, totaling more than $100,000, that did not have receipts or documentation. (WVVA) Lootpress, citing the criminal complaint, put the transactions associated with Ford at $106,772.53 and said investigators alleged that more than $100,000 in transactions lacked adequate supporting documentation. (Lootpress)", VA),
  F("REPORTED", "Mayor's response: Ford denied misappropriating the town's money, according to a police report cited by WVVA. (WVVA; Lootpress)", VA),
  F("REPORTED", "Town recorder: Bowles allegedly admitted to forging Ford's signature, issuing checks with no work performed, giving himself fraudulent reimbursement checks and using town money for personal purchases. Deputies found 62 checks to a local business totaling more than $53,000. Bowles is also charged with conspiracy. (WVVA)", VA),
  F("REPORTED", "Ongoing investigation: Martin said five more people will be charged and arrested as a result of the month-long investigation. (WVVA)", VA),
  F("UNPROVEN", "The sources read do not report bond amounts, court dates, whether any money has been recovered, or the identities of others who may be charged.", VA),
 ],
 "developments": [
  D("2026-12-29", "REPORTED: McDowell County deputies arrest Iaeger Mayor Joe David Ford and Town Recorder Robert Bowles on charges including embezzlement and falsifying accounts. (WVVA; WVNS)", VA),
 ],
 "commentary": [
  C("WVVA (Dec. 29, 2026): Iaeger mayor, town recorder arrested", VA),
  C("WVNS (Dec. 29, 2026): Mayor of Iaeger arrested on counts of embezzlement, falsifying accounts", VN),
  C("Lootpress (Dec. 29, 2026): McDowell County mayor, town recorder charged with embezzlement of municipal funds", LP),
 ],
 "contacts": [
  contact("mcdowell-wv-so", "McDowell County Sheriff's Office (West Virginia)", "304-436-8525", "Sheriff's Office desk phone", "McDowell County office directory", MC),
  contact("mcdowell-wv-pa", "McDowell County Prosecuting Attorney (West Virginia)", "304-436-8551", "Prosecuting Attorney office", "WV Prosecuting Attorneys Institute directory", MP),
 ],
 "action": {"text": "Any person may lawfully submit a request for releasable public records to the McDowell County Sheriff's Office under the West Virginia Freedom of Information Act (W. Va. Code Ch. 29B), subject to exemptions for active investigations, or send a courteous inquiry to the McDowell County Prosecuting Attorney about the case status. The defendants are presumed innocent unless proven guilty." + TAIL,
            "links": [C("McDowell County office directory", MC), C("McDowell County Prosecuting Attorney", MP), C("West Virginia Freedom of Information Act, Chapter 29B", WVFOIA)]},
}
entries.append(finish(e, "Iaeger",
 [local("WVNS (local TV)", "2026-12-29T17:38:43-05:00", "Mayor of Iaeger arrested on counts of embezzlement, falsifying accounts", VN, 0,
        "WVNS public RSS feed timestamp (22:38:43 GMT / 5:38 p.m. ET); full article was not accessible"),
  local("WVVA (local TV)", "2026-12-29T17:43:29-05:00", "Iaeger mayor, town recorder arrested", VA, 0,
        "article page publish timestamp (datePublished 2026-12-29T22:43:29Z / 5:43 p.m. ET)")],
 "Day 0 = Dec. 29, 2026 (arrests).",
 "WVNS published at 5:38 p.m. ET and WVVA at 5:43 p.m. ET on Dec. 29, 2026."))

for entry in entries:
    ex = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
    if ex:
        cs["cases"][ex[0]] = entry
        print("UPDATED", entry["id"])
    else:
        cs["cases"].append(entry)
        print("APPENDED", entry["id"])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
