# ---------- C1 · gancho + foto original (0–15.6) ----------
page('c1',15.6,'''
#scr{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#050403;opacity:0}
#hook{left:70px;top:1090px;width:900px;font-size:104px;line-height:1.02;opacity:0;text-shadow:0 4px 40px rgba(0,0,0,.8)}
#brand{left:70px;top:150px;font:700 24px/1 Inter,sans-serif;letter-spacing:8px;color:var(--cream2);opacity:0}
#card{left:60px;top:470px;width:960px;height:735px;background:#e8dfbd;opacity:0;box-shadow:0 30px 100px rgba(0,0,0,.7)}
#card img{position:absolute;left:30px;top:30px;width:900px;height:675px;object-fit:cover;filter:contrast(1.04) saturate(.95)}
#cap{left:70px;top:398px;font:700 38px/1 Inter,sans-serif;letter-spacing:3px;color:var(--cream);opacity:0}
.lab{position:absolute;font:700 27px/1 Inter,sans-serif;letter-spacing:4px;color:var(--cream);background:rgba(10,9,6,.85);padding:11px 16px;border-left:4px solid var(--yel);opacity:0;white-space:nowrap}
''','''
<div id="scr"></div>
<div id="brand" class="abs">ARCHIVO NEXO</div>
<div id="hook" class="abs h">¿Dónde está<br>este lugar?</div>
<div id="card" class="abs"><img src="../assets/DSC00161.jpg"/></div>
<div class="chip real" id="chip" style="opacity:0">EVIDENCIA REAL</div>
<div id="cap" class="abs">DSC00161.jpg</div>
<svg id="svg" style="position:absolute;left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920"><g stroke="#D8C75A" stroke-width="3" fill="none"><circle id="d1" cx="455" cy="553" r="12"/><path id="l1" d="M455 541 L455 428" pathLength="1" stroke-dasharray="1"/><circle id="d2" cx="470" cy="660" r="12"/><path id="l2" d="M470 672 L470 1278 L530 1278" pathLength="1" stroke-dasharray="1"/><circle id="d3" cx="821" cy="831" r="12"/><path id="l3" d="M821 843 L821 1345 L770 1345" pathLength="1" stroke-dasharray="1"/></g></svg>
<div id="a1" class="lab" style="left:360px;top:392px">LUCES FLUORESCENTES</div>
<div id="a2" class="lab" style="left:530px;top:1250px">HABITACIONES VACÍAS</div>
<div id="a3" class="lab" style="left:400px;top:1318px">PAREDES AMARILLENTAS</div>
''','''
['#d1','#d2','#d3'].forEach(s=>gsap.set(s,{opacity:0}));['#l1','#l2','#l3'].forEach(s=>gsap.set(s,{strokeDashoffset:1}));
fxSetup(tl,D,{flick:[5.25,5.4],fin:.15,fout:.5});
tl.fromTo('#brand',{opacity:0},{opacity:.8,duration:.8},.6)
 .fromTo('#hook',{opacity:0,y:30},{opacity:1,y:0,duration:.9,ease:'power3.out'},1.9).to('#hook',{opacity:0,duration:.35},5.0)
 .to('#scr',{opacity:.80,duration:.5},5.0)
 .fromTo('#card',{opacity:0,scale:1.07,y:20},{opacity:1,scale:1,y:0,duration:.55,ease:'power3.out'},5.3)
 .to('#chip',{opacity:1,duration:.4},5.7).to('#cap',{opacity:1,duration:.4},5.8).to('#card',{scale:1.025,duration:9,ease:'none'},6.0);
[['#d1','#l1','#a1',11.0],['#d2','#l2','#a2',8.3],['#d3','#l3','#a3',6.7]].forEach(([d,l,a,t])=>{tl.to(d,{opacity:1,duration:.2},t);lineDraw(tl,l,t+.1,.6);tl.fromTo(a,{opacity:0,x:-16},{opacity:1,x:0,duration:.4},t+.45)});
tl.to(['#d1','#d2','#d3','#l1','#l2','#l3','#a1','#a2','#a3'],{opacity:0,duration:.5},14.2);
''')

# ---------- C2 · 2019, foro, ficción, laberinto (15.6–31.0) ----------
page('c2',15.4,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#2a2511 0%,#14110a 55%,#0a0906 100%)}
#yr{left:60px;top:250px;font-size:230px;line-height:1;letter-spacing:-6px;color:var(--cream);opacity:0}
#thr{left:70px;top:590px;width:890px;height:700px;background:#17140c;border:2px solid rgba(191,180,138,.35);opacity:0}
#thr .hd{position:absolute;left:28px;top:22px;font:400 26px/1 Inter,sans-serif;color:var(--cream2)}
#thr .tt{position:absolute;left:28px;top:62px;width:830px;font:700 34px/1.15 Manrope,sans-serif;color:var(--cream)}
#thr img{position:absolute;left:28px;top:170px;width:360px;height:270px;object-fit:cover}
#thr .bars{position:absolute;left:410px;top:176px}
#thr .bars i{display:block;height:14px;margin-bottom:18px;background:rgba(191,180,138,.28);border-radius:7px}
#rep{position:absolute;left:28px;top:470px;width:830px;height:200px;border-left:5px solid var(--red);background:#1f1a10;padding:22px 26px}
#rep .a{font:400 22px/1 Inter,sans-serif;color:var(--cream2);margin-bottom:12px}
#rep .q{font:400 33px/1.3 Inter,sans-serif;color:var(--cream)}
#maze{left:-1380px;top:-1900px;width:3840px;height:5760px;opacity:0;transform-origin:50% 50%}
#tt2{left:70px;top:1210px;width:900px;font-size:92px;line-height:1.02;opacity:0;text-shadow:0 4px 40px #000}
#srcl{top:1420px;opacity:0}
''','''
<div class="bgd"></div>
<div id="maze" class="abs"><svg id="mz" width="3840" height="5760" viewBox="0 0 3840 5760"><path id="mzp" fill="none" stroke="#D8C75A" stroke-opacity=".5" stroke-width="5" stroke-linecap="square"/></svg></div>
<div id="yr" class="abs h">2019</div>
<div id="thr" class="abs"><div class="hd">Anónimo · 12 may 2019 · hilo de un foro anónimo</div><div class="tt">«Publica imágenes inquietantes que se sientan raras»</div><img src="../assets/DSC00161.jpg"/><div class="bars"><i style="width:380px"></i><i style="width:300px"></i><i style="width:340px"></i><i style="width:220px"></i><i style="width:360px"></i></div><div id="rep"><div class="a">Respuesta anónima · 13 may 2019 · traducción propia</div><div class="q" id="q"></div></div></div>
<div class="chip rec" id="c1" style="opacity:0">RECREACIÓN EDITORIAL</div>
<div class="chip fic" id="c2" style="opacity:0">FICCIÓN</div>
<div id="tt2" class="abs h">Un laberinto<br>infinito.</div>
<svg id="pulse" style="position:absolute;left:0;top:0;opacity:0" width="1080" height="1920" viewBox="0 0 1080 1920"><circle id="pd" cx="540" cy="860" r="14" fill="#EFE6C4"/><circle id="pr" cx="540" cy="860" r="14" fill="none" stroke="#EFE6C4" stroke-width="3"/></svg>
<div id="srcl" class="src">Cita y fecha del hilo: Wisconsin Frights (2024). Esta interfaz es una recreación editorial, no una captura real.</div>
''','''
// laberinto generado (semilla fija)
(function(){const r=seeded(42);let d='';const c=60,W=64,H=96;
 for(let y=0;y<=H;y++)for(let x=0;x<W;x++){if(r()<.5){d+='M'+(x*c)+' '+(y*c)+'h'+c}}
 for(let x=0;x<=W;x++)for(let y=0;y<H;y++){if(r()<.5){d+='M'+(x*c)+' '+(y*c)+'v'+c}}
 document.getElementById('mzp').setAttribute('d',d)})();
fxSetup(tl,D,{flick:[8.0,11.45],fin:.5,fout:.5});
tl.fromTo('#yr',{opacity:0,y:40},{opacity:1,y:0,duration:.8,ease:'power3.out'},.3)
 .to('#c1',{opacity:1,duration:.4},.9)
 .fromTo('#thr',{opacity:0,y:60},{opacity:1,y:0,duration:.7,ease:'power3.out'},1.3)
 .to('#srcl',{opacity:.9,duration:.5},2.0);
typeText(tl,'#q','«Si no tienes cuidado y atraviesas la realidad por el lugar equivocado, acabarás en los Backrooms…»',4.9,6);
tl.to('#c1',{opacity:0,duration:.25},6.5).to('#c2',{opacity:1,duration:.35},6.6)
 // noclip: el hilo cae y aparece el laberinto
 .to('#thr',{y:260,scale:.9,opacity:0,duration:.9,ease:'power2.in'},8.0).to('#yr',{opacity:0,duration:.5},8.0).to('#srcl',{opacity:0,duration:.4},8.0)
 .fromTo('#maze',{opacity:0,scale:1.9},{opacity:1,scale:1.9,duration:.8},8.3)
 .to('#maze',{scale:.58,duration:6.6,ease:'power1.inOut'},8.6)
 .set('#pulse',{opacity:1},11.3).fromTo('#pr',{attr:{r:14},opacity:1},{attr:{r:150},opacity:0,duration:1.4,ease:'power2.out',repeat:2},11.5)
 .fromTo('#pd',{opacity:0},{opacity:1,duration:.3},11.3)
 .fromTo('#tt2',{opacity:0,y:30},{opacity:1,y:0,duration:.8,ease:'power3.out'},12.8);
''')

# ---------- C3 · nacen los backrooms, constelación, la pregunta (31.0–47.3) ----------
page('c3',16.3,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#2a2511 0%,#14110a 55%,#0a0906 100%)}
#ttl{left:60px;top:270px;font-size:128px;line-height:1;letter-spacing:-3px;opacity:0}
#cen{left:430px;top:790px;width:220px;height:220px;border-radius:50%;overflow:hidden;border:4px solid var(--cream);opacity:0}
#cen img{width:300px;height:220px;margin-left:-40px;object-fit:cover}
.nd{position:absolute;opacity:0}
.nd b{display:block;font:700 46px/1.05 Manrope,sans-serif;color:var(--cream);letter-spacing:-1px}
.nd span{display:block;font:400 26px/1.25 Inter,sans-serif;color:var(--cream2);margin-top:8px}
#ph{left:190px;top:700px;width:700px;height:525px;background:#e8dfbd;opacity:0;padding:20px}
#ph img{width:660px;height:485px;object-fit:cover}
#qm{left:0;top:330px;width:1080px;text-align:center;font-size:96px;line-height:1.05;opacity:0}
''','''
<div class="bgd"></div>
<div class="chip fic" id="cf" style="opacity:0">FICCIÓN COLECTIVA</div>
<div class="chip real" id="cr" style="opacity:0">EVIDENCIA REAL</div>
<div id="ttl" class="abs h">BACKROOMS</div>
<svg id="cs" style="position:absolute;left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920"><g stroke="#D8C75A" stroke-width="3" fill="none"><path id="k1" d="M540 900 L735 560" pathLength="1" stroke-dasharray="1"/><path id="k2" d="M540 900 L260 900" pathLength="1" stroke-dasharray="1"/><path id="k3" d="M540 900 L735 1240" pathLength="1" stroke-dasharray="1"/></g><g fill="#D8C75A"><circle id="p1" cx="735" cy="560" r="12" opacity="0"/><circle id="p2" cx="260" cy="900" r="12" opacity="0"/><circle id="p3" cx="735" cy="1240" r="12" opacity="0"/></g></svg>
<div id="cen" class="abs"><img src="../assets/DSC00161.jpg"/></div>
<div id="n1" class="nd" style="left:560px;top:440px;width:420px"><b>Videojuegos</b><span>mundos para recorrer</span></div>
<div id="n2" class="nd" style="left:70px;top:960px;width:360px"><b>Cortometrajes</b><span>serie web en YouTube, 2022</span></div>
<div id="n3" class="nd" style="left:560px;top:1280px;width:420px"><b>Una comunidad</b><span>foros, wikis y creadores</span></div>
<div id="ph" class="abs"><img src="../assets/DSC00161.jpg"/></div>
<div id="qm" class="abs h">¿Dónde se tomó<br>realmente?</div>
<div id="src2" class="src" style="top:1380px;opacity:0">Serie web de Kane Parsons (2022): WPR, 2026.</div>
''','''
fxSetup(tl,D,{flick:[10.15],fin:.5,fout:.45});
['#k1','#k2','#k3'].forEach(s=>gsap.set(s,{strokeDashoffset:1}));
tl.to('#cf',{opacity:1,duration:.4},.3).fromTo('#ttl',{opacity:0,y:36,letterSpacing:'14px'},{opacity:1,y:0,letterSpacing:'-3px',duration:1.2,ease:'power3.out'},.6)
 .fromTo('#cen',{opacity:0,scale:.6},{opacity:1,scale:1,duration:.7,ease:'back.out(1.4)'},2.2);
[['#k1','#p1','#n1',3.0],['#k3','#p3','#n3',5.3],['#k2','#p2','#n2',3.9]].forEach(([k,p,n,t])=>{lineDraw(tl,k,t,.7);tl.to(p,{opacity:1,duration:.2},t+.6).fromTo(n,{opacity:0,y:16},{opacity:1,y:0,duration:.5},t+.55)});
tl.to('#src2',{opacity:.9,duration:.4},3.9).to('#src2',{opacity:0,duration:.3},9.4)
 .to(['#cs','#cen','#n1','#n2','#n3','#ttl','#cf'],{opacity:0,duration:.6},9.7)
 .fromTo('#ph',{opacity:0,scale:.92,y:40},{opacity:1,scale:1,y:0,duration:.8,ease:'power3.out'},10.4).to('#cr',{opacity:1,duration:.4},10.8)
 .to('#ph',{scale:1.04,duration:5.5,ease:'none'},11.2)
 .fromTo('#qm',{opacity:0,y:30},{opacity:1,y:0,duration:.9,ease:'power3.out'},13.2);
''')

# ---------- C4 · los investigadores (47.3–58.3) ----------
page('c4',11.0,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#232010 0%,#12100a 55%,#0a0906 100%)}
.col{position:absolute;top:0;width:300px;height:5800px}
.cd{position:absolute;left:0;width:300px;background:#17140c;border:2px solid rgba(191,180,138,.25);padding:16px}
.cd .y{font:400 22px/1 Inter,sans-serif;color:var(--cream2);margin-bottom:12px}
.cd .th{width:100%;background:#2b2616;margin-bottom:12px}
.cd i{display:block;height:11px;margin-bottom:11px;background:rgba(191,180,138,.25);border-radius:6px}
.cd.tg{border-color:var(--yel)}
.cd.tg img{width:100%;display:block;margin-bottom:12px}
#lens{left:0;top:0;width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:50%;border:5px solid var(--yel);box-shadow:0 0 60px rgba(216,199,90,.5),inset 0 0 40px rgba(216,199,90,.12);opacity:0}
#k{left:70px;top:1330px;width:900px;font-size:58px;line-height:1.05;opacity:0}
#dt{left:70px;top:300px;font-size:150px;line-height:1;letter-spacing:-4px;opacity:0}
#ds{left:70px;top:640px;width:880px;font:400 34px/1.3 Inter,sans-serif;color:var(--cream2);opacity:0}
#pk{left:70px;top:1330px;width:900px;font-size:58px;opacity:0;color:var(--yel)}
#shade{position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,rgba(10,9,6,.0) 0%,rgba(10,9,6,.0) 70%,rgba(10,9,6,.85) 100%);}
''','''
<div class="bgd"></div>
<div class="chip rec" id="c1" style="opacity:0">RECONSTRUCCIÓN VISUAL</div>
<div id="cols" class="abs" style="left:0;top:0;width:1080px;height:1920px"></div>
<div id="shade"></div>
<div id="lens" class="abs"></div>
<div id="k" class="abs h">Investigadores aficionados</div><div id="k2" class="abs h" style="left:70px;top:1330px;width:900px;font-size:58px;opacity:0">Publicaciones antiguas</div><div id="k3" class="abs h" style="left:70px;top:1330px;width:900px;font-size:58px;opacity:0">Archivos olvidados</div>
<div id="dt" class="abs h">MAYO<br>2024</div>
<div id="ds" class="abs">La copia que circulaba no conservaba los metadatos originales.</div>
<div id="pk" class="abs h">Una pista.</div>
<div id="src3" class="src" style="top:1440px;opacity:0">Fechas y contexto: Wisconsin Frights, 2024.</div>
''','''
(function(){const r=seeded(5);const cols=document.getElementById('cols');const xs=[70,390,710];const yrs=['2011','2012','2014','2015','2016','2017','2018','2019','2013','2020'];
 xs.forEach((x,ci)=>{const col=document.createElement('div');col.className='col';col.id='col'+ci;col.style.left=x+'px';let y=ci==1?0:-200*ci;
  let n=0;while(y<5600){const h=Math.floor(150+r()*150);const d=document.createElement('div');d.className='cd';d.style.top=y+'px';
   const hasth=r()<.7;let inner='<div class="y">'+yrs[Math.floor(r()*yrs.length)]+'</div>';
   if(hasth)inner+='<div class="th" style="height:'+Math.floor(h*.45)+'px"></div>';
   inner+='<i style="width:'+Math.floor(60+r()*40)+'%"></i><i style="width:'+Math.floor(40+r()*50)+'%"></i>';d.innerHTML=inner;d.style.height=h+'px';
   if(ci==1&&y>3200&&y<3700){if(!window.__tgt){window.__tgt=1;const t=document.createElement('div');t.className='cd tg';t.style.top='3375px';t.style.height='290px';t.innerHTML='<div class="y">2011</div><img src="../assets/DSC00161.jpg"/><i style="width:70%"></i>';col.appendChild(t)}y+=h+24;continue}
   col.appendChild(d);y+=h+24;n++}
  cols.appendChild(col)});})();
fxSetup(tl,D,{flick:[9.35],fin:.5,fout:.5});
['#col0','#col1','#col2'].forEach((s,i)=>{tl.fromTo(s,{y:0},{y:-[200,300,240][i]*D,duration:D,ease:'none'},0)});
tl.to('#c1',{opacity:1,duration:.4},.6)
 .fromTo('#lens',{opacity:0,scale:.5,left:180,top:700},{opacity:1,scale:1,duration:.6},1.9)
 .to('#lens',{left:880,top:1000,duration:1.6,ease:'sine.inOut'},2.6).to('#lens',{left:540,top:520,duration:1.6,ease:'sine.inOut'},4.3)
 .to('#lens',{left:540,top:760,duration:3.2,ease:'power2.inOut'},6.0)
 .to('#k',{opacity:1,duration:.3},1.4).to('#k',{opacity:0,duration:.2},3.0).to('#k2',{opacity:1,duration:.3},3.3)
 .to('#k2',{opacity:0,duration:.2},4.6).to('#k3',{opacity:1,duration:.3},4.78).to('#k3',{opacity:0,duration:.3},6.2)
 .fromTo('#dt',{opacity:0,y:30},{opacity:1,y:0,duration:.7,ease:'power3.out'},7.4).to('#ds',{opacity:1,duration:.6},8.0)
 .to(['#dt','#ds'],{opacity:0,duration:.4},9.3).fromTo('#pk',{opacity:0,y:20},{opacity:1,y:0,duration:.5},9.5).to('#src3',{opacity:.9,duration:.4},.9);
tl.to('#lens',{top:'-=540',duration:1.8,ease:'none'},9.2);
''')

# ---------- C5 · el nombre del archivo y la página de 2003 (58.3–77.9) ----------
page('c5',19.6,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#232010 0%,#12100a 55%,#0a0906 100%)}
#kick{left:70px;top:640px;font:700 26px/1 Inter,sans-serif;letter-spacing:7px;color:var(--yel);opacity:0}
#fn{left:70px;top:720px;width:940px;font-size:122px;line-height:1;letter-spacing:-3px;color:var(--cream);white-space:nowrap}
#thmb{left:70px;top:980px;width:300px;height:225px;opacity:0;object-fit:cover}
#ex{left:410px;top:985px;width:560px;font:400 30px/1.55 Inter,sans-serif;color:var(--cream2);opacity:0}
#ex b{color:var(--cream);font-weight:400}
#srch{left:70px;top:330px;width:890px;height:100px;border:3px solid var(--cream);border-radius:60px;background:#17140c;opacity:0}
#srch #sq{position:absolute;left:44px;top:26px;font:700 42px/1 Manrope,sans-serif;color:var(--cream)}
#srch u{position:absolute;right:28px;top:22px;width:50px;height:50px;border:5px solid var(--yel);border-radius:50%;text-decoration:none}
#tlw{left:70px;top:560px;width:890px;height:520px;opacity:0}
#tlw .ln{position:absolute;left:0;top:250px;width:890px;height:4px;background:rgba(191,180,138,.45)}
#tlw .tk{position:absolute;top:236px;width:3px;height:30px;background:var(--cream2)}
#tlw .yl{position:absolute;top:290px;font:400 22px/1 Inter,sans-serif;color:var(--cream2);transform:translateX(-50%)}
#ph0{position:absolute;top:208px;width:6px;height:110px;background:var(--yel);box-shadow:0 0 30px var(--yel)}
#cap3{position:absolute;left:0;top:360px;width:890px;font:400 30px/1.3 Inter,sans-serif;color:var(--cream2)}
#sh{left:70px;top:1180px;width:900px;font-size:84px;line-height:1.04;opacity:0}
#sh2{left:70px;top:1390px;width:900px;font:400 42px/1.2 Inter,sans-serif;color:var(--cream2);opacity:0}
#win{left:70px;top:330px;width:890px;height:1010px;background:#e5e0cf;opacity:0;overflow:hidden;box-shadow:0 30px 100px rgba(0,0,0,.7)}
#win .bar{position:absolute;left:0;top:0;width:890px;height:56px;background:#3b4a63}
#win .bar i{position:absolute;top:19px;width:18px;height:18px;border-radius:50%;background:#aeb7c7}
#win .bar em{position:absolute;left:150px;top:11px;width:500px;height:34px;background:#cdd3df;font:400 20px/34px Inter,sans-serif;color:#37425a;padding-left:16px;font-style:normal}
#win .hdr{position:absolute;left:0;top:56px;width:890px;height:74px;background:#1f2e52;font:700 34px/74px Manrope,sans-serif;color:#f0e9c8;padding-left:30px;letter-spacing:1px}
#win .ttl{position:absolute;left:30px;top:150px;font:700 32px/1 Manrope,sans-serif;color:#2a2f3a}
#win .dtx{position:absolute;left:30px;top:196px;font:400 24px/1 Inter,sans-serif;color:#5a5f6c;opacity:0}
#mainp{position:absolute;left:30px;top:240px;width:520px;height:390px;object-fit:cover;clip-path:inset(0 0 100% 0)}
#fl{position:absolute;left:30px;top:640px;font:400 20px/1 Inter,sans-serif;color:#2a2f3a;background:#f4efae;padding:4px 8px;opacity:0}
.rt{position:absolute;left:580px;width:280px;height:12px;background:#b8b4a2;border-radius:6px}
.gt{position:absolute;top:700px;width:195px;height:146px;object-fit:cover;opacity:0}
#gl{position:absolute;left:30px;top:870px;font:400 22px/1.3 Inter,sans-serif;color:#46495a;width:830px;opacity:0}
#tag{left:70px;top:1380px;width:890px;font:400 28px/1.35 Inter,sans-serif;color:var(--cream2);opacity:0}
''','''
<div class="bgd"></div>
<div class="chip real" id="cr" style="opacity:0">EVIDENCIA REAL</div>
<div class="chip rec" id="cc" style="opacity:0">RECONSTRUCCIÓN EDITORIAL</div>
<div id="kick" class="abs">NOMBRE ORIGINAL DEL ARCHIVO</div>
<div id="fn" class="abs h"></div>
<img id="thmb" class="abs" src="../assets/DSC00161.jpg"/>
<div id="ex" class="abs">Cámara: <b>Sony Cybershot</b><br>Resolución: <b>640 × 480</b><br>Fecha de la cámara: <b>12 jun 2002</b></div>
<div id="srch" class="abs"><span id="sq"></span><u></u></div>
<div id="tlw" class="abs"><div class="ln"></div><div id="ph0"></div><div id="cap3">Internet Archive · Wayback Machine</div></div>
<div id="sh" class="abs h">Una tienda de modelismo.</div>
<div id="sh2" class="abs">Oshkosh, Wisconsin, EE. UU.</div>
<div id="win" class="abs"><div class="bar"><i style="left:22px"></i><i style="left:52px"></i><i style="left:82px"></i><em>sitio web · 2003</em></div><div class="hdr">HOBBYTOWN · OSHKOSH</div><div class="ttl">Remodelación de la tienda</div><div class="dtx" id="dtx">Publicado el 2 de marzo de 2003</div><img id="mainp" src="../assets/DSC00161.jpg"/><div id="fl">Dsc00161.jpg</div><i class="rt" style="top:250px"></i><i class="rt" style="top:276px;width:220px"></i><i class="rt" style="top:302px;width:250px"></i><i class="rt" style="top:360px"></i><i class="rt" style="top:386px;width:180px"></i><img class="gt" id="g1" style="left:30px" src="../assets/DSC00159.jpg"/><img class="gt" id="g2" style="left:245px" src="../assets/DSC00148.jpg"/><img class="gt" id="g3" style="left:460px" src="../assets/DSC00359.jpg"/><img class="gt" id="g4" style="left:675px" src="../assets/DSC00163.jpg"/><div id="gl">Otras fotos del mismo edificio, publicadas junto a la primera.</div></div>
<div id="tag" class="abs">Fotos: HobbyTown USA of Oshkosh, vía Internet Archive (licencia CC0 declarada). La interfaz es una reconstrucción, no la página original.</div>
''','''
fxSetup(tl,D,{flick:[2.3,12.05],fin:.5,fout:.5});
// A · nombre del archivo
tl.to('#cr',{opacity:1,duration:.4},.4).to('#kick',{opacity:1,duration:.5},.5);
typeText(tl,'#fn','DSC00161.jpg',2.15,6.4,'c');
tl.fromTo('#thmb',{opacity:0,y:20},{opacity:1,y:0,duration:.6},4.1).to('#ex',{opacity:1,duration:.7},4.4)
 // B · búsqueda
 .to(['#kick','#thmb','#ex'],{opacity:0,duration:.35},5.2).to('#fn',{y:-390,scale:.0,opacity:0,duration:.4,ease:'power2.in'},5.2)
 .fromTo('#srch',{opacity:0,y:20},{opacity:1,y:0,duration:.5},5.5);
typeText(tl,'#sq','DSC00161.jpg',5.7,14,'c');
const tw=document.getElementById('tlw');let h='';for(let y=2001;y<=2024;y++){const x=Math.round((y-2001)/23*890);h+='<div class="tk" style="left:'+x+'px"></div>';if([2001,2003,2006,2009,2012,2015,2018,2021,2024].includes(y))h+='<div class="yl" style="left:'+x+'px">'+y+'</div>'}tw.insertAdjacentHTML('beforeend',h);
tl.fromTo('#tlw',{opacity:0},{opacity:1,duration:.5},6.3).fromTo('#ph0',{left:884},{left:Math.round(2/23*890)-3,duration:2.0,ease:'power2.inOut'},6.7)
 .fromTo('#sh',{opacity:0,y:24},{opacity:1,y:0,duration:.7,ease:'power3.out'},8.3).to('#sh2',{opacity:1,duration:.6},10.1)
 // C · la página
 .to(['#srch','#tlw','#sh','#sh2','#cr'],{opacity:0,duration:.4},10.4)
 .to('#cc',{opacity:1,duration:.4},10.9)
 .fromTo('#win',{opacity:0,y:50},{opacity:1,y:0,duration:.7,ease:'power3.out'},11.0)
 .to('#mainp',{clipPath:'inset(0 0 0% 0)',duration:1.6,ease:'steps(24)'},12.1)
 .to('#fl',{opacity:1,duration:.3},14.0).to('#dtx',{opacity:1,duration:.5},14.5)
 .to('#gl',{opacity:1,duration:.4},16.2)
 .fromTo('#g1',{opacity:0,y:30},{opacity:1,y:0,duration:.45},16.3).fromTo('#g2',{opacity:0,y:30},{opacity:1,y:0,duration:.45},16.9).fromTo('#g3',{opacity:0,y:30},{opacity:1,y:0,duration:.45},17.5).fromTo('#g4',{opacity:0,y:30},{opacity:1,y:0,duration:.45},18.1)
 .to('#tag',{opacity:.9,duration:.5},12.6);
''')

# ---------- C6 · remodelación, transformación, sin criaturas (77.9–92.4) ----------
page('c6',14.5,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#232010 0%,#12100a 55%,#0a0906 100%)}
.card{position:absolute;width:960px;height:735px;left:60px;top:430px;background:#e8dfbd;overflow:hidden}
.card img{position:absolute;left:30px;top:30px;width:900px;height:675px;object-fit:cover}
#cA{opacity:0}
.cp{position:absolute;left:70px;font:700 34px/1.1 Inter,sans-serif;letter-spacing:3px;color:var(--cream)}
#cB{opacity:0}
#b2{clip-path:inset(0 0 0 100%)}
#dv{position:absolute;top:430px;width:5px;height:735px;left:60px;background:var(--cream);box-shadow:0 0 30px #fff;opacity:0}
#lbA{left:70px;top:1215px;opacity:0}#lbB{left:70px;top:1215px;opacity:0}
#cD{opacity:0}
#no{left:70px;top:1215px;width:920px;font-size:78px;line-height:1.04;opacity:0;text-shadow:0 4px 40px #000}
#scrim{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#050403;opacity:0}
''','''
<div id="scrim"></div>
<div class="chip real" id="cr" style="opacity:0">EVIDENCIA REAL</div>
<div class="chip rec" id="cc" style="opacity:0">RECREACIÓN GENERATIVA</div>
<div id="cA" class="card"><img src="../assets/ASTART.jpg"/></div>
<div id="lbA0" class="cp" style="top:1215px;opacity:0">EL EDIFICIO · OSHKOSH, WISCONSIN<br><span style="font:400 28px/1.5 Inter,sans-serif;letter-spacing:1px;color:var(--cream2)">Antigua mueblería, cerrada en 1994</span></div>
<div id="cB" class="card"><img id="b1" src="../assets/DSC00161.jpg"/><img id="b2" src="../assets/DSC00505.jpg"/></div>
<div id="dv"></div>
<div id="lbA" class="cp">ANTES</div><div id="lbB" class="cp" style="color:var(--yel)">DESPUÉS · PISTA DE CARROS A CONTROL REMOTO</div>
<div id="cD" class="card"><img src="../assets/DSC00716.jpg"/></div>
<div id="no" class="abs h">No había dimensiones alternativas.</div><div id="no2" class="abs h" style="left:70px;top:1215px;width:920px;font-size:78px;line-height:1.04;opacity:0;text-shadow:0 4px 40px #000">Ni criaturas<br>escondidas.</div>
<div id="src4" class="src" style="top:1440px;opacity:0">Fotos: HobbyTown USA of Oshkosh / Internet Archive (CC0 declarada). Hoy: WPR, 2026.</div>
''','''
fxSetup(tl,D,{flick:[10.6],fin:.5,fout:.5});
// A · edificio
tl.to('#cr',{opacity:1,duration:.4},.35).fromTo('#cA',{opacity:0,y:30},{opacity:1,y:0,duration:.6,ease:'power3.out'},.2).to('#lbA0',{opacity:1,duration:.5},.8)
 .to(['#cA','#lbA0','#cr'],{opacity:0,duration:.45},2.0)
 // B · recreación sobre el clip
 .to('#cc',{opacity:1,duration:.5},3.0).to('#cc',{opacity:0,duration:.6},6.4)
 // C · transformación
 .to('#scrim',{opacity:.9,duration:.4},8.0)
 .to('#cr',{opacity:1,duration:.4},8.4)
 .fromTo('#cB',{opacity:0,y:30},{opacity:1,y:0,duration:.5,ease:'power3.out'},8.1).to('#lbA',{opacity:1,duration:.4},8.4)
 .to('#dv',{opacity:1,duration:.2},8.9).fromTo('#dv',{left:1020},{left:60,duration:1.3,ease:'power2.inOut'},8.9)
 .fromTo('#b2',{clipPath:'inset(0 0 0 100%)'},{clipPath:'inset(0 0 0 0%)',duration:1.3,ease:'power2.inOut'},8.9)
 .to('#lbA',{opacity:0,duration:.3},9.3).to('#lbB',{opacity:1,duration:.4},9.9)
 .to('#dv',{opacity:0,duration:.2},10.2)
 .to(['#cB','#lbB'],{opacity:0,duration:.4},10.35)
 // D · sin criaturas
 .fromTo('#cD',{opacity:0,scale:1.03},{opacity:1,scale:1,duration:.8},10.7).to('#cD',{scale:1.05,duration:3.6,ease:'none'},11.5);
tl.fromTo('#no',{opacity:0,y:24},{opacity:1,y:0,duration:.6},10.7).to('#no',{opacity:0,duration:.3},12.7)
 .fromTo('#no2',{opacity:0,y:24},{opacity:1,y:0,duration:.6},12.95)
 .to('#src4',{opacity:.9,duration:.5},11.0);
''')

# ---------- C7 · cronología y reflexión (92.4–112.6) ----------
page('c7',20.2,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#232010 0%,#12100a 55%,#0a0906 100%)}
#ax{left:215px;top:380px;width:4px;height:0;background:rgba(191,180,138,.55)}
.ev{position:absolute;left:70px;width:900px;opacity:0}
.ev .y{position:absolute;left:0;top:0;width:120px;font:700 48px/1 Manrope,sans-serif;color:var(--cream);letter-spacing:-1px}
.ev .dt{position:absolute;left:170px;top:14px;width:26px;height:26px;border-radius:50%;background:var(--teal)}
.ev.f .dt{background:var(--red)}
.ev .tx{position:absolute;left:250px;top:-2px;width:680px;font:400 32px/1.25 Inter,sans-serif;color:var(--cream)}
.ev .tx em{display:block;font-style:normal;font-size:23px;letter-spacing:3px;color:var(--cream2);margin-top:6px}
#lg{position:absolute;left:70px;top:1370px;font:400 24px/1 Inter,sans-serif;color:var(--cream2);opacity:0}
#lg i{display:inline-block;width:18px;height:18px;border-radius:50%;margin:0 10px 0 0;vertical-align:-3px}
#bgB{position:absolute;left:0;top:0;width:1080px;height:1920px}
#gr{position:absolute;left:0;top:700px;width:1080px;height:1220px;background:linear-gradient(180deg,rgba(5,4,3,0) 0%,rgba(5,4,3,.72) 100%);opacity:0}
#w1{left:70px;top:1010px;width:940px;font-size:128px;line-height:1;letter-spacing:-3px;opacity:0;text-shadow:0 4px 40px #000}
#st{left:70px;top:1010px;width:0;height:7px;background:var(--red);margin-top:62px}
#w2{left:70px;top:1010px;width:940px;font-size:128px;line-height:1;letter-spacing:-3px;opacity:0;text-shadow:0 4px 40px #000;color:var(--yel)}
#w3{left:70px;top:1220px;width:900px;font-size:58px;line-height:1.08;opacity:0;text-shadow:0 4px 40px #000}
#src5{top:1440px;opacity:0}
''','''
<div id="bgA" class="bgd"></div>
<div id="ax" class="abs"></div>
<div id="e1" class="ev" style="top:400px"><div class="y">2003</div><div class="dt"></div><div class="tx">Una tienda sube la foto a su web<em>MARZO · REAL</em></div></div>
<div id="e2" class="ev f" style="top:600px"><div class="y">2019</div><div class="dt"></div><div class="tx">Un hilo anónimo inventa la leyenda<em>MAYO · FICCIÓN</em></div></div>
<div id="e3" class="ev f" style="top:800px"><div class="y">2022</div><div class="dt"></div><div class="tx">Kane Parsons publica su serie web<em>YOUTUBE · FICCIÓN</em></div></div>
<div id="e4" class="ev" style="top:1000px"><div class="y">2024</div><div class="dt"></div><div class="tx">Se identifica el origen de la foto<em>MAYO · REAL</em></div></div>
<div id="e5" class="ev f" style="top:1200px"><div class="y">2026</div><div class="dt"></div><div class="tx">La leyenda llega al cine<em>PELÍCULA DE A24 · FICCIÓN</em></div></div>
<div id="lg"><i style="background:var(--teal)"></i>real &nbsp;&nbsp;&nbsp;<i style="background:var(--red)"></i>ficción</div>
<div id="gr"></div>
<div id="w1" class="abs h">Imaginar</div><div id="st" class="abs"></div><div id="w2" class="abs h">Comprender</div>
<div id="w3" class="abs h">Un lugar completamente normal.</div>
<div id="src5" class="src">Cronología: WPR y Wisconsin Frights.</div>
''','''
fxSetup(tl,D,{flick:[9.2],fin:.5,fout:.5});
tl.to('#ax',{height:900,duration:5.5,ease:'none'},.4).to('#src5',{opacity:.9,duration:.5},.8);
[['#e1',.4],['#e2',1.8],['#e3',3.4],['#e4',4.8],['#e5',5.78]].forEach(([e,t])=>tl.fromTo(e,{opacity:0,x:-24},{opacity:1,x:0,duration:.55,ease:'power2.out'},t));
tl.to('#lg',{opacity:.9,duration:.5},1.0).fromTo('#e5',{scale:1},{scale:1.04,transformOrigin:'0% 50%',duration:1.2,yoyo:true,repeat:1},6.2)
 .to(['#ax','.ev','#lg','#src5'],{opacity:0,duration:.5},8.6)
 .to('#bgA',{opacity:0,duration:.8},9.3)
 .to('#gr',{opacity:1,duration:.8},9.6)
 .fromTo('#w1',{opacity:0,y:24},{opacity:1,y:0,duration:.8,ease:'power3.out'},11.4)
 .to('#st',{width:520,duration:.7,ease:'power2.out'},13.7).to(['#w1','#st'],{opacity:.0,duration:.4},14.1)
 .fromTo('#w2',{opacity:0,y:24},{opacity:1,y:0,duration:.8,ease:'power3.out'},14.6)
 .to('#w2',{opacity:0,duration:.4},15.7)
 .fromTo('#w3',{opacity:0,y:24},{opacity:1,y:0,duration:.8,ease:'power3.out'},15.84).to('#w3',{opacity:0,duration:.6},18.9);
''')

# ---------- C8 · cierre (112.6–122.0) ----------
page('c8',9.4,'''
.bgd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 40%,#232010 0%,#12100a 55%,#050403 100%)}
#bp{left:100px;top:560px;width:880px;height:660px;object-fit:cover;opacity:0;filter:blur(3px) saturate(.8)}
#shd{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 45%,rgba(5,4,3,.2),rgba(5,4,3,.9))}
#fu{left:70px;top:1180px;width:900px;font:400 28px/1.5 Inter,sans-serif;color:var(--cream2);opacity:0}
#fu b{font:700 24px/2 Inter,sans-serif;letter-spacing:6px;color:var(--yel);font-weight:700}
#wm{left:0;top:760px;width:1080px;text-align:center;font-size:104px;letter-spacing:12px;color:var(--cream);opacity:0}
#tg{left:0;top:920px;width:1080px;text-align:center;font:400 40px/1.2 Inter,sans-serif;color:var(--cream2);opacity:0;letter-spacing:2px}
#ln{left:440px;top:890px;width:200px;height:4px;background:var(--red);opacity:0}
''','''
<div class="bgd"></div>
<img id="bp" class="abs" src="../assets/DSC00161.jpg"/>
<div id="shd"></div>
<div id="fu" class="abs"><b>FUENTES</b><br>WPR · Wisconsin Frights · Internet Archive.<br>Fotos de HobbyTown USA of Oshkosh (CC0 declarada).</div>
<div id="wm" class="abs h">ARCHIVO NEXO</div>
<div id="ln" class="abs"></div>
<div id="tg" class="abs">Toda historia tiene algo oculto.</div>
''','''
fxSetup(tl,D,{flick:[6.3],fin:.5,fout:.8});
tl.fromTo('#bp',{opacity:0},{opacity:.35,duration:1.2},.3).to('#fu',{opacity:.95,duration:.7},1.0).to('#fu',{opacity:0,duration:.6},5.4)
 .fromTo('#wm',{opacity:0,y:30,letterSpacing:'30px'},{opacity:1,y:0,letterSpacing:'12px',duration:1.4,ease:'power3.out'},6.42)
 .fromTo('#ln',{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:.7},7.4).fromTo('#tg',{opacity:0,y:14},{opacity:1,y:0,duration:.8},7.8);
''')
