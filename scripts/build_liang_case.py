"""Build the Jacky Jie Cai Liang case study and merge it into data/case_studies.json (the Zarutska case is kept).
Facts come from NYPD/DA/outlet reporting, each with a URL. First-found times: Google News site searches (data/raw/liang_gnews.json,
from scripts/liang_gn_fetch.py) merged with article timestamps read from the pages. Suspects are never named or pictured; ages only.
Race/ethnicity of suspects is stated only if a credible source reports it (none has)."""
import json, os, re
from datetime import datetime, timezone, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda p: os.path.join(ROOT, "data", p)
ET = timezone(timedelta(hours=-5))
outs = json.load(open(D("media_contacts.json"))); outs = outs["outlets"] if isinstance(outs, dict) else outs
NAME = {o["id"]: o["name"] for o in outs}
raw = json.load(open(D("raw/liang_gnews.json")))
bo = json.load(open(D("blackout/2026-12-04.json")))["stories"][0]
day0 = datetime(2026, 11, 28, tzinfo=ET).date()   # first public coverage found (ABC7 NY, Sat Nov 28, 9:29 p.m. ET)
def iso(s): return datetime.fromisoformat(s.replace("Z", "+00:00"))
FIRST = {}   # outlet_id -> (iso, title, url, how)
def offer(oid, when, title, url, how):
    if not when: return
    cur = FIRST.get(oid)
    if cur is None or iso(when) < iso(cur[0]): FIRST[oid] = (when, title, url, how)
for site, v in raw.items():
    if not v["earliest"] or not v.get("oid") or str(v["oid"]).startswith("L:"): continue
    e = v["earliest"][0]; offer(v["oid"], e["date"], e["title"], e["link"], "Google News site search")
for c in bo["covered"]:
    for i in c["items"]:
        if c.get("outlet_id") and i.get("time"): offer(c["outlet_id"], i["time"], i["title"], i["url"], "article timestamp")
# page timestamps read directly from articles (ET), where they predate the search results
PAGE = {"abc": ("2026-12-04T17:27:00-05:00", "Chef assaulted on New York City subway platform declared dead: Brooklyn DA", "https://abcnews.com/US/chef-assaulted-new-york-city-subway-platform-dies/story?id=138670549", "article timestamp"),
        "nbc": ("2026-12-04T16:49:00-05:00", "New York City subway rider dies after alleged brutal subway attack by 12-year-old and others", "https://www.nbcnews.com/news/us-news/new-york-city-subway-rider-dies-alleged-brutal-subway-attack-12-year-o-rcna612901", "article timestamp"),
        "nypost": ("2026-11-28T23:33:00-05:00", "Boy, 12, charged with attempted murder in Brooklyn subway attack", "https://nypost.com/2026/11/28/us-news/boy-12-charged-with-attempted-murder-in-brooklyn-subway-attack/", "article page ('Updated Nov. 28, 11:33 p.m. ET')"),
        "usatoday": ("2026-12-02T17:25:00-05:00", "Two youths, 12 and 17, charged in brutal NYC subway attack", "https://www.usatoday.com/story/news/crime/2026/12/02/youths-charged-in-nyc-subway-beating/93057853007/", "article page (Dec. 2, 5:25 p.m. ET)")}
for oid, t in PAGE.items(): offer(oid, *t)
LOCAL = [
 ("ABC7 New York (WABC)", "2026-11-28T21:29:00-05:00", "12-year-old charged with attempted murder in Brooklyn subway assault", "https://abc7ny.com/post/nypd-seeks-suspect-train-attack-fort-hamilton-parkway/20095900/", "article page (Sat. Nov. 28, 9:29 p.m. ET)"),
 ("NBC New York", "2026-11-30T00:00:00-05:00", "12-year-old charged with attempted murder in Brooklyn subway beating", "https://www.nbcnewyork.com/brooklyn/12-year-old-charged-brooklyn-subway-beating/6577658/", "article page (published Nov. 30; time not shown)"),
 ("FOX 5 New York", "2026-12-01T08:35:00-05:00", "Brooklyn subway attack victim critical; 12- and 17-year-old suspects arrested", "https://www.fox5ny.com/news/brooklyn-subway-attack-12-year-old-charged-second-suspect-arrested", "article page (Dec. 1, 8:35 a.m. ET)"),
 ("Gothamist", "2026-12-01T11:17:00-05:00", "17-year-old arrested in Brooklyn subway attack that left a man on life support, NYPD says", "https://news.google.com/rss/articles/CBMitgFBVV95cUxQWEFzXzVCVXd1N0UtZzBsb1lkUzV1dFJESUluMEJPV24tWGJ3ZlJuSklITTNqVzBXT2I3RjNhS2RISjM5ZVF5RDM2Z1REWG04eUk3eWl2UVNYcjQxYkoxTjJTSmY0T1lFQWxQVGxQSHhTQWlSX0hUcFBRbVlVbl8weDdRYjFnVWo5LWRjSVQ3Z3N4a3d1Mmp1ZnE3Vy04Z1hIOWJNQk9hRzR6U2MzcGswRUdjNU1Pdw?oc=5", "Google News site search"),
 ("Documented", "2026-12-04T19:01:00-05:00", "Brooklyn Chef Jie Cai Liang Dies After Brutal Thanksgiving Eve Assault", "https://documentedny.com/2026/12/04/jie-cai-jacky-liang-dies-brooklyn-subway-assault/", "Google News site search"),
]
loc_raw = {"gothamist.com": "Gothamist"}
for site, v in raw.items():
    if str(v.get("oid", "")).startswith("L:") and v["earliest"]:
        nm = v["oid"][2:]
        for i, L in enumerate(LOCAL):
            if L[0].startswith(nm.split(" (")[0]) and nm != "The Guardian" and iso(v["earliest"][0]["date"]) < iso(L[1]):
                LOCAL[i] = (L[0], v["earliest"][0]["date"], v["earliest"][0]["title"], v["earliest"][0]["link"], "Google News site search")
        if not any(L[0].startswith(nm.split(" (")[0]) for L in LOCAL) and nm != "The Guardian":
            e = v["earliest"][0]; LOCAL.append((nm, e["date"], e["title"], e["link"], "Google News site search"))
FIRST["guardian"] = FIRST.get("guardian") or (raw["theguardian.com"]["earliest"][0]["date"], raw["theguardian.com"]["earliest"][0]["title"], raw["theguardian.com"]["earliest"][0]["link"], "Google News site search")
NAME["guardian"] = "The Guardian (US edition)"
national_ids = [n["outlet_id"] for n in bo["not_found"]] + [c["outlet_id"] for c in bo["covered"] if c.get("outlet_id")]
national_ids = list(dict.fromkeys(national_ids + ["guardian"]))
rows = []
def days(when): return (iso(when).astimezone(ET).date() - day0).days
for oid in national_ids:
    f = FIRST.get(oid)
    if f: rows.append(dict(outlet_id=oid, outlet=NAME.get(oid, oid), scope="national", first=f[0], title=f[1], url=f[2], days_after=days(f[0]), how=f[3]))
    else: rows.append(dict(outlet_id=oid, outlet=NAME.get(oid, oid), scope="national", first=None, title="", url="", days_after=None, note="Not found in the outlet's RSS/top feeds or a Google News site search for Nov 28 to Dec 5, 2026. Feeds miss articles; this records what we could find and says nothing about why."))
for nm, w, t, u, how in LOCAL:
    rows.append(dict(outlet_id=None, outlet=nm, scope="local", first=w, title=t, url=u, days_after=days(w), how=how))
rows.sort(key=lambda r: (r["first"] is None, iso(r["first"]) if r["first"] else datetime.max.replace(tzinfo=timezone.utc)))
nat = [r for r in rows if r["scope"] == "national"]
case = {
 "id": "jacky-liang", "blackout_id": "liang-subway-2026-12", "times": True, "share": "Jacky Jie Cai Liang, 42, a Chinese immigrant chef, was beaten on a Brooklyn subway platform on Thanksgiving Eve and died Dec. 4. Three minors are charged. See who covered it and when:", "person": "Jacky Jie Cai Liang", "late_after": 3, "score": False, "date": "2026-11-25",
 "title": "The Chef Who Never Made It Home: Jacky Jie Cai Liang",
 "hero": "Jacky Jie Cai Liang, 42, a Chinese immigrant chef and father, was beaten on a Brooklyn subway platform on Thanksgiving Eve and died Dec. 4, 2026. Three minors are charged.",
 "summary": "Jacky Jie Cai Liang, 42, an immigrant from Enping, Guangdong, and a chef who sent money home to his family, was attacked around 9:20 p.m. on Nov. 25, 2026 after a northbound D train reached the Fort Hamilton Parkway station in Brooklyn, and died Dec. 4 (Brooklyn DA). Police arrested a 12-year-old boy, a 17-year-old boy and a 15-year-old girl. The 17-year-old was indicted on second-degree attempted murder, and the DA says he will seek a murder charge once the medical examiner reports. The DA is not ruling out a hate crime but says there is not enough evidence now to conclude bias was the motive.",
 "facts": [
  {"text": "Attack: about 9:20 p.m. Wed., Nov. 25, 2026 (the night before Thanksgiving), a northbound D train toward Fort Hamilton Parkway; two people punched and kicked Liang in the face and body, and he was taken to Maimonides Medical Center in critical condition. Per NYPD.", "url": "https://abc7ny.com/post/nypd-seeks-suspect-train-attack-fort-hamilton-parkway/20095900/", "label": "REPORTED"},
  {"text": "Liang was a 42-year-old Chinese immigrant who sent money home to his family; the family said he was left paralyzed and in a coma. Per family spokesperson via CBS New York.", "url": "https://www.cbsnews.com/newyork/news/liang-jie-cai-brooklyn-subway-beating-victim-dies/", "label": "REPORTED"},
  {"text": "Died Dec. 4, 2026. A grand jury indicted the 17-year-old on second-degree attempted murder; after the medical examiner's report the DA will return to the grand jury to seek second-degree murder. Next court date Dec. 14, 2026, Brooklyn Supreme Court. Per Brooklyn DA.", "url": "https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/", "label": "DOCUMENTED"},
  {"text": "The DA said there is no doubt in his mind the defendants were the aggressors and Liang acted in self-defense. He is not ruling out a hate crime but says there is not sufficient evidence at this time that bias was the motive. Investigators have video with audio of the lead-up. Per Brooklyn DA to WABC (ABC7 NY).", "url": "https://abc7ny.com/story/brooklyn-chef-jacky-jie-cai-liang-dies-vicious-subway-attack-da-says/20118635/", "label": "REPORTED"},
  {"text": "The two younger defendants' cases are in Family Court, where the maximum sentence is 18 months, per the DA; the DA said that is not the result of the Raise the Age law. Per ABC7 NY.", "url": "https://abc7ny.com/story/brooklyn-chef-jacky-jie-cai-liang-dies-vicious-subway-attack-da-says/20118635/", "label": "REPORTED"},
  {"text": "A cousin and the victim's mother-in-law said Liang does not speak English and did not respond when the youths approached him. Per NBC New York; CBS New York.", "url": "https://www.nbcnewyork.com/brooklyn/12-year-old-charged-brooklyn-subway-beating/6577658/", "label": "REPORTED"},
  {"text": "The suspects are minors and are not named here. Their ages are reported as 12 (turned 13 on Dec. 3), 17, and 15 (initially said to be 16). Suspects' race or ethnicity: not reported by police, the DA or the outlets checked. This site does not state or guess it.", "url": "https://abcnews.com/US/chef-assaulted-new-york-city-subway-platform-dies/story?id=138670549", "label": "REPORTED"},
  {"text": "A GoFundMe organized by his cousin had raised more than $975,000 from over 15,000 donors in four days. A march was planned for Sat., Dec. 5, 1 p.m. at Cadman Plaza to City Hall. Per Documented.", "url": "https://documentedny.com/2026/12/04/jie-cai-jacky-liang-dies-brooklyn-subway-assault/", "label": "REPORTED"},
 ],
 "developments": [
  {"date": "2026-11-25", "text": "About 9:20 p.m.: Liang is attacked on a northbound D train and the Fort Hamilton Parkway platform in Brooklyn and taken to Maimonides in critical condition. (NYPD)", "url": "https://abc7ny.com/post/nypd-seeks-suspect-train-attack-fort-hamilton-parkway/20095900/"},
  {"date": "2026-11-27", "text": "NYPD arrests a 12-year-old boy, charged with attempted murder and assault; police release images of another person sought. (NYPD via ABC7)", "url": "https://abc7ny.com/post/nypd-seeks-suspect-train-attack-fort-hamilton-parkway/20095900/"},
  {"date": "2026-11-28", "text": "First public coverage we found: ABC7 New York (9:29 p.m. ET) and the New York Post (updated 11:33 p.m. ET), after the 12-year-old's arrest.", "url": "https://nypost.com/2026/11/28/us-news/boy-12-charged-with-attempted-murder-in-brooklyn-subway-attack/"},
  {"date": "2026-12-01", "text": "A 17-year-old boy is arrested and charged with attempted murder; the family's GoFundMe is reported. (NYPD via FOX 5 NY)", "url": "https://www.fox5ny.com/news/brooklyn-subway-attack-12-year-old-charged-second-suspect-arrested"},
  {"date": "2026-12-02", "text": "A 15-year-old girl is arrested (she initially told police she was 16). USA Today runs a national story on the 12- and 17-year-old charges.", "url": "https://www.usatoday.com/story/news/crime/2026/12/02/youths-charged-in-nyc-subway-beating/93057853007/"},
  {"date": "2026-12-03", "text": "Council Member Susan Zhuang calls for a hate-crime investigation. (Newsweek)", "url": "https://www.newsweek.com/teens-accused-in-subway-attack-should-face-hate-crime-probe-councilwoman-12791603"},
  {"date": "2026-12-04", "text": "Liang dies. The family announces organ donation; a grand jury indicts the 17-year-old; the DA says he will seek a murder charge after the medical examiner's report. (Brooklyn DA; CBS New York)", "url": "https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/"},
  {"date": "2026-12-05", "text": "Scheduled: a community march from Cadman Plaza in Brooklyn to City Hall, 1 p.m. (Documented)", "url": "https://documentedny.com/2026/12/04/jie-cai-jacky-liang-dies-brooklyn-subway-assault/"},
  {"date": "2026-12-14", "text": "Scheduled: next court date, part YP1, Brooklyn Supreme Court. (Brooklyn DA)", "url": "https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/"},
 ],
 "commentary": [
  {"label": "Documented NY: Jie Cai Liang dies after brutal subway attack; Chinese community rallies for justice", "url": "https://documentedny.com/2026/12/04/jie-cai-jacky-liang-dies-brooklyn-subway-assault/", "note": "Reports a joint statement faulting the city for the delay in notifying his family and for missing interpretation services."},
  {"label": "Brooklyn DA statement (Dec. 4, 2026)", "url": "https://www.brooklynda.org/2026/12/04/statement-by-brooklyn-da-eric-gonzalez-following-todays-death-of-jacky-jie-cai-liang/"},
 ],
 "timeline": rows,
 "contacts": [
  {"org": "NYPD, Office of the Deputy Commissioner, Public Information (media and records of the case)", "phone": "646-610-6700", "email": "dcpi@nypd.org", "web": "https://www.nyc.gov/site/nypd/bureaus/administrative/public-information.page", "source": "https://www.nyc.gov/site/nypd/bureaus/administrative/public-information.page"},
  {"org": "NYPD general inquiries and Crime Stoppers", "phone": "646-610-5000 · Crime Stoppers 800-577-TIPS", "web": "https://www.nyc.gov/site/nypd/about/about-nypd/contact-us.page", "source": "https://www.nyc.gov/site/nypd/about/about-nypd/contact-us.page"},
  {"org": "Brooklyn District Attorney's Office (Eric Gonzalez)", "phone": "718-250-2000 · Action Center 718-250-2340", "address": "350 Jay Street, Brooklyn, NY 11201", "web": "https://www.brooklynda.org/", "source": "https://a856-gbol.nyc.gov/GBOLWebsite/GreenBook/Details?orgId=43"},
  {"org": "MTA (New York City Transit): report an unsafe condition or give feedback", "phone": "511 (say \"Subways and Buses\")", "web": "https://www.mta.info/safety-and-security", "source": "https://www.mta.info/contact-us"},
 ],
 "action": {"text": "Lawful civil action: write your U.S. Representative and Senators and ask what federal support exists for transit-safety and juvenile-justice data, and ask your state and city officials the same. Be polite and factual.", "links": [
   {"label": "Find your U.S. Representative (house.gov)", "url": "https://www.house.gov/representatives/find-your-representative"},
   {"label": "Contact your U.S. Senators (senate.gov)", "url": "https://www.senate.gov/senators/senators-contact.htm"},
   {"label": "Report an unsafe condition to the MTA", "url": "https://www.mta.info/safety-and-security"}]},
 "method": "First-found times come from Google News site: searches (story about Liang, Brooklyn, subway; Nov 24 to Dec 5, 2026) plus the time shown on the article page where we opened it. 'Not found' means the story did not turn up in the outlet's RSS/top feeds or that search. Feeds miss articles, so this is a data point, not proof, and it says nothing about why. Day 0 = Nov 28, 2026, the first public coverage we found (police released the arrest Nov 27). Minors are never named or pictured.",
 "related": bo.get("related", ["dm-law", "dm-social"]), "clauses": bo.get("clauses", ["preamble", "am14", "am4", "am5-due", "am6"]),
}
cs = json.load(open(D("case_studies.json")))
cs["cases"] = [c for c in cs["cases"] if c["id"] != case["id"]] + [case]
json.dump(cs, open(D("case_studies.json"), "w"), indent=1, ensure_ascii=False)
late = [r for r in nat if r["days_after"] is not None and r["days_after"] >= 3]
print("national rows", len(nat), "found", sum(1 for r in nat if r["first"]), "late(3+d)", len(late), "not found", sum(1 for r in nat if not r["first"]), "local", len(rows) - len(nat))
