"use strict";
// Compact access, contact and photo card for the Austin-area caves, added to the places the map already
// opens: the catalog, search-area and place detail panels, and the popup of a site dot (terra:site-popup).
// It only adds a block to what catalog.js, source_areas.js and app.js drew. It adds no marker, record or
// coordinate, so map density and circles are unchanged, and a missing script or data file leaves the plain panel.
// Records are matched by catalog id (merged duplicates included) or by name plus an Austin/Travis County
// signal, so a "Whirlpool Cave" elsewhere is never given Austin's access rules. Data: austin_caves_data.js.
(function (root) {
  const data = typeof module === "object" && module.exports ? require("./austin_caves_data.js") : root.TerraAustinCavesData;
  const COMMONS = "https://commons.wikimedia.org/wiki/",
    STYLE_ID = "austin-caves-style",
    STATUS_NOTE = "Status from the sources below, read " + (data ? data.checked : "") + ".";
  // The same fold as the map's search: accents and apostrophes drop out ("Airman's" reads "airmans").
  const fold = (v) => String(v || "").normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase()
    .replace(/['’‘`´ʼ]/g, "").replace(/[^\p{L}\p{N}]+/gu, " ").trim();
  // "Airmen's Cave (Travis County, TX)" and "... planning area" name the same site as "Airmen's Cave".
  const nameKey = (name) => fold(String(name || "").replace(/\s*\([^)]*\)\s*$/, "")
    .replace(/\s+(?:planning|approach|search|survey) area$/i, ""));
  const AUSTIN = /\b(?:austin|travis county|barton creek)\b/i, AUSTIN_HOSTS = /^https:\/\/(?:[a-z0-9-]+\.)*(?:tcmacaves\.org|austintexas\.gov)\//i;
  const index = { ids: new Map(), names: new Map() };
  for (const site of (data && data.sites) || []) {
    for (const id of site.ids) index.ids.set(id, site);
    for (const name of site.names) index.names.set(nameKey(name), site);
  }

  // The site a record belongs to, or null. entry: {layer, id, name, region, text, url}; only id and name are required.
  function siteOf(entry) {
    if (!entry) return null;
    const byId = index.ids.get(entry.id);
    if (byId && (!entry.layer || entry.layer === "catalog")) return byId;
    const site = index.names.get(nameKey(entry.name));
    if (!site) return null;
    const words = [entry.name, entry.region, entry.text].join(" ");
    return AUSTIN.test(words) || AUSTIN_HOSTS.test(entry.url || "") ? site : null;
  }
  function safeHref(value) {
    if (/^#\/(?:catalog|source|place)\/[^\s"'<>]+$/.test(value)) return value; // the app's own routes
    try {
      const u = new URL(value);
      return ["https:", "mailto:", "tel:"].includes(u.protocol) ? u.href : "";
    } catch {
      return "";
    }
  }
  const commonsUrl = (file) => COMMONS + "File:" + encodeURIComponent(file.replace(/ /g, "_"));
  const sameFile = (a, b) => fold(a) === fold(b);
  const firstSentence = (text) => text.split(/\.\s+(?=[A-Z])/)[0].replace(/\.?$/, ".");

  /* ---------- DOM builders (document is passed in so they can be tested without a browser) ---------- */
  function make(doc, tag, text, cls) {
    const node = doc.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }
  function anchor(doc, label, href) {
    const a = make(doc, "a", label), safe = safeHref(href);
    if (!safe) return make(doc, "span", label);
    a.href = safe;
    if (safe.startsWith("https:")) {  // mailto, tel and in-app routes stay in this window
      a.target = "_blank";
      a.rel = "noopener noreferrer";
    }
    return a;
  }
  function addLinks(doc, parent, links, separator = " · ") {
    links.forEach((l, i) => {
      if (i) parent.append(separator);
      parent.append(anchor(doc, l.label, l.href));
    });
  }
  // Request access, general questions and events are separate rows: a general inquiry is never presented as a way in.
  function rows(doc, site) {
    const list = make(doc, "dl", undefined, "ac-rows");
    const row = (term, build) => {
      const dd = make(doc, "dd");
      build(dd);
      list.append(make(doc, "dt", term), dd);
    };
    row("Request access", (dd) => {
      if (!site.request) return dd.append(site.requestNote || "No access-request route is published.");
      dd.append(anchor(doc, site.request.label, site.request.href));
      if (site.request.note) dd.append(" ", make(doc, "span", site.request.note, "ac-note"));
    });
    if (site.documents?.length) row("Forms", (dd) => addLinks(doc, dd, site.documents));
    if (site.inquiries?.length) row("Questions", (dd) => addLinks(doc, dd, site.inquiries, "; "));
    if (site.events?.length) row("Events", (dd) => addLinks(doc, dd, site.events, "; "));
    if (!site.photo && (site.photoPage || site.photoNote)) {
      row("Photos", (dd) => {
        if (!site.photoPage) return dd.append(site.photoNote);
        dd.append(anchor(doc, site.photoPage.label, site.photoPage.href));
        if (site.photoPage.note) dd.append(" ", make(doc, "span", site.photoPage.note, "ac-note"));
      });
    }
    return list;
  }
  function badge(doc, site) {
    const b = make(doc, "span", site.status.label, "ac-status ac-" + site.status.code);
    b.title = STATUS_NOTE;
    return b;
  }
  function detailCard(doc, site) {
    const card = make(doc, "section", undefined, "austin-cave ac-card-" + site.status.code);
    card.dataset.austinCave = site.key;
    card.setAttribute("aria-label", site.name + ": access and contact");
    const head = make(doc, "p", undefined, "ac-head");
    head.append(badge(doc, site), " ", make(doc, "span", site.status.note, "ac-note"));
    card.append(head, make(doc, "p", site.summary, "ac-summary"), rows(doc, site));
    const managed = make(doc, "p", "Managed by ", "meta");
    managed.append(anchor(doc, site.managed.name, site.managed.url), ". " + STATUS_NOTE);
    const sources = make(doc, "details", undefined, "ac-sources");
    const list = make(doc, "ul");
    for (const s of site.sources) {
      const li = make(doc, "li");
      li.append(anchor(doc, s.label, s.url));
      list.append(li);
    }
    sources.append(make(doc, "summary", "Sources"), list, make(doc, "p", data.disclaimer, "meta"));
    card.append(managed, sources);
    return card;
  }
  // One or two lines for a site dot's popup: status, the first sentence, and the links that matter.
  function compactCard(doc, site, detailHref) {
    const card = make(doc, "div", undefined, "austin-cave austin-cave-compact ac-card-" + site.status.code);
    card.dataset.austinCave = site.key;
    const head = make(doc, "p", undefined, "ac-head");
    head.append(badge(doc, site), " ", make(doc, "span", site.name, "meta"));
    const links = make(doc, "p", undefined, "meta");
    const parts = [];
    if (site.request) parts.push({ label: "Request access", href: site.request.href });
    if (site.inquiries?.length) parts.push({ label: "Questions", href: site.inquiries[0].href });
    if (detailHref) parts.push({ label: "Details", href: detailHref });
    addLinks(doc, links, parts);
    card.append(head, make(doc, "p", firstSentence(site.summary), "meta"));
    if (parts.length) card.append(links);
    return card;
  }
  function photoFigure(doc, site) {
    const p = site.photo, fig = make(doc, "figure", undefined, "hero austin-photo"), img = make(doc, "img");
    img.loading = "lazy";
    img.decoding = "async";
    img.referrerPolicy = "no-referrer";
    img.alt = site.name + ": " + p.caption;
    img.src = COMMONS + "Special:FilePath/" + encodeURIComponent(p.file) + "?width=960";
    img.onerror = () => fig.remove();
    const cap = make(doc, "figcaption");
    cap.append(p.caption + " Photo: " + p.author + " · ", anchor(doc, p.license, p.license_url), " · ",
      anchor(doc, "Wikimedia Commons", commonsUrl(p.file)));
    fig.append(img, cap);
    return fig;
  }

  /* ---------- the page ---------- */
  const CSS = ".austin-cave{margin:10px 0;padding:9px 11px;border:1px solid var(--line,#313a40);border-left-width:3px;border-radius:var(--radius,7px);" +
    "background:var(--panel,#1c2226);font-size:12.5px;line-height:1.45}.austin-cave p{margin:0 0 6px}" +
    ".austin-cave-compact{margin:8px 0 0;padding:6px 8px}.austin-cave-compact p{margin:0 0 3px}" +
    ".ac-card-closed{border-left-color:var(--red,#ec7063)}.ac-card-unverified{border-left-color:var(--amber,#e6aa3c)}" +
    ".ac-card-guided,.ac-card-request{border-left-color:var(--accent,#5cc4a6)}" +
    ".ac-status{font-weight:600}.ac-closed{color:var(--red,#ec7063)}.ac-unverified{color:var(--amber,#e6aa3c)}" +
    ".ac-guided,.ac-request{color:var(--accent-strong,#74d3b7)}.ac-note{color:var(--muted,#9ba7ae)}" +
    ".ac-rows{display:grid;grid-template-columns:max-content 1fr;gap:3px 10px;margin:0 0 6px}.ac-rows dt{color:var(--muted,#9ba7ae)}" +
    ".ac-rows dd{margin:0;min-width:0;overflow-wrap:anywhere}.ac-sources{font-size:12px}.ac-sources summary{cursor:pointer;color:var(--muted,#9ba7ae)}" +
    ".ac-sources ul{margin:4px 0;padding-left:18px}.austin-cave a{color:var(--accent-strong,#74d3b7)}" +
    "#detail figure.hero figcaption .ac-photo-note{display:block}";
  function addStyle(doc) {
    if (doc.getElementById(STYLE_ID)) return;
    const style = make(doc, "style", CSS);
    style.id = STYLE_ID;
    (doc.head || doc.documentElement).append(style);
  }

  // Credits and context for a Commons photo another script already drew. A photo that is not ours is left alone.
  function noteHeroPhoto(doc, panel, site) {
    if (!site.photo) return true;
    for (const fig of panel.querySelectorAll("figure.hero")) {
      const link = fig.querySelector('figcaption a[href*="/wiki/File:"]');
      if (!link) continue;
      let file = "";
      try {
        file = decodeURIComponent(link.href.split("/wiki/File:")[1] || "").replace(/_/g, " ");
      } catch {
        continue;
      }
      if (!sameFile(file, site.photo.file)) continue;
      if (!fig.dataset.austinNoted) fig.querySelector("figcaption").append(make(doc, "span", site.photo.caption, "ac-photo-note"));
      fig.dataset.austinNoted = "1";
      return true;
    }
    return false;
  }

  const wanted = (hash) => {
    const [, view, rest] = /^#\/(catalog|source|place)\/([^/?]+)/.exec(hash || "") || [];
    if (!view) return null;
    try {
      return { view, id: decodeURIComponent(rest) };
    } catch {
      return null;
    }
  };
  async function entryFor(route, panel) {
    const T = root.TerraApp, text = (sel) => panel.querySelector(sel)?.textContent || "";
    if (route.view === "catalog") return { layer: "catalog", id: route.id, name: text("h2"), region: text("p.muted") };
    if (route.view === "place") {
      let place = T?.places?.().find((p) => p.id === route.id);
      if (!place) place = (await (await root.fetch("/api/places/" + encodeURIComponent(route.id), { credentials: "same-origin" })).json()).place;
      return { layer: "place", id: route.id, name: place.name, region: place.region, text: place.description, url: place.source_url };
    }
    const res = await root.fetch("/api/evidence-sites/" + encodeURIComponent(route.id), { credentials: "same-origin" });
    const site = (await res.json()).site;
    return { layer: "area", id: route.id, name: site.name, text: [site.summary, ...(site.sources || []).map((s) => s.title)].join(" "),
      url: (site.sources || []).map((s) => s.url).find((u) => AUSTIN_HOSTS.test(u)) || "" };
  }
  const found = new Map(); // route hash -> Promise of the site (or null)
  function scan(doc, panel) {
    const route = wanted(root.location.hash);
    if (!route || panel.hidden || panel.querySelector(".austin-pin-card")) return;
    const hash = root.location.hash;
    // Wait for the owning module to draw its heading (it clears the panel first); a "not found" panel gets nothing.
    if (!panel.querySelector("h2") || panel.querySelector(".missing")) return;
    let pending = found.get(hash);
    if (!pending) {
      pending = entryFor(route, panel).then(siteOf).catch(() => null);
      found.set(hash, pending);
      if (found.size > 20) found.delete(found.keys().next().value);
    }
    pending.then((site) => {
      if (!site || root.location.hash !== hash || panel.querySelector(".austin-pin-card")) return;
      let card = panel.querySelector("[data-austin-cave]");
      if (!card) {
        const anchorNode = [...panel.children].find((c) => c.tagName === "P" && c.classList.contains("muted"));
        if (!anchorNode) return;
        let after = anchorNode;
        while (after.nextElementSibling?.tagName === "P" && after.nextElementSibling.classList.contains("muted")) after = after.nextElementSibling;
        after.after((card = detailCard(doc, site)));
      }
      if (!noteHeroPhoto(doc, panel, site) && !panel.querySelector(".austin-photo") && !panel.querySelector("figure.hero")) card.after(photoFigure(doc, site));
    });
  }
  // A site dot's popup lists its records; add one compact card per Austin cave among them.
  function onPopup(doc, event) {
    const { container, records } = event.detail || {};
    if (!container || !Array.isArray(records) || container.querySelector?.("[data-austin-cave]")) return;
    const seen = new Map();
    for (const record of records) {
      const site = siteOf(record);
      if (site && !seen.has(site.key)) seen.set(site.key, { site, href: record.layer === "catalog" ? record.href : "" });
    }
    for (const { site, href } of seen.values()) container.append(compactCard(doc, site, href));
  }
  function start() {
    const doc = root.document, panel = doc && doc.getElementById && doc.getElementById("detail");
    if (!data || !panel) return;
    addStyle(doc);
    new root.MutationObserver(() => scan(doc, panel)).observe(panel, { childList: true });
    doc.addEventListener("terra:site-popup", (event) => onPopup(doc, event));
    scan(doc, panel);
  }

  const api = { data, nameKey, siteOf, safeHref, detailCard, compactCard, photoFigure, noteHeroPhoto, onPopup, start };
  if (typeof module === "object" && module.exports) module.exports = api;
  else {
    root.TerraAustinCaves = api;
    if (root.document?.readyState === "loading") root.document.addEventListener("DOMContentLoaded", start);
    else start();
  }
})(typeof window === "object" ? window : globalThis);
