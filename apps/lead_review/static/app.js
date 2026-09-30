/* Terra LiDAR Lead Review - review client.
   Plain Leaflet plus fetch. No build step, no framework, no CDN at runtime. */

const state = {
  config: null,
  projects: [],
  projectId: null,
  project: null,
  candidates: [],
  index: 0,
  markers: new Map(),
  boundaryLayer: null,
  drawing: null,
  hillshadeOverlay: null,
  onlyUnreviewed: false,
};

const el = (id) => document.getElementById(id);
const fmt = (value, digits = 1, suffix = '') =>
  value === null || value === undefined || Number.isNaN(Number(value))
    ? '–'
    : `${Number(value).toFixed(digits)}${suffix}`;

/* ---------------------------------------------------------------- map ----- */

const map = L.map('map', { zoomControl: false, minZoom: 3, maxZoom: 19 }).setView([30.2072, -98.3], 14);
// Zoom sits on the right so it does not collide with the tool panel.
L.control.zoom({ position: 'topright' }).addTo(map);
L.control.scale({ imperial: true, metric: true }).addTo(map);

// USGS ImageServer exportImage as a Leaflet tile source: each 256px tile asks
// the service for exactly that tile's Web Mercator bounding box.
const UsgsImageLayer = L.TileLayer.extend({
  getTileUrl(coords) {
    const nw = this._map.unproject(coords.scaleBy(this.getTileSize()), coords.z);
    const se = this._map.unproject(
      coords.add([1, 1]).scaleBy(this.getTileSize()), coords.z);
    const a = L.Projection.SphericalMercator.project(nw);
    const b = L.Projection.SphericalMercator.project(se);
    const bbox = [Math.min(a.x, b.x), Math.min(a.y, b.y), Math.max(a.x, b.x), Math.max(a.y, b.y)]
      .map((v) => v.toFixed(3)).join(',');
    return this._template.replace('{bbox}', bbox);
  },
  initialize(template, options) {
    this._template = template;
    L.TileLayer.prototype.initialize.call(this, '', options);
  },
});

const baseLayers = {};
function buildBaseLayers() {
  const templates = state.config.tile_templates;
  baseLayers['usgs-multidirectional'] = new UsgsImageLayer(templates.multidirectional, {
    attribution: 'Elevation: USGS 3DEP', maxZoom: 19,
  });
  baseLayers['usgs-slope'] = new UsgsImageLayer(templates.slope, {
    attribution: 'Elevation: USGS 3DEP', maxZoom: 19,
  });
  baseLayers['topo'] = L.tileLayer(
    'https://basemap.nationalmap.gov/arcgis/rest/services/USGSTopo/MapServer/tile/{z}/{y}/{x}',
    { attribution: 'USGS The National Map', maxZoom: 16 });
  baseLayers['osm'] = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',
    { attribution: '© OpenStreetMap', maxZoom: 19 });
  setBase('usgs-multidirectional');
}

let currentBase = null;
function setBase(key) {
  if (currentBase) map.removeLayer(currentBase);
  currentBase = baseLayers[key];
  if (currentBase) currentBase.addTo(map).bringToBack();
}

/* ------------------------------------------------------------- helpers ---- */

function banner(message, isError = false) {
  const node = el('banner');
  if (!message) { node.classList.add('hidden'); return; }
  node.textContent = message;
  node.classList.toggle('error', isError);
  node.classList.remove('hidden');
}

function busy(text) {
  el('busy-text').textContent = text || 'Working…';
  el('busy').classList.toggle('hidden', !text);
}

async function api(path, options = {}) {
  const response = await fetch(path, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  });
  const text = await response.text();
  let payload = {};
  try { payload = text ? JSON.parse(text) : {}; } catch (err) { payload = { error: text }; }
  if (!response.ok) throw new Error(payload.error || `request failed (${response.status})`);
  return payload;
}

function statusLine() {
  const project = state.project;
  if (!project) { el('map-status').textContent = 'No property open.'; return; }
  const bits = [];
  if (project.is_demo) bits.push('DEMO DATA');
  bits.push(`${(project.area_m2 / 1e6).toFixed(2)} km² property`);
  if (project.dem_bounds) {
    bits.push(`DEM ${project.dem_bounds.rows}×${project.dem_bounds.cols} @ ${project.dem_bounds.cell_m.toFixed(1)} m`);
    bits.push(project.dem_source || '');
  }
  el('map-status').textContent = bits.filter(Boolean).join(' · ');
}

/* -------------------------------------------------------- boundary draw --- */

function startDrawing() {
  cancelDrawing();
  state.drawing = { points: [], line: L.polyline([], { color: '#4c9be8', dashArray: '5,5' }).addTo(map), dots: [] };
  el('btn-draw').classList.add('hidden');
  el('btn-finish').classList.remove('hidden');
  el('btn-cancel-draw').classList.remove('hidden');
  banner('Click the map to place boundary corners. Press Finish boundary when the property is enclosed (3 points minimum).');
  map.on('click', onDrawClick);
}

function onDrawClick(event) {
  const { lat, lng } = event.latlng;
  state.drawing.points.push([lng, lat]);
  state.drawing.line.setLatLngs(state.drawing.points.map(([x, y]) => [y, x]));
  const dot = L.circleMarker([lat, lng], { radius: 4, color: '#4c9be8', fillOpacity: 1 }).addTo(map);
  state.drawing.dots.push(dot);
}

function cancelDrawing() {
  if (state.drawing) {
    map.removeLayer(state.drawing.line);
    state.drawing.dots.forEach((dot) => map.removeLayer(dot));
  }
  state.drawing = null;
  map.off('click', onDrawClick);
  el('btn-draw').classList.remove('hidden');
  el('btn-finish').classList.add('hidden');
  el('btn-cancel-draw').classList.add('hidden');
}

async function finishDrawing() {
  if (!state.drawing || state.drawing.points.length < 3) {
    banner('A property boundary needs at least three corners.', true);
    return;
  }
  const boundary = state.drawing.points;
  cancelDrawing();
  const name = prompt('Name this property', 'Ryan – ranch parcel') || 'Untitled property';
  busy('Saving property…');
  try {
    const payload = await api('/api/projects', {
      method: 'POST',
      body: JSON.stringify({ name, boundary }),
    });
    await loadProjects();
    await openProject(payload.project.id);
    banner('Property saved. Press Find depressions to query USGS 3DEP and detect candidates.');
  } catch (error) {
    banner(error.message, true);
  } finally {
    busy(null);
  }
}

/* ------------------------------------------------------------- projects --- */

async function loadProjects() {
  const payload = await api('/api/projects');
  state.projects = payload.projects;
  const select = el('project-select');
  select.innerHTML = '';
  if (!state.projects.length) {
    select.innerHTML = '<option value="">no properties yet</option>';
    return;
  }
  for (const project of state.projects) {
    const option = document.createElement('option');
    option.value = project.id;
    option.textContent = `${project.name} (${project.accepted}/${project.total} accepted)`;
    select.appendChild(option);
  }
  if (state.projectId) select.value = String(state.projectId);
}

async function openProject(projectId) {
  if (!projectId) return;
  state.projectId = Number(projectId);
  const payload = await api(`/api/projects/${projectId}`);
  applyProject(payload);
  if (state.project.bbox) {
    map.fitBounds([[state.project.bbox.south, state.project.bbox.west],
      [state.project.bbox.north, state.project.bbox.east]], { padding: [30, 30] });
  }
  el('project-select').value = String(projectId);
}

function applyProject(payload) {
  state.project = payload.project;
  state.candidates = payload.candidates || [];
  state.summary = payload.summary || {};
  el('btn-detect').disabled = !state.project;
  drawBoundary();
  drawLocalHillshade();
  renderMarkers();
  renderCounters();
  renderList();
  renderAccepted();
  if (state.index >= state.candidates.length) state.index = 0;
  renderReview();
  statusLine();
  updateExportLinks();
}

function drawBoundary() {
  if (state.boundaryLayer) map.removeLayer(state.boundaryLayer);
  const boundary = state.project && state.project.boundary;
  if (!boundary || boundary.length < 3) { state.boundaryLayer = null; return; }
  state.boundaryLayer = L.polygon(boundary.map(([x, y]) => [y, x]), {
    color: '#4c9be8', weight: 2, fill: false, dashArray: '6,4',
  }).addTo(map);
}

function drawLocalHillshade() {
  if (state.hillshadeOverlay) { map.removeLayer(state.hillshadeOverlay); state.hillshadeOverlay = null; }
  const bounds = state.project && state.project.dem_bounds;
  if (!bounds || !el('toggle-local-hillshade').checked) return;
  state.hillshadeOverlay = L.imageOverlay(
    `/api/projects/${state.projectId}/hillshade.png?t=${Date.now()}`,
    [[bounds.south, bounds.west], [bounds.north, bounds.east]],
    { opacity: 0.55, interactive: false },
  ).addTo(map);
}

/* -------------------------------------------------------------- markers --- */

function pinIcon(candidate, isCurrent) {
  const classes = ['pin', candidate.status, isCurrent ? 'current' : ''].join(' ');
  const label = candidate.priority ? `P${candidate.priority}` : '';
  return L.divIcon({
    className: '',
    html: `<div class="${classes}"></div>${label ? `<span class="pin-label">${label}</span>` : ''}`,
    iconSize: [14, 14],
    iconAnchor: [7, 7],
  });
}

function renderMarkers() {
  state.markers.forEach((marker) => map.removeLayer(marker));
  state.markers.clear();
  state.candidates.forEach((candidate, index) => {
    const marker = L.marker([candidate.lat, candidate.lon], {
      icon: pinIcon(candidate, index === state.index),
      title: `Lead ${candidate.local_id} · score ${fmt(candidate.score, 1)}`,
    }).addTo(map);
    marker.on('click', () => { state.index = index; renderReview(); focusCurrent(false); });
    state.markers.set(candidate.id, marker);
  });
}

function refreshMarker(candidate, isCurrent) {
  const marker = state.markers.get(candidate.id);
  if (marker) marker.setIcon(pinIcon(candidate, isCurrent));
}

function focusCurrent(zoom = true) {
  const candidate = state.candidates[state.index];
  if (!candidate) return;
  if (zoom) {
    map.setView([candidate.lat, candidate.lon], Math.max(map.getZoom(), 18), { animate: true });
  } else {
    map.panTo([candidate.lat, candidate.lon], { animate: true });
  }
  state.candidates.forEach((other, index) => refreshMarker(other, index === state.index));
}

/* --------------------------------------------------------------- review --- */

function renderCounters() {
  const summary = state.summary || {};
  el('counters').innerHTML =
    `<b>${summary.total || 0}</b> candidates · <b>${summary.accepted || 0}</b> accepted · ` +
    `<b>${summary.rejected || 0}</b> rejected · <b>${summary.unreviewed || 0}</b> to review · ` +
    `${summary.with_notes || 0} notes · ${summary.with_images || 0} photos`;
}

function renderReview() {
  const hasCandidates = state.candidates.length > 0;
  el('review-empty').classList.toggle('hidden', hasCandidates);
  el('review-card').classList.toggle('hidden', !hasCandidates);
  if (!hasCandidates) return;
  const candidate = state.candidates[state.index];
  el('cand-title').textContent = `Lead ${candidate.local_id}`
    + (candidate.origin === 'import' ? ' (imported pin)' : '');
  el('cand-position').textContent = `${candidate.lat.toFixed(6)}, ${candidate.lon.toFixed(6)}`
    + (candidate.floor_elev_m ? ` · floor ${fmt(candidate.floor_elev_m, 0, ' m')}` : '');
  const chip = el('cand-status');
  chip.textContent = candidate.status + (candidate.priority ? ` · priority ${candidate.priority}` : '');
  chip.className = `statuschip ${candidate.status}`;

  el('m-depth').textContent = fmt(candidate.depth_m, 2, ' m');
  el('m-area').textContent = fmt(candidate.area_m2, 0, ' m²');
  el('m-width').textContent = fmt(candidate.width_m, 1, ' m');
  el('m-score').textContent = fmt(candidate.score, 1);
  const parts = candidate.score_parts || {};
  el('m-parts').textContent = Object.keys(parts).length
    ? `score parts — ${Object.entries(parts).map(([k, v]) => `${k} ${v}`).join(', ')}`
    : '';

  for (const button of el('prio-buttons').children) {
    button.classList.toggle('on', Number(button.dataset.prio) === candidate.priority);
  }
  const terrainChip = el('cand-chip');
  if (state.project && state.project.has_dem) {
    // Frame the hollow itself: about four times its width, wider on request.
    const base = Math.min(600, Math.max(80, Math.round((candidate.width_m || 25) * 4)));
    const span = el('chip-wide').checked ? Math.min(1200, base * 2.5) : base;
    terrainChip.src = `/api/candidates/${candidate.id}/terrain.png?span=${span}`;
    terrainChip.parentElement.classList.remove('hidden');
  } else {
    terrainChip.removeAttribute('src');
    terrainChip.parentElement.classList.add('hidden');
  }
  el('cand-notes').value = candidate.notes || '';
  const preview = el('cand-image-preview');
  if (candidate.image_path) {
    preview.innerHTML = `<img src="/uploads/${candidate.image_path}" alt="attached photo">`;
    preview.classList.remove('hidden');
  } else {
    preview.innerHTML = '';
    preview.classList.add('hidden');
  }
  el('review-progress').textContent = `${state.index + 1} of ${state.candidates.length}`;
  el('pane-review').scrollTop = 0;  // a new candidate always starts at the top
  state.candidates.forEach((other, index) => refreshMarker(other, index === state.index));
  highlightRow(candidate.id);
}

function step(delta) {
  if (!state.candidates.length) return;
  const count = state.candidates.length;
  let index = state.index;
  for (let attempt = 0; attempt < count; attempt += 1) {
    index = (index + delta + count) % count;
    if (!state.onlyUnreviewed || state.candidates[index].status === 'unreviewed') break;
  }
  state.index = index;
  renderReview();
  focusCurrent(true);
}

async function review(patch) {
  const candidate = state.candidates[state.index];
  if (!candidate) return;
  try {
    const payload = await api(`/api/candidates/${candidate.id}/review`, {
      method: 'POST',
      body: JSON.stringify(patch),
    });
    Object.assign(candidate, payload.candidate);
    state.summary = payload.summary;
    renderCounters();
    renderReview();
    renderList();
    renderAccepted();
    updateExportLinks();
  } catch (error) {
    banner(error.message, true);
  }
}

async function setPriority(priority) {
  await review({ priority, status: 'accepted' });
  if (el('only-unreviewed').checked) step(1);
}

async function uploadImage(file) {
  const candidate = state.candidates[state.index];
  if (!candidate || !file) return;
  const dataUrl = await new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result);
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
  busy('Saving image…');
  try {
    const payload = await api(`/api/candidates/${candidate.id}/image`, {
      method: 'POST',
      body: JSON.stringify({ filename: file.name, data_base64: String(dataUrl) }),
    });
    Object.assign(candidate, payload.candidate);
    state.summary = payload.summary;
    renderCounters();
    renderReview();
  } catch (error) {
    banner(error.message, true);
  } finally {
    busy(null);
  }
}

/* ----------------------------------------------------------------- list --- */

function sortedCandidates() {
  const rows = [...state.candidates];
  const sort = el('list-sort').value;
  const comparators = {
    score: (a, b) => (b.score || 0) - (a.score || 0),
    priority: (a, b) => (a.priority || 9) - (b.priority || 9) || (b.score || 0) - (a.score || 0),
    depth: (a, b) => (b.depth_m || 0) - (a.depth_m || 0),
    unreviewed: (a, b) => {
      const rank = { unreviewed: 0, accepted: 1, rejected: 2 };
      return rank[a.status] - rank[b.status] || (b.score || 0) - (a.score || 0);
    },
    id: (a, b) => a.local_id - b.local_id,
  };
  rows.sort(comparators[sort] || comparators.score);
  const filter = el('list-filter').value;
  return filter === 'all' ? rows : rows.filter((row) => row.status === filter);
}

function renderList() {
  const body = document.querySelector('#cand-table tbody');
  body.innerHTML = '';
  for (const candidate of sortedCandidates()) {
    const row = document.createElement('tr');
    row.dataset.id = candidate.id;
    row.innerHTML = `
      <td>${candidate.local_id}</td>
      <td>${candidate.priority || '–'}</td>
      <td>${fmt(candidate.score, 1)}</td>
      <td>${fmt(candidate.depth_m, 2)}</td>
      <td>${fmt(candidate.area_m2, 0)}</td>
      <td class="st-${candidate.status}">${candidate.status}</td>
      <td>${candidate.lat.toFixed(5)}, ${candidate.lon.toFixed(5)}</td>
      <td class="notes">${(candidate.notes || '').slice(0, 60)}</td>`;
    row.addEventListener('click', () => {
      const index = state.candidates.findIndex((item) => item.id === candidate.id);
      if (index >= 0) { state.index = index; renderReview(); focusCurrent(true); }
    });
    body.appendChild(row);
  }
  highlightRow(state.candidates[state.index] && state.candidates[state.index].id);
}

function highlightRow(candidateId) {
  document.querySelectorAll('#cand-table tbody tr').forEach((row) => {
    row.classList.toggle('current', Number(row.dataset.id) === Number(candidateId));
  });
}

function renderAccepted() {
  const accepted = state.candidates
    .filter((candidate) => candidate.status === 'accepted')
    .sort((a, b) => (a.priority || 9) - (b.priority || 9) || (b.score || 0) - (a.score || 0));
  const list = el('accepted-list');
  list.innerHTML = accepted.length ? '' : '<li class="muted">Nothing accepted yet.</li>';
  for (const candidate of accepted) {
    const item = document.createElement('li');
    item.innerHTML = `<strong>P${candidate.priority || '-'} · Lead ${candidate.local_id}</strong>
      <div class="meta">${candidate.lat.toFixed(5)}, ${candidate.lon.toFixed(5)} ·
      depth ${fmt(candidate.depth_m, 2, ' m')} · score ${fmt(candidate.score, 1)}
      ${candidate.image_path ? '· photo' : ''}</div>
      ${candidate.notes ? `<div class="meta">${candidate.notes}</div>` : ''}`;
    item.style.cursor = 'pointer';
    item.addEventListener('click', () => {
      const index = state.candidates.findIndex((item2) => item2.id === candidate.id);
      if (index >= 0) { state.index = index; renderReview(); focusCurrent(true); }
    });
    list.appendChild(item);
  }
}

function updateExportLinks() {
  if (!state.projectId) return;
  el('dl-gpx').href = `/api/projects/${state.projectId}/export.gpx?status=accepted`;
  el('dl-gpx-all').href = `/api/projects/${state.projectId}/export.gpx?status=all`;
  el('dl-geojson').href = `/api/projects/${state.projectId}/export.geojson?status=accepted`;
}

/* ------------------------------------------------------------ detection --- */

async function detect() {
  if (!state.projectId) return;
  busy('Requesting USGS 3DEP elevation and detecting depressions…');
  banner('');
  try {
    const payload = await api(`/api/projects/${state.projectId}/detect`, {
      method: 'POST',
      body: JSON.stringify({
        cell_m: Number(el('p-cell').value) || 3,
        min_depth_m: Number(el('p-depth').value) || 0.5,
        min_area_m2: Number(el('p-minarea').value) || 25,
        max_area_m2: Number(el('p-maxarea').value) || 40000,
        use_cached_dem: el('p-cached').checked,
      }),
    });
    state.index = 0;
    applyProject(payload);
    const detection = payload.detection || {};
    const notices = (detection.notices || []).join(' ');
    banner(`${detection.candidates} candidate depressions inside the boundary · DEM `
      + `${detection.dem_shape.join('×')} at ${detection.cell_m} m · relief `
      + `${fmt(detection.elevation.relief_m, 1, ' m')}. Leads for review, not confirmed caves. ${notices}`);
    await loadProjects();
    el('project-select').value = String(state.projectId);
  } catch (error) {
    banner(`Detection failed: ${error.message}`, true);
  } finally {
    busy(null);
  }
}

/* --------------------------------------------------------------- import --- */

async function importFile(file) {
  if (!file) return;
  const text = await file.text();
  busy('Importing…');
  try {
    if (!state.projectId) {
      // No project open: treat the file as a boundary and create one.
      const probe = await api('/api/projects/0/import', {
        method: 'POST', body: JSON.stringify({ text }),
      }).catch(async (error) => { throw error; });
      if (probe.kind === 'polygon') await createFromBoundary(probe.boundary, file.name);
      return;
    }
    const payload = await api(`/api/projects/${state.projectId}/import`, {
      method: 'POST', body: JSON.stringify({ text }),
    });
    if (payload.kind === 'polygon') {
      await createFromBoundary(payload.boundary, file.name);
    } else {
      applyProject(payload);
      banner(`Imported ${payload.imported.count} waypoints as candidates.`);
      await loadProjects();
    }
  } catch (error) {
    banner(`Import failed: ${error.message}`, true);
  } finally {
    busy(null);
  }
}

async function createFromBoundary(boundary, filename) {
  const name = prompt('Name this property', `Imported – ${filename}`) || 'Imported property';
  const payload = await api('/api/projects', {
    method: 'POST', body: JSON.stringify({ name, boundary }),
  });
  await loadProjects();
  await openProject(payload.project.id);
  banner('Boundary imported. Press Find depressions to detect candidates.');
}

/* ----------------------------------------------------------------- wire --- */

function wire() {
  el('btn-draw').addEventListener('click', startDrawing);
  el('btn-finish').addEventListener('click', finishDrawing);
  el('btn-cancel-draw').addEventListener('click', () => { cancelDrawing(); banner(''); });
  el('btn-detect').addEventListener('click', detect);
  el('btn-new').addEventListener('click', startDrawing);
  el('btn-demo').addEventListener('click', async () => {
    busy('Loading demo property…');
    try {
      const payload = await api('/api/demo');
      state.index = 0;
      state.projectId = payload.project.id;
      applyProject(payload);
      await loadProjects();
      el('project-select').value = String(state.projectId);
      if (state.project.bbox) {
        map.fitBounds([[state.project.bbox.south, state.project.bbox.west],
          [state.project.bbox.north, state.project.bbox.east]], { padding: [30, 30] });
      }
      banner('DEMO DATA: sample Texas Hill Country property built from one public USGS 3DEP tile. '
        + 'Not a customer property and not a known cave location.');
    } catch (error) {
      banner(error.message, true);
    } finally {
      busy(null);
    }
  });
  el('project-select').addEventListener('change', (event) => {
    state.index = 0;
    openProject(Number(event.target.value)).catch((error) => banner(error.message, true));
  });
  el('file-import').addEventListener('change', (event) => {
    importFile(event.target.files[0]);
    event.target.value = '';
  });

  el('btn-reject').addEventListener('click', () => review({ status: 'rejected' })
    .then(() => { if (el('only-unreviewed').checked) step(1); }));
  el('btn-unset').addEventListener('click', () => review({ status: 'unreviewed', clear_priority: true }));
  el('btn-prev').addEventListener('click', () => step(-1));
  el('btn-next').addEventListener('click', () => step(1));
  el('btn-save-notes').addEventListener('click', () => review({ notes: el('cand-notes').value }));
  el('cand-notes').addEventListener('blur', () => {
    const candidate = state.candidates[state.index];
    if (candidate && (candidate.notes || '') !== el('cand-notes').value) {
      review({ notes: el('cand-notes').value });
    }
  });
  el('cand-image').addEventListener('change', (event) => {
    uploadImage(event.target.files[0]);
    event.target.value = '';
  });
  for (const button of el('prio-buttons').children) {
    button.addEventListener('click', () => setPriority(Number(button.dataset.prio)));
  }
  el('only-unreviewed').addEventListener('change', (event) => {
    state.onlyUnreviewed = event.target.checked;
  });
  el('list-sort').addEventListener('change', renderList);
  el('list-filter').addEventListener('change', renderList);
  el('toggle-local-hillshade').addEventListener('change', drawLocalHillshade);
  el('chip-wide').addEventListener('change', renderReview);
  document.querySelectorAll('input[name=base]').forEach((radio) => {
    radio.addEventListener('change', () => setBase(radio.value));
  });
  document.querySelectorAll('.tab').forEach((tab) => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('.tab').forEach((other) => other.classList.remove('active'));
      tab.classList.add('active');
      for (const name of ['review', 'list', 'export']) {
        el(`pane-${name}`).classList.toggle('hidden', name !== tab.dataset.tab);
      }
    });
  });

  document.addEventListener('keydown', (event) => {
    // Only a text field should swallow the review shortcuts. A checkbox or
    // button keeps focus after a click, and the keys must still work.
    const active = document.activeElement || document.body;
    const textTypes = ['text', 'number', 'search', 'email', 'url', 'tel', 'password'];
    const typing = active.tagName === 'TEXTAREA'
      || (active.tagName === 'INPUT' && textTypes.includes((active.type || 'text').toLowerCase()))
      || active.tagName === 'SELECT'
      || active.isContentEditable;
    if (typing) return;
    if (event.key >= '1' && event.key <= '5') { setPriority(Number(event.key)); return; }
    const keys = {
      r: () => review({ status: 'rejected' }).then(() => { if (el('only-unreviewed').checked) step(1); }),
      u: () => review({ status: 'unreviewed', clear_priority: true }),
      ArrowLeft: () => step(-1),
      ArrowRight: () => step(1),
      Enter: () => step(1),
    };
    const action = keys[event.key] || keys[event.key.toLowerCase()];
    if (action) { event.preventDefault(); action(); }
  });
}

async function boot() {
  wire();
  try {
    state.config = await api('/api/config');
    buildBaseLayers();
    await loadProjects();
    if (state.projects.length) {
      await openProject(state.projects[0].id);
    } else {
      banner('Draw a property boundary, import one, or press Open demo data.');
    }
  } catch (error) {
    banner(`Startup failed: ${error.message}`, true);
  }
}

boot();
