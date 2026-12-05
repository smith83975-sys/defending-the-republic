"""Find verified, freely licensed portraits for named adults (Wikimedia Commons / public domain) and record credits.
Rules: adults only; Commons-hosted files only with PD/CC licenses; never guess (title list is explicit);
no photo => initials avatar in the UI. Output: img/faces/<key>.jpg and data/photo_credits.json."""
import json, os, re, time, urllib.request, urllib.parse, io
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
UA = {"User-Agent": "DefendingTheRepublicBot/1.0 (local build; contact: site owner)"}
# name -> English Wikipedia article title (explicit mapping, no fuzzy matching)
P = {
 "Rupert Murdoch": "Rupert Murdoch", "Lachlan Murdoch": "Lachlan Murdoch", "Brian L. Roberts": "Brian L. Roberts", "Mark Lazarus": "Mark Lazarus",
 "Larry Ellison": "Larry Ellison", "David Ellison": "David Ellison (media executive)", "A.G. Sulzberger": "A. G. Sulzberger", "Jeff Bezos": "Jeff Bezos",
 "Patrick Soon-Shiong": "Patrick Soon-Shiong", "Friede Springer": "Friede Springer", "Mathias Döpfner": "Mathias Döpfner", "Alex Taylor": "Alex Taylor (businessman)",
 "Perry Sook": "Perry Sook", "Michael R. Bloomberg": "Michael Bloomberg", "Steve Forbes": "Steve Forbes", "David Thomson, 3rd Baron Thomson of Fleet": "David Thomson, 3rd Baron Thomson of Fleet",
 "David Thomson": "David Thomson, 3rd Baron Thomson of Fleet", "William R. Hearst III": "William Randolph Hearst III", "Randall Smith": "Randall D. Smith", "Heath Freeman": "Heath Freeman",
 "David D. Smith": "David D. Smith (media executive)", "John W. Henry": "John W. Henry", "Linda Pizzuti Henry": "Linda Pizzuti Henry", "Frank A. Blethen": "Frank Blethen", "Frank Blethen": "Frank Blethen",
 "Glen Taylor": "Glen Taylor", "Jonah Peretti": "Jonah Peretti", "Philip Anschutz": "Philip Anschutz", "Marc Benioff": "Marc Benioff", "Laurene Powell Jobs": "Laurene Powell Jobs",
 "Donald Newhouse": "Donald Newhouse", "Christopher Ruddy": "Christopher Ruddy", "Ben Shapiro": "Ben Shapiro", "Adam Presser": "Adam Presser", "Elon Musk": "Elon Musk",
 "Mark Zuckerberg": "Mark Zuckerberg", "Larry Page": "Larry Page", "Sergey Brin": "Sergey Brin", "Frederick G. Smith": "Frederick G. Smith", "J. Duncan Smith": "J. Duncan Smith",
 "Dev Pragad": "Dev Pragad", "Robert Herring Sr.": "Robert Herring Sr.", "Anthony Melchiorre": "Anthony Melchiorre", "Neil Patel": "Neil Patel",
 # officials and JFK/CIA figures
 "Lee Harvey Oswald": "Lee Harvey Oswald", "Richard Helms": "Richard Helms", "James Angleton": "James Jesus Angleton", "George Joannides": "George Joannides", "Allen Dulles": "Allen Dulles",
 "Jack Ruby": "Jack Ruby", "John R. Tunheim": "John R. Tunheim", "Anna Paulina Luna": "Anna Paulina Luna", "James Comer": "James Comer", "John Ratcliffe": "John Ratcliffe",
 "Tulsi Gabbard": "Tulsi Gabbard", "Abraham Bolden": "Abraham Bolden", "Jefferson Morley": "Jefferson Morley", "Carl Bernstein": "Carl Bernstein", "Cleveland Cram": "Cleveland C. Cram",
}
OKLIC = re.compile(r"^(public domain|pd|cc0|cc[ -]by|attribution|u\.?s\.? government|copyrighted free use|no restrictions)", re.I)
def api(base, **q):
    u = base + "?" + urllib.parse.urlencode(dict(q, format="json"))
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25))
credits = {}; miss = {}
for name, title in P.items():
    key = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    try:
        d = api("https://en.wikipedia.org/w/api.php", action="query", titles=title, prop="pageimages", piprop="name|thumbnail", pithumbsize=240, redirects=1)
        pg = next(iter(d["query"]["pages"].values())); fn = pg.get("pageimage"); th = (pg.get("thumbnail") or {}).get("source")
        if not fn or not th: miss[name] = "no lead image"; continue
        c = api("https://commons.wikimedia.org/w/api.php", action="query", titles="File:" + fn, prop="imageinfo", iiprop="extmetadata|url", iiextmetadatafilter="LicenseShortName|Artist|Credit|UsageTerms|LicenseUrl")
        cp = next(iter(c["query"]["pages"].values())); ii = (cp.get("imageinfo") or [None])[0]
        if not ii: miss[name] = "lead image not on Commons (non-free or local): " + fn; continue
        md = ii["extmetadata"]; lic = md.get("LicenseShortName", {}).get("value", "")
        if not OKLIC.match(lic): miss[name] = "license not accepted: " + lic; continue
        raw = urllib.request.urlopen(urllib.request.Request(th, headers=UA), timeout=30).read()
        im = Image.open(io.BytesIO(raw)).convert("RGB"); im.save(os.path.join(R, "img/faces", key + ".jpg"), quality=82)
        artist = re.sub(r"<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()
        credits[key] = dict(name=name, file=f"img/faces/{key}.jpg", wikipedia=f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}",
            source_url=ii["descriptionurl"], license=lic, license_url=md.get("LicenseUrl", {}).get("value", ""), author=artist[:120], width=im.size[0], height=im.size[1])
    except Exception as e:
        miss[name] = "error: " + str(e)[:80]
    time.sleep(0.4)
# Zarutska: family-released obituary portrait (explicit user request); not freely licensed
credits["iryna-zarutska"] = dict(name="Iryna Zarutska", file="img/faces/iryna-zarutska.jpg", source_url="https://www.jamesfuneralhomelkn.com/obituaries/iryna-zarutska", license="Family-released obituary portrait; rights not cleared for commercial reuse", author="Family of Iryna Zarutska", credit_line="Photo: family via James Funeral Home")
credits["jacky-jie-cai-liang"] = dict(name="Jacky Jie Cai Liang", file="img/faces/jacky-jie-cai-liang.jpg", source_url="https://abcnews.com/US/chef-assaulted-new-york-city-subway-platform-dies/story?id=138670549", license="Family-provided photo published by ABC News (caption: Jacky Jie Cai Liang seen in an undated photo. Courtesy Jimmy Wu). Rights not cleared for commercial reuse.", author="Courtesy Jimmy Wu (family), via ABC News", credit_line="Photo: family (Jimmy Wu) via ABC News", width=400, height=400)
credits["decarlos-dejuan-brown-jr"] = dict(name="Decarlos Dejuan Brown Jr.", file="img/faces/decarlos-dejuan-brown-jr.jpg", source_url="https://apnews.com/article/north-carolina-stabbing-train-suspect-court-7c81e04d0d250fe0698ddfb4f9fa03c7", license="Official booking photograph released by the Mecklenburg County Sheriff's Office on Sept. 9, 2025, and distributed by the Associated Press.", author="Mecklenburg County Sheriff's Office", credit_line="Booking photo: Mecklenburg County Sheriff's Office", width=280, height=356)
json.dump(dict(note="Every photo is credited. Wikimedia files keep their license and author. Missing people get an initials avatar, never a guessed face.", photos=credits, missing=miss), open(os.path.join(R, "data/photo_credits.json"), "w"), indent=1, ensure_ascii=False)
print(len(credits), "photos;", len(miss), "missing"); print(miss)
