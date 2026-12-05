// Portada 1080x1920: renderiza coverArt() con Chromium (mismo motor que el video)
import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import {createRequire} from "node:module";
const req = createRequire("/home/user/OpenMontage/cloud-x/package.json"); const {chromium} = req("playwright");
const root = path.dirname(new URL(import.meta.url).pathname); const out = process.argv[2];
const mime={".html":"text/html",".woff2":"font/woff2",".otf":"font/otf",".jpg":"image/jpeg"};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split("?")[0]));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{"content-type":mime[path.extname(f)]||"application/octet-stream"});r.end(b)})});
await new Promise(r=>srv.listen(0,r));const br=await chromium.launch({args:["--no-sandbox"]});const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto(`http://localhost:${srv.address().port}/index.html`);await pg.waitForFunction(()=>window.ready);await pg.evaluate(()=>window.renderCover());
await pg.screenshot({path:out,type:"png"});await br.close();srv.close();
