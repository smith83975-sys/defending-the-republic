#!/usr/bin/env python3
"""Curated 'who controls it' layer for the ownership map (data/ownership_controllers.json).
The app overlays this on data/ownership.json, so a monthly rebuild of ownership.json never wipes it.
Labels: DOCUMENTED = primary source (SEC filing, company release or page); REPORTED = credible press only;
UNPROVEN = ownership not published in a source we could open. Never describe an owner by religion or ethnicity."""
import json, os, datetime
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
CHK = "2026-12-04"
def S(t, u): return dict(title=t, url=u)
PX = {  # SEC proxy statements read on CHK
 "disney": S("Disney 2026 proxy statement (DEF 14A, filed Jan. 22, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/1744489/000174448926000013/dis-20260122.htm"),
 "tday": S("USA TODAY Co. 2026 proxy statement (DEF 14A, filed Apr. 17, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/1579684/000157968426000022/gci-20260417.htm"),
 "nyt": S("NYT Co. 2026 proxy statement (DEF 14A, filed Mar. 13, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/71691/000007169126000016/nyt-20260313.htm"),
 "fox": S("Fox Corp. 2026 proxy statement (DEF 14A, filed Sept. 17, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/1754301/000162828026062480/fox-20260917.htm"),
 "newscorp": S("News Corp 2026 proxy statement (DEF 14A, filed Sept. 23, 2026)", "https://www.sec.gov/Archives/edgar/data/1564708/000110465926109969/tm2624691-1_def14a.htm"),
 "comcast": S("Comcast 2026 proxy statement (DEF 14A, filed Apr. 24, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/1166691/000119312526177138/cmcsa-20260424.htm"),
 "nexstar": S("Nexstar 2026 proxy statement (DEF 14A, filed Apr. 30, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/1142417/000114241726000016/nxst-20260430.htm"),
 "versant": S("Versant 2026 proxy statement (DEF 14A, filed Apr. 23, 2026), beneficial ownership table", "https://www.sec.gov/Archives/edgar/data/2067876/000206787626000019/vsnt-20260422.htm"),
 "newsmax": S("Newsmax 2026 proxy statement (DEF 14A, filed Mar. 27, 2026)", "https://www.sec.gov/Archives/edgar/data/2026478/000202647826000033/nmax-20260327.htm"),
}
def H(name, pct, cls, src): return dict(name=name, pct=pct, cls=cls, src=src["url"])
OWN = {
 "ap": dict(controller="No single owner: a member cooperative owned by its U.S. newspaper and broadcast members", label="DOCUMENTED", basis="AP describes itself as an independent, not-for-profit news cooperative.", sources=[S("AP: about", "https://www.ap.org/about/")], people=[]),
 "thomson": dict(controller="The Thomson family, through The Woodbridge Company (majority shareholder)", label="DOCUMENTED", basis="Thomson Reuters' company history and SEC filings name The Woodbridge Company as the controlling shareholder; Woodbridge is the Thomson family holding company.", people=["David Thomson"]),
 "disney": dict(controller="Widely held: no controlling shareholder or family", label="DOCUMENTED", basis="One class of common stock. Holders above 5% in the Jan. 2026 proxy are listed.", holders=[H("The Vanguard Group", "8.5%", "common", PX["disney"]), H("BlackRock, Inc.", "6.9%", "common", PX["disney"])], extra=[PX["disney"]], people=["Robert A. Iger", "James P. Gorman"], people_note="Chief Executive Officer and Chairman, as named in the Jan. 22, 2026 proxy."),
 "pubmedia": dict(controller="No owner: independent nonprofit organizations", label="DOCUMENTED", basis="NPR and PBS each describe themselves as private, nonprofit organizations on their About pages.", people=[]),
 "newsmaxinc": dict(controller="Christopher Ruddy (founder, chairman and CEO); the company calls itself a 'controlled company' under NYSE rules", label="REPORTED", basis="The 2026 proxy states Newsmax is a 'controlled company' and that Class A shares carry 10 votes (Class B, 1 vote). Mr. Ruddy's controlling position is the company's earlier-sourced description; check the proxy's ownership table for current percentages.", extra=[PX["newsmax"]], people=["Christopher Ruddy"]),
 "nytco": dict(controller="The Ochs-Sulzberger family trust (94.6% of Class B stock, which elects most of the board)", label="DOCUMENTED", basis="Proxy: Class A holders elect 30% of the board and Class B holders elect the rest. The Ochs-Sulzberger Trust holds 738,810 Class B shares (94.6%).", holders=[H("The Vanguard Group", "9.8%", "Class A", PX["nyt"]), H("BlackRock, Inc.", "8.8%", "Class A", PX["nyt"]), H("T. Rowe Price Investment Management", "6.4%", "Class A", PX["nyt"])], extra=[PX["nyt"]], people=["A.G. Sulzberger", "Meredith Kopit Levien"], people_note="Chairman and chief executive, as named in the 2026 proxy."),
 "nash": dict(controller="Jeff Bezos (sole owner of Nash Holdings)", label="REPORTED", basis="The Post reported that Mr. Bezos bought the paper personally in 2013; Nash Holdings is the vehicle he owns. Private company: no filing lists holdings.", people=["Jeff Bezos"]),
 "usatodayco": dict(controller="Widely held: no controlling shareholder (largest holders listed)", label="DOCUMENTED", basis="Holders above 5% in the 2026 proxy.", holders=[H("Two Seas Capital LP et al.", "9.7%", "common", PX["tday"]), H("Apollo Management Holdings GP et al.", "8.3%", "common", PX["tday"]), H("Alta Fundamental Advisers LLC", "7.6%", "common", PX["tday"]), H("BlackRock, Inc.", "7.3%", "common", PX["tday"]), H("The Vanguard Group", "5.8%", "common", PX["tday"]), H("Miller Value Partners / W.H. Miller III Living Trust", "5.2%", "common", PX["tday"])], extra=[PX["tday"]], people=["Michael E. Reed"], people_note="Chair and CEO, as named in the 2026 proxy."),
 "soonshiong": dict(controller="Patrick Soon-Shiong (owner, through Nant Capital)", label="REPORTED", basis="The Los Angeles Times' own 2018 release says he completed the purchase. Private: no filing lists current holdings.", people=["Patrick Soon-Shiong"]),
 "axelspringer": dict(controller="Springer family and CEO Mathias Döpfner (after the 2025 split)", label="DOCUMENTED", basis="Axel Springer's April 2025 release on its new corporate structure.", people=["Friede Springer", "Mathias Döpfner"]),
 "cox": dict(controller="The Cox family (Cox Enterprises is privately held)", label="DOCUMENTED", basis="Cox Enterprises' own release on the Axios purchase; The Washington Post reported the 2022 stake at about 70%.", people=["Alex Taylor"]),
 "nexstar": dict(controller="Widely held: no controlling shareholder (largest holders listed)", label="DOCUMENTED", basis="Holders above 5% in the 2026 proxy.", holders=[H("The Vanguard Group", "11.0%", "common", PX["nexstar"]), H("BlackRock, Inc.", "10.5%", "common", PX["nexstar"]), H("Perry A. Sook (chairman and CEO)", "6.1%", "common", PX["nexstar"])], extra=[PX["nexstar"]], people=["Perry Sook"]),
 "bloomberglp": dict(controller="Michael R. Bloomberg (majority owner)", label="REPORTED", basis="Bloomberg L.P. says it is majority owned by its founder. Private: no filing lists holdings.", people=["Michael R. Bloomberg"]),
 "iwm": dict(controller="Integrated Whale Media Investments, an investor group (majority since 2014)", label="REPORTED", basis="Reported by The Washington Post in coverage of the failed 2023 sale; individual investors are not named in the sources we read.", people=["Steve Forbes"], people_note="Editor-in-chief; not the controlling owner."),
 "hearst": dict(controller="The Hearst family trust (Hearst Communications is private)", label="DOCUMENTED", basis="Hearst's own About page.", people=[]),
 "alden": dict(controller="Alden Global Capital (hedge fund)", label="REPORTED", basis="Reported by AP and others; private fund, no filing lists holdings.", people=["Randall Smith", "Heath Freeman"]),
 "chatham": dict(controller="Chatham Asset Management (hedge fund) took over McClatchy in 2020", label="DOCUMENTED", basis="McClatchy's own release on the acquisition.", people=["Anthony Melchiorre"]),
 "smithdd": dict(controller="David D. Smith (executive chairman of Sinclair), personally", label="REPORTED", basis="Reported by AP when he bought the paper in 2024.", people=["David D. Smith"]),
 "henry": dict(controller="John W. Henry and Linda Pizzuti Henry", label="DOCUMENTED", basis="The New York Times Co. release announcing the 2013 sale to John Henry; the Henrys remain the owners per the Globe.", people=["John W. Henry", "Linda Pizzuti Henry"]),
 "lenfest": dict(controller="No owner: a nonprofit (the Lenfest Institute) owns the paper", label="DOCUMENTED", basis="Lenfest Institute About page.", people=[]),
 "blethen": dict(controller="The Blethen family (family-owned since 1896)", label="DOCUMENTED", basis="Seattle Times masthead and About pages.", people=["Frank Blethen"]),
 "taylor": dict(controller="Glen Taylor (owner since 2014)", label="REPORTED", basis="CBS Minnesota report on the sale.", people=["Glen Taylor"]),
 "poynter": dict(controller="No owner: The Poynter Institute (nonprofit) owns the paper", label="DOCUMENTED", basis="Poynter About page.", people=[]),
 "nwc": dict(controller="Operations Holdings and News World Communications (private companies)", label="REPORTED", basis="Founded in 1976 by Sun Myung Moon of the Unification Church; ownership has changed since, and the current holders are not published in a source we could open. Cited as corporate history only.", people=[]),
 "buzzfeed": dict(controller="Jonah Peretti (holds the super-voting Class B shares)", label="DOCUMENTED", basis="BuzzFeed's SEC proxy filings.", people=["Jonah Peretti"]),
 "anschutz": dict(controller="Philip Anschutz (Clarity Media Group)", label="REPORTED", basis="The outlet's About page names Clarity Media; Mr. Anschutz's ownership is widely reported. Private company.", people=["Philip Anschutz"]),
 "benioff": dict(controller="Marc and Lynne Benioff (personally)", label="DOCUMENTED", basis="Meredith's release on the 2018 sale of TIME.", people=["Marc Benioff"]),
 "emerson": dict(controller="Laurene Powell Jobs, through Emerson Collective (majority stake)", label="DOCUMENTED", basis="The Atlantic's 2017 release on the Emerson Collective stake.", people=["Laurene Powell Jobs"]),
 "condenast": dict(controller="The Newhouse family (Advance Publications, private)", label="DOCUMENTED", basis="Condé Nast About page.", people=[]),
 "skyeditorial": dict(controller="Dev Pragad (CEO) and Johnathan Davis", label="REPORTED", basis="Newsweek About page; private company.", people=["Dev Pragad"]),
 "herring": dict(controller="The Herring family (private)", label="REPORTED", basis="OAN's About page could not be opened by our checker; family ownership is as previously sourced.", people=["Robert Herring Sr."]),
 "epochmg": dict(controller="Epoch Media Group (private; individual owners are not published in a source we could open)", label="UNPROVEN", basis="The outlet's About page names the company but not its holders.", people=[]),
 "dailywirellc": dict(controller="Private company co-founded by Ben Shapiro and Jeremy Boreing; ownership shares are not published", label="UNPROVEN", basis="Daily Wire About page lists co-founders; no source we opened gives the ownership split.", people=["Ben Shapiro"]),
 "breitbartllc": dict(controller="Private company; ownership is not publicly disclosed in full", label="UNPROVEN", basis="Breitbart's own pages do not disclose holders.", people=[]),
 "dcnf": dict(controller="Neil Patel (co-founder; bought out Tucker Carlson's stake in 2020)", label="REPORTED", basis="Daily Caller About page and press reports.", people=["Neil Patel"]),
 "voxmedia": dict(controller="Private and venture-backed; no single controller published", label="UNPROVEN", basis="Vox Media's corporate page; Penske Media took a minority stake in 2023.", people=[]),
 "semaforinc": dict(controller="Private; co-founders Ben Smith and Justin Smith; holdings not published", label="UNPROVEN", basis="Semafor About page.", people=[]),
}
OUT = {  # outlets whose owner_id is a catch-all in ownership.json
 "federalist": dict(controller="FDRLST Media (private); ownership is not published in a source we could open", label="UNPROVEN", basis="The Federalist's About page was blocked to our checker.", sources=[S("The Federalist: about", "https://thefederalist.com/about/")]),
 "csm": dict(controller="The Christian Science Publishing Society, owned by The First Church of Christ, Scientist (legal name; stated on the Monitor's own About page)", label="DOCUMENTED", basis="The Monitor's About page: 'The Monitor is owned by The First Church of Christ, Scientist.'", sources=[S("CSM: about", "https://www.csmonitor.com/About")]),
 "nationalreview": dict(controller="National Review, Inc. (private); holders not published in a source we could open", label="UNPROVEN", basis="No ownership page was reachable.", sources=[]),
 "reason": dict(controller="No owner: Reason Foundation, a 501(c)(3) nonprofit", label="DOCUMENTED", basis="Reason Foundation's About page.", sources=[S("Reason Foundation: about", "https://reason.org/about/")]),
 "dailysignal": dict(controller="The Heritage Foundation (nonprofit)", label="REPORTED", basis="The Daily Signal identifies Heritage as its parent; Heritage's page was blocked to our checker.", sources=[]),
 "blaze": dict(controller="Blaze Media (private); ownership split not published in a source we could open", label="UNPROVEN", basis="No ownership page was reachable.", sources=[S("Blaze Media: about", "https://www.theblaze.com/about")]),
 "motherjones": dict(controller="No owner: Foundation for National Progress, a nonprofit", label="DOCUMENTED", basis="Mother Jones' About page: 'Mother Jones is a nonprofit, reader-supported newsroom.'", sources=[S("Mother Jones: about", "https://www.motherjones.com/about/")]),
 "intercept": dict(controller="No owner: The Intercept is a nonprofit organization", label="DOCUMENTED", basis="The Intercept's About page: 'As a nonprofit organization...'", sources=[S("The Intercept: about", "https://theintercept.com/about/")]),
 "propublica": dict(controller="No owner: ProPublica is a nonprofit", label="DOCUMENTED", basis="ProPublica's About page.", sources=[S("ProPublica: about", "https://www.propublica.org/about")]),
 "salon": dict(controller="Salon.com LLC (private); holders not published in a source we could open", label="UNPROVEN", basis="Salon's About page does not name its holders.", sources=[S("Salon: about", "https://www.salon.com/about/")]),
}
# existing values in ownership.json that already have a controller: add the label
EXIST = {"fox": ("DOCUMENTED", [PX["fox"]], [H("State Street Corporation", "8.68% of Class A", "Class A", PX["fox"]), H("BlackRock, Inc.", "8.44% of Class A", "Class A", PX["fox"])], "LGC Holdco, LLC (Murdoch family trust interest attributed to Lachlan Murdoch) holds 38.76% of voting Class B stock."),
         "newscorp": ("DOCUMENTED", [PX["newscorp"]], [], "The Murdoch Family Trust held about 40.7% of Class B stock before a Sept. 2025 sale by beneficiary trusts."),
         "comcast": ("DOCUMENTED", [PX["comcast"]], [H("The Vanguard Group", "10.0%", "Class A", PX["comcast"]), H("BlackRock, Inc.", "7.4%", "Class A", PX["comcast"]), H("State Street Corporation", "5.1%", "Class A", PX["comcast"])], "Brian L. Roberts holds 100% of Class B stock (9,444,375 shares)."),
         "versant": ("DOCUMENTED", [PX["versant"]], [H("BlackRock, Inc.", "10.8%", "Class A", PX["versant"])], "Brian L. Roberts holds 100% of Class B stock (377,745 shares)."),
         "skydance": ("DOCUMENTED", [], [], "Per Skydance's release and the WBD 8-K, both cited on the owner page.")}
def main():
    own = json.load(open(os.path.join(D, "ownership.json")))
    out = dict(checked=CHK, legend=dict(DOCUMENTED="From a primary source: an SEC filing, company release or company page.", REPORTED="From credible press or a company page only; no filing lists the holding.", UNPROVEN="Ownership is not published in any source we could open. We do not guess."), owners={}, outlets={})
    for oid, v in OWN.items(): out["owners"][oid] = dict(v, extra=[x for x in v.get("extra", [])])
    for oid, (lab, ex, hold, note) in EXIST.items(): out["owners"][oid] = dict(label=lab, extra=ex, holders=hold, basis=note, people=[], only_extras=True)
    for oid, v in OUT.items(): out["outlets"][oid] = v
    json.dump(out, open(os.path.join(D, "ownership_controllers.json"), "w"), indent=1, ensure_ascii=False)
    used = {r["owner_id"]: r for r in own["outlets"]}; miss = []
    for r in own["outlets"]:
        oid = r["owner_id"]; ok = r["outlet_id"] in out["outlets"] or (oid in out["owners"] and (r.get("controller") or "controller" in out["owners"][oid]))
        if not ok: miss.append(r["outlet_id"])
    n_null = sum(1 for r in own["outlets"] if not r.get("controller"))
    filled = [r["outlet_id"] for r in own["outlets"] if not r.get("controller") and (r["outlet_id"] in out["outlets"] or "controller" in out["owners"].get(r["owner_id"], {}))]
    unk = [r["outlet_id"] for r in own["outlets"] if (out["outlets"].get(r["outlet_id"]) or out["owners"].get(r["owner_id"]) or {}).get("label") == "UNPROVEN"]
    print("outlets", len(own["outlets"]), "null before", n_null, "filled", len(filled), "still unmapped", miss, "UNPROVEN outlets", len(unk), unk)
if __name__ == "__main__": main()
