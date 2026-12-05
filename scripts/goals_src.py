# Source of truth for data/goals.json. Each goal quotes its primary source verbatim
# (verified by scripts/verify_sources.py against the downloaded document text).
import json, os
CN = ["China","Chinese","Beijing","Xi Jinping","CCP","Communist Party of China","PRC","Huawei","Taiwan"]
G = []
def g(id, party, title, desc, cat, kw, src, quote, ctx=None):
    G.append(dict(id=id, party=party, title=title, description=desc, category=cat, keywords=kw,
                  context=ctx or [], source=src, quote=quote))
# ---------------- CCP ----------------
g("ccp-taiwan","CCP","Taiwan reunification, not ruling out force","The Party pledges to pursue 'complete reunification' with Taiwan, preferring peaceful means but refusing to rule out force.","Taiwan",
  ["Taiwan","Taiwan Strait","cross-Strait","Taiwan independence","Lai Ching-te"],"ccp20",
  "we will never promise to renounce the use of force, and we reserve the option of taking all measures necessary", CN+["PLA"])
g("ccp-pla-2027","CCP","PLA centenary goal by 2027; world-class military","Hit the People's Liberation Army's 2027 centenary modernization goals and raise the armed forces to world-class standards.","military",
  ["PLA","People's Liberation Army","Chinese military","Chinese navy","Chinese warships","Chinese aircraft carrier","China's military","nuclear arsenal"],"ccp20",
  "Achieving the goals for the centenary of the People's Liberation Army in 2027 and more quickly elevating our people's armed forces to world-class standards", CN)
g("ccp-2035","CCP","Basic socialist modernization by 2035","Two-step plan: basically realize socialist modernization by 2035 and reach per-capita GDP of a mid-level developed country, then a 'great modern socialist country' by mid-century.","economy",
  ["Chinese economy","China's economy","China economy","China GDP","China's growth","economic growth"],"ccp20",
  "Basically realize socialist modernization from 2020 through 2035", CN)
g("ccp-scitech","CCP","Self-reliance in science and technology","Join the world's most innovative countries with 'great self-reliance and strength in science and technology'.","tech",
  ["self-reliance","Chinese tech","China tech","tech rivalry","tech race","innovation","DeepSeek","Huawei"],"ccp20",
  "Join the ranks of the world's most innovative countries, with great self-reliance and strength in science and technology", CN)
g("ccp-chips","CCP","Decisive breakthroughs in chips and core technologies","Use 'unconventional measures' to achieve breakthroughs in integrated circuits, machine tools, high-end equipment, basic software and advanced materials.","tech",
  ["chip","chips","semiconductor","semiconductors","chipmaker","SMIC","Nvidia","export controls","lithography"],"fyp15",
  "adopt unconventional measures to drive decisive breakthroughs in core technologies across entire chains in key fields such as integrated circuits", CN)
g("ccp-future-industries","CCP","Future industries: AI, quantum, 6G, fusion","Foster new growth drivers in quantum technology, biomanufacturing, hydrogen and fusion power, brain-computer interfaces, embodied AI and 6G.","tech",
  ["artificial intelligence","AI","quantum","6G","humanoid","robot","robots","robotics","fusion","brain-computer"],"fyp15",
  "quantum technology, biomanufacturing, hydrogen and nuclear fusion power, brain-computer interfaces, embodied artificial intelligence (AI), and 6G mobile communications", CN)
g("ccp-consumption","CCP","Raise household consumption's share of GDP","Make domestic demand the main engine of growth, with a notable increase in household consumption as a share of GDP.","economy",
  ["consumer spending","consumption","retail sales","stimulus","deflation","property crisis","domestic demand"],"fyp15",
  "achieve a notable increase in household consumption as a share of GDP", CN)
g("ccp-mic2025","CCP","Made in China 2025: manufacturing powerhouse","Become a manufacturing powerhouse that leads global manufacturing by the PRC's centenary (2049); MIC2025 is the first ten-year action plan.","manufacturing",
  ["Made in China 2025","manufacturing","factories","factory","overcapacity","electric vehicles","EV","EVs","BYD","shipbuilding","steel"],"mic2025",
  "把我国建设成为引领世界制造业发展的制造强国", CN)
g("ccp-mic-components","CCP","70% self-sufficiency in core components and materials","MIC2025 targets 70% domestic self-sufficiency in core basic components and key basic materials by 2025.","supply chains",
  ["supply chain","supply chains","rare earth","rare earths","critical minerals","magnets","gallium","germanium","decoupling","de-risking"],"mic2025",
  "到2025年，70%的核心基础零部件、关键基础材料实现自主保障", CN)
g("ccp-bri","CCP","High-quality Belt and Road cooperation","Deepen Belt and Road connectivity with partner countries, in infrastructure as well as rules and standards.","foreign policy",
  ["Belt and Road","BRI","Chinese loans","Chinese investment","debt trap","Panama Canal","ports"],"fyp15",
  "Pursuing high-quality Belt and Road cooperation", CN)
g("ccp-digital-rmb","CCP","Steadily develop the digital renminbi","Build secure financial infrastructure and steadily develop the digital RMB; make Shanghai an international financial center.","finance",
  ["digital yuan","e-CNY","yuan","renminbi","de-dollarization","dedollarization","CIPS","BRICS currency"],"fyp15",
  "the digital Renminbi (RMB) should be steadily developed")
g("ccp-global-initiatives","CCP","Global Development / Security Initiatives","Promote Xi's Global Development Initiative and Global Security Initiative and a 'human community with a shared future'.","foreign policy",
  ["Global Security Initiative","Global Development Initiative","Global Governance Initiative","Wang Yi","Chinese diplomacy","shared future","SCO summit","Shanghai Cooperation Organization"],"ccp20",
  "China has put forward the Global Development Initiative and the Global Security Initiative")
g("ccp-anti-hegemony","CCP","Oppose 'hegemonism', unilateralism and protectionism","Stand against 'hegemonism and power politics' and oppose unilateralism, protectionism and 'bullying' - language aimed largely at US trade and sanctions policy.","trade",
  ["tariff","tariffs","trade war","sanctions","trade deal","trade talks","entity list","hegemony","hegemonism"],"ccp20",
  "We have taken a clear-cut stance against hegemonism and power politics in all their forms", CN)
g("ccp-foreign-investment","CCP","Attract foreign investment; shorten negative list","Attract foreign capital by easing market access and shortening the negative list for foreign investment.","trade",
  ["foreign investment","market access","US companies","American companies","Boeing","Apple","Tesla","joint venture"],"fyp15",
  "shortening the negative list for foreign investment", CN)
g("ccp-carbon","CCP","Peak carbon emissions before 2030","Achieve peak carbon emissions before 2030 'as scheduled' and build a new clean, low-carbon energy system.","environment",
  ["carbon emissions","emissions","climate","solar","wind power","coal","clean energy","net zero","carbon neutrality"],"fyp15",
  "the goal of peaking carbon emissions before 2030 should be achieved as scheduled", CN)
g("ccp-food-security","CCP","Food security and the farmland red line","Reinforce food security and keep total farmland above a 120-million-hectare red line.","agriculture",
  ["soybean","soybeans","grain","farm purchases","agricultural purchases","farmers","food security","farmland"],"ccp20",
  "China's total area of farmland does not fall below the redline of 120 million hectares", CN)
g("ccp-hong-kong","CCP","'One Country, Two Systems' in Hong Kong and Macao","Implement One Country, Two Systems under central-government 'overall jurisdiction', including the Hong Kong national security law.","Hong Kong",
  ["Hong Kong","Jimmy Lai","Macao","Macau"],"fyp15",
  "We must resolutely implement the policy of One Country, Two Systems")
g("ccp-overseas","CCP","Work with Chinese nationals overseas; united front","Strengthen 'work related to Chinese nationals overseas' and expand the 'patriotic united front'.","influence",
  ["united front","overseas police station","transnational repression","Chinese influence","foreign agent","Chinese students","influence operation"],"ccp20",
  "We will improve and strengthen our work related to Chinese nationals overseas to give shape to a powerful joint force", CN)
g("ccp-soft-power","CCP","Raise China's soft power and cultural appeal","Increase the appeal of Chinese culture and see a 'continued rise in China's soft power'.","media & culture",
  ["soft power","TikTok","CGTN","Confucius Institute","propaganda","Chinese state media","disinformation","RedNote"],"fyp15",
  "the appeal of Chinese culture and a continued rise in China's soft power", CN)
g("ccp-party-leadership","CCP","Uphold Communist Party leadership","The first 'essential requirement' of Chinese modernization is upholding the leadership of the Communist Party of China.","governance",
  ["Chinese Communist Party","Communist Party of China","CCP","Politburo","plenum","Xi Jinping","Central Committee","Central Military Commission"],"ccp20",
  "upholding the leadership of the Communist Party of China and socialism with Chinese characteristics")
g("ccp-national-security","CCP","Holistic approach to national security","Apply a 'holistic approach to national security' and resolutely safeguard sovereignty, security and development interests.","security",
  ["espionage","spy","spies","hackers","hacking","cyberattack","Salt Typhoon","Volt Typhoon","national security"],"ccp20",
  "We have applied a holistic approach to national security", CN)
g("ccp-aerospace","CCP","Strength in manufacturing, aerospace and cyberspace","Boost China's strength in manufacturing, product quality, aerospace, transportation and cyberspace; develop the low-altitude economy.","tech",
  ["space station","Tiangong","lunar","moon","rocket","satellite","satellites","aerospace","drone","drones","low-altitude"],"fyp15",
  "work faster to boost China's strength in manufacturing, product quality, aerospace, transportation, and cyberspace", CN)
# ---------------- CPUSA ----------------
g("cpusa-m4a","CPUSA","Medicare for All","A free, universal Medicare-for-All healthcare system.","healthcare",
  ["Medicare for All","single-payer","universal health care","universal healthcare","public option","health insurance","ACA subsidies","Obamacare"],"cpusa_platform24",
  "We need a Medicare-for-all healthcare system that is free to all Americans.")
g("cpusa-social-security","CPUSA","Scrap the cap; expand Social Security","Lift the Social Security payroll-tax cap, tax unearned income, and expand benefits; oppose privatization and Medicare Advantage.","healthcare",
  ["Social Security","Medicare Advantage","payroll tax","Medicaid","Medicaid cuts","retirement benefits"],"cpusa_platform24",
  "on the Social Security tax, extend the tax to unearned income")
g("cpusa-min-wage","CPUSA","$25 federal minimum and tipped wage","Raise the federal minimum and tipped wage to $25 an hour.","labor",
  ["minimum wage","tipped wage","living wage","no tax on tips","wage increase"],"cpusa_platform24",
  "We support increasing the federal minimum and tipped wage to $25 an hour")
g("cpusa-unions","CPUSA","Right to unionize; pro-union labor law","Guarantee the right to form and join a union free from interference; labor laws that encourage organizing; stop right-to-work laws.","labor",
  ["labor union","labor unions","unionize","unionization","union drive","union workers","union members","PRO Act","NLRB","right-to-work","collective bargaining","workers strike","on strike","Teamsters","UAW"],"cpusa_program",
  "The right to form and join a union free from interference or retaliation")
g("cpusa-jobs-guarantee","CPUSA","Federal jobs guarantee","A federal jobs guarantee providing union jobs in a green, peace-oriented economy, funded by taxing the 'financial oligarchy'.","labor",
  ["jobs guarantee","job guarantee","public works","federal jobs","layoffs","unemployment","automation"],"cpusa_labor26",
  "federal jobs guarantee to provide union jobs building a green, peace-oriented economy")
g("cpusa-tax","CPUSA","Raise the corporate tax rate to 90%","Raise the top corporate tax rate to 90% and tax the rich to fund housing, healthcare and childcare.","taxes",
  ["corporate tax","tax the rich","billionaire tax","wealth tax","tax cuts","millionaire tax","tax hike","tax bill"],"cpusa_platform24",
  "The corporate tax rate should be raised to 90%")
g("cpusa-public-ownership","CPUSA","Public ownership; nationalize big banks","Grow public ownership of industries and nationalize 'too big to fail' banks.","economy",
  ["too big to fail","nationalize","nationalization","public ownership","public bank","bank bailout","state ownership","government stake"],"cpusa_program",
  "the growth of public ownership of industries; nationalization of")
g("cpusa-electoral-college","CPUSA","Abolish the Electoral College","Eliminate the Electoral College and elect the President by direct popular vote.","elections",
  ["Electoral College","National Popular Vote","popular vote"],"cpusa_program",
  "Eliminate the Electoral College, institute direct elections for President and Vice-President.")
g("cpusa-rcv","CPUSA","Ranked-choice voting and proportional representation","Adopt ranked-choice voting, proportional representation and fusion voting.","elections",
  ["ranked-choice","ranked choice","proportional representation","fusion voting","open primaries"],"cpusa_program",
  "Implement ranked-choice voting")
g("cpusa-vra","CPUSA","Restore the Voting Rights Act; end gerrymandering","Restore and expand the Voting Rights Act, end gerrymandering via non-partisan commissions, end voter purges.","elections",
  ["Voting Rights Act","John Lewis Voting Rights","gerrymander","gerrymandering","redistricting","voter ID","voter purge","voter rolls","mail-in voting","mail ballots"],"cpusa_program",
  "Restore and expand the protections of the Voting Rights Act")
g("cpusa-immigrants","CPUSA","Citizenship path; noncitizen local voting","Provide a pathway to citizenship and let non-citizen immigrants vote in local elections.","immigration",
  ["pathway to citizenship","noncitizen voting","non-citizen voting","noncitizens","DACA","Dreamers","deportation","deportations","ICE","immigration raids","amnesty"],"cpusa_program",
  "Provide a pathway to citizenship for immigrants; enable non-citizen immigrants to vote in local elections.")
g("cpusa-money-politics","CPUSA","Reverse Citizens United; public financing","Reverse Citizens United and establish public financing of all elections.","elections",
  ["Citizens United","campaign finance","super PAC","dark money","public financing"],"cpusa_program",
  "establishing public financing of all elections")
g("cpusa-filibuster","CPUSA","End the filibuster","End the Senate filibuster so no supermajority is required for legislation.","government",
  ["filibuster","nuclear option","supermajority"],"cpusa_program",
  "End the filibuster")
g("cpusa-military-budget","CPUSA","Cut the military budget by at least 50%","Cut the military budget by at least half and 'move the money' to community needs.","military",
  ["defense budget","military budget","Pentagon budget","NDAA","defense spending","military spending","Golden Dome"],"cpusa_platform24",
  "We need to cut the military budget by at least 50%")
g("cpusa-cuba","CPUSA","End the Cuba blockade","End the US embargo of Cuba and normalize diplomatic relations.","foreign policy",
  ["Cuba","Cuban","Havana"],"cpusa_platform24",
  "The blockade must be ended")
g("cpusa-china-cold-war","CPUSA","Oppose the 'Cold War 2.0' against China","Oppose the US-led 'Cold War 2.0' against China, Cuba and others; promote non-interference.","foreign policy",
  ["Cold War","China hawk","China hawks","decoupling","US-China","U.S.-China","China tariffs","China policy"],"cpusa_res32",
  "to oppose the U.S.-led Cold War 2.0 against China, Cuba, and other countries")
g("cpusa-nato","CPUSA","Reverse NATO expansion","Reverse NATO's expansion, leading to dissolving the alliance.","foreign policy",
  ["NATO","NATO expansion","NATO allies"],"cpusa_platform24",
  "NATO's ongoing expansion must be reversed leading to dissolving the military block.")
g("cpusa-gaza","CPUSA","Gaza ceasefire; end military aid to Israel","An immediate, permanent ceasefire in Gaza and an end to US military aid to Israel.","foreign policy",
  ["Gaza","Gaza ceasefire","military aid to Israel","arms to Israel","Israel aid","Hamas","West Bank"],"cpusa_platform24",
  "We demand an immediate and permanent ceasefire in Gaza and an end to military aid to Israel.")
g("cpusa-climate","CPUSA","Green New Deal / end fossil fuel dependence","Net-zero emissions, renewable energy, green jobs and an end to fossil-fuel dependence with a just transition.","environment",
  ["Green New Deal","climate change","renewable energy","fossil fuel","fossil fuels","clean energy","net-zero","net zero","just transition","offshore wind","EPA"],"cpusa_platform24",
  "net-zero emissions and renewable energy, green jobs")
g("cpusa-student-debt","CPUSA","Cancel all student debt; free college","Cancel all student debt and make undergraduate college free.","education",
  ["student debt","student loan","student loans","loan forgiveness","free college","tuition-free","Department of Education"],"cpusa_platform24",
  "The CPUSA demands the cancellation of all student debt")
g("cpusa-housing","CPUSA","Housing for people, not profit","End evictions and foreclosures and provide safe, affordable housing to all.","housing",
  ["eviction","evictions","affordable housing","rent control","homelessness","homeless","foreclosure","foreclosures","housing crisis","tenants","rent prices","housing costs"],"cpusa_res32",
  "ending evictions and foreclosures, and providing safe, affordable housing to all")
g("cpusa-policing","CPUSA","End qualified immunity; community control of police","Eliminate qualified immunity and institute community control of police.","policing",
  ["qualified immunity","police reform","police violence","police brutality","civilian review board","police shooting","George Floyd","National Guard"],"cpusa_platform24",
  "We support efforts in Congress to eliminate qualified immunity for police officers.")
g("cpusa-roe","CPUSA","Codify Roe v. Wade","Have Congress and the President codify Roe v. Wade into federal law.","reproductive rights",
  ["Roe v. Wade","abortion","reproductive rights","mifepristone","abortion pill"],"cpusa_platform24",
  "support having Congress and the President codify Roe v. Wade into law")
g("cpusa-dc-statehood","CPUSA","D.C. statehood and court reform","Adopt D.C. statehood and reverse 'ultra-right domination' of the Supreme Court and judiciary.","government",
  ["D.C. statehood","DC statehood","court packing","term limits for justices","Supreme Court reform"],"cpusa_elect24",
  "adopting D.C. Statehood")
g("cpusa-socialism","CPUSA","Socialism, then communism","The program's stated ultimate goal: the revolutionary transformation of society toward socialism and then communism.","ideology",
  ["socialism","socialist","democratic socialist","communism","communist","Marxist"],"cpusa_program",
  "toward socialism and then communism")

if __name__ == "__main__":
    src = json.load(open(os.path.join(os.path.dirname(__file__), "..", "data", "sources.json")))
    for x in G:
        s = src[x["source"]]; x["citation"] = {"title": s["title"], "url": s["url"], "publisher": s["publisher"]}
    json.dump({"generated_note":"Goals curated from each party's own published documents; quotes verified against source text.","goals":G},
              open(os.path.join(os.path.dirname(__file__), "..", "data", "goals.json"),"w"), indent=1, ensure_ascii=False)
    from collections import Counter; print(Counter(x["party"] for x in G))
