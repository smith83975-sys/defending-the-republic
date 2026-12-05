"""Hand-verified contact values. Every value carries the official page it was read from.
Nothing here is guessed from a pattern. Checked 2026-12-04. Idempotent merge: apply_verified_contacts.py."""
CHECKED = "2026-12-04"
def e(v, role, url): return {"value": v, "role": role, "source_url": url}
def p(v, role, url): return {"value": v, "role": role, "source_url": url}

# ---- OUTLETS. Phones listed here REPLACE earlier machine-extracted phones (those mixed in subscription and classified lines).
# Emails listed here are ADDED to the verified emails already stored.
OUT_EMAILS = {
 "abc": [e("news.tips@abc.com","tips","https://abcnews.com/US/tip-share-abc-news/story?id=61304290")],
 "reuters": [e("tips@reuters.com","tips","https://www.reuters.com/investigates/special-report/usa-bodies-head/")],
 "nbc": [e("contact.nbcnews@nbcuni.com","feedback","https://www.nbcnews.com/information/nbc-news-info/contact-us-n1232521")],
 "pbs": [e("viewermail@newshour.org","feedback","https://www.pbs.org/newshour/about/contact-us")],
 "semafor": [e("newsroom@semafor.com","feedback","https://www.semafor.com/about")],
 "motherjones": [e("standards@cir.org","corrections","https://www.motherjones.com/about/editorial-standards-and-practices/")],
 "intercept": [e("press@theintercept.com","press","https://theintercept.com/about/")],
 "epoch": [e("inquiries@epochtimes.com","press","https://www.theepochtimes.com")],
 "bostonglobe": [e("feedback@boston.com","feedback","https://www.bostonglobe.com/about/")],
 "seattletimes": [e("corrections@seattletimes.com","corrections","https://www.seattletimes.com/help/"),
                  e("newstips@seattletimes.com","tips","https://www.seattletimes.com/help/")],
 "sdut": [e("local@sduniontribune.com","feedback","https://www.sandiegouniontribune.com/about/")],
 "propublica": [e("feedback@propublica.org","corrections","https://www.propublica.org/contact")],
 "newsweek": [e("feedback@newsweek.com","corrections","https://www.newsweek.com/corrections"),
              e("media.inquiries@newsweek.com","press","https://www.newsweek.com/contact")],
"nyt": [e("corrections@nytimes.com","corrections","https://help.nytimes.com/115003870867-Reader-Submissions/115014925288-Submit-a-Letter-to-The-Editor"),
         e("nytnews@nytimes.com","feedback","https://www.nytimes.com/2025/08/26/pageoneplus/corrections-aug-27-2025.html")],
 "nationalreview": [e("webmaster@nationalreview.com","feedback","https://helpcenter.nationalreview.com/hc/en-us/articles/53396636920212-How-do-I-contact-National-Review-by-email"),
                    e("letters@nationalreview.com","letters","https://helpcenter.nationalreview.com/hc/en-us/articles/53396636920212-How-do-I-contact-National-Review-by-email")],
 "cbs": [e("investigates@cbsnews.com","tips","https://help.cbsnews.com/s/article/How-can-I-suggest-a-story-to-CBS-News")],
 "msnow": [e("msnowinfo@ms.now","feedback","https://www.ms.now/information/msnow-info/contact-us-n1301857"),e("msnowpress@ms.now","press","https://www.ms.now/information/msnow-info/contact-us-n1301857")],
 "wsj": [e("wsjcontact@wsj.com","corrections","https://www.wsj.com/about-us"),e("wsj.ltrs@wsj.com","letters","https://www.wsj.com/about-us")],
 "politico": [e("contactpolitico@politico.com","corrections","https://www.politico.com/faq"),e("newsrelease@politico.com","press","https://www.politico.com/contact-us")],
 "thehill": [e("editor@thehill.com","tips","https://support.thehill.com/support/solutions/articles/39000015467-how-do-i-submit-a-correction-request-contact-a-reporter-editor-or-submit-a-news-tip-")],
 "axios": [e("news@axios.com","tips","https://help.axios.com/hc/en-us/articles/36222531657883-How-can-I-report-an-issue-with-an-Axios-article-or-content")],
 "atlantic": [e("letters@theatlantic.com","letters","https://cdn.theatlantic.com/media/magazine/pdfs/202609.pdf")],
 "bloomberg": [e("standards@bloomberg.net","corrections","https://www.bloomberg.com/help/question/submit-feedback-news-coverage/"),e("inquiry1@bloomberg.net","press","https://www.bloomberg.com/company/press-contacts/")],
 "forbes": [e("corrections@forbes.com","corrections","https://help.forbes.com/support/solutions/articles/73000602658-corrections"),e("PR@forbes.com","press","https://help.forbes.com/support/solutions/articles/73000602668-journalists-working-on-a-story-about-forbes-")],
 "dailywire": [e("press@dailywire.com","press","https://www.dailywire.com/legal")],
 "cnbc": [e("CNBCtipline@versantmedia.com","tips","https://www.cnbc.com/news-tips/")],
 "salon": [e("readermail@salon.com","corrections","https://www.salon.com/about/contact")],
 "startribune": [e("corrections@startribune.com","corrections","https://www.startribunecompany.com/contact-us/")],
}
OUT_PHONES = {
 "wsj": [p("888-762-5450","corrections line","https://www.wsj.com/about-us")],
 "politico": [p("703-647-7999","main (Arlington, VA)","https://www.politico.com/contact-us")],
 "atlantic": [p("202-266-6000","main / general inquiries","https://support.theatlantic.com/hc/en-us/articles/360011517854-How-to-contact-The-Atlantic-about-print-magazine-delivery-and-subscriptions")],
 "forbes": [p("212-620-1887","press / media inquiries","https://help.forbes.com/support/solutions/articles/73000602668-journalists-working-on-a-story-about-forbes-")],
 "cnbc": [p("201-735-2622","main (Englewood Cliffs, NJ)","https://www.cnbc.com/about/")],
 "newsmax": [p("561-686-1165","company HQ (Boca Raton, FL, SEC filing)","https://www.sec.gov/Archives/edgar/data/2026478/000121390025018833/ea0232205-1aa1_newsmax.htm")],
 "startribune": [p("612-673-4414","general news","https://www.startribunecompany.com/contact-us/")],
 "washtimes": [p("202-636-3000","main","https://www.washingtontimes.com/contact-us/")],
 "wapo": [p("800-477-4679","reader help line (not the newsroom)","https://helpcenter.washingtonpost.com/hc/en-us/sections/207384087-Contact-the-Newsroom")],
 "msnow": [],
 "latimes": [p("213-237-5000","main","https://www.latimes.com/about")],
 "motherjones": [p("415-321-1700","main office","https://www.motherjones.com/contact/")],
 "nationalreview": [p("212-679-7330","New York editorial office","https://www.nationalreview.com/masthead")],
 "bi": [p("646-376-6000","main","https://www.businessinsider.com/contact")],
 "abc": [p("212-456-2828","tips","https://abcnews.com/US/tip-share-abc-news/story?id=61304290")],
 "nbc": [p("212-413-6142","press","https://www.nbcnews.com/information/nbc-news-info/contact-us-n1232521")],
 "fox": [p("888-369-4762","viewer line","https://www.foxnews.com/contact")],
 "nypost": [p("212-930-8288","tips","https://nypost.com/contact/"),p("646-357-3838","online editorial","https://nypost.com/contact/")],
 "newsweek": [p("646-867-7100","newsroom","https://www.newsweek.com/contact")],
 "csm": [p("617-450-2300","editorial feedback","https://www.csmonitor.com/About/Contact")],
 "propublica": [p("212-514-5250","main","https://www.propublica.org/contact"),p("917-512-0201","tips (Signal / call)","https://www.propublica.org/tips/")],
 "epoch": [p("929-206-4742","tips (Signal)","https://www.theepochtimes.com/tips")],
 "bostonglobe": [p("617-929-3100","tips / newsroom","https://www.bostonglobe.com/contact/?p1=BGMenu_Sections")],
 "seattletimes": [p("206-464-2204","metro desk","https://www.seattletimes.com/newsroom-staff/"),p("206-464-2558","newsroom producers","https://www.seattletimes.com/newsroom-staff/")],
 "denverpost": [p("303-954-1010","switchboard","https://www.denverpost.com/contact-us/"),p("800-336-7678","toll-free","https://www.denverpost.com/contact-us/")],
 "orlandosentinel": [p("407-420-5000","general newsroom","https://www.orlandosentinel.com/contact-us/")],
 "baltsun": [p("410-332-6100","news tips","https://www.baltimoresun.com/contact/")],
 "sdut": [p("619-293-1211","newsroom","https://www.sandiegouniontribune.com/about/"),p("619-293-1525","readers' rep (corrections)","https://www.sandiegouniontribune.com/contact-newsroom/"),p("619-299-3131","main office","https://www.sandiegouniontribune.com/about/")],
 "pbs": [p("703-998-2170","NewsHour (WETA)","https://www.pbs.org/about/about-pbs/contact-information/pbs-program-contacts/")],
}
# Outlets whose official page publishes only a web form for the newsroom (shown as "Web form only")
FORM_ONLY_NOTE = "No newsroom email is published on the outlet's official pages; use its form."

# ---- OWNER COMPANIES (cards). Phone = HQ number from the SEC EDGAR filer record or the company's official site.
CARD_ADD = {
 "co-nexstar": {"email":"communications@nexstar.tv","email_source":"https://www.nexstar.tv/contact/"},
 "co-disney": {"press_email":"TWDC.pressinquiries@Disney.com","press_source":"https://thewaltdisneycompany.com/contact-us/"},
 "rep-luna": {}, "rep-comer": {},
}
# ---- AGENCIES (replace machine-extracted values)
A = {
 "tx-dps": dict(
   emails=[e("media@dps.texas.gov","media","https://www.dps.texas.gov/news/press-releases")],
   phones=[p("(512) 424-2080","media","https://www.dps.texas.gov/news/press-releases"),p("(512) 424-2000","headquarters","https://www.dps.texas.gov/section/media-and-communications-office/contact-us")]),
 "austin-pd": dict(
   emails=[e("police3@austintexas.gov","public information office","https://www.austintexas.gov/police/public-information-office")],
   phones=[p("512-974-5017","public information office","https://www.austintexas.gov/police/news/austin-police-ask-community-help-addressing-vehicle-burglaries-east-austin")]),
 "saugus-pd": dict(emails=[],
   phones=[p("781-941-1199","police business / non-emergency","https://sauguspd.com/contact-us/"),p("781-231-4037","anonymous tip line","https://sauguspd.com/")]),
 "jpso": dict(
   emails=[e("pio2@jpso.com","public information office","https://jpso.com/m/directory")],
   phones=[p("504-363-5641","public information office","https://jpso.com/m/directory"),p("504-363-5500","administrative","https://www.jpso.com/304/Addresses-Emails")]),
 "lsp": dict(emails=[],
   phones=[p("225-925-6202","public affairs","https://lsp.org/about/leadershipsections/superintendent/strategic-support/public-affairs-section/public-affairs-staff/"),p("225-925-6006","headquarters","https://lsp.org/about/contact-info/")]),
 "pasco-so": dict(
   emails=[e("pio@pascosheriff.org","public information office","https://news.pascosheriff.com/contact-us/")],
   phones=[p("727-847-5878","non-emergency","https://pascosheriff.com/contact/"),p("1-800-706-2488","crime tips line","https://pascosheriff.com/contact/")]),
 "lasd": dict(
   emails=[e("SHBNewsroom@lasd.org","sheriff's information bureau (newsroom)","http://shq.lasdnews.net/content/uoa/SDM/SDMCalling911.pdf")],
   phones=[p("213-229-1700","sheriff's information bureau (newsroom)","http://shq.lasdnews.net/content/uoa/SDM/SDMCalling911.pdf")]),
 "sfpd": dict(
   emails=[e("sfpdmediarelations@sfgov.org","media relations","https://www.sanfranciscopolice.org/media-relations-unit")],
   phones=[p("1-415-837-7395","media relations","https://www.sanfranciscopolice.org/media-relations-unit"),p("1-415-553-0123","non-emergency","https://www.sanfranciscopolice.org/strategic-communications")]),
 "fbi-ucr": dict(
   emails=[e("ucr@fbi.gov","UCR program","https://ucr.fbi.gov/ucr-program-contacts")],
   phones=[p("304-625-4830","UCR program (CJIS)","https://ucr.fbi.gov/ucr-program-contacts")]),
 "ag-tx": dict(
   emails=[e("communications@oag.texas.gov","press","https://www.texasattorneygeneral.gov/newsroom")],
   phones=[p("512-463-2050","press office","https://www.txdirectory.com/online/abc/detail.php?id=67"),p("512-463-2100","main switchboard","https://www.texasattorneygeneral.gov/contact-us"),p("877-673-6839","open government hotline","https://www.txdirectory.com/online/abc/detail.php?id=67")]),
 "ag-ma": dict(
   emails=[e("agorecordsaccessofficer@mass.gov","records access officer","https://www.mass.gov/how-to/submit-a-public-records-request-with-the-attorney-generals-office")],
   phones=[p("617-727-2543","press office","https://www.mass.gov/news/ag-campbell-secures-16-million-for-massachusetts-in-multi-state-settlement-with-pharmaceutical-company"),p("617-727-2200","main / records","https://www.mass.gov/how-to/submit-a-public-records-request-with-the-attorney-generals-office")]),
 "ag-la": dict(
   emails=[e("constituentservices@ag.louisiana.gov","constituent services","https://ag.louisiana.gov/Contact"),e("publicrecords@ag.louisiana.gov","public records","https://ag.louisiana.gov/")],
   phones=[p("225-326-6079","main","https://ag.louisiana.gov/Contact"),p("877-297-0995","communications","https://ag.louisiana.gov/Division/Communications")]),
 "ag-fl": dict(
   emails=[e("Press@MyFloridaLegal.com","communications","https://www.myfloridalegal.com/newsrelease/attorney-general-james-uthmeier-stands-federal-immigration-enforcement-officers")],
   phones=[p("850-245-0150","communications","https://www.myfloridalegal.com/newsrelease/attorney-general-james-uthmeier-stands-federal-immigration-enforcement-officers")]),
 "ag-ca": dict(
   emails=[e("agpressoffice@doj.ca.gov","press office","https://oag.ca.gov/news/press-releases/attorney-general-bonta-california-department-justice-public-safety-job-number")],
   phones=[p("916-210-6000","press office","https://oag.ca.gov/news/press-releases/attorney-general-bonta-california-department-justice-public-safety-job-number")]),
}
# New agencies used by case pages
NEWA = [
 dict(id="cmpd", name="Charlotte-Mecklenburg Police Department", jurisdiction="Charlotte, NC",
      emails=[e("CMPDPIO@cmpd.org","public information office","https://www.charlottenc.gov/cmpd/Our-Organization")],
      phones=[p("704-336-7600","headquarters","https://www.charlottenc.gov/cmpd/Our-Organization")],
      pages=[{"role":"homepage","url":"https://www.charlottenc.gov/cmpd"}]),
 dict(id="meck-da", name="Mecklenburg County District Attorney's Office (NC Prosecutorial District 26)", jurisdiction="Mecklenburg County, NC",
      emails=[], phones=[p("704-686-0700","main","https://charmeckda.com/")], pages=[{"role":"homepage","url":"https://charmeckda.com/"}]),
 dict(id="cats", name="Charlotte Area Transit System (CATS)", jurisdiction="Charlotte, NC",
      emails=[e("telltransit@charlottenc.gov","customer service","https://www.charlottenc.gov/CATS/Get-to-Know-CATS")],
      phones=[p("704-336-7433","customer service call center","https://www.charlottenc.gov/CATS/Get-to-Know-CATS/Customer-Service")],
      pages=[{"role":"homepage","url":"https://www.charlottenc.gov/CATS"}]),
 dict(id="usao-wdnc", name="U.S. Attorney's Office, Western District of North Carolina", jurisdiction="Federal, W.D.N.C.",
      emails=[], phones=[p("704-344-6222","Charlotte main","https://www.justice.gov/usao-wdnc/contact-us"),p("828-271-4661","Asheville main","https://www.justice.gov/usao-wdnc/contact-us")],
      pages=[{"role":"public affairs form","url":"https://www.justice.gov/usao-wdnc/contact-us"}]),
 dict(id="nypd-dcpi", name="NYPD, Deputy Commissioner, Public Information (DCPI)", jurisdiction="New York, NY",
      emails=[e("dcpi@nypd.org","media","https://www.nyc.gov/site/nypd/bureaus/administrative/public-information.page")],
      phones=[p("646-610-6700","media","https://www.nyc.gov/site/nypd/bureaus/administrative/public-information.page"),p("646-610-5000","general","https://www.nyc.gov/site/nypd/about/about-nypd/contact-us.page")],
      pages=[{"role":"homepage","url":"https://www.nyc.gov/site/nypd/bureaus/administrative/public-information.page"}]),
 dict(id="bk-da", name="Brooklyn District Attorney's Office", jurisdiction="Brooklyn, NY",
      emails=[e("PressOffice@brooklynda.org","media","https://www.brooklynda.org/socialmedia/"),e("DAAction@brooklynda.org","action center","https://www.brooklynda.org/das-action-center/")],
      phones=[p("718-250-2300","media","https://www.brooklynda.org/newsroom/"),p("718-250-2340","action center","https://www.brooklynda.org/newsroom/")],
      pages=[{"role":"homepage","url":"https://www.brooklynda.org/"}]),
 dict(id="mta", name="MTA Media Relations", jurisdiction="New York, NY",
      emails=[], phones=[p("212-878-7440","media relations (24/7)","https://www.mta.info/agency/media-relations")],
      pages=[{"role":"contact form","url":"https://www.mta.info/contact-us"}]),
]
# ---- CARDS (non-company): phones/emails already verified, plus CIA is mail/form only
