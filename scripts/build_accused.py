#!/usr/bin/env python3
"""Builds data/accused.json: the 'Accused' panel for EVERY case (flagships, Blackout stories, Records cases, daily-sweep cases).
Daily-sweep data format (what a new case needs so it gets this panel AND the one-tap press email automatically):
  EMAIL: mail_line (one short sentence, <=150 chars + "Charges are allegations until proven in court.") and place feed the pre-filled "Coverage vs. the record" email;
  the record bullets come from case facts / story facts, the coverage gaps from timeline / not_found / race_omitted, so new entries need no extra work.
  entries["<key>"] = { kind: "persons" | "none" | "pending" | "agency", note, mail_line, place, persons:[Person], race_omitted:{...}, checked }
  key = "case:<id>" | "blackout:<story id>" | "record:<id>"
  Person = { ref, adult: true|false, name|age|sex|race|nationality|status|agency: Field, charges:[Field], booking_photo: null|{url,by,file,credit_line,alt} }
  Field  = { v, label: "DOCUMENTED"|"REPORTED"|"UNPROVEN", src:[url,...] }   (a missing field renders as 'Not reported')
Rules: minors are never named or pictured; race only when a credible source or official record states it (quote shown); never inferred.
Blackout stories with no manual entry get an automatic one: crime-like -> 'pending' with candidates extracted verbatim from direct article URLs, otherwise 'none'."""
import json, os, re, glob, sys, html, urllib.request, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data")
TODAY = datetime.date.today().isoformat()
def F(v, label, *src): return {"v": v, "label": label, "src": list(src)}
DISC = "Charges are allegations until proven in court."

# ---------- manual, researched entries ----------
Z_AFF = "https://www.courthousenews.com/wp-content/uploads/2025/09/brown-jr-state-charges-affidavit.pdf"
Z_DOJ = "https://www.justice.gov/opa/pr/justice-department-charges-light-rail-attacker-federal-crime"
Z_OBS = "https://www.charlotteobserver.com/latest-news/article317797774.html"
Z_NW = "https://www.newsweek.com/media-race-charlotte-stabbing-iryna-zarutska-decarlos-brown-2126498"
Z_AP = "https://apnews.com/article/charlotte-stabbing-ukrainian-refugee-iryna-zarutska-competency-2cf7df3eac305ea2264766b695e7a55a"
Z_CNN = "https://www.cnn.com/2026/06/09/us/decarlos-brown-jr-charlotte-train-stabbing"
Z_SP = "https://spectrumlocalnews.com/nc/charlotte/news/2026/10/27/alleged-zarutska-killer-incapable-to-proceed-in-trial--state-rules"
Z_CNN2 = "https://www.cnn.com/2025/09/10/us/woman-stabbed-on-train-north-carolina-gop-leaders"
Z_CMPD = "https://www.charlottenc.gov/cmpd/News-Information/Newsroom/Homicide-Investigation-in-the-Central-Division-08.22.25"
Z_DA = "https://www.carolinajournal.com/wp-content/uploads/2026/01/decarlos-59-1-011426.pdf"
Z_USAO = "https://www.justice.gov/usao-wdnc/pr/us-attorneys-office-highlights-federal-prosecutions-during-lapse-appropriations"
Z_APPHOTO = "https://apnews.com/article/north-carolina-stabbing-train-suspect-court-7c81e04d0d250fe0698ddfb4f9fa03c7"
L_DA = "https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/"
L_ABC = "https://abcnews.com/US/chef-assaulted-new-york-city-subway-platform-dies/story?id=138670549"
L_FOX1 = "https://www.foxnews.com/us/michael-ruiz-chef-coma-thanksgiving-eve-attack-young-suspects-12-17-arrested"
L_FOX2 = "https://www.foxnews.com/us/michael-ruiz-brooklyn-prosecutors-seek-adult-charges-teen-thanksgiving-assault-left-chef-coma"
L_NBC = "https://www.nbcnewyork.com/brooklyn/brooklyn-subway-beating-12-year-old-suspect-attempted-murder/6577782/"
L_F5 = "https://www.fox5ny.com/news/12-year-old-faces-attempted-murder-charge-brooklyn-subway-beating-cannot-be-tried-adult"
NR = None  # 'Not reported'

MANUAL = {
 "case:iryna-zarutska": dict(kind="persons", place="Charlotte, N.C.", note=DISC,
   mail_line="Decarlos Dejuan Brown Jr., 36, is charged with first-degree murder (state) and a federal mass-transportation death offense; found not competent for now. Charges are allegations until proven in court.",
   persons=[dict(ref="Defendant", adult=True,
     name=F("Decarlos Dejuan Brown Jr.", "DOCUMENTED", Z_AFF, Z_DOJ),
     age=F("36 (34 at the time of the attack; date of birth on the arrest affidavit: 10/01/1990)", "DOCUMENTED", Z_AFF, Z_OBS),
     sex=F("Male", "DOCUMENTED", Z_AFF),
     race=F("African American (arrest affidavit, race field); a 911 caller described a 'black male'; Newsweek: 'who is Black'", "DOCUMENTED", Z_AFF, Z_NW),
     nationality=NR,
     charges=[F("North Carolina: first-degree murder (Mecklenburg County Superior Court, file 25CR 394562-590)", "DOCUMENTED", Z_CMPD, Z_DA, Z_AFF),
              F("Federal: committing an act of violence causing death on a railroad carrier and mass transportation system, 18 U.S.C. § 1992 (maximum, if convicted, of life in prison or death)", "DOCUMENTED", Z_DOJ, Z_USAO)],
     agency=F("Charlotte-Mecklenburg Police Department (arrest on the platform, Aug. 22, 2025); federal charge filed by the U.S. Attorney's Office, W.D.N.C., with the FBI", "DOCUMENTED", Z_AFF, Z_DOJ),
     status=F("Not convicted. June 9, 2026: a federal judge found him not competent 'at this time' and committed him for up to four months of treatment (AP, CNN). Oct. 27, 2026: the state death-penalty hearing was continued to May 4, 2027; state hospital officials found him incapable to proceed in both cases; he remains in federal custody. Prosecutors have not said whether they will seek the death penalty (Charlotte Observer, Spectrum News).", "DOCUMENTED", Z_AP, Z_CNN, Z_OBS, Z_SP),
     booking_photo=dict(file="img/faces/decarlos-dejuan-brown-jr.jpg", url=Z_APPHOTO, by="Mecklenburg County Sheriff's Office", credit_line="Booking photo: Mecklenburg County Sheriff's Office", alt="Booking photo of Decarlos Dejuan Brown Jr., released by the Mecklenburg County Sheriff's Office", released="2025-09-09"))]),
 "case:jacky-liang": dict(kind="persons", place="Brooklyn, N.Y.", note=DISC,
   mail_line="Three minors (ages 12, 15 and 17) were arrested; the 17-year-old was indicted for second-degree attempted murder. Charges are allegations until proven in court.",
   persons=[
    dict(ref="Accused minor 1 (the 17-year-old)", adult=False, name=None,
      age=F("17", "REPORTED", L_ABC, L_DA), sex=F("Male", "REPORTED", L_ABC), race=NR, nationality=NR,
      charges=[F("Attempted murder and three counts of assault at arrest; Dec. 4, 2026: indicted on second-degree attempted murder; the DA will return to the grand jury for second-degree murder after the medical examiner's report", "DOCUMENTED", L_DA, L_FOX2)],
      agency=F("NYPD (arrest Dec. 1, 2026); Brooklyn DA's Office prosecuting", "DOCUMENTED", L_ABC, L_DA),
      status=F("Indicted Dec. 4; the DA told WABC he intends to try him as an adult. Next court date Dec. 14, 2026, Brooklyn Supreme Court, part YP1.", "DOCUMENTED", L_DA, L_ABC)),
    dict(ref="Accused minor 2 (the 12-year-old, who turned 13 on Dec. 3)", adult=False, name=None,
      age=F("12 at the time of the attack; turned 13 on Dec. 3, 2026", "DOCUMENTED", L_ABC, L_F5), sex=F("Male", "REPORTED", L_ABC), race=NR, nationality=NR,
      charges=[F("Attempted murder and three counts of assault", "REPORTED", L_NBC, L_FOX2)],
      agency=F("NYPD (arrest Nov. 27, 2026)", "REPORTED", L_ABC),
      status=F("Arraigned in Brooklyn Family Court; entered a general denial (the juvenile equivalent of not guilty). Under age 13 at the time, he cannot be tried as an adult, per the family's attorney.", "REPORTED", L_F5)),
    dict(ref="Accused minor 3 (the girl, 15)", adult=False, name=None,
      age=F("15 (she first told police she was 16)", "REPORTED", L_ABC), sex=F("Female", "REPORTED", L_ABC),
      race=F("'a Black female pictured with orange hair' (Fox News, Dec. 1, describing the female police were then seeking; Fox reported on Dec. 2 that she was the third juvenile arrested). The NYPD and the DA have not stated race in the sources we read. Single outlet.", "REPORTED", L_FOX1, L_FOX2),
      nationality=NR,
      charges=[F("Attempted murder, gang assault and assault (Fox News: a 16-year-old girl surrendered Dec. 2); ABC: charged with attempted murder", "REPORTED", L_FOX2, L_ABC)],
      agency=F("NYPD (surrendered at Transit District 34, Coney Island, Dec. 2, 2026)", "REPORTED", L_FOX2),
      status=F("Charged; case status beyond the arrest not reported in the sources we read.", "REPORTED", L_ABC))]),
 "blackout:0e45f62ee9": None, "blackout:50ab571510": None,
 "blackout:652e23c9a1": dict(kind="persons", place="Greenbelt, Md.", note="Convicted by guilty plea; sentenced Dec. 4, 2026.",
   mail_line="John Bolton pleaded guilty in June to one count of illegally retaining national defense information and was sentenced to six months in prison on Dec. 4, 2026.",
   persons=[dict(ref="Defendant (convicted)", adult=True, name=F("John Bolton", "DOCUMENTED", "https://www.axios.com/2026/12/04/john-bolton-sentenced-six-months-classified-information"),
     age=NR, sex=NR, race=NR, nationality=NR,
     charges=[F("Indicted in 2025 on eight counts of transmission and ten counts of retention of national defense information; pleaded guilty in June 2026 to one count of illegally retaining national defense information", "REPORTED", "https://www.axios.com/2026/12/04/john-bolton-sentenced-six-months-classified-information")],
     agency=F("U.S. Department of Justice (prosecution); U.S. District Judge Theodore Chuang", "REPORTED", "https://www.axios.com/2026/12/04/john-bolton-sentenced-six-months-classified-information"),
     status=F("Sentenced Dec. 4, 2026 to six months in prison (Axios, citing AP and CBS News).", "REPORTED", "https://www.axios.com/2026/12/04/john-bolton-sentenced-six-months-classified-information"))]),
 "blackout:48cc7939dd": dict(kind="none", note="This story concerns congressional testimony. No criminal charge against any person is reported in the sources we checked (CNBC, Reuters).", mail_line="No criminal charge against anyone is reported in the sources checked.", persons=[]),
}
HASAN = dict(kind="persons", place="Fort Hood, Texas", note="Convicted at a 2013 court-martial; execution set for Dec. 5, 2026.",
   mail_line="Nidal Hasan, convicted at a 2013 court-martial of the 2009 Fort Hood shooting, has an execution scheduled for Dec. 5, 2026.",
   persons=[dict(ref="Defendant (convicted)", adult=True, name=F("Nidal Malik Hasan", "REPORTED", "https://www.investing.com/news/politics-news/explainerwhat-to-know-about-fort-hood-shooter-nidal-hasans-execution-in-us-5067789"),
     age=F("56", "REPORTED", "https://thehill.com/regulation/court-battles/6260119-supreme-court-firing-squad-execution-foot-hood-shooter-nidal-hasan/"), sex=NR,
     race=NR, nationality=F("Born in the U.S. to Palestinian parents (Reuters)", "REPORTED", "https://www.investing.com/news/politics-news/explainerwhat-to-know-about-fort-hood-shooter-nidal-hasans-execution-in-us-5067789"),
     charges=[F("Tried and convicted at a 2013 military court; killed 13 people and wounded 32 in 2009", "REPORTED", "https://abcnews.com/Politics/appeals-court-clears-nidal-hasan-execution/story?id=138615379")],
     agency=F("U.S. Army (court-martial); Bell County Sheriff's Department photo credited by ABC", "REPORTED", "https://abcnews.com/Politics/appeals-court-clears-nidal-hasan-execution/story?id=138615379"),
     status=F("Sentenced to death in 2013. Dec. 4, 2026: the Supreme Court declined to halt the execution, set by firing squad for Dec. 5 at Fort Hood (ABC News, Reuters).", "REPORTED", "https://abcnews.com/Politics/appeals-court-clears-nidal-hasan-execution/story?id=138615379"))])
MANUAL["blackout:0e45f62ee9"] = HASAN; MANUAL["blackout:50ab571510"] = HASAN

CRIME = re.compile(r"\b(stabb|shot|shoot|gunman|killed|murder|homicide|arrest|charged|assault|attack|indict|convict|sentenc|execut|suspect|police|kidnap|robber|rape|abduct|plead)", re.I)
AGE = re.compile(r"\b(\d{1,2})-year-old\b", re.I)
CHG = re.compile(r"charged with ([^.;]{6,140})", re.I)
RACE = re.compile(r"\b(?:((?i:black|white|hispanic|latino|latina|asian|caucasian))\s+(?:man|male|woman|female|teen|boy|girl|suspect|defendant)|(?:suspect|man|woman|defendant|who)\s+(?:is|was)\s+(Black|Hispanic|Latino|Asian|Caucasian)|(African[- ]American))\b")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36"
def page(u):
    try:
        s = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=20).read().decode("utf8", "ignore")
        s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s); return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
    except Exception: return ""
def sweep(s):
    """Auto entry for a Blackout story without a manual one. Candidates are verbatim extractions; nothing is inferred."""
    text = s["headline"] + " " + s.get("summary", "")
    if not CRIME.search(text): return dict(kind="none", note="No criminal accusation in this story.", mail_line="", persons=[])
    urls = [i["url"] for c in s.get("covered", []) for i in c.get("items", []) if i.get("url") and "news.google" not in i["url"]][:3]
    ages, chg, race = [], [], []
    for u in urls:
        t = page(u)
        for sent in re.split(r"(?<=[.!?])\s+", t):
            if not (30 < len(sent) < 400): continue
            if AGE.search(sent) and re.search(r"suspect|accused|arrest|charged|defendant|gunman", sent, re.I): ages.append((AGE.search(sent).group(1), u))
            m = CHG.search(sent)
            if m: chg.append((m.group(1).strip(), u))
            m = RACE.search(sent)
            if m and re.search(r"suspect|accused|arrest|charged|defendant|gunman|police", sent, re.I) and not re.search(r"victim", sent, re.I): race.append((sent.strip()[:240], u))
    p = dict(ref="Accused (auto-extracted; verify at the linked source)", adult=None, name=None,
             age=F(ages[0][0], "REPORTED", ages[0][1]) if ages else None, sex=None,
             race=None, nationality=None,
             charges=[F(c, "REPORTED", u) for c, u in chg[:2]], agency=None, status=None)
    return dict(kind="pending", note="Accused details for this story have not yet been researched by hand. Fields shown were extracted word for word from the linked articles; any field shown as 'Not reported' (including race) has not been hand-checked yet, and nothing is inferred. A hand-checked entry replaces this one. " + DISC,
                mail_line="Accused details are still being verified; charges, where any, are allegations until proven in court.", persons=[p])

def main():
    old = {}
    try: old = json.load(open(os.path.join(D, "accused.json"))).get("entries", {})
    except Exception: pass
    E = {k: v for k, v in MANUAL.items() if v}
    for f in sorted(glob.glob(os.path.join(D, "blackout", "2026-*.json"))):
        for s in json.load(open(f)).get("stories", []):
            k = "blackout:" + s["id"]
            if k in E: continue
            E[k] = old[k] if k in old and old[k].get("kind") == "none" or (k in old and old[k].get("checked") == TODAY) else sweep(s)
    if "case:jacky-liang" in E: E["blackout:liang-subway-2026-12"] = E["case:jacky-liang"]
    r = json.load(open(os.path.join(D, "records_watch.json")))
    ag = {a["id"]: a for a in json.load(open(os.path.join(D, "agency_contacts.json")))["agencies"]}
    for c in r["cases"]:
        names = c.get("agencies_named") or [ag[a]["name"] for a in c.get("agency_ids", []) if a in ag]
        src = [x["url"] for x in c.get("sources", [])][:3]
        E["record:" + c["id"]] = dict(kind="agency", place=c.get("jurisdiction", ""), note="This is a records-integrity case, not a criminal case. No individual is accused of a crime in these sources. " + ("Individual allegation noted: " + c["allegation"] if c.get("allegation") else ""),
            mail_line="This case concerns how official records recorded race; no criminal charge or accused person is involved.",
            persons=[dict(ref="Agency whose records are at issue: " + "; ".join(names), adult=None, name=F("; ".join(names), "DOCUMENTED", *src),
              age=None, sex=None, race=F("Not applicable: the record in question is the agency's race field. Record said: " + c.get("record_said", ""), "DOCUMENTED", *src), nationality=None,
              charges=[F("None: not a criminal case", "DOCUMENTED", *src)], agency=F("; ".join(names), "DOCUMENTED", *src),
              status=F(c.get("classification", "Not reported"), "DOCUMENTED", *src))])
    for k, v in E.items(): v.setdefault("checked", TODAY)
    # race omission (from scripts/race_check.py)
    try: rc = json.load(open(os.path.join(D, "accused_race_check.json")))
    except Exception: rc = {"cases": {}}
    for k, v in rc["cases"].items():
        if k not in E: continue
        res = v["results"]; by = {}
        for x in res: by.setdefault(x["outlet"], []).append(x)
        official = {"U.S. Department of Justice", "Brooklyn District Attorney"}
        states = [dict(outlet=o, url=x["url"], date=x["date"], quote=x.get("quote", "")) for o, xs in by.items() for x in xs if x["result"] == "states"]
        stated_outlets = {s["outlet"] for s in states}
        omitted = [dict(outlet=o, articles=[dict(url=x["url"], date=x["date"]) for x in xs]) for o, xs in by.items() if o not in official and o not in stated_outlets and all(x["result"] == "omits" for x in xs)]
        unchecked = sorted({o for o, xs in by.items() if o not in stated_outlets and any(x["result"] == "unchecked" for x in xs) and not any(x["result"] == "omits" for x in xs)})
        E[k]["race_omitted"] = dict(stated_by=states, omitted_by=omitted, unchecked=unchecked, official_silent=sorted(o for o in official if o in by and all(x["result"] == "omits" for x in by[o])), checked=v["checked"])
    json.dump(dict(disclaimer=DISC, method="Every field cites its source. Race and ethnicity appear only when a credible source or official record states it. Minors are never named or pictured. 'Race omitted by' lists outlets whose checked articles did not state race that another credible source or an official record did; it makes no claim about why.", entries=E), open(os.path.join(D, "accused.json"), "w"), indent=1, ensure_ascii=False)
    print("accused entries", len(E), {k: sum(1 for v in E.values() if v["kind"] == k) for k in ("persons", "none", "pending", "agency")})
if __name__ == "__main__": main()
