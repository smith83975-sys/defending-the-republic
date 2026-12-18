"""Dec 18, 2026 morning sweep: dated updates to existing case files (idempotent)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "case_studies.json")
cs = json.load(open(P))
by = {c["id"]: c for c in cs["cases"]}

def add_dev(cid, d):
    devs = by[cid]["developments"]
    if any(x.get("url") == d["url"] and x["date"] == d["date"] for x in devs):
        return
    devs.append(d)
    devs.sort(key=lambda x: x["date"])

def add_comm(cid, c):
    if not any(x["url"] == c["url"] for x in by[cid]["commentary"]):
        by[cid]["commentary"].append(c)

# 1. Iryna Zarutska: Charlotte / CATS silent on privately funded, family-approved memorial plaque (Dec. 15-17, 2026)
WBTV_MEM = "https://www.wbtv.com/2026/12/18/charlotte-nonprofit-says-iryna-zarutska-memorial-plans-stalled-by-city-transit-leaders/"
QCN_MEM = "https://www.qcnews.com/charlotte/plans-for-permanent-iryna-zarutska-memorial-in-south-end-stalled/"
add_dev("iryna-zarutska", {
    "date": "2026-12-17",
    "text": "West Boulevard Ministry (executive director Bart Noonan) reports that City of Charlotte and CATS officials went silent for two months after October on a privately funded ($9,000), family-approved bronze memorial plaque at the East-West Light Rail Station; the Zarutska family's attorney confirmed the family approved the plaque and expressed sadness at the stall. Neither the city nor CATS provided a statement to WBTV or Queen City News as of publication. (Queen City News; WBTV)",
    "url": WBTV_MEM,
})
add_comm("iryna-zarutska", {
    "label": "WBTV (Dec. 17-18, 2026): Charlotte nonprofit says Iryna Zarutska memorial plans stalled by city, transit leaders",
    "url": WBTV_MEM,
})
add_comm("iryna-zarutska", {
    "label": "Queen City News (Dec. 15, 2026): Charlotte officials 'radio silent' on agreed-upon Iryna Zarutska memorial",
    "url": QCN_MEM,
})

# 2. Hong Min: Korean American Federation of Los Angeles (KAFLA) statement (Dec. 17, 2026)
SBS_KAFLA = "https://news.sbs.co.kr/english/article.do?news_id=N1008899732"
add_dev("hong-min", {
    "date": "2026-12-17",
    "text": "The Korean American Federation of Los Angeles (KAFLA) issues a statement condemning the fatal assault on Hong Min, calling for strict punishment, and raising the possibility of a hate crime. (SBS News)",
    "url": SBS_KAFLA,
})
add_comm("hong-min", {
    "label": "SBS News (Dec. 18, 2026): LA Korean American Federation calls for strict punishment in Hong Min's death",
    "url": SBS_KAFLA,
})

# 3. Jacky Jie Cai Liang: Brooklyn funeral & public visitation (Dec. 18, 2026)
CNN_FUN = "https://www.cnn.com/2026/12/18/us/jacky-liang-new-york-funeral"
for d in by["jacky-liang"]["developments"]:
    if d["date"] == "2026-12-18" and d["text"].startswith("Scheduled:"):
        d["text"] = 'Funeral and public visitation held in Brooklyn for Jie Cai "Jacky" Liang, with mourners gathering from New York and China. (CNN; CBS New York; PIX11)'
        d["url"] = CNN_FUN
add_comm("jacky-liang", {
    "label": "CNN (Dec. 18, 2026): Jacky Liang funeral - loved ones from China to New York honor slain Brooklyn chef",
    "url": CNN_FUN,
})

json.dump(cs, open(P, "w"), indent=1, ensure_ascii=False)
print("updates ok:", len(by["iryna-zarutska"]["developments"]), "zarutska devs;", len(by["hong-min"]["developments"]), "hmin devs;", len(by["jacky-liang"]["developments"]), "liang devs")
