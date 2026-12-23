"""Build the Jason M. Webb / Judge Ira L. Gant (Kingston / Plymouth County, MA) case file (idempotent).
Day 0 = 2026-12-15 (sentencing & resentencing hearing where judge admitted illegal suspended sentence and imposed probation with zero jail time).
32 tracked national outlets checked Dec. 23, 2026 via Google News RSS (34 domains, 0 errors) + web search cross-checks."""
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

PLY_DA = "https://plymouthda.com/uncategorized/kingston-man-found-guilty-of-violent-rape/"
PLY_OFF = "https://plymouthda.com/the-office/our-offices/"
KPD_URL = "https://kingstonma.gov/191/Police-Department"
CJC_URL = "https://www.mass.gov/how-to/file-a-complaint-with-the-commission-on-judicial-conduct"
HERALD_OCT27 = "https://www.bostonherald.com/2026/10/27/judge-releases-rape-convict-on-personal-recognizance/"
HERALD_DEC15 = "https://www.arcamax.com/currentnews/newsheadlines/s-4365636?print"
GLOBE_DEC16 = "https://www.bostonglobe.com/2026/12/16/metro/kingston-rape-house-party-probation/"
NBCB_DEC17 = "https://www.nbcboston.com/news/local/da-police-chief-blast-judge-ira-gant-for-sparing-convicted-rapist-jason-webb-jail-time/4065543/"
MASSLIVE_DEC17 = "https://www.masslive.com/news/2026/12/probation-for-a-convicted-rapist-police-prosecutors-decry-plymouth-county-judges-sentencing.html"
NYP_DEC18 = "https://nypost.com/2026/12/18/us-news/judge-lets-marine-rapist-walk-free-devastating-teen-victim-i-was-completely-blindsided/"
GLOBE_DEC22 = "https://www.bostonglobe.com/2026/12/22/metro/judge-ira-gant-kingston-rape-probation/"
WCVB_DEC22 = "https://www.wcvb.com/article/massachusetts-defense-lawyers-defend-judge-gant/74773901"

DAY0 = datetime.date(2026, 12, 15)
def da(d): return (datetime.date.fromisoformat(d[:10]) - DAY0).days

NOT_FOUND = 'Not found in Dec. 23, 2026 Google News site: searches ("Jason Webb" OR "Ira Gant") (rape OR probation OR Kingston) and web search cross-checks. Not found is a data point, not proof, and says nothing about why.'

NAT_LIST = [
    ("nypost","New York Post"),("fox","Fox News"),("cbs","CBS News"),("nyt","The New York Times"),
    ("usatoday","USA Today"),("abc","ABC News"),("newsweek","Newsweek"),("dailywire","The Daily Wire"),
    ("nbc","NBC News"),("washtimes","The Washington Times"),("guardian","The Guardian (US edition)"),("cnn","CNN"),
    ("breitbart","Breitbart News"),("ap","Associated Press"),("reuters","Reuters"),("msnow","MS NOW (formerly MSNBC)"),
    ("npr","NPR"),("pbs","PBS NewsHour"),("wsj","The Wall Street Journal"),("wapo","The Washington Post"),
    ("latimes","Los Angeles Times"),("politico","POLITICO"),("thehill","The Hill"),("axios","Axios"),
    ("bloomberg","Bloomberg"),("examiner","Washington Examiner"),("dailycaller","Daily Caller"),("newsmax","Newsmax"),
    ("epoch","The Epoch Times"),("huffpost","HuffPost"),("time","TIME"),("bi","Business Insider"),
]

local_tl = [
    {"outlet_id": None, "outlet": "Plymouth County DA", "scope": "local", "first": "2026-12-01T00:00:00-05:00",
     "title": "Kingston Man Found Guilty Of Violent Rape", "url": PLY_DA, "days_after": da("2026-12-01"),
     "how": "official press release page (Dec. 1, 2026)"},
    {"outlet_id": None, "outlet": "Boston Herald", "scope": "local", "first": "2026-12-15T00:00:00-05:00",
     "title": "Massachusetts judge admits to illegal, suspended sentence for convicted rapist", "url": HERALD_DEC15, "days_after": 0,
     "how": "syndicated wire reprint via ArcaMax (Dec. 15, 2026); original Boston Herald report"},
    {"outlet_id": None, "outlet": "The Boston Globe", "scope": "local", "first": "2026-12-16T12:36:49-05:00",
     "title": "Kingston man convicted of rape gets probation", "url": GLOBE_DEC16, "days_after": 1,
     "how": "article page metadata (2026-12-16T17:36:49.948Z)"},
    {"outlet_id": None, "outlet": "NBC Boston", "scope": "local", "first": "2026-12-17T11:29:08-05:00",
     "title": "DA, police chief blast judge for sparing convicted rapist jail time", "url": NBCB_DEC17, "days_after": 2,
     "how": "article page metadata (2026-12-17T11:29:08-05:00)"},
    {"outlet_id": None, "outlet": "WCVB", "scope": "local", "first": "2026-12-22T14:57:00-05:00",
     "title": "Massachusetts defense lawyers defend judge in controversial Kingston no-jail rape sentence", "url": WCVB_DEC22, "days_after": 7,
     "how": "article page (updated 2:57 p.m. EST Dec. 22, 2026); earlier WCVB coverage ran Dec. 18"},
]

nat_tl = []
for oid, name in NAT_LIST:
    if oid == "nypost":
        nat_tl.append({
            "outlet_id": oid, "outlet": name, "scope": "national",
            "first": "2026-12-18T07:51:00-05:00",
            "title": "Judge lets Marine rapist walk free — 'devastating' teen victim: 'I was completely blindsided'",
            "url": NYP_DEC18, "days_after": 3,
            "how": "Google News RSS + article page (Dec. 18, 2026, 7:51 a.m. ET)",
        })
    else:
        nat_tl.append({
            "outlet_id": oid, "outlet": name, "scope": "national",
            "first": None, "title": "", "url": "", "days_after": None, "note": NOT_FOUND,
        })

entry = {
    "id": "jason-webb",
    "times": True,
    "share": "A Plymouth Superior Court jury convicted Jason M. Webb, 22, of two counts of rape and one count of indecent assault and battery. On Dec. 15, 2026, Judge Ira L. Gant admitted his initial suspended state prison sentence was illegal, then resentenced Webb to four years' probation and zero immediate jail time. 1 of 32 tracked national outlets covered it (New York Post, Dec. 18); 0 of 22 legacy national outlets found.",
    "person": "Unnamed Victim (Kingston, MA)",
    "late_after": 3,
    "score": False,
    "date": "2026-12-15",
    "title": "Convicted of Two Rapes, Sentenced to Zero Jail Time: Kingston, MA",
    "hero": "On Oct. 27, 2026, a Plymouth Superior Court jury convicted Jason M. Webb, 22, of Kingston, Massachusetts, of two counts of rape and one count of indecent assault and battery from a 2023 house party. After the verdict, Judge Ira L. Gant denied prosecutors' request to revoke bail or order GPS monitoring and released Webb on personal recognizance. On Dec. 15, 2026, Gant acknowledged in court that his initial two concurrent 5-to-7-year suspended state prison sentences were illegal under Massachusetts law, then resentenced Webb to probation with no immediate incarceration — despite prosecutors seeking 10 to 12 years and defense counsel requesting six months in jail (per the New York Post). Heavy Massachusetts coverage followed, including a Dec. 22 statement by defense lawyers backing the judge, while only 1 of 32 tracked national outlets (New York Post, Dec. 18) and 0 of 22 legacy national outlets were found covering it.",
    "summary": "Jason M. Webb, 22, was convicted Oct. 27, 2026, of two counts of rape and one count of indecent assault and battery stemming from an Aug. 26, 2023 assault in Kingston, Massachusetts. On Dec. 15, 2026, Judge Ira L. Gant acknowledged an illegal initial suspended sentence and resentenced Webb to probation with zero immediate jail time. Checked Dec. 23, 2026 across 32 tracked national outlets: 1 found (New York Post, Dec. 18); 0 of 22 legacy national outlets found.",
    "facts": [
        {
            "label": "DOCUMENTED",
            "text": "Conviction and post-verdict release (Plymouth County District Attorney's Office, Dec. 1, 2026 release): After a three-day trial and 8.5 hours of deliberation in Plymouth Superior Court, a jury convicted Jason M. Webb, 22, of two counts of rape (max 20 years state prison each) and one count of indecent assault and battery (max 5 years). He was acquitted on two other counts of indecent assault and battery. Prosecutors asked to revoke bail, order stay-away/no-contact, and impose GPS monitoring. Judge Ira L. Gant denied the request and released Webb on personal recognizance pending sentencing. The victim is unnamed (no minors named on this site).",
            "url": PLY_DA,
        },
        {
            "label": "REPORTED",
            "text": "Illegal initial sentence and resentencing (Boston Herald, Dec. 15, 2026; NBC Boston, Dec. 17; New York Post, Dec. 18): On Tuesday, Dec. 15, 2026, Judge Ira L. Gant initially imposed two concurrent 5-to-7-year suspended state prison sentences, then acknowledged in court that suspending a state prison sentence is illegal under Massachusetts' Truth-in-Sentencing Act. Upon resentencing that afternoon, Gant imposed four years' probation on the rape charges and a 2.5-year House of Correction sentence suspended for four years on the indecent assault and battery count, with zero immediate jail or prison time. Conditions include staying away from the victim and her family, abstaining from alcohol, sex-offender registration, and therapy/rehabilitation.",
            "url": HERALD_DEC15,
        },
        {
            "label": "REPORTED",
            "text": "Sentencing recommendations and reaction (Boston Herald; New York Post; NBC Boston): Assistant DA Jason Blanchette requested 10 to 12 years in state prison; the New York Post reported Webb's defense team had asked for six months in jail. Plymouth County DA Timothy J. Cruz called the probation sentence 'unacceptable' and said 'That is not justice.' Juror Megan E. Gajewski called it 'absolutely disgraceful' (per NY Post) and 'so disgusting' (per NBC Boston). The victim, reported as 18 at the time of the 2023 assault by the New York Post, told the Boston Globe anonymously she was 'completely blindsided.'",
            "url": NYP_DEC18,
        },
        {
            "label": "REPORTED",
            "text": "Defense-bar response (WCVB, Dec. 22, 2026): On Dec. 22, the Massachusetts Association of Criminal Defense Lawyers issued a statement defending Judge Gant's sentencing decision after criticism from Plymouth County officials and Kingston Police Chief Brian Holmes. No race, ethnicity, or nationality of the defendant or victim is stated here because no credible mainstream outlet checked reported it.",
            "url": WCVB_DEC22,
        },
        {
            "label": "DOCUMENTED",
            "text": "National coverage check (Dec. 23, 2026): Google News RSS site: checks across 34 national domains covering all 32 tracked national outlets returned 0 errors and found 1 outlet covering the case: New York Post (Dec. 18, 2026, 7:51 a.m. ET). Zero of 22 legacy national outlets were found. Not found is a data point, not proof, and says nothing about why.",
            "url": NYP_DEC18,
        },
    ],
    "developments": [
        {
            "date": "2023-08-26",
            "text": "DOCUMENTED: South Shore Hospital notifies Plymouth Police of a reported sexual assault at a house party in Kingston, Mass.; Kingston Police investigate. Victim unnamed (reported as 18 by the New York Post). (Plymouth County DA; New York Post)",
            "url": PLY_DA,
        },
        {
            "date": "2026-10-27",
            "text": "DOCUMENTED: Plymouth Superior Court jury convicts Jason M. Webb, 22, of two counts of rape and one count of indecent assault and battery (not guilty on two other counts). Judge Ira L. Gant denies prosecutors' request to revoke bail or impose GPS monitoring and releases Webb on personal recognizance pending sentencing. (Plymouth County DA; Boston Herald)",
            "url": HERALD_OCT27,
        },
        {
            "date": "2026-12-01",
            "text": "DOCUMENTED: Plymouth County District Attorney's Office publishes its press release announcing the conviction and noting Judge Gant's post-verdict personal recognizance release. (Plymouth County DA)",
            "url": PLY_DA,
        },
        {
            "date": "2026-12-15",
            "text": "REPORTED: Judge Ira L. Gant initially imposes two concurrent 5-to-7-year suspended state prison sentences, acknowledges the suspended state prison sentence is illegal under the Truth-in-Sentencing Act, and resentences Webb that afternoon to four years' probation plus a suspended 2.5-year House of Correction term — zero immediate jail time. (Boston Herald via ArcaMax)",
            "url": HERALD_DEC15,
        },
        {
            "date": "2026-12-16",
            "text": "REPORTED: The Boston Globe publishes its first report on the probation sentence; DA Timothy J. Cruz and Kingston Police Chief Brian Holmes publicly condemn the outcome. (The Boston Globe)",
            "url": GLOBE_DEC16,
        },
        {
            "date": "2026-12-17",
            "text": "REPORTED: NBC Boston and MassLive report on the DA, police chief, and juror criticism of Judge Gant's sentencing decision. (NBC Boston; MassLive)",
            "url": NBCB_DEC17,
        },
        {
            "date": "2026-12-18",
            "text": "REPORTED: The New York Post publishes the first — and so far only — story found among the 32 tracked national outlets (Dec. 18, 7:51 a.m. ET), day 3 after sentencing. (New York Post)",
            "url": NYP_DEC18,
        },
        {
            "date": "2026-12-22",
            "text": "REPORTED: The Massachusetts Association of Criminal Defense Lawyers defends Judge Gant's no-jail rape sentence (WCVB, Dec. 22), and The Boston Globe publishes an explainer on Gant and the case. (WCVB; The Boston Globe)",
            "url": WCVB_DEC22,
        },
    ],
    "commentary": [
        {"label": "Plymouth County DA (Dec. 1, 2026): Kingston Man Found Guilty Of Violent Rape", "url": PLY_DA},
        {"label": "Boston Herald via ArcaMax (Dec. 15, 2026): Judge admits to illegal, suspended sentence", "url": HERALD_DEC15},
        {"label": "NBC Boston (Dec. 17, 2026): DA, police chief blast judge for sparing convicted rapist jail time", "url": NBCB_DEC17},
        {"label": "New York Post (Dec. 18, 2026): Judge lets Marine rapist walk free", "url": NYP_DEC18},
        {"label": "WCVB (Dec. 22, 2026): Massachusetts defense lawyers defend judge in Kingston rape sentence", "url": WCVB_DEC22},
        {"label": "The Boston Globe (Dec. 22, 2026): What to know about Judge Ira Gant's probation sentence", "url": GLOBE_DEC22},
    ],
    "timeline": local_tl + nat_tl,
    "contacts": [
        {
            "id": "plymouth-da",
            "org": "Plymouth County District Attorney's Office",
            "emails": [],
            "phones": [{"value": "508-584-8120", "role": "main", "source_url": PLY_OFF, "checked": "2026-12-23"}],
            "urls": [{"label": "Offices & contact (166 Main St., Brockton, MA 02301)", "url": PLY_OFF}],
        },
        {
            "id": "kingston-pd",
            "org": "Kingston Police Department",
            "emails": [],
            "phones": [],
            "urls": [{"label": "Department page (244 Main St., Kingston, MA 02364)", "url": KPD_URL}],
        },
        {
            "id": "ma-cjc",
            "org": "Massachusetts Commission on Judicial Conduct",
            "emails": [],
            "phones": [],
            "urls": [{"label": "How to file a judicial conduct complaint (Mass.gov)", "url": CJC_URL}],
        },
    ],
    "action": {
        "text": "Ask the Plymouth County District Attorney's Office and Massachusetts lawmakers whether sentencing guidelines and Truth-in-Sentencing rules require legislative review for forcible rape convictions, or submit a formal written inquiry/complaint through the Massachusetts Commission on Judicial Conduct's published process. Lawful civil action only — no threats, no harassment. No Targets. Just Truth.",
        "links": [
            {"label": "Massachusetts Commission on Judicial Conduct complaint guide", "url": CJC_URL},
            {"label": "Plymouth County DA's Office", "url": PLY_OFF},
        ],
    },
    "method": "Day 0 = Dec. 15, 2026 (sentencing/resentencing hearing). Local timestamps come from article metadata and official press releases. All 32 tracked national outlets (34 domains) were checked Dec. 23, 2026 via Google News RSS (0 errors) plus web search cross-checks. Not found is a data point, not proof, and says nothing about why. No race/ethnicity/nationality stated (not reported by credible outlets checked). Victim unnamed. No Targets. Just Truth.",
    "related": ["dm-law"],
    "clauses": ["preamble", "am14"],
}

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED jason-webb")
else:
    cs["cases"].append(entry)
    print("APPENDED jason-webb")

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
