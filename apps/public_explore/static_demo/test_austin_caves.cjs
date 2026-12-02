"use strict";

// austin_caves_data.js and austin_caves.js: data integrity, matching, the cards they build, and the real export.
// Run from apps/public_explore: node --test static_demo/test_austin_caves.cjs
// The export checks read the live site's data folder (TERRA_EXPORT, default ../terra-dec-stable-site/dist/client) and are skipped without it.
const {test} = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const zlib = require("node:zlib");
const caves = require("./austin_caves.js");
const data = caves.data;
const site = key => data.sites.find(s => s.key === key);

/* ---------- a just-enough DOM ---------- */
class Text {constructor(t) {this.text = t;} get textContent() {return this.text;}}
class Node {
  constructor(tag) {this.tagName = tag.toUpperCase(); this.children = []; this.dataset = {}; this.className = ""; this._text = "";}
  set textContent(v) {this._text = String(v); this.children = [];}
  get textContent() {return this._text + this.children.map(c => c.textContent).join("");}
  append(...items) {for (const i of items) this.children.push(typeof i === "string" ? new Text(i) : i);}
  setAttribute(k, v) {this[k] = v;}
  remove() {this.removed = true;}
  querySelector(sel) {return sel === "[data-austin-cave]" ? walk(this).find(n => n.dataset?.austinCave) || null : null;}
}
const doc = {createElement: tag => new Node(tag)};
const walk = (n, out = []) => {out.push(n); for (const c of n.children || []) walk(c, out); return out;};
const anchors = n => walk(n).filter(x => x.tagName === "A");
const rowOf = (card, term) => {
  const dl = walk(card).find(n => n.tagName === "DL"), at = dl.children.findIndex(n => n.tagName === "DT" && n.textContent === term);
  return at < 0 ? null : dl.children[at + 1];
};

/* ---------- the data ---------- */
test("every site is complete and distinct", () => {
  assert.match(data.checked, /^\d{4}-\d{2}-\d{2}$/);
  const keys = new Set(), ids = new Set(), summaries = new Set();
  for (const s of data.sites) {
    for (const f of ["key", "name", "names", "ids", "status", "summary", "managed", "sources"]) assert.ok(s[f], s.key + " lacks " + f);
    assert.ok(["closed", "unverified", "guided", "request"].includes(s.status.code), s.key);
    assert.ok(s.status.label && s.status.note, s.key);
    assert.ok(s.summary.length >= 80 && s.summary.length <= 330, s.key + " summary length " + s.summary.length);
    assert.ok(s.sources.length >= 2 && s.managed.name && s.managed.url, s.key);
    assert.ok(!keys.has(s.key) && !summaries.has(s.summary));
    keys.add(s.key);
    summaries.add(s.summary);
    for (const id of s.ids) {assert.ok(!ids.has(id), "id shared by two sites: " + id); ids.add(id);}
  }
  assert.deepEqual([...keys].sort(), ["airmens-cave", "backdoor-cave", "lost-oasis-cave", "whirlpool-cave"]);
});

test("no coordinates or location detail ship in the data or the module", () => {
  const json = JSON.stringify(data), code = fs.readFileSync(path.join(__dirname, "austin_caves.js"), "utf8");
  assert.doesNotMatch(json + code, /-?\d{1,3}\.\d{4,}/, "a decimal that could be a coordinate");
  assert.doesNotMatch(json, /\b(?:lat|lng|lon|latitude|longitude|coordinates?|geometry)\b|°/i);
  assert.doesNotMatch(code, /\b(?:\.lat|\.lng|\.lon|latLng|getBounds|setView|flyTo|circleMarker|L\.)\b/, "the module never reads or draws positions");
});

test("links are https, mailto or tel, on known hosts, and the request route is never repeated as an inquiry", () => {
  const hosts = new Set(["www.austintexas.gov", "services.austintexas.gov", "www.tcmacaves.org", "utgrotto.org", "commons.wikimedia.org",
    "creativecommons.org", "en.wikipedia.org", "www.wikidata.org"]);
  const mailHosts = new Set(["austintexas.gov", "gmail.com", "tcmacaves.org"]);
  for (const s of data.sites) {
    const links = [...(s.inquiries || []), ...(s.events || []), ...(s.documents || []), ...(s.request ? [s.request] : []),
      ...(s.photoPage ? [s.photoPage] : []), ...s.sources.map(x => ({href: x.url})), {href: s.managed.url}, ...(s.photo ? [{href: s.photo.license_url}] : [])];
    for (const l of links) {
      const url = new URL(l.href);
      assert.ok(["https:", "mailto:", "tel:"].includes(url.protocol), l.href);
      if (url.protocol === "https:") assert.ok(hosts.has(url.hostname), "unexpected host " + url.hostname);
      if (url.protocol === "mailto:") assert.ok(mailHosts.has(url.pathname.split("@")[1]), l.href);
      assert.equal(caves.safeHref(l.href), url.href);
    }
    if (s.request) {
      assert.match(s.request.href, /^mailto:/);
      for (const other of [...(s.inquiries || []), ...(s.events || []), ...(s.documents || [])]) assert.notEqual(other.href, s.request.href);
    } else assert.ok(s.requestNote, s.key + " must say there is no request route");
  }
});

test("a reusable photo is credited, or the site says why it has none", () => {
  const licenses = new Set(["CC BY 3.0", "CC BY-SA 4.0", "CC BY-SA 3.0", "CC BY 4.0", "CC0 1.0"]);
  for (const s of data.sites) {
    if (s.photo) {
      assert.ok(s.photo.file && s.photo.author && s.photo.caption && licenses.has(s.photo.license), s.key);
      assert.match(s.photo.license_url, /^https:\/\/creativecommons\.org\//);
      assert.ok(s.sources.some(x => decodeURIComponent(x.url) === "https://commons.wikimedia.org/wiki/File:" + s.photo.file.replace(/ /g, "_")),
        s.key + " must cite the Commons file page");
    } else assert.ok(s.photoPage || s.photoNote, s.key);
  }
  // A photo that does not show the cave says so in its caption.
  assert.match(site("lost-oasis-cave").photo.caption, /cave is not visible/);
  assert.match(site("airmens-cave").photo.caption, /before the 2012 gate/);
  // Own-photo pages are offered only where nothing was reusable.
  for (const s of data.sites) assert.ok(!(s.photo && s.photoPage), s.key);
});

test("status, request and inquiry facts match the sources read on the check date", () => {
  assert.equal(site("airmens-cave").status.code, "closed");
  assert.equal(site("airmens-cave").request.href, "mailto:cait.mccann@austintexas.gov?subject=Airmens%20Cave");
  assert.equal(site("backdoor-cave").request, null);
  assert.equal(site("backdoor-cave").status.code, "unverified");
  assert.match(site("backdoor-cave").summary, /non-permit cave that is not gated/);
  assert.match(site("whirlpool-cave").status.note, /2nd and 4th Wednesday at 6:30 pm/);
  assert.equal(site("whirlpool-cave").request.href.split("?")[0], "mailto:whirlpoolcavetrips@gmail.com");
  assert.equal(site("lost-oasis-cave").request.href.split("?")[0], "mailto:lostoasis@tcmacaves.org");
  assert.equal(site("airmens-cave").inquiries[0].href, "tel:+15129721660");
});

/* ---------- matching ---------- */
test("catalog ids match, merged duplicates included", () => {
  for (const [id, key] of [["wd:Q16002223", "airmens-cave"], ["osm:node/11411383297", "airmens-cave"], ["osm:node/5750365408", "backdoor-cave"],
    ["osm:node/7383242173", "whirlpool-cave"], ["wd:Q116396391", "lost-oasis-cave"], ["osm:node/14192358185", "lost-oasis-cave"]])
    assert.equal(caves.siteOf({layer: "catalog", id, name: "anything"})?.key, key, id);
  assert.equal(caves.siteOf({layer: "catalog", id: "osm:node/13032143124", name: "Good Friday"}), null);
});

test("names need an Austin signal: a cave elsewhere with the same name is not given Austin's rules", () => {
  const m = e => caves.siteOf(e)?.key ?? null;
  assert.equal(m({layer: "area", id: "a", name: "Whirlpool Cave (Travis County, TX)"}), "whirlpool-cave");
  assert.equal(m({layer: "area", id: "a", name: "Airman's Cave (Travis County, TX)"}), "airmens-cave");      // spelling variant
  assert.equal(m({layer: "area", id: "a", name: "Backdoor Cave planning area", text: "Barton Creek Wilderness Park, Austin"}), "backdoor-cave");
  assert.equal(m({layer: "place", id: "p", name: "Lost Oasis Cave", region: "Austin, Texas"}), "lost-oasis-cave");
  assert.equal(m({layer: "area", id: "a", name: "Whirlpool Cave", url: "https://www.tcmacaves.org/preserves/whirlpool/"}), "whirlpool-cave");
  assert.equal(m({layer: "area", id: "a", name: "Whirlpool Cave (Okanogan County, WA)"}), null);
  assert.equal(m({layer: "area", id: "a", name: "Backdoor Cave (Hays County, TX)"}), null);                   // Texas alone is not Austin
  assert.equal(m({layer: "place", id: "p", name: "Lost Oasis Cave", region: "Nevada"}), null);
  assert.equal(m({layer: "area", id: "a", name: "Whirlpool Falls (Travis County, TX)"}), null);
  assert.equal(m({layer: "catalog", id: "osm:node/13032198133", name: "Warton Whirlpool", region: "Austin, Texas"}), null);
  assert.equal(m({layer: "area", id: "wd:Q16002223", name: "Unrelated"}), null, "a catalog id means nothing on another layer");
  assert.equal(m(null), null);
});

test("safeHref refuses anything but https, mailto and tel", () => {
  for (const bad of ["javascript:alert(1)", "data:text/html,x", "http://insecure.example/", "//evil.example", "", "not a url", "#", "#/new", "#/catalog/",
    "#/catalog/a b", "#/catalog/x\"onclick=1"]) assert.equal(caves.safeHref(bad), "", bad);
  assert.equal(caves.safeHref("tel:+15129721660"), "tel:+15129721660");
  assert.equal(caves.safeHref("#/catalog/wd%3AQ16002223"), "#/catalog/wd%3AQ16002223", "the app's own detail routes");
});

/* ---------- the cards ---------- */
test("the detail card separates status, request, questions and events", () => {
  const card = caves.detailCard(doc, site("airmens-cave")), text = card.textContent;
  assert.equal(card.dataset.austinCave, "airmens-cave");
  assert.match(card.className, /ac-card-closed/);
  assert.match(text, /Closed to the public/);
  const request = rowOf(card, "Request access"), questions = rowOf(card, "Questions"), events = rowOf(card, "Events");
  assert.equal(anchors(request)[0].href, site("airmens-cave").request.href);
  assert.match(anchors(questions)[0].href, /^tel:/);
  assert.doesNotMatch(questions.textContent, /request/i, "a general inquiry is not worded as an access request");
  assert.match(anchors(events)[0].href, /wildlandevents/);
  assert.equal(rowOf(card, "Photos"), null, "a site with its own credited photo has no photo-page row");
  assert.ok(walk(card).some(n => n.tagName === "DETAILS"), "sources are listed");
  assert.match(text, /read 2026-12-01/);
});

test("a cave with no published request route says so and offers no email", () => {
  const card = caves.detailCard(doc, site("backdoor-cave"));
  assert.equal(rowOf(card, "Request access").textContent, "No access-request route is published for this cave.");
  assert.ok(!anchors(rowOf(card, "Request access")).length);
  assert.match(card.className, /ac-card-unverified/);
  assert.match(rowOf(card, "Photos").textContent, /No reusable or official photo/);
  assert.equal(card.textContent.includes("mailto"), false);
});

test("guided and by-request caves link the real request, forms and the photo page", () => {
  const w = caves.detailCard(doc, site("whirlpool-cave"));
  assert.match(anchors(rowOf(w, "Request access"))[0].href, /^mailto:whirlpoolcavetrips@gmail\.com/);
  assert.match(anchors(rowOf(w, "Forms"))[0].href, /tcma-release-form\.pdf$/);
  assert.equal(anchors(rowOf(w, "Photos"))[0].href, "https://www.tcmacaves.org/preserves/whirlpool/");
  assert.match(rowOf(w, "Photos").textContent, /no reuse license stated/);
  const l = caves.detailCard(doc, site("lost-oasis-cave"));
  assert.match(anchors(rowOf(l, "Request access"))[0].href, /^mailto:lostoasis@tcmacaves\.org/);
  assert.equal(rowOf(l, "Photos"), null);
});

test("external https links open safely; mailto and tel do not open windows", () => {
  for (const s of data.sites) for (const a of anchors(caves.detailCard(doc, s))) {
    if (a.href.startsWith("https:")) assert.deepEqual([a.target, a.rel], ["_blank", "noopener noreferrer"], a.href);
    else assert.equal(a.target, undefined, a.href);
  }
});

test("text from data is never parsed as markup, and an unsafe link degrades to plain text", () => {
  const hostile = {...site("whirlpool-cave"), summary: "<img src=x onerror=alert(1)> " + site("whirlpool-cave").summary,
    request: {label: "<b>go</b>", href: "javascript:alert(1)"}};
  const card = caves.detailCard(doc, hostile);
  assert.ok(card.textContent.includes("<img src=x onerror=alert(1)>"));
  assert.ok(!walk(card).some(n => n.tagName === "IMG" || n.tagName === "B"));
  assert.ok(!anchors(card).some(a => String(a.href).startsWith("javascript")));
  assert.equal(rowOf(card, "Request access").textContent, "<b>go</b>");
});

test("the popup card is compact: status, one sentence, and links", () => {
  const card = caves.compactCard(doc, site("airmens-cave"), "#/catalog/wd%3AQ16002223");
  assert.match(card.className, /austin-cave-compact/);
  assert.ok(card.children.length <= 3);
  assert.equal(card.children[1].textContent, "Two Bergstrom Air Force Base airmen dug open the entrance in March 1971, and a captain and local cavers mapped it that year.");
  assert.deepEqual(anchors(card).map(a => a.textContent), ["Request access", "Questions", "Details"]);
  const none = caves.compactCard(doc, site("backdoor-cave"), "");
  assert.deepEqual(anchors(none).map(a => a.textContent), ["Questions"]);
  assert.ok(card.textContent.length < 330);
});

test("the photo figure hotlinks Commons and carries author, license and file page", () => {
  const fig = caves.photoFigure(doc, site("airmens-cave"));
  const img = walk(fig).find(n => n.tagName === "IMG"), caption = walk(fig).find(n => n.tagName === "FIGCAPTION");
  assert.equal(img.src, "https://commons.wikimedia.org/wiki/Special:FilePath/Airman's%20cave%20-%20panoramio.jpg?width=960");
  assert.equal(img.referrerPolicy, "no-referrer");
  assert.match(caption.textContent, /goffster/);
  assert.deepEqual(anchors(caption).map(a => decodeURIComponent(a.href)), ["https://creativecommons.org/licenses/by/3.0/",
    "https://commons.wikimedia.org/wiki/File:Airman's_cave_-_panoramio.jpg"]);
  img.onerror();
  assert.ok(fig.removed, "a photo that fails to load drops its figure");
});

test("popup records: one card per Austin cave, none for others, never twice", () => {
  const container = new Node("div");
  const records = [
    {layer: "catalog", id: "wd:Q16002223", name: "Airmen's Cave", href: "#/catalog/wd%3AQ16002223"},
    {layer: "catalog", id: "osm:node/11411383297", name: "Airmen's Cave", href: "#/catalog/osm%3Anode%2F11411383297"},   // merged duplicate, same site
    {layer: "area", id: "x", name: "Whirlpool Cave (Okanogan County, WA)", href: "#/source/x"},
    {layer: "area", id: "y", name: "Whirlpool Cave (Travis County, TX)", href: "#/source/y"},
  ];
  caves.onPopup(doc, {detail: {container, records}});
  const keys = walk(container).filter(n => n.dataset?.austinCave).map(n => n.dataset.austinCave);
  assert.deepEqual(keys, ["airmens-cave", "whirlpool-cave"]);
  assert.deepEqual(anchors(container).filter(a => a.textContent === "Details").map(a => a.href), ["#/catalog/wd%3AQ16002223"],
    "only a catalog record gives the card a details link");
  caves.onPopup(doc, {detail: {container, records}});
  assert.equal(walk(container).filter(n => n.dataset?.austinCave).length, 2);
  caves.onPopup(doc, {detail: null});
  caves.onPopup(doc, {detail: {container: new Node("div"), records: "bad"}});
});

test("an existing photo of the same file gets the context note once; another photo is left alone", () => {
  const figure = (file, noted) => {
    const caption = new Node("figcaption"), link = {href: "https://commons.wikimedia.org/wiki/File:" + encodeURIComponent(file.replace(/ /g, "_"))};
    return Object.assign(new Node("figure"), {dataset: {}, querySelector: sel => sel.includes("a[href") ? link : caption, caption});
  };
  const own = figure("Airman's cave - panoramio.jpg"), other = figure("Something else.jpg");
  const panel = {querySelectorAll: () => [other, own]};
  assert.equal(caves.noteHeroPhoto(doc, panel, site("airmens-cave")), true);
  assert.equal(caves.noteHeroPhoto(doc, panel, site("airmens-cave")), true);
  assert.equal(own.caption.children.length, 1);
  assert.match(own.caption.children[0].textContent, /before the 2012 gate/);
  assert.equal(other.caption.children.length, 0);
  assert.equal(caves.noteHeroPhoto(doc, {querySelectorAll: () => [other]}, site("airmens-cave")), false, "no matching photo: the caller may draw its own");
  assert.equal(caves.noteHeroPhoto(doc, {querySelectorAll: () => []}, site("backdoor-cave")), true, "a site with no photo needs none");
});

/* ---------- the real export ---------- */
const exportDir = process.env.TERRA_EXPORT || path.resolve(__dirname, "../../../../terra-dec-stable-site/dist/client");
const dataDir = path.join(exportDir, "data");
const have = fs.existsSync(path.join(dataDir, "map-index.bin"));
const load = name => {
  const bytes = fs.readFileSync(path.join(dataDir, name + ".bin"));
  return JSON.parse((bytes[0] === 31 && bytes[1] === 139 ? zlib.gunzipSync(bytes) : bytes).toString("utf8"));
};
const bucket = id => { let c = 0; for (const ch of id) c = (c * 31 + ch.codePointAt(0)) & 63; return c; };

test("each site's catalog ids are real export records with the right name, source and place", {skip: !have && "no export"}, () => {
  const index = load("map-index"), s = index.strings;
  const shards = new Map(), present = new Map();
  for (const site of data.sites) {
    let found = 0;
    for (const id of site.ids) {
      const part = load("ids-" + bucket(id))[id];
      if (typeof part !== "number") continue;
      if (!shards.has(part)) shards.set(part, load("map-" + part));
      const row = shards.get(part).find(r => r[0] === id);
      assert.ok(row, id);
      assert.ok(site.names.some(n => caves.nameKey(n) === caves.nameKey(row[1])), id + " is named " + row[1] + ", not " + site.name);
      assert.equal(s.type[row[4]], "Cave");
      // Austin, not elsewhere: inside the city's rough bounds (checked here only; no coordinate is stored).
      assert.ok(row[2] > 30.1 && row[2] < 30.4 && row[3] > -98.0 && row[3] < -97.6, id + " is outside Austin");
      present.set(id, {name: row[1], source: s.source[row[7]], access: s.access[row[6]]});
      found++;
    }
    assert.ok(found >= 1, site.key + " has no record in the export");
  }
  // The export hides merged duplicates, so each merged pair appears once, under the surviving record.
  assert.deepEqual([...present.keys()].sort(), ["osm:node/5750365408", "osm:node/7383242173", "wd:Q116396391", "wd:Q16002223"]);
  assert.equal(present.get("wd:Q16002223").access, "Closed");
});

test("scanning every record of the export gives a card only to the Austin caves", {skip: !have && "no export"}, () => {
  const index = load("map-index"), s = index.strings, wanted = new Map(data.sites.flatMap(x => x.ids.map(id => [id, x.key])));
  let records = 0, sameName = 0, matched = [];
  for (let part = 0; part < index.bounds.length; part++) for (const r of load("map-" + part)) {
    records++;
    const entry = {layer: "catalog", id: r[0], name: r[1], region: [s.region[r[8]], s.country[r[9]]].join(" ")};
    const found = caves.siteOf(entry);
    if (data.sites.some(x => x.names.some(n => caves.nameKey(n) === caves.nameKey(r[1])))) sameName++;
    if (found) matched.push([r[0], found.key]);
  }
  assert.deepEqual(matched.sort(), [...wanted].filter(([id]) => !id.includes("11411383297") && !id.includes("14192358185")).sort());
  assert.ok(records > 250000, "scanned the whole catalog: " + records);
  console.log(`  scanned ${records} export records; ${sameName} share a name with an Austin cave; ${matched.length} matched`);
});
