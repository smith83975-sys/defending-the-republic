"""Build case file naples-fl-stormwater-supervisor-fraud (idempotent). Morning sweep Dec. 29, 2026."""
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

Q = 'Google News site: searches (Stojisavljevic OR (Naples stormwater supervisor fraud))'
NOT_FOUND = "Not found in Dec. 29, 2026 " + Q + ". Not found is a data point, not proof, and says nothing about why."
nat_tl = [
 {"outlet_id": oid, "outlet": name, "scope": "national", "first": None, "title": None, "url": None, "days_after": None, "how": NOT_FOUND}
 for oid, name in NAT_LIST
]
entry = {'id': 'naples-fl-stormwater-supervisor-fraud',
 'times': True,
 'share': 'Naples, Florida police announced the arrest of former city Stormwater Operations Supervisor Jovan Stojisavljevic, 37, on fraud-related charges. '
          'Detectives estimate the city was defrauded of $405,776.40 between May 2023 and his termination in November 2024. 0 of 32 tracked national outlets '
          'found.',
 'person': 'Jovan Stojisavljevic, 37 (former City of Naples employee; charged, not convicted)',
 'late_after': 3,
 'score': False,
 'date': '2026-12-28',
 'title': 'Former City Supervisor Charged in Alleged $405,776 Fraud After 2024 Ethics Complaint: Naples, FL',
 'hero': 'On Monday, Dec. 28, 2026, the Naples Police Department announced that former City of Naples Stormwater Operations Supervisor Jovan Stojisavljevic, '
         '37, had been arrested. Detectives estimate he defrauded the city of $405,776.40 between May 22, 2023 and Nov. 25, 2024. Two fellow employees '
         'submitted an ethics complaint in September 2024, and the city terminated him in November 2024. He faces charges of communications fraud, grand theft '
         'and two counts of criminal use of personal identification information. Checked Dec. 29, 2026: 0 of 32 tracked national outlets found.',
 'summary': 'Naples, Florida police arrested former city Stormwater Operations Supervisor Jovan Stojisavljevic, 37, charging him in an alleged $405,776.40 '
            'fraud against the city. The city had terminated him in November 2024 after an investigation that began with an ethics complaint. Reported by WINK '
            'News and WBBH. 0 of 32 tracked national outlets found.',
 'facts': [{'label': 'REPORTED',
            'text': 'Arrest and charges: The Naples Police Department said on Monday, Dec. 28, 2026, that Jovan Stojisavljevic, 37, a former Stormwater '
                    'Operations Supervisor with the City of Naples, had been arrested. He faces charges of communications fraud, grand theft and two counts of '
                    'criminal use of personal identification information. (WINK News; WBBH) He is charged, not convicted, and is presumed innocent.',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
           {'label': 'REPORTED',
            'text': 'Employment and authority: Stojisavljevic worked for the city from March 16, 2020, initially as a Senior Utilities Tech. He became '
                    'Stormwater Operations Supervisor on May 22, 2023, with authority to approve vendor invoices and request purchase orders. (WINK News; '
                    'WBBH)',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
           {'label': 'REPORTED',
            'text': 'Earlier complaint: In September 2024, two fellow employees submitted an ethics complaint to Michael P. Murawski, executive director of '
                    'the Commission on Ethics and Governmental Integrity. An internal administrative investigation followed. Stojisavljevic was terminated on '
                    'Nov. 25, 2024, and then-City Manager Jay Boodheshwar authorized a criminal investigation. (WINK News; WBBH)',
            'url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-fraud-auto-tool-work-naples/74805930'},
           {'label': 'REPORTED',
            'text': 'Alleged purchasing scheme: Detectives allege Stojisavljevic structured purchase orders and invoices to avoid competitive bidding '
                    'thresholds and oversight, and guided vendors he knew personally, including instructing them on invoice amounts and descriptions. (WINK '
                    'News; WBBH)',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
           {'label': 'REPORTED',
            'text': "Alleged personal use: Police allege he used coworkers' city-issued credit cards for non-city purchases and bought tools and equipment "
                    'with city funds that were used in his personal business, Afterhours Auto Repair. (WINK News; WBBH)',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
           {'label': 'REPORTED',
            'text': 'Estimated loss: Detectives estimate the city was defrauded of $405,776.40 through fraudulent purchases and contracts. (WINK News; WBBH)',
            'url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-fraud-auto-tool-work-naples/74805930'},
           {'label': 'UNPROVEN',
            'text': 'The sources read do not report the date of the arrest itself, bond status, a court date, whether any money has been recovered, or why the '
                    'arrest was announced more than two years after the city terminated him.',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
           {'label': 'DOCUMENTED',
            'text': 'Media malfeasance: what the record shows (Dec. 29, 2026 morning Google News RSS sweep, 32 tracked national outlets / 34 domains, 0 '
                    'errors): 0 of 32 tracked national outlets published a story found on the case. The Naples Daily News had reported in December 2024 that '
                    'the supervisor was fired and accused of embezzlement. On the arrest, WINK News published Dec. 28, 2026 at 3:49 p.m. ET and WBBH at 11:21 '
                    'p.m. ET. Absence from Google News is a data point, not proof, and says nothing about why an outlet did not publish. No Targets. Just '
                    'Truth.',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
           {'label': 'DOCUMENTED',
            'text': 'Race or ethnicity: none of the sources cited state the race or ethnicity of the accused, so race is not stated here. No minor is named or '
                    'pictured. No home address is published. No photos are used.',
            'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'}],
 'developments': [{'date': '2024-11-25',
                   'text': 'REPORTED: Following a September 2024 ethics complaint by two fellow employees and an internal investigation, the City of Naples '
                           'terminates Stojisavljevic, and the city manager authorizes a criminal investigation. (WINK News; WBBH)',
                   'url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-fraud-auto-tool-work-naples/74805930'},
                  {'date': '2026-12-28',
                   'text': "REPORTED: Naples police announce Stojisavljevic's arrest on communications fraud, grand theft and two counts of criminal use of "
                           'personal identification information. (WINK News; WBBH)',
                   'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'}],
 'commentary': [{'label': 'WINK News (Dec. 28, 2026): Naples ex-city supervisor arrested in $405K fraud case',
                 'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html'},
                {'label': 'WBBH (Dec. 28, 2026): Former Naples stormwater supervisor arrested in $405K fraud case',
                 'url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-fraud-auto-tool-work-naples/74805930'}],
 'timeline': [],
 'contacts': [{'id': 'naples-fl-pd',
               'org': 'Naples Police Department (Naples, Florida)',
               'emails': [],
               'phones': [{'value': '239-213-3000',
                           'role': 'Police Department main line',
                           'source_url': 'https://www.naplesgov.com/police',
                           'checked': '2026-12-29'},
                          {'value': '239-213-4890', 'role': 'Records Division', 'source_url': 'https://www.naplesgov.com/police', 'checked': '2026-12-29'}],
               'urls': [{'label': 'Official Police Department page', 'url': 'https://www.naplesgov.com/police'}]},
              {'id': 'naples-fl-state-attorney',
               'org': 'Office of the State Attorney, Twentieth Judicial Circuit (Collier County, Florida)',
               'emails': [],
               'phones': [],
               'urls': [{'label': 'State Attorney offices', 'url': 'https://sao20.org/offices/'}]}],
 'action': {'text': 'Any person may lawfully request releasable public records from the City of Naples or the Naples Police Department under the Florida '
                    'Public Records Act (Fla. Stat. Ch. 119), subject to exemptions for active criminal investigations, or send a courteous inquiry to the '
                    "State Attorney's Office about the case status. The defendant is presumed innocent unless proven guilty. Never harass or threaten any "
                    'victim, witness, defendant, officer or attorney. Lawful civil action only. No Targets. Just Truth.',
            'links': [{'label': 'Naples Police Department', 'url': 'https://www.naplesgov.com/police'},
                      {'label': 'Office of the State Attorney, Twentieth Judicial Circuit', 'url': 'https://sao20.org/offices/'},
                      {'label': 'Florida Public Records Act, Chapter 119',
                       'url': 'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0119/0119.html'}]},
 'method': 'Day 0 = Dec. 28, 2026 (police announcement of the arrest and first local reports). All 32 tracked national outlets (34 domains) were checked Dec. '
           '29, 2026 morning via Google News RSS site: searches (0 errors); 0/32 found. Not found is a data point, not proof, and says nothing about why. '
           'Charged, not convicted. No photos used. No Targets. Just Truth.',
 'related': [],
 'clauses': ['preamble', 'am14']}
entry["timeline"] = [{'outlet_id': None,
  'outlet': 'WINK News (local TV)',
  'scope': 'local',
  'first': '2026-12-28T15:49:00-05:00',
  'title': 'Naples ex-city supervisor arrested in $405K fraud case',
  'url': 'https://www.winknews.com/news/collier/naples-ex-city-supervisor-arrested-in-405k-fraud-case/article_2e61b32c-4e0a-4b7f-98a7-e6d63d72b6e0.html',
  'days_after': 0,
  'how': 'article page publish timestamp (datePublished 2026-12-28T20:49:00Z / 3:49 p.m. ET)'},
 {'outlet_id': None,
  'outlet': 'WBBH (local TV)',
  'scope': 'local',
  'first': '2026-12-28T23:21:00-05:00',
  'title': 'Former Naples stormwater supervisor arrested in $405K fraud case',
  'url': 'https://www.gulfcoastnewsnow.com/article/florida-man-arrest-fraud-auto-tool-work-naples/74805930',
  'days_after': 0,
  'how': 'article page publish timestamp (datePublished 2026-12-29T04:21:00Z / 11:21 p.m. ET Dec. 28)'}] + nat_tl

existing = [i for i, c in enumerate(cs["cases"]) if c["id"] == entry["id"]]
if existing:
    cs["cases"][existing[0]] = entry
    print("UPDATED", entry["id"])
else:
    cs["cases"].append(entry)
    print("APPENDED", entry["id"])

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("Total cases:", len(cs["cases"]))
