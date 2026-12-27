"""Morning sweep Dec. 27, 2026: national-outlet rechecks for existing cases (Google News RSS)."""
import urllib.request, urllib.parse, xml.etree.ElementTree as ET, time

NAT = ("(site:foxnews.com OR site:nypost.com OR site:cnn.com OR site:nbcnews.com OR site:cbsnews.com OR site:abcnews.go.com OR site:nytimes.com OR site:washingtonpost.com OR site:usatoday.com OR site:apnews.com OR site:reuters.com OR site:newsweek.com OR site:theguardian.com OR site:wsj.com OR site:dailywire.com OR site:breitbart.com OR site:washingtontimes.com OR site:latimes.com OR site:npr.org OR site:pbs.org OR site:politico.com OR site:thehill.com OR site:axios.com OR site:bloomberg.com OR site:washingtonexaminer.com OR site:dailycaller.com OR site:newsmax.com OR site:theepochtimes.com OR site:huffpost.com OR site:time.com OR site:businessinsider.com OR site:msnbc.com OR site:ms.now)")

def gn(q):
    u = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    for i in range(4):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                root = ET.fromstring(r.read())
            return [{"title": (it.findtext("title") or "").strip(), "pubDate": (it.findtext("pubDate") or "").strip(), "source": (it.findtext("source") or "").strip()} for it in root.findall("./channel/item")], None
        except Exception as e:
            if "429" in str(e) or "503" in str(e):
                time.sleep(3 * (i + 1)); continue
            return [], str(e)
    return [], "retries exhausted"

for name, q in [
    ("jacob", '"David Vazquez Solis" OR "Braeden Jacob" OR "Braeden Harrison Jacob"'),
    ("jacob_breitbart", 'site:breitbart.com ("Vazquez Solis" OR "Braeden Jacob")'),
    ("liang", '"Jacky Liang" OR "Jacky Jie Cai Liang" OR "Liang Jie Cai" when:2d'),
    ("oplan", '"Sherlyn Oplan" OR "Mercado Falero"'),
    ("santillana", '"Daniel Santillana" OR "Gustavo Aquino" Pismo'),
    ("ditinno", '"Dennis Ditinno" OR "Bailey-Ditinno"'),
    ("wilson", '"Daniel James Wilson" "Wichita Falls"'),
]:
    items, err = gn(q if name == "jacob_breitbart" else f"{q} {NAT}")
    print(f"RECHECK {name}: count={len(items)} err={err}")
    for x in items[:6]:
        print("  ", x["pubDate"][5:22], "|", x["source"], "|", x["title"][:95])
    time.sleep(0.5)
