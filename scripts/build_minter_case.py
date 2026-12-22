"""Build the Stephanie Minter (Hybla Valley, Fairfax County, VA) case file (idempotent).
Day 0 = 2026-02-23 (killing). Re-entered news Dec. 21, 2026 via official DHS ICYMI release.
32 tracked national outlets checked Dec. 22, 2026 via Google News RSS + web search cross-checks."""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

FCPD_FEB25 = "https://fcpdnews.org/2026/02/25/man-charged-for-hybla-valley-homicide/"
DHS_DEC21 = "https://www.dhs.gov/news/2026/12/21/icymi-angel-mom-cheryl-minters-daily-wire-op-ed-illegal-alien-crime-fairfax-county"
FOX_FEB27 = "https://www.foxnews.com/politics/dem-governor-under-fire-after-illegal-alien-allegedly-stabs-woman-death-bus-stop"
WEX_FEB28 = "https://www.washingtonexaminer.com/news/crime/4475297/illegal-immigrant-stabbed-woman-arrested-30-times/"
NMAX_MAR2 = "https://www.newsmax.com/us/virginia-crime-stephanie-minter/2026/03/02/id/1247993/"
NYP_MAR3 = "https://nypost.com/2026/03/03/us-news/pathetic-reason-illegal-migrant-who-hacked-mom-to-death-in-lefty-dc-suburb-was-free-despite-30-arrests/"
NW_MAR3 = "https://www.newsweek.com/virginia-bus-stop-stabbing-11610829"
FOX5_MAR4 = "https://www.fox5dc.com/news/fairfax-police-warned-prosecutors-about-repeat-offender-months-before-deadly-bus-stop-stabbing"
WSJ_MAR12 = "https://www.wsj.com/opinion/justice-department-should-investigate-stephanie-minters-killing-d1a354bd"
WT_APR27 = "https://www.washingtontimes.com/news/2026/apr/27/cheryl-minter-mother-slain-virginia-woman-seeks-ouster-fairfax-county/"
BREIT_MAY14 = "https://www.breitbart.com/politics/2026/05/14/angel-mom-of-stephanie-minter-my-daughters-murder-was-preventable-judicial-system-failed-her/"
FFX_AUG13 = "https://www.ffxnow.com/2026/08/13/witnesses-testify-to-odd-behavior-of-suspect-in-fatal-stabbing-at-hybla-valley-bus-stop/"
DC_AUG24 = "https://dailycaller.com/2026/08/24/virginia-woman-slain-illegal-launches-petition-to-boot-progressive-prosecutor/"
FFX_OCT30 = "https://www.ffxnow.com/2026/10/30/suspect-in-fatal-stabbing-at-hybla-valley-bus-stop-will-undergo-competency-review/"
WJLA_NOV20 = "https://wjla.com/news/local/virginia-mother-sues-fairfax-sheriff-county-leaders-over-daughters-wrongful-death"
DW_DEC7 = "https://www.dailywire.com/news/an-illegal-immigrant-killed-my-daughter-steve-descano-could-have-stopped-it"

DAY0 = datetime.date(2026, 2, 23)
def da(d): return (datetime.date.fromisoformat(d[:10]) - DAY0).days

NOT_FOUND = 'Not found in Dec. 22, 2026 Google News site: and web searches ("Stephanie Minter"; "Abdul Jalloh"). Not found is a data point, not proof, and says nothing about why.'

HITS = {
    "fox": ("2026-02-27T18:58:00-05:00", "Dem governor under fire after illegal alien allegedly stabs woman to death at bus stop: 'Heinous'", FOX_FEB27, "article page (Feb. 27, 2026, 6:58 p.m. EST)"),
    "examiner": ("2026-02-28T09:36:00-05:00", "Illegal immigrant who stabbed woman to death at Fairfax bus stop previously arrested over 30 times", WEX_FEB28, "article page (Feb. 28, 2026, 9:36 a.m. ET)"),
    "newsmax": ("2026-03-02T00:00:00-05:00", "Fatal Bus Shelter Attack Ignites Immigration Debate", NMAX_MAR2, "web search result (dated March 2, 2026)"),
    "nypost": ("2026-03-03T07:08:00-05:00", "The pathetic reason illegal migrant who 'hacked mom to death' in lefty DC suburb was free — despite 30 arrests", NYP_MAR3, "article page (March 3, 2026, 7:08 a.m. ET)"),
    "newsweek": ("2026-03-03T00:00:00-05:00", "Fury As Immigrant With Over 30 Arrests Allegedly Kills Woman At Bus Stop", NW_MAR3, "article page / search index (March 3, 2026)"),
    "wsj": ("2026-03-12T00:00:00-04:00", "Opinion | Justice Department Should Investigate Stephanie Minter's Killing", WSJ_MAR12, "opinion piece; Google News site: search (March 12, 2026)"),
    "washtimes": ("2026-04-27T00:00:00-04:00", "Mom of slain Va. woman seeks ouster of Fairfax County prosecutor over illegal immigrant stance", WT_APR27, "web search result (dated April 27, 2026)"),
    "breitbart": ("2026-05-14T00:00:00-04:00", "Angel Mom of Stephanie Minter: My Daughter's Murder was 'Preventable,' Judicial System Failed Her", BREIT_MAY14, "web search result (dated May 14, 2026)"),
    "dailycaller": ("2026-08-24T00:00:00-04:00", "Mother Of Woman Allegedly Slain By Illegal Launches Petition To Boot Progressive Prosecutor", DC_AUG24, "web search result (dated Aug. 24, 2026)"),
    "dailywire": ("2026-12-07T00:00:00-05:00", "An Illegal Immigrant Killed My Daughter. Steve Descano Could Have Stopped It.", DW_DEC7, "op-ed by Cheryl Minter cited in DHS Dec. 21, 2026 release (note: HotAir linked an Oct. 26 copy; earliest date unverified)"),
}

NAT_LIST = [
    ("nypost","New York Post"),("fox","Fox News"),("cbs","CBS News"),("nyt","The New York Times"),
    ("usatoday","USA Today"),("abc","ABC News"),("newsweek","Newsweek"),("dailywire","The Daily Wire"),
    ("nbc","NBC News"),("washtimes","The Washington Times"),("guardian","The Guardian (US edition)"),("cnn","CNN"),
    ("breitbart","Breitbart News"),("ap","Associated Press"),("reuters","Reuters"),("msnow","MS NOW (formerly MSNBC)"),
    ("npr","NPR"),("pbs","PBS NewsHour"),("wsj","The Wall Street Journal"),("wapo","The Washington Post"),
    ("latimes","Los Angeles Times"),("politico","Politico"),("thehill","The Hill"),("axios","Axios"),
    ("bloomberg","Bloomberg"),("examiner","Washington Examiner"),("dailycaller","The Daily Caller"),("newsmax","Newsmax"),
    ("epoch","The Epoch Times"),("huffpost","HuffPost"),("time","TIME"),("bi","Business Insider"),
]

rows = [
    {"outlet_id": None, "outlet": "Fairfax County Police Department (release)", "scope": "local", "first": "2026-02-25T00:00:00-05:00", "title": "Man Charged for Hybla Valley Homicide", "url": FCPD_FEB25, "days_after": da("2026-02-25"), "how": "official release (Feb. 25, 2026)"},
    {"outlet_id": None, "outlet": "FOX 5 DC", "scope": "local", "first": "2026-03-04T14:34:00-05:00", "title": "Fairfax police warned prosecutors about repeat offender months before deadly bus stop stabbing", "url": FOX5_MAR4, "days_after": da("2026-03-04"), "how": "article page (March 4, 2026, 2:34 p.m. EST)"},
    {"outlet_id": None, "outlet": "FFXnow", "scope": "local", "first": "2026-08-13T13:15:00-04:00", "title": "Witnesses testify to 'odd' behavior of suspect in fatal stabbing at Hybla Valley bus stop", "url": FFX_AUG13, "days_after": da("2026-08-13"), "how": "article page (Aug. 13, 2026, 1:15 p.m.)"},
    {"outlet_id": None, "outlet": "WJLA 7News", "scope": "local", "first": "2026-11-20T08:55:00-05:00", "title": "Virginia mother sues Fairfax sheriff, county leaders over daughter's 'wrongful' death", "url": WJLA_NOV20, "days_after": da("2026-11-20"), "how": "article page (Nov. 20, 2026, 8:55 a.m.)"},
]
for oid, oname in NAT_LIST:
    if oid in HITS:
        first, title, url, how = HITS[oid]
        rows.append({"outlet_id": oid, "outlet": oname, "scope": "national", "first": first, "title": title, "url": url, "days_after": da(first), "how": how})
    else:
        rows.append({"outlet_id": oid, "outlet": oname, "scope": "national", "first": None, "title": "", "url": "", "days_after": None, "note": NOT_FOUND})

case = {
    "id": "stephanie-minter",
    "times": True,
    "share": "Stephanie Minter, 41, was fatally stabbed at a Fairfax County, Va. bus stop on Feb. 23, 2026. DHS says the accused had 30+ prior arrests; police emails warned prosecutors. 10 of 32 tracked national outlets covered it — 0 of 22 legacy broadcast/wire/metro papers including The Washington Post. See the record:",
    "person": "Stephanie Minter",
    "late_after": 3,
    "score": False,
    "date": "2026-02-23",
    "title": "Thirty Arrests, Police Warnings, and a Bus Stop: Stephanie Minter",
    "hero": "On the evening of Feb. 23, 2026, Stephanie Minter, 41, of Fredericksburg, Virginia, was found fatally stabbed inside a bus stop shelter in Hybla Valley, Fairfax County. Police arrested Abdul Jalloh, 32, the next day. DHS states he is a Sierra Leone national with more than 30 prior arrests; internal emails obtained by FOX 5 DC show a police major warned prosecutors after a Nov. 2025 release that it was 'not a question of if, but rather when' he would wound someone again. DHS highlighted her mother's op-ed on Dec. 21, 2026.",
    "summary": "Stephanie Minter, 41, was found dead with multiple upper-body stab wounds at a bus stop shelter at Richmond Highway and Arlington Drive in Hybla Valley, Fairfax County, Virginia, on Feb. 23, 2026. Fairfax County police arrested Abdul Jalloh (32 at arrest; 33 in later court filings) on Feb. 24 and charged him with second-degree murder; he is charged, not convicted. On Dec. 21, 2026, DHS issued an official release highlighting an op-ed by Minter's mother, Cheryl Minter. Across 32 tracked national outlets checked Dec. 22, 2026, 10 had a story found — Fox News, Washington Examiner, Newsmax, New York Post, Newsweek, WSJ Opinion, The Washington Times, Breitbart News, The Daily Caller, and The Daily Wire — and 0 of the other 22, including The Washington Post, NYT, CNN, CBS, NBC, ABC, AP, and Reuters, had a story found.",
    "facts": [
        {"label": "DOCUMENTED", "text": "Killing and charge (Fairfax County Police Department release, Feb. 25, 2026): on Feb. 23, 2026, at 7:16 p.m., officers responding to Richmond Highway and Arlington Drive in Hybla Valley found Stephanie Minter, 41, of Fredericksburg, in a bus stop shelter with multiple stab wounds to the upper body; she was pronounced deceased at the scene. On Feb. 24, at 4:01 p.m., officers arrested Abdul Jalloh, 32, of no fixed address, in the 8600 block of Richmond Highway in Woodlawn and charged him with second-degree murder. Charged, not convicted.", "url": FCPD_FEB25},
        {"label": "DOCUMENTED", "text": "DHS nationality and arrest-history statement (U.S. Department of Homeland Security press release, Dec. 21, 2026; Newsweek, March 3, 2026): DHS describes Abdul Jalloh as a Sierra Leone national living illegally in the United States who entered in 2012, and states he had been arrested more than 30 times prior to Minter's killing for offenses including rape, assault, drug possession, and firing a weapon. On Dec. 21, 2026, DHS issued an ICYMI release highlighting Cheryl Minter's Dec. 7 Daily Wire op-ed.", "url": DHS_DEC21},
        {"label": "REPORTED", "text": "Internal police warning emails (FOX 5 DC, March 4, 2026): internal emails reviewed by FOX 5 DC show Fairfax County police commanders questioned Jalloh's November 2025 release from custody, and a police major warned it was 'not a question of if, but rather when' Jalloh would 'maliciously wound (or worse)' someone again.", "url": FOX5_MAR4},
        {"label": "REPORTED", "text": "Prosecutor's office response (New York Post, March 3, 2026): the Fairfax County Commonwealth's Attorney's office told the Post that prosecutors were unable to pursue many prior cases against Jalloh because most of his victims were homeless and refused to testify against him.", "url": NYP_MAR3},
        {"label": "REPORTED", "text": "Court status (FFXnow, Aug. 13 and Oct. 30, 2026): following a preliminary hearing on Aug. 12, 2026, the second-degree murder charge against Jalloh (listed at 33) was certified to a grand jury in Fairfax County Circuit Court. On Oct. 14, 2026, Circuit Court Judge Manuel Capsalis entered an order for a mental competency evaluation.", "url": FFX_OCT30},
        {"label": "REPORTED", "text": "Civil lawsuit (WJLA 7News, Nov. 20, 2026): the America First Policy Institute filed a federal wrongful-death lawsuit in the Eastern District of Virginia on behalf of Minter's estate against the Fairfax County sheriff and county leaders.", "url": WJLA_NOV20},
        {"label": "REPORTED", "text": "Media malfeasance: what the record shows — checked Dec. 22, 2026 across 32 tracked national outlets via Google News site: searches and web search cross-checks. Ten outlets carried stories (Fox News Feb. 27, Washington Examiner Feb. 28, Newsmax March 2, New York Post March 3, Newsweek March 3, WSJ Opinion March 12, Washington Times April 27, Breitbart News May 14, Daily Caller Aug. 24, Daily Wire Dec. 7). None of the other 22 — including The Washington Post (the metro paper for Fairfax County), The New York Times, CNN, CBS News, NBC News, ABC News, AP, Reuters, USA Today, NPR, PBS NewsHour, Los Angeles Times, Politico, The Hill, Axios, Bloomberg, The Guardian, MS NOW, HuffPost, TIME, Business Insider, or The Epoch Times — had a story found. These are search results, not proof of absence, and say nothing about why.", "url": DHS_DEC21},
    ],
    "developments": [
        {"date": "2026-02-23", "text": "DOCUMENTED: Stephanie Minter, 41, is found fatally stabbed in a Hybla Valley, Fairfax County, Va. bus stop shelter at 7:16 p.m. (Fairfax County Police Department)", "url": FCPD_FEB25},
        {"date": "2026-02-24", "text": "DOCUMENTED: Police arrest Abdul Jalloh, 32, in Woodlawn, Va. at 4:01 p.m. and charge him with second-degree murder. Charged, not convicted. (FCPD)", "url": FCPD_FEB25},
        {"date": "2026-02-27", "text": "REPORTED: Fox News publishes the earliest tracked national outlet story found (6:58 p.m. EST), reporting DHS's statement on Jalloh's 30+ prior arrests. (Fox News)", "url": FOX_FEB27},
        {"date": "2026-03-03", "text": "REPORTED: New York Post and Newsweek report the killing; the Fairfax Commonwealth's Attorney's office tells the Post many prior cases were not pursued because victims were homeless and refused to testify. (NY Post; Newsweek)", "url": NYP_MAR3},
        {"date": "2026-03-04", "text": "REPORTED: FOX 5 DC reports internal emails showing a Fairfax police major warned after Jalloh's November 2025 release that it was 'not a question of if, but rather when' he would wound someone again. (FOX 5 DC)", "url": FOX5_MAR4},
        {"date": "2026-03-12", "text": "REPORTED: The Wall Street Journal publishes an opinion piece calling for a Justice Department investigation into Minter's killing. (WSJ)", "url": WSJ_MAR12},
        {"date": "2026-08-12", "text": "REPORTED: Following a preliminary hearing in Fairfax County General District Court, the second-degree murder case against Jalloh is certified to a grand jury. (FFXnow, Aug. 13)", "url": FFX_AUG13},
        {"date": "2026-10-14", "text": "REPORTED: Circuit Court Judge Manuel Capsalis orders a mental competency evaluation for Jalloh. (FFXnow, Oct. 30)", "url": FFX_OCT30},
        {"date": "2026-11-20", "text": "REPORTED: The America First Policy Institute files a federal wrongful-death lawsuit in E.D. Va. against Fairfax County officials on behalf of Minter's estate. (WJLA 7News)", "url": WJLA_NOV20},
        {"date": "2026-12-21", "text": "DOCUMENTED: DHS publishes an ICYMI press release highlighting Cheryl Minter's Dec. 7 Daily Wire op-ed about her daughter's killing. (DHS.gov)", "url": DHS_DEC21},
    ],
    "commentary": [
        {"label": "Fairfax County Police Dept. (Feb. 25, 2026): Man Charged for Hybla Valley Homicide", "url": FCPD_FEB25},
        {"label": "DHS.gov (Dec. 21, 2026): ICYMI — Angel Mom Cheryl Minter's Daily Wire Op-Ed", "url": DHS_DEC21},
        {"label": "FOX 5 DC (March 4, 2026): Internal emails show police warning before bus stop stabbing", "url": FOX5_MAR4},
        {"label": "WJLA 7News (Nov. 20, 2026): Federal wrongful-death lawsuit against Fairfax officials", "url": WJLA_NOV20},
        {"label": "Newsweek (March 3, 2026): Fury As Immigrant With Over 30 Arrests Allegedly Kills Woman At Bus Stop", "url": NW_MAR3},
        {"label": "New York Post (March 3, 2026): Fairfax prosecutor's office cites witness refusal in prior cases", "url": NYP_MAR3},
        {"label": "WSJ Opinion (March 12, 2026): Justice Department Should Investigate Stephanie Minter's Killing", "url": WSJ_MAR12},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "fairfax-pd", "org": "Fairfax County Police Department", "emails": [], "phones": [{"value": "703-691-2131", "role": "non-emergency", "source_url": FCPD_FEB25, "checked": "2026-12-22"}], "urls": [{"label": "FCPD News release", "url": FCPD_FEB25}]},
        {"id": "fairfax-oca", "org": "Office of the Fairfax County Commonwealth's Attorney", "emails": [], "phones": [{"value": "703-246-2776", "role": "office", "source_url": "https://www.fairfaxcounty.gov/commonwealthattorney/about-us", "checked": "2026-12-22"}], "urls": [{"label": "Office About Us (4110 Chain Bridge Rd., Suite 114, Fairfax, VA 22030)", "url": "https://www.fairfaxcounty.gov/commonwealthattorney/about-us"}]},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and Virginia state legislators if you live in Virginia, and ask how repeat-offender prosecutions, police warning memos, and federal immigration detainers are tracked and reviewed. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Virginia Legislative Information System", "url": "https://lis.virginia.gov/"},
        ],
    },
    "method": "Local dates come from official FCPD/DHS releases and article publish timestamps. All 32 tracked national outlets were checked Dec. 22, 2026 via Google News site: searches and web search cross-checks (Stephanie Minter; Abdul Jalloh). 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and says nothing about why. Day 0 = Feb. 23, 2026, the date of the killing. Abdul Jalloh is charged, not convicted. Nationality is reported only from DHS statements cited in published reports; race is not stated. No photos are used, and no minor is named or pictured. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("stephanie-minter ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
