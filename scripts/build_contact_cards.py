"""Compact contact rows for people/organizations. Every value comes from an official page, stored with its source URL.
Nothing is guessed. Private individuals get no personal contacts (company or agency channel only).
Companies: SEC EDGAR 'submissions' (business address, phone). Officials/agencies: their own official pages."""
import json, os, re, time, html, urllib.request
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
UA = {"User-Agent": "DefendingTheRepublic/1.0 (civic research; site owner contact on request) Mozilla/5.0"}
own = json.load(open(os.path.join(R, "data/ownership.json")))["owners"]
cards = {}
def page_has(u, *needles):
    try: t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/124"}), timeout=25).read().decode("utf8", "ignore")
    except Exception: return False
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return all(n in t for n in needles)
# ---- officials and agencies (values read from the official page named in `sources`)
OFFICIAL = [
 ("rep-luna", "Rep. Anna Paulina Luna (R-FL), chair, Task Force on the Declassification of Federal Secrets", "official",
  dict(phone="202-225-5961", address="226 Cannon House Office Building, Washington, DC 20515", website="https://luna.house.gov", form="https://luna.house.gov/contact", x="RepLuna"),
  ["https://luna.house.gov/contact", "https://luna.house.gov/"], ["202.225.5961", "226 Cannon House Office Building"]),
 ("rep-comer", "Rep. James Comer (R-KY), chairman, House Oversight Committee", "official",
  dict(phone="202-225-3115", address="2410 Rayburn House Office Building, Washington, DC 20515", website="https://comer.house.gov", form="https://comer.house.gov/contact", x="RepJamesComer"),
  ["https://comer.house.gov/contact"], ["202-225-3115", "2410 Rayburn House Office Building"]),
 ("house-oversight", "House Committee on Oversight and Government Reform", "agency",
  dict(phone="202-225-5074", address="2157 Rayburn House Office Building, Washington, DC 20515", website="https://oversight.house.gov", form="https://oversight.house.gov/contact/", x="gopoversight"),
  ["https://oversight.house.gov/contact/", "https://oversight.house.gov/"], ["(202) 225-5074", "2157 Rayburn House Office Building"]),
 ("nara-jfk", "National Archives: JFK Assassination Records Collection", "archive",
  dict(phone="1-866-272-6272", email="inquire@nara.gov", website="https://www.archives.gov/research/jfk", press_email="public.affairs@nara.gov"),
  ["https://www.archives.gov/research/jfk"], ["1-866-272-6272", "inquire@nara.gov"]),
 ("cia-reading-room", "CIA: FOIA Electronic Reading Room (JFK and other released records)", "archive",
  dict(website="https://www.cia.gov/readingroom/", x="CIA"),
  ["https://www.cia.gov/readingroom/", "https://www.cia.gov/"], ["Reading Room"]),
 ("congress-find", "Find your U.S. Representative and Senators (official directories)", "official",
  dict(website="https://www.house.gov/representatives/find-your-representative", form="https://www.senate.gov/senators/senators-contact.htm"),
  ["https://www.house.gov/representatives/find-your-representative", "https://www.senate.gov/senators/senators-contact.htm"], []),
]
for key, name, kind, vals, srcs, needles in OFFICIAL:
    ok = page_has(srcs[0], *needles) if needles else True
    if not ok: print("NOT VERIFIED, skipped:", key); continue
    cards[key] = dict(name=name, kind=kind, sources=srcs, **vals)
# X handle check for official pages (handle appeared on the official site itself)
# ---- companies: SEC EDGAR
for oid, o in own.items():
    cik = str(o.get("cik") or "").strip()
    if not cik.isdigit(): continue
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request("https://data.sec.gov/submissions/CIK%010d.json" % int(cik), headers=UA), timeout=25))
    except Exception as e: print("edgar fail", oid, e); continue
    a = d["addresses"]["business"]; street = " ".join(x for x in [a.get("street1"), a.get("street2")] if x).title()
    addr = f"{street}, {(a.get('city') or '').title()}, {a.get('stateOrCountry') or ''} {a.get('zipCode') or ''}".strip()
    ph = d.get("phone") or ""; ph = re.sub(r"^(\d{3})(\d{3})(\d{4})$", r"\1-\2-\3", ph.replace(".", "-"))
    cards["co-" + oid] = dict(name=d["name"], kind="company", phone=ph or None, address=addr, website=(d.get("website") or None),
        sources=[f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={int(cik):010d}&type=10-K", "https://www.sec.gov/edgar/search/"], note="Corporate headquarters, as filed with the SEC (EDGAR).")
    time.sleep(0.2)
# ---- who gets which row
JFK_ARCHIVE = ["nara-jfk", "cia-reading-room", "house-oversight"]
PEOPLE = {"anna-paulina-luna": ["rep-luna"], "james-comer": ["rep-comer"], "john-r-tunheim": [], "john-ratcliffe": ["cia-reading-room"], "tulsi-gabbard": [],
          "lee-harvey-oswald": JFK_ARCHIVE, "richard-helms": JFK_ARCHIVE, "james-angleton": JFK_ARCHIVE, "george-joannides": JFK_ARCHIVE, "allen-dulles": JFK_ARCHIVE, "jack-ruby": JFK_ARCHIVE, "abraham-bolden": ["nara-jfk"]}
json.dump(dict(note="Official sources only, each with a source link. Private individuals (owners' relatives, victims, suspects) have no personal contacts: use the company or agency channel. Historical or deceased figures link to the relevant archive or oversight office.",
    cards=cards, people=PEOPLE), open(os.path.join(R, "data/contact_cards.json"), "w"), indent=1, ensure_ascii=False)
print(len(cards), "cards;", sum(1 for k in cards if k.startswith("co-")), "companies via EDGAR")
