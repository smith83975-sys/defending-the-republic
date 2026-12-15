/* Defending the Republic: single-page front end (no build step). Data: data/*.json
   One scrolling page with anchor nav. Details open in accessible pop-outs (stacked, with Back).
   Permalinks: #/item/<id> #/goal/<id> #/history/<id> #/clause/<id> #/blackout/<date>/<id> #/record/<id> #/data/<area>-<n> */
(() => {
const CFG = window.SITE_CONFIG || {};
const S = { goals: [], goalById: {}, matches: [], meta: {}, outlets: [], outletById: {}, demo: null, areaById: {}, sources: {},
  con: null, clauseById: {}, hist: null, histById: {}, rec: null, recById: {}, imgs: {}, agencies: {}, bo: null, boIndex: null };
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const enc = encodeURIComponent;
const ET_FMT = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" });
const fmtET = (iso) => { try { return ET_FMT.format(new Date(iso)) + " ET"; } catch { return iso; } };
const baseURL = () => (CFG.SITE_URL || (location.origin + location.pathname)).replace(/#.*$/, "");
const permalink = (route) => baseURL() + "#/" + route;
const DAY = 864e5;
const NEWTAB = 'target="_blank" rel="noopener noreferrer"';
const HOUSE = "https://www.house.gov/representatives/find-your-representative";
const SENATE = "https://www.senate.gov/senators/senators-contact.htm";
const J = (n) => fetch("data/" + n + "?t=" + Date.now()).then(r => { if (!r.ok) throw new Error(n + " " + r.status); return r.json(); });
const J0 = (n, d) => J(n).catch(() => d);

S.newIds = new Set(); S.newBo = new Set(); S.sig = "";
async function load(first) {
  const prevIds = new Set(S.matches.map(m => m.id)); const prevBo = new Set((S.bo?.stories || []).map(x => x.id));
  const [g, m, c, d, s, con, hist, rec, imgs, ag, fs, bi] = await Promise.all([J("goals.json"), J("matches.json"), J("media_contacts.json"), J("demoralization.json"), J("sources.json"),
    J("constitution.json"), J("history.json"), J0("records_watch.json", { cases: [], systemic: [] }), J0("records_images.json", { images: {} }), J0("agency_contacts.json", { agencies: [] }),
    J0("feed_status.json", { feeds: [] }), J0("blackout/index.json", { dates: [] })]);
  S.cases = (await J0("case_studies.json", { cases: [] })).cases; S.caseById = Object.fromEntries(S.cases.map(c => [c.id, c]));
  S.intel = await J0("intel_press.json", null); if (S.intel) S.intel.events.forEach(e => { S.histById[e.id] = e; });
  S.photos = (await J0("photo_credits.json", { photos: {} })).photos; S.cong = (await J0("congress.json", { members: [] })).members; S.acc = await J0("accused.json", { entries: {} }); S.cases?.forEach(c => { c._place = S.acc.entries["case:" + c.id]?.place || ""; }); S.cc = await J0("contact_cards.json", { cards: {}, people: {} });
  S.boDays = (await Promise.all((bi.dates || []).slice(-30).map(d => J0("blackout/" + d + ".json", null)))).filter(Boolean);
  const jr = await J0("jfk_research.json", null);
  S.g63 = await J0("goals_1963.json", null);
  S.jfkMeta = jr; S.jfkR = (jr?.items || []).filter(e => e.id && e.title && e.summary && ["DOCUMENTED", "REPORTED", "UNPROVEN"].includes(e.status) && e.sources?.length)
    .map(e => ({ ...e, counter: [], clauses: [], goals: [], cost: "", note: "", country: "United States", track: "intel", block: "jfk-research", research: true }));
  S.ctl = await J0("ownership_controllers.json", { owners: {}, outlets: {}, legend: {} }); S.own = await J0("ownership.json", null); S.ownByOutlet = S.own ? Object.fromEntries(S.own.outlets.map(o => [o.outlet_id, o])) : {};
  S.goals = g.goals; S.goalById = Object.fromEntries(S.goals.map(x => [x.id, x]));
  S.matches = m.items; S.meta = m.meta;
  S.outlets = c.outlets; S.outletById = Object.fromEntries(S.outlets.map(o => [o.id, o]));
  S.demo = d; S.areaById = Object.fromEntries(d.areas.map(a => [a.id, a])); S.sources = s;
  S.con = con; S.clauseById = Object.fromEntries(con.provisions.map(p => [p.id, p]));
  S.hist = hist; S.histById = Object.fromEntries(hist.events.map(h => [h.id, h])); if (S.intel) S.intel.events.forEach(e => { S.histById[e.id] = e; }); S.jfkR.forEach(e => { S.histById[e.id] = e; });
  S.rec = rec; S.recById = Object.fromEntries([...rec.cases, ...rec.systemic].map(r => [r.id, r]));
  S.imgs = imgs.images || {}; S.agencies = Object.fromEntries((ag.agencies || []).map(a => [a.id, a]));
  S.feedStatus = fs; S.boIndex = bi;
  if (bi.latest) S.bo = await J0("blackout/" + bi.latest + ".json", S.bo);
  $("#last-updated").innerHTML = `Arena reports last updated <b>${esc(fmtET(S.meta.last_updated))}</b> · ${S.matches.length.toLocaleString()} matched headlines · ${S.outlets.length} outlets re-checked every 15 minutes`;
  const sig = [S.meta.last_updated, S.bo?.generated, S.matches.length, S.cases.length, S.own?.last_updated, S.jfkR.length, S.boDays.length, S.boDays.map(d => d.generated).join(",")].join("|");
  if (!first && sig === S.sig) { updateClock(); return; }
  S.sig = sig;
  S.newIds = first ? new Set() : new Set(S.matches.filter(m => !prevIds.has(m.id)).map(m => m.id));
  S.newBo = first ? new Set() : new Set((S.bo?.stories || []).filter(x => !prevBo.has(x.id)).map(x => x.id));
  render(first);
  if (S.newIds.size || S.newBo.size) { toast(`NEW: ${S.newIds.size} arena report${S.newIds.size === 1 ? "" : "s"}${S.newBo.size ? `, ${S.newBo.size} Blackout item${S.newBo.size === 1 ? "" : "s"}` : ""}`); clearTimeout(S._newT); S._newT = setTimeout(() => { S.newIds = new Set(); S.newBo = new Set(); document.querySelectorAll(".is-new").forEach(e => e.classList.remove("is-new")); document.querySelectorAll(".new-tag").forEach(e => e.remove()); }, 30000); }
}

/* ---------- actions: share, mailto, reps, records requests, donate ---------- */
const tally = { get() { try { return JSON.parse(localStorage.getItem("dtr_tally") || "{}"); } catch { return {}; } },
  add(kind) { const t = this.get(); t[kind] = (t[kind] || 0) + 1; t.total = (t.total || 0) + 1; localStorage.setItem("dtr_tally", JSON.stringify(t)); renderTally(); } };
const today = () => new Date().toLocaleDateString("en-CA", { timeZone: "America/New_York" });
function check(item) { const k = "dtr_check_" + today(); let c = {}; try { c = JSON.parse(localStorage.getItem(k) || "{}"); } catch {} c[item] = true; localStorage.setItem(k, JSON.stringify(c)); renderChecklist(); }
function mailto(to, subject, body) { return `mailto:${to ? String(to).replace(/[^A-Za-z0-9._%+@,-]/g, "") : ""}?subject=${enc(subject)}&body=${enc(body)}`; }
function shareText(it) {
  if (it.kind === "match") {
    const g = it.goal_ids.map(id => S.goalById[id]).filter(Boolean)[0]; const a = it.area_ids.map(id => S.areaById[id]).filter(Boolean)[0];
    const rel = g ? `related to ${g.party} stated goal: ${g.title}` : a ? `related to the "${a.name}" front (Bezmenov's framework)` : "";
    return `${it.outlet}: "${it.title}"${rel ? " — " + rel : ""}. Arena report (keyword-based match):`;
  }
  if (it.kind === "goal") return `${it.party} stated goal: "${it.title}". From the party's own published documents. Defend the Constitution:`;
  if (it.kind === "history") return `History's Warning: ${it.title} (${it.country}, ${it.years}). ${it.cost}`;
  if (it.kind === "clause") return `Defend the Constitution: ${it.name}: "${it.text.slice(0, 180)}${it.text.length > 180 ? "…" : ""}"`;
  if (it.kind === "blackout") return `What they didn't tell you: "${it.headline}". Carried by ${it.n_covered} outlets, not found in ${it.n_not_found} major national feeds we checked.`;
  if (it.kind === "record") return `Records Integrity Watch: ${it.title} (${it.jurisdiction}). Documented with sources:`;
  if (it.kind === "case") { const c = it.c || S.caseById?.[(it.route || "").split("/")[1]]; return c?.share || `${it.title}. Killed Aug 22, 2025. Most national outlets first reported it 16+ days later. See the sourced timeline:`; }
  if (it.kind === "owner") return `${it.title}. Know who owns your news, with every claim sourced:`;
  if (it.kind === "data") return `${it.area} front: ${it.stat} (${it.source})`;
  return it.title || "";
}
function shareLinks(it, full) { return share1(it) + ownLine(it) + mediaBar(it); }
function donateBtn(big) {
  if (CFG.DONATE_URL) return `<a class="btn btn-donate ${big ? "btn-big" : ""}" href="${esc(CFG.DONATE_URL)}" ${NEWTAB} data-act="donate" data-toast="Opening secure checkout…">Donate</a>`;
  return `<a class="btn btn-donate soon ${big ? "btn-big" : ""}" href="#enlist" title="Donation link not configured yet">Donate</a>`;
}
function repsTemplate(it, clauses) {
  const cl = (clauses || []).map(id => S.clauseById[id]).filter(Boolean)[0];
  return `Dear Representative / Senator,\n\nI am a constituent writing about: ${it.title || it.headline || it.name}\n${permalink(it.route)}${it.url && !String(it.url).startsWith("#") ? "\nSource: " + it.url : ""}\n\n${cl ? `This bears on ${cl.name}: "${cl.text}"\n\n` : ""}${it.id === "jfk-latest-house-2026" ? "I ask you to support the House Oversight Task Force's Nov. 30, 2026 recommendations, including that Congress rebuke the CIA for its personnel's conduct, and to require the full release of every remaining JFK assassination record under the JFK Records Act." : "I ask you to defend the Constitution on this issue: hold oversight where warranted, demand accurate public records, and tell me where you stand."}\n\nRespectfully,\n[Your name]\n[Street address, City, State ZIP: required by congressional offices to verify constituents]`;
}
function foiaTemplate(it, agencyName) {
  return `To the Public Records Officer${agencyName ? ", " + agencyName : ""}:\n\nUnder the applicable public records law (the federal Freedom of Information Act, 5 U.S.C. § 552, or your state's public records act), I request copies of the following records:\n\n1. Records, data dictionaries, policies and training materials concerning: ${it.title || it.headline}\n2. Any audits, corrections, or internal reviews on this subject from [start date] to the present.\n\nReference: ${permalink(it.route)}\n\nPlease provide the records electronically. If any portion is withheld, cite the specific exemption and release all reasonably segregable portions. I am willing to pay reasonable fees up to $[amount]; please contact me before exceeding that amount.\n\nThank you,\n[Your name]\n[Email]`;
}
/* The ACT NOW bar: ends every card (compact) and every pop-out (full). */
/* ---------- "No Targets. Just Truth." seal: reusable, added to every item automatically ---------- */
const FLAG_MINI = `<svg class="seal-flag" viewBox="0 0 19 10" aria-hidden="true"><rect width="19" height="10" fill="#B22234"/><g fill="#fff"><rect y="1.54" width="19" height=".77"/><rect y="3.08" width="19" height=".77"/><rect y="4.62" width="19" height=".77"/><rect y="6.15" width="19" height=".77"/><rect y="7.69" width="19" height=".77"/></g><rect width="7.6" height="5.38" fill="#0A1F44"/></svg>`;
const SEAL_TEXT = "No Targets. Just Truth.";
function srcCount(x) { const s = typeof x === "string" ? x : JSON.stringify(x || {}); return new Set((s.match(/https?:\/\/[^\s"'<>\\)]+/g) || []).filter(u => !/platform\.twitter|x\.com\/intent|facebook\.com\/sharer|reddit\.com\/submit|linkedin\.com\/sharing|house\.gov|senate\.gov|fec\.gov\/data/.test(u))).size; }
function truthSeal(n) { return `<div class="truth-foot"><span class="seal" title="${SEAL_TEXT} We name institutions and cite sources. We never target people.">${FLAG_MINI}<b>${SEAL_TEXT}</b></span>${n != null ? ` <span class="seal-src">• Sources: ${n}</span>` : ""}</div>`; }
function actBar(it, o = {}) {
  const compact = !!o.compact;
  if (compact) return `<div class="act compact"><span class="act-lbl">TAKE YOUR STAND</span>${shareLinks(it, false)}
    ${o.rebut !== false ? `<button class="btn btn-fire" data-open="${esc(it.route)}" data-focus="return-fire">⚑ ${it.kind === "record" ? "Demand a Correction" : "Answer the Press"}</button>` : ""}
    <button class="btn btn-ghost" data-open="${esc(it.route)}">▶ Enter the Record</button>${donateBtn()}</div>${truthSeal(srcCount(it))}`;
  const reps = repsTemplate(it, o.clauses);
  const foia = foiaTemplate(it, o.agencyName);
  return `<section class="act full" aria-label="Act now"><h3 class="act-h">TAKE YOUR STAND: Honor the Record</h3>
    <div class="act-grid">
      <div class="act-box"><h4>1 · Share the Truth</h4><div class="sharebar">${shareLinks(it, true)}</div></div>
      ${o.rebutHTML ? `<div class="act-box"><h4>2 · ${it.kind === "record" ? "Demand a Correction" : "Answer the Press"}</h4>${o.rebutHTML}</div>` : ""}
      <div class="act-box"><h4>${o.rebutHTML ? 3 : 2} · Contact Your Representatives</h4>
        <p><a class="btn btn-navy" href="${HOUSE}" ${NEWTAB} data-act="reps">Find your House member</a> <a class="btn btn-navy" href="${SENATE}" ${NEWTAB} data-act="reps">Contact your Senators</a></p>
        <textarea class="tmpl" aria-label="Message to your representatives">${esc(reps)}</textarea><button class="btn btn-ghost" data-copy-prev data-act="reps">Copy message</button></div>
      <div class="act-box"><h4>${o.rebutHTML ? 4 : 3} · File a Records Request</h4>
        <p><a class="btn btn-ghost" href="${esc(mailto(o.recordsTo || "", "Public records request: " + (it.title || it.headline || it.name || ""), foia))}" data-act="foia" data-toast="Sent to your email app">✉ Email records request${o.recordsTo ? " to " + esc(o.recordsTo) : ""}</a>
        ${o.recordsPage ? `<a class="btn btn-ghost" href="${esc(o.recordsPage)}" ${NEWTAB}>Agency records page</a>` : ""}</p>
        <textarea class="tmpl" aria-label="Records request template">${esc(foia)}</textarea><button class="btn btn-ghost" data-copy-prev data-act="foia">Copy request</button></div>
      <div class="act-box"><h4>${o.rebutHTML ? 5 : 4} · Stand With the Republic</h4>${donateBtn(true)}<p class="src">Contributions are not tax-deductible. No card data touches this site.</p></div>
    </div>
    <p class="lawful"><b>Code of honor:</b> a contest of ideas and words. Letters, calls, shares, records requests and votes, offered with courage and respect. Never harass, threaten or dox anyone.</p></section>`;
}

/* ---------- building blocks ---------- */
function outletRebut(o, m) {
  o = o || { name: m.outlet, emails: [], phones: [], pages: [] };
  const pick = (r) => o.emails.find(e => r.includes(e.role));
  const to = pick(["corrections"]) || pick(["letters"]) || pick(["feedback", "tips", "general"]) || null;
  const goals = (m.goal_ids || []).map(id => S.goalById[id]).filter(Boolean);
  const subject = `Response to: ${m.title}`;
  const tmpl = `To the editors of ${o.name},\n\nI am writing about your article "${m.title}" (${m.url}).\n\n[State plainly what you believe is inaccurate, missing, or one-sided. Cite facts and sources.]\n\n${goals.length ? `For context, this topic relates to a goal the ${goals[0].party} has published in its own documents: "${goals[0].title}" (${goals[0].citation.url}).\n\n` : ""}I request a correction or clarification where warranted, and that you consider this letter for publication.\n\nRespectfully,\n[Your name]\n[City, State]`;
  const xText = o.x_handle ? `@${o.x_handle} Re: "${m.title}": ` : `Re: "${m.title}": `;
  const em = (r) => o.emails.filter(e => e.role === r).map(e => `<a href="mailto:${esc(e.value)}" data-act="rebut">${esc(e.value)}</a> <span class="src">[<a href="${esc(e.source_url)}" ${NEWTAB}>source</a>]</span>`).join("<br>");
  const pg = (r) => (o.pages || []).filter(p => p.role === r).slice(0, 2).map(p => `<a href="${esc(p.url)}" ${NEWTAB}>${esc(p.url.replace(/^https?:\/\//, "").slice(0, 60))}</a>`).join("<br>");
  const ph = (o.phones || []).map(p => `<a href="tel:${esc(p.value)}">${esc(p.value)}</a> (${esc(p.role)}) <span class="src">[<a href="${esc(p.source_url)}" ${NEWTAB}>source</a>]</span>`).join("<br>");
  const row = (l, v) => v ? `<dt>${l}</dt><dd>${v}</dd>` : "";
  return `<div id="return-fire">${outletBox(o, o.name)}${(o.pages || []).length ? `<p class="src">Official pages: ${o.pages.slice(0, 4).map(p => `<a href="${esc(p.url)}" ${NEWTAB}>${esc(p.role)}</a>`).join(" · ")}</p>` : ""}
    <textarea class="tmpl rebut-text" aria-label="Your response">${esc(tmpl)}</textarea>
    <p><a class="btn btn-red rebut-mail" href="${esc(mailto(to?.value, subject, tmpl))}" data-act="rebut" data-toast="Sent to your email app">✉ Email ${to ? esc(to.value) : "(add recipient)"}</a>
    <button class="btn btn-ghost" data-copy-prev2 data-act="rebut">Copy text</button>
    <a class="btn btn-ghost" href="https://x.com/intent/post?text=${enc(xText)}&url=${enc(m.url)}" data-act="rebut" data-toast="Opening X…">Reply publicly on X${o.x_handle ? " @" + esc(o.x_handle) : ""}</a></p>
    <p class="src">Official, published business contacts from the outlet's own pages. Subject line: "${esc(subject)}".</p></div>`;
}
function clauseBlock(ids, max = 3) {
  const cs = [...new Set(ids)].map(id => S.clauseById[id]).filter(Boolean).slice(0, max);
  if (!cs.length) return "";
  return `<section class="cld"><h3>★ Constitutional Line of Defense</h3>${cs.map(c => `<blockquote><button class="linklike" data-open="clause/${c.id}"><b>${esc(c.name)}</b></button><br>"${esc(c.text)}" <span class="src">(<a href="${esc(c.source_url)}" ${NEWTAB}>National Archives</a>)</span></blockquote>`).join("")}</section>`;
}
function histChips(ids) { return ids.map(id => S.histById[id]).filter(Boolean).map(h => `<button class="hchip" data-open="history/${h.id}"><b>${esc(h.title)}</b><span>${esc(h.country)} · ${esc(h.years)}</span></button>`).join(""); }
function whereLeads(themes, hids) {
  const th = themes.map(t => S.hist.themes[t]).filter(Boolean);
  if (!th.length) return "";
  return `<section class="leads"><h3>⚠ Where This Leads: Future Casualties</h3><p class="label-analysis">SITE ANALYSIS / PROJECTION, NOT REPORTED FACT</p>
    ${th.slice(0, 2).map(t => `<p><b>${esc(t.title)}.</b> ${esc(t.text)}</p>`).join("")}
    <h4>History's Warning: click an example</h4><div class="hchips">${histChips(hids)}</div><p class="src">${esc(S.hist.caveat)}</p></section>`;
}
const goalMap = (id) => S.con.goal_map[id] || { clauses: [], themes: [], history: [] };
const areaMap = (id) => S.con.area_map[id] || { clauses: [], history: [] };
function itemClauses(m) { return [...m.goal_ids.flatMap(id => goalMap(id).clauses), ...m.area_ids.flatMap(id => areaMap(id).clauses)]; }
function goalChips(m) {
  return m.goal_ids.map(id => S.goalById[id]).filter(Boolean).map(g => `<button class="tag party-${g.party}" data-open="goal/${g.id}">${g.party}: ${esc(g.title)}</button>`).join("")
    + m.area_ids.map(id => S.areaById[id]).filter(Boolean).map(a => `<a class="tag area" href="#dm-${a.id}">Demoralization: ${esc(a.name)}</a>`).join("");
}
function agencyBlock(aid) {
  const a = S.agencies[aid]; if (!a) return "";
  const pages = (a.pages || []).map(p => ({ label: (p.role || "page").replace(/_/g, " "), url: p.url }));
  const soc = (a.social || []).slice(0, 2).map(x => ({ label: x.value.replace(/^https?:\/\/(www\.)?/, ""), url: x.value }));
  return cbox({ title: a.name, sub: a.jurisdiction, emails: a.emails, phones: a.phones, links: [...pages, ...soc], formUrl: a.emails?.length ? null : (pages.find(p => /form|contact|public/.test(p.label)) || pages[0])?.url });
}
function imgFig(key) {
  const im = S.imgs[key]; if (!im) return "";
  return `<figure class="recimg"><img src="${esc(im.file)}" alt="${esc(im.caption)}" loading="lazy"><figcaption>${esc(im.caption)} · <a href="${esc(im.source_url)}" ${NEWTAB}>Source</a> (${esc(im.date)}) · <i>${esc(im.basis)}</i></figcaption></figure>`;
}
function previewCard(p) { return `<a class="preview" href="${esc(p.url)}" ${NEWTAB}><span class="pv-outlet">${esc(p.outlet)}</span><b>${esc(p.headline)}</b><span class="pv-cta">View photo / story at ${esc(p.outlet)} ↗</span>${p.note ? `<span class="src">${esc(p.note)}</span>` : ""}</a>`; }

/* ---------- pop-out content (one builder per permalink type) ---------- */
/* ---------- ownership ---------- */
function ownerBadge(oid) {
  const o = S.ownByOutlet?.[oid]; if (!o) return "";
  const top = o.controller || o.owner;
  return `<button class="owner-badge ${o.foreign ? "foreign" : ""}" data-open="owner/${esc(o.owner_id)}" title="Who owns ${esc(o.outlet)}">${(() => { const fn = ownerFaceName(o.owner_id); return fn && photoOf(fn) ? face(fn, 20, "mini") : ""; })()}Owned by ${esc(o.parent)} → ${esc(top)}${o.foreign ? ` <b class="red">⚑ foreign stake (documented)</b>` : ""}</button>`;
}
function ownersOf(ids) { // group outlet ids by owner, for blackout notes
  const g = {}; ids.forEach(id => { const o = S.ownByOutlet?.[id]; if (o) (g[o.owner_id] = g[o.owner_id] || { o, outlets: [] }).outlets.push(o.outlet); });
  return Object.values(g).sort((a, b) => b.outlets.length - a.outlets.length);
}
function ownNote(s) {
  const nf = ownersOf(s.not_found.filter(n => n.status === "not found").map(n => n.outlet_id));
  const cv = ownersOf(s.covered.filter(c => c.outlet_id).map(c => c.outlet_id));
  if (!nf.length) return "";
  const row = (x) => `<li><button class="linklike" data-open="owner/${esc(x.o.owner_id)}">${esc(S.own.owners[x.o.owner_id].name)}</button>${x.o.foreign ? ' <b class="red">⚑</b>' : ""}: ${x.outlets.map(esc).join(", ")}</li>`;
  return `<h3>Who owns the outlets that skipped it</h3><ul class="mini">${nf.map(row).join("")}</ul>
    <details><summary>Who owns the outlets that covered it</summary><ul class="mini">${cv.map(row).join("")}</ul></details>
    <p class="src">Ownership from data/ownership.json (cited on each owner's page). We record who owns the outlets; we do not claim an owner decided what to cover.</p>`;
}
function ownSrc(list) { return list.map(x => `<li><a href="${esc(x.url)}" ${NEWTAB}>${esc(x.title)}</a>${x.check && x.check !== "ok" ? ` <span class="src">(${x.check === "blocked-bot" ? "site blocks automated link checks; verified manually" : esc(x.check)})</span>` : ""}</li>`).join(""); }
function caseRows(c) {
  const th = c.late_after || 14;
  const when = (r) => /T00:00:00/.test(r.first) || !c.times ? esc(r.first.slice(0, 10)) : esc(fmtET(r.first));
  return c.timeline.map(r => { const o = r.outlet_id ? S.ownByOutlet?.[r.outlet_id] : null; const name = r.outlet || o?.outlet || S.outletById[r.outlet_id]?.name || r.site;
    const late = r.days_after != null && r.days_after >= th;
    return `<tr><td><b>${esc(name)}</b>${r.scope === "local" || (r.outlet && !r.outlet_id) ? ' <span class="tag">local</span>' : ""}<br>${r.outlet_id ? ownerBadge(r.outlet_id) : ""}</td>
      <td>${r.first ? when(r) : "<i>not found</i>"}</td><td>${r.days_after != null ? `<b class="${late ? "red" : ""}">${r.days_after} day${r.days_after === 1 ? "" : "s"}</b>` : "—"}</td>
      <td>${r.url ? `<a href="${esc(r.url)}" ${NEWTAB}>${esc(r.title)}</a>${r.how && c.times ? `<br><span class="src">time: ${esc(r.how)}</span>` : ""}` : `<span class="src">${esc(r.note || "")}</span>`}</td></tr>`; }).join("");
}
function xEmbed(c) {
  const x = c.x_post; if (!x) return "";
  return `<div class="xgate" id="xgate-${esc(c.id)}"><p><b>⚠ ${esc(x.warning)}</b></p><button class="btn btn-red" data-xembed="${esc(x.url)}">Graphic content: tap to view the post on X</button>
    <p class="src">Shared post: ${esc(x.author)}, ${esc(x.date)}. "${esc(x.text)}" · <a href="${esc(x.url)}" ${NEWTAB}>open on x.com</a></p></div>`;
}
function familyBlock(f) {
  if (!f || !f.members?.length) return "";
  const kids = (p) => f.members.filter(m => (m.parent || null) === p);
  const node = (m) => { const c = kids(m.name); return `<li><span class="fnode">${face(m.name, 34)}<b>${esc(m.name)}</b><small>${esc(m.role.split(";")[0])}</small></span>${c.length ? `<ul>${c.map(node).join("")}</ul>` : ""}</li>`; };
  const tree = `<div class="ftree"><ul>${kids(null).map(node).join("")}</ul></div>`;
  const cards = f.members.map(m => `<div class="fcard"><div class="fc-h">${face(m.name, 56)}<h4>${esc(m.name)} <span class="src">${esc(m.relation)}</span><br>${faceCredit(m.name)}</h4></div>
    <p><b>Role:</b> ${esc(m.role)}${m.stake ? `<br><b>Stake / vote:</b> ${esc(m.stake)}` : ""}<br><b>Citizenship:</b> ${esc(m.citizenship)} · <b>Born:</b> ${esc(m.birthplace)}<br><b>Background:</b> ${esc(m.background)}</p>
    <p class="src">Sources: ${m.sources.map(x => `<a href="${esc(x.url)}" ${NEWTAB}>${esc(x.title)}</a>`).join(" · ")}</p></div>`).join("");
  return `<div class="cld"><h3>Family Control: ${esc(f.family)}</h3>${tree}${f.note ? `<p class="src">${esc(f.note)}</p>` : ""}${cards}
    <p class="src">"Country of origin" here means documented citizenship and birthplace only. It never means ethnicity, ancestry or religion. We list only people with a documented role, stake or seat, and never minors.</p></div>`;
}
/* ---------- faces + contact rows (verified photos only; initials otherwise) ---------- */
const slug = (n) => String(n).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
const initialsOf = (n) => String(n).replace(/\(.*?\)/g, "").split(/[\s,]+/).filter(w => /^[A-Za-zÀ-ÿ]/.test(w) && !/^(of|the|and|rep|sr|jr|iii|3rd|baron)\.?$/i.test(w)).filter((w, i, a) => i === 0 || i === a.length - 1).map(w => w[0].toUpperCase()).join("") || "?";
function photoOf(name) { return S.photos?.[slug(name)] || null; }
function face(name, size = 44, cls = "") {
  const p = photoOf(name);
  if (p) return `<img class="face ${cls}" src="${esc(p.file)}" width="${size}" height="${size}" loading="lazy" decoding="async" alt="Portrait of ${esc(name)}" title="${esc(p.label || ("Photo: " + (p.author || "see credit") + " · " + p.license))}">`;
  return `<span class="face initials ${cls}" style="width:${size}px;height:${size}px;font-size:${Math.round(size / 2.6)}px" role="img" aria-label="${esc(name)}: no verified photo, initials shown" title="No verified photo found: initials shown">${esc(initialsOf(name))}</span>`;
}
function portrait(name, size) { return `<figure class="portrait">${face(name, size, "big")}<figcaption>${faceCredit(name)}</figcaption></figure>`; }
function faceCredit(name) {
  const p = photoOf(name); if (!p) return `<span class="fcredit">No verified photo found</span>`;
  const t = p.credit_line || p.label || `Photo: ${p.author || "Wikimedia Commons"} · ${p.license}`;
  return `<span class="fcredit"><a href="${esc(p.source_url)}" ${NEWTAB} title="${esc(t)}">${esc(t.length > 58 ? t.slice(0, 56) + "…" : t)}</a></span>`;
}
function ownerFaceName(oid) {
  const w = S.own?.owners?.[oid]; if (!w) return null;
  const names = [...(w.people || []).map(p => p.name), ...((w.family?.members || []).map(m => m.name))];
  return names.find(n => photoOf(n)) || names[0] || null;
}
const telDigits = (p) => String(p).replace(/[^\d+]/g, "");
const telHref = (p) => { const d = String(p).replace(/[^\d]/g, ""); return "tel:" + (d.length === 10 ? "+1" + d : d.length === 11 && d[0] === "1" ? "+" + d : d); };
const cpB = (txt, what) => `<button class="cp" type="button" data-copy="${esc(txt)}" data-toast="${esc(what)} copied" aria-label="Copy ${esc(what)}">Copy</button>`;
const srcL = (u) => u ? `<a class="srcl" href="${esc(u)}" ${NEWTAB} aria-label="Official source page">source</a>` : "";
/* One contact box for everything: EMAIL and PHONE are the big actions; website, form, address and sources are small and secondary. */
function cbox(o) {
  const E = (o.emails || []).filter(e => e && e.value), P = (o.phones || []).filter(p => p && p.value);
  const eRow = E.slice(0, o.maxE || 3).map(e => `<div class="cl"><a class="cbtn mail" href="mailto:${esc(e.value)}"><span class="cic" aria-hidden="true">✉️</span><span class="ctx"><b>${esc(e.value)}</b>${e.role ? `<i>${esc(e.role)}</i>` : ""}</span></a>${cpB(e.value, "email")}${srcL(e.source_url)}</div>`).join("")
    || `<div class="cl"><span class="cbtn off"><span class="cic" aria-hidden="true">✉️</span><span class="ctx"><b>${o.formUrl ? "Web form only" : "No public email"}</b><i>${o.formUrl ? "no email address is published; use the official form" : "none published on its official pages"}</i></span></span>${o.formUrl ? `<a class="srcl" href="${esc(o.formUrl)}" ${NEWTAB}>open form</a>` : ""}</div>`;
  const pRow = P.slice(0, o.maxP || 3).map(p => `<div class="cl"><a class="cbtn tel" href="${esc(telHref(p.value))}"><span class="cic" aria-hidden="true">📞</span><span class="ctx"><b>${esc(p.value)}</b>${p.role ? `<i>${esc(p.role)}</i>` : ""}</span></a>${cpB(p.value, "phone")}${srcL(p.source_url)}</div>`).join("")
    || `<div class="cl"><span class="cbtn off"><span class="cic" aria-hidden="true">📞</span><span class="ctx"><b>No public phone</b><i>none published on its official pages</i></span></span></div>`;
  const links = [...(o.links || []).filter(l => l && l.url).map(l => `<a href="${esc(l.url)}" ${NEWTAB}>${esc(l.label)}</a>`),
    o.web ? `<a href="${esc(o.web)}" ${NEWTAB}>website</a>` : "", o.formUrl && E.length ? `<a href="${esc(o.formUrl)}" ${NEWTAB}>official form</a>` : "",
    o.x ? `<a href="https://x.com/${esc(o.x)}" ${NEWTAB}>@${esc(o.x)}</a>` : "", ...((o.sources || []).slice(0, 2).map((u, i) => `<a href="${esc(u)}" ${NEWTAB}>source ${i + 1}</a>`))].filter(Boolean);
  return `<div class="cbox" role="group" aria-label="Official contacts: ${esc(o.title)}"><div class="cbox-h">${esc(o.title)}${o.sub ? ` <span class="tag">${esc(o.sub)}</span>` : ""}</div>
    <div class="cbox-grid"><div class="ccol">${eRow}</div><div class="ccol">${pRow}</div></div>
    ${o.address ? `<div class="cmini">📍 ${esc(o.address)} ${cpB(o.address, "address")}</div>` : ""}${links.length ? `<div class="cmini">${links.join(" · ")}</div>` : ""}${o.note ? `<div class="cmini note">${esc(o.note)}</div>` : ""}</div>`;
}
const EPRI = { tips: 0, corrections: 1, feedback: 2, letters: 4, press: 5 };
const sortE = (E) => [...(E || [])].sort((a, b) => (EPRI[a.role] ?? 3) - (EPRI[b.role] ?? 3));
function outletBox(oc, name) {
  oc = oc || {}; const pg = (r) => (oc.pages || []).find(p => p.role === r)?.url;
  const form = pg("tips") || pg("contact") || (oc.pages || [])[0]?.url || null;
  return cbox({ title: name + ": newsroom", emails: sortE(oc.emails), phones: oc.phones, formUrl: oc.emails?.length ? null : form, web: oc.homepage, x: oc.x_handle, maxE: 4 });
}
function contactRow(card, label) {
  if (!card) return "";
  const E = [card.email && { value: card.email, role: "contact", source_url: card.email_source || card.sources?.[0] }, card.press_email && { value: card.press_email, role: "press", source_url: card.press_source || card.sources?.[0] }].filter(Boolean);
  const P = card.phone ? [{ value: card.phone, role: card.office ? "DC office" : "main / HQ", source_url: card.phone_source || card.sources?.[0] }] : [];
  if (!E.length && !P.length && !card.form && !card.website) return "";
  return cbox({ title: label || card.name, emails: E, phones: P, formUrl: card.form, web: card.website, address: card.address || card.office, x: card.x, sources: card.sources, note: card.note });
}
const PEOPLE_DET = [[/Oswald/, "Lee Harvey Oswald"], [/Helms/, "Richard Helms"], [/Angleton/, "James Angleton"], [/Joannides/, "George Joannides"], [/Dulles/, "Allen Dulles"], [/\bRuby\b/, "Jack Ruby"],
  [/Tunheim/, "John R. Tunheim"], [/\bLuna\b/, "Anna Paulina Luna"], [/Comer/, "James Comer"], [/Ratcliffe/, "John Ratcliffe"], [/Gabbard/, "Tulsi Gabbard"], [/Bolden/, "Abraham Bolden"]];
function peopleIn(text) { return PEOPLE_DET.filter(([re]) => re.test(text)).map(([, n]) => n).slice(0, 7); }
function peopleBlock(names, withContacts) {
  if (!names.length) return "";
  const keys = new Set(); names.forEach(n => (S.cc?.people?.[slug(n)] || []).forEach(k => keys.add(k)));
  const note = names.some(n => /Oswald|Ruby/.test(n) && photoOf(n)?.label) ? `<p class="src">Booking photos shown are official, public-domain records and are labeled as such.</p>` : "";
  return `<div class="people"><h3>People in this item</h3><div class="pfaces">${names.map(n => `<figure class="pf">${face(n, 56)}<figcaption><b>${esc(n)}</b>${faceCredit(n)}</figcaption></figure>`).join("")}</div>${note}
    ${withContacts && keys.size ? `<h3>Where to direct questions and records requests (official)</h3>${[...keys].map(k => contactRow(S.cc.cards[k])).join("")}<p class="src">Historical and deceased figures have no personal contact. These are the official archives and oversight offices.</p>` : ""}</div>`;
}
/* ---------- ON NOTICE: Media Coverage Scorecard (facts only, auto-built from the Blackout archive + case studies) ---------- */
function scoreData() {
  const M = {}; const get = (id, name) => (M[id] ||= { id, name, skipped: [], late: [], same: [], covered: 0 });
  (S.boDays || []).forEach(day => (day?.stories || []).forEach(s => {
    const route = `blackout/${day.date}/${s.id}`;
    (s.not_found || []).filter(n => n.status === "not found").forEach(n => get(n.outlet_id, n.outlet).skipped.push({ date: day.date, title: s.headline, route, first: s.first_report, n_cov: s.n_covered, checked: n.checked }));
    (s.covered || []).forEach(c => { if (c.outlet_id) get(c.outlet_id, c.outlet).covered++; });
  }));
  (S.cases || []).filter(c => c.score !== false).forEach(c => (c.timeline || []).filter(r => r.scope === "national" && r.outlet_id).forEach(r => {
    const o = get(r.outlet_id, r.outlet);
    if (r.first == null) o.skipped.push({ date: c.date, title: c.title, route: "case/" + c.id, case: true });
    else if ((r.days_after || 0) >= 1) o.late.push({ date: c.date, title: c.title, route: "case/" + c.id, days: r.days_after, url: r.url });
    else o.same.push({ date: c.date, title: c.title, route: "case/" + c.id, url: r.url });
  }));
  return Object.values(M).filter(o => o.skipped.length + o.late.length + o.same.length).sort((a, b) => (b.skipped.length + b.late.length) - (a.skipped.length + a.late.length) || (b.late.length - a.late.length) || a.name.localeCompare(b.name));
}
function askWhy(o) {
  const oc = S.outletById[o.id]; const bits = [];
  o.skipped.slice(0, 3).forEach(s => bits.push(`- "${s.title}" (${s.date}): we did not find coverage in the feeds we checked. ${permalink(s.route)}`));
  o.late.slice(0, 2).forEach(s => bits.push(`- "${s.title}": your first story we found ran ${s.days} day${s.days === 1 ? "" : "s"} after local reports. ${permalink(s.route)}`));
  return `Hello,\n\nI'm a reader. A public scorecard (${permalink("on-notice")}) lists these stories for ${o.name}:\n\n${bits.join("\n")}\n\nIt records what we could find, and we know feeds miss articles. Could you tell me whether these stories are on your radar, and whether you plan to cover them or already have? If we missed your coverage, please send me the link and I'll pass it on.\n\nThank you for your time,\n[Your name]`;
}
function scoreCard(o) {
  const oc = S.outletById[o.id] || { emails: [], phones: [], pages: [] }; const own = S.ownByOutlet?.[o.id]; const fn = own && ownerFaceName(own.owner_id);
  const em = oc.emails.find(e => e.role === "corrections") || oc.emails.find(e => e.role === "tips") || oc.emails.find(e => e.role === "feedback") || oc.emails.find(e => e.role === "letters") || oc.emails[0];
  const msg = askWhy(o); const cc = own && S.cc?.cards?.["co-" + own.owner_id];
  const row = (cls, tag, s, extra) => `<li class="${cls}"><span class="st">${tag}</span> <button class="linklike" data-open="${esc(s.route)}">${esc(s.title)}</button> <span class="meta">${esc(s.date)}${extra || ""}</span></li>`;
  const lateAvg = o.late.length ? Math.round(o.late.reduce((a, b) => a + b.days, 0) / o.late.length) : 0;
  return `<article class="card score" id="score-${esc(o.id)}"><div class="score-h">${fn ? face(fn, 52) : face(o.name, 52)}<div><h3>${esc(o.name)}</h3>
      ${own ? `<p class="meta">Owner: <button class="linklike" data-open="owner/${esc(own.owner_id)}">${esc(own.owner)}</button>${own.parent && own.parent !== own.owner ? ` · Parent: ${esc(own.parent)}` : ""}${fn ? ` · Controlling figure shown: ${esc(fn)}${photoOf(fn) ? "" : " (no verified photo)"}` : ""}</p>` : ""}</div></div>
    <div class="pills"><span class="pill p-skip"><b>${o.skipped.length}</b> Did not cover</span><span class="pill p-late"><b>${o.late.length}</b> Covered late${o.late.length ? ` (avg ${lateAvg} days)` : ""}</span><span class="pill p-same"><b>${o.same.length}</b> Covered same day</span>${o.covered ? `<span class="pill p-cov"><b>${o.covered}</b> Covered (timing not measured)</span>` : ""}</div>
    ${malfScore(o)}
    <details><summary>The record: ${o.skipped.length + o.late.length + o.same.length} stor${o.skipped.length + o.late.length + o.same.length === 1 ? "y" : "ies"} with dates and sources</summary><ul class="srec">
      ${o.skipped.map(s => row("sk", "Did not cover", s, s.case ? " · not found in the window we searched" : ` · ${s.n_cov} other outlets covered it · first report ${esc(fmtET(s.first))}`)).join("")}
      ${o.late.map(s => row("lt", `Covered ${s.days} day${s.days === 1 ? "" : "s"} later`, s, s.url ? ` · <a href="${esc(s.url)}" ${NEWTAB}>first story found</a>` : "")).join("")}
      ${o.same.map(s => row("sm", "Covered same day", s, s.url ? ` · <a href="${esc(s.url)}" ${NEWTAB}>story</a>` : "")).join("")}</ul>
      <p class="src">Method: a story counts as "did not cover" only when we could not find it in the outlet's RSS/top feeds or a targeted Google News site search for the window shown. Feeds miss articles, so this is a data point. It says nothing about why.</p></details>
    <div class="crow-wrap">${outletBox(oc, o.name)}${cc ? contactRow(cc, "Parent company headquarters") : ""}</div>
    <div class="ask"><b>Ask them why</b> <span class="src">A polite message you review and send yourself.</span>
      ${em ? `<a class="btn btn-red sm" href="${esc(mailto(em.value, "Question about coverage: " + o.skipped.concat(o.late)[0]?.title, msg))}" data-act="rebut" data-check="correction" data-toast="Opening your email app">✉ Email ${esc(em.role)} desk</a>` : (oc.pages[0] ? `<a class="btn btn-navy sm" href="${esc(oc.pages[0].url)}" ${NEWTAB}>Open contact page</a>` : "")}
      <button class="btn btn-ghost sm" type="button" data-copy="${esc(msg)}" data-toast="Message copied: paste it into their contact form" data-act="rebut">Copy message</button></div>
    ${truthSeal(o.skipped.length + o.late.length + o.same.length)}</article>`;
}
function scorecardSection() {
  const list = scoreData(); if (!list.length) return "";
  const shown = list.slice(0, 8), rest = list.slice(8);
  const tot = list.reduce((a, o) => ({ s: a.s + o.skipped.length, l: a.l + o.late.length }), { s: 0, l: 0 });
  return `<section class="sec on-notice" id="on-notice"><div class="kicker">Public record · updates with every check</div><h2 class="sec-h">ON NOTICE: Media Coverage Scorecard</h2>
    ${liveStrip("score")}
    ${["iryna-zarutska", "jacky-liang"].map(id => S.caseById[id]).filter(Boolean).map(c => `<div class="on-notice-mail"><b>${esc(c.title)}</b>${mediaBar({ kind: "case", title: c.title, route: "case/" + c.id, c })}</div>`).join("")}
    <p class="intro big">Facts only. For each outlet: stories we could not find ("Did not cover"), stories it ran after others ("Covered 17 days later"), and stories it ran the same day, each with a date and a source. Ranked by documented skipped and late stories: <b>${tot.s}</b> skipped and <b>${tot.l}</b> late across <b>${list.length}</b> outlets so far. This describes coverage. It never claims intent. Every outlet has an official way to answer, and every card has a polite "Ask them why" message.</p>
    <div class="score-grid">${shown.map(scoreCard).join("")}</div>
    ${rest.length ? `<details class="more-score"><summary>Show ${rest.length} more outlets</summary><div class="score-grid">${rest.map(scoreCard).join("")}</div></details>` : ""}
    <p class="src">Sources: the daily Blackout archive (data/blackout/*.json) and case studies (data/case_studies.json), re-read on every refresh. "Covered (timing not measured)" counts stories an outlet carried where the Blackout method does not record the publish time.</p></section>`;
}
const POP = {
  case(id) {
    const c = S.caseById[id]; if (!c) return { title: "Case study not found", html: "" };
    const it = { kind: "case", title: c.title, route: "case/" + id, c };
    const th = c.late_after || 14; const person = c.person || "Iryna Zarutska";
    const nat = c.timeline.filter(r => r.scope === "national");
    const late = nat.filter(r => r.first && (r.days_after || 0) >= th).length; const none = nat.filter(r => !r.first).length;
    const skip = ownersOf(c.timeline.filter(r => r.outlet_id && (r.days_after == null || r.days_after >= th)).map(r => r.outlet_id));
    const pair = casePhotoPair("case:" + id, person, id === "iryna-zarutska" ? "23" : "");
    return { title: c.title, html: `<p class="kicker">Flagship Blackout case study · ${esc(c.date)}</p>${pair || `<div class="memorial pop">${portrait(person, 150)}</div>`}<p class="big">${esc(c.summary)}</p>
      <div class="stats"><div class="stat"><b>${late}</b><span>of ${nat.length} national outlets first ran it ${th}+ days after the first report</span></div><div class="stat"><b>${none}</b><span>national outlets with no item found in the index</span></div></div>
      ${malfFor("case", c)}
      <h3>Reported facts (cited)</h3><ul>${c.facts.map(f => `<li>${f.label ? statusTag(f.label) + " " : ""}${esc(f.text)} ${f.url ? `<a href="${esc(f.url)}" ${NEWTAB}>[source]</a>` : ""}</li>`).join("")}</ul>
      ${xEmbed(c)}
      <h3>Coverage timeline: first story found per outlet${c.times ? " (date and time, ET)" : ""}</h3><div class="tblwrap"><table class="tbl"><tr><td><b>Outlet / owner</b></td><td><b>First found</b></td><td><b>Days after</b></td><td><b>Story</b></td></tr>${caseRows(c)}</table></div>
      <p class="src">${esc(c.method)}</p>
      ${skip.length ? `<h3>Who owns the outlets that waited ${th}+ days, or never appear</h3><ul class="mini">${skip.map(x => `<li><button class="linklike" data-open="owner/${esc(x.o.owner_id)}">${esc(S.own.owners[x.o.owner_id].name)}</button>${x.o.foreign ? ' <b class="red">⚑</b>' : ""}: ${x.outlets.map(esc).join(", ")}</li>`).join("")}</ul>` : ""}
      <h3>${c.times ? "Dated timeline" : "What happened next"}</h3><ul class="timeline">${c.developments.map(d => `<li><span class="yr">${esc(d.date)}</span>${esc(d.text)} <a href="${esc(d.url)}" ${NEWTAB}>[source]</a></li>`).join("")}</ul>
      ${c.contacts ? `<h3>Official contacts: email and phone</h3>${c.contacts.map(k => cbox({ title: k.org, emails: k.emails, phones: k.phones, formUrl: k.form_only ? k.web : null, links: !k.form_only && k.web ? [{ label: "official page", url: k.web }] : [] })).join("")}` : ""}
      ${c.action ? `<div class="act-box"><h4>Lawful civil action</h4><p>${esc(c.action.text)}</p><p>${c.action.links.map(l => `<a class="btn btn-navy" href="${esc(l.url)}" ${NEWTAB} data-act="reps">${esc(l.label)}</a>`).join(" ")}</p></div>` : ""}
      <h3>Media-coverage reporting and commentary</h3><ul>${c.commentary.map(x => `<li><a href="${esc(x.url)}" ${NEWTAB}>${esc(x.label)}</a>${x.note ? ` <span class="src">${esc(x.note)}</span>` : ""}</li>`).join("")}</ul>
      ${accusedPanel('case:' + c.id, true)}${clauseBlock(c.clauses)}${actBar(it, { clauses: c.clauses })}` };
  },

  owner(id) {
    const w = S.own?.owners[id]; if (!w) return { title: "Owner not found", html: "" };
    const it = { kind: "owner", title: "Who owns: " + w.name, route: "owner/" + id };
    const outs = w.outlets.map(o => S.ownByOutlet[o]?.outlet || o);
    return { title: w.name, html: `<p class="kicker">Who Owns the Media · ${esc(w.type)} · HQ ${esc(w.hq)}${w.ticker ? " · " + esc(w.ticker) : ""}</p>
      ${outs.length ? `<p><b>Tracked outlets it owns (${outs.length}):</b> ${outs.map(esc).join(", ")}</p>` : `<p><b>Platform or station group</b> (not a tracked outlet, but it carries news to millions of Americans).</p>`}
      <div class="cld"><h3>Who controls it</h3>${(() => { const x = ctlOf((w.outlets || [])[0]) || null; const c = S.ctl?.owners?.[id] || {}; const lab = c.label || ""; return `<p>${esc(c.controller || w.control)} ${lab ? statusTag(lab) : ""}</p>${c.basis ? `<p class="src">${esc(c.basis)}</p>` : `<p>${esc(w.control)}</p>`}${(c.holders || []).length ? `<h4>Largest holders (proxy)</h4><ul class="mini">${c.holders.map(h => `<li>${esc(h.name)}: <b>${esc(h.pct)}</b> <a href="${esc(h.src)}" ${NEWTAB}>[filing]</a></li>`).join("")}</ul>` : ""}${(c.extra || []).length ? `<p class="src">${c.extra.map(s => `<a href="${esc(s.url)}" ${NEWTAB}>${esc(s.title)}</a>`).join(" · ")}</p>` : ""}`; })()}</div>
      ${w.people.length ? `<h3>Controlling people</h3><ul class="plist">${w.people.map(p => `<li class="pl">${face(p.name, 48)}<div><b>${esc(p.name)}</b>: ${esc(p.note)}<br>${faceCredit(p.name)}</div></li>`).join("")}</ul><p class="src">Private individuals: no personal contact details are listed. Use the company channel below.</p>` : ""}
      ${(() => { const cc = S.cc?.cards?.["co-" + id]; return cc ? `<h3>Company contact (official filing)</h3>${contactRow(cc, w.name + ": corporate headquarters")}` : ""; })()}
      ${w.foreign.length ? `<div class="leads"><h3>⚑ Foreign ties (documented)</h3><ul>${w.foreign.map(f => `<li><b>${esc(f.flag)}:</b> ${esc(f.text)} <a href="${esc(f.url)}" ${NEWTAB}>[source]</a></li>`).join("")}</ul><p class="src">${esc(S.own.method.split(". ").slice(-1)[0])}</p></div>` : ""}
      ${familyBlock(w.family)}
      ${w.holders_note ? `<h3>Institutional holders</h3><p>${esc(w.holders_note)}${w.cik ? ` <a href="https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=${esc(w.cik)}&type=DEF+14A" ${NEWTAB}>EDGAR filings ↗</a>` : ""}</p>` : ""}
      ${w.fec_links.length ? `<h3>Political giving (look it up yourself)</h3><p>${w.fec_links.map(f => `<a class="sh" href="${esc(f.url)}" ${NEWTAB}>FEC: ${esc(f.name)}</a>`).join(" ")}</p><p class="src">These links search FEC public records. Check name matches yourself.</p>` : ""}
      <h3>Sources</h3><ul>${ownSrc(w.sources)}</ul>${actBar(it, { rebut: false })}` };
  },

  item(id) {
    const m = S.matches.find(x => x.id === id);
    if (!m) return { title: "Arena report not found", html: `<p class="notice">This arena report has rolled off the 14-day window, or the link is wrong.</p>` };
    const it = { ...m, kind: "match", route: "item/" + m.id };
    const g0 = m.goal_ids.map(goalMap)[0], a0 = m.area_ids.map(areaMap)[0];
    const themes = [...new Set(m.goal_ids.flatMap(id => goalMap(id).themes))];
    const hids = [...new Set([...m.goal_ids.flatMap(id => goalMap(id).history), ...m.area_ids.flatMap(id => areaMap(id).history)])].slice(0, 4);
    const o = S.outletById[m.outlet_id];
    return { title: m.title, html: `<p class="kicker">Arena Report · ${esc(m.outlet)} · ${esc(fmtET(m.time))}</p>
      <p><a class="btn btn-ghost" href="${esc(m.url)}" ${NEWTAB}>Read the article at ${esc(m.outlet)} ↗</a></p>
      <div>${goalChips(m)}</div><p class="terms">Matched terms: ${esc(m.terms.join(", "))} · <i>related coverage (keyword match), not an accusation</i></p>
      ${clauseBlock(itemClauses(m))}${whereLeads(themes, hids)}
      <h3>⚑ Answer ${esc(m.outlet)}</h3>${actBar(it, { rebutHTML: outletRebut(o, m), clauses: itemClauses(m) })}` };
  },
  goal(id) {
    const g = S.goalById[id]; if (!g) return { title: "Objective not found", html: "" };
    const gm = goalMap(id), list = S.matches.filter(m => m.goal_ids.includes(id));
    const it = { ...g, kind: "goal", route: "goal/" + g.id };
    return { title: g.title, html: `<p class="kicker">Stated Objective · <span class="tag party-${g.party}">${g.party}</span> <span class="tag">${esc(g.category)}</span></p>
      <p>${esc(g.description)}</p><blockquote class="quote">"${esc(g.quote)}"</blockquote>
      <p class="src">In their own words: <a href="${esc(g.citation.url)}" ${NEWTAB}>${esc(g.citation.title)}</a> (${esc(g.citation.publisher)})</p>
      ${clauseBlock(gm.clauses, 4)}${whereLeads(gm.themes, gm.history)}
      <h3>Bring It to Light: related coverage (${list.length})</h3><ul class="mini">${list.slice(0, 12).map(m => `<li><button class="linklike" data-open="item/${m.id}">${esc(m.title)}</button> <span class="meta">${esc(m.outlet)}, ${esc(fmtET(m.time))}</span></li>`).join("") || "<li>No matched headlines yet.</li>"}</ul>
      ${actBar(it, { clauses: gm.clauses })}` };
  },
  history(id) {
    const h = S.histById[id]; if (!h) return { title: "Example not found", html: "" };
    const it = { ...h, kind: "history", route: "history/" + h.id };
    const intel = h.track === "intel";
    return { title: h.title, html: `<p class="kicker">${intel ? "Intelligence &amp; the Press: The Record" : "History's Warning"} · ${esc(h.country)} · ${esc(h.years)}</p>
      ${h.status ? `<p>${statusTag(h.status)}${h.proven ? ` <span class="status s-proven">PROVEN: They Hid Information</span>` : ""}</p>` : ""}
      <p>${esc(h.summary)}</p>${h.research ? researchBlock(h) : `<p class="cost"><b>${intel ? "Why it matters" : "Outcome and human cost"}:</b> ${esc(h.cost)}</p>`}${h.note ? `<p class="notice">${esc(h.note)}</p>` : ""}
      <h3>Sources (open in a new tab)</h3><ul>${h.sources.map(s => `<li><a href="${esc(s.url)}" ${NEWTAB}>${esc(s.label)}</a></li>`).join("")}</ul>
      ${h.leads?.length ? `<h3>Leads on X (not proof)</h3><ul>${h.leads.map(s => `<li>[lead] <a href="${esc(s.url)}" ${NEWTAB}>${esc(s.label)}</a> <span class="meta">A post that points to the record. It is not evidence.</span></li>`).join("")}</ul>` : ""}
      ${h.counter?.length ? `<h3>The other side / dispute</h3><ul>${h.counter.map(s => `<li><a href="${esc(s.url)}" ${NEWTAB}>${esc(s.label)}</a></li>`).join("")}</ul>` : ""}
      ${intel ? peopleBlock(peopleIn(h.title + " " + h.summary), true) : ""}
      ${intel ? `<p class="src">${esc(S.intel.statement)} See also <a href="#ownership">Who Owns the Media</a>.</p>` : ""}
      ${clauseBlock(h.clauses, 3).replace("Constitutional Line of Defense", "The American parallel: the clause that stands in the way")}
      ${intel ? "" : `<h3>Related Stated Objectives</h3>`}<div>${h.goals.map(gid => S.goalById[gid]).filter(Boolean).map(g => `<button class="tag party-${g.party}" data-open="goal/${g.id}">${g.party}: ${esc(g.title)}</button>`).join("") || "<span class='meta'>None mapped.</span>"}</div>
      ${actBar(it, { clauses: h.clauses })}` };
  },
  clause(id) {
    const c = S.clauseById[id]; if (!c) return { title: "Clause not found", html: "" };
    const goals = Object.entries(S.con.goal_map).filter(([, v]) => v.clauses.includes(id)).map(([k]) => S.goalById[k]).filter(Boolean);
    const areas = Object.entries(S.con.area_map).filter(([, v]) => v.clauses.includes(id)).map(([k]) => S.areaById[k]).filter(Boolean);
    const gids = new Set(goals.map(g => g.id)), aids = new Set(areas.map(a => a.id));
    const stories = S.matches.filter(m => m.goal_ids.some(x => gids.has(x)) || m.area_ids.some(x => aids.has(x))).slice(0, 12);
    const hs = S.hist.events.filter(h => h.clauses.includes(id));
    const it = { ...c, kind: "clause", title: c.name, route: "clause/" + c.id };
    return { title: c.name, html: `<p class="kicker">Defend the Constitution</p><blockquote class="quote">"${esc(c.text)}"</blockquote>
      <p class="src">Text: <a href="${esc(c.source_url)}" ${NEWTAB}>National Archives transcription</a> · <a href="${esc(c.also)}" ${NEWTAB}>Constitution Annotated (Congress.gov)</a></p>
      <h3>Stated objectives that press on this clause (${goals.length})</h3><div>${goals.map(g => `<button class="tag party-${g.party}" data-open="goal/${g.id}">${g.party}: ${esc(g.title)}</button>`).join("")}${areas.map(a => `<a class="tag area" href="#dm-${a.id}">${esc(a.name)}</a>`).join("")}</div>
      <h3>History's Warning</h3><div class="hchips">${histChips(hs.map(h => h.id))}</div>
      <h3>Latest related arena reports</h3><ul class="mini">${stories.map(m => `<li><button class="linklike" data-open="item/${m.id}">${esc(m.title)}</button> <span class="meta">${esc(m.outlet)}</span></li>`).join("") || "<li>None yet.</li>"}</ul>
      <p class="src">The mapping of goals and stories to clauses is the site's analysis.</p>${actBar(it, { clauses: [id] })}` };
  },
  blackout(arg) {
    const [date, sid] = arg.split("/");
    const rep = S.bo && S.bo.date === date ? S.bo : (S.boCache || {})[date];
    if (!rep) { J0("blackout/" + date + ".json", null).then(r => { if (r) { (S.boCache ||= {})[date] = r; openPop("blackout/" + arg, false, true); } }); return { title: "Loading report…", html: "<p>Loading…</p>" }; }
    const s = rep.stories.find(x => x.id === sid) || rep.stories[0];
    if (!s) return { title: "No stories in this report", html: "" };
    const it = { ...s, kind: "blackout", title: s.headline, route: `blackout/${rep.date}/${s.id}` };
    const covered = s.covered.map(c => `<tr><td><b>${esc(c.outlet)}</b></td><td>${c.items.slice(0, 2).map(i => `<a href="${esc(i.url)}" ${NEWTAB}>${esc(i.title || "article")}</a> <span class="src">(${esc(i.via)})</span>`).join("<br>")}</td></tr>`).join("");
    const nf = s.not_found.map(n => { const o = S.outletById[n.outlet_id]; const tip = o && (o.emails.find(e => e.role === "tips") || o.emails.find(e => e.role === "feedback" || e.role === "general"));
      return `<tr><td><b>${esc(n.outlet)}</b></td><td>${n.status === "not found" ? `Not found in ${esc(n.outlet)}'s RSS/top feeds or Google News index (${esc(n.checked)})` : esc(n.status)}<br><span class="src">Coverage pattern (our data): ${esc(n.pattern)}</span></td>
      <td>${o && o.phones?.[0] ? `<a class="btn btn-ghost callb" href="${esc(telHref(o.phones[0].value))}">📞 ${esc(o.phones[0].value)}</a> ` : ""}${tip ? `<a class="btn btn-ghost" href="${esc(mailto(tip.value, "Story tip: " + s.headline, `Your newsroom may want to cover this story, which other outlets have reported:\n\n${s.headline}\n${s.covered.slice(0, 3).map(c => c.outlet + ": " + c.items[0].url).join("\n")}\n\nThank you.`))}" data-act="rebut" data-toast="Sent to your email app">Ask them to cover it</a>` : ""}</td></tr>`; }).join("");
    const det = (s.details || []).map(d => { const om = d.by_outlet.filter(b => b.status === "omitted");
      return `<li><b>${esc(d.label)}</b> <span class="src">[<a href="${esc(d.source_url)}" ${NEWTAB}>source</a>]</span>${om.length ? `<br>Detail omitted by: ${om.map(b => `<a href="${esc(b.url)}" ${NEWTAB}>${esc(b.outlet)}</a>`).join(", ")}` : "<br>Included by every covering article we could read."}</li>`; }).join("");
    return { title: s.headline, html: `${s.id.startsWith("liang") ? `<div class="memorial pop">${portrait("Jacky Jie Cai Liang", 110)}<p class="src">Victim named by the Brooklyn DA. We looked for a family-released photo and found no verified one, so initials are shown. No photos of the minors charged are used.</p></div>` : ""}<p class="kicker">What They Didn't Tell You · report of ${esc(rep.date)} · first report ${esc(fmtET(s.first_report))}</p>
      ${s.summary ? `<p>${esc(s.summary)}</p>` : ""}${s.facts?.length ? `<h3>Reported facts (cited)</h3><ul>${s.facts.map(f => `<li>${esc(f.text)}${f.url ? ` <a href="${esc(f.url)}" ${NEWTAB}>[source]</a>` : ""}</li>`).join("")}</ul>` : ""}
      <h3>Who covered it (${s.covered.length})</h3><table class="tbl">${covered}</table>
      <h3>Who we did not find it in (${s.n_not_found})</h3>${nf ? `<table class="tbl">${nf}</table>` : "<p>Every major outlet we check carried it.</p>"}
      ${det ? `<h3>Details check</h3><ul>${det}</ul>` : ""}${ownNote(s)}
      ${s.related.length ? `<h3>Related objectives and fronts</h3><div>${s.related.map(r => S.goalById[r] ? `<button class="tag party-${S.goalById[r].party}" data-open="goal/${r}">${esc(S.goalById[r].title)}</button>` : S.areaById[r] ? `<a class="tag area" href="#dm-${r}">${esc(S.areaById[r].name)}</a>` : "").join("")}</div>` : ""}
      ${accusedPanel("blackout:" + s.id, true)}${clauseBlock(s.clauses)}<p class="notice">${esc(rep.method)}</p>${actBar(it, { clauses: s.clauses })}` };
  },
  record(id) {
    const r = S.recById[id]; if (!r) return { title: "Case not found", html: "" };
    const it = { ...r, kind: "record", route: "record/" + r.id };
    const ag = r.agency_ids.map(a => S.agencies[a]).filter(Boolean);
    const main = ag[0]; const to = main && (main.emails.find(e => /media|pio|press|info|contact/i.test(e.value)) || main.emails[0]);
    const recTo = main && main.emails.find(e => /record|foia|pia/i.test(e.value));
    const recPage = main && (main.pages.find(p => p.role === "records") || main.pages[0]);
    const name = (r.agencies_named || []).join(", ") || main?.name || r.jurisdiction;
    const body = `To the ${name}:\n\nI am writing, respectfully, about documented inaccuracies in race/ethnicity fields in your records:\n\n${r.title}\nWhat the record said: ${r.record_said}\nWhat is documented: ${r.documented}\n\nSources:\n${r.sources.map(s => "- " + s.label + ": " + s.url).join("\n")}\n\nI ask that you (1) correct affected records where possible, (2) publish your current policy for recording race and ethnicity, and (3) tell the public what audit or training steps you have taken.\n\nThank you,\n[Your name]\n[City, State]`;
    const demand = `<p><a class="btn btn-red" href="${esc(mailto(to?.value, "Request for correction: " + r.title, body))}" data-act="correction" data-toast="Sent to your email app">✉ Demand a Correction${to ? " (" + esc(to.value) + ")" : ""}</a> <button class="btn btn-ghost" data-copy-text="${esc(body)}" data-act="correction">Copy letter</button></p>${ag.map(a => agencyBlock(a.id)).join("")}`;
    const vis = [...(r.images || []).map(imgFig), ...(r.previews || []).map(previewCard)].join("");
    return { title: r.title, html: `<p class="kicker">Records Integrity Watch · ${esc(r.jurisdiction)} · ${esc(r.date)}</p>
      ${vis ? `<div class="evidence">${vis}</div>` : ""}
      <div class="said"><div><span class="lbl">Record says</span>${esc(r.record_said)}</div><div><span class="lbl">Documented fact</span>${esc(r.documented)}</div></div>
      <p><b>Classification:</b> <span class="tag">${esc(r.classification)}</span> · <b>Record type:</b> ${esc(r.record_type)} · <b>Period:</b> ${esc(r.period || "")}</p>
      ${r.allegation ? `<p class="notice"><b>Allegation (attributed):</b> ${esc(r.allegation)}</p>` : ""}
      <h3>Sources (verified)</h3><ul>${r.sources.map(s => `<li><a href="${esc(s.url)}" ${NEWTAB}>${esc(s.label)}</a> <span class="src">${esc(s.verified)}</span></li>`).join("")}</ul>
      <p class="src">Agencies are named, never individual clerks or officers unless named in an official finding. Race is stated only as reported by the cited sources.</p>
      ${accusedPanel("record:" + r.id, true)}${actBar(it, { rebutHTML: demand, clauses: ["am14", "am5-due"], agencyName: name, recordsTo: recTo?.value, recordsPage: recPage?.url })}` };
  },
  data(arg) {
    const [aid, j] = [arg.replace(/-\d+$/, ""), +arg.split("-").pop()];
    const a = S.areaById[aid]; const p = a?.data[j]; if (!p) return { title: "Data point not found", html: "" };
    const it = { kind: "data", area: a.name, stat: p.stat, source: p.source, title: p.stat, route: "data/" + arg };
    return { title: a.name + ": the data", html: `<p class="kicker">Demoralization Campaign · ${esc(a.name)}</p><p class="big">${esc(p.stat)}</p><p class="src">Source: <a href="${esc(p.url)}" ${NEWTAB}>${esc(p.source)}</a></p>
      ${clauseBlock(areaMap(aid).clauses)}<h4>History's Warning</h4><div class="hchips">${histChips(areaMap(aid).history)}</div>${actBar(it, { clauses: areaMap(aid).clauses })}` };
  },
};

/* ---------- pop-out (modal) system: stack + Back, Esc/X/backdrop close, focus trap, aria-modal ---------- */
const stack = []; let lastFocus = null;
function openPop(route, push = true, replaceTop = false) {
  const [type, ...rest] = route.split("/"); const b = POP[type]; if (!b) return;
  const { title, html } = b(rest.join("/"));
  if (!stack.length) lastFocus = document.activeElement;
  if (replaceTop && stack.length) stack[stack.length - 1] = route; else if (push || !stack.length) stack.push(route); else stack[stack.length - 1] = route;
  $("#modal-title").textContent = title;
  $("#modal-body").innerHTML = html + (html.includes('class="malf') ? "" : malfForRoute(route)) + `<div class="seal-pop">${truthSeal(srcCount(html.replace(/href="https:\/\/[^"]*(intent|sharer|submit|sharing)[^"]*"/g, "")))}</div>`;
  $("#modal-back").hidden = stack.length < 2;
  const m = $("#modal"); m.hidden = false; document.body.classList.add("modal-open");
  $(".modal-card").scrollTop = 0;
  $("#modal-body").insertAdjacentHTML("beforeend", `<div class="modal-foot"><button type="button" class="btn btn-ghost" data-close>Close ✕</button></div>`);
  fixLinks($("#modal-body"));
  if (!history.state || !history.state.pop) history.pushState({ pop: 1 }, "", "#/" + route); else history.replaceState({ pop: 1 }, "", "#/" + route);
  setTimeout(() => { const f = $("#modal-focus-target") || $(".modal-close"); f.focus(); }, 0);
}
function hideUI() {
  stack.length = 0; const m = $("#modal"); if (m.hidden && !document.body.classList.contains("modal-open")) return;
  m.hidden = true; document.body.classList.remove("modal-open"); document.body.style.overflow = ""; const c = $(".modal-card"); if (c) { c.style.transform = ""; c.style.transition = ""; }
  if (lastFocus && document.contains(lastFocus)) { try { lastFocus.focus({ preventScroll: true }); } catch {} }
}
function closePop() {
  if (history.state && history.state.pop) { history.back(); setTimeout(hideUI, 250); } /* popstate closes it; fallback in case it does not */
  else { hideUI(); if (location.hash.startsWith("#/")) history.replaceState(null, "", location.pathname + location.search); }
}
window.addEventListener("popstate", () => { if (!(history.state && history.state.pop)) hideUI(); });
function fixLinks(root) { (root || document).querySelectorAll('a[href^="http"]').forEach(a => { try { if (new URL(a.href).origin !== location.origin) { a.target = "_blank"; a.rel = "noopener noreferrer"; } } catch {} }); }
/* swipe down on the mobile sheet to close */
(function () {
  let y0 = null, dy = 0; const card = () => $(".modal-card");
  document.addEventListener("touchstart", (e) => { const c = card(); if (!c || $("#modal").hidden || !c.contains(e.target) || c.scrollTop > 0 || e.touches.length !== 1) { y0 = null; return; } y0 = e.touches[0].clientY; dy = 0; }, { passive: true });
  document.addEventListener("touchmove", (e) => { if (y0 === null) return; dy = e.touches[0].clientY - y0; const c = card(); if (dy > 0) { c.style.transition = "none"; c.style.transform = `translateY(${dy}px)`; } else { c.style.transform = ""; } }, { passive: true });
  document.addEventListener("touchend", () => { if (y0 === null) return; const c = card(); c.style.transition = "transform .2s"; if (dy > 110) closePop(); else c.style.transform = ""; y0 = null; dy = 0; }, { passive: true });
})();
function backPop() { stack.pop(); const r = stack.pop(); if (r) openPop(r); else closePop(); }
document.addEventListener("keydown", (e) => {
  if ($("#modal").hidden) return;
  if (e.key === "Escape") { e.preventDefault(); closePop(); }
  if (e.key === "Tab") {
    const f = $$('a[href],button:not([disabled]),textarea,input,select,[tabindex]:not([tabindex="-1"])', $(".modal-card")).filter(x => x.offsetParent !== null);
    if (!f.length) return; const first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }
});

/* ---------- cards ---------- */
function card(m) {
  const it = { ...m, kind: "match", route: "item/" + m.id };
  const ccp = m.goal_ids.some(id => S.goalById[id]?.party === "CCP");
  const cl = [...new Set(itemClauses(m))].map(id => S.clauseById[id]).filter(Boolean)[0];
  return `<article class="card ${ccp ? "has-CCP" : ""} ${S.newIds.has(m.id) ? "is-new" : ""}" id="item-${esc(m.id)}">
    <div class="meta">${S.newIds.has(m.id) ? '<span class="new-tag">NEW</span> ' : ""}<b>${esc(m.outlet)}</b> · ${esc(fmtET(m.time))}</div>${ownerBadge(m.outlet_id)}
    <h3><button class="linklike h" data-open="item/${esc(m.id)}">${esc(m.title)}</button></h3>
    <div>${goalChips(m)}</div>
    ${cl ? `<p class="cl-mini">★ Line of Defense: <button class="linklike" data-open="clause/${cl.id}">${esc(cl.name)}</button></p>` : ""}
    <div class="terms">Matched: ${esc(m.terms.slice(0, 6).join(", "))} · <i>keyword-based related coverage</i> · <a href="${esc(m.url)}" ${NEWTAB}>Source ↗</a></div>
    ${malfFor("match", m)}${actBar(it, { compact: true })}</article>`;
}
function recordCard(r) {
  const it = { ...r, kind: "record", route: "record/" + r.id };
  const thumb = r.images?.length ? `<img class="thumb" src="${esc(S.imgs[r.images[0]]?.file)}" alt="Record excerpt: ${esc(r.title)}">` : r.previews?.length ? `<a class="thumb pv" href="${esc(r.previews[0].url)}" ${NEWTAB}>${esc(r.previews[0].outlet)}<br><small>View at outlet ↗</small></a>` : "";
  return `<article class="card rec">${thumb}<div><div class="meta"><b>${esc(r.jurisdiction)}</b> · ${esc(r.date)} · <span class="tag">${esc(r.classification.split("(")[0])}</span></div>
    <h3><button class="linklike h" data-open="record/${r.id}">${esc(r.title)}</button></h3><p class="said-mini"><b>Record says:</b> ${esc(r.record_said)}</p>${malfFor("record", r)}${actBar(it, { compact: true })}</div></article>`;
}
function boCard(rep, s) {
  const it = { ...s, kind: "blackout", title: s.headline, route: `blackout/${rep.date}/${s.id}` };
  return `<article class="card bo ${S.newBo.has(s.id) ? "is-new" : ""}"><div class="meta">${S.newBo.has(s.id) ? '<span class="new-tag">NEW</span> ' : ""}<b>${s.n_covered} outlets covered it</b> · <b class="red">not found in ${s.n_not_found} major feeds</b> · first report ${esc(fmtET(s.first_report))}</div>
    <h3><button class="linklike h" data-open="blackout/${rep.date}/${s.id}">${esc(s.headline)}</button></h3>
    <p class="meta">Not found in: ${s.not_found.filter(n => n.status === "not found").slice(0, 8).map(n => esc(n.outlet)).join(", ")}${s.n_not_found > 8 ? "…" : ""}</p>${(() => { const g = ownersOf(s.not_found.filter(n => n.status === "not found").map(n => n.outlet_id)); return g.length ? `<p class="meta">Owners of the outlets that skipped it: ${g.slice(0, 6).map(x => `<button class="owner-badge ${x.o.foreign ? "foreign" : ""}" data-open="owner/${esc(x.o.owner_id)}">${esc(S.own.owners[x.o.owner_id].name.split(" (")[0])} (${x.outlets.length})</button>`).join(" ")}</p>` : ""; })()}${malfFor("blackout", s)}${actBar(it, { compact: true, rebut: false })}</article>`;
}

/* ---------- sections (one scrolling page) ---------- */
const F = { party: "", cat: "", outlet: "", days: 7, q: "", limit: 30, area: "" };
function filtered(f) {
  const since = f.days ? Date.now() - f.days * DAY : 0;
  return S.matches.filter(m => {
    if (since && new Date(m.time).getTime() < since) return false;
    if (f.outlet && m.outlet_id !== f.outlet) return false;
    if (f.area && !m.area_ids.includes(f.area)) return false;
    const gs = m.goal_ids.map(id => S.goalById[id]).filter(Boolean);
    if (f.party === "DEMO") { if (!m.area_ids.length) return false; } else if (f.party && !gs.some(g => g.party === f.party)) return false;
    if (f.cat && !gs.some(g => g.category === f.cat)) return false;
    if (f.q && !(m.title + " " + m.outlet).toLowerCase().includes(f.q.toLowerCase())) return false;
    return true;
  });
}
function filterBar() {
  const cats = [...new Set(S.goals.map(g => g.category))].sort();
  const outs = [...new Set(S.matches.map(m => m.outlet_id))].map(id => S.outletById[id]).filter(Boolean).sort((a, b) => a.name.localeCompare(b.name));
  const opt = (v, l, cur) => `<option value="${esc(v)}" ${v == cur ? "selected" : ""}>${esc(l)}</option>`;
  return `<div class="filters"><label>Party <select data-f="party">${opt("", "All", F.party)}${opt("CCP", "CCP", F.party)}${opt("CPUSA", "CPUSA", F.party)}${opt("DEMO", "Demoralization fronts", F.party)}</select></label>
    <label>Category <select data-f="cat">${opt("", "All", F.cat)}${cats.map(c => opt(c, c, F.cat)).join("")}</select></label>
    <label>Outlet <select data-f="outlet">${opt("", "All outlets", F.outlet)}${outs.map(o => opt(o.id, o.name, F.outlet)).join("")}</select></label>
    <label>Date <select data-f="days">${opt(1, "Last 24 hours", F.days)}${opt(3, "Last 3 days", F.days)}${opt(7, "Last 7 days", F.days)}${opt(14, "Last 14 days", F.days)}${opt(0, "All", F.days)}</select></label>
    <label>Search <input type="search" data-f="q" value="${esc(F.q)}" placeholder="headline or outlet"></label></div>`;
}
function feedHTML() { const list = filtered(F); return (list.slice(0, F.limit).map(card).join("") || `<p class="empty">The arena is quiet for these filters. No matched headlines yet.</p>`) + (list.length > F.limit ? `<button class="btn btn-ghost more" data-more>Load more (${list.length - F.limit} more)</button>` : ""); }
const goalCount = (id, days = 7) => { const since = Date.now() - days * DAY; return S.matches.filter(m => m.goal_ids.includes(id) && new Date(m.time) >= since).length; };

function missionPick() {
  const lj = S.intel && S.histById[S.intel.latest]; if (lj) return { kind: "history", title: lj.title, route: "history/" + lj.id, h: lj };
  const fc = S.cases?.[0]; if (fc) return { kind: "case", title: fc.title, route: "case/" + fc.id, c: fc };
  const st = (S.bo?.stories || []).filter(s => s.n_not_found > 0).sort((a, b) => (b.id.startsWith("liang") - a.id.startsWith("liang")) || (b.n_not_found - a.n_not_found))[0];
  if (st) return { kind: "blackout", title: st.headline, route: `blackout/${S.bo.date}/${st.id}`, s: st };
  const r = S.rec.cases[0]; return r ? { kind: "record", title: r.title, route: "record/" + r.id, r } : null;
}
function renderMission() {
  const p = missionPick(); const el = $("#mission"); if (!p) { el.hidden = true; return; }
  const it = p.h ? { ...p.h, kind: "history", route: p.route } : p.c ? { kind: "case", title: p.title, route: p.route } : p.s ? { ...p.s, kind: "blackout", title: p.s.headline, route: p.route } : { ...p.r, kind: "record", route: p.route };
  const nf = p.s ? p.s.not_found.find(n => n.status === "not found" && S.outletById[n.outlet_id]?.emails.length) : null;
  const tipO = nf && S.outletById[nf.outlet_id]; const tip = tipO && (tipO.emails.find(e => e.role === "tips") || tipO.emails[0]);
  el.innerHTML = `<div class="wrap mission-inner"><span class="m-lbl">★ TODAY'S MISSION</span><button class="linklike m-title" data-open="${esc(p.route)}">${esc(p.title)}</button>
    <span class="m-acts"><a class="btn btn-red sm" href="https://x.com/intent/post?text=${enc(shareText(it))}&url=${enc(permalink(p.route))}" data-act="share" data-check="share" data-toast="Opening X…">1 · Share the Truth</a>
    ${tip ? `<a class="btn btn-navy sm" href="${esc(mailto(tip.value, "Story tip: " + p.title, `Other outlets have reported this story. Will you cover it?\n\n${p.title}\n${permalink(p.route)}\n\nThank you.`))}" data-act="rebut" data-check="correction" data-toast="Sent to your email app">2 · Ask ${esc(tipO.name)} to cover it</a>`
          : `<button class="btn btn-navy sm" data-open="${esc(p.route)}">2 · ${p.h ? "Read the findings" : p.c ? "See who stayed silent" : "Demand a Correction"}</button>`}
    <a class="btn btn-ghost sm" href="${HOUSE}" ${NEWTAB} data-act="reps" data-check="reps">3 · Contact your Rep</a></span></div>`;
}
const JFK_PDF = "https://oversight.house.gov/wp-content/uploads/2026/11/Task-Force-JFK-Report.pdf";
function jfkMission() {
  const letter = `Dear Representative / Senator,\n\nI am a constituent. On Nov. 30, 2026 the House Oversight Task Force on the Declassification of Federal Secrets published "What We Know Now: The Status of JFK Assassination Files Since Executive Order 14176." Its Chapter 7 makes seven recommendations. I ask you to act on these four:\n\n1) Rebuke the CIA for the conduct of its personnel related to President Kennedy's assassination, including false statements about Oswald to the Warren Commission, the HSCA and the ARRB, and the destruction of assassination-related records.\n\n3) Demand the immediate and complete declassification of the twelve-volume Cram study of James Angleton's tenure as Counterintelligence Chief.\n\n5) Mandate a GAO audit of the National Archives' Custodial Tracking System for JFK records, to verify which records the ARRB ordered released remain withheld.\n\n7) Make clear that the Archivist cannot declare the JFK Records Collection complete until the deficiencies the report identifies are fixed.\n\nThe report says the evidence "does not establish that Joannides or the CIA knew in advance of a plot." I am asking for records and accountability, nothing more.\n\nReport: ${JFK_PDF}\nSummary page: ${permalink("history/jfk-latest-house-2026")}\n\nPlease tell me where you stand.\n\nRespectfully,\n[Your name]\n[Street address, City, State ZIP: congressional offices use this to confirm you are a constituent]`;
  return `<div class="act-box jfk-mission"><div class="kicker">Today's Mission · Honor the Record</div><div class="pfaces">${["Anna Paulina Luna", "James Comer", "John Ratcliffe", "Tulsi Gabbard"].map(n => `<figure class="pf">${face(n, 52)}<figcaption><b>${esc(n)}</b>${faceCredit(n)}</figcaption></figure>`).join("")}</div><h3>Ask your representatives to act on the House JFK report: recommendations 1, 3, 5 and 7</h3>
    <p>Use only your representatives' official contact pages. Congressional offices take messages through their official web forms, so copy the letter and paste it there.</p>
    <p><a class="btn btn-red" href="${HOUSE}" ${NEWTAB} data-act="reps" data-check="reps">1 · Find your House member</a> <a class="btn btn-navy" href="${SENATE}" ${NEWTAB} data-act="reps" data-check="reps">2 · Contact your Senators</a> <a class="btn btn-ghost" href="https://oversight.house.gov/contact/" ${NEWTAB} data-act="reps">House Oversight Committee (official)</a> <a class="btn btn-ghost" href="${JFK_PDF}" ${NEWTAB}>Read Chapter 7 (PDF) ↗</a></p>
    ${["rep-luna", "rep-comer", "house-oversight", "congress-find"].map(k => contactRow(S.cc?.cards?.[k])).join("")}${congressBox()}
    <textarea class="tmpl" aria-label="Letter to your representatives about the House JFK report">${esc(letter)}</textarea><button class="btn btn-ghost" data-copy-prev data-act="reps">3 · Copy the letter</button>${truthSeal(2)}</div>`;
}
const CHECK = [["share", "Share 1 buried story"], ["correction", "Send 1 correction or tip"], ["reps", "Contact your representatives"], ["donate", "Donate"], ["signup", "Sign up for updates"]];
function renderChecklist() {
  const el = $("#checklist"); if (!el) return; let c = {}; try { c = JSON.parse(localStorage.getItem("dtr_check_" + today()) || "{}"); } catch {}
  el.innerHTML = CHECK.map(([k, l]) => `<label class="chk ${c[k] ? "done" : ""}"><input type="checkbox" data-chk="${k}" ${c[k] ? "checked" : ""}> ${esc(l)}</label>`).join("");
}
function renderTally() { const el = $("#tally"); if (!el) return; const t = tally.get();
  el.innerHTML = `<b>${t.total || 0}</b> actions taken on this device · shares ${t.share || 0} · corrections/rebuttals ${(t.rebut || 0) + (t.correction || 0)} · rep contacts ${t.reps || 0} · records requests ${t.foia || 0} · donations ${t.donate || 0}<br><span class="src">Counted on this device only (localStorage). This site has no server and stores nothing about you.</span>`; }

function sec(id, kicker, h, intro, body) { return `<section class="sec" id="${id}"><div class="kicker">${kicker}</div><h2 class="sec-h">${h}</h2>${intro ? `<p class="intro">${intro}</p>` : ""}${body}</section>`; }
function researchBlock(h) {
  const row = (lbl, t, cls) => t ? `<div class="rb ${cls || ""}"><b>${lbl}</b><p>${esc(t)}</p></div>` : "";
  return `${h.opinion ? `<div class="rb opinion"><b>OPINION, NOT A FINDING</b><p>${esc(h.opinion)}</p></div>` : ""}${h.caveat ? `<div class="rb caveat"><b>CAVEAT</b><p>${esc(h.caveat)}</p></div>` : ""}
    <div class="rb-grid">${row("What the official account said (Warren-era)", h.official, "then")}${row("What the record shows now", h.record, "now")}</div>
    ${row("What's new", h.new)}${row("Counterpoint", h.counter_text, "counter")}
    <p><a class="btn btn-navy sm" href="${esc(h.primary)}" ${NEWTAB}>Primary document ↗</a></p>`;
}
function statusTag(st) { return `<span class="status s-${esc(st.toLowerCase())}">${esc(st)}</span>`; }
function intelSection() {
  const I = S.intel; if (!I) return "";
  const li = (e) => `<li><span class="yr">${esc(e.years)}</span>${statusTag(e.status)}${e.opinion ? ' <span class="status s-opinion">OPINION</span>' : ""} <button class="linklike" data-open="history/${esc(e.id)}"><b>${esc(e.title)}</b></button>${malfFor("history", e)}${truthSeal(e.sources.length + (e.counter || []).length)}</li>`;
  const press = I.events.filter(e => e.block === "press").sort((a, b) => a.year - b.year);
  const L = I.events.find(e => e.id === I.latest);
  const jfk = I.events.filter(e => e.block === "jfk" && !e.proven && e.status !== "UNPROVEN").sort((a, b) => a.year - b.year);
  const proven = I.events.filter(e => e.proven && e.id !== I.latest);
  const unp = I.events.filter(e => e.status === "UNPROVEN" && e.block === "jfk");
  return sec("intel-press", "Intelligence & the Press", "Know the record: intelligence agencies and the American press",
    `${esc(I.statement)} Every entry is labeled: ${Object.entries(I.legend).map(([k, v]) => `${statusTag(k)} ${esc(v)}`).join(" · ")}. Defended by the <button class="linklike" data-open="clause/am1-speech">First Amendment (freedom of the press)</button>. See also <a href="#ownership">Who Owns the Media</a>.`,
    `<h3>The record, 1950 to 1996</h3><ol class="timeline">${press.map(li).join("")}</ol>
     ${L ? `<div class="latest"><span class="latest-tag">LATEST · ${esc(L.years)}</span> ${statusTag(L.status)}<h3><button class="linklike" data-open="history/${esc(L.id)}">${esc(L.title.replace("LATEST: ", ""))}</button></h3><p>${esc(L.summary)}</p><p><button class="btn btn-red" data-open="history/${esc(L.id)}">ACT NOW: Back the report and full release →</button> <a class="btn btn-navy" href="${HOUSE}" ${NEWTAB} data-act="reps" data-check="reps">Contact your Rep</a> <a class="btn btn-navy" href="${SENATE}" ${NEWTAB} data-act="reps" data-check="reps">Contact your Senators</a></p>${truthSeal(L.sources.length)}</div>` : ""}
     <h3>The Kennedy assassination: what the investigations found</h3><ol class="timeline">${jfk.map(li).join("")}</ol>
     <div class="proven"><h3>★ ${esc(I.proven_heading)} ${statusTag("DOCUMENTED")}</h3><p class="big">${esc(I.proven_line)}</p><ol class="timeline">${proven.map(li).join("")}</ol></div>
     ${S.jfkR.length ? `<div class="jfk-new"><h3>★ New since 2023: what the records show now <span class="src">(${S.jfkR.length} items from deep research; each labeled, each sourced)</span></h3><p class="src">${esc(S.jfkMeta.note)}</p>${S.jfkMeta.groups.map((g, n) => { const l = S.jfkR.filter(e => e.group === n); return l.length ? `<h4 class="jfk-group">${esc(g)}</h4><ol class="timeline">${l.map(li).join("")}</ol>` : ""; }).join("")}</div>` : ""}
     <h3>Not proven</h3><ol class="timeline">${unp.map(li).join("")}</ol>
     ${actBar({ kind: "history", title: I.title, country: "United States", years: "1950–2025", cost: I.proven_line, route: "" }, { compact: true, rebut: false })}`);
}
function caseStrip(c) {
  const g = {}; (c.timeline || []).filter(r => r.first).forEach(r => { const k = r.days_after || 0; (g[k] ||= { loc: [], nat: [] })[r.scope === "local" ? "loc" : "nat"].push(rowName(r).replace(/ \(.*\)$/, "")); });
  return Object.keys(g).map(Number).sort((a, b) => a - b).map(d => { const x = g[d]; const label = d === 0 ? "Same night" : `Day ${d}`; const who = [...(d === 0 ? x.loc.slice(0, 3) : []), ...x.nat].slice(0, 5).join(", "); return who ? `<li><b>${label}:</b> ${esc(who)}</li>` : ""; }).filter(Boolean).slice(0, 9).join("");
}
function caseHero() {
  const c = S.cases?.find(x => x.id === "iryna-zarutska") || S.cases?.[0]; if (!c) return "";
  const nat = c.timeline.filter(r => r.scope === "national" && r.days_after != null); const late = nat.filter(r => r.days_after >= 14).length;
  const it = { kind: "case", title: c.title, route: "case/" + c.id, c };
  return `<section class="sec case-hero flag-top" id="flagship"><div class="kicker">Flagship case · What They Didn't Tell You</div>
    ${casePhotoPair("case:" + c.id, "Iryna Zarutska", "23")}
    <h2 class="sec-h">Iryna Zarutska, 23</h2>
    <p class="big">A Ukrainian refugee who fled war, killed on Charlotte's light rail on Aug. 22, 2025. Local outlets reported it the same night. ${late} of ${nat.length} national outlets we checked first ran it 14 or more days later.</p>
    <ol class="strip">${caseStrip(c)}</ol>
    <p class="src">First-found dates from Google News site searches; every date is in the full case file. Nothing graphic is shown.</p>
    <p><button class="btn btn-red btn-big" data-open="case/${esc(c.id)}">Enter the Record →</button> ${donateBtn()}</p><div class="actbar">${shareLinks(it, true)}</div>${accusedPanel("case:" + c.id, false)}${truthSeal((c.facts || []).length)}</section>`;
}
function caseCard2() {
  const c = S.cases?.find(x => x.id === "jacky-liang"); if (!c) return "";
  const nat = c.timeline.filter(r => r.scope === "national"); const th = c.late_after || 3; const late = nat.filter(r => r.first && r.days_after >= th).length; const none = nat.filter(r => !r.first).length;
  const it = { kind: "case", title: c.title, route: "case/" + c.id, c };
  return `<section class="sec case-hero flag-2" id="flagship-2"><div class="kicker">Second flagship case · What They Didn't Tell You</div><div class="memorial">${portrait(c.person, 150)}<div><h2 class="sec-h">Jacky Jie Cai Liang, 42</h2>
    <p class="big">${esc(c.hero)} Of ${nat.length} national outlets we checked, ${late} first ran it ${th}+ days after the first report and ${none} had no item found.</p>
    <ol class="strip">${caseStrip(c)}</ol>
    <p class="src">Photo: family-provided, as published by ABC News (credit linked under the portrait). No hospital or attack images are used. The suspects are minors and are not named or pictured. Suspects' race: not reported by police, the DA or the outlets checked.</p>
    <p><button class="btn btn-red btn-big" data-open="case/${esc(c.id)}">Enter the Record →</button> ${donateBtn()}</p><div class="actbar">${shareLinks(it, true)}</div></div></div>${accusedPanel("case:" + c.id, false)}${truthSeal((c.facts || []).length)}</section>`;
}

function caseMore() {
  const cs = (S.cases || []).filter(c => !["iryna-zarutska", "jacky-liang"].includes(c.id)); if (!cs.length) return "";
  return `<section class="sec" id="case-files"><div class="kicker">More case files · Local outlets reported it. Did the national press?</div>${cs.map(c => {
    const nat = c.timeline.filter(r => r.scope === "national"); const th = c.late_after || 3; const late = nat.filter(r => r.first && r.days_after >= th).length; const none = nat.filter(r => !r.first).length;
    const it = { kind: "case", title: c.title, route: "case/" + c.id, c };
    return `<div class="memorial">${portrait(c.person, 110)}<div><h3>${esc(c.title)}</h3><p>${esc(c.hero)} Of ${nat.length} national outlets we checked, ${late} first ran it ${th}+ days after the first report and ${none} had no item found.</p>
      <p><button class="btn btn-red" data-open="case/${esc(c.id)}">Enter the Record →</button></p><div class="actbar">${shareLinks(it, true)}</div></div></div>${truthSeal((c.facts || []).length)}`; }).join("")}</section>`;
}

/* ---------- Who Owns the Media: controller layer (data/ownership_controllers.json over ownership.json) ---------- */
function ctlOf(outletId) {
  const row = S.ownByOutlet?.[outletId]; if (!row) return null; const O = S.own.owners[row.owner_id] || {}; const C = S.ctl || { owners: {}, outlets: {} };
  const c = C.outlets[outletId] || C.owners[row.owner_id] || {};
  const controller = c.controller || row.controller || ""; const label = c.label || (controller ? "REPORTED" : "UNPROVEN");
  const src = []; const add = (s) => { if (s?.url && !src.some(x => x.url === s.url)) src.push(s); };
  (c.sources || []).forEach(add); (c.extra || []).forEach(add); (O.sources || []).forEach(add);
  const names = (c.people && c.people.length) ? c.people : (O.people || []).map(p => p.name);
  const short = !controller ? "not published" : /^Widely held/.test(controller) ? "widely held" : /^No (single )?owner/.test(controller) ? "nonprofit, no owner" : controller.split(/ \(| through|, through|; | took | after /)[0];
  return { id: outletId, outlet: row.outlet, parent: row.parent, owner_id: row.owner_id, owner: O.name || row.owner, controller, short, label, basis: c.basis || O.control || "", holders: c.holders || [], people: names.slice(0, 3), people_note: c.people_note || "", src };
}
function ownLine(it) {
  if (!S.own) return ""; let cov = [], ign = [];
  if (it.kind === "blackout") { cov = (it.covered || []).map(c => c.outlet_id); ign = (it.not_found || []).filter(n => n.status === "not found").map(n => n.outlet_id); }
  else if (it.kind === "case") { const c = it.c || S.caseById[(it.route || "").split("/")[1]]; (c?.timeline || []).forEach(r => { if (!r.outlet_id) return; (r.days_after != null && r.days_after < 14 ? cov : ign).push(r.outlet_id); }); }
  else return "";
  const fmt = (ids) => { const u = [...new Set(ids)].map(ctlOf).filter(Boolean); if (!u.length) return "none found"; const shown = u.slice(0, 4).map(x => `<button class="linklike" data-open="owner/${esc(x.owner_id)}">${esc(x.outlet)}</button> <span class="ol-o">(owned by ${esc(x.owner.replace(/ \(.*$/, ""))}, controlled by ${esc(x.short)})</span>`).join("; "); return shown + (u.length > 4 ? ` <a href="#ownership">+${u.length - 4} more</a>` : ""); };
  if (!cov.length && !ign.length) return "";
  return `<p class="own-line"><b>Outlets covering this:</b> ${fmt(cov)}. <b>${it.kind === "case" ? "Waited 14+ days or not found" : "Not found in"}:</b> ${fmt(ign)}. <a href="#ownership">Who owns the media</a></p>`;
}
const OWN_FRONT = ["abc", "cbs", "nbc", "fox", "cnn", "msnow", "cnbc", "pbs", "npr", "nyt", "wapo", "wsj", "ap", "reuters", "usatoday", "latimes", "politico"];
function ownCard(id) {
  const x = ctlOf(id); if (!x) return "";
  const pf = x.people.find(n => photoOf(n)) || x.people[0] || ""; const srcs = x.src.slice(0, 3);
  return `<article class="oc"><div class="oc-h">${pf ? face(pf, 44) : ""}<div><b>${esc(x.outlet)}</b><div class="oc-p">Parent: ${esc(x.parent)}${x.owner && x.owner.replace(/ \(.*$/, "") !== x.parent ? " → " + esc(x.owner.replace(/ \(.*$/, "")) : ""}</div></div></div>
    <p class="oc-c"><b>Controlled by:</b> ${esc(x.controller || "Not published")} ${statusTag(x.label)}</p>
    ${x.holders.length ? `<p class="oc-k"><b>Largest holders:</b> ${x.holders.slice(0, 3).map(h => `${esc(h.name)} ${esc(h.pct)}`).join(", ")}</p>` : ""}
    ${x.people.length ? `<p class="oc-k"><b>Key people:</b> ${x.people.map(esc).join(", ")}${x.people_note ? ` <span class="src">(${esc(x.people_note)})</span>` : ""}</p>` : ""}
    <p class="oc-s">${srcs.map((s, i) => `<a href="${esc(s.url)}" ${NEWTAB} title="${esc(s.title)}">[${i + 1}] ${esc(trimTo(s.title, 44))}</a>`).join(" ")} <button class="linklike" data-open="owner/${esc(x.owner_id)}">Details</button></p></article>`;
}
function ownFront() {
  if (!S.own) return ""; const n = S.own.outlets.length;
  return `<section class="sec own-front" id="own-front"><div class="kicker">Follow the ownership</div><h2 class="sec-h">Who Owns the Media</h2>
    <p class="intro">The parent company, controlling family or person, and key people behind the major outlets. Each line carries a label and a source: ${statusTag("DOCUMENTED")} primary filing or company page, ${statusTag("REPORTED")} credible press only, ${statusTag("UNPROVEN")} not published, so we do not guess. This describes ownership, never intent.</p>
    <div class="oc-grid">${OWN_FRONT.map(ownCard).join("")}</div>
    <p><a class="btn btn-red btn-big" href="#ownership">See all ${n} outlets →</a></p></section>`;
}
function ownHero() {
  const O = S.own; if (!O) return ""; const st = O.stats;
  const big = st.controllers.slice(0, 3);
  return `<section class="sec own-hero" id="own-hero"><div class="kicker">Who Owns the Media</div><h2 class="sec-h">Follow the money behind the headlines</h2>
    <div class="stats">
      <div class="stat"><b>${st.tv_news_networks.parents.length}</b><span>companies own all ${st.tv_news_networks.networks.length} national TV news networks we track</span></div>
      <div class="stat"><b>${st.top8_share}</b><span>of ${st.tracked_outlets} tracked outlets belong to just 8 owners</span></div>
      <div class="stat"><b>${st.outlets_with_foreign_stake.length}</b><span>tracked outlets with a documented foreign equity stake</span></div>
      <div class="stat"><b>38.5%</b><span>of CBS + CNN's parent held by Saudi, Abu Dhabi and Qatar state funds (non-voting) <a href="${esc(O.owners.skydance.foreign[0].url)}" ${NEWTAB}>[source]</a></span></div>
      <div class="stat"><b>${st.hedge_fund_owned.length}</b><span>tracked papers owned by hedge funds</span></div>
      <div class="stat"><b>${st.dual_class_controlled.length}</b><span>media/platform parents where insiders control the vote through super-voting shares</span></div></div>
    <p>${big.map(c => `<b>${esc(c.controller)}</b> → ${c.outlets.map(o => esc(S.ownByOutlet[o].outlet)).join(", ")}`).join(" · ")}</p>
    <p><a class="btn btn-red" href="#ownership">See the full ownership map →</a> <button class="btn btn-navy" data-open="owner/skydance">CBS + CNN: who owns them</button> <button class="btn btn-ghost" data-open="owner/bytedance-jv">TikTok: who owns it</button></p></section>`;
}
function ownSection() {
  const O = S.own; if (!O) return "";
  const rows = O.outlets.map(o => ({ ...o, _c: ctlOf(o.outlet_id) })).sort((a, b) => (a._c.short || a.owner).localeCompare(b._c.short || b.owner)).map(o => `<tr data-own="${esc((o.outlet + " " + o.parent + " " + o.owner + " " + (o._c.controller || "")).toLowerCase())}"><td><b>${esc(o.outlet)}</b></td><td>${esc(o.parent)}</td><td><button class="linklike" data-open="owner/${esc(o.owner_id)}">${esc(o.owner)}</button><br><span class="src">Controlled by: ${esc(o._c.controller || "Not published")}</span> ${statusTag(o._c.label)}${o._c.src[0] ? ` <a href="${esc(o._c.src[0].url)}" ${NEWTAB}>[source]</a>` : ""}</td><td>${o.foreign ? '<b class="red">⚑ documented</b>' : "—"}</td></tr>`).join("");
  const plats = Object.values(O.owners).filter(w => w.platform);
  return sec("ownership", "Who Owns the Media", "Know who owns the outlet before you trust the outlet",
    `Every outlet we track, traced to its parent company and the people or funds that control it. Each claim links its source (SEC filings, FCC rulings, company releases, major-outlet reporting). ${esc(O.method)} Last rebuilt ${esc(fmtET(O.last_updated))}.`,
    `<h3>The roll-up: who really controls several outlets at once</h3><ul class="mini">${O.stats.controllers.filter(c => c.outlets.length > 1).map(c => `<li><b>${esc(c.controller)}</b>: ${c.outlets.map(o => esc(S.ownByOutlet[o].outlet)).join(", ")}</li>`).join("")}</ul>
     <h3>Platforms and station groups that carry the news</h3><div class="hchips">${plats.map(w => `<button class="hchip" data-open="owner/${esc(w.id)}"><b>${esc(w.name)}</b><span>${w.foreign.length ? "⚑ foreign stake documented" : esc(w.type)}</span></button>`).join("")}</div>
     <h3>Foreign-state media registered as foreign agents (FARA)</h3><ul class="mini">${O.fara.map(f => `<li><b>${esc(f.name)}</b>: ${esc(f.text)} <a href="${esc(f.url)}" ${NEWTAB}>[FARA search]</a></li>`).join("")}</ul>
     <h3>Ownership map: all ${O.outlets.length} tracked outlets</h3><div class="filters"><label>Search <input type="search" id="own-q" placeholder="e.g. Murdoch, Alden, CNN"></label></div>
     <table class="tbl" id="own-tbl"><tr><td><b>Outlet</b></td><td><b>Parent</b></td><td><b>Owner / control</b></td><td><b>Foreign tie</b></td></tr>${rows}</table>
     ${actBar({ kind: "owner", title: "Who owns your news: ownership map of " + O.outlets.length + " US outlets", route: "" }, { compact: true, rebut: false })}`);
}
/* ---------- 1963 "Current Communist Goals": what came true ---------- */
const G63_ST = { "CAME TRUE": "came-true", "PARTLY": "partly", "DID NOT": "did-not" };
function g63Card(g) {
  const st = G63_ST[g.status];
  return `<article class="g63-card g63-${st}" id="g63-${g.n}"><div class="g63-top"><span class="g63-n">${g.n}</span><span class="g63-st g63-st-${st}">${esc(g.status)}</span>${statusTag(g.label)}</div>
    <blockquote class="g63-q">${esc(g.text)}</blockquote>
    <p class="g63-w"><b>What happened:</b> ${esc(g.what)}</p>
    ${g.note ? `<p class="g63-note">${esc(g.note)}</p>` : ""}
    <p class="src g63-src">${g.src.map(x => `<a href="${esc(x.url)}" ${x.url.startsWith("#") ? "" : NEWTAB}>${esc(x.t)}</a>`).join(" · ")}</p></article>`;
}
function goals63Section() {
  const D = S.g63; if (!D || !D.goals?.length) return "";
  const M = D.meta, G = D.goals, N = G.length, PREVIEW = 5;
  const cnt = Object.fromEntries(Object.keys(G63_ST).map(k => [k, G.filter(g => g.status === k).length]));
  const lab = Object.fromEntries(["DOCUMENTED", "REPORTED", "UNPROVEN"].map(k => [k, G.filter(g => g.label === k).length]));
  const bar = Object.entries(G63_ST).map(([k, c]) => `<span class="g63-seg g63-st-${c}" style="flex:${cnt[k]}" title="${esc(k)}: ${cnt[k]}"></span>`).join("");
  const chips = Object.entries(G63_ST).map(([k, c]) => `<div class="g63-chip g63-chip-${c}"><b>${cnt[k]}</b><span>${esc(k)}</span></div>`).join("");
  const prov = M.provenance.map(p => `<li>${esc(p.t)}${p.links ? ` <span class="g63-links">${p.links.map(l => `<a href="${esc(l.url)}" ${NEWTAB}>${esc(l.t)}</a>`).join(" · ")}</span>` : ""}</li>`).join("");
  return `<section class="sec g63" id="goals1963"><div class="kicker">The Record</div><h2 class="sec-h">${esc(M.title)}</h2>
    <p class="intro">${esc(M.intro)}</p>
    <ul class="g63-prov">${prov}</ul>
    <div class="g63-sum" role="group" aria-label="Summary of ${N} goals"><div class="g63-bar">${bar}</div><div class="g63-chips">${chips}</div>
      <p class="g63-lab">Evidence labels: ${statusTag("DOCUMENTED")} ${lab.DOCUMENTED} · ${statusTag("REPORTED")} ${lab.REPORTED} · ${statusTag("UNPROVEN")} ${lab.UNPROVEN} <span class="src">(UNPROVEN = we found no published evidence either way)</span></p></div>
    <p class="g63-caution"><b>${esc(M.caution)}</b></p>
    ${G.slice(0, PREVIEW).map(g63Card).join("")}
    <details class="g63-more" id="g63more" ${S.g63open ? "open" : ""}><summary><span class="g63-open">Show all ${N} goals</span><span class="g63-close">Show fewer</span></summary>
      ${G.slice(PREVIEW).map(g63Card).join("")}</details>
    <p class="src g63-method">${esc(M.method)} Checked ${esc(M.checked)}.</p>
    ${truthSeal(new Set(G.flatMap(g => g.src.map(x => x.url))).size)}</section>`;
}
document.addEventListener("toggle", (e) => { if (e.target.id === "g63more") S.g63open = e.target.open; }, true);

function renderAll() {
  const wk = (p) => S.matches.filter(m => new Date(m.time) >= Date.now() - 7 * DAY && m.goal_ids.some(id => S.goalById[id]?.party === p)).length;
  const D = S.demo; const bo = S.bo;
  const html = [
    goals63Section(), caseHero(), ownFront(), caseCard2(), caseMore(),
    `<section class="hero" id="war-room"><div class="kicker">The Arena of Truth</div><h1>What we do here echoes in history. Stand and be counted, citizen.</h1>
      <p>We track the stated objectives of the <b>Chinese Communist Party</b> and the <b>Communist Party USA</b> in their own words. We match them every 15 minutes against what America's newsrooms publish, and measure them against the <b>U.S. Constitution</b>. Then you take your stand. <b>Strength and Honor. Truth and Liberty.</b></p>
      <blockquote class="verse">“And ye shall know the truth, and the truth shall make you free.” <cite>— John 8:32 (KJV)</cite></blockquote>
      <div class="stats"><div class="stat"><b>${S.goals.filter(g => g.party === "CCP").length}</b><span>CCP objectives</span></div><div class="stat"><b>${S.goals.filter(g => g.party === "CPUSA").length}</b><span>CPUSA objectives</span></div>
      <div class="stat"><b>${wk("CCP")}</b><span>CCP-related headlines, 7 days</span></div><div class="stat"><b>${wk("CPUSA")}</b><span>CPUSA-related headlines, 7 days</span></div>
      <div class="stat"><b>${bo ? bo.stories.filter(s => s.n_not_found).length : 0}</b><span>Buried stories today</span></div><div class="stat"><b>${S.outlets.length}</b><span>Outlets monitored</span></div></div>
      ${liveStrip("hero")}<p><a class="btn btn-red btn-big" href="#action-center">Take Today's Stand →</a> ${donateBtn(true)}</p></section>`,
    scorecardSection(),
    ownHero(),
    sec("action-center", "The Citizen's Duty", "Take Your Stand: today's checklist", "Five lawful acts of citizenship. Honor each one, and tick it off.", `<div class="ac"><div id="checklist" class="checklist"></div><div id="tally" class="tally"></div></div>${jfkMission()}`),
    sec("blackout", "The Buried Report", "What They Didn't Tell You Today", bo ? `${liveStrip("bo")}Report of ${esc(bo.date)}, generated ${esc(fmtET(bo.generated))}. ${esc(bo.method)}` : "The Buried Report is being prepared. Check back at the next 15-minute mark.",
      `${bo ? bo.stories.map(s => boCard(bo, s)).join("") : ""}<p><label>Archive: <select id="bo-archive">${(S.boIndex.dates || []).map(d => `<option ${bo && d === bo.date ? "selected" : ""}>${esc(d)}</option>`).join("")}</select></label> <span class="src">Corrections: if an outlet did cover a story, it is moved to "covered" via data/blackout_overrides.json.</span></p>`),
    sec("front-lines", "The Forum", "Bring It to Light: live reports from the arena", `Headlines from ${S.outlets.length} US outlets matched to stated party objectives and demoralization fronts. Keyword-based related coverage, never an accusation.`, filterBar() + `<div id="feed">${feedHTML()}</div>`),
    sec("objectives", "Their Stated Aims", "Know their goals, in their own words", "Every objective is quoted from the party's own published documents. Open one for its Constitutional Line of Defense, where it leads, and the coverage.",
      ["CCP", "CPUSA"].map(p => `<h3>${p === "CCP" ? "Chinese Communist Party (CCP)" : "Communist Party USA (CPUSA)"}</h3><div class="grid">${S.goals.filter(g => g.party === p).map(g => `<div class="goal ${p}"><div><span class="tag party-${p}">${p}</span><span class="tag">${esc(g.category)}</span></div><h4><button class="linklike" data-open="goal/${g.id}">${esc(g.title)}</button></h4><div class="meta"><span class="count">${goalCount(g.id)}</span> headlines in 7 days · ${goalMap(g.id).clauses.length} clauses at stake</div>${truthSeal(srcCount(g))}</div>`).join("")}</div>`).join("")),
    sec("constitution", "Shield of the Republic", "Defend the Constitution", "Our backbone. Each provision below is quoted exactly from the National Archives. Click a clause to see every objective, story and historical example mapped to it (the mapping is the site's analysis).",
      `<div class="grid">${S.con.provisions.map(c => { const n = Object.values(S.con.goal_map).filter(v => v.clauses.includes(c.id)).length; return `<div class="clause"><h4><button class="linklike" data-open="clause/${c.id}">${esc(c.name)}</button></h4><p>"${esc(c.text.length > 160 ? c.text.slice(0, 160) + "…" : c.text)}"</p><p class="meta">${n} objectives mapped</p></div>`; }).join("")}</div>`),
    sec("history", "History's Warning", "Learn what happened when these goals were won", "Documented history, each example linked to reputable sources. Click any event for the full briefing.",
      `<ol class="timeline">${S.hist.events.map(h => `<li><span class="yr">${esc(h.years)}</span><button class="linklike" data-open="history/${h.id}"><b>${esc(h.title)}</b></button> <span class="meta">${esc(h.country)}</span><br><span class="src">${h.sources.map(s => `<a href="${esc(s.url)}" ${NEWTAB}>${esc(s.label.split(":")[0])}</a>`).join(" · ")} · clauses: ${h.clauses.map(c => `<button class="linklike" data-open="clause/${c}">${esc(S.clauseById[c]?.name.split("(")[0] || c)}</button>`).join(", ")} · ${h.goals.length} related objectives</span>${truthSeal(h.sources.length)}</li>`).join("")}</ol>`),
    sec("records", "Guardians of the Record", "Honor the Record: race misrecorded in official records", `Documented cases only (official audits, corrections, court or released records, or credible investigative reporting). ${S.rec.cases.length} verified cases plus ${S.rec.systemic.length} systemic cause. Agencies are named; individuals are not. New leads are queued for review, never auto-published.`,
      [...S.rec.systemic, ...S.rec.cases].map(recordCard).join("")),
    ownSection(),
    intelSection(),
    sec("demoralization", "Guard the Will of the People", "Recognize the playbook", esc(D.framework.attribution) + " " + D.framework.sources.map(s => `<a href="${esc(s.url)}" ${NEWTAB}>${esc(s.label)}</a>`).join(" · "),
      `<div class="grid">${D.framework.stages.map((s, i) => `<div class="stage"><div class="kicker" style="color:#ffb3bd">Stage ${i + 1} · ${esc(s.duration)}</div><h3>${esc(s.name)}</h3><p>${esc(s.summary)}</p><q>${esc(s.quote)}</q> <a class="src" style="color:#cfd8ea" href="${esc(s.source)}" ${NEWTAB}>[transcript]</a></div>`).join("")}</div>
      ${D.areas.map(a => `<div class="area" id="dm-${a.id}"><h3>${esc(a.name)}</h3><p><b>Bezmenov:</b> ${esc(a.bezmenov)} <span class="src">(<a href="${esc(a.bezmenov_source)}" ${NEWTAB}>source</a>)</span></p>
        ${clauseBlock(areaMap(a.id).clauses, 2)}${a.data.map((p, j) => `<div class="datapoint"><button class="linklike" data-open="data/${a.id}-${j}"><b>${esc(p.stat)}</b></button><br><span class="src">Source: <a href="${esc(p.url)}" ${NEWTAB}>${esc(p.source)}</a></span>${actBar({ kind: "data", area: a.name, stat: p.stat, source: p.source, title: p.stat, route: "data/" + a.id + "-" + j }, { compact: true, rebut: false })}</div>`).join("")}
        <p><button class="btn btn-ghost" data-area="${a.id}">See coverage on this front ↑</button></p></div>`).join("")}
      <p class="notice">The site's own analysis through Bezmenov's lens. Data are public statistics, including counter-trends. None of this claims any outlet, journalist or person is a foreign agent.</p>`),
    sec("return-fire", "Hall of Contacts", "Summon the Press: know who to contact", `Official, published business contacts for ${S.outlets.length} US news outlets, each with the page where it is published. Engage with courage, honor and the law.`,
      `${congressBox()}<h3>Outlets and owners</h3><div class="filters"><label>Search outlets <input type="search" id="osearch" placeholder="e.g. Times, Fox, Tribune"></label></div><div id="olist">${outletRows("")}</div>`),
    sec("intel", "Our Methods", "Check our work: methodology and sources", "", intelHTML()),
    sec("enlist", "Take Your Stand", "Stand With the Republic", "", enlistHTML()),
  ].join("");
  $("#app").innerHTML = html; renderChecklist(); renderTally(); renderMission();
}

function congressRows(q) {
  q = (q || "").trim().toLowerCase(); if (!q) return `<p class="src">Type your two-letter state (for example TX) or a member's last name. Phone numbers come straight from the official Senate and House Clerk directories.</p>`;
  const M = S.cong || []; const st = q.length === 2 ? q.toUpperCase() : null;
  const hit = M.filter(m => st ? m.state === st : m.name.toLowerCase().includes(q)).sort((a, b) => (a.chamber === b.chamber ? a.name.localeCompare(b.name) : a.chamber === "Senate" ? -1 : 1));
  if (!hit.length) return `<p class="src">No member found for "${esc(q)}".</p>`;
  const row = (m) => cbox({ title: `${m.chamber === "Senate" ? "Sen." : "Rep."} ${m.name} (${m.party}-${m.state}${m.district ? ", " + m.district : ""})`, emails: [], phones: [{ value: m.phone, role: "DC office", source_url: m.source }], formUrl: m.form || HOUSE, address: m.office, maxP: 1 });
  return `${hit.slice(0, 14).map(row).join("")}${hit.length > 14 ? `<p class="src">Showing 14 of ${hit.length}. Add a last name to narrow it.</p>` : ""}<p class="src">Members of Congress take email only through official web forms, so each shows "Web form only". Source: <a href="https://www.senate.gov/general/contact_information/senators_cfm.xml" ${NEWTAB}>senate.gov</a> and <a href="https://clerk.house.gov/xml/lists/MemberData.xml" ${NEWTAB}>House Clerk</a>.</p>`;
}
function congressBox() { return `<div class="cg"><h3>☎ Call your members of Congress</h3><div class="filters"><label>State or name <input type="search" id="cgsearch" autocomplete="off" placeholder="TX, or Cruz"></label></div><div id="cglist">${congressRows("")}</div></div>`; }
function outletRows(q) {
  q = q.toLowerCase();
  return S.outlets.filter(o => !q || o.name.toLowerCase().includes(q) || o.type.includes(q)).map(o => {
    const recent = S.matches.filter(m => m.outlet_id === o.id).length; const own = S.ownByOutlet?.[o.id]; const cc = own && S.cc?.cards?.["co-" + own.owner_id];
    return `<div class="outlet-row"><div class="orow-main"><h4>${esc(o.name)} <span class="tag">${esc(o.type)}</span>${o.x_handle ? ` <a class="tag" href="https://x.com/${esc(o.x_handle)}" ${NEWTAB}>@${esc(o.x_handle)}</a>` : ""}</h4>
      ${outletBox(o, o.name)}${!o.phones?.length && cc?.phone ? `<div class="cmini">No newsroom phone is published by this outlet. Parent company HQ: <a href="${esc(telHref(cc.phone))}"><b>${esc(cc.phone)}</b></a> ${cpB(cc.phone, "phone")} ${(cc.sources || [])[0] ? srcL(cc.sources[0]) : ""}</div>` : ""}
      <div class="src">${recent} matched headlines${o.emails?.length || o.phones?.length ? "" : " · " + esc(o.verified_note || "")}${recent ? ` · <button class="linklike" data-outlet="${o.id}">Its headlines ↑</button>` : ""}</div></div></div>`;
  }).join("");
}
function intelHTML() {
  const st = S.feedStatus || { feeds: [] }; const failed = st.feeds.filter(f => f.status !== "ok");
  return `${liveStrip("method")}<p class="big">Our system re-checks every tracked outlet every 15 minutes, every day of the year. Outlets whose feed is down at a given check are listed below and retried at the next one.</p><h3>Where the objectives come from</h3><ul>${Object.values(S.sources).map(s => `<li><b>${esc(s.party)}:</b> <a href="${esc(s.url)}" ${NEWTAB}>${esc(s.title)}</a> (${esc(s.publisher)})</li>`).join("")}</ul>
    <p>Each objective quotes its source word for word, checked against the downloaded source text.</p>
    <h3>How matching works</h3><p>Every 15 minutes a GitHub Actions job fetches free RSS/Atom feeds from ${S.outlets.length} US outlets, using conditional requests so unchanged feeds cost almost nothing. Where an outlet has no working public feed, it uses Google News RSS 'site:' searches, plus keyword searches for each objective. A headline matches when its title or summary contains one of an objective's tracking phrases. CCP objectives must also mention China. Results are deduplicated and kept for 14 days.</p>
    <p class="lawful"><b>Matches are keyword-based "related coverage."</b> They do <b>not</b> mean the outlet or journalist supports, opposes, or acts for any party. We never label any journalist or outlet as communist or as an agent of any party.</p>
    <h3>Blackout Report</h3><p>Headlines are clustered into stories, with shared distinctive words and names within 48 hours. A story qualifies when 3+ tracked outlets, or 2 plus a wire service, carried it. Each major national outlet missing from the cluster is then double-checked with a targeted Google News site search. "Not found" describes what we checked. RSS feeds don't capture every article, and absence is never a claim about intent.</p>
    <h3>Constitution and history</h3><p>Clause text is copied exactly from the National Archives transcriptions. "Where This Leads" sections are clearly labeled site analysis. Each historical example links to Britannica, the Library of Congress, the State Department, NobelPrize.org, USHMM, HRW, Amnesty, DOJ, Senate or USTR sources, and every URL was checked to load.</p>
    <h3>Feed health (last run ${esc(fmtET(st.last_updated || S.meta.last_updated))})</h3><p>${st.feeds.length - failed.length} of ${st.feeds.length} feeds OK.${failed.length ? " Failed this run: " + failed.map(f => esc(f.outlet) + " (" + esc(f.error || f.status) + ")").join("; ") : ""}</p>`;
}
function enlistHTML() {
  const tiers = CFG.DONATE_TIERS || [10, 25, 50, 100]; const nl = CFG.NEWSLETTER_ENDPOINT;
  return `<p><b>This is a war for America's future, and it is an information war.</b> Every day the Arena of Truth tracks the objectives the CCP and CPUSA say they hold. It measures each move against the Constitution and arms every patriot with the facts and official contacts to answer back. Your support keeps it running.</p>
    <div class="tiers">${tiers.map(t => `<div class="tier">$${t}</div>`).join("")}<div class="tier">Custom</div></div>
    <p>${donateBtn(true)}${CFG.PAYPAL_URL ? ` <a class="btn btn-ghost btn-big" href="${esc(CFG.PAYPAL_URL)}" data-act="donate">Donate with PayPal</a>` : ""} <span class="meta">${CFG.DONATE_URL ? "Secure hosted checkout, where you choose your amount. No card data touches this site." : "The donation link is not live yet."}</span></p>
    <p class="src">Donations are processed by Stripe. Defending the Republic is not a registered charity, so donations are not tax-deductible.</p><h3>Stand with us</h3>
    ${nl ? `<form class="filters" method="POST" action="${esc(nl)}"><label>Email <input type="email" name="email" required placeholder="you@example.com"></label><button class="btn btn-red" type="submit" data-check="signup">Stand with us: get updates</button></form>`
         : `<div class="notice">Email sign-up turns on when a hosted form endpoint is set (NEWSLETTER_ENDPOINT in config.js). This site never stores emails itself.</div>`}`;
}

/* ---------- media malfeasance box + one-click share + email/post to all media (generated from the data on every render) ---------- */
const NT = "No Targets. Just Truth.";
const trimTo = (s, n) => { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s\S*$/, "") + "…" : s; };
const firstSent = (s, n = 230) => trimTo(String(s || "").split(/(?<=[.!?])\s/)[0], n);
const srcA = (u, t = "source") => u ? ` <a href="${esc(u)}" ${NEWTAB}>[${esc(t)}]</a>` : "";
const MALF_METHOD = "Not found means absent from the outlet's RSS/top feeds and a Google News site search. Feeds miss articles, so this records a gap and says nothing about why.";
function malfWrap(label, parts, method) {
  const tag = label ? statusTag(label) : "";
  if (!parts.length) return `<aside class="malf none"><h4>Media malfeasance: what the record shows ${tag}</h4><p>No coverage gap documented yet.</p></aside>`;
  return `<aside class="malf"><h4>Media malfeasance: what the record shows ${tag}</h4><p>${parts.map(p => `${esc(p.t)}${srcA(p.u)}`).join(" ")}</p>${method ? `<p class="src">${esc(method)}</p>` : ""}</aside>`;
}
function caseParts(c) {
  const rows = c.timeline || []; const nat = rows.filter(r => r.scope === "national"); const th = c.late_after || 14;
  const late = nat.filter(r => r.first && (r.days_after || 0) >= th); const none = nat.filter(r => !r.first);
  const loc = rows.filter(r => r.scope === "local" && r.first).sort((a, b) => a.first.localeCompare(b.first))[0];
  const names = (a, n) => a.slice(0, n).map(r => r.days_after != null ? `${rowName(r)} day ${r.days_after}` : rowName(r)).join(", ") + (a.length > n ? "…" : "");
  const out = [{ t: `${loc ? `Local outlets reported it first (${rowName(loc)}, ${fmtDay(loc.first)}). ` : ""}Of ${nat.length} national outlets we checked, ${late.length} first ran it ${th}+ days after that${late.length ? ` (${names(late, 5)})` : ""}, and ${none.length} had no item found${none.length ? ` (${none.slice(0, 6).map(rowName).join(", ")}${none.length > 6 ? "…" : ""})` : ""}.`, u: loc?.url }];
  return (late.length || none.length) ? out : [];
}
const rowName = (r) => r.outlet || S.ownByOutlet?.[r.outlet_id]?.outlet || S.outletById?.[r.outlet_id]?.name || r.site || "";
const fmtDay = (iso) => { try { return new Date(iso).toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric", timeZone: "America/New_York" }); } catch { return iso; } };
function boParts(s) {
  const nf = (s.not_found || []).filter(n => n.status === "not found"); if (!nf.length) return [];
  const names = nf.slice(0, 6).map(n => n.outlet).join(", ") + (nf.length > 6 ? ", and " + (nf.length - 6) + " more" : "");
  const u = (s.covered || []).flatMap(c => c.items || []).map(i => i.url).find(x => x && !x.includes("news.google"));
  const out = [{ t: `Carried by ${s.n_covered} outlets (first report ${fmtET(s.first_report)}); not found in ${nf.length} major national feeds we checked: ${names}.`, u }];
  const cs = (S.cases || []).find(c => c.blackout_id === s.id); if (cs) { const p = caseParts(cs); if (p.length) out.push({ t: p[0].t.replace(/^Local outlets/, "Local outlets") }); }
  return out;
}
function recParts(r) {
  if (!r.record_said) return [];
  return [{ t: `The official record said: "${trimTo(r.record_said, 150)}". What is documented: ${firstSent(r.documented, 280)} Classification: ${String(r.classification || "").split("(")[0].trim()}.`, u: r.sources?.[0]?.url }];
}
function histParts(e) {
  const u = e.primary || e.sources?.[0]?.url;
  if (e.research && e.official && e.record) return [{ t: `At the time, the official account was: ${trimTo(e.official, 190)} The record shows: ${trimTo(e.record, 230)}`, u }];
  if (e.track === "intel") return [{ t: `${firstSent(e.summary, 260)}${e.cost ? " " + firstSent(e.cost, 200) : ""}`, u }];
  if ((e.themes || []).includes("press")) return [{ t: `Press or information control on the record: ${firstSent(e.summary, 260)}`, u }];
  return [];
}
function malfFor(kind, o) {
  try {
    if (kind === "blackout") return malfWrap("REPORTED", boParts(o), MALF_METHOD);
    if (kind === "match") {
      const days = [S.bo, ...(S.boDays || [])].filter(Boolean); let s = null;
      for (const d of days) { s = (d.stories || []).find(x => (x.covered || []).some(c => (c.items || []).some(i => i.url === o.url))); if (s) break; }
      const p = s ? boParts(s) : []; return malfWrap("REPORTED", p.length ? [{ t: "This story is in the Blackout Report. " + p[0].t, u: p[0].u }].concat(p.slice(1)) : [], MALF_METHOD);
    }
    if (kind === "case") return malfWrap("REPORTED", caseParts(o), "First-found dates come from Google News site searches and article timestamps. " + MALF_METHOD);
    if (kind === "record") return malfWrap("DOCUMENTED", recParts(o));
    if (kind === "history") return malfWrap(o.status || (o.track === "intel" ? "REPORTED" : "REPORTED"), histParts(o));
  } catch (e) { return ""; }
  return "";
}
function malfScore(o) {
  const lateAvg = o.late.length ? Math.round(o.late.reduce((a, b) => a + b.days, 0) / o.late.length) : 0; const p = [];
  if (o.skipped.length || o.late.length) p.push({ t: `${o.name}: ${o.skipped.length} stor${o.skipped.length === 1 ? "y" : "ies"} not found in its feeds${o.late.length ? `, and ${o.late.length} first ran ${lateAvg} day${lateAvg === 1 ? "" : "s"} (average) after the first reports` : ""}. Counts come from the Blackout archive and case studies; each story is listed below with its dates.` });
  return malfWrap("REPORTED", p, MALF_METHOD);
}
function malfForRoute(route) {
  const [type, ...rest] = route.split("/"); const id = rest[rest.length - 1];
  if (type === "item") { const m = S.matches.find(x => x.id === id); return m ? malfFor("match", m) : ""; }
  if (type === "blackout") { const d = [S.bo, ...(S.boDays || [])].find(x => x && x.date === rest[0]); const s = d?.stories?.find(x => x.id === id); return s ? malfFor("blackout", s) : ""; }
  if (type === "history") { const e = S.histById[id]; return e ? malfFor("history", e) : ""; }
  if (type === "record") { const r = S.rec?.cases?.find(x => x.id === id); return r ? malfFor("record", r) : ""; }
  if (type === "case") { const c = S.caseById[id]; return c ? malfFor("case", c) : ""; }
  return "";
}
/* ----- one-click share ----- */
function storyInfo(it) {
  const title = it.title || it.headline || it.name || ""; let fact = "", src = it.url || "";
  if (it.kind === "blackout") { fact = `Carried by ${it.n_covered} outlets; not found in ${it.n_not_found} major national feeds we checked (RSS/top feeds + Google News site search; feeds miss articles).`; src = (it.covered || []).flatMap(c => c.items || []).map(i => i.url).find(x => x && !x.includes("news.google")) || ""; }
  else if (it.kind === "match") fact = `${it.outlet} headline matched on keywords (related coverage, not an accusation).`;
  else if (it.kind === "case") { const c = it.c || S.caseById[(it.route || "").split("/")[1]]; fact = c?.hero || trimTo(c?.summary, 230); src = c?.facts?.[0]?.url || ""; }
  else if (it.kind === "record") { fact = `The official record said: "${trimTo(it.record_said, 120)}". ${firstSent(it.documented, 200)}`; src = it.sources?.[0]?.url || ""; }
  else if (it.kind === "history") { fact = trimTo(it.summary, 260); src = it.primary || it.sources?.[0]?.url || ""; }
  else fact = trimTo(it.summary || it.text || it.stat || "", 220);
  return { title, fact, src };
}
function xShareText(it) { const t = trimTo(shareText(it), 190); return `${t} ${NT}`; }
function shareMenu(it) {
  const url = permalink(it.route), text = shareText(it), xt = xShareText(it);
  const subj = "Share the Truth: " + (it.title || it.headline || it.name || "");
  const body = `${text}\n\n${url}\n\n${NT}`;
  const L = [["X", `https://x.com/intent/post?text=${enc(xt)}&url=${enc(url)}`], ["Facebook", `https://www.facebook.com/sharer/sharer.php?u=${enc(url)}`],
    ["Text message", `sms:&body=${enc(text + " " + url)}`], ["Email", mailto("", subj, body)], ["WhatsApp", `https://wa.me/?text=${enc(text + " " + url)}`], ["Reddit", `https://www.reddit.com/submit?url=${enc(url)}&title=${enc(text)}`]];
  return L.map(([n, h]) => `<a class="sh" href="${esc(h)}" ${/^https/.test(h) ? NEWTAB : ""} data-act="share" data-toast="Opening ${n}…">${n}</a>`).join("") + `<button type="button" class="sh" data-copy="${esc(url)}" data-act="share">Copy link</button>`;
}
function share1(it) {
  const url = permalink(it.route); const data = { title: (it.title || it.headline || it.name || "") + " | Defending the Republic", text: trimTo(shareText(it), 220) + " " + NT, url };
  return `<span class="share1"><button type="button" class="btn btn-red sh1" data-share='${esc(JSON.stringify(data))}' aria-expanded="false">↗ Sound the Alarm <small>(share)</small></button><span class="sharemenu" hidden>${shareMenu(it)}</span></span>`;
}
/* ----- email / post to all media (nothing auto-sends; the reader reviews and sends) ----- */
function mediaList() {
  if (S._media && S._mediaN === S.outlets.length) return S._media;
  const pri = { tips: 0, corrections: 1, feedback: 2 }; const em = [], hd = [], seen = new Set();
  (S.outlets || []).forEach(o => {
    const e = (o.emails || []).filter(x => x.role in pri && x.source_url && /^[^@\s]+@[^@\s]+\.[a-z]+$/i.test((x.value || "").trim())).sort((a, b) => pri[a.role] - pri[b.role])[0];
    if (e && !seen.has(e.value.toLowerCase())) { seen.add(e.value.toLowerCase()); em.push({ outlet: o.name, email: e.value.trim() }); }
    if (o.x_handle && /^[A-Za-z0-9_]{1,15}$/.test(o.x_handle)) hd.push({ outlet: o.name, h: o.x_handle });
  });
  S._mediaN = S.outlets.length; return (S._media = { emails: em, handles: hd });
}
const GMAIL = "https://mail.google.com/mail/?view=cm&fs=1&to=";
function accKey(it) {
  if (it.kind === "case") return "case:" + (it.c?.id || (it.route || "").split("/")[1]);
  if (it.kind === "blackout") return "blackout:" + it.id; if (it.kind === "record") return "record:" + it.id; return "";
}
function srcList(it) {
  const all = []; const add = (x) => { if (x && /^https?:/.test(x) && !/news\.google/.test(x) && !all.includes(x)) all.push(x); };
  if (it.kind === "case") { const c = it.c || S.caseById[(it.route || "").split("/")[1]]; (c?.facts || []).forEach(f => add(f.url)); (c?.developments || []).forEach(f => add(f.url)); }
  else if (it.kind === "blackout") { (it.facts || []).forEach(f => add(f.url || f.source)); (it.covered || []).forEach(c => (c.items || []).forEach(i => add(i.url))); }
  else if (it.kind === "record") (it.sources || []).forEach(x => add(x.url));
  else { add(it.url); (it.sources || []).forEach(x => add(x.url || x)); }
  const host = (u) => { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return u; } };
  const out = []; all.forEach(u => { if (out.length < 3 && !out.some(o => host(o) === host(u))) out.push(u); }); all.forEach(u => { if (out.length < 3 && !out.includes(u)) out.push(u); });
  return out;
}
/* "Coverage vs. the record" email. Built only from data (case facts, accused.json, timeline / not_found), so every new case and sweep story gets it. */
const encM = (s) => enc(s).replace(/%3A/g, ":").replace(/%2F/g, "/").replace(/%40/g, "@").replace(/%2C/g, ",");
const MAIL_BODY_CAP = 1400;
const OFFICIAL = /\.gov\b|\.mil\b|court|police|sheriff|nypd|cmpd|cats|da\.|attorney|justice/i;
const COVERAGE_FACT = /outlets?|silen|ignored|coverage|media|network|newsweek reports that|reported (first|that)/i;
function recordBullets(it, n, len) {
  const clean = (t) => String(t || "").replace(/\s+Per [^.]*\.?$/i, "").replace(/\s+/g, " ").trim();
  let facts = [];
  if (it.kind === "case") { const c = it.c || S.caseById[(it.route || "").split("/")[1]]; facts = (c?.facts || []).filter(f => f.url && !COVERAGE_FACT.test(f.text)); facts.sort((x, y) => (OFFICIAL.test(y.url) ? 1 : 0) - (OFFICIAL.test(x.url) ? 1 : 0)); }
  else if (it.kind === "blackout") { facts = (it.facts || []).filter(f => (f.url || f.source) && !COVERAGE_FACT.test(f.text || "")).map(f => ({ text: f.text || f.fact, url: f.url || f.source })); if (!facts.length) { const u = srcList(it); if (u[0] && it.summary) facts = [{ text: firstSent(it.summary, 400), url: u[0] }]; } }
  else if (it.kind === "record") { const u = (it.sources || [])[0]?.url; if (u) facts = [{ text: `The record said: ${it.record_said}`, url: u }, ...(it.documented ? [{ text: firstSent(it.documented, 300), url: (it.sources || [])[1]?.url || u }] : [])]; }
  else { const u = srcList(it)[0]; if (u) facts = [{ text: storyInfo(it).fact, url: u }]; }
  const out = [], seen = new Set();
  facts.forEach(f => { if (out.length < n && !seen.has(f.url)) { seen.add(f.url); out.push(f); } });
  facts.forEach(f => { if (out.length < n && !out.includes(f)) out.push(f); });
  return out.map(f => `- ${trimTo(clean(f.text), len)} ${f.url}`);
}
function coverageGaps(it, key, names) {
  const g = []; const a = S.acc?.entries?.[key]; const asof = (S.meta?.generated || new Date().toISOString()).slice(0, 10);
  const nm = (arr) => { const u = [...new Set(arr)]; return u.slice(0, names).join(", ") + (u.length > names ? ` and ${u.length - names} more` : ""); };
  const ro = a?.race_omitted; if (ro?.stated_by?.length && ro?.omitted_by?.length) g.push(`Race of the accused is stated in ${ro.stated_by[0].outlet} but not in the articles we checked from ${nm(ro.omitted_by.map(x => x.outlet))}.`);
  if (it.kind === "case") {
    const c = it.c || S.caseById[(it.route || "").split("/")[1]]; const nat = (c?.timeline || []).filter(r => r.scope === "national");
    const late = nat.filter(r => r.days_after != null && r.days_after >= 14), none = nat.filter(r => r.days_after == null);
    if (nat.length && late.length) g.push(`${late.length} of ${nat.length} national outlets we checked first ran it 14 or more days after the incident.`);
    if (none.length) g.push(`Not found as of ${asof} in our checks: ${nm(none.map(r => r.outlet))}.`);
  } else if (it.kind === "blackout") {
    const nf = (it.not_found || []).filter(n => n.status === "not found"); if (nf.length) g.push(`Not found in ${nf.length} of ${nf.length + (it.n_covered || 0)} major feeds we checked as of ${asof}: ${nm(nf.map(n => n.outlet))}.`);
  }
  return g;
}
function mailParts(it, lvl = 0) {
  const { title } = storyInfo(it); const url = permalink(it.route); const key = accKey(it); const a = S.acc?.entries?.[key];
  const c = it.kind === "case" ? (it.c || S.caseById[(it.route || "").split("/")[1]]) : null;
  const date = it.kind === "blackout" ? (it.first_report || "").slice(0, 10) : (c?.date || it.date || ""); const place = a?.place || c?._place || it.jurisdiction || "";
  const subj = `Coverage request: ${trimTo(title, 90)}`;
  const status = a && (a.kind === "persons" || a.kind === "pending") && a.mail_line ? (a.mail_status || a.mail_line).replace(/\s*Charges are allegations until proven in court\.?$/i, "").trim() : "";
  const L = [[3, 3, 100, 4, 230], [3, 3, 80, 3, 170], [3, 2, 65, 3, 150], [2, 2, 60, 2, 140], [2, 2, 50, 2, 110], [2, 1, 45, 2, 90], [1, 1, 40, 1, 70]];
  let body = "";
  for (const [nb, ng, bl, nn, sl] of L) {
    const rec = recordBullets(it, nb, bl); if (status) rec.push(`- Accused status: ${trimTo(status, sl)} (allegations, not proven)`);
    const gaps = coverageGaps(it, key, nn).slice(0, ng).map(x => "- " + trimTo(x, 40 + bl * 2));
    body = [`Case: ${trimTo(title, 80)}${date ? ", " + date : ""}${place ? ", " + place : ""}`, "", rec.length ? "What the record shows:\n" + rec.join("\n") : "", "", gaps.length ? "What coverage showed (our checks, not a claim about intent):\n" + gaps.join("\n") : "", "", "Reporters are stenographers.", "", "Request: please cover this or correct the record, and reply with your coverage link.", "", `Story: ${url}`, "No Targets. Just Truth.", "[Your name]"].join("\n").replace(/\n{3,}/g, "\n\n");
    if (encM(body).length <= MAIL_BODY_CAP) break;
  }
  return { subj, body };
}
function emailBatches(it) {
  const { subj, body } = mailParts(it);
  const head = `mailto:?subject=${encM(subj)}&body=${encM(body)}&bcc=`; const ghead = `${GMAIL}&su=${encM(subj)}&body=${encM(body)}&bcc=`;
  const budget = Math.max(1800 - head.length, 240); const addrs = mediaList().emails.map(x => x.email);
  const sz = (x) => encM(x).length + 1; const total = addrs.reduce((s, x) => s + sz(x), 0); const nb = Math.max(1, Math.ceil(total / budget)); const target = total / nb;
  let batches = [], cur = [], len = 0;
  addrs.forEach(x => { const add = sz(x); if (cur.length && (len + add > budget || (len >= target && batches.length < nb - 1))) { batches.push(cur); cur = []; len = 0; } cur.push(x); len += add; });
  if (cur.length) batches.push(cur);
  return batches.map((b, i) => ({ i: i + 1, n: batches.length, count: b.length, addrs: b, href: head + b.map(encM).join(","), gmail: ghead + b.map(encM).join(",") }));
}
function xBatches(it) {
  const { title } = storyInfo(it); const url = permalink(it.route); const head = `Why haven't you covered "${trimTo(title, 62)}"?`; const tail = ` ${NT}`;
  const fixed = head.length + tail.length + 1 + 23 + 1; const out = []; let cur = [], len = fixed;
  mediaList().handles.forEach(x => { const add = x.h.length + 2; if (cur.length && len + add > 280) { out.push(cur); cur = []; len = fixed; } cur.push(x.h); len += add; });
  if (cur.length) out.push(cur);
  return out.map((b, i) => ({ i: i + 1, n: out.length, count: b.length, href: `https://x.com/intent/post?text=${enc(head + " " + b.map(h => "@" + h).join(" ") + tail)}&url=${enc(url)}` }));
}
function mediaBar(it) {
  const E = emailBatches(it), X = xBatches(it); if (!E.length && !X.length) return "";
  const k = accKey(it); const lbl = (b) => E.length > 1 ? (b.i === 1 ? `Email all media (1 of ${b.n})` : `Email more outlets (${b.i} of ${b.n})`) : "Email all media";
  return `<div class="mediabar"><span class="mb-l">✉ One-tap press email <span class="src">(To is empty; every verified newsroom address is in BCC; you send it from your own mail app)</span></span>${E.map(b => `<span class="mb-g"><a class="sh mb mb-main" href="${esc(b.href)}" data-act="rebut" data-check="correction" data-toast="Opening your mail app. Review it, then send it yourself." aria-label="${esc(lbl(b))}, ${b.count} newsroom addresses in BCC">${lbl(b)} <small>(${b.count})</small></a><a class="sh mb" href="${esc(b.gmail)}" ${NEWTAB} data-act="rebut" aria-label="Open in Gmail on the web, batch ${b.i} of ${b.n}">Gmail${E.length > 1 ? " " + b.i : ""}</a><button type="button" class="sh mb" data-copy="${esc(b.addrs.join(", "))}" data-toast="${b.count} addresses copied" data-act="rebut">Copy emails${E.length > 1 ? " " + b.i : ""}</button></span>`).join("")}${E.length > 1 ? `<button type="button" class="sh mb" data-copy="${esc(mediaList().emails.map(x => x.email).join(", "))}" data-toast="All ${mediaList().emails.length} addresses copied" data-act="rebut">Copy all emails (${mediaList().emails.length})</button>` : ""}
    ${X.length ? `<span class="mb-l">𝕏 Post to outlets</span>${X.map(b => `<a class="sh mb" href="${esc(b.href)}" ${NEWTAB} data-act="share" data-toast="Opening X. Review it, then post it yourself.">${X.length > 1 ? `${b.i}/${b.n}` : "Post"} <small>(${b.count})</small></a>`).join("")}` : ""}</div>${k ? accusedMini(k) : ""}`;
}
function fld(f) { if (!f || !f.v) return `<span class="na">Not reported</span>`; return `${esc(f.v)} <span class="lbl l-${esc(f.label)}">${esc(f.label)}</span> ${(f.src || []).slice(0, 3).map((u, i) => `<a href="${esc(u)}" ${NEWTAB} aria-label="Source ${i + 1}">[${i + 1}]</a>`).join(" ")}`; }
function accusedMini(k) { return ""; }
function casePhotoPair(key, victimName, victimAge) {
  const vic = photoOf(victimName);
  const accused = (S.acc?.entries?.[key]?.persons || []).find(x => x.adult !== false && x.booking_photo?.file);
  if (!vic || !accused) return "";
  const info = accused.booking_photo;
  const name = accused.name?.v || "";
  const credit = info.credit_line || "Booking photo: Mecklenburg County Sheriff's Office";
  const src = info.url || "";
  const alt = info.alt || (name ? ("Booking photo of " + name) : "Official booking photo");
  const vLine = vic.credit_line || ("Photo: " + (vic.author || "see credit"));
  const age = victimAge ? ", " + victimAge : "";
  const chargeBits = (accused.charges || []).flatMap(c => (c.src || []).slice(0, 2));
  const chargeSrc = [...new Set(chargeBits)].slice(0, 3).map((u, i) => `<a href="${esc(u)}" ${NEWTAB} aria-label="Charge source ${i + 1}">[${i + 1}]</a>`).join(" ");
  const sid = "acc-lead-" + key.replace(/[^a-z0-9]/gi, "-");
  return `<div class="case-pair-wrap" id="${esc(sid)}">
    <div class="case-pair">
      <figure>
        <img src="${esc(vic.file)}" alt="${esc("Portrait of " + victimName)}">
        <figcaption><span class="who">${esc(victimName)}${esc(age)}</span><span class="src">${esc(vLine)}${vic.source_url ? ` <a href="${esc(vic.source_url)}" ${NEWTAB}>source</a>` : ""}</span></figcaption>
      </figure>
      <figure>
        <img src="${esc(info.file)}" alt="${esc(alt)}">
        <figcaption><span class="who">${esc(name)} · Charged, not convicted</span><span class="src">${esc(credit)}${src ? ` <a href="${esc(src)}" ${NEWTAB}>source</a>` : ""}</span></figcaption>
      </figure>
    </div>
    <p class="case-charge">Charged with first-degree murder (N.C.) and a federal mass-transit violence charge. Not convicted.${chargeSrc ? " " + chargeSrc : ""}</p>
  </div>`;
}
function accusedPanel(key, open) {
  let a = S.acc?.entries?.[key];
  if (!a && key.startsWith("blackout:")) a = { kind: "pending", note: "Accused details for this story have not been researched yet; the daily check adds them. If the story involves a crime, treat anything not listed as Not reported. Charges are allegations until proven in court.", persons: [], checked: "pending" };
  if (!a) return "";
  const row = (l, v) => `<dt>${l}</dt><dd>${v}</dd>`;
  const named = (a.persons || []).filter(p => p.adult !== false && p.name?.v).map(p => p.name.v);
  const P = (a.persons || []).map(p => {
    const minor = p.adult === false;
    const nm = p.name?.v || "";
    const info = p.booking_photo || {};
    const file = !minor && (info.file || photoOf(nm)?.file);
    const credit = info.credit_line || (info.by ? `Booking photo: ${info.by}` : (photoOf(nm)?.credit_line || ""));
    const src = info.url || photoOf(nm)?.source_url || "";
    const alt = info.alt || (nm ? `Booking photo of ${nm}` : "Booking photo of the accused");
    const cap = `${esc(credit)}${src ? ` <a href="${esc(src)}" ${NEWTAB}>source</a>` : ""}`;
    const photo = file ? `<figure class="acc-photo"><img src="${esc(file)}" width="160" alt="${esc(alt)}" loading="lazy" decoding="async"><figcaption>${cap}</figcaption></figure>` : "";
    const bp = file ? cap : (p.booking_photo ? `Released by ${esc(p.booking_photo.by)}: <a href="${esc(p.booking_photo.url)}" ${NEWTAB}>see it at the source</a>` : `<span class="na">None released in the sources we read</span>`);
    return `<div class="acc-p">${photo}<div class="acc-meta"><h4>${esc(p.ref)}${minor ? ' <span class="tag">minor: not named or pictured</span>' : ""}</h4><dl class="kv acc-kv">
      ${row("Name", minor ? '<span class="na">Withheld: minor</span>' : fld(p.name))}${row("Age", fld(p.age))}${row("Sex", fld(p.sex))}${row("Race / ethnicity", fld(p.race))}${row("Nationality", fld(p.nationality))}
      ${row(a.kind === "agency" ? "Charges" : "Charged with", (p.charges || []).length ? (p.charges || []).map(c => `<div>${fld(c)}</div>`).join("") : '<span class="na">Not reported</span>')}
      ${row("Arresting / prosecuting agency", fld(p.agency))}${row("Status", fld(p.status))}${a.kind === "persons" || a.kind === "pending" ? row("Booking photo", minor ? '<span class="na">Not shown: minor</span>' : bp) : ""}</dl></div></div>`;
  }).join("");
  const ro = a.race_omitted; let rline = "";
  if (ro && (ro.omitted_by?.length || ro.stated_by?.length)) {
    const st = (ro.stated_by || []).map(x => `<a href="${esc(x.url)}" ${NEWTAB}>${esc(x.outlet)}</a>`).join(", ");
    const om = (ro.omitted_by || []).map(x => `<a href="${esc(x.articles[0].url)}" ${NEWTAB}>${esc(x.outlet)}</a>`).join(", ");
    rline = `<div class="acc-ro"><b>Race omitted by:</b> ${om || "none found"}.<br><span class="src">Race was stated by: ${st || "no outlet checked"}${ro.official_silent?.length ? "; official statements checked that do not state it: " + ro.official_silent.map(esc).join(", ") : ""}. Outlets could not be fetched for this check: ${ro.unchecked?.length ? ro.unchecked.map(esc).join(", ") : "none"}. Method: we fetched the articles linked per outlet and searched their text for a race or ethnicity word describing the accused. “Omitted” means we found none in the articles we checked, dated ${esc(ro.checked)}. It claims nothing about why. Click an outlet name to read the article we checked.</span></div>`;
  }
  return `<section class="accused" id="acc-${esc(key.replace(/[^a-z0-9]/gi, "-"))}"><details${open ? " open" : ""}><summary><b>Accused</b> <span class="src">${named.length ? esc(named.join("; ")) + " · " : ""}${key === "case:iryna-zarutska" ? "the man charged in her death" : "charged persons, as cited in the sources"} · every field cited and labeled</span></summary>
    <p class="notice">${a.kind === "persons" || a.kind === "pending" ? "Accused or charged persons are presumed innocent until convicted. Charges are allegations until proven in court." : esc(a.note || "")}</p>
    ${a.kind === "none" ? `<p>${esc(a.note)}</p>` : P}${a.kind === "persons" || a.kind === "pending" ? (a.kind === "pending" ? `<p class="src">${esc(a.note)}</p>` : "") : ""}${rline}
    <p class="src">Rules: names only for adults; minors are never named or pictured, even where a source printed a name; race or ethnicity only when a credible source or official record states it (never inferred from a photo or a name); a booking photo only when police or prosecutors released it. Checked ${esc(a.checked)}.</p></details></section>`;
}
/* ---------- events ---------- */
function toast(t) { const el = $("#toast"); el.textContent = t; el.hidden = false; clearTimeout(toast._t); toast._t = setTimeout(() => el.hidden = true, 2200); }
async function copy(text, msg) { try { await navigator.clipboard.writeText(text); toast(msg || "Copied"); } catch { toast("Select and copy the text manually"); } }
document.addEventListener("click", async (e) => {
  if (!e.target.closest(".share1")) document.querySelectorAll(".sharemenu").forEach(x => { x.hidden = true; });
  const t = e.target.closest("button,a,input[data-chk]"); if (!t) return;
  if (t.dataset.act) { tally.add(t.dataset.act); const map = { share: "share", rebut: "correction", correction: "correction", reps: "reps", donate: "donate" }; if (map[t.dataset.act]) check(map[t.dataset.act]); }
  if (t.dataset.check) check(t.dataset.check);
  if (t.dataset.toast) toast(t.dataset.toast);
  if (t.matches("[data-dismiss-shared]")) { $("#shared-bar")?.remove(); return; }
  if (t.dataset.open) { $("#shared-bar")?.remove(); e.preventDefault(); openPop(t.dataset.open, !$("#modal").hidden); if (t.dataset.focus) setTimeout(() => $("#" + t.dataset.focus)?.scrollIntoView(), 50); return; }
  if (t.dataset.share) {
    const d = JSON.parse(t.dataset.share); tally.add("share"); check("share");
    if (navigator.share) { e.preventDefault(); try { await navigator.share(d); toast("Shared"); } catch {} return; }
    const m = t.nextElementSibling; if (m) { const open = m.hidden; document.querySelectorAll(".sharemenu").forEach(x => { x.hidden = true; }); m.hidden = !open; t.setAttribute("aria-expanded", String(open)); }
    return; }
  if (t.dataset.copy) { copy(t.dataset.copy, t.dataset.toast || "Link copied"); return; }
  if (t.dataset.copyText) { copy(t.dataset.copyText, "Letter copied"); return; }
  if (t.matches("[data-copy-prev]")) { copy(t.previousElementSibling.value, "Copied: paste it into your message"); return; }
  if (t.matches("[data-copy-prev2]")) { copy(t.closest("#return-fire").querySelector(".rebut-text").value, "Response copied"); return; }
  if (t.dataset.xembed) { const g = t.closest(".xgate"); g.innerHTML = `<blockquote class="twitter-tweet" data-dnt="true" data-conversation="none"><a href="${esc(t.dataset.xembed)}"></a></blockquote>`;
    if (window.twttr?.widgets) twttr.widgets.load(g); else { const sc = document.createElement("script"); sc.src = "https://platform.twitter.com/widgets.js"; sc.async = true; document.body.appendChild(sc); } return; }
  if (t.dataset.native) { try { await navigator.share(JSON.parse(t.dataset.native)); } catch {} return; }
  if (t.matches(".modal-close,[data-close]")) { e.preventDefault(); closePop(); return; }
  if (t.id === "modal-back") { backPop(); return; }
  if (t.matches("[data-more]")) { F.limit += 30; $("#feed").innerHTML = feedHTML(); return; }
  if (t.dataset.outlet) { F.outlet = t.dataset.outlet; F.party = ""; F.days = 0; F.area = ""; refreshFilters(); return; }
  if (t.dataset.area) { F.party = "DEMO"; F.days = 0; F.area = t.dataset.area; refreshFilters(); return; }
  if (t.dataset.chk) { check(t.dataset.chk); }
});
function refreshFilters() { const s = $("#front-lines"); s.querySelector(".filters").outerHTML = filterBar(); $("#feed").innerHTML = feedHTML(); s.scrollIntoView({ behavior: "smooth" }); }
$("#modal").addEventListener("click", (e) => { if (e.target.id === "modal") closePop(); });
document.addEventListener("input", (e) => {
  const f = e.target.dataset.f;
  if (f) { F[f] = f === "days" ? +e.target.value : e.target.value; F.limit = 30; F.area = ""; $("#feed").innerHTML = feedHTML(); }
  if (e.target.id === "own-q") { const q = e.target.value.toLowerCase(); $$("#own-tbl tr[data-own]").forEach(tr => tr.hidden = q && !tr.dataset.own.includes(q)); }
  if (e.target.id === "osearch") $("#olist").innerHTML = outletRows(e.target.value);
  if (e.target.id === "cgsearch") { const l = e.target.closest(".cg")?.querySelector("#cglist"); if (l) l.innerHTML = congressRows(e.target.value); }
  if (e.target.classList.contains("rebut-text")) { const a = e.target.closest("#return-fire").querySelector(".rebut-mail"); a.href = a.href.replace(/body=[^&]*/, "body=" + enc(e.target.value)); }
});
document.addEventListener("change", async (e) => {
  if (e.target.id === "bo-archive") { const r = await J0("blackout/" + e.target.value + ".json", null); if (r) { S.bo = r; renderAll(); location.hash = "#blackout"; } }
});
function routeHash(first) {
  const h = location.hash;
  if (h.startsWith("#/") && h.length > 2) {
    const r = h.slice(2); const [type] = r.split("/");
    if (POP[type]) {
      if (first === true) { /* never auto-open a pop-out on page load: offer it instead */
        history.replaceState(null, "", location.pathname + location.search); sharedBar(r); return; }
      if (!(history.state && history.state.pop)) { history.replaceState({ pop: 1 }, "", location.hash); openPop(r, false); }
      return; }
  }
  if (!$("#modal").hidden && !h.startsWith("#/")) hideUI();
}
function sharedBar(route) {
  if ($("#shared-bar")) $("#shared-bar").remove();
  const d = document.createElement("div"); d.id = "shared-bar"; d.className = "shared-bar";
  d.innerHTML = `<span>You opened a shared link.</span> <button type="button" class="btn btn-red sm" data-open="${esc(route)}">View it</button> <button type="button" class="btn btn-ghost sm" data-dismiss-shared aria-label="Dismiss">✕</button>`;
  document.body.prepend(d);
}
window.addEventListener("hashchange", () => routeHash());
function render(first) {
  const y = window.scrollY; renderAll(); mountLive();
  fixLinks($("#app")); if (first) routeHash(true); else window.scrollTo(0, y);
  updateClock();
}
const LIVE_TITLE = "REAL-TIME MEDIA MALFEASANCE WATCH";
const LIVE_SUB = "Re-checked every 15 minutes, 24/7";
function liveStrip(kind, extra) {
  return `<div class="live-line live-${kind}" role="status"><span class="live-dot" aria-hidden="true"></span><b class="live-flag" data-liveflag>LIVE</b> <span class="live-title"><b>${LIVE_TITLE}</b> — ${LIVE_SUB}</span> <span class="live-clock" data-liveclock></span>${extra ? `<span class="live-extra">${extra}</span>` : ""}</div>`;
}
function liveState() {
  const last = new Date(S.meta?.last_updated || 0).getTime(); const every = (CFG.CHECK_EVERY_MIN || 15) * 60e3;
  const age = Date.now() - last; return { last, next: last + every, age, stale: !last || age > (CFG.STALE_MIN || 45) * 60e3 };
}
const mmss = (ms) => { const t = Math.max(0, Math.ceil(ms / 1000)); return String(Math.floor(t / 60)).padStart(2, "0") + ":" + String(t % 60).padStart(2, "0"); };
function updateClock() {
  if (!S.meta?.last_updated) return; const L = liveState();
  const when = esc(fmtET(S.meta.last_updated));
  const clock = L.stale ? `Last checked: <b>${when}</b> • Update delayed (data is ${Math.round(L.age / 60e3)} min old; scheduled runs can lag)`
    : L.next > Date.now() ? `Last checked: <b>${when}</b> • Next check in ~<b>${mmss(L.next - Date.now())}</b>` : `Last checked: <b>${when}</b> • Next check due now`;
  document.querySelectorAll("[data-liveclock]").forEach(e => { e.innerHTML = clock; });
  document.querySelectorAll("[data-liveflag]").forEach(e => { e.textContent = L.stale ? "UPDATE DELAYED" : "LIVE"; });
  document.querySelectorAll(".live-line").forEach(e => e.classList.toggle("stale", L.stale));
}
function mountLive() { document.querySelectorAll(".live-slot").forEach(e => { e.innerHTML = liveStrip(e.dataset.kind); }); updateClock(); }
setInterval(updateClock, 1000);
const QUOTES = [
  ["We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness.", "Declaration of Independence, 1776"],
  ["Our liberty depends on the freedom of the press, and that cannot be limited without being lost.", "Thomas Jefferson, letter to James Currie, 1786"],
  ["These are the times that try men's souls.", "Thomas Paine, The American Crisis, 1776"],
  ["We mutually pledge to each other our Lives, our Fortunes and our sacred Honor.", "Declaration of Independence, 1776"],
  ["A republic, if you can keep it.", "Benjamin Franklin, 1787 (as recorded by James McHenry)"],
];
$("#quotes").innerHTML = QUOTES.map(([q, c]) => `<blockquote>"${esc(q)}"<cite>${esc(c)}</cite></blockquote>`).join("");
load(true).catch(err => { $("#app").innerHTML = `<p class="notice">Could not load data (${esc(err.message)}). If you opened index.html from disk, serve the folder: <code>python3 -m http.server</code>.</p>`; });
setInterval(() => {
  if ($("#modal").hidden) load(false).catch(() => {});
  else J0("matches.json", null).then(m => { if (m?.meta) { S.meta = m.meta; updateClock(); } });
}, CFG.REFRESH_MS || 60000);
window.__PT = { ctlOf, ownLine, S, accKey, emailBatches, mailParts, mediaList, accusedPanel }; /* read-only test hook */
})();
