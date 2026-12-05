import json
items={i['id']:i for i in json.load(open('jfk_items.json'))}
groups=[
("1. What the CIA knew about Oswald (files declassified 2023-2026)",["cia-oswald-file-180-pages","helms-mccone-minimal-1964","angleton-hsca-testimony-2023","jane-roman-nov-1963","amsanta-fpcc-penetration","dallas-mayor-cabell-cia","schlesinger-memo-2025"]),
("2. Joannides, the DRE and the media (July 2025 file)",["joannides-howard-gebler-2025","dre-first-day-coverage","dispatch-1035-960-truthcheck"]),
("3. Obstruction, destroyed records and records still withheld",["tunheim-we-were-misled","hardway-hsca-obstruction","pearcy-missing-ig-report","withheld-records-2026","church-committee-boxes-sealed","nara-fdn-noncompliance","secret-service-records-pulped","cia-1992-sequestered-plan","mclendon-cia-file-items-removed","private-holdings-withheld"]),
("4. New sworn medical and witness testimony (2023-2026)",["curtis-sworn-testimony","parkland-36-and-21-officers","horne-autopsy-photos","burkley-doubts","landis-bullet-2023","rockefeller-neuromuscular","acoustics-reassessed","bolden-testimony"]),
("5. Jack Ruby",["west-mkultra-ruby","ruby-letter-mclendon"]),
("6. RFK and the Russian dossier (Oct 2025)",["rfk-bolshakov-memo","russian-dossier-oswald-ussr"]),
("7. The releases, the lawsuit and the report itself",["eo14176-releases","jan-2026-nsa-source-6","ssn-breach-2025","rfk-papers-released","mff-lawsuit-2026","house-report-recommendations","report-authorship-critics"]),
("8. Counterpoints and claims the site should NOT present as fact",["james-files-debunked","herminio-diaz-file","kiriakou-israel-claim","rogan-misquote","luna-personal-view"]),
]
used=[i for g in groups for i in g[1]]; assert sorted(used)==sorted(items), set(items)-set(used)
out=[]
w=out.append
w(open('md_head.md').read())
for title,ids in groups:
    w(f"\n## {title}\n")
    for k in ids:
        i=items[k]
        w(f"### {i['title']}\n")
        w(f"**{i['label']}** · came out: {i['date']} · id: `{i['id']}`  \n**Primary document:** {i['primary_document']}\n")
        w(f"{i['summary']}\n")
        w(f"- **What's new:** {i['whats_new']}")
        w(f"- **Then (official account):** {i['what_official_account_said']}")
        w(f"- **What the record shows:** {i['what_record_shows']}")
        w(f"- **Counterpoint:** {i['counterpoint']}")
        w("- **Sources:** "+"; ".join(f"[{s['title']}]({s['url']})" for s in i['sources'])+"\n")
w(open('md_tail.md').read())
open('jfk_deep.md','w').write("\n".join(out))
print("ok", len(items))
