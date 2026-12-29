"""Build case file cheryl-wilson-georgetown-ky (idempotent). Morning sweep Dec. 29, 2026."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))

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

Q = 'Google News site: searches (("Thomas Ambrose Williams" OR "Thomas Williams" OR "Cheryl Wilson") (Georgetown OR Kentucky OR "Scott County"))'
NOT_FOUND = "Not found in Dec. 29, 2026 " + Q + ". Not found is a data point, not proof, and says nothing about why."
nat_tl = [
 {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND}
 for oid, name in NAT_LIST
]
entry = {'id': 'cheryl-wilson-georgetown-ky',
 'times': True,
 'share': 'Georgetown, Kentucky police charged Thomas Ambrose Williams, 41, with murder after Cheryl Wilson, 61, was found dead on Dec. 28, 2026. LEX 18 '
          'reports he had posted bond five days earlier in a domestic violence case involving Wilson and had been ordered to have no contact with her. 0 of 32 '
          'tracked national outlets found.',
 'person': 'Cheryl Wilson, 61 (victim); Thomas Ambrose Williams, 41 (charged, not convicted in this case)',
 'late_after': 3,
 'score': False,
 'date': '2026-12-28',
 'title': 'Killed Five Days After Suspect Posted Bond Under No-Contact Order: Cheryl Wilson, Georgetown, KY',
 'hero': 'On the morning of Monday, Dec. 28, 2026, Cheryl Wilson, 61, was found dead at her home in Georgetown, Kentucky. Georgetown police charged her '
         "husband, Thomas Ambrose Williams, 41, with murder and other offenses. LEX 18, citing the Scott County Circuit Court Clerk's Office, reports that "
         'Williams posted bond on Dec. 23 after a judge reduced it from $2,500 to $1,000 in a domestic violence case involving Wilson, under an order to have '
         'no contact with her. He had previously been convicted of conspiracy to commit murder. Checked Dec. 29, 2026: 0 of 32 tracked national outlets found.',
 'summary': 'Cheryl Wilson, 61, was found dead in Georgetown, Kentucky, on Dec. 28, 2026. Her husband, Thomas Ambrose Williams, 41, is charged with murder. '
            'LEX 18 reports he posted bond five days earlier in a domestic violence case involving Wilson and was under a no-contact order. Reported by the '
            'Georgetown News-Graphic and LEX 18. 0 of 32 tracked national outlets found.',
 'facts': [{'label': 'REPORTED',
            'text': 'Death: Georgetown police were notified of a deceased woman at a home on Maddox Street around 7:39 a.m. on Monday, Dec. 28, 2026. In an '
                    'update at 3:37 p.m. that day, the Georgetown News-Graphic reported that Scott County Coroner Mark Sutton identified her as 61-year-old '
                    "Cheryl Wilson. The coroner said an autopsy would be conducted by the State Medical Examiner's Office. An earlier part of the same "
                    'News-Graphic article described the woman as 62; LEX 18 also reports her age as 61. (Georgetown News-Graphic; LEX 18)',
            'url': 'https://www.news-graphic.com/breaking_news/man-charged-with-wife-s-murder-monday/article_1ec4f2b0-64b8-4133-9eef-c8a47d8c5745.html'},
           {'label': 'REPORTED',
            'text': 'Police account: According to the Georgetown Police Department citation, investigators found injuries consistent with a physical domestic '
                    'altercation, which police believe caused her death. Investigators found a shirt with apparent bloodstains in a washing machine; police '
                    'allege Williams concealed, altered or destroyed the shirt to prevent its use as evidence. These are allegations in the police citation. '
                    '(Georgetown News-Graphic; LEX 18)',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
           {'label': 'REPORTED',
            'text': 'Charges: Williams, 41, was arrested shortly before 1 p.m. on Dec. 28 and taken to the Scott County Detention Center. LEX 18 lists murder, '
                    'tampering with physical evidence and violation of conditions of release. The News-Graphic lists murder - domestic violence, tampering '
                    'with physical evidence, violation of an EPO/DVO (emergency or domestic violence protective order), violation of conditions of release, '
                    "and two counts of parole violation. (Georgetown News-Graphic; LEX 18) Williams is charged, not convicted, in Wilson's death and is "
                    'presumed innocent.',
            'url': 'https://www.news-graphic.com/breaking_news/man-charged-with-wife-s-murder-monday/article_1ec4f2b0-64b8-4133-9eef-c8a47d8c5745.html'},
           {'label': 'REPORTED',
            'text': 'Earlier arrest: Wilson reported being assaulted by Williams on Dec. 17, 2026. He was arrested Dec. 18 on charges of fourth-degree assault '
                    'involving domestic violence and second-degree cruelty to animals, according to the earlier arrest citation. (LEX 18)',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
           {'label': 'REPORTED',
            'text': "Bond and release conditions: According to the Scott County Circuit Court Clerk's Office, as reported by LEX 18, Judge Sarah Hays Spedding "
                    "reduced Williams's bond from $2,500 to $1,000. Williams posted bond Dec. 23, 2026, five days before Wilson was found dead. As a condition "
                    'of release, he was ordered to have no contact with Wilson. (LEX 18)',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
           {'label': 'REPORTED',
            'text': 'Supervision: LEX 18 reports that court records show probation violation allegations against Williams in two separate Jessamine County '
                    'felony cases, filed Dec. 23, 2026. In September 2025 he had pleaded guilty in those cases, involving driving under the influence and '
                    'driving on a suspended license, and received prison sentences suspended in favor of five years of supervised probation. Kentucky '
                    'Department of Corrections records identify him as under supervision through Sept. 25, 2030. (LEX 18)',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
           {'label': 'REPORTED',
            'text': 'Earlier conviction: In 2006, Williams received a seven-year prison sentence after pleading guilty to conspiracy to commit murder in '
                    'connection with the 2004 killing of 18-year-old Ashley Lyons, who was pregnant. (LEX 18)',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
           {'label': 'UNPROVEN',
            'text': "The sources read do not report the court's reasons for reducing the bond, whether Williams violated the earlier release conditions before "
                    'Dec. 28, or a final autopsy finding.',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
           {'label': 'DOCUMENTED',
            'text': 'Media malfeasance: what the record shows (Dec. 29, 2026 morning Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 '
                    'errors): 0 of 32 tracked national outlets published a story found on the case. Google News listed an earlier WKYT report on Dec. 28 at '
                    "9:05 a.m. ET headlined 'Man charged with murder, violation of protective order after woman found dead in Georgetown home'; that article "
                    'was not read for this entry. The Georgetown News-Graphic published at 2:41 p.m. ET and LEX 18 at 4:01 p.m. ET on Dec. 28. The '
                    "News-Graphic initially described the deceased woman as 62 and later added the coroner's identification of her as 61-year-old Cheryl "
                    'Wilson; its initial 62-year description remained in the article text. Absence from Google News is a data point, not proof, and says '
                    'nothing about why an outlet did not publish. No Targets. Just Truth.',
            'url': 'https://www.news-graphic.com/breaking_news/man-charged-with-wife-s-murder-monday/article_1ec4f2b0-64b8-4133-9eef-c8a47d8c5745.html'},
           {'label': 'DOCUMENTED',
            'text': 'Race or ethnicity: none of the sources cited state the race or ethnicity of the victim or the accused, so race is not stated here. No '
                    'minor is named or pictured. No home address is published. No photos are used.',
            'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'}],
 'developments': [{'date': '2026-12-17',
                   'text': 'REPORTED: Wilson reports being assaulted by Williams, according to the earlier arrest citation. (LEX 18)',
                   'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
                  {'date': '2026-12-18',
                   'text': 'REPORTED: Williams is arrested on fourth-degree assault involving domestic violence and second-degree cruelty to animals charges. '
                           '(LEX 18)',
                   'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
                  {'date': '2026-12-23',
                   'text': 'REPORTED: Williams posts bond after Judge Sarah Hays Spedding reduces it from $2,500 to $1,000; he is ordered to have no contact '
                           'with Wilson. Probation violation allegations are filed the same day in two Jessamine County cases. (LEX 18)',
                   'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'},
                  {'date': '2026-12-28',
                   'text': 'REPORTED: Georgetown police find Cheryl Wilson, 61, dead. Williams is arrested before 1 p.m. and charged with murder and other '
                           'offenses. The Scott County coroner identifies Wilson. (Georgetown News-Graphic; LEX 18)',
                   'url': 'https://www.news-graphic.com/breaking_news/man-charged-with-wife-s-murder-monday/article_1ec4f2b0-64b8-4133-9eef-c8a47d8c5745.html'}],
 'commentary': [{'label': "Georgetown News-Graphic (Dec. 28, 2026): Man charged with wife's murder Monday",
                 'url': 'https://www.news-graphic.com/breaking_news/man-charged-with-wife-s-murder-monday/article_1ec4f2b0-64b8-4133-9eef-c8a47d8c5745.html'},
                {'label': 'LEX 18 (Dec. 28, 2026): Georgetown man charged with murder 5 days after posting bond in assault case',
                 'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case'}],
 'timeline': [],
 'contacts': [{'id': 'georgetown-ky-pd',
               'org': 'Georgetown Police Department (Georgetown, Kentucky)',
               'emails': [],
               'phones': [{'value': '502-863-7826',
                           'role': 'Police Department main line',
                           'source_url': 'https://www.georgetownky.gov/Directory.aspx?DID=27',
                           'checked': '2026-12-29'}],
               'urls': [{'label': 'Official Police Department page', 'url': 'https://www.georgetownky.gov/Directory.aspx?DID=27'}]},
              {'id': 'scott-ky-court',
               'org': 'Scott County Circuit Court Clerk (Kentucky)',
               'emails': [],
               'phones': [{'value': '502-863-0474',
                           'role': 'Circuit Court Clerk',
                           'source_url': 'https://www.kycourts.gov/Courts/County-Information/Pages/Scott.aspx',
                           'checked': '2026-12-29'}],
               'urls': [{'label': 'Scott County court information (Kentucky Court of Justice)',
                         'url': 'https://www.kycourts.gov/Courts/County-Information/Pages/Scott.aspx'}]},
              {'id': 'scott-ky-county-attorney',
               'org': 'Scott County Attorney (Kentucky)',
               'emails': [],
               'phones': [{'value': '502-863-7870',
                           'role': 'County Attorney main line',
                           'source_url': 'https://scottcountyattorney.org/contact-us/',
                           'checked': '2026-12-29'}],
               'urls': [{'label': 'Scott County Attorney contact page', 'url': 'https://scottcountyattorney.org/contact-us/'}]}],
 'action': {'text': 'Kentucky residents may lawfully submit a written request for releasable public records under the Kentucky Open Records Act (KRS 61.870 to '
                    '61.884), ask the Scott County Circuit Court Clerk about public court records, or send courteous inquiries to Georgetown police. The '
                    'defendant is presumed innocent of the new charges unless proven guilty. Never harass or threaten any victim, witness, defendant, officer '
                    'or attorney. Lawful civil action only. No Targets. Just Truth.',
            'links': [{'label': 'Scott County court information (Kentucky Court of Justice)',
                       'url': 'https://www.kycourts.gov/Courts/County-Information/Pages/Scott.aspx'},
                      {'label': 'Georgetown Police Department', 'url': 'https://www.georgetownky.gov/Directory.aspx?DID=27'}]},
 'method': "Day 0 = Dec. 28, 2026 (Wilson's death and first local reports). All 32 tracked national outlets (34 domains) were checked Dec. 29, 2026 morning "
           'via Google News RSS site: searches (0 errors); 0/32 found. Not found is a data point, not proof, and says nothing about why. Charged, not '
           'convicted. No photos used. No Targets. Just Truth.',
 'related': [],
 'clauses': ['preamble', 'am14']}
entry["timeline"] = [{'outlet_id': None,
  'outlet': 'Georgetown News-Graphic (local newspaper)',
  'scope': 'local',
  'first': '2026-12-28T14:41:00-05:00',
  'title': "Man charged with wife's murder Monday",
  'url': 'https://www.news-graphic.com/breaking_news/man-charged-with-wife-s-murder-monday/article_1ec4f2b0-64b8-4133-9eef-c8a47d8c5745.html',
  'days_after': 0,
  'how': 'article page publish timestamp (datePublished 2026-12-28T19:41:00Z / 2:41 p.m. ET)'},
 {'outlet_id': None,
  'outlet': 'LEX 18 (local TV)',
  'scope': 'local',
  'first': '2026-12-28T16:01:42-05:00',
  'title': 'Georgetown man charged with murder 5 days after posting bond in assault case',
  'url': 'https://www.lex18.com/news/covering-kentucky/georgetown-man-charged-with-murder-days-after-posting-bond-in-domestic-violence-case',
  'days_after': 0,
  'how': 'article page publish timestamp (datePublished 2026-12-28T16:01:42-05:00 / 4:01 p.m. ET)'}] + nat_tl

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED", entry["id"])
else:
    cs["cases"].append(entry)
    print("APPENDED", entry["id"])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
