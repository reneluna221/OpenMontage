// Render determinista de una escena Three.js: Chromium headless (SwiftShader) en paralelo → JPEG → FFmpeg.
// uso: node render.mjs <escena> [--out archivo.mp4] [--workers 4] [--audio archivo.wav] [--frames a-b] [--test t1,t2,..]
//      node render.mjs <carpeta-escena-idea-to-3d> --driver i3d --duration 12 --fps 30 --size 1080x1920 [--out ...]   (escenas de ANVEAI/idea-to-3d: ?capture=1 + window.__setTime(t))
import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import {spawnSync} from "node:child_process"; import {createRequire} from "node:module"; import {fileURLToPath} from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)); const req = createRequire(import.meta.url);
let chromium; try { ({chromium} = req("playwright")); } catch { ({chromium} = createRequire("/usr/lib/node_modules/")("playwright")); }
const a = process.argv.slice(2); const scene = a[0]; const opt = (k, d) => { const i = a.indexOf("--" + k); return i < 0 ? d : a[i + 1]; };
const driver = opt("driver", "three"); const [sw, sh] = opt("size", "1080x1920").split("x").map(Number);
const TL = driver === "i3d" ? {fps: +opt("fps", 30), duration: +opt("duration", 12), width: sw, height: sh} : JSON.parse(fs.readFileSync(path.join(here, "scenes", scene, "timeline.json"))); const fps = TL.fps; const total = Math.round(TL.duration * fps);
const root = driver === "i3d" ? path.resolve(scene) : here; const pageUrl = driver === "i3d" ? "/index.html?capture=1" : `/scenes/${scene}/index.html`; const sceneName = driver === "i3d" ? path.basename(root) : scene;
const workers = +opt("workers", 4); const out = path.resolve(opt("out", path.join(here, "out", sceneName + ".mp4"))); const framesDir = path.join(here, "frames", sceneName); fs.mkdirSync(framesDir, {recursive: true}); fs.mkdirSync(path.dirname(out), {recursive: true});
const mime = {".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".json": "application/json", ".woff2": "font/woff2", ".otf": "font/otf", ".glb": "model/gltf-binary", ".png": "image/png", ".jpg": "image/jpeg"};
const srv = http.createServer((q, res) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); if (!f.startsWith(root)) { res.writeHead(403); return res.end(); } fs.readFile(f, (e, b) => { if (e) { res.writeHead(404); return res.end(); } res.writeHead(200, {"content-type": mime[path.extname(f)] || "application/octet-stream"}); res.end(b); }); });
await new Promise((r) => srv.listen(0, r)); const port = srv.address().port;
const evalExpr = opt("eval", null);
const test = opt("test", null); let list; if (test) list = test.split(",").map((s) => Math.round(+s * fps)); else { const [x, y] = opt("frames", `0-${total - 1}`).split("-").map(Number); list = Array.from({length: y - x + 1}, (_, i) => x + i); }
const args = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--no-sandbox"];
if (evalExpr) { const br = await chromium.launch({args}); const pg = await br.newPage({viewport: {width: TL.width, height: TL.height}}); await pg.goto(`http://localhost:${port}${pageUrl}`); await pg.waitForFunction(() => window.ready || (window.__i3d && window.__i3d.ready), null, {timeout: 120000}); console.log(JSON.stringify(await pg.evaluate(evalExpr))); await br.close(); srv.close(); process.exit(0); }
const t0 = Date.now(); let done = 0;
async function worker(id) {
  const br = await chromium.launch({args}); const pg = await br.newPage({viewport: {width: TL.width, height: TL.height}});
  pg.on("pageerror", (e) => console.error("pageerror:", e.message)); pg.on("console", (m) => { if (m.type() === "error") console.error("console:", m.text()); });
  await pg.goto(`http://localhost:${port}${pageUrl}`); await pg.waitForFunction(() => window.ready || (window.__i3d && window.__i3d.ready), null, {timeout: 120000});
  for (let k = id; k < list.length; k += workers) { const f = list[k]; await pg.evaluate((t) => (window.renderAt ? window.renderAt(t) : window.__setTime(t)), f / fps); await pg.screenshot({path: path.join(framesDir, String(f).padStart(5, "0") + ".jpg"), type: "jpeg", quality: 95}); done++; if (done % 20 === 0) console.log(`frames ${done}/${list.length} · ${((Date.now() - t0) / 1000).toFixed(0)} s`); }
  await br.close();
}
await Promise.all(Array.from({length: Math.min(workers, list.length)}, (_, i) => worker(i))); srv.close();
if (test) { console.log("test frames en", framesDir); process.exit(0); }
const audio = opt("audio", null); const ff = ["-y", "-v", "error", "-framerate", String(fps), "-i", path.join(framesDir, "%05d.jpg")];
if (audio) ff.push("-i", audio);
ff.push("-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709");
if (audio) ff.push("-c:a", "aac", "-b:a", "256k", "-shortest"); ff.push("-movflags", "+faststart", out);
const r = spawnSync("ffmpeg", ff, {stdio: "inherit"}); console.log(r.status === 0 ? `OK → ${out}` : "ffmpeg falló");
