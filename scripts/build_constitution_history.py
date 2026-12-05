"""Builds data/constitution.json and data/history.json.
Clause text is copied verbatim from the National Archives transcriptions (public domain).
verify() checks every clause against the cached archives.gov text when /tmp/pt/*.txt exist."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "data")
C = "https://www.archives.gov/founding-docs/constitution-transcript"
B = "https://www.archives.gov/founding-docs/bill-of-rights-transcript"
A = "https://www.archives.gov/founding-docs/amendments-11-27"
CC = "https://constitution.congress.gov/constitution/"
P = [
 ("preamble","Preamble","We the People of the United States, in Order to form a more perfect Union, establish Justice, insure domestic Tranquility, provide for the common defence, promote the general Welfare, and secure the Blessings of Liberty to ourselves and our Posterity, do ordain and establish this Constitution for the United States of America.",C),
 ("art1-s1","Article I, Section 1 (Legislative power)","All legislative Powers herein granted shall be vested in a Congress of the United States, which shall consist of a Senate and House of Representatives.",C),
 ("art1-s8-commerce","Article I, Section 8 (Commerce)","To regulate Commerce with foreign Nations, and among the several States, and with the Indian Tribes;",C),
 ("art1-s8-ip","Article I, Section 8 (Patents and copyrights)","To promote the Progress of Science and useful Arts, by securing for limited Times to Authors and Inventors the exclusive Right to their respective Writings and Discoveries;",C),
 ("art1-s9-habeas","Article I, Section 9 (Habeas corpus)","The Privilege of the Writ of Habeas Corpus shall not be suspended, unless when in Cases of Rebellion or Invasion the public Safety may require it.",C),
 ("art2-oath","Article II, Section 1 (Presidential oath)","\"I do solemnly swear (or affirm) that I will faithfully execute the Office of President of the United States, and will to the best of my Ability, preserve, protect and defend the Constitution of the United States.\"",C),
 ("art3-s1","Article III, Section 1 (Judicial power)","The judicial Power of the United States, shall be vested in one supreme Court, and in such inferior Courts as the Congress may from time to time ordain and establish.",C),
 ("art4-s4","Article IV, Section 4 (Republican form of government)","The United States shall guarantee to every State in this Union a Republican Form of Government, and shall protect each of them against Invasion;",C),
 ("art6","Article VI (Supremacy and oath)","This Constitution, and the Laws of the United States which shall be made in Pursuance thereof; and all Treaties made, or which shall be made, under the Authority of the United States, shall be the supreme Law of the Land;",C),
 ("am1-religion","1st Amendment (Religion)","Congress shall make no law respecting an establishment of religion, or prohibiting the free exercise thereof;",B),
 ("am1-speech","1st Amendment (Speech and press)","or abridging the freedom of speech, or of the press;",B),
 ("am1-assembly","1st Amendment (Assembly and petition)","or the right of the people peaceably to assemble, and to petition the Government for a redress of grievances.",B),
 ("am2","2nd Amendment","A well regulated Militia, being necessary to the security of a free State, the right of the people to keep and bear Arms, shall not be infringed.",B),
 ("am4","4th Amendment","The right of the people to be secure in their persons, houses, papers, and effects, against unreasonable searches and seizures, shall not be violated,",B),
 ("am5-due","5th Amendment (Due process)","nor be deprived of life, liberty, or property, without due process of law;",B),
 ("am5-takings","5th Amendment (Takings)","nor shall private property be taken for public use, without just compensation.",B),
 ("am6","6th Amendment","In all criminal prosecutions, the accused shall enjoy the right to a speedy and public trial, by an impartial jury",B),
 ("am9","9th Amendment","The enumeration in the Constitution, of certain rights, shall not be construed to deny or disparage others retained by the people.",B),
 ("am10","10th Amendment","The powers not delegated to the United States by the Constitution, nor prohibited by it to the States, are reserved to the States respectively, or to the people.",B),
 ("am13","13th Amendment","Neither slavery nor involuntary servitude, except as a punishment for crime whereof the party shall have been duly convicted, shall exist within the United States, or any place subject to their jurisdiction.",A),
 ("am14","14th Amendment, Section 1","nor shall any State deprive any person of life, liberty, or property, without due process of law; nor deny to any person within its jurisdiction the equal protection of the laws.",A),
 ("am15","15th Amendment","The right of citizens of the United States to vote shall not be denied or abridged by the United States or by any State on account of race, color, or previous condition of servitude--",A),
]
def L(label, url): return {"label": label, "url": url}
BR = "https://www.britannica.com/"
LOC = "https://www.loc.gov/exhibits/archives/intn.html"
H = [
 dict(id="holodomor",title="Holodomor: the man-made famine",country="Soviet Union (Ukraine)",years="1932–1933",year=1932,
  summary="Stalin's 1929 decision to collectivize agriculture forced peasants to hand over their land, property and sometimes their homes to collective farms. In 1932 the Politburo blacklisted Ukrainian villages from receiving food, barred peasants from leaving to look for it, and raised grain requisitions. Party squads seized everything edible from peasant homes. Officials hid the famine from the public and the press.",
  cost="At least 5 million people died of hunger across the USSR in 1931–34, including at least 3.9 million Ukrainians (Britannica, Anne Applebaum).",
  sources=[L("Britannica: Holodomor (Anne Applebaum)",BR+"event/Holodomor"),L("Library of Congress: Revelations from the Russian Archives, Ukrainian Famine",LOC)],
  clauses=["am5-takings","am5-due","am1-speech"],themes=["property","press"]),
 dict(id="soviet-collectivization",title="Forced collectivization and the 'revolution from above'",country="Soviet Union",years="1927–1933",year=1927,
  summary="In November 1927 Stalin set two goals: rapid industrialization and the collectivization of agriculture. The aim was to erase every trace of capitalism and turn the USSR into a completely socialist state, regardless of cost. Private farms were absorbed into state and collective farms under five-year plans.",
  cost="The Library of Congress exhibit links collectivization to famine, deportations and mass repression of the peasantry.",
  sources=[L("Library of Congress: Collectivization and Industrialization",LOC)],clauses=["am5-takings","am13","am10"],themes=["property","labor"]),
 dict(id="soviet-antireligion",title="Soviet anti-religious campaigns",country="Soviet Union",years="1920s–1930s",year=1922,
  summary="The Soviet Union was the first state whose ideology aimed to eliminate religion. The regime confiscated church property, ridiculed religion, harassed believers and taught atheism in schools. The main target was the Russian Orthodox Church.",
  cost="The Library of Congress records that nearly all Orthodox clergy, and many believers, were shot or sent to labor camps.",
  sources=[L("Library of Congress: Anti-religious Campaigns",LOC)],clauses=["am1-religion","am5-takings"],themes=["religion"]),
 dict(id="soviet-censorship-gulag",title="Party censorship and the Gulag",country="Soviet Union",years="1919–1950s",year=1919,
  summary="Lenin held that literature and art should serve political ends, so the party took control of print and broadcast media, publishing, bookstores and libraries. The Gulag forced-labor camps held common criminals alongside political and religious dissenters.",
  cost="By 1934 the Gulag held several million inmates (Library of Congress).",
  sources=[L("Library of Congress: Censorship, and The Gulag",LOC)],clauses=["am1-speech","art1-s9-habeas","am6","am13"],themes=["press","surveillance"]),
 dict(id="solzhenitsyn",title="Solzhenitsyn: camp, exile and expulsion",country="Soviet Union",years="1945–1974",year=1945,
  summary="Aleksandr Solzhenitsyn was arrested, sent to the camps and then into exile. He wrote in secret, and his books exposed the Soviet camp system. In 1974 he was forced to leave the Soviet Union.",
  cost="Years in the camps and exile for writing. He won the 1970 Nobel Prize in Literature and was expelled in 1974 (NobelPrize.org).",
  sources=[L("NobelPrize.org: Aleksandr Solzhenitsyn, facts","https://www.nobelprize.org/prizes/literature/1970/solzhenitsyn/facts/")],clauses=["am1-speech","am6"],themes=["press"]),
 dict(id="hungary-1956",title="Hungarian Revolution crushed",country="Hungary",years="1956",year=1956,
  summary="Students and workers rose against the one-party communist state, and Prime Minister Imre Nagy declared Hungary neutral. Soviet forces invaded, and by November 11 the revolt had been crushed. Nagy was executed after a secret trial.",
  cost="About 2,500 Hungarians died in the fighting and about 200,000 fled. More than 300 participants were executed (Britannica).",
  sources=[L("Britannica: Hungarian Revolution",BR+"event/Hungarian-Revolution-1956")],clauses=["art4-s4","am1-assembly","preamble"],themes=["sovereignty","elections"]),
 dict(id="prague-1968",title="Prague Spring ended by invasion",country="Czechoslovakia",years="1968",year=1968,
  summary="Alexander Dubček's reform program promised civil rights and liberties. On August 20, 1968, Soviet-led Warsaw Pact forces invaded. 'Normalization' followed, purging the reformers and re-imposing tight political and cultural controls.",
  cost="The reforms were reversed and leaders were arrested and taken to Moscow. Communist rule continued until 1989 (Britannica).",
  sources=[L("Britannica: Prague Spring",BR+"event/Prague-Spring")],clauses=["art4-s4","am1-speech","preamble"],themes=["sovereignty","elections"]),
 dict(id="stasi",title="The Stasi surveillance state",country="East Germany",years="1950–1990",year=1950,
  summary="East Germany's Ministry for State Security, overseen by the ruling party, set out to infiltrate every institution and every part of daily life, including family relationships. It did so through a vast network of informants.",
  cost="By 1989 it had 100,000 regular staff and 500,000 to 2,000,000 collaborators, and kept files on about 6 million citizens, more than a third of the population (Britannica).",
  sources=[L("Britannica: Stasi",BR+"topic/Stasi")],clauses=["am4","am1-speech","am5-due"],themes=["surveillance"]),
 dict(id="tibet-1959",title="Tibet occupied; the Dalai Lama flees into exile",country="China (Tibet)",years="1950–1959",year=1959,
  summary="After the People's Liberation Army took Tibet, its religious and political leader fled to India in 1959. Since then he has led the nonviolent opposition to China's occupation of Tibet from exile.",
  cost="A people's religious leader has lived in exile since 1959. Restrictions on Tibetan Buddhism are documented to this day (NobelPrize.org; USCIRF).",
  sources=[L("NobelPrize.org: the 14th Dalai Lama","https://www.nobelprize.org/prizes/peace/1989/lama/facts/"),L("USCIRF: China","https://www.uscirf.gov/countries/china")],clauses=["am1-religion","art4-s4"],themes=["religion","sovereignty"]),
 dict(id="cuba-1961",title="Cuba proclaims socialism after the Bay of Pigs",country="Cuba",years="1959–1961",year=1961,
  summary="After the 1959 revolution, Castro's government consolidated power. After the failed Bay of Pigs landing of April 17, 1961, it openly proclaimed its intention to adopt socialism and pursue closer ties with the Soviet Union.",
  cost="Cuba remains a one-party state. The State Department's 2023 report documents political prisoners and serious restrictions on expression and the press.",
  sources=[L("U.S. State Dept. Office of the Historian: Bay of Pigs","https://history.state.gov/milestones/1961-1968/bay-of-pigs"),L("U.S. State Dept.: 2023 Human Rights Report, Cuba","https://www.state.gov/reports/2023-country-reports-on-human-rights-practices/cuba/")],clauses=["am5-takings","am1-speech","art4-s4"],themes=["property","elections"]),
 dict(id="cultural-revolution",title="The Cultural Revolution",country="China",years="1966–1976",year=1966,
  summary="Mao mobilized Red Guards to attack 'bourgeois' and traditional values and shut China's schools. Elderly people and intellectuals were verbally and physically abused, and many died. Millions of urban youths were later forcibly sent to the countryside.",
  cost="A decade of terror and paralysis. Industrial output in 1968 was 12% below 1966, and many people died (Britannica).",
  sources=[L("Britannica: Cultural Revolution",BR+"event/Cultural-Revolution")],clauses=["am1-religion","am1-speech","am5-due"],themes=["religion","press","education"]),
 dict(id="khmer-rouge",title="Khmer Rouge 'killing fields'",country="Cambodia",years="1975–1979",year=1975,
  summary="The communist Khmer Rouge forced Cambodians into forced labor and subjected them to persecution and execution in the name of a radical agrarian ideology that abolished private life and property.",
  cost="Almost two million people, about a third of the population, died (U.S. Holocaust Memorial Museum).",
  sources=[L("USHMM: Cambodia case study","https://www.ushmm.org/genocide-prevention/countries/cambodia")],clauses=["am5-takings","am13","am5-due"],themes=["property","labor"]),
 dict(id="solidarity-1981",title="Poland bans the Solidarity trade union",country="Poland",years="1980–1989",year=1981,
  summary="Lech Wałęsa's independent trade union, Solidarity, challenged the communist state's monopoly over workers. In 1981 the authorities banned it. Poland liberalized only gradually, and Solidarity won free elections in 1989.",
  cost="Poland's authorities outlawed the free trade union in 1981. Wałęsa won the 1983 Nobel Peace Prize 'for non-violent struggle for free trade unions and human rights in Poland'.",
  sources=[L("NobelPrize.org: Lech Wałęsa, facts","https://www.nobelprize.org/prizes/peace/1983/walesa/facts/")],clauses=["am1-assembly","am13"],themes=["labor","elections"]),
 dict(id="tiananmen-1989",title="Tiananmen Square crackdown",country="China",years="1989",year=1989,
  summary="Students and workers demanding reform filled Tiananmen Square. Martial law was declared, and on the night of June 3–4 tanks and troops opened fire. Thousands of suspected dissidents were arrested. Public commemoration is still banned.",
  cost="The official toll was 241 dead and about 7,000 wounded; most other estimates are much higher. A number of dissidents were executed (Britannica).",
  sources=[L("Britannica: Tiananmen Square incident",BR+"event/Tiananmen-Square-incident")],clauses=["am1-assembly","am1-speech","am2"],themes=["press","elections","labor"]),
 dict(id="liu-xiaobo",title="Liu Xiaobo jailed for a manifesto",country="China",years="2008–2017",year=2009,
  summary="Liu Xiaobo co-authored Charter 08, a manifesto calling for gradual democratic reform. He was arrested in December 2008 and sentenced a year later to eleven years in prison. He died in Shenyang in July 2017.",
  cost="Eleven years' imprisonment for writing. He won the 2010 Nobel Peace Prize while in prison (NobelPrize.org).",
  sources=[L("NobelPrize.org: Liu Xiaobo, facts","https://www.nobelprize.org/prizes/peace/2010/xiaobo/facts/")],clauses=["am1-speech","am6"],themes=["press"]),
 dict(id="xinjiang",title="Mass detention and surveillance in Xinjiang",country="China",years="2016–present",year=2017,
  summary="Since late 2016 Chinese authorities have subjected about 13 million Uyghurs and other Turkic Muslims to mass arbitrary detention, forced political indoctrination, movement restrictions and religious oppression. Police use a mobile app tied to the Integrated Joint Operations Platform, a mass-surveillance system.",
  cost="As many as a million people have been arbitrarily detained in 300 to 400 facilities. HRW documents crimes against humanity.",
  sources=[L("HRW (2021): 'Break Their Lineage, Break Their Roots'","https://www.hrw.org/report/2021/04/19/break-their-lineage-break-their-roots/chinas-crimes-against-humanity-targeting"),L("HRW (2019): China's Algorithms of Repression","https://www.hrw.org/report/2019/05/01/chinas-algorithms-repression/reverse-engineering-xinjiang-police-mass"),L("USCIRF: China","https://www.uscirf.gov/countries/china")],clauses=["am1-religion","am4","am5-due","am14"],themes=["surveillance","religion"]),
 dict(id="hong-kong-nsl",title="Hong Kong National Security Law",country="Hong Kong (China)",years="2020–present",year=2020,
  summary="Beijing imposed the National Security Law on Hong Kong in 2020. The State Department reports arbitrary arrests under the NSL and related laws. The annual Tiananmen vigil was outlawed and its organizers were jailed.",
  cost="Political opposition, protest and independent media were dismantled (U.S. State Dept. 2023 report; Britannica).",
  sources=[L("U.S. State Dept.: 2023 Human Rights Report, Hong Kong","https://www.state.gov/reports/2023-country-reports-on-human-rights-practices/china/hong-kong/"),L("Britannica: Tiananmen (vigil ban after 2020 law)",BR+"event/Tiananmen-Square-incident")],clauses=["am1-speech","am1-assembly","art4-s4","am6"],themes=["press","elections","sovereignty"]),
 dict(id="apple-daily",title="Apple Daily forced to close",country="Hong Kong (China)",years="2021",year=2021,
  summary="National security police froze the assets of Apple Daily, Hong Kong's largest pro-democracy newspaper, and arrested managers and staff for 'endangering national security'. The paper closed on June 24, 2021.",
  cost="Amnesty International called it 'the blackest day for media freedom in Hong Kong's recent history'.",
  sources=[L("Amnesty International: Apple Daily closure","https://www.amnesty.org/en/latest/news/2021/06/hong-kong-apple-daily-closure/")],clauses=["am1-speech","am5-takings"],themes=["press"]),
 dict(id="cuba-2021",title="Cuba's July 11 protests crushed",country="Cuba",years="2021",year=2021,
  summary="Thousands of Cubans protested on July 11, 2021. The government cut internet access nationwide and arrested critics and journalists on their way to demonstrations. HRW documented abuses in detention, including of minors.",
  cost="More than 1,000 people, mostly peaceful demonstrators or bystanders, were detained (HRW World Report 2022).",
  sources=[L("HRW World Report 2022: Cuba","https://www.hrw.org/world-report/2022/country-chapters/cuba")],clauses=["am1-assembly","am1-speech","am6","am5-due"],themes=["elections","press"]),
 dict(id="venezuela-2024",title="Venezuela's disputed election and crackdown",country="Venezuela",years="2024",year=2024,
  summary="After the electoral council announced on July 29, 2024 that Nicolás Maduro had been re-elected, international observers raised serious doubts and thousands protested. The government responded with a brutal crackdown on protesters and voters.",
  cost="HRW received credible allegations that 23 protesters or bystanders and one guardsman were killed, most on July 29–30 (HRW).",
  sources=[L("HRW: Venezuela, brutal crackdown on protesters, voters","https://www.hrw.org/news/2024/09/04/venezuela-brutal-crackdown-protesters-voters"),L("HRW World Report 2024: Venezuela","https://www.hrw.org/world-report/2024/country-chapters/venezuela")],clauses=["art4-s4","am15","am1-assembly"],themes=["elections","property"]),
 dict(id="nyc-police-station",title="Secret PRC 'police station' in Manhattan",country="United States (PRC operation)",years="2022–2023",year=2023,
  summary="In April 2023 the Justice Department charged two men with operating an illegal overseas 'police station' in Manhattan's Chinatown for China's Ministry of Public Security. It was part of a wider pattern Freedom House documents as transnational repression: governments reaching across borders to silence diaspora critics.",
  cost="Diaspora communities inside the US were targeted for intimidation (DOJ; Freedom House).",
  sources=[L("U.S. Dept. of Justice press release","https://www.justice.gov/opa/pr/two-arrested-operating-illegal-overseas-police-station-chinese-government"),L("Freedom House: Transnational Repression","https://freedomhouse.org/report/transnational-repression")],clauses=["art4-s4","am1-speech","am4","art6"],themes=["surveillance","influence","sovereignty"]),
 dict(id="tech-transfer-301",title="USTR Section 301 findings on forced technology transfer",country="China / United States",years="2018",year=2018,
  summary="The US Trade Representative's 2018 Section 301 investigation documented Chinese government acts, policies and practices related to technology transfer, intellectual property and innovation. These included joint-venture requirements and state-directed acquisitions under industrial plans such as Made in China 2025.",
  cost="The report found unreasonable practices that burden US commerce and led to tariff action (USTR).",
  sources=[L("USTR: Section 301 report (2018, PDF)","https://www.ustr.gov/sites/default/files/Section%20301%20FINAL.PDF")],clauses=["art1-s8-commerce","art1-s8-ip"],themes=["economic"]),
 dict(id="confucius-institutes",title="Senate investigation of Confucius Institutes",country="United States",years="2019",year=2019,
  summary="A bipartisan Senate Permanent Subcommittee on Investigations report examined China's impact on the US education system through Chinese-government-funded Confucius Institutes. It found more than 100 of them in the United States and raised concerns about transparency and academic freedom.",
  cost="The report recommended reforms, and many institutes later closed (Senate PSI report).",
  sources=[L("Senate PSI: China's Impact on the U.S. Education System (2019, PDF)","https://www.hsgac.senate.gov/wp-content/uploads/imo/media/doc/PSI%20Report%20China's%20Impact%20on%20the%20US%20Education%20System.pdf")],clauses=["am1-speech","am10"],themes=["influence","education"]),
]
THEMES = {
 "property": dict(title="Private property and the free economy",clauses=["am5-takings","am5-due","am14"],
   text="If this objective advances toward state or collective ownership, the line of defense is the 5th Amendment's guarantee that private property cannot be taken without due process and just compensation. Where regimes abolished private ownership by force (the USSR, Cuba, Cambodia), famine, shortages and repression followed."),
 "press": dict(title="Free speech and a free press",clauses=["am1-speech","art1-s9-habeas"],
   text="Where a ruling party controls the narrative, the casualties are independent newspapers, dissident writers and citizens' right to criticize. The 1st Amendment forbids Congress from abridging speech or the press, and that line holds only if Americans use it."),
 "religion": dict(title="Freedom of religion",clauses=["am1-religion"],
   text="Communist states from the USSR to the PRC have treated faith as a rival to the party: confiscating church property, jailing clergy and detaining believers. The 1st Amendment protects free exercise from government interference."),
 "surveillance": dict(title="Privacy, due process and the surveillance state",clauses=["am4","am5-due","am6"],
   text="'Holistic' security doctrines in one-party states have produced informant networks, mass data collection and detention without trial. The 4th, 5th and 6th Amendments require warrants, due process and public jury trials."),
 "elections": dict(title="Self-government and the republican form",clauses=["art4-s4","am15","am1-assembly","am10"],
   text="Where one party captured the machinery of elections and banned opposition (Cuba, 1948–89 Eastern Europe, Hong Kong after 2020, Venezuela in 2024), citizens lost the vote that counted. The Constitution guarantees every state a republican form of government."),
 "sovereignty": dict(title="Common defense and national sovereignty",clauses=["preamble","art4-s4","art6","art2-oath"],
   text="Communist powers have used force to settle 'reunification' and 'internal affairs' (Hungary 1956, Czechoslovakia 1968, Tibet, Hong Kong). The Preamble's 'common defence' and Article IV's promise to protect against invasion frame America's stake."),
 "economic": dict(title="Commerce, innovation and economic security",clauses=["art1-s8-commerce","art1-s8-ip"],
   text="State-directed industrial plans paired with forced technology transfer move American inventions and jobs abroad. The Constitution gives Congress power over foreign commerce and secures inventors' rights in their discoveries."),
 "labor": dict(title="Free labor and free association",clauses=["am13","am1-assembly"],
   text="In communist states, unions became arms of the party, and independent unions such as Poland's Solidarity were banned. Forced labor (the Gulag, the Khmer Rouge) was the extreme. The 13th Amendment forbids involuntary servitude, and the 1st protects free association."),
 "influence": dict(title="Foreign influence on American soil",clauses=["art6","am1-speech","am10"],
   text="United-front work abroad has included secret 'police stations' and pressure on diaspora critics and campuses. Americans' constitutional rights, including those of Chinese-American communities, apply on US soil and must be defended there."),
 "education": dict(title="Schools and the next generation",clauses=["am1-speech","am10"],
   text="Communist movements targeted schools first: Soviet atheism lessons, Mao closing schools during the Cultural Revolution. Under the 10th Amendment, education remains with the states and the people."),
}
CAVEAT = ("Site analysis and projection, not reported fact. Democracies have debated or adopted versions of some of these policies through elections, "
          "without these outcomes. History's warning applies where such aims are pursued through one-party control and the end of constitutional limits, "
          "which the CPUSA program names as its end goal ('socialism, then communism') and the CCP practices today.")
GOAL_THEMES = {
 "ccp-taiwan":["sovereignty","elections"],"ccp-pla-2027":["sovereignty"],"ccp-2035":["property","economic"],"ccp-scitech":["economic"],
 "ccp-chips":["economic"],"ccp-future-industries":["economic","surveillance"],"ccp-consumption":["economic"],"ccp-mic2025":["economic"],
 "ccp-mic-components":["economic"],"ccp-bri":["sovereignty","economic"],"ccp-digital-rmb":["surveillance","property"],
 "ccp-global-initiatives":["sovereignty","influence"],"ccp-anti-hegemony":["economic","sovereignty"],"ccp-foreign-investment":["economic"],
 "ccp-carbon":["economic"],"ccp-food-security":["property"],"ccp-hong-kong":["elections","press"],"ccp-overseas":["influence","surveillance"],
 "ccp-soft-power":["press","influence","education"],"ccp-party-leadership":["elections","press","religion"],"ccp-national-security":["surveillance","press"],
 "ccp-aerospace":["economic","sovereignty"],
 "cpusa-m4a":["property"],"cpusa-social-security":["property"],"cpusa-min-wage":["labor","property"],"cpusa-unions":["labor"],
 "cpusa-jobs-guarantee":["labor","property"],"cpusa-tax":["property"],"cpusa-public-ownership":["property"],"cpusa-electoral-college":["elections"],
 "cpusa-rcv":["elections"],"cpusa-vra":["elections"],"cpusa-immigrants":["elections"],"cpusa-money-politics":["press","elections"],
 "cpusa-filibuster":["elections"],"cpusa-military-budget":["sovereignty"],"cpusa-cuba":["sovereignty","elections"],
 "cpusa-china-cold-war":["sovereignty","influence"],"cpusa-nato":["sovereignty"],"cpusa-gaza":["sovereignty"],"cpusa-climate":["property","economic"],
 "cpusa-student-debt":["property","education"],"cpusa-housing":["property"],"cpusa-policing":["surveillance","elections"],"cpusa-roe":["elections"],
 "cpusa-dc-statehood":["elections"],"cpusa-socialism":["property","religion","press","elections"],
}
GOAL_EXTRA_CLAUSES = {"cpusa-electoral-college":["art2-oath"],"cpusa-filibuster":["art1-s1"],"cpusa-dc-statehood":["art3-s1","art1-s1"],
 "cpusa-policing":["am14"],"cpusa-roe":["am10","am14"],"cpusa-immigrants":["am14"],"cpusa-vra":["am14"],"ccp-overseas":["am14"],
 "cpusa-tax":["art1-s1"],"cpusa-military-budget":["preamble"],"cpusa-unions":["art1-s8-commerce"],"cpusa-min-wage":["art1-s8-commerce"]}
AREA_CLAUSES = {"dm-religion":["am1-religion"],"dm-education":["am10","am1-speech"],"dm-social":["am1-assembly","am9"],
 "dm-power":["art4-s4","art1-s1","am10"],"dm-labor":["am13","am1-assembly"],"dm-law":["am4","am5-due","am6","am2","am14"],"dm-media":["am1-speech"]}
AREA_THEMES = {"dm-religion":["religion"],"dm-education":["education"],"dm-social":["press"],"dm-power":["elections"],"dm-labor":["labor"],
 "dm-law":["surveillance"],"dm-media":["press"]}

def pick_events(themes, n=4):
    out = []
    for t in themes:
        for h in H:
            if t in h["themes"] and h["id"] not in out: out.append(h["id"]); break
    for t in themes:
        for h in H:
            if len(out) >= n: break
            if t in h["themes"] and h["id"] not in out: out.append(h["id"])
    return out[:n] if len(out) >= 2 else (out + [h["id"] for h in H if h["id"] not in out])[:2]

def verify():
    txt = ""
    for f in ("const", "bor", "am"):
        p = f"/tmp/pt/{f}.txt"
        if os.path.exists(p): txt += re.sub(r"\s+", " ", open(p).read())
    if not txt: return None
    norm = lambda s: re.sub(r"\s+", " ", s.replace("—", "").replace("\u2014", "")).strip()
    T = norm(txt); bad = [pid for pid, _, t, _ in P if norm(t.strip('"')) not in T]
    return bad

def main():
    goals = json.load(open(os.path.join(DATA, "goals.json")))["goals"]
    areas = json.load(open(os.path.join(DATA, "demoralization.json")))["areas"]
    gmap = {}
    for g in goals:
        th = GOAL_THEMES.get(g["id"], ["elections"])
        cl = []
        for t in th:
            for c in THEMES[t]["clauses"]:
                if c not in cl: cl.append(c)
        for c in GOAL_EXTRA_CLAUSES.get(g["id"], []):
            if c not in cl: cl.insert(0, c)
        gmap[g["id"]] = {"clauses": cl[:5], "themes": th, "history": pick_events(th)}
    amap = {a["id"]: {"clauses": AREA_CLAUSES.get(a["id"], []), "history": pick_events(AREA_THEMES.get(a["id"], []), 3)} for a in areas}
    bad = verify()
    provisions = [{"id": pid, "name": nm, "text": t, "source_url": src, "also": CC} for pid, nm, t, src in P]
    json.dump({"note": "Exact text from the National Archives transcriptions (public domain), spelling as in the original. Mapping of goals and areas to clauses is the site's analysis.",
               "verified_against_archives_gov": bad == [] if bad is not None else "not run", "provisions": provisions,
               "goal_map": gmap, "area_map": amap}, open(os.path.join(DATA, "constitution.json"), "w"), indent=1, ensure_ascii=False)
    for h in H:
        h["goals"] = [gid for gid, m in gmap.items() if h["id"] in m["history"]]
    json.dump({"note": "Historical examples with sources (each URL checked to load on 2026-12-04; Britannica pages verified via fetch because the site blocks curl).",
               "caveat": CAVEAT, "themes": THEMES, "events": sorted(H, key=lambda h: h["year"])},
              open(os.path.join(DATA, "history.json"), "w"), indent=1, ensure_ascii=False)
    print("provisions", len(P), "events", len(H), "clause-verify-missing", bad)

if __name__ == "__main__": main()
