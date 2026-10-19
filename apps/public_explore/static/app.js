"use strict";
const $ = (id) => document.getElementById(id);
let session = { user: null, csrf: null },
  places = [],
  saved = [],
  selected = null,
  draft = null,
  drawMode = null,
  drawPoints = [],
  authMode = "login",
  routeGeneration = 0;
const map = L.map("map").setView([38.7, -96], 4),
  pins = L.layerGroup().addTo(map),
  features = L.layerGroup().addTo(map),
  sketch = L.layerGroup().addTo(map);
const street = L.tileLayer(
  "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
  {
    maxZoom: 19,
    attribution:
      '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
  },
);
const satellite = L.tileLayer(
  "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}",
  { maxZoom: 19, attribution: "USGS imagery" },
);
const Elevation = L.TileLayer.extend({
  getTileUrl(c) {
    if (c.z <= 16)
      return `https://basemap.nationalmap.gov/arcgis/rest/services/USGSShadedReliefOnly/MapServer/tile/${c.z}/${c.y}/${c.x}`;
    const span = 40075016.68557849 / 2 ** c.z,
      west = -20037508.342789244 + c.x * span,
      north = 20037508.342789244 - c.y * span;
    const params = new URLSearchParams({
      f: "image",
      bbox: [west, north - span, west + span, north].join(","),
      bboxSR: "3857",
      imageSR: "3857",
      size: "256,256",
      format: "jpg",
      renderingRule: JSON.stringify({
        rasterFunction: "Hillshade Multidirectional",
      }),
    });
    return (
      "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage?" +
      params
    );
  },
});
const elevation = new Elevation("", {
  maxZoom: 18,
  attribution: "USGS 3DEP / GMTED2010 — elevation; resolution varies",
});
const karst = L.tileLayer(
  "https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/uskarst/MapServer/tile/{z}/{y}/{x}",
  {
    maxNativeZoom: 10,
    maxZoom: 18,
    opacity: 0.45,
    attribution: "Karst: USGS OFR 2004-1352 / NPS / AGI; Esri",
  },
);
const bases = { street, satellite, elevation };
let base = street.addTo(map);
const tileRecovery = TerraTiles.watch(map, [
  { layer: street, name: "Street" }, { layer: satellite, name: "Imagery" },
  { layer: elevation, name: "Elevation" }, { layer: karst, name: "Karst" },
], (names) => {
  $("map-error-text").textContent = names.join(" / ") + " tiles unavailable.";
  $("map-error").hidden = names.length === 0;
});
function el(tag, text, cls) {
  const e = document.createElement(tag);
  if (text !== undefined) e.textContent = text;
  if (cls) e.className = cls;
  return e;
}
function btn(label, action, cls) {
  const b = el("button", label, cls);
  b.type = "button";
  b.onclick = () => guard(action);
  return b;
}
function link(label, url) {
  const a = el("a", label);
  a.href = url;
  a.target = "_blank";
  a.rel = "noopener noreferrer";
  return a;
}
let messageTimer;
function message(text) {
  $("message").textContent = text;
  $("message").hidden = !text;
  clearTimeout(messageTimer);
  messageTimer = setTimeout(() => ($("message").hidden = true), 7000);
}
async function guard(action) {
  try {
    await action();
  } catch (e) {
    message(e.message || "Request failed");
  }
}
async function api(path, method = "GET", payload, headers = {}) {
  const options = {
    method,
    headers: { ...headers },
    credentials: "same-origin",
  };
  if (method !== "GET") options.headers["X-CSRF-Token"] = session.csrf || "";
  if (payload !== undefined) {
    if (payload instanceof File) {
      options.body = payload;
    } else {
      options.body = JSON.stringify(payload);
      options.headers["Content-Type"] = "application/json";
    }
  }
  const response = await fetch("/api" + path, options);
  let result;
  try {
    result = await response.json();
  } catch {
    throw Error("Server unavailable");
  }
  if (!response.ok)
    throw Error(
      typeof result.detail === "string" ? result.detail : "Request failed",
    );
  return result;
}
async function refreshSession() {
  session = await api("/session");
  $("account").textContent = session.user ? session.user.name : "Sign in";
  $("studio-link").hidden = session.user?.role !== "admin";
}
async function refresh() {
  await refreshSession();
  const result = await api("/places");
  places = result.places;
  saved = session.user ? (await api("/saves")).saved : [];
}
function requireUser() {
  if (session.user) return true;
  openAuth();
  return false;
}
function openAuth() {
  authMode = "login";
  authState();
  $("auth").showModal();
}
function authState() {
  const register = authMode === "register",
    reset = authMode === "reset";
  $("auth-email-label").hidden = reset;
  $("auth-email").required = !reset;
  $("auth-toggle").hidden = reset;
  $("forgot-password").hidden =
    reset || register || !session.password_reset_available;
  $("auth-title").textContent = reset
    ? "Reset password"
    : register
      ? "Create account"
      : "Sign in";
  $("auth-submit").textContent = reset
    ? "Set password"
    : register
      ? "Create account"
      : "Sign in";
  $("auth-toggle").textContent = register ? "Sign in" : "Create account";
  $("name-label").hidden = !register;
  $("auth-name").required = register;
  $("auth-password").autocomplete =
    register || reset ? "new-password" : "current-password";
  $("auth-error").textContent = "";
}
function view() {
  return location.hash.split("/")[1] || "";
}
function viewContext() {
  const generation = routeGeneration,
    hash = location.hash,
    user = session.user?.id;
  return () =>
    generation === routeGeneration &&
    hash === location.hash &&
    user === session.user?.id;
}
function canEdit(p) {
  return (
    session.user &&
    (p.owner_id === session.user.id || session.user.role === "admin")
  );
}
function saveButton(p) {
  const b = btn(saved.includes(p.id) ? "Saved" : "Save", async () => {
    if (!requireUser()) return;
    await api("/saves/" + p.id, "PUT", { saved: !saved.includes(p.id) });
    saved = (await api("/saves")).saved;
    b.textContent = saved.includes(p.id) ? "Saved" : "Save";
    if (view() === "saved") renderBrowse();
  });
  b.setAttribute("aria-label", "Save " + p.name);
  return b;
}
function filter() {
  const q = $("search").value.trim().toLowerCase();
  return places.filter(
    (p) =>
      (!q || [p.name, p.region, p.type].join(" ").toLowerCase().includes(q)) &&
      (!$("type").value || p.type === $("type").value) &&
      (!$("access").value || p.access === $("access").value) &&
      (view() !== "saved" || saved.includes(p.id)) &&
      (view() !== "mine" || p.owner_id === session.user?.id),
  );
}
function renderBrowse() {
  const list = filter();
  $("list-title").textContent =
    view() === "mine" ? "My places" : view() === "saved" ? "Saved" : "Places";
  $("count").textContent = list.length;
  const target = $("results");
  target.replaceChildren();
  if (["mine", "saved"].includes(view()) && !session.user) {
    target.append(btn("Sign in", openAuth));
    return;
  }
  for (const p of list) {
    const card = el("article", undefined, "card"),
      row = el("div", undefined, "row"),
      h = el("h2"),
      a = el("a", p.name);
    a.href = "#/place/" + p.id;
    h.append(a);
    row.append(h, saveButton(p));
    card.append(
      row,
      el("p", [p.type, p.region, p.access].filter(Boolean).join(" · ")),
    );
    if (p.status !== "public") card.append(el("span", p.status, "status"));
    target.append(card);
  }
  if (!list.length) target.append(el("p", "No places found.", "muted"));
  renderMap(list);
}
function renderMap(list = places) {
  pins.clearLayers();
  for (const p of list) {
    L.marker([p.lat, p.lng], {
      title: p.name,
      icon: L.divIcon({
        className: "",
        html: `<div class="marker ${p.status}"></div>`,
        iconSize: [16, 16],
      }),
    })
      .addTo(pins)
      .on("click", () => {
        if (!drawMode) location.hash = "/place/" + p.id;
      });
  }
}
function showGeometry(geometry, target = features) {
  target.clearLayers();
  let entrance = 0;
  L.geoJSON(geometry, {
    style: { color: "#b33c32", weight: 3, fillOpacity: 0.15, dashArray: "6 4" },
    pointToLayer: (f, latlng) =>
      L.marker(latlng, {
        icon: L.divIcon({
          className: "",
          html: `<div class="entrance">${++entrance}</div>`,
          iconSize: [16, 16],
        }),
      }),
    onEachFeature: (f, layer) => {
      const p = f.properties || {};
      layer.bindTooltip(
        el(
          "span",
          [p.name || p.kind || "Passage", p.access, p.confidence]
            .filter(Boolean)
            .join(" · "),
        ),
      );
    },
  }).addTo(target);
}
function jump(p) {
  showGeometry(p.geometry);
  const geo = L.geoJSON(p.geometry);
  if (p.geometry.features.length) {
    map.fitBounds(geo.getBounds().extend([p.lat, p.lng]), {
      padding: [45, 45],
      maxZoom: 17,
    });
  } else map.setView([p.lat, p.lng], p.precision === "regional" ? 9 : 16);
}
function deleteButton(label, action) {
  let pending = false;
  const b = btn(label, async () => {
    if (!pending) {
      pending = true;
      b.textContent = "Confirm delete";
      return;
    }
    await action();
  });
  return b;
}
function formLabel(label, input) {
  const wrapper = el("label", label);
  wrapper.append(input);
  return wrapper;
}
function input(name, value = "", type = "text") {
  const i = el("input");
  i.name = name;
  i.type = type;
  i.value = value;
  return i;
}
function checkbox(name, label) {
  const i = input(name, "", "checkbox");
  const l = el("label");
  l.append(i, document.createTextNode(label));
  return l;
}
function noteControls(n, reload, available = true) {
  const controls = el("div", undefined, "actions"),
    remove = deleteButton("Delete note", async () => {
      await api("/notes/" + n.id, "DELETE");
      await reload();
    }),
    edit = btn("Edit note", () => {
      const form = el("form"),
        body = el("textarea"),
        date = input("date", n.date, "date"),
        share = checkbox("shared", "Share this note");
      body.name = "body";
      body.value = n.body;
      body.required = true;
      body.maxLength = 5000;
      body.rows = 4;
      share.querySelector("input").checked = Boolean(n.shared);
      form.append(formLabel("Note", body), formLabel("Visit date", date));
      if (available) form.append(share);
      const save = el("button", "Save note", "primary");
      form.append(
        save,
        btn("Cancel", () => controls.replaceChildren(edit, remove)),
      );
      form.onsubmit = (e) => {
        e.preventDefault();
        guard(async () => {
          save.disabled = true;
          try {
            await api("/notes/" + n.id, "PUT", {
              body: body.value,
              date: date.value,
              shared: available && share.querySelector("input").checked,
              version: n.version,
            });
            await reload();
          } finally {
            save.disabled = false;
          }
        });
      };
      controls.replaceChildren(form);
      body.focus();
    });
  controls.append(edit, remove);
  return controls;
}
async function detail(id) {
  const stillCurrent = viewContext();
  const data = await api("/places/" + id),
    p = data.place;
  if (!stillCurrent() || view() !== "place") return;
  selected = p;
  const target = $("detail");
  target.replaceChildren();
  const top = el("div", undefined, "row");
  top.append(
    el("h2", p.name),
    btn("Back", () => (location.hash = "/")),
  );
  target.append(
    top,
    el("p", [p.type, p.region, p.access].filter(Boolean).join(" · "), "muted"),
  );
  if (p.status !== "public") target.append(el("span", p.status, "status"));
  if (p.description) target.append(el("p", p.description));
  if (p.rules) target.append(el("p", p.rules));
  if (p.precision === "regional")
    target.append(el("p", "Approximate regional location", "muted"));
  if (p.type === "Storm drain")
    target.append(
      el(
        "p",
        "Mapped passages do not verify exit access or current conditions.",
        "muted",
      ),
    );
  const actions = el("div", undefined, "actions");
  actions.append(saveButton(p));
  if (p.source_url) actions.append(link("Source", p.source_url));
  if (p.permit_url) actions.append(link("Permit / booking", p.permit_url));
  if (canEdit(p))
    actions.append(
      btn("Edit map & place", () => (location.hash = "/edit/" + p.id)),
    );
  target.append(actions);
  if (p.review_note) target.append(el("p", p.review_note, "muted"));
  if (canEdit(p) && p.status === "private")
    target.append(
      btn("Submit for public review", async () => {
        await api("/places/" + p.id + "/submit", "POST");
        await refresh();
        await detail(p.id);
      }),
    );
  if (session.user?.role === "admin" && p.status === "pending") {
    const confirm = checkbox(
      "publish-confirm",
      "Public source and sharing permission checked",
    );
    target.append(
      confirm,
      btn(
        "Publish",
        async () => {
          await api("/places/" + p.id + "/review", "POST", {
            publish: true,
            confirmed: confirm.querySelector("input").checked,
            version: p.version,
          });
          await refresh();
          await detail(p.id);
        },
        "primary",
      ),
      btn("Return to private", async () => {
        await api("/places/" + p.id + "/review", "POST", {
          publish: false,
          version: p.version,
        });
        await refresh();
        await detail(p.id);
      }),
    );
  }
  const entrances = p.geometry.features.filter(
    (f) => f.geometry.type === "Point",
  );
  if (entrances.length) {
    target.append(el("h3", "Entrances"));
    entrances.forEach((f, index) =>
      target.append(
        btn(
          `${index + 1}. ${f.properties.name || "Entrance"} · ${f.properties.access}`,
          () =>
            map.setView(
              [f.geometry.coordinates[1], f.geometry.coordinates[0]],
              17,
            ),
        ),
      ),
    );
  }
  if (p.geometry.features.some((f) => f.geometry.type !== "Point")) {
    target.append(
      el("p", "Passages shown as dashed overlays", "muted"),
      btn("Download map", () => downloadJSON(p.geometry, p.id + ".geojson")),
    );
  }
  target.append(el("h3", "Notes"));
  for (const n of data.notes) {
    const note = el("article", undefined, "note");
    note.append(
      el(
        "small",
        [n.author, n.date, n.shared ? "Shared" : "Private"]
          .filter(Boolean)
          .join(" · "),
      ),
      el("p", n.body),
    );
    if (n.owner === session.user?.id)
      note.append(noteControls(n, () => detail(p.id)));
    else if (session.user?.role === "admin" && n.shared)
      note.append(
        deleteButton("Delete note", async () => {
          await api("/notes/" + n.id, "DELETE");
          await detail(p.id);
        }),
      );
    target.append(note);
  }
  if (session.user) {
    const form = el("form"),
      body = el("textarea"),
      date = input("date", "", "date");
    body.name = "body";
    body.required = true;
    body.maxLength = 5000;
    body.rows = 3;
    form.append(
      formLabel("Add note", body),
      formLabel("Visit date (optional)", date),
      checkbox("shared", "Share with people who can view this place"),
    );
    const submit = el("button", "Save note", "primary");
    form.append(submit);
    form.onsubmit = (e) => {
      e.preventDefault();
      guard(async () => {
        const values = new FormData(form);
        await api("/places/" + p.id + "/notes", "POST", {
          body: values.get("body"),
          date: values.get("date"),
          shared: values.has("shared"),
        });
        await detail(p.id);
      });
    };
    target.append(form);
  } else target.append(btn("Sign in to add notes or files", openAuth));
  target.append(el("h3", "Files"));
  for (const f of data.files) {
    const row = el("div", undefined, "file"),
      a = el("a", f.name);
    a.href = "/api/files/" + f.id;
    a.download = f.name;
    row.append(a, el("small", `${Math.ceil(f.size / 1024)} KB`));
    if (
      f.owner === session.user?.id ||
      (session.user?.role === "admin" && f.shared)
    )
      row.append(
        deleteButton("Delete", async () => {
          await api("/files/" + f.id, "DELETE");
          await detail(p.id);
        }),
      );
    target.append(row);
  }
  if (session.user) {
    const upload = el("form"),
      file = input("file", "", "file");
    file.required = true;
    file.accept =
      ".pdf,.png,.jpg,.jpeg,.webp,.txt,.csv,.gpx,.geojson,.json,.kml";
    upload.append(
      formLabel("Upload file (20 MB max)", file),
      checkbox("shared", "Share this file"),
    );
    const b = el("button", "Upload");
    upload.append(b);
    upload.onsubmit = (e) => {
      e.preventDefault();
      guard(async () => {
        const f = file.files[0];
        if (!f) return;
        if (f.size > 20 * 1024 * 1024)
          throw Error("Maximum file size is 20 MB");
        b.disabled = true;
        try {
          await api("/places/" + p.id + "/files", "POST", f, {
            "X-File-Name": encodeURIComponent(f.name),
            "X-File-Shared": String(upload.elements.shared.checked),
            "Content-Type": "application/octet-stream",
          });
          await detail(p.id);
        } finally {
          b.disabled = false;
        }
      });
    };
    target.append(upload);
  }
  showGeometry(p.geometry);
}
function downloadJSON(data, name) {
  const url = URL.createObjectURL(
      new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }),
    ),
    a = el("a");
  a.href = url;
  a.download = name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
async function renderJournal() {
  const stillCurrent = viewContext();
  const target = $("journal");
  target.replaceChildren(el("h2", "Journal"));
  if (!requireUser()) {
    target.append(el("p", "Sign in to view your notes."));
    return;
  }
  const data = await api("/journal");
  if (!stillCurrent() || view() !== "journal") return;
  for (const n of data.notes) {
    const entry = el("article", undefined, "note"),
      a = el(n.place_available ? "a" : "span", n.place_name);
    if (n.place_available) a.href = "#/place/" + n.place_id;
    entry.append(
      a,
      el("p", n.date, "muted"),
      el("p", n.body),
      noteControls(n, renderJournal, n.place_available),
    );
    target.append(entry);
  }
  if (!data.notes.length) target.append(el("p", "No notes yet.", "muted"));
  if (data.files?.length) {
    target.append(el("h3", "Files from unavailable places"));
    for (const f of data.files) {
      const row = el("div", undefined, "file"),
        a = el("a", f.name);
      a.href = "/api/files/" + f.id;
      a.download = f.name;
      row.append(
        a,
        deleteButton("Delete", async () => {
          await api("/files/" + f.id, "DELETE");
          await renderJournal();
        }),
      );
      target.append(row);
    }
  }
}
function select(name, values, value) {
  const s = el("select");
  s.name = name;
  for (const v of values) {
    const o = el("option", v);
    o.value = v;
    s.append(o);
  }
  s.value = value;
  return s;
}
async function edit(id) {
  if (!requireUser()) {
    location.hash = "/";
    return;
  }
  const stillCurrent = viewContext();
  const p = id ? (await api("/places/" + id)).place : null;
  if (!stillCurrent()) return;
  if (p && !canEdit(p)) throw Error("Only the owner can edit this place");
  draft = p
    ? structuredClone(p)
    : {
        name: "",
        region: "",
        type: "Cave",
        access: "Unknown",
        lat: map.getCenter().lat,
        lng: map.getCenter().lng,
        description: "",
        rules: "",
        source_url: "",
        permit_url: "",
        permission: "",
        sensitive: false,
        precision: "exact",
        geometry: { type: "FeatureCollection", features: [] },
      };
  const target = $("editor"),
    form = el("form");
  target.replaceChildren();
  const top = el("div", undefined, "row");
  top.append(
    el("h2", p ? "Edit place" : "Add place"),
    btn("Cancel", () => (location.hash = p ? "/place/" + p.id : "/")),
  );
  target.append(top);
  const name = input("name", draft.name);
  name.required = true;
  name.maxLength = 160;
  form.append(formLabel("Name", name));
  const grid = el("div", undefined, "form-grid");
  grid.append(
    formLabel(
      "Type",
      select(
        "type",
        ["Cave", "Tunnel", "Storm drain", "Mine", "Heritage site", "Other"],
        draft.type,
      ),
    ),
    formLabel(
      "Access",
      select(
        "access",
        [
          "Unknown",
          "Tour",
          "Trail",
          "Viewpoint",
          "Permit",
          "Permission",
          "Closed",
        ],
        draft.access,
      ),
    ),
  );
  form.append(grid, formLabel("Region", input("region", draft.region)));
  const coords = el("div", undefined, "form-grid");
  for (const [label, key, min, max] of [
    ["Latitude", "lat", -90, 90],
    ["Longitude", "lng", -180, 180],
  ]) {
    const i = input(key, draft[key], "number");
    i.required = true;
    i.step = "any";
    i.min = min;
    i.max = max;
    coords.append(formLabel(label, i));
  }
  form.append(
    coords,
    btn("Pick place point on map", () => beginDraw("centre")),
    btn("View point", () => {
      const lat = Number(form.elements.lat.value),
        lng = Number(form.elements.lng.value);
      if (
        Number.isFinite(lat) &&
        Number.isFinite(lng) &&
        Math.abs(lat) <= 90 &&
        Math.abs(lng) <= 180
      )
        map.setView([lat, lng], 16);
    }),
  );
  for (const [label, key, rows] of [
    ["Description", "description", 3],
    ["Access rules", "rules", 2],
  ]) {
    const area = el("textarea");
    area.name = key;
    area.rows = rows;
    area.value = draft[key];
    form.append(formLabel(label, area));
  }
  form.append(
    formLabel("Source link", input("source_url", draft.source_url, "url")),
    formLabel(
      "Permit / booking link",
      input("permit_url", draft.permit_url, "url"),
    ),
    formLabel(
      "Location",
      select("precision", ["exact", "regional"], draft.precision),
    ),
    formLabel("Publication permission", input("permission", draft.permission)),
    checkbox("sensitive", "Sensitive location — keep private"),
  );
  form.elements.sensitive.checked = draft.sensitive;
  form.append(el("h3", "Entrances & passages"));
  const geoName = input("geometry-name", "");
  geoName.placeholder = "Entrance or passage name";
  form.append(formLabel("Name for next map feature", geoName));
  const mode = select(
    "geometry-access",
    ["Unknown", "Open", "Locked", "Closed", "Permission"],
    "Unknown",
  );
  form.append(formLabel("Entrance access", mode));
  const geometryActions = el("div", undefined, "actions");
  geometryActions.append(
    btn("Add entrance", () => beginDraw("entrance")),
    btn("Draw passage", () => beginDraw("passage")),
  );
  form.append(geometryActions);
  const imported = input("geometry-import", "", "file");
  imported.accept = ".geojson,.json";
  imported.onchange = () =>
    guard(async () => {
      const f = imported.files[0];
      if (!f) return;
      if (f.size > 512 * 1024) throw Error("Map file is too large");
      const geo = JSON.parse(await f.text());
      if (geo.type !== "FeatureCollection" || !Array.isArray(geo.features))
        throw Error("Use a GeoJSON FeatureCollection");
      draft.geometry = geo;
      renderDraftGeometry();
    });
  form.append(formLabel("Import GeoJSON", imported));
  const listing = el("div");
  listing.id = "geometry-list";
  form.append(listing);
  const submit = el("button", "Save private place", "primary");
  form.append(submit);
  form.onsubmit = (e) => {
    e.preventDefault();
    guard(async () => {
      if (drawMode) throw Error("Finish or cancel map drawing first");
      const values = new FormData(form),
        payload = {};
      for (const key of [
        "name",
        "region",
        "type",
        "access",
        "description",
        "rules",
        "source_url",
        "permit_url",
        "precision",
        "permission",
      ])
        payload[key] = values.get(key);
      payload.lat = Number(values.get("lat"));
      payload.lng = Number(values.get("lng"));
      payload.sensitive = values.has("sensitive");
      payload.geometry = draft.geometry;
      if (p) payload.version = p.version;
      submit.disabled = true;
      try {
        const saved = await api(
          p ? "/places/" + p.id : "/places",
          p ? "PUT" : "POST",
          payload,
        );
        await refresh();
        location.hash = "/place/" + saved.id;
      } finally {
        submit.disabled = false;
      }
    });
  };
  target.append(form);
  if (p)
    target.append(
      deleteButton("Delete place", async () => {
        await api("/places/" + p.id, "DELETE");
        await refresh();
        location.hash = "/";
      }),
    );
  renderDraftGeometry();
}
function renderDraftGeometry() {
  const target = $("geometry-list");
  if (!target) return;
  target.replaceChildren();
  draft.geometry.features.forEach((f, index) => {
    const row = el("div", undefined, "geometry-item");
    row.append(
      document.createTextNode(
        `${f.properties?.name || f.geometry.type} · ${f.properties?.confidence || "unverified"}`,
      ),
      btn("Remove", () => {
        draft.geometry.features.splice(index, 1);
        renderDraftGeometry();
      }),
    );
    target.append(row);
  });
  showGeometry(draft.geometry);
}
function beginDraw(mode) {
  drawMode = mode;
  drawPoints = [];
  sketch.clearLayers();
  $("drawing").hidden = false;
  $("drawing-status").textContent =
    mode === "centre"
      ? "Click the place point"
      : mode === "entrance"
        ? "Click an entrance"
        : "Click passage points, then Finish";
  $("finish-drawing").hidden = mode !== "passage";
}
function cancelDrawing() {
  drawMode = null;
  drawPoints = [];
  sketch.clearLayers();
  $("drawing").hidden = true;
}
function addFeature(type, coordinates) {
  const form = $("editor").querySelector("form");
  draft.geometry.features.push({
    type: "Feature",
    geometry: { type, coordinates },
    properties: {
      kind: type === "Point" ? "entrance" : "passage",
      name: form.elements["geometry-name"].value,
      access:
        type === "Point" ? form.elements["geometry-access"].value : "Unknown",
      confidence: "unverified",
      source_url: form.elements.source_url.value,
    },
  });
  cancelDrawing();
  renderDraftGeometry();
}
map.on("click", (e) => {
  if (!drawMode) return;
  const c = [e.latlng.lng, e.latlng.lat];
  if (drawMode === "centre") {
    const form = $("editor").querySelector("form");
    form.elements.lat.value = c[1].toFixed(6);
    form.elements.lng.value = c[0].toFixed(6);
    cancelDrawing();
  } else if (drawMode === "entrance") addFeature("Point", c);
  else {
    drawPoints.push(c);
    sketch.clearLayers();
    L.polyline(
      drawPoints.map((p) => [p[1], p[0]]),
      { color: "#dc6a22" },
    ).addTo(sketch);
    $("drawing-status").textContent = `${drawPoints.length} points`;
  }
});
$("finish-drawing").onclick = () => {
  if (drawPoints.length < 2) return message("Add at least two points");
  addFeature("LineString", drawPoints);
};
$("cancel-drawing").onclick = cancelDrawing;
async function route() {
  const generation = ++routeGeneration;
  cancelDrawing();
  features.clearLayers();
  selected = null;
  draft = null;
  for (const id of ["detail", "editor", "journal"]) $(id).replaceChildren();
  const v = view();
  for (const id of ["browse", "detail", "editor", "journal"])
    $(id).hidden = true;
  const id = location.hash.split("/")[2];
  renderMap();
  if (v === "reset") {
    $("browse").hidden = false;
    renderBrowse();
    authMode = "reset";
    authState();
    if (!$("auth").open) $("auth").showModal();
  } else if (v === "place") {
    $("detail").hidden = false;
    await detail(id);
    if (generation !== routeGeneration) return;
    if (selected) jump(selected);
  } else if (v === "new" || v === "edit") {
    $("editor").hidden = false;
    await edit(v === "edit" ? id : null);
  } else if (v === "journal") {
    $("journal").hidden = false;
    await renderJournal();
  } else {
    $("browse").hidden = false;
    renderBrowse();
  }
  if (generation !== routeGeneration) return;
  document.title = selected ? selected.name + " — Terra" : "Terra";
  requestAnimationFrame(() => map.invalidateSize());
}
$("auth-form").onsubmit = (e) => {
  e.preventDefault();
  guard(async () => {
    try {
      const form = $("auth-form");
      await api(
        authMode === "reset"
          ? "/reset-password"
          : authMode === "register"
            ? "/register"
            : "/login",
        "POST",
        {
          token: location.hash.split("/")[2],
          name: $("auth-name").value,
          email: $("auth-email").value,
          password: $("auth-password").value,
        },
      );
      form.reset();
      $("auth").close();
      await refresh();
      if (authMode === "reset") location.hash = "/";
      await route();
    } catch (e) {
      $("auth-error").textContent = e.message;
    }
  });
};
$("forgot-password").onclick = () =>
  guard(async () => {
    if (!$("auth-email").reportValidity()) return;
    await api("/forgot-password", "POST", { email: $("auth-email").value });
    $("auth-error").textContent =
      "If that account exists, a reset email has been requested.";
  });
$("auth-toggle").onclick = () => {
  authMode = authMode === "login" ? "register" : "login";
  authState();
};
$("close-auth").onclick = () => $("auth").close();
$("add-place").onclick = () => {
  if (requireUser()) location.hash = "/new";
};
$("account").onclick = () => {
  if (!session.user) return openAuth();
  $("account-name").textContent =
    session.user.name + " · " + session.user.email;
  $("account-dialog").showModal();
};
$("close-account").onclick = () => $("account-dialog").close();
$("logout").onclick = () =>
  guard(async () => {
    await api("/logout", "POST");
    $("account-dialog").close();
    session = { user: null, csrf: null };
    places = [];
    saved = [];
    location.hash = "/";
    await route();
    await refresh();
    await route();
  });
$("password-form").onsubmit = (e) => {
  e.preventDefault();
  guard(async () => {
    const data = new FormData(e.target);
    try {
      await api("/password", "POST", {
        current: data.get("current"),
        password: data.get("password"),
      });
      await refreshSession();
      e.target.reset();
      $("password-status").textContent = "Password updated";
    } catch (e) {
      $("password-status").textContent = e.message;
    }
  });
};
$("basemap").onchange = () => {
  map.removeLayer(base);
  base = bases[$("basemap").value].addTo(map);
  base.bringToBack();
};
$("retry-map").onclick = () => tileRecovery.retry();
$("karst").onchange = () => {
  if ($("karst").checked) karst.addTo(map);
  else map.removeLayer(karst);
};
$("layer-info").onclick = () => $("source-dialog").showModal();
$("close-sources").onclick = () => $("source-dialog").close();
for (const id of ["search", "type", "access"])
  $(id).addEventListener(id === "search" ? "input" : "change", renderBrowse);
$("fit").onclick = () => {
  const list = filter();
  if (list.length)
    map.fitBounds(
      list.map((p) => [p.lat, p.lng]),
      { padding: [30, 30], maxZoom: 15 },
    );
};
window.addEventListener("hashchange", () => guard(route));
guard(async () => {
  await refresh();
  await route();
  const url = new URL(location.href);
  if (url.searchParams.has("register")) {
    url.searchParams.delete("register");
    history.replaceState(null, "", url);
    if (!session.user) {
      authMode = "register";
      authState();
      $("auth").showModal();
    }
  }
});
