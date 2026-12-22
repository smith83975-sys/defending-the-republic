"""Build the Jin Yu (Jin Hua Yu / Jinhua Yu; Chinatown, Manhattan, NY) case study and merge it into data/case_studies.json (other cases kept).
Dec. 22, 2026 morning sweep. Facts come from the Manhattan District Attorney's Office Dec. 9, 2026 press release,
the DHS Nov. 24, 2026 press release, and local/national reporting (FOX 5 NY, Gothamist, NBC New York, CBS New York,
ABC7 New York, PIX11, amNewYork, Our Town Downtown, New York Post, Fox News, Breitbart News, Washington Examiner, The Daily Wire),
each with a URL.
National coverage: web searches across all 32 tracked national outlets checked Dec. 22, 2026 (morning): 5 found
(Fox News Nov. 21, New York Post Nov. 22, Breitbart News Nov. 22, Washington Examiner Nov. 25 op-ed, The Daily Wire Nov. 30).
CBS New York (WCBS), ABC7 New York (WABC) and NBC New York (WNBC) are local stations and listed as local.
Race/ethnicity/nationality: Jin Yu's Chinese heritage/immigrant background and Alexander Florentino's Honduran nationality are stated
only as reported by the cited official/news sources (DHS, Manhattan DA/local reports, Fox News, CBS New York, Our Town Downtown).
No race is stated for either because cited official sources do not state it.
Minors: none named or pictured (the indictment includes one misdemeanor count of Endangering the Welfare of a Child; no minor is identified).
No photos: initials shown."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-11-20T00:00:00-05:00").date()
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

DA_DEC9 = "https://manhattanda.org/d-a-bragg-announces-upgraded-charges-in-chinatown-murder-burglary/"
DHS_NOV24 = "https://www.dhs.gov/news/2026/11/24/sanctuary-calamity-dhs-calls-new-york-sanctuary-politicians-not-release-criminal"
FOX5_NOV21 = "https://www.fox5ny.com/news/62-year-old-woman-found-dead-face-neck-trauma-inside-manhattan-building"
GOTH_NOV21 = "https://gothamist.com/news/nypd-charges-homeless-man-with-murder-after-woman-62-was-killed-at-her-chinatown-home"
FOX_NOV21 = "https://www.foxnews.com/us/nyc-suspect-chinatown-fatal-beating-5-open-cases-mamdani-pushes-plan-close-rikers"
NYP_NOV22 = "https://nypost.com/2026/11/22/us-news/alleged-chinatown-stabber-was-released-day-before-killing-despite-da-asking-for-him-to-be-held-on-bail/"
BB_NOV22 = "https://www.breitbart.com/crime/2026/11/22/34219672homeless-nyc-man-with-38-prior-arrests-released-by-judge-the-day-before-he-alleged-killed-woman-62/"
NBCNY_NOV22 = "https://www.nbcnewyork.com/news/local/chopper-4-video-shows-man-on-chinatown-rooftop-as-police-sought-murder-suspect/6575355/"
CBSNY_NOV23 = "https://www.cbsnews.com/newyork/news/lower-manhattan-murder-jin-yu-alexander-florentino-nypd/"
PIX11_NOV23 = "https://pix11.com/news/local-news/new-details-emerge-about-suspect-in-chinatown-killing/"
NYP_NOV24 = "https://nypost.com/2026/11/24/us-news/lefty-judge-who-freed-illegal-migrant-before-chinatown-slay-made-now-chilling-comment-at-hearing/"
FOX_NOV24 = "https://www.foxnews.com/us/illegal-alien-lengthy-rap-sheet-charged-home-invasion-murder-woman-62-day-after-no-bail-release"
WE_NOV25 = "https://www.washingtonexaminer.com/op-eds/4814352/new-york-bail-law-judicial-immunity/"
NYP_NOV25 = "https://nypost.com/2026/11/25/us-news/nyc-chinatown-murder-suspect-alexander-florentino-maldonado-was-released-by-city-7-times/"
DW_NOV30 = "https://www.dailywire.com/news/illegal-migrant-rages-at-reporters-for-covering-murder-charges-against-him"
AMNY_DEC3 = "https://www.amny.com/new-york/manhattan/nyc-neighborhoods/chinatown/chinatown-more-cops-following-shocking-murder/"
OTD_DEC5 = "https://www.otdowntown.com/news/crime-watch/chinatown-murder-suspect-a-recidivist-illegal-migrant-bragg-feds-EF6421879"
CBSNY_DEC9 = "https://www.cbsnews.com/newyork/news/alexander-florentino-murder-charges-jin-yu-chinatown-nyc/"
NYP_DEC9 = "https://nypost.com/2026/12/09/us-news/chinese-immigrant-killed-by-illegal-migrant-in-nyc-apartment-was-devoted-grandmother/"
OTD_DEC14 = "https://www.otdowntown.com/news/indictment-in-jin-yu-murder-case-victim-gofundme-launched-GE6475239"
NYP_DEC20 = "https://nypost.com/2026/12/20/us-news/son-of-nyc-woman-raped-strangled-by-illegal-immigrant-fights-for-justice/"
ABC7_DEC22 = "https://abc7ny.com/post/chinatown-murder-husband-jin-hua-yu-says-nyc-failed/20185711/"

LOCAL = [
    ("FOX 5 NY", "2026-11-21T07:09:00-05:00", "Homeless man charged with murdering 62-year-old woman in Chinatown: NYPD", FOX5_NOV21, "article publish time (Nov. 21, 7:09 a.m. EST)"),
    ("Gothamist", "2026-11-21T12:00:00-05:00", "NYPD charges homeless man with murder after woman, 62, was killed at Chinatown apartment", GOTH_NOV21, "article publish date (Nov. 21; time not shown)"),
    ("NBC New York", "2026-11-22T12:00:00-05:00", "Chopper 4 video shows man on Chinatown rooftop as police sought murder suspect", NBCNY_NOV22, "article publish date (Nov. 22; updated 10:33 p.m. EST)"),
    ("CBS New York", "2026-11-23T00:18:00-05:00", "Suspect charged in Lower Manhattan killing has been arrested roughly 60 times since 2025, police sources say", CBSNY_NOV23, "article update time (Nov. 23, 12:18 a.m. EST)"),
    ("PIX11", "2026-11-23T19:00:00-05:00", "New details emerge about suspect in Chinatown killing", PIX11_NOV23, "article publish time (Nov. 23, 7:00 p.m. EST)"),
    ("amNewYork", "2026-12-03T12:00:00-05:00", "Chinatown residents demand sweeping investments, more cops following shocking murder", AMNY_DEC3, "article publish date (Dec. 3; time not shown)"),
    ("Our Town Downtown", "2026-12-05T08:49:00-05:00", "Chinatown Murder Suspect a Recidivist, Illegal Migrant: Bragg, Feds", OTD_DEC5, "article publish time (Dec. 5, 8:49 a.m. EST)"),
    ("ABC7 New York", "2026-12-22T01:35:00-05:00", "Husband says he slept in subway after wife's brutal murder in Chinatown apartment", ABC7_DEC22, "article publish time (Dec. 22, 1:35 a.m. EST; earlier Nov. 22 arraignment story not date-checked)"),
]

FOUND = {
    "fox": ("2026-11-21T20:10:00-05:00", "NYC suspect in Chinatown fatal beating had 5 open cases as Mamdani pushes plan to close Rikers", FOX_NOV21, "article publish time (Nov. 21, 8:10 p.m. EST)"),
    "nypost": ("2026-11-22T12:43:00-05:00", "Homeless man accused in Chinatown killing released day before attack — despite DA asking for him to be held on bail", NYP_NOV22, "article publish time (Nov. 22, 12:43 p.m. EST)"),
    "breitbart": ("2026-11-22T12:00:00-05:00", "Homeless NYC Man with 38 Prior Arrests Released by Judge Day Before He Allegedly Killed Woman, 62", BB_NOV22, "article publish date (Nov. 22; time not shown)"),
    "examiner": ("2026-11-25T10:00:00-05:00", "Who answers when the judge gets it wrong? (op-ed)", WE_NOV25, "article publish time (Nov. 25, 10:00 a.m. EST; op-ed)"),
    "dailywire": ("2026-11-30T12:00:00-05:00", "Illegal Migrant Rages At Reporters For Covering Murder Charges Against Him", DW_NOV30, "article publish date (Nov. 30; time not shown)"),
}

NOTE = "Not found in site: web searches for Jin Yu / Jinhua Yu / Jin Hua Yu / Alexander Florentino / Florentino-Maldonado checked Dec. 22, 2026 (morning). Search indexes miss articles; this records what we could find and says nothing about why."

rows = []
for outlet, first, title, url, how in LOCAL:
    rows.append(dict(outlet_id=None, outlet=outlet, scope="local", first=first, title=title, url=url, days_after=days(first), how=how))
for oid, oname in NAT:
    if oid in FOUND:
        first, title, url, how = FOUND[oid]
        rows.append(dict(outlet_id=oid, outlet=oname, scope="national", first=first, title=title, url=url, days_after=days(first), how=how))
    else:
        extra = ""
        if oid == "cbs":
            extra = " (CBS New York / WCBS is a local NYC station and is listed as local.)"
        elif oid == "abc":
            extra = " (ABC7 New York / WABC is a local NYC station and is listed as local.)"
        elif oid == "nbc":
            extra = " (NBC New York / WNBC is a local NYC station and is listed as local.)"
        rows.append(dict(outlet_id=oid, outlet=oname, scope="national", first=None, title="", url="", days_after=None, note=NOTE + extra))

case = {
    "id": "jin-yu",
    "times": True,
    "share": "Jin Yu (Jin Hua Yu), 62, was killed in her Manhattan Chinatown apartment on Nov. 20, 2026, one day after a judge ordered supervised release for the accused over prosecutors' bail request. DHS says NYC released him 7 times in 2026, 5 despite ICE detainers. 5 of 32 tracked national outlets covered it. See the record:",
    "person": "Jin Yu",
    "late_after": 3,
    "score": False,
    "date": "2026-11-20",
    "title": "Released the Day Before: Jin Yu",
    "hero": "On Friday, Nov. 20, 2026, about 2:07 p.m., prosecutors say Alexander Florentino, 25, entered the Catherine Street apartment building of Jin Yu (also identified by family and local outlets as Jin Hua Yu / Jinhua Yu), 62, in Manhattan's Chinatown, killed and sexually abused her, and assaulted her 66-year-old friend. Court records and prosecutors state Florentino had been released without bail under supervision the day before (Nov. 19) on petty larceny and stolen-property charges despite prosecutors seeking $3,000 cash bail or $9,000 bond. DHS says New York released him seven times in 2026, including five times after ICE lodged detainers. Five of 32 tracked national outlets carried a story in our Dec. 22 check.",
    "summary": "62-year-old home health aide killed in her Chinatown apartment one day after a Manhattan judge ordered supervised release without bail over prosecutors' request. Charged with first-degree murder (indicted Dec. 9, 2026); next court date Jan. 13, 2027. Five of 32 tracked national outlets found; zero found at the other 27.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Killing and indictment (Manhattan District Attorney's Office press release, Dec. 9, 2026): on Nov. 20, 2026, at approximately 2:07 p.m., Alexander Florentino, 25, allegedly entered 62-year-old Jin Yu's Catherine Street apartment building in Chinatown, strangled and sexually abused her, and assaulted a 66-year-old friend who confronted him inside the apartment. Ms. Yu was pronounced dead at a hospital; the 66-year-old was later released from the hospital. On Dec. 9, 2026, a New York State Supreme Court indictment upgraded charges to first-degree murder, two counts of second-degree murder, attempted second-degree murder, two counts of first-degree assault, two counts of first-degree burglary, two counts of first-degree burglary as a sexually motivated felony, first- and second-degree strangulation, first-degree sexual abuse, second-degree assault (three counts), attempted second-degree burglary, endangering the welfare of a child (misdemeanor; no minor identified), and second-degree criminal trespass. Florentino is charged, not convicted, and presumed innocent.",
            "url": DA_DEC9,
        },
        {
            "label": "DOCUMENTED",
            "text": "Prior releases and ICE detainers (U.S. Department of Homeland Security press release, Nov. 24, 2026): DHS spells the accused's name Alex Alender Florentino-Maldanado and states he is a Honduran national who illegally entered the U.S. in March 2022, was deported to Mexico, and reentered at an unknown date and location. DHS lists seven 2026 NYPD arrests followed by releases from custody: five with ICE detainers lodged (Jan. 26, March 18, June 10, Sept. 2, and Sept. 28, 2026) and two in November released before ICE could lodge a detainer (Nov. 11 and Nov. 18, 2026). DHS says he is held at Rikers Island with a sixth ICE detainer lodged.",
            "url": DHS_NOV24,
        },
        {
            "label": "REPORTED",
            "text": "Nov. 19 supervised release over bail request (New York Post, Nov. 22 and Nov. 24; Our Town Downtown, Dec. 5): the day before the killing, Manhattan Criminal Court Judge Juliet P. Howard ordered supervised release without bail on petty larceny and stolen-property charges despite prosecutors requesting $3,000 cash bail or $9,000 bond and citing five open criminal cases and prior failures to appear. Transcript excerpts quoted by the Post report Judge Howard said she did not want him 'to fall through the cracks' and conditioned release on attending a Harlem mental-health and substance-abuse facility.",
            "url": NYP_NOV24,
        },
        {
            "label": "REPORTED",
            "text": "Victim and family aftermath (ABC7 New York, Dec. 22; New York Post, Dec. 20; Our Town Downtown, Dec. 14): Yu, a 62-year-old home health aide who immigrated from China in the 1990s and had lived in her Catherine Street apartment for about 25 years, is identified in family and local reports as Jin Hua Yu / Jinhua Yu. Her husband, Tian Cheng Liu, 63, told ABC7 New York he slept in a McDonald's and the subway system after her killing, returned to an apartment still stained with blood, and did not begin receiving victim services until more than three weeks later (per his attorney, Elizabeth Mo). Her son, Zongzheng Liu, 35, traveled from Florida and knelt in the Financial District beginning Dec. 8 holding a flyer reading 'Punish the perpetrator!'",
            "url": ABC7_DEC22,
        },
        {
            "label": "REPORTED",
            "text": "Record discrepancies noted: (1) Arrest totals vary by source: NY Post (Nov. 22 / Dec. 20) reports at least 38 / nearly 40 prior criminal cases; PIX11 (Nov. 23, citing sources) reports more than 50 arrests since 2025; CBS New York (Nov. 23, citing police sources) reports roughly 60 arrests since 2025; DHS (Nov. 24) documents 7 releases in 2026. (2) Spelling differs: Manhattan DA uses 'Alexander Florentino' and 'Jin Yu'; DHS uses 'Alex Alender Florentino-Maldanado'; family and local reports also use 'Jin Hua Yu' / 'Jinhua Yu'. (3) Our Town Downtown (Dec. 5) wrote 'Friday Nov. 19' in its opening paragraphs; Nov. 20, 2026 was Friday (Nov. 19 was Thursday). (4) New York Post (Dec. 9) mislabeled Zongzheng Liu as Yu's 'daughter'; NY Post (Dec. 20), Our Town Downtown (Dec. 14), and the GoFundMe identify him as her son.",
            "url": CBSNY_NOV23,
        },
        {
            "label": "REPORTED",
            "text": "Nationality/heritage: Jin Yu's Chinese immigrant background and Alexander Florentino's Honduran nationality are stated only as reported by the cited official and news sources (DHS, Fox News, CBS New York, ABC7 New York, Our Town Downtown). Race or ethnicity is not stated by the cited official sources, so none is stated here. No minor is named or pictured, and no photos are used.",
            "url": DHS_NOV24,
        },
        {
            "label": "REPORTED",
            "text": "Media record: local NYC outlets (FOX 5 NY, Gothamist, NBC New York, CBS New York, PIX11, amNewYork, Our Town Downtown, ABC7 New York) covered the killing from Nov. 21 onward. Across 32 tracked national outlets checked Dec. 22, 2026 (morning), 5 carried stories: Fox News (Nov. 21, 8:10 p.m. EST), New York Post (Nov. 22, 12:43 p.m. EST), Breitbart News (Nov. 22), Washington Examiner (Nov. 25, op-ed), and The Daily Wire (Nov. 30). Zero stories were found in site: searches of the other 27 tracked national outlets, including AP, Reuters, NYT, WaPo, WSJ, CNN, NPR, PBS, USA Today, Newsweek, and the national desks of ABC News, CBS News, and NBC News. This records what searches returned and says nothing about why.",
            "url": FOX_NOV21,
        },
    ],
    "developments": [
        {
            "date": "2026-11-18",
            "text": "DOCUMENTED: NYPD arrests Alexander Florentino on charges including seventh-degree criminal possession of a controlled substance, petit larceny, and fifth-degree criminal possession of stolen property. (DHS release)",
            "url": DHS_NOV24,
        },
        {
            "date": "2026-11-19",
            "text": "REPORTED: Manhattan Criminal Court Judge Juliet P. Howard orders supervised release without bail on petty larceny and stolen-property charges despite prosecutors requesting $3,000 cash bail or $9,000 bond and citing five open cases. (New York Post; Our Town Downtown)",
            "url": NYP_NOV24,
        },
        {
            "date": "2026-11-20",
            "text": "DOCUMENTED: About 2:07 p.m., prosecutors say Florentino enters Jin Yu's Catherine Street apartment building in Chinatown, kills and sexually abuses Yu, 62, and assaults a 66-year-old friend. (Manhattan DA)",
            "url": DA_DEC9,
        },
        {
            "date": "2026-11-21",
            "text": "DOCUMENTED: NYPD arrests Florentino in the 5th Precinct. FOX 5 NY, Gothamist, and Fox News publish their first stories the same day. (DHS; Fox News; FOX 5 NY)",
            "url": FOX_NOV21,
        },
        {
            "date": "2026-11-22",
            "text": "REPORTED: Florentino is arraigned and ordered held without bail. New York Post and Breitbart News publish their first stories. (New York Post; Breitbart News)",
            "url": NYP_NOV22,
        },
        {
            "date": "2026-11-24",
            "text": "DOCUMENTED: DHS issues a press release documenting seven 2026 NYPD arrests and releases (five after ICE detainers, two before detainers could be lodged) and stating a sixth ICE detainer has been lodged. (DHS)",
            "url": DHS_NOV24,
        },
        {
            "date": "2026-12-03",
            "text": "REPORTED: Chinatown residents and Council Members Christopher Marte and Phil Wong rally calling for more policing and public-safety changes. (amNewYork; Our Town Downtown)",
            "url": AMNY_DEC3,
        },
        {
            "date": "2026-12-09",
            "text": "DOCUMENTED: Manhattan DA Alvin Bragg announces a Supreme Court indictment upgrading charges to first-degree murder, among other counts; Florentino pleads not guilty and remains held without bail. (Manhattan DA; CBS New York)",
            "url": DA_DEC9,
        },
        {
            "date": "2026-12-20",
            "text": "REPORTED: The New York Post reports that Yu's son, Zongzheng Liu, 35, traveled from Florida and knelt in the Financial District beginning Dec. 8 passing out flyers reading 'Punish the perpetrator!' (New York Post)",
            "url": NYP_DEC20,
        },
        {
            "date": "2026-12-22",
            "text": "REPORTED: ABC7 New York airs an exclusive interview with Yu's husband, Tian Cheng Liu, 63, who says he slept in a McDonald's and the subway system after her killing and did not receive victim services for more than three weeks. (ABC7 New York)",
            "url": ABC7_DEC22,
        },
        {
            "date": "2027-01-13",
            "text": "Scheduled: next court date for Alexander Florentino in Manhattan Supreme Court; he remains in custody without bail. (CBS New York)",
            "url": CBSNY_DEC9,
        },
    ],
    "commentary": [
        {"label": "Manhattan District Attorney's Office (Dec. 9, 2026): D.A. Bragg Announces Upgraded Charges In Chinatown Murder-Burglary", "url": DA_DEC9},
        {"label": "U.S. Department of Homeland Security (Nov. 24, 2026): Release on seven 2026 NYPD releases and five prior ICE detainers", "url": DHS_NOV24},
        {"label": "ABC7 New York (Dec. 22, 2026): Husband says he slept in subway after wife's brutal murder in Chinatown apartment", "url": ABC7_DEC22},
        {"label": "New York Post (Dec. 20, 2026): Son of NYC woman killed in Chinatown fights for justice on Wall Street", "url": NYP_DEC20},
        {"label": "New York Post (Nov. 24, 2026): Judge Howard hearing transcript report", "url": NYP_NOV24},
        {"label": "Fox News (Nov. 21, 2026): First national story — 5 open cases", "url": FOX_NOV21},
        {"label": "Washington Examiner (Nov. 25, 2026, op-ed): Who answers when the judge gets it wrong?", "url": WE_NOV25},
        {"label": "Our Town Downtown (Dec. 14, 2026): Indictment in Jin Yu murder case, victim GoFundMe launched", "url": OTD_DEC14},
    ],
    "timeline": rows,
    "contacts": [
        {
            "id": "manhattan-da",
            "org": "Manhattan District Attorney's Office",
            "emails": [],
            "phones": [{"value": "212-335-9000", "role": "main office", "source_url": "https://manhattanda.org/contact-us/", "checked": "2026-12-22"}],
            "web": "https://manhattanda.org/contact-us/",
            "form_only": False,
        },
        {
            "id": "nypd-5pct",
            "org": "NYPD 5th Precinct (Chinatown)",
            "emails": [{"value": "5pctyco@nypd.org", "role": "youth coordination", "source_url": "https://www.nyc.gov/site/nypd/bureaus/patrol/precincts/5th-precinct.page", "checked": "2026-12-22"}],
            "phones": [
                {"value": "212-334-0711", "role": "precinct", "source_url": "https://www.nyc.gov/site/nypd/bureaus/patrol/precincts/5th-precinct.page", "checked": "2026-12-22"},
                {"value": "212-334-0742", "role": "detective squad", "source_url": "https://www.nyc.gov/site/nypd/bureaus/patrol/precincts/5th-precinct.page", "checked": "2026-12-22"},
            ],
            "web": "https://www.nyc.gov/site/nypd/bureaus/patrol/precincts/5th-precinct.page",
            "form_only": False,
        },
        {
            "id": "nycourts-opi",
            "org": "New York State Unified Court System — Office of Public Information",
            "emails": [{"value": "publicinformation@nycourts.gov", "role": "public information", "source_url": "https://www.nycourts.gov/public-information", "checked": "2026-12-22"}],
            "phones": [{"value": "212-428-2500", "role": "public information", "source_url": "https://www.nycourts.gov/public-information", "checked": "2026-12-22"}],
            "web": "https://www.nycourts.gov/public-information",
            "form_only": False,
        },
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your New York State legislators if you live in New York, asking how bail and supervised-release laws weigh repeat pending cases, how ICE detainers are handled, and why victims' families can wait weeks for city victim services. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "New York State Senate (nysenate.gov)", "url": "https://www.nysenate.gov/"},
            {"label": "New York State Assembly (nyassembly.gov)", "url": "https://nyassembly.gov/"},
        ],
    },
    "method": "Local first-found times come from article publish/update timestamps where displayed (otherwise publish date). National outlets were checked on Dec. 22, 2026 (morning) with site: web searches for Jin Yu / Jinhua Yu / Jin Hua Yu / Alexander Florentino / Florentino-Maldonado across all 32 tracked national outlets. 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. WCBS (CBS New York), WABC (ABC7 New York), and WNBC (NBC New York) are local NYC stations and are listed as local. Day 0 = Nov. 20, 2026, the date of the killing. The accused is charged, not convicted, and presumed innocent. Nationality/heritage is stated only as reported by cited sources. No minor is named or pictured, and no photos are used. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("jin-yu ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
