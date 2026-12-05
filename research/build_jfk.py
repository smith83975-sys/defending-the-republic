# Builds jfk_items.json (source of truth for jfk_deep.md item sections)
import json
R={"title":"House Oversight Task Force staff report, 'What We Know Now' (Nov 30, 2026, PDF)","url":"https://oversight.house.gov/wp-content/uploads/2026/11/Task-Force-JFK-Report.pdf"}
PR={"title":"House Oversight press release on the report (Nov 30, 2026)","url":"https://oversight.house.gov/release/task-force-on-the-declassification-of-federal-secrets-releases-report-on-status-of-jfk-assassination-files/"}
GUARD={"title":"The Guardian: CIA accused of decades-long cover-up (Nov 30, 2026)","url":"https://www.theguardian.com/us-news/2026/nov/30/jfk-cia-lee-harvey-oswald-cover-up-report"}
CBS={"title":"CBS News: House panel recommends Congress rebuke CIA (Dec 1, 2026)","url":"https://www.cbsnews.com/news/jfk-files-report-house-task-force-congress-cia/"}
SPY={"title":"Michael Isikoff, SpyTalk: 'Why the New JFK Assassination Report is Shot Full of Holes' (Dec 2, 2026)","url":"https://www.spytalk.co/p/why-the-new-jfk-assassination-report"}
MAYH={"title":"House Task Force hearing page, May 20, 2025 (witness testimony)","url":"https://oversight.house.gov/hearing/the-jfk-files-assessing-over-60-years-of-the-federal-governments-obstruction-obfuscation-and-deception/"}
MAYT={"title":"Official transcript, May 20, 2025 hearing (Serial No. 119-27, PDF)","url":"https://www.congress.gov/119/chrg/CHRG-119hhrg60449/CHRG-119hhrg60449.pdf"}
NN={"title":"NewsNation: Witnesses accuse CIA of obstructing JFK investigations (May 20, 2025)","url":"https://www.newsnationnow.com/politics/kennedy-assassination-hearing-may-20/"}
NARA={"title":"National Archives: JFK Assassination Records, 2025 Documents Release page","url":"https://www.archives.gov/research/jfk/release-2025"}
LEVER={"title":"The Lever: What the New JFK Files Reveal, According to Jefferson Morley (Dec 2026)","url":"https://www.levernews.com/cia-jfk-oswald-jefferson-morley/"}
WC={"title":"Warren Commission Report (National Archives)","url":"https://www.archives.gov/research/jfk/warren-commission-report"}

items=[]
def add(**k): items.append(k)

add(id="cia-oswald-file-180-pages",
 title="The CIA's 'unknown quantity' claim is refuted: 180+ pages on Oswald before Nov. 22",
 label="DOCUMENTED",
 summary="Files fully declassified in 2023 and 2025 show the CIA held at least 180 pages of reporting on Oswald in the four years before the assassination, and more than 20 CIA employees wrote or signed for reports on him. The House task force calls the 'unknown quantity' portrayal a 'cover story' that concealed the Agency's longstanding interest. Jefferson Morley's later count, using a different method, puts the file at 194 pages.",
 what_official_account_said="In 1964 the CIA told the Warren Commission it had 'very little information' on Oswald; the 1967 CIA Dispatch 1035-960 called him 'an unknown quantity to any intelligence service.'",
 what_record_shows="State Dept. sent CIA 12 reports (28 pp.), FBI 11 reports (111 pp.), ONI and INS 8 pp.; the CIA itself generated 11 documents (33 pp.) that the Commission was not told about. Counterintelligence chief Angleton had Oswald under mail surveillance.",
 counterpoint="The same report states the records do not show CIA foreknowledge of the plot or operational involvement in the assassination itself. Critics including Michael Isikoff (SpyTalk) and Gerald Posner call the report 'overhyped.' Page counts differ by method (180, 181, 194).",
 whats_new="Full pre-assassination Oswald file declassified (2023) and the House report quantifies it for the first time in an official document (Nov 30, 2026).",
 date="2026-11-30",
 primary_document=R["url"],
 sources=[R,PR,GUARD,{"title":"JFK Facts (Morley): The CIA Compiled a 194-Page Dossier on Oswald Before JFK Was Killed","url":"https://jfkfacts.substack.com/p/updated-the-cia-compiled-a-194-page"},SPY],
 related_topics=["CIA","Oswald","2026 House report","cover-up"])

add(id="helms-mccone-minimal-1964",
 title="Helms told the Warren Commission CIA knowledge of Oswald was 'probably minimal'",
 label="DOCUMENTED",
 summary="In May 1964 CIA Director McCone said the Agency had 'very little information' on Oswald and deputy director Richard Helms called it 'probably minimal,' adding the CIA was 'not informed step by step.' The released files show the CIA was told of Oswald's defection the same day in October 1959 and notified at each later step, through Mexico City and his return to Dallas. The House report lists Helms among three senior officers who gave false or misleading accounts.",
 what_official_account_said="CIA's sworn executive-session testimony to the Warren Commission (May 1964): information on Oswald was 'minimal.'",
 what_record_shows="State told CIA of the defection the same day (Oct 1959); FBI reports reached CIA in 1960 and 1962; Efron's counterintelligence staff knew within 10 days of Oswald's June 1962 return; CIA learned of his Mexico City embassy visit within a week (Oct 1963).",
 counterpoint="The report does not allege Helms knew of a plot; its finding is that he misled investigators about the CIA's pre-assassination knowledge.",
 whats_new="House task force side-by-side of Helms's 1964 testimony against the now-declassified file (Nov 30, 2026).",
 date="2026-11-30", primary_document=R["url"], sources=[R,CBS],
 related_topics=["CIA","Helms","Warren Commission testimony","false statements"])

add(id="angleton-hsca-testimony-2023",
 title="Angleton's 1978 sworn denial, unredacted in 2023, is contradicted by the mail-intercept program",
 label="DOCUMENTED",
 summary="Asked by HSCA counsel in 1978 whether Oswald was 'ever the subject of any CIA project,' counterintelligence chief James Angleton said 'No,' then acknowledged knowing Reuben Efron ran mail intercept. The exchange stayed redacted for 45 years until April 2023. Records show Angleton put Oswald on the illegal HTLINGUAL mail-opening watch list within days of his 1959 defection, and Efron's name stayed redacted until 2023 even though he died in 1993.",
 what_official_account_said="Angleton to the HSCA (Oct 1978): Oswald was not the subject of any CIA project.",
 what_record_shows="Oswald was on the HTLINGUAL watch list from Nov 1959; at least six letters to him and an unknown number from him were intercepted through May 1962; Efron passed a memo and intercepted letter in June 1962 to the officer controlling Oswald's file.",
 counterpoint="Angleton died in 1987 and never answered the point. The Church Committee had already exposed HTLINGUAL in 1975-76; what is new is the proof that Oswald was a target and that Angleton's answer was not truthful.",
 whats_new="Angleton's full HSCA testimony declassified April 2023; Efron's name released 2023; analyzed in the Nov 2026 report.",
 date="2023-04", primary_document=R["url"], sources=[R,{"title":"Jefferson Morley on X: Angleton's 1978 testimony (Dec 2, 2026) [lead]","url":"https://x.com/jeffersonmorley/status/2128131069253747028"}],
 related_topics=["CIA","Angleton","HTLINGUAL","HSCA"])

add(id="jane-roman-nov-1963",
 title="One week before Dallas, Angleton's top aide signed for FBI reports placing Oswald near Dallas",
 label="DOCUMENTED",
 summary="Routing slips declassified in recent years show Jane Roman, liaison officer to Angleton, initialed two FBI reports on Oswald on Nov 14 and 15, 1963; both noted he was living in the Dallas area. Six weeks before the assassination, six senior officers signed a top-secret Oct 10, 1963 cable describing Oswald's Soviet stay as having a 'maturing effect' on him, a cable not fully declassified until 2017. None of those officials were questioned about it by investigators.",
 what_official_account_said="The Warren Commission was not told of senior CIA attention to Oswald in fall 1963.",
 what_record_shows="Signed routing slips (Nov 14-15, 1963) and the Oct 10, 1963 cable (DIR 74830) signed by Karamessines, Hood, Roman and others.",
 counterpoint="Signing for routine FBI reports does not show anyone anticipated violence; the report draws no conclusion of foreknowledge.",
 whats_new="Routing slips and full cable text released 2017-2025; compiled in the Nov 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R,{"title":"Jefferson Morley on X: names of 21 CIA officials who handled Oswald reports (Dec 3, 2026) [lead]","url":"https://x.com/jeffersonmorley/status/2128638684375265746"}],
 related_topics=["CIA","Angleton","Mexico City","Oswald"])

add(id="joannides-howard-gebler-2025",
 title="CIA's 1998 denial about 'Howard' collapses: Joannides personnel file released July 2025",
 label="DOCUMENTED",
 summary="On July 3, 2025, at Rep. Luna's request, the CIA released dozens of documents from officer George Joannides' file, including a Jan 17, 1963 memo assigning him the alias 'Howard Gebler' and a fake D.C. driver's permit. In 1998 the CIA told the Review Board it had no information on any officer called 'Howard,' doubted he existed, and said it had cut ties with the Cuban student group (DRE) before 1963. Joannides ran the DRE in 1963 and in 1978 served as CIA liaison to the HSCA without disclosing that role.",
 what_official_account_said="CIA to the ARRB (1998): no information on 'Howard'; relationship with the DRE ended before 1963.",
 what_record_shows="Alias 'Howard Gebler' assigned Jan 1963; Joannides funded and guided the DRE (AMSPELL) through 1963; he was recalled from retirement in 1978 to be the CIA's HSCA liaison.",
 counterpoint="The House report: 'The evidence does not establish that Joannides or the CIA knew in advance of a plot... It does not establish that Joannides or anyone else at the Agency participated in planning the assassination.' A CIA spokesperson said the agency 'has fully complied.'",
 whats_new="Released July 3, 2025; the House report (Nov 2026) says it confirms what CIA denied in 1998.",
 date="2025-07-03", primary_document="https://www.archives.gov/files/research/jfk/releases/2025/0318/104-10304-10000.pdf",
 sources=[{"title":"Axios: CIA admits shadowy officer monitored Oswald (July 5, 2025)","url":"https://www.axios.com/2025/07/05/cia-agent-oswald-kennedy-assassination"},{"title":"Washington Post: The CIA reveals more of its connections to Oswald (July 14, 2025)","url":"https://www.washingtonpost.com/national-security/2025/07/14/cia-oswald-jfk-assassination-joannides/"},{"title":"jfkarc.info: A new CIA doc release (analysis of the Joannides documents)","url":"http://jfkarc.info/2025/07/16/joannides_01/"},{"title":"Joannides fitness report, 2025 release (RIF 104-10304-10000, PDF)","url":"https://www.archives.gov/files/research/jfk/releases/2025/0318/104-10304-10000.pdf"},R],
 related_topics=["CIA","Joannides","DRE","HSCA","ARRB"])

add(id="dre-first-day-coverage",
 title="A CIA-funded exile group generated the first-day news coverage tying Oswald to Castro",
 label="DOCUMENTED",
 summary="The DRE, whose leaders were paid CIA agents run by Joannides, scuffled with Oswald in New Orleans on Aug 9, 1963, debated him on local radio and TV, and, hours after the assassination, publicized his pro-Castro activity to reporters. The House report concludes 'the CIA covered up the actions of an undercover CIA officer whose Cuban agents shaped the first day news coverage of Kennedy's assassination.' The Warren Commission was never told of the CIA relationship.",
 what_official_account_said="The Warren Commission treated the DRE encounters as ordinary street politics and was not told of CIA funding.",
 what_record_shows="CIA funding and direction of the DRE under program AMSPELL through 1963, confirmed by the 2025 Joannides file.",
 counterpoint="Media exploitation of Oswald's politics after the fact is not evidence of who planned the crime; the report explicitly separates the two.",
 whats_new="Confirmed by the July 2025 file; stated as a finding in the Nov 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R,{"title":"Axios (July 5, 2025)","url":"https://www.axios.com/2025/07/05/cia-agent-oswald-kennedy-assassination"},CBS],
 related_topics=["CIA","media","DRE","propaganda"])

add(id="amsanta-fpcc-penetration",
 title="AMSANTA: Angleton and Hoover ran an informant inside Oswald's pro-Castro committee",
 label="DOCUMENTED",
 summary="Two AMSANTA files (409 pages), released by the CIA in late 2025, describe 'a world-wide program to send controlled CP and front penetrations on missions to Cuba.' Per the House report, the files show CIA counterintelligence and the FBI ran a penetration agent inside the Fair Play for Cuba Committee who intercepted Oswald's correspondence with the FPCC, and who briefed a CIA officer in August 1963, the same month Oswald went public with FPCC activity. Seventeen pages remain fully redacted.",
 what_official_account_said="The Warren Commission was told nothing about a joint CIA-FBI operation inside the FPCC.",
 what_record_shows="1963 AMSANTA documents (declassified 2025) and a July 10, 1963 memo on briefing an FBI informant going to Cuba.",
 counterpoint="The program was initiated by the FBI as part of its targeting of the FPCC as a subversive group (Mary Ferrell Foundation cryptonym entry); intercepting FPCC mail is not evidence of involvement in the assassination.",
 whats_new="AMSANTA files posted by CIA around early December 2025; obtained by the task force; 17 pages still blacked out.",
 date="2025-12", primary_document="https://www.archives.gov/files/research/jfk/releases/2018/104-10308-10163.pdf",
 sources=[R,{"title":"Mary Ferrell Foundation cryptonym database: AMSANTA","url":"https://www.maryferrell.org/php/cryptdb.php?id=AMSANTA"},{"title":"JFK Facts (Morley): The Gift of AMSANTA (Apr 17, 2026)","url":"https://jfkfacts.substack.com/p/the-gift-of-amsanta"},{"title":"CIA memo, 'Requirements Briefing to FBI Informant Going to Cuba' (July 1963, PDF)","url":"https://www.archives.gov/files/research/jfk/releases/2018/104-10308-10163.pdf"}],
 related_topics=["CIA","FBI","FPCC","Oswald","surveillance"])

add(id="tunheim-we-were-misled",
 title="Former Review Board chair under oath: 'Clearly, we were misled'",
 label="DOCUMENTED",
 summary="Judge John Tunheim, who chaired the Assassination Records Review Board (1994-98), testified on May 20, 2025 that on Joannides 'clearly, we were misled' and that the CIA 'never [gave us] much of what we specifically asked for.' He said that by 2017 probably no more than 1,500 Board redactions remained. It is sworn testimony from the official who ran the disclosure effort.",
 what_official_account_said="CIA assured the ARRB it had complied fully with the JFK Records Act.",
 what_record_shows="Tunheim's sworn testimony (May 20, 2025), quoted in the Nov 2026 report.",
 counterpoint="Tunheim also said the CIA 'was cooperative and processed many documents with us.'",
 whats_new="First sworn congressional testimony by the ARRB chair on CIA deception (May 2025).",
 date="2025-05-20", primary_document=MAYT["url"], sources=[MAYT,MAYH,R],
 related_topics=["ARRB","CIA","Joannides","testimony"])

add(id="hardway-hsca-obstruction",
 title="Ex-HSCA investigator: a CIA operation obstructed Congress's 1978 probe",
 label="REPORTED",
 summary="Dan Hardway, who investigated the CIA for the House Select Committee on Assassinations, testified May 20, 2025 that he was 'a witness' to 'a CIA covert operation, directed against the [House] Select Committee... illegal and a violation of the CIA's charter.' He described Joannides slowing file access, giving incomplete records and refusing to honor the CIA-HSCA agreement. The concealment of Joannides' role is documented; the characterization as a covert operation is Hardway's sworn account.",
 what_official_account_said="The CIA said it cooperated with the HSCA.",
 what_record_shows="Sworn testimony; the HSCA 'Lopez/Hardway Report' on Mexico City was 99% declassified by the ARRB.",
 counterpoint="The CIA has not conceded an operation against the HSCA; this rests on Hardway's first-hand account plus the documented Joannides concealment.",
 whats_new="Sworn testimony to Congress, May 20, 2025.",
 date="2025-05-20", primary_document=MAYT["url"], sources=[MAYT,MAYH,NN,R],
 related_topics=["HSCA","CIA","Joannides","obstruction"])

add(id="pearcy-missing-ig-report",
 title="Historian says a 1978 CIA Inspector General report shows intent to deceive Congress; CIA says it can't find it",
 label="UNPROVEN/ALLEGED",
 summary="Thomas Pearcy, a former State Dept/CIA joint historian, told the task force he read a 40-50 page 1978 CIA Inspector General report in 2009 that detailed photo surveillance in Mexico City involving Oswald and a scheme to keep HSCA chief counsel G. Robert Blakey from learning its full extent. 'The document exists,' he said. The CIA said it could not locate it, and Pearcy was denied access to a classified terminal to retrieve it.",
 what_official_account_said="The CIA says no such document can be located.",
 what_record_shows="Pearcy's account to the Committee (Appendix C of the report); the document itself has not been produced.",
 counterpoint="Unverified until the document is found; it rests on one former official's recollection of a classified record.",
 whats_new="Disclosed in the Nov 30, 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["CIA","Mexico City","HSCA","missing records"])

add(id="withheld-records-2026",
 title="What the CIA and others still would not hand over in 2026",
 label="DOCUMENTED",
 summary="The task force says the CIA did not produce: 1963 travel records for William K. Harvey (nor answer about a fake FAA credential issued to him in August 1963); the internal history of its Miami station sought since the 1990s; or unredacted text of a 2013 CIA article on Director McCone that includes an unidentified CIA officer sent to Parkland Hospital. CIA said that article is 'not covered' by the Act. The report also demands declassification of the 12-volume Cleveland Cram study of Angleton's tenure.",
 what_official_account_said="CIA says it has fully complied with EO 14176.",
 what_record_shows="Appendix C and Recommendation 3 of the Nov 2026 report list each request and response.",
 counterpoint="Withheld records are not evidence of their contents; CIA's position is that the McCone article is outside the Act.",
 whats_new="Listed Nov 30, 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R,CBS],
 related_topics=["CIA","secrecy","William Harvey","Parkland"])

add(id="church-committee-boxes-sealed",
 title="450 boxes of Church Committee files are still sealed, even from Congress",
 label="DOCUMENTED",
 summary="In 1995 the Senate Intelligence Committee inventoried 450 boxes of Church Committee records but sent only 40 to the Archives. The House report says that as of 2026 all 450 boxes remain inaccessible to the public and to members of Congress. Transcripts of 42 witnesses who testified to the Church Committee about the assassination have never been released; Senate staff are now discussing a declassification review.",
 what_official_account_said="Congress said in 1992 that all legislative assassination records were to be public by Oct 26, 2017.",
 what_record_shows="Report Chapter 6 and Appendix A; Senate Resolution 400 (1976) keeps the files under committee rules.",
 counterpoint="Senate staff say they are working with NARA on a systematic review; contents are unknown.",
 whats_new="Status documented Nov 30, 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["Church Committee","Senate","secrecy"])

add(id="nara-fdn-noncompliance",
 title="Report: zero compliance with Review Board release dates; 300,000+ ARRB working files missing",
 label="DOCUMENTED",
 summary="The task force compared about 1,000 Review Board Final Determination Notices found at College Park with the records' release status and says it 'appears to indicate zero percent' compliance with the release dates the Board set. It also says NARA could not produce any of the 300,000+ ARRB working-file folders the law requires it to keep, and recommends a GAO audit. It says the Archivist cannot certify the collection complete.",
 what_official_account_said="NARA has said the collection is substantially released.",
 what_record_shows="Report Chapter 6 and Recommendations 4, 5 and 7.",
 counterpoint="In Feb 2026 a federal judge ruled for NARA in Mary Ferrell Foundation v. NARA, finding the legislative-records claim largely moot and that plaintiffs had not shown NARA lacked a uniform directory.",
 whats_new="First congressional audit-style finding on FDN compliance (Nov 30, 2026).",
 date="2026-11-30", primary_document=R["url"], sources=[R,{"title":"Mary Ferrell Foundation v. NARA, order of Feb 13, 2026 (Justia)","url":"https://law.justia.com/cases/federal/district-courts/california/candce/3:2022cv06176/402097/164/"}],
 related_topics=["National Archives","ARRB","JFK Records Act"])

add(id="secret-service-records-pulped",
 title="Court confirms the Secret Service's destroyed 1963 trip records were 'pulped' and can't be recovered",
 label="DOCUMENTED",
 summary="The ARRB Final Report recorded that in January 1995 the Secret Service destroyed presidential protection survey reports for some of Kennedy's fall 1963 trips after the JFK Records Act required their preservation. In the Mary Ferrell Foundation lawsuit, the government submitted a sworn declaration that the records were 'irrevocably pulped.' On Feb 13, 2026 Chief Judge Richard Seeborg dismissed the claim seeking their recovery as futile.",
 what_official_account_said="Records related to the assassination were to be preserved and disclosed under the 1992 Act.",
 what_record_shows="ARRB Final Report p. 149; court order of Feb 13, 2026.",
 counterpoint="The ARRB described them as survey reports for 'some of President Kennedy's trips in the fall of 1963'; the court ruled only on whether they could be recovered, not on why they were destroyed.",
 whats_new="Feb 2026 ruling is the first court finding that the records are permanently gone.",
 date="2026-02-13", primary_document="https://cases.justia.com/federal/district-courts/california/candce/3:2022cv06176/402097/164/0.pdf?ts=1771444114",
 sources=[{"title":"Order, Mary Ferrell Foundation v. NARA, Feb 13, 2026 (PDF)","url":"https://cases.justia.com/federal/district-courts/california/candce/3:2022cv06176/402097/164/0.pdf?ts=1771444114"},{"title":"ARRB Final Report, Chapter 8 (PDF)","url":"https://www.archives.gov/files/research/jfk/review-board/report/chapter-08.pdf"},{"title":"Bloomberg Law: JFK records lawsuit mooted by Trump's file release","url":"https://news.bloomberglaw.com/litigation/jfk-assassination-records-lawsuit-mooted-by-trumps-file-release"}],
 related_topics=["Secret Service","destroyed records","FOIA litigation","Mary Ferrell Foundation"])

add(id="cia-1992-sequestered-plan",
 title="1992 CIA memo: keep the Oswald and Mexico City files under CIA control, avoid historians",
 label="DOCUMENTED",
 summary="A Feb 10, 1992 memo by CIA History Staff chief Kenneth McDonald, cited in the House report, proposed moving the 64-box 'CIA-HSCA Sequestered Collection,' which included Mexico City station files and Oswald's 201 file, to Archives vaults under continued CIA classification. He warned against 'inviting a panel of historians into CIA to examine and report on this (sequestered) collection.' The JFK Records Act, passed eight months later, overrode the plan.",
 what_official_account_said="CIA publicly committed to 'full cooperation' with Congress in 1992.",
 what_record_shows="Internal CIA memoranda of Feb 10, 1992 (report Chapter 6).",
 counterpoint="The plan was never implemented; the ARRB later reviewed the collection, though it says it lacked time to review every document.",
 whats_new="Cited in the Nov 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["CIA","secrecy","Mexico City","JFK Records Act"])

add(id="schlesinger-memo-2025",
 title="Fully released 1961 memo: CIA officers filled about half of U.S. embassy political posts",
 label="DOCUMENTED",
 summary="Arthur Schlesinger Jr.'s June 1961 memo to President Kennedy, released in full on March 18, 2025, said '47 percent of the political officers' in U.S. embassies were CIA under cover, including 123 at the Paris embassy and 11 of 13 in Chile, and about 3,700 CIA personnel under official cover abroad. The CIA had blocked publication of these details from 1961 until 2025. It documents the scale of CIA power Kennedy confronted after the Bay of Pigs.",
 what_official_account_said="The Warren Commission did not address the CIA's institutional power or Kennedy's conflict with it.",
 what_record_shows="Schlesinger, 'CIA Reorganization,' June 10, 1961 (RIF 157-10002-10056).",
 counterpoint="The memo is about CIA reform, not the assassination; historian Alexis Coe testified the 2025 files had 'no hidden truths' about Dallas.",
 whats_new="First full release March 18, 2025.",
 date="2025-03-18", primary_document="https://nsarchive.gwu.edu/document/32910-1-arthur-schlesinger-jr-president-kennedy-cia-reorganization-secret-june-10-1961-5",
 sources=[{"title":"National Security Archive briefing book: CIA Covert Ops (Mar 19, 2025)","url":"https://nsarchive.gwu.edu/briefing-book/2025-03-19/cia-covert-ops-kennedy-assassination-records-lift-veil-secrecy"},{"title":"Schlesinger memo, June 10, 1961 (NSA document page)","url":"https://nsarchive.gwu.edu/document/32910-1-arthur-schlesinger-jr-president-kennedy-cia-reorganization-secret-june-10-1961-5"},R],
 related_topics=["CIA","Kennedy vs CIA","2025 release"])

add(id="dallas-mayor-cabell-cia",
 title="Dallas's 1963 mayor was a 'witting collaborator' of the CIA",
 label="DOCUMENTED",
 summary="A CIA file seen by the HSCA but not public until 2017 confirms Earle Cabell, mayor of Dallas in 1963, was a witting collaborator of the CIA. His brother, Charles Cabell, was a former CIA deputy director whom Kennedy had removed after the Bay of Pigs. The House report cites this as part of the undisclosed extent of CIA influence in 1963.",
 what_official_account_said="The Warren Commission did not mention it.",
 what_record_shows="CIA file released 2017, cited in report Chapter 4.",
 counterpoint="The report offers this as context on CIA reach, not as evidence of involvement; no record links it to the shooting.",
 whats_new="Public 2017; featured in the Nov 2026 report.",
 date="2017", primary_document=R["url"], sources=[R],
 related_topics=["CIA","Dallas","context"])

add(id="west-mkultra-ruby",
 title="The psychiatrist who declared Ruby insane was a CIA mind-control contractor",
 label="DOCUMENTED",
 summary="Author Tom O'Neill testified June 30, 2026 that Dr. Louis Jolyon West, who examined Jack Ruby in 1964 and announced he had suffered an 'acute psychotic break,' was funded through the CIA's MKULTRA program. In a 1956 memo to Sidney Gottlieb (alias 'Sherman Grifford'), West claimed drugs plus hypnosis could replace 'true memories' with 'false ones' without the subject's awareness. Neither Allen Dulles, a Warren Commissioner, nor the CIA disclosed West's Agency relationship.",
 what_official_account_said="West was presented as an independent court-appointed psychiatrist.",
 what_record_shows="West-Gottlieb correspondence 1953 onward and funding records into the mid-1960s (O'Neill testimony; report Chapter 4).",
 counterpoint="What West did with Ruby is unknown. Michael Isikoff (SpyTalk) calls the implied memory-implant scenario 'wild' and notes the report never says what West did in the cell. The CIA link is documented; any effect on Ruby is UNPROVEN.",
 whats_new="Memo introduced at the June 30, 2026 MKULTRA hearing; in the Nov 2026 report.",
 date="2026-06-30", primary_document="https://oversight.house.gov/wp-content/uploads/2026/06/ONeill-Written-Testimony.pdf",
 sources=[{"title":"Tom O'Neill written testimony, June 30, 2026 (PDF)","url":"https://oversight.house.gov/wp-content/uploads/2026/06/ONeill-Written-Testimony.pdf"},{"title":"Hearing page: MKULTRA (June 30, 2026)","url":"https://oversight.house.gov/hearing/mind-control-and-accountability-uncovering-the-truth-of-the-cias-mkultra-project/"},R,SPY],
 related_topics=["Ruby","MKULTRA","CIA","Dulles"])

add(id="ruby-letter-mclendon",
 title="An authenticated Ruby letter claims he was framed and blames LBJ",
 label="UNPROVEN/ALLEGED",
 summary="The task force received a five-page undated letter from Jack Ruby, smuggled out of jail, asking that Dallas radio owner Gordon McLendon be told Ruby was 'framed' and that 'Johnson knew about the killing of Kennedy before it happened.' Two forensic examiners concluded the handwriting is Ruby's. McLendon gave the letter to the HSCA in 1978, which left it out of the record; Warren witnesses said Ruby sought McLendon in the 24 hours before he shot Oswald.",
 what_official_account_said="Ruby acted alone, on impulse.",
 what_record_shows="The letter is authentic Ruby handwriting per two examiners (Appendix B). Its claims are uncorroborated.",
 counterpoint="The Committee 'passes no other judgment on its significance.' Ruby's mental state was contested, and no record supports the claim that Johnson had foreknowledge.",
 whats_new="Authenticated and published Nov 30, 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["Ruby","LBJ","McLendon"])

add(id="mclendon-cia-file-items-removed",
 title="Items were pulled from a Ruby friend's CIA file before Congress saw it, and are still withheld",
 label="DOCUMENTED",
 summary="Gordon McLendon, who told the HSCA he had known Ruby since 1948, had a CIA file showing a 1966 covert security clearance. A CIA document not added to the JFK Collection until July 2025 states 'certain items of information' were removed from his file before HSCA review. Six items were withdrawn and have not been released despite EO 14176.",
 what_official_account_said="HSCA reviewed McLendon's CIA file.",
 what_record_shows="Withdrawal notice entered July 2025; six items still unreleased (report Appendix B).",
 counterpoint="The removed items' contents are unknown.",
 whats_new="Document entered July 2025; reported Nov 2026.",
 date="2025-07", primary_document=R["url"], sources=[R],
 related_topics=["Ruby","CIA","HSCA","withheld records"])

add(id="curtis-sworn-testimony",
 title="Parkland doctor under oath: the chief neurosurgeon described a shot from the front",
 label="REPORTED",
 summary="Dr. Donald Curtis, a Parkland resident in 1963 who had refused all media interviews, testified May 20, 2025 that chief neurosurgeon Kemp Clark showed staff a 3-4 inch hole in the back of the head and a bullet hole in the right temple, explaining the bullet entered the temple and blew out the back. Asked if that fits Oswald acting alone, he said no. It is the first sworn congressional testimony from a witness to the president's wounds.",
 what_official_account_said="'No credible evidence suggests that the shots were fired from... any place other than the Texas School Book Depository.'",
 what_record_shows="Curtis's sworn account; Clark's handwritten Nov 22 note describes 'a large wound beginning in the right occiput extending into the parietal region.' Three other doctors described the head being lifted to show a rear wound.",
 counterpoint="The report itself says Clark told the Warren Commission he saw no other head wound and that Clark's contemporaneous record 'must be given more credence than Curtis's recollection six decades later'; NewsNation describes Curtis as a dental surgeon called in because of a staff shortage. Dr. Robert Grossman later concluded the fatal shot came from the rear. The autopsy, the 1968 Clark Panel and the HSCA medical panel all found shots from behind.",
 whats_new="Sworn testimony May 20, 2025; featured as 'Significant Disclosure 6' in the Nov 2026 report and widely shared on X in Dec 2026.",
 date="2025-05-20", primary_document=MAYT["url"], sources=[MAYT,MAYH,NN,R],
 related_topics=["Parkland","medical evidence","grassy knoll"])

add(id="parkland-36-and-21-officers",
 title="Committee staff count: 36 Parkland medical witnesses and 21 officers pointed to the front",
 label="REPORTED",
 summary="Oversight staff say they fact-checked 1963 accounts and found 36 Parkland medical professionals who described an entrance wound in the neck and/or an exit wound in the back of the head, or disputed autopsy photos. They also found 21 law enforcement officers at the scene who believed a shot came from the front, including Police Chief Jesse Curry and agents Forrest Sorrels and Paul Landis. Wire reporter Merriman Smith's first story put a shooter 'probably' on 'a grassy knoll.'",
 what_official_account_said="All shots came from the Depository.",
 what_record_shows="Staff compilation of statements (report Chapter 4).",
 counterpoint="The report concedes law-enforcement testimony 'was conflicted' and that many officers thought the shots came from the Depository; echoes in Dealey Plaza are a long-cited explanation. Medical panels in 1968 and 1979 upheld shots from behind.",
 whats_new="Compiled for the Nov 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["witnesses","grassy knoll","Parkland"])

add(id="horne-autopsy-photos",
 title="ARRB analyst testifies autopsy photo sets are missing and don't match Parkland observations",
 label="REPORTED",
 summary="Douglas Horne, former ARRB chief analyst for military records, testified in May 2025 that 'eight different sets of photographs known with confidence to have been taken during the autopsy... are not in the official collection,' and that some photos are 'in gross disagreement' with the wounds Parkland doctors described. The House report says the ARRB's sworn depositions of 10 Bethesda participants and 5 Parkland doctors revealed 'unauthenticated autopsy photographs and missing records.'",
 what_official_account_said="The autopsy record is complete and consistent with shots from behind.",
 what_record_shows="ARRB medical depositions (1990s); Horne's written testimony (May 20, 2025).",
 counterpoint="The HSCA's photographic panel (1979) concluded the autopsy photos and X-rays were authentic and unaltered; Horne's conclusions (e.g., that the record was altered) are his interpretation.",
 whats_new="Sworn congressional testimony May 2025.",
 date="2025-05-20", primary_document="https://oversight.house.gov/wp-content/uploads/2025/05/Horne-Written-Testimony.pdf",
 sources=[{"title":"Douglas Horne written testimony, May 20, 2025 (PDF)","url":"https://oversight.house.gov/wp-content/uploads/2025/05/Horne-Written-Testimony.pdf"},MAYT,R],
 related_topics=["autopsy","ARRB","medical evidence"])

add(id="landis-bullet-2023",
 title="Secret Service agent says he found the 'magic bullet' in the limo, which would undercut the single-bullet theory",
 label="REPORTED",
 summary="In September 2023, former agent Paul Landis, in the follow-up car, said he found a nearly intact bullet on the limousine seat behind JFK and placed it on the president's stretcher at Parkland. The Warren Commission's single-bullet theory relied in part on the bullet being found on Governor Connally's stretcher. Landis was never called to testify in 1964.",
 what_official_account_said="CE399 was found on Connally's stretcher and caused all of Connally's wounds plus JFK's neck wound.",
 what_record_shows="Landis's 2023 memoir 'The Final Witness' and interviews.",
 counterpoint="Landis's two written statements from 1963 do not mention finding a bullet. Historian Steven Gillon: 'It is difficult to accept that Landis remembers things 60 years later that he did not remember at the time.'",
 whats_new="Published Sept-Oct 2023.",
 date="2023-09", primary_document="https://www.vanityfair.com/news/2023/09/new-jfk-assassination-revelation-upend-lone-gunman",
 sources=[{"title":"Vanity Fair (James Robenalt): A New JFK Assassination Revelation (Sept 9, 2023)","url":"https://www.vanityfair.com/news/2023/09/new-jfk-assassination-revelation-upend-lone-gunman"},{"title":"Smithsonian: Ex-Secret Service agent's account (2023)","url":"https://www.smithsonianmag.com/smart-news/ex-secret-service-agents-account-of-jfks-assassination-casts-doubt-on-lone-gunman-theory-180982998/"}],
 related_topics=["single-bullet theory","CE399","Secret Service"])

add(id="rfk-bolshakov-memo",
 title="Soviet memo: RFK privately sent word he believed in a 'large political conspiracy'",
 label="DOCUMENTED",
 summary="A Dec 12, 1963 memo by Soviet intelligence officer Georgi Bolshakov, in the dossier Russia gave Rep. Luna in October 2025, records family friend William Walton relaying that Robert Kennedy believed his brother's death 'undoubtedly was the result of a large political conspiracy.' The story was first reported by historians Naftali and Fursenko in 1997; the House report says this is the first contemporaneous confirmation.",
 what_official_account_said="None of the 11 official statements on the case mention RFK's view.",
 what_record_shows="Bolshakov memo, Dec 12, 1963 (Russian dossier, Oct 2025).",
 counterpoint="The source is a Soviet intelligence memo supplied by the Russian government in 2025, so provenance warrants caution; the same memo indicates RFK did not credit theories linking Oswald to the communist world.",
 whats_new="Russian dossier delivered Oct 14-15, 2025; analyzed Nov 2026.",
 date="2025-10-15", primary_document="https://www.theblackvault.com/documentarchive/russian-dossier-on-jfk-assassination-released-to-public-after-hand-delivery-to-rep-anna-paulina-luna/",
 sources=[R,{"title":"The Black Vault: Russian dossier (386 pp., full PDF mirror)","url":"https://www.theblackvault.com/documentarchive/russian-dossier-on-jfk-assassination-released-to-public-after-hand-delivery-to-rep-anna-paulina-luna/"},{"title":"Jefferson Morley on X: Is it really true RFK believed... (Dec 2, 2026) [lead]","url":"https://x.com/jeffersonmorley/status/2128135850727022789"}],
 related_topics=["RFK","Soviet Union","2025 release"])

add(id="russian-dossier-oswald-ussr",
 title="Russia's 386-page JFK dossier: KGB advised against Oswald's citizenship",
 label="DOCUMENTED",
 summary="On Oct 14-15, 2025 Russia's ambassador hand-delivered a 386-page Russian-language dossier to Rep. Luna. It covers US-Soviet relations in 1963, the Soviet response to the assassination, and Oswald's 1959-62 stay, including his citizenship application, a KGB deputy chairman's note calling his citizenship 'inexpedient,' his Minsk factory job and stipend, and a KGB cable with Oswald's last letter to the Soviet embassy.",
 what_official_account_said="The Warren Commission found no Soviet involvement.",
 what_record_shows="Soviet-era documents as delivered (posted unredacted by JFK Facts and The Black Vault).",
 counterpoint="Selected and supplied by the Russian government; authentication and full translation were still under way when it was released. Its contents broadly support the no-Soviet-involvement finding.",
 whats_new="Delivered Oct 2025.",
 date="2025-10-15", primary_document="https://www.theblackvault.com/documentarchive/russian-dossier-on-jfk-assassination-released-to-public-after-hand-delivery-to-rep-anna-paulina-luna/",
 sources=[{"title":"The Black Vault: Russian dossier released","url":"https://www.theblackvault.com/documentarchive/russian-dossier-on-jfk-assassination-released-to-public-after-hand-delivery-to-rep-anna-paulina-luna/"},{"title":"Fox News: Luna receives Russia report (Oct 15, 2025)","url":"https://www.foxnews.com/politics/russia-hands-jfk-assassination-files-gop-rep-anna-paulina-luna-washington"},{"title":"Moscow Times (Oct 15, 2025)","url":"https://www.themoscowtimes.com/2025/10/15/us-congresswoman-says-russian-ambassador-gave-her-soviet-report-on-jfk-assassination-a90811"}],
 related_topics=["Oswald","Soviet Union","KGB"])

add(id="bolden-testimony",
 title="First Black agent on JFK's detail testifies the Secret Service probe was 'one of the greatest cover-ups'",
 label="REPORTED",
 summary="Abraham Bolden testified remotely May 20, 2025 that he was arrested the day after contacting the Warren Commission with information about Kennedy's protection in fall 1963, and called the Secret Service investigation 'one of the greatest cover-ups of a crime.' He was convicted in 1964 on bribery-related charges he always denied; President Biden pardoned him in April 2022.",
 what_official_account_said="The Warren Commission faulted Secret Service protection as 'unduly restrictive' but found no cover-up.",
 what_record_shows="Sworn testimony; 2022 DOJ pardon.",
 counterpoint="His claims about the agency's conduct are his own account; the pardon did not adjudicate the cover-up allegation.",
 whats_new="Congressional testimony May 2025.",
 date="2025-05-20", primary_document=MAYT["url"],
 sources=[MAYT,MAYH,{"title":"AP: Biden pardons former Secret Service agent (Apr 2022)","url":"https://apnews.com/article/biden-pardons-f605a0a8720206aa64ca77f9b8ffdf26"}],
 related_topics=["Secret Service","witness"])

add(id="dispatch-1035-960-truthcheck",
 title="Truth check on CIA Dispatch 1035-960: it didn't invent 'conspiracy theory,' but its two key claims were false",
 label="DOCUMENTED",
 summary="The House report says the 1967 dispatch directed CIA stations to use media 'assets' to discredit Warren critics and contained two claims officials knew were untrue: that 'no new evidence' had emerged (the Castro assassination plots had been withheld) and that Oswald was 'an unknown quantity.' It also corrects an internet legend: the dispatch did not coin the term 'conspiracy theorist,' though it directed its use against critics.",
 what_official_account_said="CIA (1967): critics' claims were unfounded; no new evidence.",
 what_record_shows="Dispatch 1035-960 (FOIA release to NYT, 1976); report Chapter 3.",
 counterpoint="The report itself debunks the claim that the CIA invented the phrase, so the site should not repeat that claim.",
 whats_new="Official congressional assessment Nov 30, 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R,{"title":"Catherine Herridge on X: Dispatch 1035-960 finding (Nov 30, 2026) [lead]","url":"https://x.com/C__Herridge/status/2127453569854947343"}],
 related_topics=["CIA","media","propaganda"])

add(id="acoustics-reassessed",
 title="2026 report: NAS 1982 rebuttal disputed the timing, not the acoustic fingerprint",
 label="REPORTED",
 summary="The HSCA's 1979 'probable conspiracy' finding rested on Dallas police Dictabelt acoustics indicating a fourth shot from the grassy knoll. The House report notes that the 1982 National Academy of Sciences panel challenged the timing of the impulses, not the acoustic fingerprint, and that consultant Robert Barger's pattern matched gunfire timing in the Zapruder film. It calls the HSCA verdict 'the last official investigative verdict, but a contested one.'",
 what_official_account_said="Warren: three shots from the Depository.",
 what_record_shows="HSCA Final Report (1979); report Chapter 3.",
 counterpoint="The NAS panel concluded the impulses were recorded about a minute after the shooting and did not establish a second gunman. Later studies are split: Donald Thomas (2001) supported a knoll shot, and a 2005 study by Linsker and colleagues backed the NAS timing.",
 whats_new="Reassessment in the Nov 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["acoustics","HSCA","grassy knoll"])

add(id="rockefeller-neuromuscular",
 title="Report: the 'neuromuscular reaction' explanation for JFK's backward head snap was never tested",
 label="REPORTED",
 summary="The 1975 Rockefeller Commission explained the backward and leftward motion in the Zapruder film as a 'seizure-like neuromuscular reaction.' The House report notes the experts 'did not conduct or cite any experimental evidence' for that, and calls 'erroneous' the Commission's dismissal of witnesses as lacking 'special qualifications.' Public viewing of the Zapruder film in 1975 drove the reopening of the case.",
 what_official_account_said="The Warren Commission did not treat the head motion as evidence of a frontal shot.",
 what_record_shows="Rockefeller Commission report (1975); report Chapter 4.",
 counterpoint="Lone-gunman authors Gerald Posner (Case Closed, 1993) and Vincent Bugliosi (Reclaiming History, 2007) defend the neuromuscular and 'jet effect' explanations; the HSCA panel upheld a rear head shot.",
 whats_new="Assessment Nov 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["Zapruder film","medical evidence"])

add(id="eo14176-releases",
 title="EO 14176: about 100,000 pages unredacted in 2025-26, and the government admits the secrecy wasn't justified",
 label="DOCUMENTED",
 summary="After EO 14176 (Jan 23, 2025), the Archives posted unredacted files from March 18 through April 3, 2025, and added 11,022 pages on Jan 30, 2026: 2,709 documents, about 100,000 pages, from 15 agencies, more than half CIA. The House report found no evidence the releases harmed national security and called prior secrecy 'not justifiable.' The FBI also found about 2,400 new records in 2025 that were transferred without record ID numbers.",
 what_official_account_said="For decades agencies said release would harm national security.",
 what_record_shows="NARA release page; ODNI release, Mar 18, 2025; report Chapter 1.",
 counterpoint="Historian Alexis Coe testified the releases contained 'no hidden truths' and 'no shocking revelations' about Dallas; analyst jfkarc.info found much of the Jan 2026 batch was informant names and SSNs.",
 whats_new="Releases March 2025-January 2026.",
 date="2026-01-30", primary_document=NARA["url"],
 sources=[NARA,{"title":"ODNI press release, Mar 18, 2025","url":"https://www.odni.gov/index.php/newsroom/press-releases/press-releases-2025/4055-pr-03-25"},{"title":"jfkarc.info: January 30, 2026 release (140 PDFs)","url":"http://jfkarc.info/2026/02/08/2026-rel-01/"},R],
 related_topics=["EO 14176","releases","National Archives"])

add(id="jan-2026-nsa-source-6",
 title="Jan 2026 FBI release identifies NSA as 'Bureau Source 6'; also exposes informant names and SSNs",
 label="DOCUMENTED",
 summary="Researcher analysis of the 102 FBI PDFs posted Jan 30, 2026 found 13 NSA-derived records, one now fully open and handwritten-labeled 'Bureau Source 6,' confirming NSA as that FBI source. The batch also named about 51 potential informants (mostly organized-crime and Cuban-exile reporting) and continued releasing Social Security numbers of living people, including former congressional staff.",
 what_official_account_said="n/a (release integrity item)",
 what_record_shows="FBI record 124-90084-10090 and other Jan 2026 records (per jfkarc.info).",
 counterpoint="The same analyst (Robert Reynolds, jfkarc.info) concludes that 'none of the FBI records NARA posted in January 2026 are relevant to the JFK assassination'; most are MLK or Church Committee liaison files, and none of the named informants appeared to know anything about the assassination.",
 whats_new="Jan 30, 2026 batch.",
 date="2026-01-30", primary_document="http://jfkarc.info/2026/06/03/2026-rel-05/",
 sources=[{"title":"jfkarc.info: The January 2026 record releases, part 5 (FBI)","url":"http://jfkarc.info/2026/06/03/2026-rel-05/"},NARA],
 related_topics=["FBI","NSA","releases","privacy"])

add(id="ssn-breach-2025",
 title="The 2025 release exposed Social Security numbers of 400+ former investigators",
 label="DOCUMENTED",
 summary="The March 2025 release published unredacted SSNs and private data of more than 400 former congressional staffers and officials, according to testimony recounted in the House report. Witnesses called it 'sloppy... almost criminal,' and the Trump administration later notified victims. One of them was James Files, the convicted felon who claims he shot JFK.",
 what_official_account_said="n/a",
 what_record_shows="Report Chapter 2; Appendix A.",
 counterpoint="This is about privacy and competence, not about what happened in Dallas.",
 whats_new="Mar 2025 onward.",
 date="2025-03-18", primary_document=R["url"], sources=[R],
 related_topics=["releases","privacy"])

add(id="james-files-debunked",
 title="Counterpoint: the FBI checked James Files's 'grassy knoll shooter' confession in 1993 and found it 'fabricated'",
 label="DOCUMENTED",
 summary="FBI files released in June 2025 show the Chicago FBI checked James Files's claim to have shot Kennedy from the grassy knoll, with one interview of Files, a records check, and three interviews of a TV producer. In August 1993 agents concluded Files 'fabricated his recollections.' The site should not use the Files claim as evidence.",
 what_official_account_said="n/a",
 what_record_shows="FBI 1993 records (released June 2025), report Appendix A.",
 counterpoint="Files continues to stand by his story; the FBI check was limited (a handful of interviews).",
 whats_new="Released June 2025.",
 date="2025-06", primary_document=R["url"], sources=[R],
 related_topics=["grassy knoll","debunked claims"])

add(id="herminio-diaz-file",
 title="Counterpoint: the 201 file on Cuban marksman Herminio Diaz contains nothing about the assassination",
 label="DOCUMENTED",
 summary="Some researchers and a Cuban intelligence official have suspected Herminio Diaz Garcia, a Cuban marksman killed on a 1966 anti-Castro mission. His CIA 201 file, obtained by the task force and now on CIA's CREST site, shows CIA Miami polygraphed him in October 1963 about plans to kill Castro and rejected him as an asset. Per the House report, it 'contains no information about President Kennedy's assassination.'",
 what_official_account_said="n/a",
 what_record_shows="Diaz 201 file (released 2025-26).",
 counterpoint="Absence of information in one file does not settle what others believe, but it gives no support to the theory.",
 whats_new="Obtained by the task force, 2025-26.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["Cuban exiles","debunked claims"])

add(id="private-holdings-withheld",
 title="NBC and the Manchester estate still hold assassination material back",
 label="DOCUMENTED",
 summary="NBC refused the task force's request for 13 files compiled by RFK confidant Walter Sheridan on Jim Garrison's probe, citing an ARRB official's view that none would substantially add to understanding. Eleven assassination-related items in historian William Manchester's papers are sealed by deed of gift until 2067, including transcripts of interviews with Jacqueline and Robert Kennedy.",
 what_official_account_said="n/a",
 what_record_shows="Report Appendix C.",
 counterpoint="Private and deed-of-gift materials are legally exempt from the Act's presumption of disclosure.",
 whats_new="Reported Nov 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["secrecy","RFK","Garrison"])

add(id="rfk-papers-released",
 title="216 RFK Attorney General documents on Cuba located; 33 released in full for the first time",
 label="DOCUMENTED",
 summary="At the task force's request, the Archives found 216 documents from Robert Kennedy's Attorney General papers on Cuba policy that the ARRB sought but never obtained in the 1990s. Copies had sat at College Park after a 2020 transfer from the JFK Library. Thirty-three are now released in full for the first time, and seven remain under review by other agencies.",
 what_official_account_said="n/a",
 what_record_shows="Report Appendix A.",
 counterpoint="The assassination-related records in this set had already been released; the newly opened ones are 'enhanced historical understanding' documents.",
 whats_new="2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["RFK","Cuba","releases"])

add(id="burkley-doubts",
 title="JFK's own physician wouldn't endorse the Warren Report's bullet count",
 label="DOCUMENTED",
 summary="Adm. George Burkley, Kennedy's personal physician, was at Parkland and supervised the Bethesda autopsy. Asked in a 1967 JFK Library oral history if he agreed with the Warren Report on the number of bullets, he replied, 'I would not care to be quoted on that.' The House report notes a memo uncovered in the ARRB era indicating Burkley believed others beyond Oswald were involved.",
 what_official_account_said="Two bullets struck the president, both from behind.",
 what_record_shows="Burkley oral history, Oct 17, 1967 (JFK Library); report Chapters 4 and 6.",
 counterpoint="Declining to be quoted is not a statement of a contrary finding; Burkley never testified to a different bullet count.",
 whats_new="Re-surfaced in the Nov 2026 report.",
 date="2026-11-30", primary_document=R["url"], sources=[R],
 related_topics=["autopsy","medical evidence"])

add(id="kiriakou-israel-claim",
 title="Viral claim: 10,000 unreleased files point to Israel (unverified, second-hand)",
 label="UNPROVEN/ALLEGED",
 summary="In a March 2026 podcast, former CIA officer John Kiriakou said an unnamed person close to President Trump told him about 10,000 unreleased JFK documents pointing to Israel. Kiriakou said he had not seen any such documents, and none has been produced. The claim circulates widely on X, along with assertions that mentions of Israel were redacted.",
 what_official_account_said="n/a",
 what_record_shows="No document supports it; it is a second-hand account from an unnamed source.",
 counterpoint="The Nov 2026 House report, which reviewed the released files, makes no such finding. Even supportive outlets note it is 'not a verified intelligence report.' Per the site's 'No targets, just truth' rule, this should be shown only as an unverified claim.",
 whats_new="March 2026 interview; still circulating Oct-Dec 2026.",
 date="2026-03-25", primary_document="https://www.ibtimes.co.uk/trump-confidant-dragged-buried-jfk-files-storm-ex-cia-officer-claims-10000-documents-hide-1788302",
 sources=[{"title":"IBTimes UK: Ex-CIA officer claims 10,000 documents (Mar 25, 2026)","url":"https://www.ibtimes.co.uk/trump-confidant-dragged-buried-jfk-files-storm-ex-cia-officer-claims-10000-documents-hide-1788302"}],
 related_topics=["X conversation","unverified claims"])

add(id="rogan-misquote",
 title="Viral misquote: Trump did not say he's protecting 'the ones who conspired to kill the president'",
 label="UNPROVEN/ALLEGED",
 summary="Posts on X in November 2026 claimed Trump told Joe Rogan he wouldn't release files to 'protect those people in the JFK files, the ones that conspired to kill the President.' In the actual Oct 25, 2024 interview (episode #2219), Trump said he released files partially after being asked to hold some back, citing living people and possible national-security reasons. The quote as circulated does not match the transcript.",
 what_official_account_said="n/a",
 what_record_shows="Transcript of Joe Rogan Experience #2219.",
 counterpoint="This is a misattribution; the site should not repeat it.",
 whats_new="Circulating mid-Nov 2026.",
 date="2026-11-15", primary_document="https://podcasts.happyscribe.com/the-joe-rogan-experience/2219-donald-trump",
 sources=[{"title":"Transcript, Joe Rogan Experience #2219 (Oct 2024)","url":"https://podcasts.happyscribe.com/the-joe-rogan-experience/2219-donald-trump"},{"title":"Example viral post (Nov 15, 2026) [lead]","url":"https://x.com/eric_c_anderson/status/2122079303634448780"}],
 related_topics=["X conversation","misinformation"])

add(id="luna-personal-view",
 title="Luna goes further than her own report: 'a rogue faction... contributed' and Oswald a 'scapegoat'",
 label="UNPROVEN/ALLEGED",
 summary="In interviews around Dec 1, 2026 (including TMZ and Newsmax), Rep. Luna said she believes a small rogue faction within the CIA contributed to the assassination and that Oswald was a scapegoat, while saying 'we never found a smoking gun person.' Her task force report states the evidence does not establish CIA foreknowledge or participation. The site should label her view as opinion, separate from the report's documented findings.",
 what_official_account_said="Report: no evidence of CIA foreknowledge or operational involvement in the assassination.",
 what_record_shows="Interview statements; not findings of the report.",
 counterpoint="Her own report is the counterpoint; it is explicitly 'not an investigation' and 'does not address conspiracy theories.'",
 whats_new="Dec 1-2, 2026 interviews; heavily shared on X (e.g., one post with ~117K views).",
 date="2026-12-01", primary_document=R["url"],
 sources=[R,{"title":"Viral post quoting Luna (Dec 1, 2026) [lead]","url":"https://x.com/thewakeninq/status/2127624024964640908"},{"title":"Fox/TMZ Live clip: Luna on the CIA's Oswald file","url":"https://www.fox.com/watch/clip/fmc-sjlmpq3yzeaunhkr/rep-anna-paulina-luna-details-cia-s-pre-assassination-file-on-lee-harvey-oswald"}],
 related_topics=["X conversation","2026 House report","opinion vs finding"])

add(id="report-authorship-critics",
 title="Who wrote the report, and what its critics say",
 label="REPORTED",
 summary="The report's acknowledgements list Jefferson Morley, a longtime CIA critic appointed special adviser to the Oversight Committee in June 2026, plus Rex Bradford of the Mary Ferrell Foundation, among its contributors. Critics including Michael Isikoff (SpyTalk), Gerald Posner and Michael Shermer call it overhyped or conspiratorial; Morley replies that it offers no theory and rests on authenticated records. Ranking member Robert Garcia (D) took part, and the report was issued as a staff report.",
 what_official_account_said="n/a",
 what_record_shows="Report acknowledgements and preface; Lever interview.",
 counterpoint="Readers can check each finding against the cited primary records; the strongest findings (CIA's Oswald file, Joannides, Angleton testimony) rest on CIA's own documents.",
 whats_new="Dec 1-4, 2026 debate.",
 date="2026-12-04", primary_document=R["url"],
 sources=[R,LEVER,SPY,{"title":"Gerald Posner on X (Dec 3, 2026) [lead]","url":"https://x.com/geraldposner/status/2128330887859232836"},{"title":"Jefferson Morley on X: reply to critics (Dec 4, 2026) [lead]","url":"https://x.com/jeffersonmorley/status/2128984417129415094"}],
 related_topics=["2026 House report","media","counterpoints"])

add(id="house-report-recommendations",
 title="The report's 7 recommendations: rebuke the CIA, release the Angleton study, audit the Archives",
 label="DOCUMENTED",
 summary="The report recommends that Congress rebuke the CIA for: its unexplained handling of Oswald intelligence; targeting Fair Play for Cuba Committee members; Dispatch 1035-960; false statements to the Warren Commission, HSCA and ARRB; destruction of records; and seven years of non-compliance. It also commends Ratcliffe and Gabbard, demands the Cram study of Angleton, calls for NARA/CIA testimony and a GAO audit, proposes the ARRB model for other secrets, and says the Archivist cannot declare the collection complete.",
 what_official_account_said="n/a",
 what_record_shows="Report Chapter 7.",
 counterpoint="These are staff-report recommendations, not actions Congress has taken.",
 whats_new="Nov 30, 2026.",
 date="2026-11-30", primary_document=R["url"], sources=[R,PR,CBS],
 related_topics=["2026 House report","Today's Mission","CIA"])

add(id="mff-lawsuit-2026",
 title="Mary Ferrell Foundation v. NARA: court rules for the Archives (Feb 2026)",
 label="DOCUMENTED",
 summary="The Mary Ferrell Foundation, Josiah Thompson and Dr. Gary Aguilar sued in 2022 to force full compliance with the JFK Records Act. On Feb 13, 2026 Chief Judge Richard Seeborg granted NARA partial summary judgment. He held the legislative-records claim largely moot after EO 14176, found NARA has no duty to chase unredacted versions from other agencies, and dismissed the destroyed-records claim because the Secret Service records were 'irrevocably pulped.'",
 what_official_account_said="NARA: all section 5(g)(2)(D) postponements have now been released (Naylor declaration).",
 what_record_shows="Court order, Feb 13, 2026.",
 counterpoint="Plaintiffs argued many redactions remain; the court found they had not rebutted NARA's declaration as to the official collection.",
 whats_new="Feb 13, 2026 ruling.",
 date="2026-02-13", primary_document="https://cases.justia.com/federal/district-courts/california/candce/3:2022cv06176/402097/164/0.pdf?ts=1771444114",
 sources=[{"title":"Order (PDF), Feb 13, 2026","url":"https://cases.justia.com/federal/district-courts/california/candce/3:2022cv06176/402097/164/0.pdf?ts=1771444114"},{"title":"Justia case page","url":"https://law.justia.com/cases/federal/district-courts/california/candce/3:2022cv06176/402097/164/"},{"title":"JFK Facts: update on the MFF lawsuit","url":"https://jfkfacts.substack.com/p/jfk-live-update-on-mary-ferrell-foundations"}],
 related_topics=["FOIA litigation","National Archives","Mary Ferrell Foundation"])

json.dump(items,open('/workspace/party-tracker/research/jfk_items.json','w'),indent=2,ensure_ascii=False)
print(len(items))
