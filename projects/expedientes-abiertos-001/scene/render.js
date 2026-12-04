// uso: node render.js <outDir> <fps> <t0> <t1> <workers> [step]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [out,fps,t0,t1,nw,step]=[process.argv[2],+process.argv[3],+process.argv[4],+process.argv[5],+process.argv[6],+(process.argv[7]||1)];
fs.mkdirSync(out,{recursive:true});
const f0=Math.round(t0*fps),f1=Math.round(t1*fps);const frames=[];for(let f=f0;f<f1;f+=step)frames.push(f);
(async()=>{const b=await chromium.launch({args:['--disable-gpu']});
 await Promise.all(Array.from({length:nw},async(_,w)=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+path.resolve('index.html')+(process.env.NOFBI?'#nofbi':''));await p.waitForFunction('window.READY===true',null,{timeout:60000});
  for(let i=w;i<frames.length;i+=nw){const f=frames[i];const d=await p.evaluate(t=>{render(t);return cv.toDataURL('image/jpeg',0.92)},f/fps);
   fs.writeFileSync(path.join(out,'f'+String(f).padStart(6,'0')+'.jpg'),Buffer.from(d.split(',')[1],'base64'));}
  await p.close();}));await b.close();})();
