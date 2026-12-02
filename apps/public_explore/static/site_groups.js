"use strict";
// One map symbol per physical site. Catalog records, curated places and survey
// areas that name the same site and sit close together are drawn as one circle;
// opening it lists every record with its own source, access and deep link.
// Different names never merge; unnamed records merge only when they coincide.
(function (root) {
  const NAMED_LINK_M = 600, // same name, separate entrances or a shifted source coordinate
    AREA_LINK_M = 750, // beyond the radius: planning areas often center on a trailhead or visitor site
    AREA_LINK_MAX_M = 2000,
    UNNAMED_LINK_M = 15, // generic labels such as "Cave" only when the points overlap
    CELL = 0.02, // spatial index cell in degrees latitude (~2.2 km), wider than any link
    JOIN_ZOOM = 9; // below this, survey areas and catalog records draw as count clusters
  // Words that do not identify a site by themselves.
  const GENERIC = new Set(("cave cavern grotto mine adit shaft tunnel lava tube storm drain catacomb heritage site other " +
    "sinkhole sink pit hole entrance prospect quarry unnamed unknown no name of the and").split(" "));
  const LAYER_ORDER = { place: 0, catalog: 1, area: 2 };

  const keys = new Map();
  function siteKey(name) {
    const raw = String(name || "");
    let key = keys.get(raw);
    if (key === undefined) {
      if (keys.size > 50000) keys.clear();
      keys.set(raw, (key = computeKey(raw)));
    }
    return key;
  }
  function computeKey(name) {
    let s = String(name || "").normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase()
      .replace(/['’‘`´ʼ]/g, "") // "Pluto’s" and "Plutos" read the same
      .replace(/&/g, " and ")
      .replace(/[^\p{L}\p{N}]+/gu, " ");
    s = (" " + s + " ")
      // Entrance designators name a part of one site, not a different site.
      .replace(/ (?:entrance|entry|portal|opening|mouth)s?(?: no)?(?: (?:\d+|[a-z]|[ivx]+))?(?= )/g, " ")
      // Terra survey-area names end in a planning suffix.
      .replace(/ (?:planning|approach|search|survey) area $/, " ")
      .replace(/^ the /, " ");
    const words = s.trim().split(/\s+/).filter(Boolean)
      .map((w) => (w.length > 3 && w.endsWith("s") && !w.endsWith("ss") ? w.slice(0, -1) : w));
    return words.every((w) => GENERIC.has(w)) ? "" : words.join(" ");
  }

  function meters(a, b) {
    const rad = Math.PI / 180,
      dLat = (b.lat - a.lat) * rad,
      dLng = (b.lng - a.lng) * rad,
      h = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * rad) * Math.cos(b.lat * rad) * Math.sin(dLng / 2) ** 2;
    return 2 * 6371008.8 * Math.asin(Math.min(1, Math.sqrt(h)));
  }

  function linkDistance(a, b) {
    const reach = Math.max(a.radius_m || 0, b.radius_m || 0);
    return reach ? Math.min(AREA_LINK_MAX_M, Math.max(NAMED_LINK_M, reach + AREA_LINK_M)) : NAMED_LINK_M;
  }

  // Whether two records could belong to one site (before the ambiguity rule below).
  function mayLink(a, b) {
    const ka = siteKey(a.name), kb = siteKey(b.name);
    if (ka && kb) return ka === kb && meters(a, b) <= linkDistance(a, b);
    return (a.type || "") === (b.type || "") && meters(a, b) <= UNNAMED_LINK_M;
  }

  const uid = (e) => (e.layer || "") + "\u0000" + e.id;
  const finite = (e) => Number.isFinite(e.lat) && Number.isFinite(e.lng);

  // Grid over records so neighbors are found without scanning every source.
  function spatialIndex(entries) {
    const cells = new Map(),
      scale = (y) => Math.max(0.05, Math.cos((y + 0.5) * CELL * Math.PI / 180)),
      key = (y, lng) => y + "," + Math.floor(lng * scale(y) / CELL);
    for (const e of entries) {
      if (!finite(e)) continue;
      const k = key(Math.floor(e.lat / CELL), e.lng);
      if (!cells.has(k)) cells.set(k, []);
      cells.get(k).push(e);
    }
    return {
      size: entries.length,
      near(p) {
        const out = [], y0 = Math.floor(p.lat / CELL);
        for (let y = y0 - 1; y <= y0 + 1; y++) {
          const x0 = Math.floor(p.lng * scale(y) / CELL);
          for (let x = x0 - 1; x <= x0 + 1; x++) {
            const list = cells.get(y + "," + x);
            if (list) out.push(...list);
          }
        }
        return out;
      },
    };
  }

  // Seeds plus every indexed record reachable through possible links.
  function expand(seeds, near, limit = 500) {
    const found = new Map(), queue = [];
    const add = (e) => {
      if (found.has(uid(e))) return;
      found.set(uid(e), e);
      queue.push(e);
    };
    seeds.filter(finite).forEach(add);
    while (queue.length && found.size < limit) {
      const e = queue.pop();
      for (const n of near(e)) if (!found.has(uid(n)) && mayLink(e, n)) add(n);
    }
    return [...found.values()];
  }

  // Returns arrays of entries; singletons stay alone. Entries need name, lat, lng;
  // optional type and radius_m (survey areas).
  function groupSites(entries) {
    const items = entries.filter(finite),
      parent = items.map((_, i) => i),
      find = (i) => (parent[i] === i ? i : (parent[i] = find(parent[i]))),
      join = (i, j) => { parent[find(i)] = find(j); };
    const keys = items.map((e) => siteKey(e.name)),
      byKey = new Map(),
      cells = new Map(),
      cell = (e) => [Math.floor(e.lat / 0.0002), Math.floor(e.lng / 0.0003)],
      around = (e, visit) => {
        const [y, x] = cell(e);
        for (let dy = -1; dy <= 1; dy++)
          for (let dx = -1; dx <= 1; dx++)
            for (const j of cells.get(y + dy + "," + (x + dx)) || []) visit(j);
      },
      close = (i, j) => (items[i].type || "") === (items[j].type || "") && meters(items[i], items[j]) <= UNNAMED_LINK_M;
    items.forEach((e, i) => {
      if (keys[i]) {
        if (!byKey.has(keys[i])) byKey.set(keys[i], []);
        byKey.get(keys[i]).push(i);
      }
      const [y, x] = cell(e), k = y + "," + x;
      if (!cells.has(k)) cells.set(k, []);
      cells.get(k).push(i);
    });
    for (const list of byKey.values())
      for (let a = 0; a < list.length; a++)
        for (let b = a + 1; b < list.length; b++) {
          const i = list[a], j = list[b];
          if (meters(items[i], items[j]) <= linkDistance(items[i], items[j])) join(i, j);
        }
    // Unnamed records: same broad type and overlapping points only. They first join
    // each other, then attach to a named site only when exactly one is in reach, so
    // a generic "Cave" node never chains two differently named caves together.
    const unnamed = items.map((_, i) => i).filter((i) => !keys[i]);
    for (const i of unnamed) around(items[i], (j) => { if (j > i && !keys[j] && close(i, j)) join(i, j); });
    const named = new Map(); // unnamed component -> set of named roots in reach
    for (const i of unnamed) {
      const c = find(i);
      if (!named.has(c)) named.set(c, new Set());
      around(items[i], (j) => { if (keys[j] && close(i, j)) named.get(c).add(find(j)); });
    }
    for (const [c, roots] of named) if (roots.size === 1) join(c, [...roots][0]);
    const groups = new Map();
    items.forEach((e, i) => {
      const r = find(i);
      if (!groups.has(r)) groups.set(r, []);
      groups.get(r).push(e);
    });
    return [...groups.values()].map(order);
  }

  function order(group) {
    return group.slice().sort((a, b) =>
      (LAYER_ORDER[a.layer] ?? 3) - (LAYER_ORDER[b.layer] ?? 3) || Boolean(siteKey(b.name)) - Boolean(siteKey(a.name)));
  }

  // Display name and symbol position for a group: precise points before area centers.
  function summary(group) {
    const named = group.find((e) => e.layer !== "area" && siteKey(e.name)) || group.find((e) => siteKey(e.name)) || group[0];
    const points = group.filter((e) => e.layer !== "area");
    const use = points.length ? points : group;
    return {
      name: named.layer === "area" ? String(named.name).replace(/\s+(?:planning|approach|search|survey) area$/i, "") : named.name,
      lat: use.reduce((s, e) => s + e.lat, 0) / use.length,
      lng: use.reduce((s, e) => s + e.lng, 0) / use.length,
    };
  }

  // Search text for places and survey areas: accents and apostrophes drop out
  // ("Pluto’s" reads "Plutos") and a trailing plural s is optional.
  function searchWords(value) {
    return String(value || "").normalize("NFKD").replace(/\p{M}/gu, "").toLowerCase()
      .replace(/['’‘`´ʼ]/g, "").match(/[\p{L}\p{N}]+/gu) || [];
  }
  function wordMatches(word, token) {
    return token.startsWith(word) || (word.length > 3 && word.endsWith("s") && token === word.slice(0, -1));
  }
  function textMatches(query, ...texts) {
    const words = searchWords(query);
    if (!words.length) return true;
    const tokens = searchWords(texts.join(" "));
    return tokens.join(" ").includes(words.join(" ")) || words.every((w) => tokens.some((t) => wordMatches(w, t)));
  }

  // Map coordinator: each layer publishes its visible single records with a draw()
  // callback; overlapping same-site records are drawn once here instead. Layers
  // may also provide context: every loaded record that passes the current
  // filters, so a site keeps its members when one is just off screen.
  function createSiteLayer({ map, L, el, style }) {
    const layer = L.layerGroup().addTo(map),
      published = new Map(),
      context = new Map(),
      claims = new Map(),
      watchers = new Set(),
      claimWatchers = new Set(),
      drawn = [];
    let groups = [],
      shownIndex = spatialIndex([]),
      shownIds = new Set(),
      contextIndex = null;
    const contextNear = (p) => {
      if (!contextIndex) contextIndex = spatialIndex([...context.values()].flat());
      return contextIndex.near(p).filter((e) => !shownIds.has(uid(e)));
    };
    const near = (p) => shownIndex.near(p).concat(contextNear(p));
    const notify = (set) => { for (const fn of [...set]) fn(); };
    // The full site of the given records: shown and context records in reach.
    function groupOf(seeds) {
      const ids = new Set(seeds.map(uid));
      return order(groupSites(expand(seeds, near)).filter((g) => g.some((e) => ids.has(uid(e)))).flat());
    }
    function links(entries, prefix) {
      const p = el("p", prefix, "meta");
      entries.forEach((e, i) => {
        const a = el("a", e.layer === "catalog" ? e.label || e.name : e.layer === "area" ? "Survey area" : "Terra place");
        a.href = e.href;
        a.title = e.name;
        if (i) p.append(", ");
        p.append(a);
      });
      return p;
    }
    function popup(group, info) {
      const box = el("div", undefined, "site-group-popup");
      box.append(el("strong", info.name), el("p", `${group.length} records at this site`, "meta"));
      const list = el("ul");
      for (const e of group) {
        const row = el("li"),
          a = el("a", e.name);
        a.href = e.href;
        a.onclick = () => map.closePopup?.();
        row.append(a, el("span", " · " + [e.label, e.access && e.access !== "Unknown" ? e.access : ""].filter(Boolean).join(" · "), "meta"));
        if (e.url) {
          const src = el("a", "source");
          src.href = e.url;
          src.target = "_blank";
          src.rel = "noopener noreferrer";
          row.append(el("span", " · ", "meta"), src);
        }
        list.append(row);
      }
      box.append(list);
      return box;
    }
    function redraw() {
      for (const [target, obj] of drawn.splice(0)) target?.removeLayer?.(obj);
      layer.clearLayers();
      const shown = [...published.values()].flat();
      shownIndex = spatialIndex(shown);
      shownIds = new Set(shown.map(uid));
      // Close in, records just off screen still join their site's symbol.
      const close = !(map.getZoom?.() < JOIN_ZOOM);
      const candidates = close && context.size ? expand(shown, contextNear, shown.length + 500) : shown;
      groups = groupSites(candidates).filter((g) => g.some((e) => shownIds.has(uid(e))));
      for (const group of groups) {
        if (group.length === 1) {
          const out = group[0].draw?.();
          for (const obj of [].concat(out || [])) drawn.push([group[0].target, obj]);
          continue;
        }
        const info = summary(group);
        L.circleMarker([info.lat, info.lng], { ...style, radius: 7, color: "#e6ebee", weight: 2, bubblingMouseEvents: false })
          .bindTooltip(el("span", `${info.name} · ${group.length} records`), { direction: "top", offset: [0, -6] })
          .bindPopup(popup(group, info), { maxHeight: 280 })
          .addTo(layer);
      }
      notify(watchers);
    }
    return {
      publish(key, entries) {
        if (!entries?.length && !published.get(key)?.length) return;
        published.set(key, entries || []);
        redraw();
      },
      // Records that may join a site without being drawn (all loaded, filtered, not clipped).
      context(key, entries) {
        if (!entries?.length && !context.get(key)?.length) return;
        context.set(key, entries || []);
        contextIndex = null;
        redraw();
      },
      groups: () => groups,
      groupSites,
      groupOf,
      links,
      // Other records that belong with this one (for detail panels and lists).
      related(entry) {
        const id = uid(entry);
        return groupOf([entry]).filter((e) => uid(e) !== id);
      },
      // Re-run fn whenever shown or context records change; returns a stop function.
      watch(fn) {
        watchers.add(fn);
        return () => watchers.delete(fn);
      },
      // Result lists claim the records their cards already present, so a site gets
      // one card. Lists skip records claimed by the owners they rank below.
      claim(owner, entries) {
        const next = new Set(entries.map(uid)), prev = claims.get(owner) || new Set();
        if (next.size === prev.size && [...next].every((u) => prev.has(u))) return;
        claims.set(owner, next);
        notify(claimWatchers);
      },
      claimed(entry, owners) {
        return owners.some((owner) => claims.get(owner)?.has(uid(entry)));
      },
      onClaims(fn) {
        claimWatchers.add(fn);
        return () => claimWatchers.delete(fn);
      },
    };
  }

  const api = { siteKey, meters, groupSites, summary, createSiteLayer, textMatches, searchWords, wordMatches, spatialIndex, expand };
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.TerraSiteGroups = api;
})(typeof window === "object" ? window : globalThis);
