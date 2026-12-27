import sys, time, json
sys.path.insert(0,'.')
from gn import gn
NAT_DOMAINS = ["nypost.com","foxnews.com","cbsnews.com","nytimes.com","usatoday.com","abcnews.go.com","newsweek.com","dailywire.com","nbcnews.com","washingtontimes.com","theguardian.com","cnn.com","breitbart.com","apnews.com","reuters.com","msnow.com","msnbc.com","npr.org","pbs.org","wsj.com","washingtonpost.com","latimes.com","politico.com","thehill.com","axios.com","bloomberg.com","washingtonexaminer.com","dailycaller.com","newsmax.com","theepochtimes.com","huffpost.com","time.com","businessinsider.com","abcnews.com"]
q = sys.argv[1]
out = {"query": q, "hits": [], "errors": []}
for d in NAT_DOMAINS:
    items, err = gn(f"site:{d} {q}")
    if err: out["errors"].append([d, err])
    elif items: out["hits"].append({"domain": d, "items": items[:5]})
    time.sleep(0.2)
print(q, "hits:", len(out["hits"]), "errors:", out["errors"])
for h in out["hits"]:
    for x in h["items"][:3]:
        print("  ", h["domain"], "|", x["pubDate"][5:22], "|", x["title"][:120])
json.dump(out, open(sys.argv[2], "w"), indent=1)
