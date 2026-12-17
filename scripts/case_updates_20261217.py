"""Dec 17, 2026 sweep: dated updates to existing case files (idempotent; skips entries already present)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P)); by = {c["id"]: c for c in cs["cases"]}
def add_dev(cid, d):
    devs = by[cid]["developments"]
    if any(x.get("url") == d["url"] and x["date"] == d["date"] for x in devs): return
    devs.append(d); devs.sort(key=lambda x: x["date"])
def add_comm(cid, c):
    if not any(x["url"] == c["url"] for x in by[cid]["commentary"]): by[cid]["commentary"].append(c)
SDNY = "https://www.justice.gov/usao-sdny/pr/two-defendants-charged-federal-crimes-committing-violent-crimes-new-york-city-subway"
AMNY = "https://www.amny.com/news/feds-charge-nyc-subway-attackers-transit-crime/"
add_dev("jacky-liang", {"date": "2026-12-16", "text": "The U.S. Attorney for the Southern District of New York, the FBI and NYPD Commissioner Jessica Tisch announced federal charges (violence on a mass transportation system) against two adult men in two other subway attacks: a Nov. 4 shooting on a Bronx B/D platform and a Dec. 14 hammer attack at the Rockefeller Center station (SDNY release). The release does not mention Liang; amNewYork reported the move, which officials called \"Operation Safe Passage,\" as the latest step by law enforcement after his murder. Tisch said two-thirds of the 840 people arrested for major subway crimes this year had been arrested at least three times before. (SDNY; amNewYork)", "url": SDNY})
add_comm("jacky-liang", {"label": "U.S. Attorney's Office, SDNY (Dec. 16, 2026): Two Defendants Charged With Federal Crimes For Committing Violent Crimes In The New York City Subway", "url": SDNY})
PAGOP = "https://www.pahousegop.com/News/39210/Press-Releases/Shaffer-Renews-Push-for-Bail-Reform-Following-Recent-High-Profile-Killing"
MVI = "https://www.monvalleyindependent.com/2026/12/16/kuzma-joins-renewed-push-for-bail-reform/"
add_dev("jillanna-lane", {"date": "2026-12-15", "text": "Republican state Reps. Jeremy Shaffer (Allegheny), Natalie Mihalek and Andrew Kuzma (both Allegheny/Washington) say they are reintroducing legislation to strengthen the bail process, citing Lane's killing; Kuzma: \"It's past time changes were made to the bail system.\" (PA House Republican Caucus release; Mon Valley Independent, Dec. 16)", "url": PAGOP})
add_comm("jillanna-lane", {"label": "PA House Republican Caucus (Dec. 15, 2026): Shaffer Renews Push for Bail Reform Following Recent High-Profile Killing", "url": PAGOP})
add_comm("jillanna-lane", {"label": "Mon Valley Independent (Dec. 16, 2026): Kuzma joins renewed push for bail reform", "url": MVI})
NYP = "https://nypost.com/2026/12/17/us-news/five-ny-teens-charged-with-murdering-binghamton-homeless-man-peter-bennedum/"
add_dev("peter-bennedum", {"date": "2026-12-17", "text": "The New York Post runs a story on the indictment (2:02 a.m. EST), six days after the DA's Dec. 11 announcement; its headline ties the case to the Jacky Liang murder. It is the second New York Post story we found, after May 1. (New York Post)", "url": NYP})
b = by["peter-bennedum"]
for f in b["facts"]:
    if f["text"].startswith("Media record:") and "Dec. 17" not in f["text"]:
        f["text"] = f["text"].replace("no story from the other 31 turned up in our searches through Dec. 15.", "no story from the other 31 turned up in our searches through Dec. 15. On Dec. 17 the New York Post ran a second story, on the indictment (six days after the DA's announcement).")
json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("ok")
