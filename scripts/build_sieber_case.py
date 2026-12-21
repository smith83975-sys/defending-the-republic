"""Build the Tyler Sieber (I-285, DeKalb County, GA) case study and merge it into data/case_studies.json (other cases kept).
Dec. 21, 2026 evening sweep. Facts come from DeKalb County police statements and the DeKalb County Sheriff's Office as reported by
local outlets (FOX 5 Atlanta, Atlanta News First, WSB-TV, CBS News Atlanta, On Common Ground News), plus Fox News (Dec. 21, 2026), each with a URL.
National coverage: Google News site: searches of the 32 tracked national outlets ("Tyler Sieber"; "Escobar-Paz") plus general Google News
searches, run Dec. 21, 2026 (evening): Washington Post opinion column (Aug. 24, 2026) and Fox News (video Dec. 20, article Dec. 21, 2026).
Nationality/immigration status: stated only as reported by Fox News, citing ICE; the local reports checked do not state it.
Race/ethnicity: not stated by the sources cited, so not stated here. Minors: none named or pictured. No photos: initials shown."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-07-23T00:00:00-04:00").date()
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

ANF_JUL24 = "https://www.atlantanewsfirst.com/2026/07/24/death-investigation-shuts-down-i-285-dekalb-county/"
FOX5_JUL24 = "https://www.fox5atlanta.com/news/teen-shot-killed-i-285-road-rage-dispute"
CBSATL_JUL24 = "https://www.cbsnews.com/atlanta/news/road-rage-incident-ends-in-deadly-shooting-on-i-285-near-spaghetti-junction-police-say/"
WSB_JUL27 = "https://www.wsbtv.com/news/local/dekalb-county/family-says-man-killed-i-285-was-trying-stop-driver-who-hit-dads-car/F5L5AW4VY5BXBCUQLBFCF2H4AI/"
FOX5_AUG1 = "https://www.fox5atlanta.com/news/family-seeks-justice-26-year-old-killed-i-285-road-rage-shooting"
FOX5_SEP9 = "https://www.fox5atlanta.com/news/man-arrested-i-285-shooting-killed-26-year-old-driver"
ANF_SEP9 = "https://www.atlantanewsfirst.com/2026/09/09/suspect-i-285-road-rage-shooting-death-arrested/"
CBSATL_SEP9 = "https://www.cbsnews.com/atlanta/news/suspect-in-i-285-road-rage-shooting-that-killed-26-year-old-arrested-dekalb-county-police-say/"
OCG_SEP9 = "https://ocgnews.com/dekalb-county-fugitive-45-arrested-in-i-285-road-rage-murder-of-26-year-old-driver/"
WSB_SEP10 = "https://www.wsbtv.com/news/local/driver-arrested-accused-killing-man-after-crashing-into-dads-car/33QXKK5MEVGQZOSJ7EM7M2RAZY/"
WAPO_AUG24 = "https://www.washingtonpost.com/opinions/2026/08/24/murders-have-plummeted-us-road-rage-remains-threat/"
FOX_VIDEO = "https://www.foxnews.com/video/6409975186112"
FOX_DEC21 = "https://www.foxnews.com/us/georgia-father-fumes-illegal-immigrant-criminal-record-charged-sons-road-rage-murder"

LOCAL = [
    ("Atlanta News First", "2026-07-24T06:03:04-04:00", "Man shot, killed during road rage incident on I-285 in DeKalb County", ANF_JUL24, "article publish time (July 24, 6:03 a.m. EDT)"),
    ("FOX 5 Atlanta", "2026-07-24T06:46:55-04:00", "Man, 26, shot and killed on I-285 in road rage dispute", FOX5_JUL24, "article publish time (July 24, 6:46 a.m. EDT)"),
    ("CBS News Atlanta (CBS affiliate)", "2026-07-24T10:27:41-04:00", "Road rage incident ends in deadly shooting on I-285 near Spaghetti Junction, police say", CBSATL_JUL24, "article publish time (July 24, 10:27 a.m. EDT)"),
    ("WSB-TV (Atlanta)", "2026-07-27T00:04:58-04:00", "Family says man killed on I-285 was trying to stop driver who hit dad's car", WSB_JUL27, "article publish time (July 27, 12:04 a.m. EDT)"),
    ("FOX 5 Atlanta", "2026-08-01T22:56:13-04:00", "Family seeks justice for 26-year-old killed in I-285 road rage shooting", FOX5_AUG1, "article publish time (Aug. 1, 10:56 p.m. EDT)"),
    ("CBS News Atlanta (CBS affiliate)", "2026-09-09T11:51:30-04:00", "Suspect in I-285 road rage shooting that killed 26-year-old arrested, DeKalb County police say", CBSATL_SEP9, "article publish time (Sept. 9, 11:51 a.m. EDT)"),
    ("FOX 5 Atlanta", "2026-09-09T12:33:38-04:00", "Man arrested in I-285 shooting that killed 26-year-old driver", FOX5_SEP9, "article publish time (Sept. 9, 12:33 p.m. EDT)"),
    ("Atlanta News First", "2026-09-09T11:53:52-04:00", "Suspect in I-285 road rage shooting death arrested, victim's parents react", ANF_SEP9, "article publish time (Sept. 9, 11:53 a.m. EDT)"),
    ("On Common Ground News", "2026-09-09T23:29:54-04:00", "DeKalb County: Fugitive, 45, arrested in I-285 road rage murder of 26-year-old driver", OCG_SEP9, "article publish time (Sept. 9, 11:29 p.m. EDT)"),
    ("WSB-TV (Atlanta)", "2026-09-10T00:02:52-04:00", "Driver arrested, accused of killing man after crashing into dad's car", WSB_SEP10, "article publish time (Sept. 10, 12:02 a.m. EDT)"),
]
NAT_FOUND = {
    "wapo": ("2026-08-24T14:55:00-04:00", "Opinion | Murders have plummeted in the U.S. Road rage remains a threat. (column headline: How road rage turns traffic into tragedy in seconds)", WAPO_AUG24, "opinion column, syndicated copy timestamp (Aug. 24, 2:55 p.m. EDT); Google News search for \"Tyler Sieber\" site:washingtonpost.com. The column names Sieber in its opening paragraph."),
    "fox": ("2026-12-20T22:32:04-05:00", "Tyler Sieber's father seeks justice after deadly I-285 road rage murder (video); followed by: Georgia father fumes as illegal immigrant with criminal record is charged in son's road rage murder (Dec. 21, 7:00 a.m. EST)", FOX_DEC21, "Fox News video publish time (Dec. 20, 10:32 p.m. EST); article published Dec. 21, 7:00 a.m. EST; Google News site: search"),
}
NOTE = ('Not found in Google News site: searches ("Tyler Sieber"; "Escobar-Paz") or in general Google News searches for "Tyler Sieber", '
        "checked Dec. 21, 2026 (evening). Search indexes miss articles; this records what we could find and says nothing about why.")
rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in NAT_FOUND:
        t, ti, u, h = NAT_FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))

case = {
    "id": "tyler-sieber",
    "times": True,
    "share": "Tyler Sieber, 26, was shot and killed on I-285 in DeKalb County, Georgia, on July 23, 2026, after following the driver who had crashed into his father's truck. Atlanta outlets covered it from July 24; of 32 tracked national outlets, we found a Washington Post opinion column (Aug. 24) and Fox News (Dec. 20-21). See the record:",
    "person": "Tyler Sieber",
    "late_after": 3,
    "score": False,
    "date": "2026-07-23",
    "title": "Followed the Driver Who Hit His Dad: Tyler Sieber",
    "hero": "Late on Thursday, July 23, 2026, Tyler Sieber, 26, was driving behind his father, Anton Sieber, on I-285 westbound in DeKalb County, Georgia, when another vehicle clipped his father's truck and sent it spinning in traffic. Tyler followed the other vehicle; police said he rear-ended it near the Buford Highway exit. Both drivers got out, and the other driver shot Tyler, who died. His father said the shooter took Tyler's cellphone and broke it. On Sept. 9, the DeKalb County Sheriff's Office and U.S. Marshals arrested Raul Antonio Escobar-Paz, 45, who was charged with malice murder and other offenses and held without bond.",
    "summary": "Around 10:28 p.m. on July 23, 2026, DeKalb County police responded to a reported shooting on I-285 West at Buford Highway and found Tyler Sieber, 26, with a gunshot wound; he died. A preliminary investigation found that a vehicle clipped a truck driven by Tyler's father, Anton Sieber, sending it into a spin. Police said Tyler followed the suspect's vehicle and rear-ended it, and that both drivers got out and were yelling when the driver shot him and drove away (DeKalb County police, as reported by CBS News Atlanta, FOX 5 Atlanta and On Common Ground News). Tyler's father said his son got out and took photos of the driver and his car before he was shot, and that the shooter took Tyler's phone and broke it (Atlanta News First; WSB-TV; FOX 5 Atlanta). On Sept. 9, Raul Antonio Escobar-Paz, 45, was arrested at a Gwinnett County home by the DeKalb County Sheriff's Office and U.S. Marshals and charged with malice murder, aggravated assault, armed robbery, hit and run, tampering with evidence, and firearm counts; he is held without bond and is presumed innocent. On Dec. 20-21, Fox News reported, citing ICE, that Escobar-Paz is a Honduran citizen in the U.S. illegally, that he had been arrested June 19, 2026 on multiple DUI counts and released on a cash bond days later, and that he is scheduled for arraignment Jan. 6, 2027; the local reports checked do not state his nationality, immigration status, or the June arrest. Atlanta outlets covered the case from July 24. Of the 32 tracked national outlets, we found a Washington Post opinion column on Aug. 24 that names Sieber, and Fox News coverage on Dec. 20-21; no story was found from the other 30.",
    "facts": [
        {"text": "Shooting (DeKalb County police, as reported by CBS News Atlanta, FOX 5 Atlanta and Atlanta News First): around 10:28 p.m. on Thursday, July 23, 2026, police responded to a reported shooting on I-285 West at Buford Highway in DeKalb County and found Tyler Sieber, 26, suffering from a gunshot wound; he died. Fox News, citing the incident report, reports he was shot in the head and died at the scene.", "url": CBSATL_JUL24, "label": "REPORTED"},
        {"text": "What police said happened (DeKalb County police statement quoted by CBS News Atlanta; FOX 5 Atlanta; On Common Ground News): a vehicle abruptly clipped a truck driven by the victim's father, Anton Sieber, sending it into a full spin. Police said Tyler, driving behind his father, followed the suspect's vehicle and rear-ended it; both drivers got out and were yelling when the driver shot Tyler multiple times and drove away.", "url": CBSATL_SEP9, "label": "REPORTED"},
        {"text": "What the family said (Anton Sieber, as reported by Atlanta News First, WSB-TV and FOX 5 Atlanta): Tyler followed the driver to get the vehicle description and license plate, got out and took photos of the driver and his car, and was shot; the shooter took Tyler's cellphone, broke it and scattered the pieces. Fox News reports a witness told police he saw the two arguing and watched Tyler photograph the man and his car.", "url": ANF_SEP9, "label": "REPORTED"},
        {"text": "Arrest and charges (DeKalb County Sheriff's Office and DeKalb County police, as reported by FOX 5 Atlanta, Atlanta News First, WSB-TV and On Common Ground News): on Sept. 9, 2026, Raul Antonio Escobar-Paz, 45, was arrested at a Gwinnett County home by the DeKalb County Sheriff's Office fugitive unit with the police gang unit and the U.S. Marshals Service. He was charged with malice murder, aggravated assault, armed robbery, hit and run, tampering with evidence, possession of a firearm by a convicted felon, and possession of a firearm during the commission of a felony, and is held at the DeKalb County Jail without bond. He is charged, not convicted, and presumed innocent.", "url": FOX5_SEP9, "label": "DOCUMENTED"},
        {"text": "Prior record, immigration status and court date (Fox News, Dec. 21, 2026, citing ICE and court records): Fox News reports ICE confirmed Escobar-Paz lawfully entered the U.S. in 1998 and was ordered removed in May 2016, and that an immigration judge canceled the order; that he was arrested June 19, 2026 in Atlanta on multiple DUI counts and released on a cash bond a few days later; and that ICE has lodged a detainer. Fox News reports he is scheduled for arraignment Jan. 6, 2027, in DeKalb Superior Court. The Atlanta local reports checked (FOX 5 Atlanta, Atlanta News First, WSB-TV, CBS News Atlanta, On Common Ground News) do not state his nationality, immigration status, or the June arrest, so those points rest on Fox News and ICE.", "url": FOX_DEC21, "label": "REPORTED"},
        {"text": "Nationality: stated here only as Fox News reported it, citing ICE (Honduran citizen). Race or ethnicity: not stated by the sources cited, so not stated here. No minor is named or pictured. No photos are shown: initials are used.", "url": FOX_DEC21, "label": "REPORTED"},
        {"text": "Media record: Atlanta outlets (Atlanta News First, FOX 5 Atlanta, CBS News Atlanta, WSB-TV, On Common Ground News, 11Alive) covered the killing from July 24 and the arrest on Sept. 9-10. Of the 32 tracked national outlets, Google News searches on Dec. 21, 2026 (evening) found a Washington Post opinion column published Aug. 24, 2026 (32 days after the killing) that names Sieber, and Fox News coverage (a video posted Dec. 20, 10:32 p.m. EST, and an article Dec. 21, 7:00 a.m. EST, 150-151 days after the killing); no story was found from the other 30. The Washington Post column's opening says, \"Police say a vehicle struck a car driven by 26-year-old Tyler Sieber, who then followed the other driver toward an exit.\" Local reports quoting police and the family say the vehicle struck the truck driven by Tyler's father, Anton Sieber, and that Tyler was driving behind him. Why outlets did or did not cover the case: UNPROVEN; this records what we found and says nothing about intent.", "url": WAPO_AUG24, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2026-06-19", "text": "REPORTED: Fox News reports Escobar-Paz was arrested in Atlanta on multiple DUI counts and released on a cash bond a few days later. (Fox News, Dec. 21, 2026)", "url": FOX_DEC21},
        {"date": "2026-07-23", "text": "Around 10:28 p.m., Tyler Sieber, 26, is shot on I-285 West at Buford Highway after following the driver who had clipped his father's truck; he dies. (DeKalb County police via CBS News Atlanta; Atlanta News First)", "url": ANF_JUL24},
        {"date": "2026-07-24", "text": "Atlanta News First, FOX 5 Atlanta and CBS News Atlanta report the fatal shooting. (Atlanta News First; FOX 5 Atlanta; CBS News Atlanta)", "url": FOX5_JUL24},
        {"date": "2026-08-01", "text": "Tyler's parents ask the public for help identifying the gunman. (FOX 5 Atlanta)", "url": FOX5_AUG1},
        {"date": "2026-08-24", "text": "A Washington Post opinion column on road rage names Tyler Sieber in its opening paragraph; it says police said a vehicle struck a car driven by Sieber, while local reports say the vehicle struck his father's truck. It is the earliest tracked national outlet item we found. (The Washington Post)", "url": WAPO_AUG24},
        {"date": "2026-09-09", "text": "Raul Antonio Escobar-Paz, 45, is arrested in Gwinnett County and charged with malice murder and other offenses; he is held without bond. (FOX 5 Atlanta; Atlanta News First; DeKalb County Sheriff's Office via On Common Ground News)", "url": ANF_SEP9},
        {"date": "2026-12-20", "text": "Fox News posts a video interview with Tyler's father (10:32 p.m. EST). (Fox News)", "url": FOX_VIDEO},
        {"date": "2026-12-21", "text": "Fox News publishes an article (7:00 a.m. EST) on the father's questions about the accused's record and immigration status, citing ICE, and reports an arraignment set for Jan. 6, 2027. Of the 32 tracked national outlets, Google News searches that evening found the Washington Post column and the Fox News items, and no story from the other 30. (Fox News)", "url": FOX_DEC21},
        {"date": "2027-01-06", "text": "Scheduled: arraignment of Escobar-Paz in DeKalb Superior Court, 9:30 a.m. (Fox News)", "url": FOX_DEC21},
    ],
    "commentary": [
        {"label": "Fox News (Dec. 21, 2026): Georgia father fumes as illegal immigrant with criminal record is charged in son's road rage murder", "url": FOX_DEC21},
        {"label": "The Washington Post (opinion, Aug. 24, 2026): Murders have plummeted in the U.S. Road rage remains a threat.", "url": WAPO_AUG24},
        {"label": "FOX 5 Atlanta (Sept. 9, 2026): Man arrested in I-285 shooting that killed 26-year-old driver", "url": FOX5_SEP9},
        {"label": "Atlanta News First (Sept. 9, 2026): Suspect in I-285 road rage shooting death arrested, victim's parents react", "url": ANF_SEP9},
        {"label": "WSB-TV (Sept. 10, 2026): Driver arrested, accused of killing man after crashing into dad's car", "url": WSB_SEP10},
        {"label": "On Common Ground News (Sept. 9, 2026): DeKalb County: Fugitive, 45, arrested in I-285 road rage murder of 26-year-old driver", "url": OCG_SEP9},
        {"label": "FOX 5 Atlanta (Aug. 1, 2026): Family seeks justice for 26-year-old killed in I-285 road rage shooting", "url": FOX5_AUG1},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "dekalb-pd", "org": "DeKalb County Police Department (Georgia)", "emails": [], "phones": [{"value": "770-724-7850", "role": "Homicide/Assaults", "source_url": "https://www.dekalbcountyga.gov/police-services/contact-us", "checked": "2026-12-21"}, {"value": "404-294-2911", "role": "non-emergency", "source_url": "https://www.dekalbcountyga.gov/police-services/contact-us", "checked": "2026-12-21"}], "web": "https://www.dekalbcountyga.gov/police-services/contact-us", "form_only": False},
        {"id": "dekalb-da", "org": "DeKalb County District Attorney's Office (Georgia)", "emails": [], "phones": [{"value": "404-371-2561", "role": "main office", "source_url": "https://www.dekalbda.org/", "checked": "2026-12-21"}], "web": "https://www.dekalbda.org/", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your Georgia state legislators if you live in Georgia, and ask how courts decide bond for repeat DUI arrests and how local jails handle ICE detainers. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Georgia General Assembly (legis.ga.gov)", "url": "https://www.legis.ga.gov/"},
        ],
    },
    "method": "Local first-found times come from article publish timestamps. National outlets were checked on Dec. 21, 2026 (evening) with Google News site: searches (\"Tyler Sieber\"; \"Escobar-Paz\") and general Google News searches for \"Tyler Sieber\" and \"Escobar-Paz\". 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. CBS News Atlanta is the local CBS affiliate and is listed as local. Day 0 = July 23, 2026, the date of the killing. The accused is charged, not convicted, and presumed innocent. Nationality is stated only as Fox News reported it, citing ICE. No photos are used, and no minor is named or pictured. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("tyler-sieber ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
