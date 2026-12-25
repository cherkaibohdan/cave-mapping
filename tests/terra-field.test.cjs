const {test} = require("node:test");
const assert = require("node:assert/strict");
const {ascii, detect, plan, decode} = require("../class-map/terrain.js");
function grid(n=64) {
  return {width:n,height:n,z:new Float32Array(n*n).fill(10),cell:1};
}
function pit(g,x,y,d=3) {
  const w = g.width;
  for (let r=-2; r<=2; r++) for (let c=-2; c<=2; c++)
    g.z[(y+r)*w+x+c] -= d*(1-Math.hypot(c,r)/3);
}

test("rank compact depressions by shape and depth, with no duplicate minimum",()=>{
  const g = grid();
  pit(g,12,13,1);
  pit(g,24,35,4);
  const result = detect(g);
  assert.deepEqual(result.map(({x,y,depth})=>[x,y,depth]),[[24,35,4],[12,13,1]]);
  assert.equal(g.z[35*64+24],6);
});
test("a continuous slope or a flat surface gives no leads",()=>{
  const g = grid();
  assert.deepEqual(detect(g),[]);
  g.z = g.z.map((v,i)=>i%64+Math.floor(i/64));
  assert.deepEqual(detect(g),[]);
});
test("open channels at edges and gaps do not become pits",()=>{
  const g = grid();
  pit(g,12,12);
  pit(g,21,21);
  for(let i=0;i<=12;i++) g.z[i*64+12] = 7;
  g.z[21*64+22] = NaN;
  assert.deepEqual(detect(g),[]);
  g.z.fill(NaN);
  assert.throws(()=>detect(g),/coverage/);
});
test("shallow dimples, single-pixel noise, flat ponds and narrow ditches are filtered",()=>{
  const g = grid();
  pit(g,7,8,.5);
  g.z[657] = -3;
  for(let i=20;i<30;i++) g.z.fill(6,i*64+25,i*64+34);
  for(let i=12;i<55;i++) g.z[40*64+i] = 6+i*.03;
  assert.deepEqual(detect(g),[]);
});
test("only one result per eight-metre neighbourhood, at most 24 leads",()=>{
  const g = grid(128);
  pit(g,10,10,2); pit(g,17,10,3);
  assert.equal(detect(g).length,1);
  for(let i=30;i<120;i+=14) for(let j=30;j<120;j+=14) pit(g,i,j);
  assert.equal(detect(g).length,24);
});
test("metre-based ASCII grids honour no-data and dimensions",()=>{
  const header = "NCOLS 16\nnrows 16\nxllcenter 0\nyllcenter 0\nCELLsize 2\nNODATA_value -9999\n";
  const nums = Array(256).fill("100");
  nums[4] = "-9999";
  const g = ascii(header + nums.join(" "));
  assert.equal(g.cell,2);
  assert.ok(Number.isNaN(g.z[4]));
  assert.throws(()=>ascii(header + "1"), /incomplete/);
  assert.throws(()=>ascii(header.replace("16","20000")), /16–1024/);
  assert.throws(()=>ascii(header+"invalid"), /Invalid/);
});
test("projected area, centre and pixel spacing match the scan frame",()=>{
  const area = plan(40,-100,320);
  const [lat,lng] = area.point(160,160);
  assert.ok(Math.abs(lat-40)<1e-10 && Math.abs(lng+100)<1e-10);
  assert.ok(area.bounds[0][0]>lat && area.bounds[0][1]<lng);
  assert.ok(Math.abs((area.point(160,159)[0]-lat)*111319.49-1)<.001);
  const query = new URL(area.url).searchParams;
  assert.equal(query.get("pixelType"),"F32");
  assert.equal(query.get("size"),"320,320");
  assert.equal(query.get("compression"),"None");
});
function tiff(g,le=true,tiles=false) {
  const n=g.width, start=192, data=new ArrayBuffer(start+4*g.z.length);
  const view = new DataView(data);
  function short(i,v){view.setUint16(i,v,le);}
  function long(i,v){view.setUint32(i,v,le);}
  short(0,le?0x4949:0x4d4d);short(2,42);long(4,8);
  const entries = [[256,n],[257,n],[258,32],[259,1],[277,1],[339,3],
    ...(tiles ? [[322,n],[323,n],[324,start],[325,4*n*n]] : [[273,start],[278,n],[279,4*n*n]])];
  short(8,entries.length);
  entries.forEach(([tag,value],i)=>{
    const k=10+12*i;
    short(k,tag);short(k+2,4);long(k+4,1);long(k+8,value);
  });
  g.z.forEach((v,i)=>view.setFloat32(start+4*i,v,le));
  return data;
}
test("a TIFF response becomes the same leads for strips, tiles and both byte orders",()=>{
  const g=grid();
  pit(g,28,34);
  g.z[1] = -3.4e38;
  for (const le of [true,false]) for(const tiles of [true,false]){
    const input = decode(tiff(g,le,tiles),64);
    assert.ok(Number.isNaN(input.z[1]));
    assert.deepEqual(detect(input).map(p=>[p.x,p.y]),[[28,34]]);
  }
});
test("do not silently scan JPEG, service error, wrong resolution or truncated TIFF",()=>{
  for(const data of [new ArrayBuffer(30),tiff(grid(20)), tiff(grid()).slice(0,80)])
    assert.throws(()=>decode(data,64));
});
