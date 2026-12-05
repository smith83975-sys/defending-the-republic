#!/usr/bin/env python3
"""Discover OFFICIAL, PUBLISHED business contacts for each outlet from the outlet's own web pages.
Only values that literally appear on an outlet-owned page are kept, each with that page as source_url.
Never collects personal phones/addresses/social accounts: only desk/role emails & main lines, and the
outlet's own official X account as linked from its homepage. Output: data/media_contacts_raw.json"""
import json, re, html, sys, os, urllib.request, urllib.parse, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
from outlets_src import OUTLETS
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
KEY = re.compile(r'contact|tips?\b|tip-|corrections?|letters?|ombuds|public-editor|publiceditor|standards|ethics|masthead|leadership|staff', re.I)
ROLE = [
 ("corrections", re.compile(r'correct|accura|error|standards|ombuds|public editor|reader(s)? rep|fairness', re.I)),
 ("letters", re.compile(r'letter|op-?ed|opinion|editorial page', re.I)),
 ("tips", re.compile(r'tip|story idea|news ?desk|newsroom|scoop|securedrop', re.I)),
 ("press", re.compile(r'press|media relations|communications|publicity', re.I)),
]
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
PHONE = re.compile(r'(?<!\d)(?:\+?1[ .-]?)?\(?([2-9]\d{2})\)?[ .-]([2-9]\d{2})[ .-](\d{4})(?!\d)')
X_RE = re.compile(r'https?://(?:www\.)?(?:x|twitter)\.com/(?:#!/)?([A-Za-z0-9_]{2,15})(?=[/"\'?#\s]|$)', re.I)
BAD_X = {'share','intent','home','i','search','hashtag','privacy','tos','login','signup','x','twitter','explore','settings'}

def fetch(u, t=20):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "en-US"}), timeout=t)
        return r.status, r.geturl(), r.read(1_500_000).decode("utf-8", "ignore")
    except Exception as e:
        return getattr(e, "code", 0) or 0, u, ""

def text_of(h):
    h = re.sub(r'<(script|style|noscript)[^>]*>.*?</\1>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<a [^>]*href="mailto:([^"?]+)[^"]*"[^>]*>', r' \1 ', h, flags=re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h)))

def bd(u):
    return '.'.join(urllib.parse.urlparse(u).netloc.lower().split(':')[0].split('.')[-2:])

def classify(ctx):
    for k, rx in ROLE:
        if rx.search(ctx): return k
    return "general"

def one(o):
    oid, name, typ, home, feeds, gn, extra = o
    st, final, h = fetch(home)
    doms = {bd(home), bd(final)}
    pages = list(dict.fromkeys(extra)); xh = None
    if h:
        for m in X_RE.finditer(h):
            if m.group(1).lower() not in BAD_X: xh = m.group(1); break
        for href in re.findall(r'href="([^"#]+)"', h):
            u = urllib.parse.urljoin(final, html.unescape(href))
            if bd(u) in doms and KEY.search(urllib.parse.urlparse(u).path) and len(pages) < 14 and u not in pages:
                pages.append(u)
    found, ok = {}, []
    for p in pages:
        s, fu, ph = fetch(p)
        if s != 200 or not ph or bd(fu) not in doms | {bd(p)}: continue
        ok.append(fu); t = text_of(ph)
        if not xh:
            for m in X_RE.finditer(ph):
                if m.group(1).lower() not in BAD_X: xh = m.group(1); final = fu; break
        for m in EMAIL.finditer(t):
            e = m.group(0).strip('.').lower()
            if re.search(r'\.(png|jpe?g|gif|svg|webp)$', e) or 'example' in e or 'sentry' in e or 'wixpress' in e: continue
            ctx = t[max(0, m.start()-140): m.end()+60]
            found.setdefault(("email", e), (classify(ctx), fu, ctx.strip()))
        for m in PHONE.finditer(t):
            if re.search(r'fax', t[max(0, m.start()-25):m.start()], re.I): continue
            v = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"; ctx = t[max(0, m.start()-120): m.end()+40]
            found.setdefault(("phone", v), (classify(ctx), fu, ctx.strip()))
    contacts = [dict(kind=k, value=v, role=r, source_url=u, context=c[:260]) for (k, v), (r, u, c) in found.items()]
    links, seen = [], set()
    for u in ok:
        path = urllib.parse.urlparse(u).path.lower()
        for role, rx in [("tips", r'tip'), ("corrections", r'correct|standard|ethic|ombuds|public-?editor'), ("letters", r'letter'),
                         ("contact", r'contact|feedback|help'), ("leadership", r'masthead|leadership|staff|about')]:
            if re.search(rx, path) and u not in seen:
                seen.add(u); links.append(dict(role=role, url=u)); break
    return dict(id=oid, name=name, type=typ, homepage=home, homepage_status=st, x_handle=xh,
                x_source_url=final if xh else None, contacts=contacts, pages=links, checked_pages=len(ok))

if __name__ == "__main__":
    only = set(sys.argv[1:]); todo = [o for o in OUTLETS if not only or o[0] in only]
    with cf.ThreadPoolExecutor(14) as ex: res = list(ex.map(one, todo))
    out = os.path.join(os.path.dirname(__file__), "..", "data", "media_contacts_raw.json")
    old = {r["id"]: r for r in json.load(open(out))} if (only and os.path.exists(out)) else {}
    for r in res: old[r["id"]] = r
    json.dump([old[o[0]] for o in OUTLETS if o[0] in old], open(out, "w"), indent=1)
    for r in res: print(f'{r["id"]:16} home={r["homepage_status"]} pages={r["checked_pages"]} contacts={len(r["contacts"])} links={len(r["pages"])} x={r["x_handle"]}')
