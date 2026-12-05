#!/usr/bin/env python3
"""Build data/case_studies.json. The coverage timeline comes from data/raw/iryna_gnews_firsts.json, produced by
scripts/case_first_dates.py (Google News site: searches, Aug 21 to Oct 15 2025). 'First found' = earliest item in the
Google News index for that site. It is not proof that nothing ran earlier, and outlets can correct us."""
import json, os
from datetime import datetime, timezone, timedelta
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw = json.load(open(os.path.join(ROOT, "data/raw/iryna_gnews_firsts.json")))
ET = timezone(timedelta(hours=-4))  # EDT in Aug-Sep 2025
ATTACK = datetime(2025, 8, 22, 21, 50, tzinfo=ET)
rows = []
seen = set()
for site, r in raw.items():
    oid = r["oid"]; key = oid
    if key in seen: continue
    if not r["earliest"]:
        if site in ("abcnews.go.com", "ms.now", "fox46.com"): continue
        rows.append(dict(site=site, outlet_id=None if oid.startswith(("L:", "N:")) else oid, outlet=oid[2:] if ":" in oid else None, first=None, title=None, url=None, days_after=None,
                         note="No item found in the Google News index for Aug 21 to Oct 15, 2025. This does not prove the outlet never covered it."))
        seen.add(key); continue
    e = r["earliest"][0]; d = datetime.fromisoformat(e["date"])
    rows.append(dict(site=site, outlet_id=None if oid.startswith(("L:", "N:")) else oid, outlet=oid[2:] if ":" in oid else None, scope="local" if oid.startswith("L:") else "national",
                     first=e["date"], title=e["title"].rsplit(" - ", 1)[0], url=e["link"], days_after=(d.date() - ATTACK.date()).days))
    seen.add(key)
rows.sort(key=lambda x: (x["first"] is None, x["first"] or ""))
case = dict(
  id="iryna-zarutska",
  title="The Murder They Didn't Report: Iryna Zarutska",
  date="2025-08-22",
  summary=("Iryna Zarutska, 23, a Ukrainian refugee, was stabbed to death on Charlotte's LYNX Blue Line light rail on Aug. 22, 2025. Police arrested "
           "Decarlos Brown Jr., 34, at the scene. For about two weeks, coverage came mostly from Charlotte outlets. CATS released the surveillance video on Fri., Sept. 5, "
           "after media requests (WCNC published it that morning). Most national outlets first ran the story on or after Mon., Sept. 8."),
  facts=[
   dict(text="Victim: Iryna Zarutska, 23, a Ukrainian refugee, killed Aug. 22, 2025, about 9:50 p.m., on the LYNX Blue Line in Charlotte, N.C. Per a U.S. DOJ affidavit summary.", url="https://www.justice.gov/opa/pr/justice-department-charges-light-rail-attacker-federal-crime"),
   dict(text="Suspect: Decarlos Dejuan Brown Jr., 34, arrested on the platform. Per DOJ.", url="https://www.justice.gov/opa/pr/justice-department-charges-light-rail-attacker-federal-crime"),
   dict(text="Newsweek reports that Brown is Black. This site includes the detail only because a credible outlet reported it (demographics rule).", url="https://www.newsweek.com/media-race-charlotte-stabbing-iryna-zarutska-decarlos-brown-2126498"),
   dict(text="Court records show Brown had been arrested at least 14 times since 2011. Per Newsweek.", url="https://www.newsweek.com/media-race-charlotte-stabbing-iryna-zarutska-decarlos-brown-2126498"),
   dict(text="CATS released the surveillance video on Sept. 5, 2025, after media requests. Per WCNC and Spectrum News 1.", url="https://www.wcnc.com/article/news/crime/deadly-cats-stabbing-surveillance-video-to-be-released/275-347a6496-4a0c-4049-a87d-72533fce7e71"),
   dict(text="Mainstream outlets 'mostly ignored the story until Monday' (Sept. 8). Per Newsweek.", url="https://www.newsweek.com/media-race-charlotte-stabbing-iryna-zarutska-decarlos-brown-2126498"),
   dict(text="As of Sept. 7, 2025, conservatives noted silence from NYT, CNN, AP, WSJ, ABC, NBC and CBS, while Fox News, Axios, NY Post and NewsNation had covered it. Per Mediaite.", url="https://www.mediaite.com/media/conservatives-call-out-media-silence-on-murder-of-ukrainian-refugee-amid-release-of-horrifying-video/"),
  ],
  developments=[
   dict(date="2025-09-09", text="DOJ filed a federal complaint charging Brown with an act causing death on a mass transportation system (18 U.S.C. § 1992), which carries a maximum of life or death.", url="https://www.justice.gov/opa/pr/justice-department-charges-light-rail-attacker-federal-crime"),
   dict(date="2025-10-03", text="Gov. Josh Stein signed 'Iryna's Law' (H.B. 307, S.L. 2025-93). It tightens pretrial release for violent offenses, adds mental-health evaluation orders and a transit aggravating factor, and changes death-penalty procedures.", url="https://www.ncleg.gov/Legislation/SummariesPublication/Summary/2025/8/H307-SMSA-77%28sl%29-v-12/"),
   dict(date="2025-10-03", text="WUNC: Stein signed it while criticizing its death-penalty provisions.", url="https://www.wunc.org/politics/2025-10-03/stein-signs-irynas-law"),
   dict(date="2026-06-09", text="A federal judge found Brown not competent to stand trial and committed him for up to four months of restoration treatment.", url="https://www.carolinajournal.com/federal-case-in-charlotte-light-rail-killing-delayed-after-hearing/"),
   dict(date="2026-10-27", text="The state death-penalty hearing was continued to May 4. Brown remains in federal custody for competency restoration. Prosecutors have not said whether they will seek death.", url="https://www.charlotteobserver.com/latest-news/article317797774.html"),
  ],
  commentary=[
   dict(label="Newsweek: Race, crime and media bias collide (Sept. 8, 2025)", url="https://www.newsweek.com/media-race-charlotte-stabbing-iryna-zarutska-decarlos-brown-2126498"),
   dict(label="Mediaite: Conservatives call out media silence (Sept. 7, 2025)", url="https://www.mediaite.com/media/conservatives-call-out-media-silence-on-murder-of-ukrainian-refugee-amid-release-of-horrifying-video/"),
   dict(label="The Hill, Robby's Radar (opinion)", url="https://thehill.com/opinion/robbys-radar/5494025-iryna-zarutska-stabbing-charlotte/", note="The site blocks automated fetches, so we could not read it to confirm the text."),
   dict(label="UnHerd: Why is the media silent about Iryna Zarutska's murder? (Sept. 8, 2025)", url="https://unherd.com/newsroom/why-is-the-media-silent-about-iryna-zarutskas-murder/", note="The piece misnames the suspect 'Decarlos Williams', age 35. DOJ gives Decarlos Dejuan Brown Jr., 34."),
   dict(label="Straight Arrow News: video sparks debate on media coverage (archived; SAN shut down Nov. 2026)", url="https://web.archive.org/web/20260719211011/https://san.com/cc/video-of-a-ukrainian-refugees-charlotte-killing-sparks-debate-on-media-coverage/"),
  ],
  x_post=dict(url="https://x.com/DeepLeaksHQ/status/2128979577619775778", author="Deep Leaks (@DeepLeaksHQ)", date="2026-12-04",
              text="We'll never forget you, Iryna! 🕊", warning="Graphic content: the clip is from the attack footage. Tap to load the post from X. Nothing loads or plays until you tap."),
  timeline=rows,
  method="First-found dates come from Google News site: searches ('Zarutska' and 'Charlotte light rail stabbing', Aug. 21 to Oct. 15, 2025), run Dec. 4, 2026. Google News indexes outlets unevenly. An empty row means not found in the index, not proof that the outlet never covered the story. Outlets can send corrections.",
  related=["dm-law"], clauses=["preamble", "am14"],
)
json.dump(dict(cases=[case]), open(os.path.join(ROOT, "data/case_studies.json"), "w"), indent=1, ensure_ascii=False)
for r in rows: print(r["site"], r["first"] and r["first"][:10], r["days_after"])
