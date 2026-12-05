#!/usr/bin/env python3
"""Harvest official email/phone values from each outlet's own pages. Nothing is guessed: a value is kept only if it appears on a fetched page (mailto:/tel: link or labeled text) and the page URL is stored."""
import json, re, ssl, sys, urllib.request, urllib.parse, html, concurrent.futures as cf, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36", "Accept": "text/html,*/*", "Accept-Language": "en-US,en;q=0.9"}
CTX = ssl.create_default_context()
EM = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}")
PH = re.compile(r"(?<![\d])(?:\+?1[\s.\-]?)?\(?([2-9]\d{2})\)?[\s.\-]([2-9]\d{2})[\s.\-](\d{4})(?!\d)")
SUFFIX = ["", "/contact", "/contact-us", "/contact-us/", "/contact/", "/about/contact", "/about", "/about-us", "/tips", "/tips/", "/send-a-tip/", "/corrections", "/standards", "/ethics", "/about/contact-us", "/help", "/company/contact"]
def get(u):
    try:
        req = urllib.request.Request(u, headers=UA)
        with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
            if "html" not in (r.headers.get("Content-Type") or "") and "text" not in (r.headers.get("Content-Type") or ""): return None
            return r.geturl(), r.read(900000).decode("utf-8", "ignore")
    except Exception:
        return None
def extract(u, body):
    out = {"emails": [], "phones": []}
    mails = set(); tels = set()
    for m in re.finditer(r'href=["\']mailto:([^"\'?]+)', body, re.I):
        mails.add(urllib.parse.unquote(m.group(1)).strip().lower())
    for m in re.finditer(r'href=["\']tel:([^"\']+)', body, re.I):
        tels.add(urllib.parse.unquote(m.group(1)).strip())
    txt = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", txt)); txt = re.sub(r"\s+", " ", txt)
    for m in EM.finditer(txt): mails.add(m.group(0).lower().strip(".,;:"))
    ctx = {}
    for m in re.finditer(r"([^.]{0,60})" + PH.pattern, txt):
        pre = m.group(1).lower()
        if re.search(r"phone|tel|call|main|newsroom|desk|fax|hotline|switchboard|office|dial|text", pre[-45:]):
            num = f"{m.group(2)}-{m.group(3)}-{m.group(4)}"; ctx[num] = (pre[-50:] + " " + num)
    out["emails"] = sorted(mails); out["phones"] = [{"value": k, "context": v} for k, v in ctx.items()]
    out["tel_links"] = sorted(tels)
    return out
def harvest(o):
    home = o["homepage"].rstrip("/"); base = urllib.parse.urlsplit(home)
    root = f"{base.scheme}://{base.netloc}"
    urls = []
    for p in o.get("pages", []):
        u = urllib.parse.urljoin(home + "/", p["url"]); urls.append(u)
    urls += [root + s for s in SUFFIX] + [home + s for s in ("/contact", "/about")]
    seen = []; [seen.append(u) for u in urls if u not in seen]
    res = []
    for u in seen[:22]:
        g = get(u)
        if not g: continue
        res.append({"url": g[0], **extract(g[0], g[1])})
    return {"id": o["id"], "name": o["name"], "pages": res}
if __name__ == "__main__":
    outs = json.load(open(f"{R}/data/media_contacts.json"))["outlets"]
    with cf.ThreadPoolExecutor(8) as ex: rows = list(ex.map(harvest, outs))
    json.dump({"rows": rows}, open(f"{R}/data/raw/contact_harvest.json", "w"), indent=1)
    for r in rows:
        em = {e for p in r["pages"] for e in p["emails"]}; ph = {x["value"] for p in r["pages"] for x in p["phones"]} | {t for p in r["pages"] for t in p["tel_links"]}
        print(r["id"], len(r["pages"]), "pages;", len(em), "emails;", len(ph), "phones")
