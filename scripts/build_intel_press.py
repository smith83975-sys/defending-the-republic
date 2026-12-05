#!/usr/bin/env python3
"""Build data/intel_press.json: 'Intelligence & the Press: The Record' plus the JFK block.
Labels: DOCUMENTED = an official record or admission. REPORTED = credible journalism. UNPROVEN = alleged, with no official confirmation.
Each source URL is checked when this script runs (url_check)."""
import json, os, urllib.request, concurrent.futures as cf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH1 = "https://www.intelligence.senate.gov/sites/default/files/94755_I.pdf"
CH5 = "https://www.intelligence.senate.gov/sites/default/files/94755_V.pdf"
HTF = "https://oversight.house.gov/wp-content/uploads/2026/11/Task-Force-JFK-Report.pdf"
def E(id, title, years, year, status, summary, cost, sources, block="press", counter=None, proven=False, note=""):
    return dict(id=id, title=title, country="United States", years=years, year=year, status=status, summary=summary, cost=cost,
                sources=[dict(label=l, url=u) for l, u in sources], counter=[dict(label=l, url=u) for l, u in (counter or [])],
                block=block, proven=proven, note=note, clauses=["am1-speech"] + (["am5-due", "art1-s1"] if block == "jfk" else []), themes=["press"], goals=[], track="intel")
HREL = "https://oversight.house.gov/release/task-force-on-the-declassification-of-federal-secrets-releases-report-on-status-of-jfk-assassination-files/"
EV = [
 E("jfk-latest-house-2026", "LATEST: House Task Force report, 'What We Know Now' (Nov. 30, 2026)", "Nov. 30, 2026", 2026, "DOCUMENTED",
   "The House Oversight Committee's Task Force on the Declassification of Federal Secrets staff report, 'What We Know Now: The Status of JFK Assassination Files Since Executive Order 14176,' finds the following. The Warren Commission 'was only told part of the story.' More than 20 CIA employees or officials drafted or signed intelligence reports on Oswald between 1959 and 1963, and the CIA's portrayal of Oswald as an unknown quantity 'served as a cover story.' Three senior CIA officers, Richard Helms, James Angleton and George Joannides, 'gave false or misleading accounts to official investigators.' Dispatch 1035-960 'codified the CIA's institutional intention to shape public opinion about the causes of Kennedy's assassination by covert and deceptive means.' The report recommends that Congress 'rebuke the CIA,' and it lists assassination records still withheld. It also states that the evidence 'does not establish that Joannides or the CIA knew in advance of a plot.'",
   "Proven, per a 2026 House report: agencies withheld and concealed information from investigators. Not established: foreknowledge of or participation in the killing.",
   [("House Oversight: Task Force releases report (Nov. 30, 2026)", HREL), ("The report (PDF)", HTF), ("CBS News coverage", "https://www.cbsnews.com/news/jfk-files-report-house-task-force-congress-cia/"), ("The Guardian coverage", "https://www.theguardian.com/us-news/2026/nov/30/jfk-cia-lee-harvey-oswald-cover-up-report"), ("TIME coverage", "https://time.com/article/2026/12/01/cia-house-task-force-report-jfk-assassination-files/")],
   block="jfk", proven=True, note="ACT NOW: ask your Representative and Senators to back the report's recommendations and the full release of every remaining JFK record."),
 E("jfk-media-first-day", "Media angle: a CIA-run group shaped first-day news of the assassination", "Aug. & Nov. 1963 (documented 2026)", 1963, "DOCUMENTED",
   "Per the 2026 House report, the CIA's Miami officer George Joannides 'funded, guided, and monitored' the DRE (code name AMSPELL), whose leaders were 'paid CIA agents engaged in political action and propaganda.' The network 'generated news coverage of Oswald' in New Orleans in Aug. 1963 and again in Nov. 1963. The report says the CIA 'covered up the actions of an undercover CIA officer whose Cuban agents shaped the first day news coverage of Kennedy's assassination.'",
   "An intelligence-funded group helped set the first public story of a President's murder, and the agency hid that role for decades. See the record of CIA relationships with the press in the timeline above.",
   [("House Task Force report (PDF)", HTF), ("House Oversight release", HREL)], block="jfk", proven=True),
 E("jfk-eo14176", "Executive Order 14176 and the 2025-26 releases", "Jan. 2025 to Jan. 2026", 2025, "DOCUMENTED",
   "EO 14176 (Jan. 23, 2025) ordered full declassification. NARA released the remaining withheld records on Mar. 18, 2025, with further batches through Apr. 3, 2025, and more on Jan. 30, 2026. Per the House report, 2,709 documents were posted, nearly 100,000 pages of previously concealed information from 15 agencies, more than half of them CIA records. Press reviews of the March 2025 files found no evidence of a second gunman (NYT).",
   "The law's 2017 deadline was missed by years, and the House report says some records are still withheld.",
   [("Federal Register: EO 14176", "https://www.federalregister.gov/documents/2025/01/28/2025-01853/declassification-of-records-concerning-the-assassinations-of-president-john-f-kennedy-senator-robert-f-kennedy-and-the"), ("National Archives: 2025 release", "https://www.archives.gov/research/jfk/release-2025"), ("NYT live coverage, Mar. 19, 2025", "https://www.nytimes.com/live/2025/03/19/us/jfk-assassination-files"), ("House Task Force report (PDF)", HTF)], block="jfk"),
 E("jfk-joannides-2025", "July 2025: the Joannides file and the 'Howard Gebler' alias", "July 2025", 2025, "DOCUMENTED",
   "The CIA released 44 documents from George Joannides' personnel file, including a fake D.C. driver's permit in the name 'Howard Gebler.' This confirmed his undercover identity and contradicted decades of CIA statements minimizing its funding and direction of the DRE.",
   "Decades of denials were contradicted by the agency's own file.",
   [("Axios (July 5, 2025)", "https://www.axios.com/2025/07/05/cia-agent-oswald-kennedy-assassination"), ("Washington Post (July 14, 2025)", "https://www.washingtonpost.com/national-security/2025/07/14/cia-oswald-jfk-assassination-joannides/"), ("House Task Force report (PDF)", HTF)], block="jfk", proven=True),
 E("ip-rfe-rl", "CIA funding of Radio Free Europe and Radio Liberty", "1950–1971", 1950, "DOCUMENTED",
   "Radio Free Europe and Radio Liberty were funded mainly by Congress through the CIA. All CIA funding ended June 30, 1971, and all CIA involvement ended in 1972.",
   "U.S.-funded broadcasting into the Soviet bloc ran for two decades as a covert CIA program before it moved to open public funding.",
   [("RFE/RL: Our history", "https://about.rferl.org/our-history/"), ("Wilson Center/UMD Digital Archive: CIA ends all involvement with RFE and RL", "https://digitalarchive.umd.edu/document/cia-ends-all-involvement-radio-free-europe-and-radio-liberty")]),
 E("ip-ccf-encounter", "Congress for Cultural Freedom and Encounter magazine", "1950–1967", 1950, "DOCUMENTED",
   "The CIA's own Studies in Intelligence calls the Congress for Cultural Freedom 'one of the CIA's more daring and effective Cold War covert operations.' It published journals including Encounter, and the covert funding was exposed in 1967.",
   "A secret intelligence subsidy sat behind a leading Anglo-American magazine of ideas for over a decade, while its editors publicly denied it.",
   [("CIA, Studies in Intelligence: Origins of the Congress for Cultural Freedom", "https://www.cia.gov/resources/csi/studies-in-intelligence/archives/vol-38-no-5/origins-of-the-congress-for-cultural-freedom-1949-1950"), ("Times Higher Education: 1967 Encounter revelation", "https://www.timeshighereducation.com/features/literati-dine-out-on-the-cultural-cold-war/177800.article")]),
 E("ip-mockingbird", "Project MOCKINGBIRD: CIA wiretaps of two Washington columnists", "1963", 1963, "DOCUMENTED",
   "The CIA's 'Family Jewels' (released 2007) records Project MOCKINGBIRD, a telephone intercept run from Mar. 12 to June 15, 1963, against two Washington newsmen (Robert Allen and Paul Scott) who had been publishing classified material. The larger 'Operation Mockingbird', described as a program to control the U.S. press, is a later label drawn from journalism and books. No released official record documents a program by that name doing that.",
   "The CIA put domestic journalists under surveillance, in conflict with its charter's ban on internal security functions.",
   [("CIA Reading Room: the Family Jewels", "https://www.cia.gov/readingroom/collection/family-jewels"), ("National Security Archive: Family Jewels (full OCR)", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB222/family_jewels_full_ocr.pdf"), ("Ford Library: Project MOCKINGBIRD file", "https://www.fordlibrarymuseum.gov/sites/default/files/pdf_documents/library/document/0180/75573204.pdf")],
   counter=[("MuckRock: released records dispel myths about MOCKINGBIRD (2018)", "https://www.muckrock.com/news/archives/2018/feb/28/mockingbird/")],
   note="DOCUMENTED: the 1963 wiretaps. UNPROVEN: a broad 'Operation Mockingbird' controlling U.S. media."),
 E("ip-dispatch-1035-960", "CIA Dispatch 1035-960: 'Countering Criticism of the Warren Report'", "1967", 1967, "DOCUMENTED",
   "On Apr. 1, 1967, CIA headquarters told chiefs of 'certain stations and bases' to discuss the 'publicity problem' with 'friendly elite contacts (especially politicians and editors)' and 'to employ propaganda assets to answer and refute the attacks of the critics,' using book reviews and feature articles. Released under the JFK Records Act.",
   "The agency directed its propaganda assets abroad to shape press debate on the investigation of a President's murder, in which its own conduct was in question.",
   [("CIA Reading Room: document 00352448 (Dispatch 1035-960)", "https://www.cia.gov/readingroom/document/00352448"), ("Mary Ferrell Foundation: Dispatch 1035-960", "https://www.maryferrell.org/showDoc.html?docId=53054"), ("Internet Archive: full text", "https://archive.org/stream/CIADOC1035960/CIA%20DOC%201035-960_djvu.txt")]),
 E("ip-church-book1", "Church Committee: CIA's covert relationships with the U.S. press", "1976", 1976, "DOCUMENTED",
   "The Senate Church Committee's Final Report, Book I ('Foreign and Military Intelligence'), examined CIA use of journalists and media organizations. It found that the CIA maintained covert relationships with U.S. journalists and media employees, and that it ran a worldwide network of foreign media assets.",
   "Congress confirmed the relationships but left many specifics classified.",
   [("Church Committee Final Report, Book I (Senate Intelligence Committee PDF)", CH1), ("U.S. Senate: the Church Committee", "https://www.senate.gov/about/powers-procedures/investigations/church-committee.htm")]),
 E("ip-pike", "Pike Committee report (House), suppressed and then leaked", "1976", 1976, "DOCUMENTED",
   "The House Select Committee on Intelligence (Pike Committee) report on intelligence-agency failures and abuses was voted suppressed by the House and then published by the Village Voice in February 1976.",
   "The House kept its own oversight findings from the public until the press published them.",
   [("Internet Archive: Village Voice reprint of the Pike Report (Feb. 16, 1976)", "https://archive.org/details/Village-Voice-Pike-Report-CIA"), ("Georgetown Donohue Intelligence Law: Unexpurgated Pike Report", "https://donohueintellaw.ll.georgetown.edu/record/35346")]),
 E("ip-bernstein-1977", "Carl Bernstein, 'The CIA and the Media' (Rolling Stone)", "1977", 1977, "REPORTED",
   "Bernstein reported that more than 400 American journalists had secretly carried out assignments for the CIA over 25 years, 'according to documents on file at CIA headquarters,' sometimes with the consent of news-organization management. He also reported that the Church Committee played the issue down.",
   "Bernstein's figure comes from CIA files as described by his sources. The agency has not confirmed the number.",
   [("Carl Bernstein: 'The CIA and the Media' (Rolling Stone, Oct. 20, 1977), archived copy (Internet Archive)", "https://web.archive.org/web/20071026060752/www.carlbernstein.com/magazine_cia_and_media.php")]),
 E("ip-nyt-1977", "New York Times series: 'Worldwide Propaganda Network Built by the C.I.A.'", "1977", 1977, "REPORTED",
   "A three-part NYT series (Dec. 25 to 27, 1977) reported that the CIA had owned, subsidized or influenced dozens of publications, news services and broadcasters, mostly overseas ('Wisner's Wurlitzer'). It also reported that most American journalists the CIA employed abroad were not used for its propaganda campaign, 'with a few notable exceptions.'",
   "Propaganda planted abroad could 'blow back' into American news reports.",
   [("NYT, Dec. 25, 1977: The C.I.A.'s 3-Decade Effort to Mold the World's Views", "https://www.nytimes.com/1977/12/25/archives/the-cias-3decade-effort-to-mold-the-worlds-views-agency-network.html"), ("NYT, Dec. 26, 1977: Worldwide Propaganda Network Built by the C.I.A.", "https://www.nytimes.com/1977/12/26/archives/worldwide-propaganda-network-built-by-the-cia.html"), ("NYT, Dec. 27, 1977: C.I.A. Established Many Links to Journalists", "https://www.nytimes.com/1977/12/27/archives/cia-established-many-links-to-journalists-in-us-and-abroad.html")]),
 E("ip-1996-policy", "1996: CIA keeps a waiver to use U.S. journalists", "1977–1996", 1996, "DOCUMENTED",
   "Testifying to the Senate Intelligence Committee in 1996, DCI John Deutch said CIA policy since 1977 was not to use journalists accredited to U.S. news organizations, but that the Director could grant waivers in 'exceptional circumstances.' The guidelines for those waivers are classified.",
   "The ban on using U.S. journalists has an exception, and the public cannot see its rules.",
   [("Senate Intelligence Committee hearing: CIA's use of journalists and clergy (July 17, 1996)", "https://www.intelligence.senate.gov/wp-content/uploads/2024/08/sites-default-files-hearings-ciasuseofjournal00unit.pdf"), ("FAS: DCI Q&A, Feb. 22, 1996", "https://irp.fas.org/cia/product/dci_q&a_022296.html")]),
 # ---------- JFK block ----------
 E("jfk-warren", "Warren Commission: Oswald acted alone", "1964", 1964, "DOCUMENTED",
   "The Warren Commission (Sept. 1964) concluded that Lee Harvey Oswald alone killed President Kennedy and found no evidence of a conspiracy.",
   "This was the official finding for 15 years. Later inquiries showed the Commission had not been given key information (see 'PROVEN: They Hid Information').",
   [("National Archives: Warren Commission Report", "https://www.archives.gov/research/jfk/warren-commission-report")], block="jfk"),
 E("jfk-hsca", "House Select Committee on Assassinations: 'probably' a conspiracy", "1979", 1979, "DOCUMENTED",
   "The HSCA (1979) concluded that Kennedy 'was probably assassinated as a result of a conspiracy.' That conclusion rested heavily on acoustic evidence, which a 1982 National Academy of Sciences panel found did not show a second gunman. The HSCA also found that the CIA, as an agency, was not involved.",
   "Two official inquiries reached different conclusions on conspiracy. The acoustic basis of the HSCA finding is disputed.",
   [("National Archives: HSCA Report", "https://www.archives.gov/research/jfk/select-committee-report")], block="jfk",
   counter=[("National Academies (1982): Report of the Committee on Ballistic Acoustics", "https://nap.nationalacademies.org/catalog/10264/report-of-the-committee-on-ballistic-acoustics")]),
 E("jfk-records-act", "JFK Records Act (1992) and decades of withheld records", "1992–2025", 1992, "DOCUMENTED",
   "The President John F. Kennedy Assassination Records Collection Act of 1992 required release of all records by Oct. 2017 unless the President certified a need to postpone. Postponements continued in 2017, 2018, 2021 and 2023. On Mar. 18, 2025, the National Archives released all records previously withheld for classification.",
   "Records Congress ordered opened were withheld for 25 years past the law's deadline.",
   [("National Archives: JFK Assassination Records", "https://www.archives.gov/research/jfk"), ("National Archives: 2025 release", "https://www.archives.gov/research/jfk/release-2025"), ("ARRB Final Report (1998)", "https://www.archives.gov/research/jfk/review-board/report")], block="jfk", proven=True),
 E("jfk-mexico-city", "What the CIA knew about Oswald in Mexico City", "1963 (released 2003–2025)", 1963, "DOCUMENTED",
   "The HSCA's 'Lopez Report' on Oswald, the CIA and Mexico City (released in fuller form in 2003, and in full under the JFK Act) documents CIA surveillance of Oswald's visits to the Soviet and Cuban embassies weeks before the assassination, along with gaps and inconsistencies in the station's handling and reporting.",
   "The CIA was watching Oswald before Nov. 22, 1963. What it reported, and when, remains contested.",
   [("AARC: Lopez Report (2003 release)", "https://www.aarclibrary.org/publib/jfk/hsca/lopezrpt_2003/contents.htm"), ("National Archives: 'Lee Harvey Oswald, Mexico City and the CIA' (2022 release)", "https://www.archives.gov/files/research/jfk/releases/2022/180-10142-10162.pdf")], block="jfk"),
 # PROVEN: They Hid Information
 E("jfk-proven-robarge", "CIA's chief historian: a 'benign cover-up'", "1964 (declassified 2014)", 1964, "DOCUMENTED",
   "CIA Chief Historian David Robarge's article 'DCI John McCone and the Assassination of President John F. Kennedy' (Studies in Intelligence, declassified 2014) says the CIA supported the Warren Commission in a way 'best described as passive, reactive, and selective.' It says the CIA did not volunteer information about its plots to assassinate Castro (including the CIA-Mafia plots), and that McCone 'did have a place in a benign cover-up.'",
   "Proven: the agency withheld and concealed information from investigators, by its own historian's account.",
   [("National Security Archive: Robarge, 'DCI John McCone and the Assassination…' (CIA, approved for release 2014)", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB493/docs/intell_ebb_026.PDF"), ("House Task Force on Declassification: JFK report (Nov. 2026)", HTF)], block="jfk", proven=True),
 E("jfk-proven-church5", "Church Committee Book V: CIA and FBI failed the Warren Commission", "1976", 1976, "DOCUMENTED",
   "The Church Committee's Book V, 'The Investigation of the Assassination of President John F. Kennedy: Performance of the Intelligence Agencies' (1976), found that the CIA and FBI did not give the Warren Commission information relevant to its inquiry, including the CIA's Castro assassination plots. Its words: 'both the CIA and the FBI failed in, or avoided carrying out, certain of their responsibilities,' and there was a 'failure of American intelligence agencies to inform the Warren Commission of certain information.' It added that this 'does not lead to the conclusion' of a conspiracy.",
   "Proven: the agencies withheld information from investigators.",
   [("Church Committee Final Report, Book V (Senate Intelligence Committee PDF)", CH5)], block="jfk", proven=True),
 E("jfk-proven-joannides", "George Joannides: DRE handler in 1963, HSCA liaison in 1978", "1963 / 1978 (revealed 2001–2025)", 1978, "DOCUMENTED",
   "In 1963, CIA officer George Joannides ran the CIA-funded Cuban student group DRE, whose members had contact with Oswald. In 1978 the CIA made him its liaison to the HSCA without disclosing that role. HSCA chief counsel G. Robert Blakey later said that, had he known, Joannides would have been questioned as a witness. Journalist Jefferson Morley's FOIA suit (Morley v. CIA) forced searches and releases, and in 2025 the CIA released more of Joannides' file.",
   "Proven: the CIA concealed a material fact from a congressional investigation.",
   [("Morley v. CIA, 508 F.3d 1108 (D.C. Cir. 2007)", "https://www.courtlistener.com/opinion/187057/morley-v-central-intelligence-agency/"), ("Morley v. CIA (D.C. Cir. 2013)", "https://www.govinfo.gov/content/pkg/USCOURTS-caDC-12-05032/pdf/USCOURTS-caDC-12-05032-0.pdf"), ("Jefferson Morley, statement to the House Task Force (Apr. 1, 2025), quoting Blakey", "https://oversight.house.gov/wp-content/uploads/2025/04/Morley-Written-Testimony.pdf"), ("Washington Post: CIA reveals more of its connections to Oswald (July 2025)", "https://www.washingtonpost.com/national-security/2025/07/14/cia-oswald-jfk-assassination-joannides/"), ("House Task Force JFK report (Nov. 2026)", HTF)], block="jfk", proven=True),
 E("jfk-proven-hosty", "FBI destroyed Oswald's note to Agent Hosty", "1963 (revealed 1975)", 1963, "DOCUMENTED",
   "Before the assassination, Oswald left a note for FBI Special Agent James Hosty at the Dallas field office. Hosty testified to the House Judiciary Subcommittee in 1975 that, after Oswald was killed, Dallas Special Agent in Charge Gordon Shanklin ordered him to destroy it, and that he tore it up and flushed it. Shanklin denied this. The Warren Commission was never told the note existed.",
   "Proven: evidence was destroyed and its existence was kept from the Warren Commission.",
   [("House Judiciary Subcommittee, FBI Oversight Hearings (1975-76), Hosty testimony", "https://www.brennancenter.org/sites/default/files/2020-05/fbi_oversight_hearings_before_the_subcommittee_on_civil_rights_1976.pdf"), ("NYT, Dec. 13, 1975: Agent tells fate of Oswald note", "https://www.nytimes.com/1975/12/13/archives/agent-tells-fate-of-oswald-note-says-he-flushed-it-down-drain-on.html"), ("Church Committee Book V", CH5)], block="jfk", proven=True),
 E("jfk-unproven-cia-role", "CIA involvement in the assassination itself", "—", 1963, "UNPROVEN",
   "Claims that the CIA, or CIA officers, knew of or took part in the assassination have not been confirmed by any official investigation. The House Task Force's Nov. 2026 report says the evidence 'does not establish that Joannides or the CIA knew in advance of a plot' or that anyone at the agency 'participated in planning the assassination.' The HSCA found that the CIA as an agency was not involved. The 2017 to 2025 releases show concealment and prior knowledge of Oswald, but no released record shows CIA participation in the killing. Critics argue that the missing and long-withheld files, the Joannides case and Mexico City leave the question open.",
   "Unproven. The site does not claim it.",
   [("House Task Force (2026): evidence 'does not establish' advance knowledge or participation", HTF), ("HSCA Report (finding on the CIA)", "https://www.archives.gov/research/jfk/select-committee-report"), ("CIA historian Robarge (agency perspective)", "https://nsarchive2.gwu.edu/NSAEBB/NSAEBB493/docs/intell_ebb_026.PDF")], block="jfk",
   counter=[("Jefferson Morley, House Task Force statement (questions left open)", "https://oversight.house.gov/wp-content/uploads/2025/04/Morley-Written-Testimony.pdf"), ("Washington Post (July 2025): new Joannides documents", "https://www.washingtonpost.com/national-security/2025/07/14/cia-oswald-jfk-assassination-joannides/")]),
]
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124 Safari/537.36"}
def chk(u):
    try: return u, urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25).status
    except urllib.error.HTTPError as e: return u, e.code
    except Exception as e: return u, str(e)[:50]
urls = {s["url"] for e in EV for s in e["sources"] + e["counter"]}
with cf.ThreadPoolExecutor(10) as ex: st = dict(ex.map(chk, urls))
out = dict(title="Intelligence & the Press: The Record",
  statement="The public record documents CIA relationships with, and influence over, journalists and media outlets: funding, recruitment, planted material and surveillance. It does not document total 'control' of the U.S. media, and no source cited here says so.",
  proven_heading="PROVEN: They Hid Information", proven_line="Proven: agencies withheld and concealed information from investigators.",
  legend={"DOCUMENTED": "An official record or admission", "REPORTED": "Credible journalism, not officially confirmed", "UNPROVEN": "Alleged, with no official confirmation"},
  latest="jfk-latest-house-2026", events=EV, url_check={u: str(s) for u, s in st.items()})
json.dump(out, open(os.path.join(ROOT, "data/intel_press.json"), "w"), indent=1, ensure_ascii=False)
print(len(EV), "events"); print({u: s for u, s in st.items() if s != 200})
