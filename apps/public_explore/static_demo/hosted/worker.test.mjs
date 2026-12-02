import assert from "node:assert/strict";
import {DatabaseSync} from "node:sqlite";
import {readFileSync} from "node:fs";
import {test} from "node:test";
import worker from "./worker.mjs";

// Use real SQLite constraints and transactions behind the D1 interface.
function fixture() {
  const sql = new DatabaseSync(":memory:");
  sql.exec(readFileSync(new URL("./0000_workspace.sql",import.meta.url),"utf8"));
  const DB = {
    prepare(query) {
      const statement = sql.prepare(query);
      return {bind(...args) {
        return {first:()=>statement.get(...args), all:()=>({results:statement.all(...args)}),
          run:()=>({meta:{changes:statement.run(...args).changes}})};
      }};
    },
    batch(ops) {
      sql.exec("BEGIN");
      try { const results=ops.map(op=>op.run()); sql.exec("COMMIT"); return results; }
      catch(e) {sql.exec("ROLLBACK"); throw e;}
    }
  };
  const bytes=new Map();
  const BUCKET={put:(k,v)=>bytes.set(k,v),delete:k=>bytes.delete(k),
    get:k=>bytes.has(k)?{body:bytes.get(k)}:null};
  return {DB,BUCKET};
}

test("private file lifecycle, owner isolation, recovery rotation, transfer and replay",async()=>{
  const env=fixture(), origin="https://terra.example";
  function call(owner,path="",method="GET",body,custom={}) {
    const headers={Origin:origin,"X-Terra-Request":"workspace",...custom};
    if(owner){headers["oai-authenticated-user-id"]=owner;headers["oai-authenticated-user-email"]=owner+"@example.test";}
    if(body && !(body instanceof FormData)){headers["Content-Type"]="application/json";body=JSON.stringify(body);}
    return worker.fetch(new Request(origin+"/api/workspace"+path,{method,headers,body}),env);
  }
  function form(name="observation.txt",text="Survey note") {
    const data=new FormData();data.append("file",new Blob([text]),name);data.append("place","Turbotville");return data;
  }
  assert.deepEqual(await (await call(null)).json(),{user:null});
  assert.equal((await call(null,"/files","POST",form())).status,401);
  assert.equal((await call("a","/files","POST",form(),{Origin:"https://elsewhere.test"})).status,403);
  assert.equal((await call("a","/files","POST",form("bad.png"))).status,415);
  const uploaded=await call("a","/files","POST",form()); assert.equal(uploaded.status,201);
  const path="/files/"+(await uploaded.json()).id;
  const download=await call("a",path); assert.equal(await download.text(),"Survey note");
  assert.match(download.headers.get("Content-Disposition"),/attachment/);
  assert.match(download.headers.get("Cache-Control"),/no-store/);
  for(const method of ["GET","DELETE"]){
    assert.equal((await call("b",path,method)).status,404);
    assert.equal((await call(null,path,method)).status,401);
  }
  const old=(await (await call("a","/recovery-key","POST")).json()).code;
  const code=(await (await call("a","/recovery-key","POST")).json()).code;
  assert.equal((await call("b","/recover","POST",{code:old})).status,409);
  await call("c","/files","POST",form());
  assert.equal((await call("c","/recover","POST",{code})).status,409);
  assert.equal((await call("b","/recover","POST",{code})).status,200);
  assert.equal((await call("c","/recover","POST",{code})).status,409);
  assert.equal((await call("a",path)).status,404);
  assert.equal((await (await call("a")).json()).files.length,0);
  const restored=await (await call("b")).json();
  assert.equal(restored.recovery_configured,false);assert.equal(restored.files[0].place,"Turbotville");
  assert.equal(await (await call("b",path)).text(),"Survey note");
  assert.equal((await call("b",path,"DELETE")).status,200);
  assert.equal((await call("b",path)).status,404);
  assert.equal((await (await call("c")).json()).files.length,1);
  const secondFile=(await (await call("c")).json()).files[0];
  const remove=env.BUCKET.delete;
  env.BUCKET.delete=()=>{throw new Error("temporary storage failure");};
  assert.equal((await call("c","/files/"+secondFile.id,"DELETE")).status,503);
  env.BUCKET.delete=remove;
  assert.equal((await (await call("c")).json()).files.length,0);
  assert.equal((await call("c","/files/"+secondFile.id)).status,404);

  const put=env.BUCKET.put;
  let interruptedKey;
  env.BUCKET.put=(key,bytes)=>{
    interruptedKey=key;
    put(key,bytes);
    throw new Error("write acknowledgement lost");
  };
  assert.equal((await call("b","/files","POST",form())).status,503);
  assert.equal((await (await call("b")).json()).files.length,0);
  assert.ok(env.BUCKET.get(interruptedKey));
  await env.DB.prepare("UPDATE terra_files SET created=? WHERE state='uploading'").bind("2000-01-01T00:00:00.000Z").run();
  assert.equal((await (await call("b")).json()).files.length,0);
  assert.equal(env.BUCKET.get(interruptedKey),null);
  env.BUCKET.put=put;
  assert.equal((await call("b","/files","POST",form())).status,201);
});
