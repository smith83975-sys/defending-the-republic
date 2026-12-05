"""Normalize research/jfk_items.json (INK-4 deep research) into data/jfk_research.json for the site.
- label -> status (DOCUMENTED / REPORTED / UNPROVEN); X posts become 'leads' (never proof)
- removes editor notes addressed to the site builder; applies the fact corrections Mark required
- verifies non-X URLs; fails loudly if a banned claim appears. Run after research/jfk_items.json changes."""
import json, re, os, sys, urllib.request, concurrent.futures as cf, datetime
R = os.path.join(os.path.dirname(__file__), "..")
items = json.load(open(os.path.join(R, "research/jfk_items.json")))
GROUPS = [
 ("What the CIA knew about Oswald (files declassified 2023-2026)", ["cia-oswald-file-180-pages","helms-mccone-minimal-1964","angleton-hsca-testimony-2023","jane-roman-nov-1963","amsanta-fpcc-penetration","dallas-mayor-cabell-cia","schlesinger-memo-2025"]),
 ("Joannides, the DRE and the media (July 2025 file)", ["joannides-howard-gebler-2025","dre-first-day-coverage","dispatch-1035-960-truthcheck"]),
 ("Obstruction, destroyed records and records still withheld", ["tunheim-we-were-misled","hardway-hsca-obstruction","pearcy-missing-ig-report","withheld-records-2026","church-committee-boxes-sealed","nara-fdn-noncompliance","secret-service-records-pulped","cia-1992-sequestered-plan","mclendon-cia-file-items-removed","private-holdings-withheld"]),
 ("New sworn medical and witness testimony (2023-2026)", ["curtis-sworn-testimony","parkland-36-and-21-officers","horne-autopsy-photos","burkley-doubts","landis-bullet-2023","rockefeller-neuromuscular","acoustics-reassessed","bolden-testimony"]),
 ("Jack Ruby", ["west-mkultra-ruby","ruby-letter-mclendon"]),
 ("RFK and the Russian dossier (Oct 2025)", ["rfk-bolshakov-memo","russian-dossier-oswald-ussr"]),
 ("The releases, the lawsuit and the report itself", ["eo14176-releases","jan-2026-nsa-source-6","ssn-breach-2025","rfk-papers-released","mff-lawsuit-2026","house-report-recommendations","report-authorship-critics"]),
 ("Counterpoints and claims that are NOT established", ["james-files-debunked","herminio-diaz-file","kiriakou-israel-claim","rogan-misquote","luna-personal-view"]),
]
gid = {i: n for n, (_, ids) in enumerate(GROUPS) for i in ids}
assert set(gid) == {i["id"] for i in items}, set(i["id"] for i in items) ^ set(gid)
STATUS = {"DOCUMENTED": "DOCUMENTED", "REPORTED": "REPORTED", "UNPROVEN/ALLEGED": "UNPROVEN"}
# display overrides: editor notes removed; corrections applied
OVR = {
 "dispatch-1035-960-truthcheck": dict(counterpoint="The House report says the dispatch did not coin the term 'conspiracy theorist.' It directed CIA officials to use the term against critics of the Warren Report. Posts saying the CIA invented the phrase are wrong."),
 "james-files-debunked": dict(summary=lambda s: s.replace(" The site should not use the Files claim as evidence.", " The claim is not evidence of a second shooter.")),
 "kiriakou-israel-claim": dict(counterpoint=lambda s: s.replace(" Per the site's 'No targets, just truth' rule, this should be shown only as an unverified claim.", " Shown here only as an unverified claim.")),
 "rogan-misquote": dict(counterpoint="This is a misattribution. It is listed only so readers can recognize it."),
 "luna-personal-view": dict(title="Rep. Luna's personal opinion, not a finding: 'a rogue faction... contributed' and Oswald a 'scapegoat'",
     summary=lambda s: s.replace(" The site should label her view as opinion, separate from the report's documented findings.", ""),
     opinion="This is Rep. Luna's own opinion, given in interviews. It is not a finding of the report. Her task force report finds that the evidence 'does not establish that Joannides or the CIA knew in advance of a plot.'"),
 "curtis-sworn-testimony": dict(title="Parkland doctor testifies the chief neurosurgeon described a bullet hole in the right temple (the House report weighs the 1963 records over his memory)",
     caveat="Caveat from the House report itself: 'Clark's contemporaneous record must be given more credence than Curtis's recollection six decades later.' The report weighs Dr. Kemp Clark's 1963 records over Dr. Curtis's memory 60 years later."),
}
def clean(i):
    o = OVR.get(i["id"], {})
    g = lambda k: (o[k](i[k]) if callable(o.get(k)) else o.get(k, i[k]))
    srcs = [{"label": s["title"], "url": s["url"]} for s in i["sources"]]
    isx = lambda u: re.search(r"https?://(www\.)?(x|twitter)\.com/", u)
    off = i["what_official_account_said"].strip()
    d = dict(id="jfkr-" + i["id"], title=g("title"), status=STATUS[i["label"]], summary=g("summary"),
        official=None if off.lower() in ("n/a", "") else off, record=i["what_record_shows"], counter_text=g("counterpoint"),
        new=i["whats_new"], date=i["date"], years=i["date"], year=int(i["date"][:4]), primary=i["primary_document"],
        sources=[s for s in srcs if not isx(s["url"])], leads=[s for s in srcs if isx(s["url"])], topics=i["related_topics"], group=gid[i["id"]])
    if o.get("caveat"): d["caveat"] = o["caveat"]
    if o.get("opinion"): d["opinion"] = o["opinion"]
    assert d["sources"], i["id"]
    return d
out = [clean(i) for i in items]
# ---- guards for Mark's corrections
blob = {d["id"]: json.dumps(d) for d in out}
for k, v in blob.items():
    assert not re.search(r"Trump[^.\"]{0,80}pardon[^.\"]{0,60}Bolden|pardon[^.\"]{0,80}Bolden[^.\"]{0,60}Trump", v), k
    assert not re.search(r"\b(coined|invented|invent)\b[^.\"]{0,60}conspiracy theor", v.replace("did not coin", "").replace("did not invent", ""), re.I) or "did not" in v or "not coin" in v or "debunks" in v, k
    assert not re.search(r"\bthe site\b|site should", v, re.I), k
b = next(d for d in out if d["id"] == "jfkr-bolden-testimony"); assert "Biden pardoned him in April 2022" in b["summary"]
assert "weighs Dr. Kemp Clark" in next(d for d in out if d["id"] == "jfkr-curtis-sworn-testimony")["caveat"]
assert "opinion" in next(d for d in out if d["id"] == "jfkr-luna-personal-view")["opinion"]
# ---- url check (non-X)
urls = sorted({s["url"] for d in out for s in d["sources"]} | {d["primary"] for d in out if not re.search(r"(x|twitter)\.com", d["primary"])})
def chk(u):
    try: return u, urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
    except Exception as e: return u, getattr(e, "code", str(e)[:40])
chk_res = dict(cf.ThreadPoolExecutor(8).map(chk, urls))
json.dump(dict(title="New since 2023: what the records show now", compiled="2026-12-04", note="Source: research/jfk_items.json (INK-4 deep research), normalized by scripts/build_jfk_research.py. X posts appear only as leads, never as proof. Every item respects the House report's own limit: the evidence 'does not establish that Joannides or the CIA knew in advance of a plot.'",
    groups=[g for g, _ in GROUPS], items=out, url_check=chk_res), open(os.path.join(R, "data/jfk_research.json"), "w"), indent=1, ensure_ascii=False)
bad = {u: c for u, c in chk_res.items() if c != 200}
print(len(out), "items;", len(urls), "urls;", len(bad), "not 200:", bad)
print("leads:", sum(len(d["leads"]) for d in out), "status:", {s: sum(1 for d in out if d["status"] == s) for s in STATUS.values()})
