#!/usr/bin/env python3
"""Race-omission check (facts only, no intent claims).
For each article URL listed for a case in data/accused_sources.json it downloads the page, strips markup, and looks for a race/ethnicity word
used to describe the accused (same sentence as a suspect word or the defendant's surname). It records: 'states' (quote), 'omits' (no such sentence found),
or 'unchecked' (page could not be fetched). It never infers race. Output: data/accused_race_check.json."""
import json, os, re, sys, html, urllib.request, concurrent.futures as cf, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
PERSON = r"(?:man|male|woman|female|teen|teenager|boy|girl|suspect|person|individual|youth|defendant|offender|attacker|assailant)"
RACE = re.compile(r"\b(?:((?i:black|white|hispanic|latino|latina|asian|caucasian))\s+" + PERSON + r"s?|(?:is|was|who is|described as|identified as)\s+(Black|Hispanic|Latino|Latina|Asian|Caucasian)\b|(African[- ]American)|(Palestinian) parents)\b")
def fetch(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
        return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
    except Exception as e: return None
def text(s):
    s = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", s); s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s))
def check(item, words):
    if item.get("manual_result"): return dict(item, result=item["manual_result"], note=item.get("manual_note", "read by hand"))
    s = fetch(item["url"])
    if not s: return dict(item, result="unchecked", note="page could not be fetched automatically")
    t = text(s); sents = re.split(r"(?<=[.!?])\s+", t)
    sub = re.compile(r"\b(" + "|".join(map(re.escape, words)) + r")\b", re.I)
    for x in sents:
        if 30 < len(x) < 400 and RACE.search(x) and sub.search(x):
            m = RACE.search(x); term = next((g for g in m.groups() if g), "")
            if re.search(r"accused|claimed|ignoring|ignored|alleg\w* that|commun|if it were|talking point|conservative", x, re.I) and not re.search(r"described|identified|police|according to", x, re.I): continue  # other people's claims or community references, not a description of the accused
            return dict(item, result="states", quote=x.strip()[:300], term=term)
    return dict(item, result="omits", note="no sentence pairing a race/ethnicity word with the accused found in the fetched text")
def main():
    src = json.load(open(os.path.join(D, "accused_sources.json")))
    out = {}
    for key, c in src["cases"].items():
        with cf.ThreadPoolExecutor(6) as ex: res = list(ex.map(lambda i: check(i, c["subject_words"]), c["articles"]))
        out[key] = dict(checked=datetime.date.today().isoformat(), results=res)
        print(key, {r: sum(1 for x in res if x["result"] == r) for r in ("states", "omits", "unchecked")}, flush=True)
    json.dump(dict(method="Fetched each listed article and searched its text for a race or ethnicity word in a sentence that also names the accused or uses a suspect word. 'omits' means that no such sentence was found in the page text we could fetch (not that the outlet intended anything). 'unchecked' means the page could not be fetched automatically.", cases=out), open(os.path.join(D, "accused_race_check.json"), "w"), indent=1)
if __name__ == "__main__": main()
