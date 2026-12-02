"use strict";

// Site circles drawn with real Leaflet 1.9.4 layers on the live Pluto's Cave records:
// one ground-sized circle per site, separately named records inside it drawn by
// that circle, stable geometry when the view clips records, no extra detail marker.
const {test} = require("node:test");
const assert = require("node:assert/strict");
const {readFileSync} = require("node:fs");
const {join} = require("node:path");
const vm = require("node:vm");
const G = require("./static/site_groups.js");

function leaflet() {
  const document = {documentElement: {style: {}}, createElement: () => ({style: {}}), createElementNS: () => ({}),
    addEventListener() {}, removeEventListener() {}};
  const window = {document, navigator: {userAgent: "node", platform: "node"}, addEventListener() {}, removeEventListener() {},
    devicePixelRatio: 1};
  window.window = window;
  const context = {window, document, navigator: window.navigator};
  vm.runInNewContext(readFileSync(join(__dirname, "static/vendor/leaflet/leaflet.js"), "utf8"), context);
  return context.window.L;
}
const L = leaflet();

// Live records (catalog ids and coordinates from the 2026-12-01 hosted capture).
const OSM_IDS = ["osm:node/410405044", "osm:node/410405047", "osm:node/410405051", "osm:node/410405054"];
const OSM_AT = [[41.568013, -122.282646], [41.567477, -122.282609], [41.56844, -122.283331], [41.569397, -122.284915]];
const CATALOG = [
  ...OSM_AT.map(([lat, lng], i) => ({id: OSM_IDS[i], name: "Pluto's Cave", lat, lng, type: "Cave", kind: "cave entrance",
    source: "osm", source_url: "https://www.openstreetmap.org/node/" + OSM_IDS[i].split("/")[1]})),
  {id: "usmin:58997", name: "Pluto Cave", lat: 41.567675, lng: -122.284097, type: "Mine", kind: "adit", source: "usmin",
    source_url: "https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/USGS_TopoMineSymbols_Consolidated/FeatureServer/1/58997"},
  // A distinct named feature inside the Pluto's footprint (fixture id).
  {id: "osm:node/hotlum", name: "Hotlum Sky Light", lat: 41.569082, lng: -122.284599, type: "Cave", kind: "cave entrance",
    source: "osm", source_url: "https://www.openstreetmap.org/node/hotlum"},
].map(i => ({access: "Unknown", place_id: null, region: "California, US", ...i}));
// Forest Service planning area: center ~420 m from the entrances, wide search radius.
const AREA = {layer: "area", id: "59213aec818a816fa708b07b", name: "Pluto’s Cave planning area", lat: 41.57073, lng: -122.27917,
  radius_m: 1000, type: "Lava tube", label: "Survey area · 1 km radius", href: "#/source/59213aec818a816fa708b07b"};
const entry = i => ({layer: "catalog", id: i.id, name: i.name, lat: i.lat, lng: i.lng, type: i.type,
  label: i.source.toUpperCase() + " · " + i.kind, href: "#/catalog/" + encodeURIComponent(i.id), url: i.source_url});
const PLUTO = CATALOG.filter(i => i.name !== "Hotlum Sky Light");
const HOTLUM = CATALOG.find(i => i.name === "Hotlum Sky Light");

class Element {
  constructor(tag, text = "", cls = "") { Object.assign(this, {tagName: tag, textContent: text, className: cls, children: []}); }
  append(...children) { this.children.push(...children); }
  replaceChildren(...children) { this.children = children; }
  setAttribute() {}
}
const el = (tag, text, cls) => new Element(tag, text, cls);
const walk = node => [node, ...(node?.children || []).flatMap(walk)];
const text = node => walk(node).map(n => (typeof n === "string" ? n : n.textContent || "")).join(" ");

// Enough of L.Map for real paths: projection, pixel origin, bounds, add/remove.
function fakeMap({zoom, center, size = [390, 700]}) {
  const crs = L.CRS.EPSG3857, layers = new Set(), view = L.point(size);
  const renderer = {options: {tolerance: 0}, _initPath() {}, _addPath() {}, _removePath() {}, _updateCircle() {},
    _updateStyle(layer) { layer.styled = (layer.styled || 0) + 1; }};
  const map = {
    options: {crs}, _zoom: zoom, _center: L.latLng(center),
    getZoom: () => map._zoom,
    project: (ll, z = map._zoom) => crs.latLngToPoint(L.latLng(ll), z),
    unproject: (p, z = map._zoom) => crs.pointToLatLng(L.point(p), z),
    getPixelOrigin: () => map.project(map._center).subtract(view.divideBy(2)).round(),
    latLngToLayerPoint: ll => map.project(ll).subtract(map.getPixelOrigin()),
    getBounds() {
      const o = map.getPixelOrigin();
      return L.latLngBounds(map.unproject(o), map.unproject(o.add(view)));
    },
    getRenderer: () => renderer,
    addLayer(layer) {
      if (layers.has(layer)) return map;
      layers.add(layer);
      layer._map = map;
      layer.beforeAdd?.(map);
      layer.onAdd(map);
      return map;
    },
    removeLayer(layer) {
      if (layers.delete(layer)) layer.onRemove(map);
      return map;
    },
    hasLayer: layer => layers.has(layer),
    paths: () => [...layers].filter(l => l instanceof L.Path),
    setView(c, z) {
      map._center = L.latLng(c);
      map._zoom = z;
      for (const l of map.paths()) l._reset();
    },
    on() {}, off() {}, flyTo() {}, panTo() {}, closePopup() {},
  };
  return map;
}
const circlesOf = map => map.paths().filter(l => l instanceof L.Circle);
const geometry = c => ({lat: c.getLatLng().lat, lng: c.getLatLng().lng, radius: c.getRadius()});

test("the Pluto's site circle covers its point positions, not the planning area's search radius", () => {
  const groups = G.groupSites([...CATALOG.map(entry), AREA]);
  const pluto = groups.find(g => g.some(e => e.id === OSM_IDS[0]));
  assert.deepEqual(pluto.map(e => e.id).sort(), [...OSM_IDS, "59213aec818a816fa708b07b", "usmin:58997"].sort());
  assert.equal(groups.find(g => g.some(e => e.id === HOTLUM.id)).length, 1, "Hotlum Sky Light is not an alias of Pluto's Cave");
  const area = G.footprint(pluto);
  for (const i of PLUTO) assert.ok(G.meters(area, i) < area.radius_m, i.id + " inside");
  assert.ok(G.meters(area, HOTLUM) < area.radius_m, "Hotlum lies inside the footprint");
  assert.ok(area.radius_m > 120 && area.radius_m < 200, "point spread plus a margin: " + area.radius_m);
  assert.ok(G.meters(area, AREA) > area.radius_m, "planning-area center and radius stay out of the footprint");
  // A lone record still gets the minimum ground size.
  assert.equal(G.footprint([entry(PLUTO[0]), {...AREA, lat: PLUTO[0].lat, lng: PLUTO[0].lng}]).radius_m, 25);
});

test("one real L.Circle draws the site and Hotlum; popup keeps Hotlum separately named and linked", () => {
  const map = fakeMap({zoom: 15, center: [41.5684, -122.2837]});
  const sites = G.createSiteLayer({map, L, el, style: {radius: 5, color: "#123b32", weight: 1.5, fillColor: "#60c9aa", fillOpacity: 1}});
  const own = [];
  const drawn = i => ({...entry(i), target: null, draw: () => own.push(i.id)});
  sites.publish("catalog", CATALOG.map(drawn));
  sites.publish("area", [AREA]);
  assert.deepEqual(own, [], "no record draws its own dot, Hotlum included");
  const [circle, ...extra] = map.paths();
  assert.equal(extra.length, 0, "exactly one path on the map");
  assert.ok(circle instanceof L.Circle);
  assert.ok(circle.getRadius() < 200, "the 1 km planning radius is not drawn");
  assert.match(circle.getTooltip()._content.textContent, /Pluto's Cave · 6 records · 1 nearby/);
  const popup = circle.getPopup()._content;
  const links = walk(popup).filter(n => n.tagName === "a").map(a => a.href);
  for (const i of CATALOG) {
    assert.ok(links.includes("#/catalog/" + encodeURIComponent(i.id)), i.id);
    assert.ok(links.includes(i.source_url), i.source_url);
  }
  assert.ok(links.includes(AREA.href));
  const lists = walk(popup).filter(n => n.tagName === "ul");
  assert.equal(lists.length, 2);
  assert.ok(!text(lists[0]).includes("Hotlum"), "not listed as a record of this site");
  assert.match(text(lists[1]), /Hotlum Sky Light/);
  assert.match(text(popup), /6 records at this site.*Nearby, recorded separately/s);
  assert.ok(sites.covers(entry(HOTLUM)) && sites.covers(entry(PLUTO[2])) && sites.covers(AREA));
  // Hotlum keeps its own search card and detail: it is not claimed or related.
  assert.deepEqual(sites.related(entry(HOTLUM)), []);
  // Filtering Pluto's records out leaves Hotlum drawing its own symbol again.
  sites.publish("area", []);
  sites.publish("catalog", [drawn(HOTLUM)]);
  assert.deepEqual(own, [HOTLUM.id]);
  assert.equal(circlesOf(map).length, 0);
});

test("a separately grouped site inside the footprint is not absorbed", () => {
  const map = fakeMap({zoom: 16, center: [41.5684, -122.2837]});
  const sites = G.createSiteLayer({map, L, el, style: {}});
  const own = [];
  const other = [{...HOTLUM}, {...HOTLUM, id: "osm:node/hotlum-2", lat: HOTLUM.lat + 0.0001}]
    .map(i => ({...entry(i), draw: () => own.push(i.id)}));
  sites.publish("catalog", [...PLUTO.map(entry), ...other]);
  assert.equal(circlesOf(map).length, 2, "two systems, two circles");
  assert.deepEqual(own, []);
});

test("the circle stays visible and clickable when zoomed out and scales with the ground when zoomed in", () => {
  const map = fakeMap({zoom: 9, center: [41.5684, -122.2837]});
  const sites = G.createSiteLayer({map, L, el, style: {fillColor: "#60c9aa", fillOpacity: 1}});
  sites.publish("catalog", PLUTO.map(entry));
  const [circle] = circlesOf(map);
  assert.equal(circle._radius, 7, "never smaller than the old 7 px dot");
  assert.equal(circle.options.fillOpacity, 1, "solid while it is a dot");
  assert.ok(circle._pxBounds.getSize().x >= 14, "hit area matches the drawn size");
  const px = {};
  for (const z of [14, 15, 16, 17, 18]) {
    map.setView([41.5684, -122.2837], z);
    px[z] = circle._radius;
  }
  assert.ok(px[14] > 7 && Math.abs(px[18] / px[14] - 16) < 0.05, JSON.stringify(px));
  assert.equal(circle.options.fillOpacity, 0.25, "light fill once it covers ground");
});

// catalog.js wired to real Leaflet, a phone-sized view and a bbox-honoring API.
async function catalogAt(zoom, center, hash) {
  const map = fakeMap({zoom, center});
  const ids = ["search", "type", "access", "catalog-list", "catalog-toggle", "layer-info", "detail", "catalog-sources"];
  const elements = Object.fromEntries(ids.map(id => [id, Object.assign(new Element("div"), {value: "", hidden: false,
    addEventListener() {}})]));
  elements["catalog-toggle"].checked = true;
  const sites = G.createSiteLayer({map, L, el, style: {fillOpacity: 1}});
  const requests = [];
  const api = path => {
    if (path.startsWith("/catalog?")) {
      const bbox = new URLSearchParams(path.slice(9)).get("bbox").split(",").map(Number);
      requests.push(bbox);
      const items = CATALOG.filter(i => i.lng >= bbox[0] && i.lat >= bbox[1] && i.lng <= bbox[2] && i.lat <= bbox[3]);
      return {items, total: items.length, zoom};
    }
    const id = decodeURIComponent(path.split("/")[2]);
    return {record: {...CATALOG.find(i => i.id === id), country: "US", license: "ODbL", attribution: "OSM", rules: "", extra: {}}};
  };
  const T = {map, el, sites, mapPoint: {}, mapCluster: {}, places: () => [], view: () => hash.split("/")[1] || "",
    hasMapFilter: () => false, btn: label => new Element("button", label), guard: fn => fn(), message() {},
    link: (label, url) => Object.assign(new Element("a", label), {href: url}), api: async p => api(p),
    viewContext: () => () => true, backHash: () => "/", hostedWorkspace: true, privateFilesButton: () => new Element("button")};
  const context = {window: {TerraApp: T}, L, document: {getElementById: id => elements[id], title: "", createTextNode: v => v},
    location: {get hash() { return hash; }, set hash(v) { hash = v; }}, localStorage: {getItem: () => null, setItem() {}},
    fetch: async path => ({ok: true, json: async () => api(path.slice(4))}),
    URLSearchParams, AbortController, setTimeout, clearTimeout, requestAnimationFrame: fn => fn(), URL, console};
  vm.runInNewContext(readFileSync(join(__dirname, "static/catalog.js"), "utf8"), context);
  const catalog = context.window.TerraCatalog;
  catalog.route(T.view());
  await new Promise(resolve => setTimeout(resolve, 20));
  if (hash.startsWith("#/catalog/")) await catalog.showDetail(hash.split("/")[2]);
  return {map, sites, requests, elements};
}

test("detail route at zoom 14-18: one stable circle, no raw dot or ring, even with entrances off screen", async () => {
  // Centered on the first entrance, as the deep link flies there; at 17-18 the
  // phone view clips the other entrances.
  const at = OSM_AT[0], shapes = [];
  for (const zoom of [14, 15, 16, 17, 18]) {
    const f = await catalogAt(zoom, at, "#/catalog/" + encodeURIComponent(OSM_IDS[0]));
    const bounds = f.map.getBounds();
    if (zoom >= 17) assert.ok(CATALOG.some(i => !bounds.contains([i.lat, i.lng])), "some records are clipped at " + zoom);
    const paths = f.map.paths();
    assert.equal(paths.length, 1, `zoom ${zoom}: only the site circle (got ${paths.length})`);
    assert.ok(paths[0] instanceof L.Circle);
    assert.equal(paths[0].options.weight, 3, "the opened record's site is emphasized");
    // Hotlum joins the popup as "nearby" only while it is on screen; the circle does not move.
    assert.match(paths[0].getTooltip()._content.textContent, /^Pluto's Cave · 5 records/);
    shapes.push(geometry(paths[0]));
    assert.match(text(f.elements.detail), /Other records at this site/);
  }
  for (const s of shapes) assert.deepEqual(s, shapes[0]);
});

test("opening Hotlum Sky Light shows the shared circle without adding its own point", async () => {
  const f = await catalogAt(17, [HOTLUM.lat, HOTLUM.lng], "#/catalog/" + encodeURIComponent(HOTLUM.id));
  const paths = f.map.paths();
  assert.equal(paths.length, 1);
  assert.equal(paths[0].options.weight, 3);
  assert.doesNotMatch(text(f.elements.detail), /Other records at this site/, "not presented as an alias");
});

test("a lone record's detail keeps its highlight ring", async () => {
  const lone = await catalogAt(16, [HOTLUM.lat, HOTLUM.lng], "#/catalog/" + encodeURIComponent(HOTLUM.id));
  // Pluto's records filtered away: Hotlum is no longer inside a drawn circle.
  lone.sites.context("catalog", []);
  lone.sites.publish("catalog", [{...entry(HOTLUM), draw() {}}]);
  const rings = lone.map.paths().filter(l => l instanceof L.CircleMarker && !(l instanceof L.Circle));
  assert.equal(rings.length, 2, "ring and dot for an ungrouped record, as before");
});
