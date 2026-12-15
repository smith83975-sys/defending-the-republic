"""Build the Peter Bennedum (Binghamton, NY) case study and merge it into data/case_studies.json (other cases kept).
Facts come from Binghamton Police / Broome County DA statements as reported by local outlets, each with a URL.
National first-found dates: Google News searches (data/raw/bennedum_gnews.json, data/raw/bennedum_national_check.json,
plus general searches on Dec 15, 2026). The accused are minors (13-15): never named or pictured; ages only.
Race/ethnicity of anyone involved: not reported by police, the DA or the outlets checked; not stated or guessed here.
No victim photo is used (the only photos found are from his Facebook page, not family-released or official): initials shown."""
import json, os
from datetime import datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
outs = json.load(open(os.path.join(ROOT, "data", "media_contacts.json"))); outs = outs["outlets"] if isinstance(outs, dict) else outs
NAME = {o["id"]: o["name"] for o in outs}
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]   # same 32 tracked national outlets
DAY0 = datetime.fromisoformat("2026-04-29T00:00:00-04:00").date()   # first local coverage found (WNBF; WBNG 5:56 p.m. EDT), Wed Apr 29, 2026
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days
LOCAL = [
 ("WBNG 12 News (Binghamton)", "2026-04-29T17:56:00-04:00", "Four teenagers charged with attempted murder after attacking man on the street in downtown Binghamton", "https://www.wbng.com/2026/04/29/four-teenagers-charged-with-attempted-murder-after-attacking-man-street-downtown-binghamton/", "article page (Apr. 29, 5:56 p.m. EDT)"),
 ("WNBF News Radio (Binghamton)", "2026-04-29T00:00:00-04:00", "Five Binghamton Teens Arrested in Vicious Attack on Homeless Man", "https://wnbf.com/binghamton-teens-vicious-attack/", "article page (published Apr. 29; time not shown)"),
 ("Syracuse.com", "2026-04-30T09:38:00-04:00", "4 teens charged with attempted murder after attacking man in Binghamton, police say", "https://www.syracuse.com/state/2026/04/4-teens-charged-with-attempted-murder-after-attacking-man-in-binghamton-police-say.html", "article page (Apr. 30, 9:38 a.m. EDT)"),
 ("CNY Central (WSTM)", "2026-04-30T17:47:00-04:00", "Four teens charged with attempted murder in Binghamton assault tied to social media trend", "https://cnycentral.com/news/local/four-teens-charged-with-attempted-murder-related-to-social-media-trend-crime-assault-homeless-unhoused-tiktok-viral-video-police-crime", "article page (Apr. 30, 5:47 p.m. EDT)"),
 ("Spectrum News (Central NY)", "2026-05-06T19:06:00-04:00", "Homeless man beaten by teens has died, Binghamton police say", "https://spectrumlocalnews.com/nys/central-ny/news/2026/05/06/homeless-man-allegedly-beaten-by-teens-has-died--binghamton-police-say", "article page (May 6, 7:06 p.m. EDT)"),
 ("Binghamton Press & Sun-Bulletin", "2026-12-11T14:46:00-05:00", "Five teens indicted for murder in Binghamton attack police tied to social media trend", "https://www.pressconnects.com/story/news/public-safety/2026/12/11/five-teenagers-indicted-for-second-degree-murder-in-death-of-peter-bennedum/93194100007/", "article page (Dec. 11, 2:46 p.m. ET); its earlier May 6 story appears in Google News"),
]
FOUND = {"nypost": ("2026-05-01T12:09:00-04:00", "Pack of young teens tries to kill homeless man in social media-inspired attack on NY street: cops", "https://nypost.com/2026/05/01/us-news/ny-teens-try-to-kill-homeless-man-in-social-media-inspired-attack-cops/", "article page (May 1, 12:09 p.m. EDT)")}
NOTE = ("Not found in Google News searches of the outlet's site (Bennedum; Binghamton; homeless man, teens, social media trend) for Apr. 26 to Dec. 15, 2026, "
        "or in general Google News searches on the case run Dec. 15, 2026. Search indexes miss articles; this records what we could find and says nothing about why.")
rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    if oid in FOUND:
        t, ti, u, h = FOUND[oid]; rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=t, title=ti, url=u, days_after=days(t), how=h))
    else:
        rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))
case = {
 "id": "peter-bennedum",
 "times": True,
 "share": "Peter Bennedum, 45, an unhoused man, was beaten on a Binghamton, N.Y. sidewalk on Apr. 27, 2026 and died May 5. Police tied the attack to a social media trend of recording attacks on homeless people. Five boys aged 13-15 are indicted for murder. See who covered it:",
 "person": "Peter Bennedum",
 "late_after": 3,
 "score": False,
 "date": "2026-04-27",
 "title": "Filmed for Clicks: Peter Bennedum",
 "hero": "Peter Bennedum, 45, an unhoused man, was punched and kicked on a downtown Binghamton, N.Y. sidewalk on Apr. 27, 2026 and died May 5. Police say the attack was tied to a social media trend of recording attacks on homeless people. Five boys aged 13 to 15 are indicted for second-degree murder.",
 "summary": "Peter J. Bennedum, 45, who had no permanent address, was walking alone on Carroll Street in downtown Binghamton, N.Y. about 9:30 p.m. on Mon., Apr. 27, 2026 when five teenage boys punched and kicked him, police said. He walked a short distance, collapsed, and was found unconscious about 11 p.m.; he died at a local hospital on May 5. Police said the boys did not know him and that the motive was related to a social media trend of recording attacks on unhoused or drug-addicted people for posting online. All five, two 15-year-olds, two 14-year-olds and a 13-year-old, were charged with second-degree murder on May 6. On Dec. 11 the Broome County District Attorney announced that a grand jury had indicted all five for second-degree murder on Sept. 29, and that they will be prosecuted as adults. Local outlets covered the case from Apr. 29; of the 32 tracked national outlets, we found one story (New York Post, May 1).",
 "facts": [
  {"text": "Attack: about 9:30 p.m. Mon., Apr. 27, 2026, Carroll Street, downtown Binghamton. Five youths punched and kicked the man while he walked alone and fled on foot; he walked a short distance and lost consciousness. Police were called about 11 p.m. to an unconscious man at Carroll and Henry streets. Per Binghamton Police Department press release.", "url": "https://www.pressconnects.com/story/news/public-safety/2026/12/11/five-teenagers-indicted-for-second-degree-murder-in-death-of-peter-bennedum/93194100007/", "label": "REPORTED"},
  {"text": "Police said the attack was a targeted act, the victim and the youths did not know each other, and the motive was related to a social media trend of recording attacks on unhoused or drug-addicted people for social media postings. Per Binghamton PD (WNBF; WBNG; Law&Crime). Whether video of this attack was posted online: police have not said publicly; UNPROVEN.", "url": "https://wnbf.com/binghamton-teens-vicious-attack/", "label": "REPORTED"},
  {"text": "Arrests: all five boys were identified through a downtown video canvass and interviews and taken into custody by 5 p.m. on Apr. 28. Two 14-year-olds and two 15-year-olds were first charged with second-degree attempted murder and held at a juvenile detention center in Syracuse; the 13-year-old was released to a guardian and was expected to be charged later. Per Binghamton PD (Press & Sun-Bulletin; WNBF).", "url": "https://wnbf.com/binghamton-teens-vicious-attack/", "label": "REPORTED"},
  {"text": "Bennedum died at a local hospital at 1:21 p.m. on Tue., May 5, 2026; police identified him on May 6. After an autopsy at Wilson Medical Center, all five boys (two 15, two 14, one 13) were charged with second-degree murder. Per Binghamton PD and Broome County DA (WBNG; Press & Sun-Bulletin). Age: police and most outlets report 45; Law&Crime reported 43.", "url": "https://www.wbng.com/2026/05/06/five-teens-charged-with-murder-after-victim-assault-dies-injuries/", "label": "REPORTED"},
  {"text": "Indictment: on Fri., Dec. 11, 2026, Broome County District Attorney F. Paul Battisti announced that a grand jury had returned an indictment on Sept. 29 charging all five with second-degree murder; they will be prosecuted as adults. Law&Crime also reported gang assault counts. Battisti: \"This was a senseless act of violence that took the life of a member of our community. My office is committed to pursuing justice for Mr. Bennedum, his family and the community.\" Per Broome County DA statement (WBNG; Spectrum News).", "url": "https://www.wbng.com/2026/12/11/teenagers-indicted-murder-charges-after-may-death-homeless-man-binghamton/", "label": "REPORTED"},
  {"text": "Record gap: the indictment was returned Sept. 29 and announced Dec. 11, 73 days later. Spectrum News reported the DA's brief statement gave no additional information. The reason for the timing has not been stated publicly; UNPROVEN.", "url": "https://spectrumlocalnews.com/nys/central-ny/news/2026/12/11/grand-jury-indicts-5-teens-in-binghamton-killing-of-homeless-man", "label": "REPORTED"},
  {"text": "The accused are minors and are not named here; their names have not been released. Race or ethnicity of the victim or the accused: not reported by police, the DA or the outlets checked. This site does not state or guess it. No photo of the victim is shown: the only photos found are from his Facebook page, not released by family or officials.", "url": "https://lawandcrime.com/crime/social-media-trend-inspired-5-teens-to-punch-and-kick-stranger-to-death-on-sidewalk-grand-jury-indicts-them-all-on-murder-charges-as-adults-da/", "label": "REPORTED"},
  {"text": "Media record: local outlets (WNBF, WBNG, Syracuse.com, CNY Central, WICZ, Spectrum News, Press & Sun-Bulletin, WIVT) covered the attack from Apr. 29, the death on May 5-7 and the indictment on Dec. 11. Of the 32 tracked national outlets, the New York Post ran a story on May 1, 2026 (day 2); no story from the other 31 turned up in our searches through Dec. 15. Outside the tracked list, People.com ran a story on May 7 and Law&Crime on Dec. 15. Why outlets did or did not cover it: UNPROVEN; this records what we found and says nothing about intent.", "url": "https://nypost.com/2026/05/01/us-news/ny-teens-try-to-kill-homeless-man-in-social-media-inspired-attack-cops/", "label": "REPORTED"},
 ],
 "developments": [
  {"date": "2026-04-27", "text": "About 9:30 p.m.: a 45-year-old man walking alone on Carroll Street is punched and kicked by five youths; about 11 p.m. police find him unconscious at Carroll and Henry streets; he is hospitalized in critical condition. (Binghamton PD)", "url": "https://www.pressconnects.com/story/news/public-safety/2026/12/11/five-teenagers-indicted-for-second-degree-murder-in-death-of-peter-bennedum/93194100007/"},
  {"date": "2026-04-28", "text": "By 5 p.m., all five boys are identified and in custody after a video canvass; four (ages 14 and 15) are charged with second-degree attempted murder. (Binghamton PD via WNBF)", "url": "https://wnbf.com/binghamton-teens-vicious-attack/"},
  {"date": "2026-04-29", "text": "First public coverage we found: WNBF and WBNG (5:56 p.m. EDT) report the arrests and the social-media-trend motive police described.", "url": "https://www.wbng.com/2026/04/29/four-teenagers-charged-with-attempted-murder-after-attacking-man-street-downtown-binghamton/"},
  {"date": "2026-05-01", "text": "New York Post runs the only tracked national story we found (12:09 p.m. EDT). Local station WICZ reports the community rallying around the victim's family.", "url": "https://nypost.com/2026/05/01/us-news/ny-teens-try-to-kill-homeless-man-in-social-media-inspired-attack-cops/"},
  {"date": "2026-05-05", "text": "Bennedum dies at a local hospital at 1:21 p.m.; a vigil is held that afternoon. (Binghamton PD; WBNG)", "url": "https://www.wbng.com/2026/05/06/five-teens-charged-with-murder-after-victim-assault-dies-injuries/"},
  {"date": "2026-05-06", "text": "Police identify him as Peter J. Bennedum, 45; after an autopsy, all five boys are charged with second-degree murder and held at a juvenile facility in Syracuse. (Binghamton PD via WBNG)", "url": "https://www.wbng.com/2026/05/06/five-teens-charged-with-murder-after-victim-assault-dies-injuries/"},
  {"date": "2026-05-21", "text": "About 20 people gather for a memorial service; those who knew him described a gentle, cheerful person. (Press & Sun-Bulletin)", "url": "https://www.pressconnects.com/story/news/public-safety/2026/05/21/binghamton-assault-victim-peter-bennedum-remembered-at-service/90196970007/"},
  {"date": "2026-09-29", "text": "A Broome County grand jury indicts all five for second-degree murder (not announced until Dec. 11). (Broome County DA via Spectrum News)", "url": "https://spectrumlocalnews.com/nys/central-ny/news/2026/12/11/grand-jury-indicts-5-teens-in-binghamton-killing-of-homeless-man"},
  {"date": "2026-12-11", "text": "DA F. Paul Battisti announces the Sept. 29 indictment; all five will be prosecuted as adults. (WBNG; Press & Sun-Bulletin; Spectrum News)", "url": "https://www.wbng.com/2026/12/11/teenagers-indicted-murder-charges-after-may-death-homeless-man-binghamton/"},
  {"date": "2026-12-15", "text": "Law&Crime publishes a national write-up of the indictment, quoting the police press release. No court dates have been published.", "url": "https://lawandcrime.com/crime/social-media-trend-inspired-5-teens-to-punch-and-kick-stranger-to-death-on-sidewalk-grand-jury-indicts-them-all-on-murder-charges-as-adults-da/"},
 ],
 "commentary": [
  {"label": "WBNG (Dec. 11, 2026): Teenagers indicted on murder charges after May death of homeless man in Binghamton", "url": "https://www.wbng.com/2026/12/11/teenagers-indicted-murder-charges-after-may-death-homeless-man-binghamton/"},
  {"label": "Spectrum News (Dec. 11, 2026): Grand jury indicts 5 teens in death of homeless man in Binghamton", "url": "https://spectrumlocalnews.com/nys/central-ny/news/2026/12/11/grand-jury-indicts-5-teens-in-binghamton-killing-of-homeless-man", "note": "Reports the indictment was returned Sept. 29 and the DA's statement gave no additional information."},
  {"label": "Press & Sun-Bulletin (May 21, 2026): Binghamton remembers Peter Bennedum at heartfelt service", "url": "https://www.pressconnects.com/story/news/public-safety/2026/05/21/binghamton-assault-victim-peter-bennedum-remembered-at-service/90196970007/"},
  {"label": "Law&Crime (Dec. 15, 2026): Teenagers hunted down stranger walking on sidewalk, beat him to death and recorded it as part of 'social media trend': Indictment", "url": "https://lawandcrime.com/crime/social-media-trend-inspired-5-teens-to-punch-and-kick-stranger-to-death-on-sidewalk-grand-jury-indicts-them-all-on-murder-charges-as-adults-da/"},
 ],
 "timeline": rows,
 "contacts": [
  {"id": "binghamton-pd", "org": "Binghamton Police Department", "emails": [], "phones": [{"value": "607-723-5321", "role": "general information", "source_url": "https://www.binghamton-ny.gov/government/departments/police-department", "checked": "2026-12-15"}], "web": "https://www.binghamton-ny.gov/government/departments/police-department", "form_only": False},
  {"id": "broome-da", "org": "Broome County District Attorney's Office", "emails": [], "phones": [{"value": "607-778-2423", "role": "main office", "source_url": "https://broomecountyny.gov/da/contact_us", "checked": "2026-12-15"}], "web": "https://broomecountyny.gov/da/contact_us", "form_only": False},
 ],
 "action": {"text": "Lawful civil action: write your U.S. Representative and Senators, and your New York State Senator and Assembly member if you live in New York, and ask what is being done about violence against homeless people and attacks recorded for social media. Be polite and factual.",
            "links": [{"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
                      {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
                      {"label": "Find your NY State Senator (nysenate.gov)", "url": "https://www.nysenate.gov/find-my-senator"}]},
 "method": "Local first-found times come from the article pages. National outlets were checked with Google News site: searches (Bennedum; Binghamton; homeless man, teens, social media trend) for Apr. 26 to Dec. 15, 2026, and with general Google News searches on the case on Dec. 15, 2026. 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Apr. 29, 2026, the first public coverage we found. The accused are minors and are never named or pictured; no victim photo is used.",
 "related": ["dm-law", "dm-social"],
 "clauses": ["preamble", "am14", "am5-due", "am6"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ok", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found")
