"""Build the Shakiya Pridgen (Decatur, DeKalb County, GA) case study and merge it into data/case_studies.json (other cases kept).
Facts come from local Atlanta news outlets citing DeKalb County Police, DeKalb County Sheriff's Office, Fulton County court records, and the DeKalb County DA's office (WSB-TV Channel 2, FOX 5 Atlanta, CBS News Atlanta, 11Alive/WXIA, The Atlanta Journal-Constitution, Atlanta Black Star), each with a URL.
National first-found dates: Google News site: searches (data/raw/pridgen_gnews.json, scripts/pridgen_gn_fetch.py) run Dec. 18, 2026.
CBS News: the only cbsnews.com item found is a CBS News Atlanta local-station story (/atlanta/news/), so it is listed as local, not as national CBS News.
Race/ethnicity: the local outlets cited do not explicitly state the race of the victim or the accused, so race is not stated here.
Minors: surviving children and the unborn child are not named (ages/status only).
No photos: no family-released or official photo was provided to this site; initials shown. No booking photo."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-06-16T00:00:00-04:00").date()  # Attack date (Tuesday, June 16, 2026, ~5 a.m. EDT)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

FOX5_JUN = "https://www.fox5atlanta.com/news/man-arrested-after-pregnant-mother-unborn-child-killed-decatur"
FOX5_DEC = "https://www.fox5atlanta.com/video/fmc-aikl7dza49kmouhz"
CBS_ATL = "https://www.cbsnews.com/atlanta/news/arrest-made-in-decatur-shooting-that-killed-pregnant-woman-and-unborn-child/"
WSBTV = "https://www.wsbtv.com/news/local/dekalb-county/man-accused-killing-pregnant-mother-unborn-child-had-shot-someone-before-records-show/WHJVSH7DVJGMDIA6HCOYH32LMI/"
AJC = "https://www.ajc.com/news/2026/06/convicted-felon-charged-in-pregnant-womans-killing-in-dekalb-police-say/"
ELEVEN_JUN = "https://www.11alive.com/article/news/crime/man-arrested-shooting-killed-pregnant-woman-mother-unborn-baby-dekalb-county/85-dac60529-6f94-4ebc-a39f-5e46c3da02b6"
ELEVEN_DEC = "https://www.11alive.com/article/news/crime/convicted-killer-accused-of-killing-ex-girlfriend-baby-released-from-jail-again/85-f71b4836-73f2-42ee-b9f3-394eca8db634"
ABS = "https://atlantablackstar.com/2026/12/08/georgia-murder-suspect-devin-anthony-released-from-jail/"

LOCAL = [
    ("FOX 5 Atlanta", "2026-06-16T22:36:00-04:00", "Man arrested after pregnant mother, unborn child killed in Decatur", FOX5_JUN, "article publish time (June 16, 10:36 p.m. EDT)"),
    ("11Alive (WXIA Atlanta)", "2026-06-16T07:00:00+00:00", "Police arrest suspect in shooting that killed pregnant woman, unborn child in DeKalb County", ELEVEN_JUN, "Google News date (June 16, 2026)"),
    ("CBS News Atlanta (local station)", "2026-06-17T10:43:00-04:00", "Arrest made in Decatur shooting that killed pregnant woman and unborn child", CBS_ATL, "article publish time (June 17, 10:43 a.m. EDT)"),
    ("The Atlanta Journal-Constitution", "2026-06-17T07:00:00+00:00", "Suspect in pregnant woman's shooting death is convicted felon, DeKalb police say", AJC, "Google News date (June 17, 2026)"),
    ("WSB-TV Channel 2 Atlanta", "2026-06-18T04:51:00-04:00", "Man accused of killing pregnant mother, unborn child had shot someone before, records show", WSBTV, "article publish time (June 18, 4:51 a.m. EDT)"),
    ("Atlanta Black Star", "2026-12-08T08:00:00+00:00", "Georgia Man Accused of Killing Ex-Girlfriend and Unborn Son While on Probation for Another Man's Murder Released on Bond", ABS, "Google News date (Dec. 8, 2026)"),
]

NAT_FOUND = {}

NOTE = (
    'Not found in Google News site: searches ("Shakiya Pridgen" OR "Devin Anthony" Decatur OR "Devin Anthony" DeKalb) '
    "for June 16 to Dec. 18, 2026. Search indexes miss articles; this records what we could find and says nothing about why."
)
CBS_NOTE = NOTE + " The only cbsnews.com item found is a CBS News Atlanta local-station story (/atlanta/news/), listed above as local."

rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in NAT_FOUND:
        t, ti, u, h = NAT_FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=CBS_NOTE if oid == "cbs" else NOTE))

case = {
    "id": "shakiya-pridgen",
    "times": True,
    "share": "Shakiya Pridgen, 23, nine months pregnant, and her unborn son were fatally shot through her Decatur, GA bedroom window on June 16, 2026. The accused was on probation for a prior Fulton County homicide — and was released on bond in Sept./Dec. 2026. 0 of 32 tracked national outlets covered it. See the record:",
    "person": "Shakiya Pridgen",
    "late_after": 3,
    "score": False,
    "date": "2026-06-16",
    "title": "Out on Probation, Then Out on Bond: Shakiya Pridgen",
    "hero": "Shakiya Pridgen, 23, nine months pregnant, and her unborn son were fatally shot through her bedroom window as she slept in Decatur, Georgia, on June 16, 2026; her two other young children were in the room and survived. Court records show the accused had pleaded guilty under Georgia's First Offender Act to voluntary manslaughter in a prior Fulton County fatal shooting (11 months served, 19 years probation) — and after being charged with malice murder and feticide in Pridgen's killing, was granted a $100,000 bond in September and released from Fulton County Jail on Dec. 2, 2026.",
    "summary": "Early on Tuesday, June 16, 2026, DeKalb County police responded to an apartment complex in the 3300 block of Peppertree Circle in Decatur, Georgia, where Shakiya Pridgen, 23 — nine months pregnant, days after her baby shower — had been shot multiple times through her bedroom window as she slept. She and her unborn son died at the hospital; her two other young children were asleep in the room and survived unharmed. That same day, DeKalb County Sheriff's deputies and U.S. Marshals arrested ex-boyfriend Devin Anthony, 26, in Riverdale on felony charges including malice murder, feticide, and aggravated assault; he is presumed innocent. Fulton County court records obtained by WSB-TV Channel 2 show Anthony was indicted for murder in September 2021 in the fatal shooting of a man in Atlanta, later struck a negotiated plea deal under Georgia's First Offender Act reducing the charge to voluntary manslaughter (20-year sentence: 11 months in custody, balance on probation), and had his probation revoked in February 2026 after a failed drug test. Although initially held without bond in DeKalb County, Anthony was granted a $100,000 bond on Sept. 15, 2026 over the DeKalb County District Attorney's objection, posted 10% ($10,000), was transferred to Fulton County Jail on a probation warrant, and was released on Dec. 2, 2026. Atlanta local outlets covered the killing from June 16 and the release through Dec. 17, 2026; across all 32 tracked national outlets, Google News site: searches found zero stories.",
    "facts": [
        {"text": "Attack and arrests (DeKalb County Police & Sheriff's Office via CBS News Atlanta, FOX 5 Atlanta, WSB-TV): early Tuesday, June 16, 2026, officers responded to the 3300 block of Peppertree Circle in Decatur, GA, where Shakiya Pridgen, 23, who was nine months pregnant, was found with multiple gunshot wounds after shots were fired into her bedroom from outside. She and her unborn son died at the hospital; her two other young children were sleeping in the room and survived unharmed. Later that day, DeKalb County Sheriff's deputies and U.S. Marshals arrested Devin Anthony, 26, at a residence in the 1200 block of Quail Hunt Drive in Riverdale. He was charged with malice murder, feticide, five counts of aggravated assault, first-degree criminal damage, and related weapons counts, and was initially held without bond. He is presumed innocent.", "url": CBS_ATL, "label": "DOCUMENTED"},
        {"text": "Prior Fulton County homicide conviction and probation (court records obtained by WSB-TV Channel 2; AJC; Atlanta Black Star): a Fulton County grand jury indicted Devin Anthony in September 2021 for murder in the shooting death of a man in Atlanta. Under a negotiated plea deal in 2024 under Georgia's First Offender Act, the murder charge was reduced to voluntary manslaughter (with aggravated assault with a deadly weapon), and a judge sentenced him to 20 years with 11 months to serve in custody and the balance of roughly 19 years on probation. WSB-TV reported that authorities revoked Anthony's probation in February 2026 after he failed a drug test; why he was out of custody by June 2026 is not detailed in the public reports cited (UNPROVEN).", "url": WSBTV, "label": "REPORTED"},
        {"text": "Sept. 15 bond and Dec. 2, 2026 release from jail (FOX 5 Atlanta; 11Alive; Atlanta Black Star): on Sept. 15, 2026, Anthony was granted a $100,000 bond in DeKalb County despite the DeKalb County District Attorney's Office opposing bond, according to a DA spokesperson cited by 11Alive and Atlanta Black Star. He posted 10% ($10,000), was transferred to Fulton County Jail on a probation warrant tied to the earlier Fulton County homicide case, and was released from Fulton County Jail on Dec. 2, 2026. Relatives told 11Alive a DA spokesperson said Anthony was released because prosecutors did not yet have enough evidence to indict him; the full court docket explaining both counties' release decisions is not published in the articles cited (UNPROVEN).", "url": ABS, "label": "REPORTED"},
        {"text": "Family response: on Dec. 3, 2026, Pridgen's mother, Verdina Scott, stood outside the DeKalb County Courthouse holding the ashes of her daughter and grandson and demanded that Anthony's bond be revoked, asking how a judge granted a $100,000 bond for a double killing while Anthony was already on probation for an earlier fatal shooting (11Alive; Atlanta Black Star). FOX 5 Atlanta aired a fresh report on the family's outrage on Dec. 17, 2026.", "url": FOX5_DEC, "label": "REPORTED"},
        {"text": "Race or ethnicity: the local outlets cited do not explicitly state the race or ethnicity of the victim or the accused, so race is not stated here. Minors: the victim's two surviving children and unborn son are not named. No photos are shown: no family-released or official photo was provided to this site, and no booking photo is used.", "url": WSBTV, "label": "DOCUMENTED"},
        {"text": "Media record: Atlanta local outlets (FOX 5 Atlanta, 11Alive, CBS News Atlanta, The Atlanta Journal-Constitution, WSB-TV Channel 2, Atlanta Black Star) covered the June 16 killing, Anthony's prior homicide plea deal, and his Dec. 2 release through Dec. 17, 2026. Across all 32 tracked national outlets, Google News site: searches from June 16 through Dec. 18, 2026 found zero stories (0 of 32). Why national outlets did not cover the case: UNPROVEN; this records what we found and says nothing about intent.", "url": FOX5_DEC, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2026-06-16", "text": "Early morning: Shakiya Pridgen, 23, nine months pregnant, and her unborn son are fatally shot through her bedroom window on Peppertree Circle in Decatur, GA; her two other young children in the room survive. DeKalb Sheriff's deputies and U.S. Marshals arrest Devin Anthony, 26, in Riverdale on malice murder and feticide charges. FOX 5 Atlanta and 11Alive publish the first local reports. (FOX 5 Atlanta; CBS News Atlanta; 11Alive)", "url": FOX5_JUN},
        {"date": "2026-06-17", "text": "Anthony makes his first court appearance and is held without bond in DeKalb County Jail. The Atlanta Journal-Constitution and CBS News Atlanta report he is a convicted felon from a prior Fulton County voluntary manslaughter case. (CBS News Atlanta; AJC)", "url": CBS_ATL},
        {"date": "2026-06-18", "text": "WSB-TV Channel 2 obtains Fulton County court records showing Anthony was indicted for murder in September 2021, pleaded guilty under Georgia's First Offender Act to voluntary manslaughter (20-year sentence: 11 months in custody, ~19 years probation), and had his probation revoked in February 2026 after a failed drug test. (WSB-TV)", "url": WSBTV},
        {"date": "2026-09-15", "text": "Anthony is granted a $100,000 bond in DeKalb County over the DeKalb County District Attorney's objection; he posts 10% ($10,000) and is transferred to Fulton County Jail on a probation warrant tied to the earlier killing. (FOX 5 Atlanta; Atlanta Black Star; 11Alive)", "url": ABS},
        {"date": "2026-12-02", "text": "Anthony is released from Fulton County Jail. (11Alive; Atlanta Black Star)", "url": ABS},
        {"date": "2026-12-03", "text": "Pridgen's mother, Verdina Scott, and supporters protest outside the DeKalb County Courthouse holding the ashes of her daughter and grandson, demanding Anthony's bond be revoked. 11Alive reports the release. (11Alive; Atlanta Black Star)", "url": ELEVEN_DEC},
        {"date": "2026-12-17", "text": "FOX 5 Atlanta airs a follow-up report (8:10 p.m. EST) on the family's outrage over Anthony's $100,000 bond and release while on probation for a prior Fulton County homicide. Zero of 32 tracked national outlets had covered the case as of Dec. 18. (FOX 5 Atlanta)", "url": FOX5_DEC},
    ],
    "commentary": [
        {"label": "WSB-TV Channel 2 (June 18, 2026): Man accused of killing pregnant mother, unborn child had shot someone before, records show", "url": WSBTV},
        {"label": "CBS News Atlanta (June 17, 2026): Arrest made in Decatur shooting that killed pregnant woman and unborn child", "url": CBS_ATL},
        {"label": "FOX 5 Atlanta (June 16, 2026): Man arrested after pregnant mother, unborn child killed in Decatur", "url": FOX5_JUN},
        {"label": "Atlanta Black Star (Dec. 8, 2026): Georgia Man Accused of Killing Ex-Girlfriend and Unborn Son While on Probation for Another Man's Murder Released on Bond", "url": ABS},
        {"label": "FOX 5 Atlanta (Dec. 17, 2026): Family outraged after murder suspect released on bond", "url": FOX5_DEC},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "dekalb-da", "org": "DeKalb County District Attorney's Office", "emails": [{"value": "dainfo@dekalbcountyga.gov", "role": "general office", "source_url": "https://www.dekalbda.org/court_information/who_do_i_contact/administration.php", "checked": "2026-12-18"}], "phones": [{"value": "404-371-2561", "role": "main office", "source_url": "https://www.dekalbda.org/court_information/who_do_i_contact/administration.php", "checked": "2026-12-18"}], "web": "https://www.dekalbda.org/court_information/who_do_i_contact/administration.php", "form_only": False},
        {"id": "dekalb-pd", "org": "DeKalb County Police Department", "emails": [], "phones": [{"value": "404-294-2911", "role": "non-emergency", "source_url": "https://www.dekalbcountyga.gov/police-services/contact-us", "checked": "2026-12-18"}], "web": "https://www.dekalbcountyga.gov/police-services/contact-us", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your Georgia state legislators if you live in Georgia, and ask how Georgia's First Offender Act, probation revocations, and pretrial bond rules apply when a defendant with a prior homicide conviction is charged with a new murder. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Find your Georgia legislators (legis.ga.gov)", "url": "https://www.legis.ga.gov/find-my-legislator"},
        ],
    },
    "method": 'Local first-found times come from article publish timestamps and Google News RSS site: searches (data/raw/pridgen_gnews.json). National outlets were checked with Google News site: searches ("Shakiya Pridgen" OR "Devin Anthony" Decatur OR "Devin Anthony" DeKalb) for June 16 to Dec. 18, 2026. \'Not found\' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = June 16, 2026, the date of the shooting. The accused is presumed innocent. No photos are used, and no minors are named. No Targets. Just Truth.',
    "related": ["dm-law"],
    "clauses": ["preamble", "am14", "am5-due", "am6"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("shakiya-pridgen ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
