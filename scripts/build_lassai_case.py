"""Build the Chevelle Lassai (Richmond / Fort Bend County, TX) case study and merge it into data/case_studies.json (other cases kept).
Dec. 21, 2026 evening sweep. Facts come from the Fort Bend County Sheriff's Office statements and letter as reported by local outlets
(Houston Chronicle, FOX 26 Houston, ABC13, KPRC 2 Click2Houston, Covering Katy News, Houston Public Media), each with a URL.
National coverage: Google News site: searches of the 32 tracked national outlets ("Chevelle Lassai"; Fort Bend deputy Lassai;
Fort Bend deputy civil standby) plus a general Google News search, run Dec. 21, 2026 (evening): 0 found.
Race/ethnicity: none of the local sources cited state the race or ethnicity of anyone involved, so none is stated here.
Minors: none named or pictured (Lassai's son, who was wounded, was 21).
No photos: initials shown."""
import json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
liang = next(c for c in cs["cases"] if c["id"] == "jacky-liang")
NAT = [(r["outlet_id"], r["outlet"]) for r in liang["timeline"] if r["scope"] == "national"]
DAY0 = datetime.fromisoformat("2026-12-02T00:00:00-05:00").date()
def days(iso): return (datetime.fromisoformat(iso).date() - DAY0).days

CHRON_DEC2 = "https://www.houstonchronicle.com/news/houston-texas/article/fort-bend-swat-shooting-richmond-22560738.php"
FOX26_DEC3 = "https://www.fox26houston.com/news/richmond-texas-shooting-peek-apartment-update"
CK_DEC7 = "https://coveringkaty.com/woman-killed-in-richmond-requested-protection-but-deputy-lef/"
ABC13_DEC8 = "https://abc13.com/post/fort-bend-county-deputy-left-minutes-before-woman-killed-ex-sheriffs-office-confirms/20130085/"
KPRC_DEC8 = "https://www.click2houston.com/news/local/2026/12/08/family-questions-deputys-departure-before-fort-bend-county-murder-suicide-that-killed-woman-injured-son/"
HPM_DEC9 = "https://www.houstonpublicmedia.org/articles/news/crime/2026/12/09/568715/chevelle-lassai-fort-bend-murder-domestic-violence-survivors/"
CHRON_DEC10 = "https://www.houstonchronicle.com/news/houston-texas/crime/article/chevelle-lassai-murder-domestic-violence-fort-bend-22575130.php"
KPRC_911 = "https://www.click2houston.com/news/local/2026/12/19/i-dont-feel-safe-911-call-captures-richmond-womans-plea-before-ex-husband-fatally-shot-her/"
KPRC_JONES = "https://www.click2houston.com/news/local/2026/12/19/texas-rep-jolanda-jones-vows-independent-investigation-into-deputies-response-before-fort-bend-county-murder-suicide/"
CK_DEC21 = "https://coveringkaty.com/news/fort-bend/texas-lawmaker-to-investigate-fort-bend-woman-s-killing-cour/"

LOCAL = [
    ("Houston Chronicle", "2026-12-02T12:45:28-05:00", "1 dead, 2 injured at Richmond SWAT scene with barricaded man, authorities say", CHRON_DEC2, "article publish time (Dec. 2, 12:45 p.m. EST)"),
    ("FOX 26 Houston", "2026-12-03T21:32:05-05:00", "Suspect dies day after killing ex-wife in Richmond", FOX26_DEC3, "article publish time (Dec. 3, 8:32 p.m. CST / 9:32 p.m. EST)"),
    ("Covering Katy News", "2026-12-07T22:14:13-05:00", "Woman killed in Richmond requested protection, but deputy left before shooting; Sheriff Fagan writes letter explaining why", CK_DEC7, "article publish time (Dec. 7, 9:14 p.m. CST / 10:14 p.m. EST)"),
    ("ABC13 (KTRK, Houston)", "2026-12-07T23:30:00-05:00", "Fort Bend County deputy left minutes before woman killed by ex, sheriff's office confirms", ABC13_DEC8, "article publish time (Dec. 7, 11:30 p.m. EST)"),
    ("KPRC 2 Click2Houston", "2026-12-08T18:59:51-05:00", "Family questions deputy's departure before Fort Bend County murder-suicide that killed woman, injured son", KPRC_DEC8, "article publish time (Dec. 8, 6:59 p.m. EST)"),
    ("Houston Public Media", "2026-12-09T18:02:48-05:00", "Fort Bend murder-suicide underscores dangers of domestic violence", HPM_DEC9, "article publish time (Dec. 9, 5:02 p.m. CST / 6:02 p.m. EST)"),
    ("Houston Chronicle", "2026-12-10T19:09:31-05:00", "Concerns raised for domestic violence victims after Richmond woman's murder", CHRON_DEC10, "article publish time (Dec. 10, 7:09 p.m. EST)"),
]
NOTE = ('Not found in Google News site: searches ("Chevelle Lassai"; Fort Bend deputy Lassai; Fort Bend deputy civil standby) '
        'or in a general Google News search for "Chevelle Lassai", checked Dec. 21, 2026 (evening). '
        "Search indexes miss articles; this records what we could find and says nothing about why.")
rows = [dict(outlet_id=None, outlet=n, scope="local", first=t, title=ti, url=u, days_after=days(t), how=h) for n, t, ti, u, h in LOCAL]
for oid, nm in NAT:
    rows.append(dict(outlet_id=oid, outlet=nm, scope="national", first=None, title="", url="", days_after=None, note=NOTE))

case = {
    "id": "chevelle-lassai",
    "times": True,
    "share": "Chevelle Lassai, 59, was fatally shot by her ex-husband in Richmond, Texas, on Dec. 2, 2026, minutes after a Fort Bend County sheriff's deputy left the apartment where she was moving out. She had called 911 and said, \"I don't feel safe.\" 0 of 32 tracked national outlets covered it. See the record:",
    "person": "Chevelle Lassai",
    "late_after": 3,
    "score": False,
    "date": "2026-12-02",
    "title": "'I Don't Feel Safe': Chevelle Lassai",
    "hero": "On the morning of Wednesday, Dec. 2, 2026, Chevelle Lassai, 59, called 911 to ask for police to be with her while she moved her belongings out of an apartment in Richmond, Fort Bend County, Texas, telling the dispatcher, \"I don't feel safe.\" A sheriff's deputy came for a civil standby and left; the sheriff's office says the deputy arrived at 9:04 a.m. and left at 9:19 a.m. At about 9:30 a.m. the sheriff's office received reports of gunshots. Investigators determined her ex-husband, Wendell Johnson, 55, shot and killed her and wounded her 21-year-old son; Johnson died the next day from an apparent self-inflicted gunshot wound.",
    "summary": "Chevelle Lassai, 59, was shot and killed on the morning of Dec. 2, 2026, at the Mio District West Apartments on South Peek Road in Richmond, Texas, while moving out of an apartment. She had called 911 asking for police to accompany her and said, \"I don't feel safe,\" according to a 911 recording obtained by KPRC 2 News. The Fort Bend County Sheriff's Office said a deputy responded for a civil standby; ABC13 reports the sheriff's office said the deputy arrived at 9:04 a.m. and left at 9:19 a.m., and that the first report of the shooting came at 9:30 a.m. Sheriff Eric Fagan wrote that the deputy could stay while Lassai retrieved essential items, advised her to contact a constable's office for extended protection, and that she indicated she had already done so; before leaving, the deputy asked if she would be \"good,\" and she replied, \"Yeah.\" Investigators determined her ex-husband, Wendell Johnson, 55, killed her and wounded her 21-year-old son; Johnson died Dec. 3 from an apparent self-inflicted gunshot wound, so no criminal case will be tried. Lassai had filed for divorce and requested a protective order in December 2024, and a judge granted temporary protection; whether that order was still in effect on Dec. 2 is unclear. On Dec. 18, Texas state Rep. Jolanda Jones, whose law firm represents the family, announced an independent investigation into the deputies' response. Houston-area outlets covered the case from Dec. 2; across all 32 tracked national outlets, Google News searches on Dec. 21, 2026 found zero stories.",
    "facts": [
        {"text": "Killing (Fort Bend County Sheriff's Office, as reported by the Houston Chronicle, FOX 26 Houston, ABC13 and Covering Katy News): on the morning of Wednesday, Dec. 2, 2026, Chevelle Lassai, 59, was shot and killed at the Mio District West Apartments, 7222 S. Peek Road, Richmond, Texas. Investigators determined her ex-husband, Wendell Johnson, 55, shot and killed Lassai and wounded her 21-year-old son, who was treated and released. Johnson barricaded himself inside and was found with an apparent self-inflicted gunshot wound; he died at a hospital on Dec. 3. Because he died, no criminal case will be tried, and he was never convicted.", "url": CK_DEC7, "label": "DOCUMENTED"},
        {"text": "911 call (recording obtained by KPRC 2 News): Lassai told the dispatcher, \"I was calling to see if someone could come to my apartment so I can go there to move my stuff out. I asked the person to leave because it's my apartment, and because I don't feel safe.\" She said she wasn't going until police arrived.", "url": KPRC_911, "label": "REPORTED"},
        {"text": "Deputy's arrival and departure (Fort Bend County Sheriff's Office, as reported by ABC13): a deputy arrived at 9:04 a.m. and left at 9:19 a.m.; at 9:30 a.m. the sheriff's office got its first report of the shooting. Lassai had requested a civil standby and had arranged for a moving company.", "url": ABC13_DEC8, "label": "REPORTED"},
        {"text": "Sheriff's explanation (letter from Sheriff Eric Fagan, as reported by Covering Katy News, Houston Public Media and the Houston Chronicle): under department policy, deputies provide a civil standby for the retrieval of essential belongings; civil standbys are primarily handled by constables' offices. The deputy told Lassai he could not stay for the entire move and advised her to contact a constable's office for extended protection; she indicated she had already done so. Before leaving, the deputy asked if she would be \"good,\" and she replied, \"Yeah.\" The letter does not specify which constable's office she contacted or what response she received.", "url": CK_DEC7, "label": "DOCUMENTED"},
        {"text": "Earlier protective order (court records reviewed by Covering Katy News; application obtained by ABC13): Lassai filed for divorce and requested a protective order on Dec. 12, 2024, and a judge granted temporary protection. In the application she accused Johnson of years of abuse, including strangling her in September 2024, and said he had threatened to kill her. A Dec. 13, 2024 letter from the Fort Bend County District Clerk's Office indicated the Sheriff's Office was being notified of the protective order; four days later the order and paperwork were sent to the Sheriff's Office by email and mail. The divorce was finalized May 13, 2025. Whether the order was entered into law enforcement databases, whether it was still in effect on Dec. 2, and whether the deputy knew of her earlier allegations are unclear.", "url": CK_DEC21, "label": "REPORTED"},
        {"text": "Family and lawmaker response: Lassai's daughter questioned why the deputy left, saying her mother might still be alive if law enforcement had stayed longer (KPRC 2, Dec. 8). On Dec. 18, Texas state Rep. Jolanda Jones, who said her law firm represents the Lassai family, announced an independent investigation into the deputies' response: \"Why did law enforcement leave a woman who had expressly communicated that she did not feel safe\" (KPRC 2; Covering Katy News).", "url": KPRC_JONES, "label": "REPORTED"},
        {"text": "Unanswered questions on the record: published reports do not establish which constable's office Lassai contacted, whether it responded, or what the deputy knew about her history with Johnson. Whether any agency failed to follow its policy is UNPROVEN; this site states only what the sheriff's statements, court records as reported, and the 911 recording show.", "url": CK_DEC21, "label": "UNPROVEN"},
        {"text": "Race or ethnicity: none of the local sources cited state the race or ethnicity of anyone involved, so race is not stated here. No minor is named or pictured (Lassai's son was 21). No photos are shown: initials are used.", "url": ABC13_DEC8, "label": "DOCUMENTED"},
        {"text": "Media record: Houston-area outlets (Houston Chronicle, FOX 26 Houston, Covering Katy News, ABC13, KPRC 2 Click2Houston, KHOU, CW39, Houston Public Media) reported the killing and, from Dec. 7, the sheriff's explanation of why the deputy left. Across all 32 tracked national outlets, Google News site: searches and a general Google News search on Dec. 21, 2026 (evening) found zero stories. Why national outlets did not cover the case: UNPROVEN; this records what we found and says nothing about intent.", "url": CHRON_DEC10, "label": "REPORTED"},
    ],
    "developments": [
        {"date": "2024-12-12", "text": "Lassai files for divorce and requests a protective order; a judge grants temporary protection. In her application she describes abuse including strangulation in September 2024 and threats to kill her. (Court records via Covering Katy News; ABC13)", "url": CK_DEC21},
        {"date": "2025-05-13", "text": "The divorce is finalized. (Court records via Covering Katy News)", "url": CK_DEC21},
        {"date": "2026-12-02", "text": "Lassai calls 911 asking for police to be with her while she moves out, saying \"I don't feel safe.\" A deputy arrives at 9:04 a.m. and leaves at 9:19 a.m.; at about 9:30 a.m. the sheriff's office receives reports of gunshots. Lassai is killed and her 21-year-old son wounded. The Houston Chronicle reports the SWAT scene that day. (ABC13; KPRC 2; Houston Chronicle)", "url": ABC13_DEC8},
        {"date": "2026-12-03", "text": "Wendell Johnson dies at a hospital from an apparent self-inflicted gunshot wound. (FOX 26 Houston; Covering Katy News)", "url": FOX26_DEC3},
        {"date": "2026-12-07", "text": "Sheriff Eric Fagan releases a letter explaining that the deputy was conducting a civil standby limited to essential belongings and advised Lassai to contact a constable's office for extended protection. Covering Katy News reports the letter. (Covering Katy News)", "url": CK_DEC7},
        {"date": "2026-12-08", "text": "Lassai's family questions the deputy's departure; ABC13 reports the sheriff's office confirmed the deputy left minutes before the shooting and gives the 9:04, 9:19 and 9:30 a.m. times. (KPRC 2; ABC13)", "url": KPRC_DEC8},
        {"date": "2026-12-18", "text": "KPRC 2 News publishes the 911 recording in which Lassai says \"I don't feel safe.\" Texas state Rep. Jolanda Jones, whose law firm represents the family, announces an independent investigation into the deputies' response. (KPRC 2 Click2Houston)", "url": KPRC_JONES},
        {"date": "2026-12-21", "text": "Covering Katy News reports court records showing the Sheriff's Office was sent paperwork on the 2024 protective order, and notes it remains unclear whether the order was entered into law enforcement databases or still in effect. Zero of 32 tracked national outlets had covered the case as of Dec. 21 (evening). (Covering Katy News)", "url": CK_DEC21},
    ],
    "commentary": [
        {"label": "Covering Katy News (Dec. 21, 2026): Texas lawmaker seeks answers after Fort Bend woman killed despite plea for Sheriff's protection", "url": CK_DEC21},
        {"label": "KPRC 2 Click2Houston (Dec. 18, 2026): Texas Rep. Jolanda Jones vows independent investigation into deputies' response", "url": KPRC_JONES},
        {"label": "KPRC 2 Click2Houston (Dec. 18, 2026): Richmond woman asked 911 for help before ex-husband killed her", "url": KPRC_911},
        {"label": "Houston Chronicle (Dec. 10, 2026): Concerns raised for domestic violence victims after Richmond woman's murder", "url": CHRON_DEC10},
        {"label": "Houston Public Media (Dec. 9, 2026): Fort Bend murder-suicide underscores dangers of domestic violence", "url": HPM_DEC9},
        {"label": "ABC13 (Dec. 7, 2026): Fort Bend County deputy left minutes before woman killed by ex, sheriff's office confirms", "url": ABC13_DEC8},
        {"label": "Covering Katy News (Dec. 7, 2026): Woman killed in Richmond requested protection, but deputy left before shooting", "url": CK_DEC7},
    ],
    "timeline": rows,
    "contacts": [
        {"id": "fort-bend-so", "org": "Fort Bend County Sheriff's Office", "emails": [{"value": "FBCSOPIO@fortbendcountytx.gov", "role": "public information", "source_url": "https://www.fortbendcountytx.gov/government/departments/sheriff-s-office", "checked": "2026-12-21"}], "phones": [{"value": "281-341-4665", "role": "non-emergency", "source_url": "https://www.fortbendcountytx.gov/government/departments/sheriff-s-office", "checked": "2026-12-21"}], "web": "https://www.fortbendcountytx.gov/government/departments/sheriff-s-office", "form_only": False},
        {"id": "fort-bend-da", "org": "Fort Bend County District Attorney's Office", "emails": [], "phones": [{"value": "281-341-4460", "role": "main office", "source_url": "https://www.fortbendcountytx.gov/government/departments/district-attorney/contact-us", "checked": "2026-12-21"}], "web": "https://www.fortbendcountytx.gov/government/departments/district-attorney/contact-us", "form_only": False},
    ],
    "action": {
        "text": "Lawful civil action: write your U.S. Representative and Senators, and your Texas state legislators if you live in Texas, and ask how Texas law enforcement agencies handle civil standbys when a person says she does not feel safe, and how protective orders are entered into law enforcement databases. Be polite and factual.",
        "links": [
            {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
            {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
            {"label": "Texas Legislature Online (capitol.texas.gov)", "url": "https://capitol.texas.gov/"},
        ],
    },
    "method": "Local first-found times come from article publish timestamps. National outlets were checked on Dec. 21, 2026 (evening) with Google News site: searches (\"Chevelle Lassai\"; Fort Bend deputy Lassai; Fort Bend deputy civil standby) and a general Google News search for \"Chevelle Lassai\". 'Not found' means no story turned up in those searches; indexes miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Dec. 2, 2026, the date of the killing. The man investigators named died the next day and was never charged or convicted. No photos are used, and no minor is named or pictured. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("chevelle-lassai ok:", len(rows), "rows;", sum(1 for r in rows if r["scope"] == "national" and r["first"]), "national found; total cases:", len(cs["cases"]))
