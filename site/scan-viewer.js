/* Local preview of sampled scan geometry. No external scripts or telemetry. */
(() => {
  const canvas = document.getElementById('scan-viewer');
  if (!canvas) return;
  const frame = document.getElementById('scan-frame');
  const status = document.getElementById('scan-status');
  const gl = canvas.getContext('webgl', {alpha: false, antialias: true});
  const controls = [...document.querySelectorAll('[data-scan-action]')];
  const initial = {yaw: 0.174533, pitch: 0.436332, distance: 3};
  let yaw = initial.yaw, pitch = initial.pitch, distance = initial.distance;
  let ready = false, count = 0, scheduled = false;
  const pointers = new Map();
  let pinch = 0;
  function fail(message) {
    ready = false;
    frame.classList.remove('scan-ready');
    status.textContent = message;
    controls.forEach(button => button.disabled = true);
  }
  if (!gl) { fail('3D is unavailable in this browser. Real scan preview shown.'); return; }
  function shader(type, source) {
    const result = gl.createShader(type);
    gl.shaderSource(result, source); gl.compileShader(result);
    if (!gl.getShaderParameter(result, gl.COMPILE_STATUS)) throw new Error('Shader unavailable');
    return result;
  }
  let program, position, color, projectionUniform, viewUniform, sizeUniform;
  try {
    program = gl.createProgram();
    gl.attachShader(program, shader(gl.VERTEX_SHADER, `
      attribute vec3 aPosition; attribute vec3 aColor;
      uniform mat4 uProjection; uniform mat4 uView; uniform float uSize;
      varying vec3 vColor;
      void main(){vec4 p=uView*vec4(aPosition,1.0);gl_Position=uProjection*p;
        gl_PointSize=clamp(uSize/max(-p.z,0.1),1.0,6.0);vColor=aColor;}`));
    gl.attachShader(program, shader(gl.FRAGMENT_SHADER, `
      precision mediump float; varying vec3 vColor;
      void main(){vec2 d=gl_PointCoord-vec2(0.5);if(dot(d,d)>0.25)discard;
        gl_FragColor=vec4(vColor,1.0);}`));
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error('Program unavailable');
    gl.useProgram(program);
    position = gl.getAttribLocation(program, 'aPosition'); color = gl.getAttribLocation(program, 'aColor');
    projectionUniform = gl.getUniformLocation(program, 'uProjection');
    viewUniform = gl.getUniformLocation(program, 'uView'); sizeUniform = gl.getUniformLocation(program, 'uSize');
    gl.clearColor(0.965, 0.961, 0.945, 1); gl.enable(gl.DEPTH_TEST);
  } catch (_) { fail('3D could not start. Real scan preview shown.'); return; }
  function draw() {
    scheduled = false; if (!ready) return;
    const rect = canvas.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
    const width = Math.max(1, Math.round(rect.width*dpr)), height = Math.max(1, Math.round(rect.height*dpr));
    if (canvas.width !== width || canvas.height !== height) { canvas.width = width; canvas.height = height; }
    gl.viewport(0, 0, width, height); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const f = 1/Math.tan(Math.PI/8), near = 0.05, far = 40;
    const projection = new Float32Array([f/(width/height),0,0,0, 0,f,0,0,
      0,0,(far+near)/(near-far),-1, 0,0,2*far*near/(near-far),0]);
    const sy=Math.sin(yaw), cy=Math.cos(yaw), sp=Math.sin(pitch), cp=Math.cos(pitch);
    const view = new Float32Array([cy,-sp*sy,cp*sy,0, 0,cp,sp,0,
      -sy,-sp*cy,cp*cy,0, 0,0,-distance,1]);
    gl.uniformMatrix4fv(projectionUniform,false,projection); gl.uniformMatrix4fv(viewUniform,false,view);
    gl.uniform1f(sizeUniform,6*dpr); gl.drawArrays(gl.POINTS,0,count);
  }
  function render() { if (!scheduled) { scheduled=true; requestAnimationFrame(draw); } }
  function zoom(factor) { distance=Math.max(1.5,Math.min(8,distance*factor)); render(); }
  function rotate(dx,dy) { yaw-=dx; pitch=Math.max(-1.4,Math.min(1.4,pitch+dy)); render(); }
  controls.forEach(button => button.addEventListener('click',() => {
    if (!ready) return;
    if (button.dataset.scanAction==='in') zoom(0.82);
    if (button.dataset.scanAction==='out') zoom(1.22);
    if (button.dataset.scanAction==='reset') { ({yaw,pitch,distance}=initial); render(); }
  }));
  canvas.addEventListener('pointerdown',event => {
    if (!ready || (event.pointerType==='mouse' && event.button!==0)) return;
    canvas.focus({preventScroll:true}); canvas.setPointerCapture(event.pointerId);
    pointers.set(event.pointerId,[event.clientX,event.clientY]); frame.classList.add('dragging');
    if (pointers.size===2) { const [a,b]=[...pointers.values()];pinch=Math.hypot(a[0]-b[0],a[1]-b[1]); }
  });
  canvas.addEventListener('pointermove',event => {
    const previous=pointers.get(event.pointerId); if (!previous) return;
    pointers.set(event.pointerId,[event.clientX,event.clientY]);
    if (pointers.size===1) rotate((event.clientX-previous[0])*0.009,(event.clientY-previous[1])*0.009);
    else if (pointers.size===2) { const [a,b]=[...pointers.values()];const next=Math.hypot(a[0]-b[0],a[1]-b[1]);if(pinch>0&&next>0)zoom(pinch/next);pinch=next; }
  });
  function release(event) { pointers.delete(event.pointerId);pinch=0;if(!pointers.size)frame.classList.remove('dragging'); }
  ['pointerup','pointercancel','lostpointercapture'].forEach(name=>canvas.addEventListener(name,release));
  canvas.addEventListener('wheel',event=>{if(!ready)return;event.preventDefault();zoom(Math.exp(Math.max(-100,Math.min(100,event.deltaY))*0.003));},{passive:false});
  canvas.addEventListener('keydown',event=>{
    if(!ready || event.altKey || event.ctrlKey || event.metaKey) return;
    const actions={ArrowLeft:()=>rotate(-0.12,0),ArrowRight:()=>rotate(0.12,0),ArrowUp:()=>rotate(0,0.12),ArrowDown:()=>rotate(0,-0.12),'+':()=>zoom(0.82),'=':()=>zoom(0.82),'-':()=>zoom(1.22),'0':()=>{({yaw,pitch,distance}=initial);render();}};
    if(actions[event.key]){event.preventDefault();actions[event.key]();}
  });
  canvas.addEventListener('webglcontextlost',event=>{event.preventDefault();fail('3D paused by the browser. Reload to resume; scan preview shown.');});
  new ResizeObserver(render).observe(frame);
  const embedded=document.getElementById('scan-points');
  const payload=embedded
    ? Promise.resolve().then(()=>Uint8Array.from(atob(embedded.textContent.trim()),char=>char.charCodeAt(0)).buffer)
    : fetch(canvas.dataset.src).then(response=>{if(!response.ok)throw new Error('Preview unavailable');return response.arrayBuffer();});
  payload
    .then(data=>{
      if (gl.isContextLost()) return;
      if (!data.byteLength || data.byteLength%16) throw new Error('Invalid preview');
      count=data.byteLength/16;
      const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,data,gl.STATIC_DRAW);
      gl.enableVertexAttribArray(position);gl.vertexAttribPointer(position,3,gl.FLOAT,false,16,0);
      gl.enableVertexAttribArray(color);gl.vertexAttribPointer(color,3,gl.UNSIGNED_BYTE,true,16,12);
      ready=true;frame.classList.add('scan-ready');controls.forEach(button=>button.disabled=false);
      status.textContent='Drag to turn · scroll or pinch to zoom';render();
    }).catch(()=>fail('3D preview could not load. Real scan image shown.'));
})();
