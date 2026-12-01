// Portada vertical 1080×1920: fotograma limpio de la erupción + título (Manrope/Inter). uso: node make_cover.mjs <salida.png>
import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import {createRequire} from "node:module"; import {fileURLToPath} from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)); const root = path.resolve(here, "../../cloud-x"); const req = createRequire(path.join(root, "package.json")); const {chromium} = req("playwright");
const mime = {".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".woff2": "font/woff2", ".otf": "font/otf", ".png": "image/png"};
const srv = http.createServer((q, res) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); fs.readFile(f, (e, b) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, {"content-type": mime[path.extname(f)] || "application/octet-stream"}); res.end(b); }); });
await new Promise((r) => srv.listen(0, r)); const port = srv.address().port;
const br = await chromium.launch({args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--no-sandbox"]});
const pg = await br.newPage({viewport: {width: 1080, height: 1920}}); await pg.addInitScript(() => { window.__noOverlay = true; });
await pg.goto(`http://localhost:${port}/scenes/magnetar_2004/index.html`); await pg.waitForFunction(() => window.ready, null, {timeout: 120000});
await pg.evaluate(() => window.renderAt(57.8)); const bg = await pg.evaluate(() => document.getElementById("out").toDataURL("image/jpeg", 0.95));
await pg.setContent(`<style>@font-face{font-family:Manrope;font-weight:700;src:url(http://localhost:${port}/fonts/manrope-latin-700-normal.woff2)}@font-face{font-family:Inter;src:url(http://localhost:${port}/fonts/Inter-Regular.otf)}
body{margin:0;width:1080px;height:1920px;background:#000 url(${bg});position:relative;overflow:hidden;color:#EEF2FF}
.s{position:absolute;inset:0;background:linear-gradient(180deg,rgba(2,3,10,.82) 0,rgba(2,3,10,0) 36%,rgba(2,3,10,0) 55%,rgba(2,3,10,.88) 100%)}
.k{position:absolute;left:90px;top:190px;font:400 28px Inter;letter-spacing:7px;color:#FF5FB0;text-transform:uppercase}
h1{position:absolute;left:90px;top:1180px;width:880px;margin:0;font:700 112px/1.0 Manrope;letter-spacing:-2px;text-shadow:0 4px 40px rgba(0,0,0,.7)}
h1 em{font-style:normal;color:#FFC8E6}.f{position:absolute;left:90px;top:1500px;font:400 30px Inter;letter-spacing:3px;color:rgba(220,226,255,.8)}</style>
<div class=s></div><div class=k>SGR 1806-20 · 27 · 12 · 2004</div><h1>El día que una <em>estrella muerta</em> golpeó la Tierra</h1><div class=f>ARCHIVO NEXO</div>`, {waitUntil: "networkidle"});
await pg.evaluate(() => document.fonts.ready); await pg.screenshot({path: process.argv[2]}); await br.close(); srv.close(); console.log("portada →", process.argv[2]);
