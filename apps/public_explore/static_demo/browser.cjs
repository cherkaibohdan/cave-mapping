// Serve only the generated assets on loopback and exercise the public UI at a phone viewport.
// Pass the generated folder. Set PLAYWRIGHT_PATH and CHROME_BIN when using bundled browsers.
const fs = require("node:fs/promises");
const http = require("node:http");
const path = require("node:path");
const {strict: assert} = require("node:assert");
const {chromium} = require(process.env.PLAYWRIGHT_PATH || "playwright");
const root = path.resolve(process.argv[2]);
const mime = {".html":"text/html",".js":"text/javascript",".css":"text/css",".png":"image/png",".bin":"application/octet-stream"};
const server = http.createServer(async (req,res) => {
  const pathname = new URL(req.url,"http://localhost").pathname;
  const file = path.resolve(root,"."+ (pathname === "/" ? "/index.html" : pathname));
  if (!file.startsWith(root+path.sep)) {res.writeHead(404).end(); return;}
  try {const bytes = await fs.readFile(file); res.writeHead(200,{"Content-Type":mime[path.extname(file)] || "text/plain"}).end(bytes);}
  catch {res.writeHead(404).end();}
});
(async () => {
  await new Promise(resolve => server.listen(0,"127.0.0.1",resolve));
  const origin = "http://127.0.0.1:" + server.address().port;
  const browser = await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN || undefined});
  try {
    const page = await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});
    const errors = [], bad = [];
    page.on("pageerror",e => errors.push(e.message));
    page.on("response",r => {if(r.url().startsWith(origin) && r.status() >= 400) bad.push(r.url());});
    await page.route("**/*", route => route.request().url().startsWith(origin) ? route.continue() : route.abort());
    await page.goto(origin,{waitUntil:"domcontentloaded"});
    await page.locator("#catalog-list .hl-card").first().waitFor();
    await page.locator("#search").fill("Turbotville");
    await page.locator("#source-areas-list a", {hasText:"Turbotville Cave"}).first().click();
    await page.locator("#detail h2", {hasText:"Turbotville Cave"}).waitFor();
    await page.locator("#detail summary", {hasText:"Sources and location estimate"}).click();
    assert.ok(await page.locator("#detail .source-citation a").count());
    await page.getByRole("button",{name:"Back",exact:true}).click();
    await page.locator("#search").fill("Carlsbad");
    await page.locator("#catalog-list .catalog-card a").first().click();
    await page.locator("#detail a",{hasText:"View source record"}).waitFor();
    const hash = await page.evaluate(() => location.hash);
    assert.ok(hash.startsWith("#/catalog/"),hash);
    await page.reload({waitUntil:"domcontentloaded"});
    await page.locator("#detail a",{hasText:"View source record"}).waitFor();
    await page.locator("#layer-info").click();
    await page.locator("#catalog-sources p",{hasText:"262,221"}).waitFor();
    assert.deepEqual(errors,[]); assert.deepEqual(bad,[]);
    console.log("390×844 Chromium: initial highlights, circle search/citation, catalog search/detail, refreshed deep link, credits; no application exceptions or same-origin HTTP errors.");
  } finally {await browser.close();}
})().catch(e => {console.error(e);process.exitCode=1;}).finally(() => server.close());
