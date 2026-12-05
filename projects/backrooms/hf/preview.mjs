import {chromium} from '/home/user/OpenMontage/cloud-x/node_modules/playwright/index.mjs';
import fs from 'fs';
const [,,id,...ts]=process.argv;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.addInitScript(()=>{window.__timelines={}});await p.goto('file:///home/user/OpenMontage/projects/backrooms/hf/compositions/'+id+'.html');
await p.waitForTimeout(800);
for(const t of ts){await p.evaluate(t=>{window.__timelines[Object.keys(window.__timelines)[0]].seek(t)},parseFloat(t));await p.waitForTimeout(150);
 await p.screenshot({path:`/tmp/pv_${id}_${t}.png`,scale:'css'});}
await b.close();
