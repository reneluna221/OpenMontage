import {chromium} from '/home/user/OpenMontage/cloud-x/node_modules/playwright/index.mjs';
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/OpenMontage/projects/backrooms/hf/cover.html');await p.waitForTimeout(800);
await p.screenshot({path:'/home/user/OpenMontage/projects/backrooms/PORTADA_BACKROOMS_1080x1920.png'});await b.close();
