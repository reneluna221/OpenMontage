import http from 'http'; import fs from 'fs'; import path from 'path';
import { createRequire } from 'module'; const require=createRequire('/opt/node-tools/node_modules/');
const { chromium } = require('playwright');
const root=path.resolve(process.argv[2]); // project dir
const args=process.argv.slice(3);
const fps=30, total=+(args.find(a=>a.startsWith('--dur='))||'--dur=140').slice(6);
const workers=+(args.find(a=>a.startsWith('--w='))||'--w=4').slice(4);
const out=path.join(root,'work/frames'); fs.mkdirSync(out,{recursive:true});
const test=(args.find(a=>a.startsWith('--test='))||'').slice(7);
const mime={'.html':'text/html','.jpg':'image/jpeg','.woff2':'font/woff2','.otf':'font/otf','.js':'text/javascript'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);const p=(u.startsWith('/src/')||u.startsWith('/work/'))?path.join(root,u):path.join(root,'scene',u);const f=path.normalize(p);if(!f.startsWith(root)||!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',mime[path.extname(f)]||'application/octet-stream');fs.createReadStream(f).pipe(r)}).listen(0);
await new Promise(r=>srv.on('listening',r)); const port=srv.address().port;
const br=await chromium.launch({args:['--no-sandbox','--disable-gpu']});
async function mk(){const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>{if(m.type()==='error')console.log('CON',m.text())});await pg.goto(`http://localhost:${port}/index.html`);await pg.evaluate(()=>window.ready);return pg}
let list;
if(test) list=test.split(',').map(s=>Math.round(+s*fps)); else list=[...Array(Math.round(total*fps)).keys()];
const pages=await Promise.all([...Array(workers)].map(mk));
let idx=0,done=0;const t0=Date.now();
await Promise.all(pages.map(async pg=>{while(true){const i=idx++;if(i>=list.length)break;const n=list[i];
  const f=path.join(out,`${String(n).padStart(5,'0')}.jpg`); if(!test&&fs.existsSync(f)&&fs.statSync(f).size>5000){done++;continue}
  await pg.evaluate(t=>window.renderAt(t),n/fps);
  await pg.locator('#c').screenshot({path:f,type:'jpeg',quality:90});
  done++; if(done%100===0)console.log(done,'/',list.length,((Date.now()-t0)/1000).toFixed(0)+'s');}}));
await br.close();srv.close();console.log('done',((Date.now()-t0)/1000).toFixed(0)+'s');
