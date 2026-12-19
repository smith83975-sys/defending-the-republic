"""Build the Ashley Travis (Pensacola, Escambia County, FL) case study and merge it into data/case_studies.json (other cases kept).
Facts come from local Pensacola/Gulf Coast outlets (WEAR TV ABC 3, FOX10 News WALA, Pensacola News Journal, WKRG News 5, NorthEscambia.com), each with a URL.
National first-found dates: Google News site: searches (data/raw/travis_gnews.json, scripts/travis_gn_fetch.py) run Dec. 19, 2026.
Race/ethnicity: none of the local sources cited state the race or ethnicity of the victims or the accused, so race is not stated here.
Minors: never named or pictured (ages only: a 10-year-old son, a 14-year-old boy, a 13-year-old girl, and a 5-year-old girl).
No photos: no family-released or official photo was provided to this site; initials shown. No booking photo."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-12-09T00:00:00-06:00").date()  # Shooting date (Wednesday, Dec. 9, 2026, ~11:16 p.m. CST)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

WEAR_DEC10 = "https://weartv.com/news/local/man-charged-for-escambia-county-double-homicide-had-13-prior-felonies-was-on-probation"
WEAR_DEC18 = "https://weartv.com/news/local-elections/escambia-county-double-murder-suspect-denied-bond-during-court-appearance"
FOX10_DEC18 = "https://www.fox10tv.com/2026/12/18/judge-orders-pretrial-detention-man-charged-deaths-mother-her-son/"
WKRG_DEC10 = "https://www.wkrg.com/northwest-florida/escambia-county/pensacola-man-faces-murder-charges-after-woman-and-child-killed-two-other-children-targeted/"
NE_DEC10 = "https://www.northescambia.com/2026/12/13-time-convicted-felon-charged-with-murder-after-woman-10-year-old-son-killed"
PNJ_DEC11 = "https://www.pnj.com/story/news/crime/2026/12/11/pensacola-antwan-edwards-on-probation-during-death-of-mom-son/93188837007/"
PNJ_DEC14 = "https://www.pnj.com/story/news/crime/2026/12/14/pensacola-antwan-edwards-killed-ashley-travis-over-texts-report-says/93195408007/"
PNJ_DEC18 = "https://www.pnj.com/story/news/crime/2026/12/18/pensacola-antwan-edwards-detained-before-trial-for-ashley-travis-death/93229010007/"

LOCAL = [
    ("WKRG News 5", "2026-12-10T16:00:00-06:00", "Convicted felon arrested after shooting death of Escambia County woman and her 10-year-old son", WKRG_DEC10, "article publish date (Dec. 10, 2026)"),
    ("WEAR TV (ABC 3)", "2026-12-10T16:57:00-06:00", "Pensacola man charged for double homicide had 13 prior felonies, was on probation", WEAR_DEC10, "article publish time (Dec. 10, 4:57 p.m. CST)"),
    ("NorthEscambia.com", "2026-12-10T18:00:00-06:00", "13-Time Convicted Felon Charged With Murder After Woman, 10-Year-Old Son Killed", NE_DEC10, "article publish date (Dec. 10, 2026)"),
    ("Pensacola News Journal", "2026-12-11T12:00:00-06:00", "Man accused of killing mom, child got probation instead of prison last year", PNJ_DEC11, "article publish date (Dec. 11, 2026)"),
    ("FOX10 News (WALA)", "2026-12-18T15:58:00-06:00", "Judge orders pretrial detention for man charged in deaths of a mother and her son", FOX10_DEC18, "article publish time (Dec. 18, 3:58 p.m. CST)"),
]

NAT_FOUND = {}

NOTE = (
    'Not found in Google News site: searches ("Antwan Edwards" OR "Ashley Travis" Pensacola OR '
    '("Hernandez Street" Pensacola shooting) OR ("Escambia County" "13 prior felonies")) for Dec. 9 to Dec. 19, 2026. '
    "Search indexes miss articles; this records what we could find and says nothing about why."
)

rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in NAT_FOUND:
        t, ti, u, h = NAT_FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))

case = {
    "id": "ashley-travis",
    "times": True,
    "share": "Ashley Travis, 38, and her 10-year-old son were fatally shot in Pensacola, FL on Dec. 9, 2026. Court records show the accused had 13 prior felony convictions and received 3 years of probation in August 2025 on a felon-with-a-firearm charge instead of a 30-month prison minimum. 0 of 32 tracked national outlets covered it. See the record:",
    "person": "Ashley Travis",
    "late_after": 3,
    "score": False,
    "date": "2026-12-09",
    "title": "Thirteen Prior Felonies, Sentenced to Probation: Ashley Travis",
    "hero": "Ashley Travis, 38, and her 10-year-old son were fatally shot on West Hernandez Street in Pensacola, Florida, on Dec. 9, 2026, and a 14-year-old boy was wounded. Antwan Cavett Edwards, 48, is charged with two counts of first-degree premeditated murder; court records show he had 13 prior felony convictions and was on three years of probation imposed in August 2025 after a felon-in-possession-of-a-firearm conviction. On Dec. 18, 2026, a judge denied bond and ordered pretrial detention.",
    "summary": "Around 11:16 p.m. CST on Wednesday, Dec. 9, 2026, Escambia County Sheriff's Office deputies responded to a 911 call on the 2200 block of West Hernandez Street in Pensacola's Brownsville neighborhood. Deputies say Antwan Cavett Edwards, 48, argued with his live-in girlfriend, Ashley Travis, 38, then fatally shot her, fired at a 13-year-old girl who escaped unharmed, shot a 14-year-old boy in the shoulder, and fatally shot Travis's 10-year-old son outside the home; a 5-year-old girl was also inside. Edwards was arrested that night and charged with two counts of first-degree premeditated murder, two counts of attempted first-degree premeditated murder, two counts of child cruelty/abuse, and one count of possession of a firearm by a convicted felon; he is presumed innocent. WEAR TV and the Pensacola News Journal report that court records show Edwards had 13 prior felony convictions — dating back to 1994, including robbery with a weapon, aggravated battery, aggravated assault with a deadly weapon, fleeing and eluding, and narcotics offenses — and was on three years of probation imposed in August 2025 by then-Circuit Judge Linda Nobles (now retired) after pleading no contest to felon in possession of a firearm or ammunition, a downward departure below a sentencing scoresheet minimum of 30.15 months in state prison. On Friday, Dec. 18, 2026, Circuit Judge John Miller granted the State Attorney's motion for pretrial detention and denied bond; arraignment is scheduled for Dec. 31, 2026. Five Gulf Coast local outlets covered the killings, the probation record, and the Dec. 18 detention hearing; across all 32 tracked national outlets, Google News site: searches found zero stories.",
    "facts": [
        {"text": "Killings and surviving children (Escambia County Sheriff Chip Simmons briefing; WEAR TV; FOX10 News; WKRG News 5; NorthEscambia.com): on Wednesday, Dec. 9, 2026, around 11:16 p.m. CST, deputies were dispatched to 2203 West Hernandez Street in Pensacola's Brownsville community. Investigators say Antwan Cavett Edwards, 48, fatally shot his live-in partner, Ashley Travis, 38, fired at a 13-year-old girl who escaped unhurt, shot a 14-year-old boy in the shoulder (who hid and called 911), and fatally shot Travis's 10-year-old son outside the home. A 5-year-old girl was also present and was recovered unharmed when Edwards was arrested later that night. Per site policy, no minor is named or pictured.", "url": WEAR_DEC18, "label": "DOCUMENTED"},
        {"text": "Charges and Dec. 18 pretrial detention order (WEAR TV, Dec. 18, 2026; FOX10 News, Dec. 18, 2026; Pensacola News Journal, Dec. 18, 2026): Edwards is charged with two counts of first-degree premeditated murder, two counts of attempted first-degree premeditated murder, two counts of child cruelty/abuse, and one count of possession of a weapon by a convicted felon. On Friday, Dec. 18, 2026, Circuit Judge John Miller granted the State Attorney's motion for pretrial detention and denied a defense request for bond, citing the need 'to protect the community from the risk of physical harm.' Arraignment is set for Dec. 31, 2026. Edwards is charged, not convicted, and presumed innocent.", "url": FOX10_DEC18, "label": "DOCUMENTED"},
        {"text": "Prior record and August 2025 probation sentence (WEAR TV, Dec. 10, 2026; Pensacola News Journal, Dec. 11, 2026; NorthEscambia.com, Dec. 10, 2026): court records show Edwards had 13 prior felony convictions dating back to 1994, including robbery with a weapon, aggravated battery, aggravated assault with a deadly weapon, fleeing and eluding, and narcotics charges, and had previously been designated a habitual felony offender. In August 2025, after Edwards pleaded no contest to possessing a firearm or ammunition as a convicted felon — carrying a sentencing scoresheet minimum of 30.15 months in state prison (up to 15 years) — then-Circuit Judge Linda Nobles (now retired) accepted a downward departure and sentenced him to three years of probation. He was on that probation at the time of the Dec. 9 shootings.", "url": WEAR_DEC10, "label": "DOCUMENTED"},
        {"text": "Race or ethnicity: none of the local sources cited state the race or ethnicity of the victims or the accused, so race is not stated here. Minors: four children (ages 5, 10, 13, and 14) were present; none are named or pictured. No photos are shown: no family-released or official photo was provided to this site, and no booking photo is used.", "url": WEAR_DEC18, "label": "DOCUMENTED"},
        {"text": "Media record: Gulf Coast local outlets (WEAR TV, Pensacola News Journal, FOX10 News, WKRG News 5, and NorthEscambia.com) reported the Dec. 9 killings, Edwards's 13 prior felonies and August 2025 probation sentence, and the Dec. 18 pretrial detention order. Across all 32 tracked national outlets, Google News site: searches from Dec. 9 through Dec. 19, 2026 found zero stories (0 of 32). Why national outlets did not cover the case: UNPROVEN; this records what we found and says nothing about intent.", "url": WEAR_DEC10, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2025-08-01", "text": "August 2025 (exact day not stated in cited articles): after Antwan Cavett Edwards pleads no contest to possessing a firearm or ammunition as a convicted felon (carrying a 30.15-month prison minimum on his sentencing scoresheet), then-Circuit Judge Linda Nobles (now retired) accepts a downward departure and sentences him to three years of probation. (WEAR TV; Pensacola News Journal)", "url": PNJ_DEC11},
        {"date": "2026-12-09", "text": "Around 11:16 p.m. CST, Escambia County deputies respond to a shooting on the 2200 block of West Hernandez Street in Pensacola. Ashley Travis, 38, and her 10-year-old son are fatally shot, and a 14-year-old boy is shot in the shoulder. Edwards, 48, is arrested that night. (WEAR TV; WKRG News 5; NorthEscambia.com)", "url": WKRG_DEC10},
        {"date": "2026-12-10", "text": "Sheriff Chip Simmons briefs reporters; WEAR TV and NorthEscambia.com report court records showing Edwards had 13 prior felony convictions dating to 1994 and was on probation from the August 2025 firearm case. (WEAR TV; NorthEscambia.com)", "url": WEAR_DEC10},
        {"date": "2026-12-11", "text": "Pensacola News Journal reports that Edwards's sentencing scoresheet in the 2025 felon-in-possession case set a minimum legal sentence of 30.15 months in state prison before he received three years of probation. (Pensacola News Journal)", "url": PNJ_DEC11},
        {"date": "2026-12-18", "text": "Circuit Judge John Miller grants the State Attorney's motion for pretrial detention and denies bond, ordering Edwards held in the Escambia County Jail pending trial; arraignment is set for Dec. 31, 2026. Zero of 32 tracked national outlets had covered the case as of Dec. 19. (WEAR TV; FOX10 News; Pensacola News Journal)", "url": WEAR_DEC18},
        {"date": "2026-12-31", "text": "Scheduled: arraignment for Antwan Cavett Edwards in Escambia County Circuit Court. (WEAR TV; FOX10 News)", "url": WEAR_DEC18},
    ],
    "commentary": [
        {"label": "WEAR TV (Dec. 18, 2026): Escambia County double-murder suspect denied bond during court appearance", "url": WEAR_DEC18},
        {"label": "FOX10 News (Dec. 18, 2026): Judge orders pretrial detention for man charged in deaths of a mother and her son", "url": FOX10_DEC18},
        {"label": "Pensacola News Journal (Dec. 18, 2026): Pensacola man denied bond for mom-son slayings 'to protect community'", "url": PNJ_DEC18},
        {"label": "Pensacola News Journal (Dec. 11, 2026): Man accused of killing mom, child got probation instead of prison last year", "url": PNJ_DEC11},
        {"label": "WEAR TV (Dec. 10, 2026): Pensacola man charged for double homicide had 13 prior felonies, was on probation", "url": WEAR_DEC10},
        {"label": "WKRG News 5 (Dec. 10, 2026): Convicted felon arrested after shooting death of Escambia County woman and her 10-year-old son", "url": WKRG_DEC10},
        {"label": "NorthEscambia.com (Dec. 10, 2026): 13-Time Convicted Felon Charged With Murder After Woman, 10-Year-Old Son Killed", "url": NE_DEC10},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "escambia-so", "org": "Escambia County Sheriff's Office", "emails": [], "phones": [{"value": "850-436-9630", "role": "front desk / main", "source_url": "https://www.escambiaso.com/deptDirectory", "checked": "2026-12-19"}, {"value": "850-436-9390", "role": "public records", "source_url": "https://www.escambiaso.com/deptDirectory", "checked": "2026-12-19"}], "web": "https://www.escambiaso.com/deptDirectory", "form_only": False},
        {"id": "fl-sao-1st", "org": "Office of the State Attorney, First Judicial Circuit of Florida", "emails": [], "phones": [{"value": "850-595-4200", "role": "Pensacola main office", "source_url": "https://osa1.org/about/", "checked": "2026-12-19"}], "web": "https://osa1.org/about/", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your Florida state legislators if you live in Florida, and ask how Florida downward-departure sentencing rules and probation supervision apply when a defendant with 13 prior felony convictions pleads no contest to felon in possession of a firearm. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Find your Florida legislators (flsenate.gov)", "url": "https://www.flsenate.gov/Senators/Find"},
        ],
    },
    "method": 'Local first-found times come from article publish timestamps and Google News RSS site: searches (data/raw/travis_gnews.json). National outlets were checked with Google News site: searches ("Antwan Edwards" OR "Ashley Travis" Pensacola OR ("Hernandez Street" Pensacola shooting) OR ("Escambia County" "13 prior felonies")) for Dec. 9 to Dec. 19, 2026. \'Not found\' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 9, 2026, the date of the shootings. The accused is presumed innocent. No photos are used, and no minor is named or pictured. No Targets. Just Truth.',
    "related": ["dm-law"],
    "clauses": ["preamble", "am14", "am5-due", "am6"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ashley-travis ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
