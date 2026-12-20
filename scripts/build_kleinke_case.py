"""Build the Patricia Kleinke (West Portsmouth, Scioto County, OH) case study and merge it into data/case_studies.json (other cases kept).
Facts come from Scioto County Sheriff's Office statements as reported by local outlets (WSAZ, WCHS, WSYX ABC6, NBC4 WCMH-TV, Scioto Valley Guardian, Scioto County Daily News), each with a URL.
National first-found dates: Google News site: searches (data/raw/kleinke_gnews.json, scripts/kleinke_gn_fetch.py) run Dec. 20, 2026.
Race/ethnicity: none of the local sources cited state the race or ethnicity of anyone involved, so race is not stated here.
Minors: none named or pictured (a grandchild is mentioned only in community comments; the couple's son's age is not reported and he is not named).
No photos: no family-released photo was provided to this site; initials shown. The sheriff's booking photo of the deceased suspect is not used."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-12-18T00:00:00-05:00").date()  # Killing (Friday, Dec. 18, 2026, ~8:30 a.m. EST)
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

WSAZ_DEC18 = "https://www.wsaz.com/2026/12/18/woman-dead-homicide/"
WCHS_DEC18 = "https://wchstv.com/news/local/one-dead-in-homicide-in-west-portsmouth-ohio-deputies-say"
WOWK_DEC18 = "https://news.google.com/rss/articles/CBMirAFBVV95cUxPTUxPRFJkR2xRUjhDLVhaM2w5c0xPQnRIdUl1eElJWGFiTmVFc3FzTzNvTmxfM2xDaEl6YkVwVVhxRVIwdFM3Tjl2aElwZ09zX3hjOHpxb0tMcDBaUTVERUNXNXNQT3V3QUtyQ3BQbnVwSjF6UnpNMHJsZkpGaE9LdkpLYkJUNG1oQlViWDRpMzJQNllDeU1SWWl6bmw3WmNOZkpIV0FYU29LRXB20gGyAUFVX3lxTE5Wc05LTjNsdnYtV3Q0bzJwUHkydmQyN0NwVHQ4bXlYSjgtX0ZQcXNuX0ZSQlZWNm5zYjd5aU9yZ09MRFBpTWtBX21lSGd0bFQ4MGp0SmI5VDBGTVFPNXJTZFh1VTdUbTBjbU84aV9JT3NMcndnRHNDSmd5bHJuTFBGTXBEMWx3Vmp4cXBCazVUNmtsYUZjcDFxWjJFcjZLRWxkOEs0VVZ3R2hyZEFPR081REE?oc=5"
SVG_DEC19 = "https://sciotovalleyguardian.com/2026/12/19/west-portsmouth-salon-death-ruled-a-homicide-husband-found-dead-in-apparent-suicide/"
NBC4_DEC19 = "https://www.nbc4i.com/news/local-news/central-ohio-news/sheriff-investigating-south-ohio-homicide-as-murder-suicide/"
SCDN_DEC19 = "https://sciotocountydailynews.com/murdered-salon-owner-warned-deputies-of-husbands-death-threats/"
SCDN_REL = "https://sciotocountydailynews.com/woman-killed-one-week-after-protection-order-suspect-released/"
SCDN_OCT = "https://sciotocountydailynews.com/arson-gunfire-report-ends-with-domestic-violence-arrest/"
WSYX_DEC19 = "https://abc6onyourside.com/news/local/woman-found-dead-at-ohio-salon-estranged-husband-identified-as-alleged-suspect-also-dead-daniel-patricia-kleinke-fire-suicide-simply-the-best-hair-west-portsmouth-sister-called-sheriff-scioto-county-david-thoroughman-gun-electronic-monitor-warrant"

LOCAL = [
    ("WSAZ", "2026-12-18T15:57:00-05:00", "Woman dead in homicide (updated: Victim, suspect identified in deadly shooting)", WSAZ_DEC18, "article publish time (Dec. 18, 3:57 p.m. EST; updated 8:45 p.m.)"),
    ("WOWK 13 News", "2026-12-18T17:18:00-05:00", "Details released on West Portsmouth homicide", WOWK_DEC18, "Google News time (Dec. 18, 5:18 p.m. EST)"),
    ("WCHS", "2026-12-18T22:55:00-05:00", "One dead in homicide in West Portsmouth, Ohio, deputies say", WCHS_DEC18, "Google News time (Dec. 18, 10:55 p.m. EST); page updated Dec. 19, 3:25 p.m."),
    ("Scioto Valley Guardian", "2026-12-19T14:12:00-05:00", "West Portsmouth salon death ruled a homicide; husband found dead in apparent suicide", SVG_DEC19, "Google News time (Dec. 19, 2:12 p.m. EST)"),
    ("Scioto County Daily News", "2026-12-19T14:21:00-05:00", "Murdered Salon Owner Warned Deputies of Husband's Death Threats", SCDN_DEC19, "Google News time (Dec. 19, 2:21 p.m. EST)"),
    ("NBC4 WCMH-TV (Columbus)", "2026-12-19T14:32:00-05:00", "Sheriff investigating south Ohio homicide as murder-suicide", NBC4_DEC19, "article publish time (Dec. 19, 2:32 p.m. EST)"),
    ("WSYX ABC6 (Columbus)", "2026-12-19T15:24:00-05:00", "Woman found dead at Ohio salon, estranged husband identified as alleged suspect also dead", WSYX_DEC19, "article publish time (Dec. 19, 3:24 p.m. EST)"),
]

NAT_FOUND = {}

NOTE = (
    'Not found in Google News site: searches ("Kleinke" OR ("West Portsmouth" salon) OR ("Scioto County" murder-suicide) OR '
    '("Scioto County" salon homicide)) for Dec. 17 to Dec. 20, 2026. '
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
    "id": "patricia-kleinke",
    "times": True,
    "share": "Patricia Kleinke, 48, was killed at a West Portsmouth, Ohio hair salon on Dec. 18, 2026. She had a protection order and had reported threats to shoot her; the estranged husband the sheriff named as the probable suspect was on electronic monitoring and had been released on his own recognizance 7 days earlier. 0 of %d tracked national outlets covered it. See the record:" % len(NAT),
    "person": "Patricia Kleinke",
    "late_after": 3,
    "score": False,
    "date": "2026-12-18",
    "title": "A Protection Order and an Ankle Monitor: Patricia Kleinke",
    "hero": "Patricia Kleinke, 48, of Otway, Ohio, was found dead inside Simply the Best Hair Salon in West Portsmouth on the morning of Dec. 18, 2026. The Scioto County Sheriff's Office says she had a protection order against her estranged husband, Daniel Kleinke, 56, had twice reported that he threatened to shoot her, and that he was wearing a court-ordered ankle monitor. Seven days earlier, Portsmouth Municipal Court had released him on his own recognizance with electronic monitoring after an arrest for violating the protection order. The sheriff identified him as the probable suspect; he was found dead the same day in an apparent suicide.",
    "summary": "At 8:38 a.m. EST on Friday, Dec. 18, 2026, the Scioto County Sheriff's Office received a call from a woman who said she was on the phone with her sister when her sister yelled and the call ended. Deputies found Patricia Kleinke, 48, dead at Simply the Best Hair Salon, 586 State Route 239, West Portsmouth; WSAZ reports investigators said she was shot. Sheriff David Thoroughman said evidence at the scene identified her estranged husband, Daniel Kleinke, 56, as the probable suspect. The Portsmouth Municipal Court Probation Department told investigators his ankle monitor had placed him in front of the salon that morning; the monitor was later found on City View in West Portsmouth. He was found dead in his vehicle at 3537 Mt. Hope Road in Otway from an apparent suicide. Per the sheriff's release: on Oct. 22, 2026, after a house fire and reports of gunfire in Otway, Patricia told deputies he had threatened to shoot her and he was arrested on a domestic violence charge; on Oct. 28 Portsmouth Municipal Court placed him on electronically monitored house arrest; on Oct. 29 a Scioto County Common Pleas Court (Domestic Relations) protection order was issued; on Dec. 7 Patricia reported that he violated the order and had recently threatened to shoot her; he was arrested Dec. 10; and on Dec. 11 Portsmouth Municipal Court released him on electronic monitoring (on his own recognizance, per court records reported by the Scioto County Daily News). Because the suspect is dead, no criminal case will be tried, and he was never convicted of the killing. Seven local and regional outlets covered the case; across all tracked national outlets, Google News site: searches found zero stories.",
    "facts": [
        {"text": "Killing (Scioto County Sheriff David Thoroughman, as reported by WSAZ, WCHS, WSYX, NBC4 WCMH-TV, and the Scioto Valley Guardian): at 8:38 a.m. on Friday, Dec. 18, 2026, the sheriff's office got a call from a woman who said her sister yelled during a phone call and the call ended. Deputies found Patricia Kleinke, 48, of Otway, dead at Simply the Best Hair Salon, 586 State Route 239, West Portsmouth. The death is being investigated as a homicide, with the Ohio Bureau of Criminal Investigation processing the scene. WSAZ reports investigators said she was shot to death.", "url": SVG_DEC19, "label": "DOCUMENTED"},
        {"text": "Probable suspect and his death (sheriff's office, as reported by the Scioto Valley Guardian, WSYX, and WCHS): based on evidence at the scene, investigators identified her estranged husband, Daniel Kleinke, 56, of Otway, as the probable suspect. The Portsmouth Municipal Court Probation Department told investigators his ankle monitor placed him in front of the salon that morning; the monitor was later found on City View in West Portsmouth. After a search with the Ohio State Highway Patrol, Portsmouth Police, and Kentucky State Police, he was found dead in his vehicle at 3537 Mt. Hope Road in Otway in an apparent suicide. He was never charged with or convicted of her killing; that he killed her is the sheriff's finding and is UNPROVEN in court.", "url": SVG_DEC19, "label": "DOCUMENTED"},
        {"text": "Prior warnings and court actions (sheriff's statement quoted by WSAZ; WSYX; WCHS; Scioto County Daily News): on Oct. 22, 2026, deputies responded to a structure fire on Henley Comstock Road in Otway; the couple's son said his parents were divorcing and his father had threatened to burn the house down and had been firing a gun, and Patricia told deputies he had threatened to shoot her. He was arrested on a domestic violence charge involving threats. On Oct. 28, Portsmouth Municipal Court placed him on electronically monitored house arrest; on Oct. 29, the Scioto County Common Pleas Court, Domestic Relations Division, issued a protection order. On Dec. 7, Patricia told detectives he had driven past her and pointed his hand at her as though holding a pistol and had recently threatened to shoot her. A warrant was obtained through the Portsmouth Solicitor's Office; he was arrested Dec. 10. On Dec. 11, Portsmouth Municipal Court released him on electronic monitoring.", "url": WSAZ_DEC18, "label": "DOCUMENTED"},
        {"text": "Release terms (Scioto County Daily News, citing Portsmouth Municipal Court records): the Dec. 11 release was on his own recognizance, meaning no monetary bond. The sheriff's statement quoted by WSAZ says he was ordered to appear Jan. 27, 2027; the Scioto County Daily News reports a pretrial hearing set for Jan. 21, 2027. The two published dates differ; this site has not seen the court docket. The Scioto County Daily News also reports the sheriff's office confirmed he was under State Fire Marshal investigation in connection with an arson case.", "url": SCDN_REL, "label": "REPORTED"},
        {"text": "Unanswered questions on the record: published reports do not say when monitoring staff were alerted that the ankle monitor was removed, or what factors the court weighed on Dec. 11. Whether any agency failed to act is UNPROVEN; this site states only what the sheriff's release and court records show.", "url": SCDN_REL, "label": "UNPROVEN"},
        {"text": "Race or ethnicity: none of the local sources cited state the race or ethnicity of anyone involved, so race is not stated here. No minor is named or pictured. No photos are shown: no family-released photo was provided to this site, and the sheriff's booking photo of the deceased suspect is not used.", "url": WSYX_DEC19, "label": "DOCUMENTED"},
        {"text": "Media record: local and regional outlets (WSAZ, WOWK 13 News, WCHS, Scioto Valley Guardian, Scioto County Daily News, NBC4 WCMH-TV, and WSYX ABC6) reported the killing and the prior protection-order, monitoring, and release record. Across all %d tracked national outlets, Google News site: searches from Dec. 17 through Dec. 20, 2026 found zero stories. Why national outlets did not cover the case: UNPROVEN; this records what we found and says nothing about intent." % len(NAT), "url": SCDN_DEC19, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2026-10-22", "text": "Deputies respond to a structure fire and reports of gunfire on Henley Comstock Road in Otway; Patricia Kleinke tells deputies her estranged husband threatened to shoot her, and he is arrested on a domestic violence charge. (Scioto County Sheriff's Office via WSYX; Scioto County Daily News)", "url": SCDN_OCT},
        {"date": "2026-10-28", "text": "Portsmouth Municipal Court places Daniel Kleinke on electronically monitored house arrest and schedules a hearing for Dec. 10. (Sheriff's statement quoted by WSAZ)", "url": WSAZ_DEC18},
        {"date": "2026-10-29", "text": "The Scioto County Common Pleas Court, Domestic Relations Division, issues a protection order. (Sheriff's statement quoted by WSAZ)", "url": WSAZ_DEC18},
        {"date": "2026-12-07", "text": "At 12:22 p.m., Patricia Kleinke reports to detectives that he violated the protection order by driving past and pointing his hand at her as though holding a pistol, and that he recently threatened to shoot her. (Sheriff's statement quoted by WSAZ)", "url": WSAZ_DEC18},
        {"date": "2026-12-10", "text": "He is arrested on a violation-of-protection-order warrant obtained through the Portsmouth Solicitor's Office (complaint filed Dec. 9, per court records). (WSAZ; Scioto County Daily News)", "url": WSAZ_DEC18},
        {"date": "2026-12-11", "text": "Portsmouth Municipal Court releases him on electronic monitoring; court records show release on his own recognizance. (WSAZ; Scioto County Daily News)", "url": SCDN_REL},
        {"date": "2026-12-18", "text": "About 8:30 a.m., Patricia Kleinke, 48, is killed at Simply the Best Hair Salon in West Portsmouth; the sheriff names her estranged husband as the probable suspect, and he is found dead in his vehicle in Otway in an apparent suicide. WSAZ publishes the first report that afternoon. (WSAZ; Scioto Valley Guardian)", "url": WSAZ_DEC18},
        {"date": "2026-12-19", "text": "The sheriff releases the October-December timeline of threats, the protection order, monitoring, and the Dec. 11 release; NBC4, WSYX, the Scioto Valley Guardian, and the Scioto County Daily News report it. Zero tracked national outlets had covered the case as of Dec. 20. (NBC4 WCMH-TV; WSYX)", "url": NBC4_DEC19},
    ],
    "commentary": [
        {"label": "Scioto County Daily News (Dec. 19, 2026): Murdered Salon Owner Warned Deputies of Husband's Death Threats", "url": SCDN_DEC19},
        {"label": "Scioto County Daily News: Woman Killed One Week After Protection Order Suspect Released", "url": SCDN_REL},
        {"label": "Scioto Valley Guardian (Dec. 19, 2026): West Portsmouth salon death ruled a homicide; husband found dead in apparent suicide", "url": SVG_DEC19},
        {"label": "WSYX ABC6 (Dec. 19, 2026): Woman found dead at Ohio salon, estranged husband identified as alleged suspect also dead", "url": WSYX_DEC19},
        {"label": "NBC4 WCMH-TV (Dec. 19, 2026): Sheriff investigating south Ohio homicide as murder-suicide", "url": NBC4_DEC19},
        {"label": "WSAZ (Dec. 18, 2026): Victim, suspect identified in deadly shooting", "url": WSAZ_DEC18},
        {"label": "WCHS (Dec. 18-19, 2026): One dead in homicide in West Portsmouth, Ohio, deputies say", "url": WCHS_DEC18},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "scioto-so", "org": "Scioto County Sheriff's Office", "emails": [{"value": "scso@sciotocountysheriff.com", "role": "general office", "source_url": "https://www.sciotocountysheriff.org/", "checked": "2026-12-20"}], "phones": [{"value": "740-354-7566", "role": "dispatch", "source_url": "https://www.sciotocountysheriff.org/", "checked": "2026-12-20"}, {"value": "740-355-8245", "role": "support services", "source_url": "https://www.sciotocountysheriff.org/", "checked": "2026-12-20"}], "web": "https://www.sciotocountysheriff.org/", "form_only": False},
        {"id": "portsmouth-oh-solicitor", "org": "City of Portsmouth (Ohio) Solicitor's Office", "emails": [], "phones": [{"value": "740-353-5229", "role": "main office", "source_url": "https://portsmouthohio.org/solicitors-office/", "checked": "2026-12-20"}], "web": "https://portsmouthohio.org/solicitors-office/", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your Ohio state legislators if you live in Ohio, and ask how Ohio courts decide release terms after an arrest for violating a protection order, and how electronic-monitoring alerts (such as a removed ankle monitor) are relayed to police and to the protected person. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Ohio House member directory (ohiohouse.gov)", "url": "https://ohiohouse.gov/members/directory"},
            {"label": "Ohio Senate members (ohiosenate.gov)", "url": "https://ohiosenate.gov/senators"},
        ],
    },
    "method": 'Local first-found times come from article publish timestamps and Google News RSS times (data/raw/kleinke_gnews.json). National outlets were checked with Google News site: searches ("Kleinke" OR ("West Portsmouth" salon) OR ("Scioto County" murder-suicide) OR ("Scioto County" salon homicide)) for Dec. 17 to Dec. 20, 2026. \'Not found\' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 18, 2026, the date of the killing. The named suspect died before any charge and was never convicted. No photos are used, and no minor is named or pictured. No Targets. Just Truth.',
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("patricia-kleinke ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
