/* Lead finder. Scans, markers and shortlists stay separate from Terra's pin database. */
(() => {
  "use strict";
  const T = window.TerraApp, terrain = window.TerraTerrain;
  if (!T || !terrain) return;
  const {map} = T;
  const $ = id => document.getElementById(id);
  const dom = (tag, cls, txt) => {
    const node = document.createElement(tag);
    if (cls) node.className = cls;
    if (txt != null) node.textContent = txt;
    return node;
  };
  const label = i => String(i+1).padStart(2,"0");
  const points = L.layerGroup();
  map.createPane("leadResults").style.zIndex = 645;
  const sample = {title:"Sample · locations hidden", leads:Array.from({length:14}, (_,i)=>({i}))};
  let mode = "", current, last, active, shortlist = false, session, scan, task, offset;
  const main = document.querySelector("main");
  main.append($("finder"));

  function show(modeName) {
    mode = modeName;
    document.body.dataset.finder = mode;
    main.classList.toggle("has-locations", mode === "review" && !!current?.plan);
    $("finder").hidden = mode !== "review";
    $("scan-tools").hidden = $("target-box").hidden = mode !== "choose";
    $("finder-tab").setAttribute("aria-expanded",String(!!mode));
    $("last-scan").hidden = !last;
    $("examples").hidden = !!last;
    if (mode !== "review") points.clearLayers().remove();
    map.invalidateSize({pan:false});
  }

  function stop() {
    task?.abort();
    task = null;
    document.body.classList.remove("scanning");
    $("scan-now").disabled = false;
    $("open-grid").disabled = false;
  }

  function exit() {
    if (!mode) return;
    stop();
    show("");
    if (session) T.setBase(session.base);
    session = null;
    $("finder-tab").focus({preventScroll:true});
  }

  function choose() {
    if ($("map").classList.contains("cave-picking") || !$("drawing").hidden) return;
    stop();
    const entering = !mode;
    if (entering) session = {base:T.baseName()};
    const center = map.getCenter();
    show("choose");
    if (entering) T.setBase(map.getZoom() < 13 ? "street" : "elevation");
    map.invalidateSize({pan:false});
    target();
    frameAt(center, map.getZoom());
  }

  // The card covers the bottom of the viewport. Centre the chosen point in the
  // visible square, including on short screens and after a jump in zoom.
  function frameAt(latlng, zoom) {
    if (map.getZoom()<13 && zoom >= 13 && T.baseName() === "street") T.setBase("elevation");
    const point = map.project(latlng,zoom).add([0,offset]);
    map.setView(map.unproject(point, zoom), zoom, {animate:false});
  }

  function target() {
    if (mode !== "choose" || task) return;
    const {x:width,y:height} = map.getSize();
    const bottom = $("scan-tools").offsetHeight + 58;
    const available = height - bottom;
    const sidePx = Math.max(48, Math.min(390, width - 54, available - 38));
    const mid = L.point(width/2,Math.max(28,available/2+6));
    offset = height/2 - mid.y;
    const center = map.containerPointToLatLng(mid).wrap();
    const metresPerPixel = Math.cos(center.lat*Math.PI/180)*40075016.68557849/(256 * 2**map.getZoom());
    const side = Math.round(sidePx*metresPerPixel);
    const frame = $("target-box");
    frame.style.width = frame.style.height = sidePx+"px";
    frame.style.top = mid.y+"px";
    frame.style.left = mid.x+"px";
    const broad = side > 1024;
    scan = broad ? {center} : terrain.plan(center.lat,center.lng,Math.max(16,side));
    $("scan-now").querySelector("span").textContent = broad ? "Zoom in" : "Scan area";
    $("scan-status").textContent = broad ? "Tap your area or zoom in to narrow the search." :
      "Move the map and zoom to frame your area.";
  }
  map.on("move zoom resize", target);
  // A status message can wrap. Recalculate only when the map itself changes,
  // so a failed or empty scan stays readable until the next deliberate move.
  function adjust() {
    if (mode !== "choose" || task) return;
    const message = $("scan-status").textContent;
    target();
    $("scan-status").textContent = message;
  }
  new ResizeObserver(adjust).observe($("scan-tools"));
  map.on("click", e => {
    if (mode !== "choose" || task) return;
    frameAt(e.latlng, Math.max(16,map.getZoom()));
  });

  function finish(grid, plan) {
    const leads = terrain.detect(grid);
    if (!leads.length) {
      $("scan-status").textContent = "No distinct leads here. Try a nearby area.";
      return;
    }
    leads.forEach((p,i) => {
      p.i = i;
      if (plan) p.at = plan.point(p.x+.5,p.y+.5);
    });
    last = {grid, leads, plan, title:plan ? "Terrain scan" : "Local terrain"};
    review(last);
  }

  async function run(file) {
    if (task) return;
    const area = scan;
    if (!file && !area.url) {
      frameAt(area.center, Math.min(18,Math.max(map.getZoom()+1,16)));
      return;
    }
    const job = task = new AbortController();
    const timer = setTimeout(()=>job.abort(), 35000);
    document.body.classList.add("scanning");
    $("scan-now").disabled = $("open-grid").disabled = true;
    $("scan-status").textContent = "Looking for possible entrances…";
    try {
      let grid;
      if (file) {
        if (file.size > 16*1024*1024) throw Error("Choose an ASCII grid under 16 MB.");
        grid = terrain.ascii(await file.text());
      } else {
        const r = await fetch(area.url, {credentials:"omit",referrerPolicy:"no-referrer",signal:job.signal});
        if (!r.ok) throw Error("USGS terrain is unavailable. Retry or open a local .asc grid.");
        grid = terrain.decode(await r.arrayBuffer(), area.side);
      }
      if (task !== job) return;
      finish(grid,file ? null : area);
    } catch (e) {
      if (task !== job) return;
      $("scan-status").textContent = job.signal.aborted ? "Scan timed out. Zoom in and retry." :
        e instanceof TypeError || e instanceof RangeError ? "Couldn’t read USGS terrain. Retry or use a local .asc grid." : e.message;
    } finally {
      clearTimeout(timer);
      if (task === job) stop();
    }
  }

  // Shade the measured surface directly. Never infer height from a shaded map tile.
  function relief(grid,p,span) {
    const {width:w,height:h,z,cell} = grid;
    const canvas = dom("canvas");
    const n = Math.max(20,Math.min(220,Math.round(span/cell)));
    canvas.width = canvas.height = n;
    const ctx = canvas.getContext("2d"), img = ctx.createImageData(n,n);
    for (let i=0; i<n*n; i++) {
      const x = p.x + i%n - (n>>1), y = p.y + Math.floor(i/n) - (n>>1);
      const a = y*w + x;
      if (x<1 || y<1 || x>=w-1 || y>=h-1 || !Number.isFinite(z[a])) continue;
      const dx = (z[a+1]-z[a-1])/cell, dy = (z[a+w]-z[a-w])/cell;
      const light = (dx*.53 + dy*.56 + .63) / Math.hypot(dx,dy,1);
      if (!Number.isFinite(light)) continue;
      const v = 28+Math.max(0,light)*218;
      img.data.set([v,v,v,255],i*4);
    }
    ctx.putImageData(img,0,0);
    return canvas;
  }

  function imageOf(p,close) {
    if (current.grid) return relief(current.grid,p,(close?2:5)*Math.max(12,Math.sqrt(p.area)));
    const img = dom("img");
    img.alt = "";
    img.src = "sections/s"+label(p.i)+(close?"-b.jpg":"-a.jpg");
    return img;
  }

  const visible = () => current.leads.filter(p=>!shortlist || p.saved);
  function review(result) {
    stop();
    current = result;
    shortlist = false;
    active = current.selected ?? current.leads[0];
    show("review");
    $("lead-source").textContent = current.title;
    $("close-view").hidden = !!current.plan;
    $("show-location").hidden = $("copy-location").hidden = !current.plan;
    $("lead-hint").textContent = current === sample ? "Example only · no location data" :
      "Possible entrance · unverified";
    draw();
    if (current.plan) {
      map.invalidateSize({pan:false});
      map.fitBounds(current.plan.bounds,{padding:[35,35],maxZoom:18,animate:false});
    }
    $("new-scan").focus({preventScroll:true});
  }

  function draw() {
    const list = visible(), saved = current.leads.filter(p=>p.saved).length;
    $("site-count").textContent = list.length + (list.length===1 ? " lead" : " leads");
    $("toggle-flagged").textContent = shortlist ? "Show all" : "Saved ("+saved+")";
    $("toggle-flagged").disabled = !saved;
    $("toggle-flagged").setAttribute("aria-pressed", String(shortlist));
    $("site-grid").replaceChildren();
    points.clearLayers();
    if (current.plan) {
      points.addTo(map);
      L.rectangle(current.plan.bounds,{weight:1, color:"#f2f8f8",opacity:.6,fill:false,
        dashArray:"5 7",pane:"leadResults",interactive:false}).addTo(points);
    }
    for (const p of list) {
      const button = dom("button","site-tile");
      button.setAttribute("aria-label","Lead "+label(p.i)+(p.saved?", saved":""));
      button.append(imageOf(p,false),dom("span","number",label(p.i)),dom("i","reticle"));
      if (p.saved) button.append(dom("span","saved-mark","★"));
      button.onclick = () => select(p,true);
      $("site-grid").append(button);
      p.button = button;
      if (!p.at) continue;
      const title = "Lead "+label(p.i);
      p.marker = L.marker(p.at,{title,alt:title,pane:"leadResults",bubblingMouseEvents:false,
        icon:L.divIcon({className:"finder-pin",html:label(p.i),iconSize:[30,30]})})
        .addTo(points).on("click",()=>select(p,false));
    }
    select(list.includes(active)?active:list[0],false);
  }

  function select(p,focus) {
    active = current.selected = p;
    for (const other of visible()) {
      other.button.setAttribute("aria-pressed",String(other===p));
      other.marker?.getElement()?.classList.toggle("chosen",other===p);
      other.marker?.setZIndexOffset(other===p?2000:0);
    }
    $("site-id").textContent = "Lead "+label(p.i);
    $("prev-site").disabled = $("next-site").disabled = visible().length<2;
    $("flag").textContent = p.saved ? "★ Saved" : "Save lead";
    $("flag").setAttribute("aria-pressed",String(!!p.saved));
    $("finder-note").textContent = "Saves last until your next successful scan.";
    if (!p.at) $("close-view").replaceChildren(imageOf(p,true),dom("i","reticle"));
    p.button.scrollIntoView({block:"nearest",inline:"nearest"});
    if (focus && p.at) map.setView(p.at,18,{animate:false});
  }
  function step(by) {
    const options = visible();
    select(options[(options.indexOf(active)+by+options.length)%options.length],true);
  }
  $("flag").onclick = () => {
    active.saved = !active.saved;
    if (!visible().length) shortlist = false;
    draw();
  };
  $("toggle-flagged").onclick = () => { shortlist = !shortlist; draw(); };
  $("prev-site").onclick = () => step(-1);
  $("next-site").onclick = () => step(1);
  $("show-location").onclick = () => select(active,true);
  $("copy-location").onclick = async () => {
    const text = active.at.map(n=>n.toFixed(6)).join(", ");
    try {
      await navigator.clipboard.writeText(text);
      $("finder-note").textContent = "Coordinates copied";
    } catch { $("finder-note").textContent = text; }
  };
  $("scan-end").onclick = $("close-review").onclick = exit;
  $("finder-tab").onclick = () => mode ? exit() : choose();
  $("scan-now").onclick = () => run(null);
  $("examples").onclick = () => review(sample);
  $("last-scan").onclick = () => review(last);
  $("new-scan").onclick = choose;
  $("open-grid").onclick = () => $("grid-file").click();
  $("grid-file").onchange = e => {
    const file = e.target.files[0];
    if (file) run(file);
    e.target.value = "";
  };
  $("map-tab").addEventListener("click",exit);
  document.querySelector(".brand").addEventListener("click",exit);
  window.addEventListener("hashchange",exit);
  window.addEventListener("keydown", e => {
    if (!mode || document.querySelector("dialog[open]") || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === "Escape") exit();
    if (mode==="review" && !e.target.closest("#map") && ["ArrowLeft","ArrowRight"].includes(e.key)) {
      e.preventDefault();
      step(e.key==="ArrowRight" ? 1 : -1);
    }
  });
  if (new URLSearchParams(location.search).has("finder") || document.body.hasAttribute("data-start-finder")) choose();
})();
