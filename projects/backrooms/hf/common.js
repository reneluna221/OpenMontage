function seeded(s){return function(){s=(s*1664525+1013904223)%4294967296;return s/4294967296}}
function fxSetup(tl,D,o){o=o||{};const r=seeded(o.seed||11);

 (o.flick||[]).forEach(t=>{tl.set('.flk',{opacity:.55},t).set('.flk',{opacity:0},t+.06).set('.flk',{opacity:.3},t+.11).set('.flk',{opacity:0},t+.18)});
 if(o.fin!==0){tl.fromTo('.fade',{opacity:1},{opacity:0,duration:o.fin||.5,ease:'power1.out'},0)}
 if(o.fout!==0){tl.fromTo('.fade',{opacity:0},{opacity:1,duration:o.fout||.5,ease:'power1.in'},D-(o.fout||.5))}
}
function lineDraw(tl,sel,t,d){tl.fromTo(sel,{strokeDashoffset:1},{strokeDashoffset:0,duration:d||.5,ease:'power2.out'},t)}
function typeText(tl,sel,text,t,cps,mode){const el=document.querySelector(sel);el.textContent='';
 const units=mode==='c'?text.split(''):text.split(/(?<=\s)/);
 units.forEach((u,k)=>{const s=document.createElement('span');s.textContent=u;s.style.opacity=0;el.appendChild(s);tl.set(s,{opacity:1},t+k/cps)})}
