#!/usr/bin/env python3
"""Official member directory: DC office phones from the Senate (senate.gov contact XML) and the House Clerk (clerk.house.gov MemberData.xml). Senate email field is an official web form; House XML has no email or form field, so those stay 'web form only'."""
import json, re, os, urllib.request, xml.etree.ElementTree as ET, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0"}
SEN = "https://www.senate.gov/general/contact_information/senators_cfm.xml"; HOU = "https://clerk.house.gov/xml/lists/MemberData.xml"
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
def phone(p): return re.sub(r"\s+", " ", (p or "").strip())
out = []
s = ET.fromstring(get(SEN))
for m in s.findall("member"):
    t = lambda k: (m.findtext(k) or "").strip()
    out.append(dict(chamber="Senate", name=f"{t('first_name')} {t('last_name')}", last=t("last_name"), party=t("party"), state=t("state"), district="", phone=phone(t("phone")), office=t("address"), form=t("email") if t("email").startswith("http") else "", website=t("website"), bioguide=t("bioguide_id"), source=SEN))
h = ET.fromstring(get(HOU))
for m in h.find("members").findall("member"):
    i = m.find("member-info"); 
    if i is None or not (i.findtext("lastname") or "").strip(): continue   # vacant seat
    t = lambda k: (i.findtext(k) or "").strip()
    st = i.find("state"); sd = m.findtext("statedistrict") or ""
    room = f"{t('office-room')} {({'CHOB':'Cannon','LHOB':'Longworth','RHOB':'Rayburn'}).get(t('office-building'), t('office-building'))} House Office Building, Washington, DC {t('office-zip')}".strip()
    out.append(dict(chamber="House", name=t("official-name") or f"{t('firstname')} {t('lastname')}", last=t("lastname"), party=t("party"), state=st.get("postal-code") if st is not None else sd[:2], district=t("district"), phone=phone(t("phone")), office=room, form="", website="", bioguide=t("bioguideID"), source=HOU))
out = [o for o in out if o["phone"]]
json.dump(dict(note="Official DC office phones: Senate from senate.gov's contact XML, House from the Clerk of the House member XML. Senate entries link their official contact form. The House file publishes no email or form, so House members stay web-form-only (find yours at house.gov).", published=datetime.date.today().isoformat(), sources=[SEN, HOU], members=out), open(f"{R}/data/congress.json", "w"), ensure_ascii=False)
print(len(out), "members;", sum(o["chamber"] == "Senate" for o in out), "senators")
