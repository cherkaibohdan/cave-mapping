/* Surface analysis shared by the map and Node tests. All heights and distances in metres. */
(() => {
  "use strict";
  const service = "https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage";
  const MAX = 1024;

  // Same square-ground-cell projection as src/cavemap/leads/dem.py.
  function plan(lat, lng, side = 384) {
    const R = 6378137, rad = Math.PI / 180;
    const step = 1 / Math.cos(lat * rad);
    const left = R * lng * rad - side * step / 2;
    const top = R * Math.asinh(Math.tan(lat * rad)) + side * step / 2;
    function point(x, y) {
      return [Math.atan(Math.sinh((top - y * step) / R)) / rad, (left + x * step) / (R * rad)];
    }
    const params = new URLSearchParams({
      bbox: [left, top - side * step, left + side * step, top].map(v => v.toFixed(4)).join(","),
      bboxSR: "3857", imageSR: "3857", size: [side, side].join(","),
      pixelType: "F32", format: "tiff", compression: "None",
      interpolation: "RSP_BilinearInterpolation", f: "image"
    });
    return {url: service + "?" + params, side, point, bounds: [point(0,0), point(side,side)]};
  }

  // Bounded decoder for single-band 32-bit floating-point TIFF strips or tiles.
  // Request uncompressed pixels. Never interpret an RGB hillshade as elevation.
  function decode(buffer, side) {
    const fail = () => { throw Error("Expected an uncompressed, single-band 3DEP elevation grid."); };
    if (buffer.byteLength < 16 || buffer.byteLength > 16000000 || side > MAX) fail();
    const v = new DataView(buffer), le = v.getUint16(0) === 0x4949;
    const u16 = i => v.getUint16(i, le), u32 = i => v.getUint32(i, le);
    if ((!le && u16(0) !== 0x4d4d) || u16(2) !== 42) fail();
    const ifd = u32(4), count = u16(ifd), fields = {};
    if (count > 512) fail();
    for (let i = 0; i < count; i++) {
      const p = ifd + 2 + 12*i, type = u16(p+2), n = u32(p+4);
      if (![2,3,4].includes(type) || n > 16384) continue;
      const stride = type === 2 ? 1 : type === 3 ? 2 : 4;
      const first = n*stride <= 4 ? p+8 : u32(p+8);
      fields[u16(p)] = Array.from({length:n}, (_,k) => {
        const a = first + k*stride;
        return type === 2 ? v.getUint8(a) : type === 3 ? u16(a) : u32(a);
      });
    }
    const tag = k => fields[k]?.[0];
    if (tag(256) !== side || tag(257) !== side || tag(258) !== 32 || tag(339) !== 3 ||
      (tag(259) ?? 1) !== 1 || (tag(277) ?? 1) !== 1 || (tag(317) ?? 1) !== 1 ||
      (tag(274) ?? 1) !== 1) fail();
    const tiles = !!fields[324], w = tiles ? tag(322) : side;
    const h = tiles ? tag(323) : Math.min(tag(278) ?? side, side);
    const offsets = fields[tiles ? 324 : 273], sizes = fields[tiles ? 325 : 279];
    const nx = Math.ceil(side/w);
    if (!w || !h || offsets?.length !== nx*Math.ceil(side/h) || sizes?.length !== offsets.length) fail();
    const nodata = Math.fround(parseFloat(String.fromCharCode(...(fields[42113] || []))));
    const z = new Float32Array(side*side);
    for (let i = 0; i < z.length; i++) {
      const x = i%side, y = Math.floor(i/side);
      const block = Math.floor(y/h)*nx + Math.floor(x/w);
      const p = ((y%h)*w + x%w)*4;
      if (p+4 > sizes[block]) fail();
      const a = v.getFloat32(offsets[block] + p, le);
      z[i] = a !== nodata && a >= -500 && a < 9000 ? a : NaN;
    }
    return {z, width:side, height:side, cell:1};
  }

  // Accept local ASCII grids independently of the network or a Terra account.
  function ascii(text) {
    const header = {};
    let pos = 0;
    const line = /\s*(ncols|nrows|cellsize|[xy]ll(?:corner|center)|nodata_value)\s+(\S+)/iy;
    for (;;) {
      line.lastIndex = pos;
      const m = line.exec(text);
      if (!m) break;
      header[m[1].toLowerCase()] = Number(m[2]);
      pos = line.lastIndex;
    }
    const {ncols:width, nrows:height, cellsize:cell, nodata_value:missing} = header;
    if (![width,height].every(n => Number.isInteger(n) && n>=16 && n<=MAX) || !(cell>=0.05 && cell<=30))
      throw Error("Choose a 16–1024 cell ASCII grid with metre units and a valid cell size.");
    const z = new Float32Array(width*height);
    let i = 0;
    for (const [word] of text.slice(pos).matchAll(/\S+/g)) {
      const n = Number(word);
      if (i >= z.length || !Number.isFinite(n)) throw Error("Invalid elevation grid values.");
      z[i++] = n === missing || n < -500 || n > 9000 ? NaN : n;
    }
    if (i !== z.length) throw Error("The elevation grid is incomplete.");
    return {z,width,height,cell};
  }

  // Priority flood from all open boundaries. The first escape route to a cell
  // gives its spill elevation. Missing pixels act as drains, not deep pits.
  function detect({z, width:w, height:h, cell}) {
    const N = z.length, spill = z.slice(), seen = new Uint8Array(N), heap = new Uint32Array(N);
    const steps = [-1,1,-w,w,-w-1,-w+1,w-1,w+1];
    let end = 0;
    function add(k, level) {
      seen[k] = 1;
      spill[k] = level;
      let i = end++;
      while (i) {
        const p = (i-1)>>1;
        if (spill[heap[p]] <= level) break;
        heap[i] = heap[p];
        i = p;
      }
      heap[i] = k;
    }
    function pop() {
      const k = heap[0], last = heap[--end];
      let i = 0;
      while (2*i+1 < end) {
        let j = 2*i+1;
        if (j+1 < end && spill[heap[j+1]] < spill[heap[j]]) j++;
        if (spill[heap[j]] >= spill[last]) break;
        heap[i] = heap[j];
        i = j;
      }
      heap[i] = last;
      return k;
    }
    let valid = 0;
    for (let k = 0; k < N; k++) {
      if (!Number.isFinite(z[k])) { seen[k] = 1; continue; }
      valid++;
      if (k < w || k>=N-w || k%w===0 || k%w===w-1 || steps.some(d=> !Number.isFinite(z[k+d]))) add(k,z[k]);
    }
    if (!valid) throw Error("No terrain coverage here. Try another area.");
    while (end) {
      const k = pop();
      for (const d of steps) {
        const a = k+d;
        // All edges were seeded, so a wrapped neighbour is already visited.
        if (a>=0 && a<N && !seen[a]) add(a,Math.max(spill[k],z[a]));
      }
    }
    const results = [];
    seen.fill(0);
    // Reuse the heap as a queue to group flooded pixels into one lead per basin.
    for (let k = 0; k < N; k++) {
      if (seen[k] || !(spill[k] - z[k] > .05)) continue;
      let bottom = k, size = 1, core = 0, perimeter = 0;
      seen[k] = 1;
      heap[0] = k;
      for (let i = 0; i < size; i++) {
        const a = heap[i];
        if (z[a] < z[bottom]) bottom = a;
        if (spill[a] - z[a] > .25) core++;
        for (const d of steps) {
          const j = a+d;
          if ((Math.abs(d) === 1 || Math.abs(d) === w) && !(spill[j] - z[j] > .05)) perimeter++;
          if (!seen[j] && spill[j] - z[j] > .05) {
            heap[size++] = j;
            seen[j] = 1;
          }
        }
      }
      const depth = spill[bottom]-z[bottom], area = size*cell*cell;
      if (depth < .6 || core < 3 || area < 3 || area > 5000) continue;
      let flat = 0;
      for (let i = 0; i < size; i++) if (z[heap[i]] - z[bottom] <= .02) flat++;
      // Skip flat pond-like floors and long, thin drainage features.
      if (flat >= 6 && flat >= size * .25) continue;
      const compactness = 4 * Math.PI * size / (perimeter * perimeter);
      if (compactness < .12) continue;
      const steepness = depth / (2 * Math.sqrt(area / Math.PI));
      const rank = Math.min(depth/4,1) + Math.min(steepness*4,1) + compactness;
      results.push({x:bottom%w, y:Math.floor(bottom/w), depth, area, rank});
    }
    const leads = [];
    for (const item of results.sort((a,b)=>b.rank-a.rank || b.depth-a.depth)) {
      if (!leads.some(p=>Math.hypot(p.x-item.x, p.y-item.y)*cell < 8)) leads.push(item);
      if (leads.length === 24) break;
    }
    return leads;
  }

  const api = {plan, decode, ascii, detect};
  if (typeof module !== "undefined") module.exports = api;
  else window.TerraTerrain = api;
})();
