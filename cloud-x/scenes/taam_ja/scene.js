// Archivo Nexo · Taam Ja' · Official Trailer — escena Three.js determinista: renderAt(t)
import * as THREE from "three";
const TL = await (await fetch("/scenes/taam_ja/timeline.json")).json();
let COMM = {comments: []}; try { const r = await fetch("/scenes/taam_ja/community.json"); if (r.ok) COMM = await r.json(); } catch (e) {}
const V = TL.voz, W = 1080, H = 1920, RW = TL.render.w, RH = TL.render.h;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, p) => a + (b - a) * p;
const sm = (a, b, t) => { const p = cl((t - a) / (b - a)); return p * p * (3 - 2 * p); };
const eio = (p) => { p = cl(p); return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; };
const eout = (p) => 1 - Math.pow(1 - cl(p), 3);
const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);

/* ---------- renderer / escena ---------- */
const canvas = document.getElementById("gl");
const renderer = new THREE.WebGLRenderer({canvas, antialias: false, preserveDrawingBuffer: true});
renderer.setPixelRatio(1); renderer.setSize(RW, RH, false); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.1; renderer.localClippingEnabled = true;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x000000); scene.fog = new THREE.FogExp2(0x0b5a68, 0.05);
const cam = new THREE.PerspectiveCamera(48, W / H, 0.02, 2200);
const clip = new THREE.Plane(new THREE.Vector3(0, 0, -1), 1e6);

/* ---------- geometría del abismo ---------- */
const holeR = (y) => 3.4 + 2.8 * Math.exp(y / 25);
const wallN = (a, y) => Math.sin(a * 3 + y * .9) * .26 + Math.sin(a * 7 - y * .5 + 1.3) * .18 + Math.sin(a * 13 + y * 1.9) * .1 + Math.sin(a * 2 - y * .21 + 2.0) * .35 + (Math.sin(y * 1.15) > .9 ? -.2 : 0);
function canvasTex(w, h, draw, rep = [1, 1]) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); t.colorSpace = THREE.SRGBColorSpace; return t; }
const rockTex = canvasTex(512, 512, (c, w, h) => { const r = rng(5); c.fillStyle = "#7a7366"; c.fillRect(0, 0, w, h); for (let i = 0; i < 1400; i++) { const g = 80 + r() * 110; c.fillStyle = `rgba(${g},${g * .97},${g * .88},${.05 + r() * .12})`; c.beginPath(); c.arc(r() * w, r() * h, 2 + r() * 34, 0, 6.283); c.fill(); } c.strokeStyle = "rgba(25,22,18,.45)"; for (let i = 0; i < 70; i++) { c.lineWidth = .6 + r() * 2.2; c.beginPath(); const x = r() * w; c.moveTo(x, r() * h); c.lineTo(x + (r() - .5) * 60, r() * h); c.stroke(); } }, [7, 14]);
const NS = 72, NJ = 200, DEEP = 95;
const wallGeo = (() => { const pos = [], uv = [], col = [], idx = []; for (let j = 0; j <= NJ; j++) { const y = -DEEP * (j / NJ) * 1; for (let i = 0; i <= NS; i++) { const a = (i / NS) * Math.PI * 2, r = holeR(y) + wallN(a, y) * (.4 + .6 * Math.min(1, -y / 8)); pos.push(Math.cos(a) * r, y, Math.sin(a) * r); uv.push(i / NS * 7, -y / 7);
  const bio = Math.exp(-Math.pow((y + 6.5) / 1.5, 2)) * .9 + Math.exp(-Math.pow((y + 1.4) / .8, 2)) * .6; col.push(1 - bio * .25, 1 - bio * .45, 1 + bio * .1); } }
  for (let j = 0; j < NJ; j++) for (let i = 0; i < NS; i++) { const a = j * (NS + 1) + i, b = a + 1, c2 = a + NS + 1, d = c2 + 1; idx.push(a, c2, b, b, c2, d); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; })();
const wallU = {uDay: {value: 1}, uK: {value: .16}, uCol: {value: new THREE.Color(.08, .5, .62)}};
const wallMat = new THREE.MeshStandardMaterial({map: rockTex, vertexColors: true, roughness: .96, metalness: 0, side: THREE.DoubleSide, clippingPlanes: [clip]});
wallMat.onBeforeCompile = (s) => { Object.assign(s.uniforms, wallU); s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying float vWY;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvWY=(modelMatrix*vec4(position,1.)).y;");
  s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying float vWY; uniform float uDay,uK; uniform vec3 uCol;").replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\ntotalEmissiveRadiance += diffuseColor.rgb*uCol*uDay*exp(vWY*uK);"); };
const wall = new THREE.Mesh(wallGeo, wallMat); scene.add(wall);

/* bandas de capas de agua (conceptual): resplandor sobre la pared */
function bandMat(c) { const t = canvasTex(4, 64, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(.5, "rgba(255,255,255,1)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, [1, 1]); t.colorSpace = THREE.NoColorSpace; return new THREE.MeshBasicMaterial({map: t, color: c, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.BackSide, fog: false, clippingPlanes: [clip]}); }
const bands = [[-1.4, 1.2, 0x36d6c0], [-6.5, 3.2, 0x8a5cff], [-19, 2.4, 0x3aa8ff], [-30, 2.8, 0xff9a3a], [-37.5, 2.2, 0xd23a8a]].map(([y, h, c]) => { const g = new THREE.CylinderGeometry(1, 1, h, 72, 1, true); const m = new THREE.Mesh(g, bandMat(c)); m.userData = {y, h}; m.position.y = y; m.scale.set(holeR(y) - .2, 1, holeR(y) - .2); scene.add(m); return m; });

/* ---------- superficie (bahía) y cielo ---------- */
const surfU = {uTime: {value: 0}, uCam: {value: new THREE.Vector3()}, uFogCol: {value: new THREE.Color(.04, .3, .36)}, uFogD: {value: .06}, uR: {value: 5.9}};
const NOISE = `float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);} float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p*=2.03;a*=.5;}return s;}`;
const surf = new THREE.Mesh(new THREE.PlaneGeometry(2400, 2400), new THREE.ShaderMaterial({uniforms: surfU, side: THREE.DoubleSide, vertexShader: "varying vec3 vW; void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}",
  fragmentShader: `varying vec3 vW; uniform float uTime,uFogD,uR; uniform vec3 uCam,uFogCol; ${NOISE}
  void main(){ vec2 p=vW.xz; float R=uR; vec2 q=p; float d=length(q); if(d<R && length(vW.xz-vec2(300.,0.))>40.) discard;
    vec3 Vv=normalize(uCam-vW); float dist=length(uCam-vW);
    vec2 pp=p; float dd=length(pp);
    if(gl_FrontFacing){ float sand=smoothstep(.45,.8,fbm(p*.16+3.1))*.55; vec3 shallow=mix(vec3(.14,.62,.62),vec3(.5,.82,.74),sand); shallow*=.86+.28*fbm(p*.7+uTime*.04);
      float ring=smoothstep(R,R+2.6,dd), ring2=smoothstep(R+1.5,R+11.,dd); vec3 col=mix(vec3(.02,.22,.42),vec3(.05,.52,.70),ring); col=mix(col,shallow,ring2);
      if(length(p-vec2(300.,0.))<60.) col=mix(col,shallow,smoothstep(40.,55.,length(p-vec2(300.,0.)))*0.+1.);
      vec2 w1=vec2(vn(p*1.7+vec2(uTime*.25,0.)),vn(p*1.7+vec2(7.,-uTime*.2))); vec3 N=normalize(vec3((w1.x-.5)*.22,1.,(w1.y-.5)*.22));
      float f=pow(1.-max(dot(N,Vv),0.),3.); vec3 skyc=mix(vec3(.80,.78,.74),vec3(.34,.50,.68),clamp(Vv.y*2.,0.,1.)); col=mix(col,skyc,f*.75);
      vec3 sun=normalize(vec3(-.5,.22,-.8)); float sp=pow(max(dot(reflect(-Vv,N),sun),0.),160.); col+=vec3(1.,.82,.6)*sp*1.4;
      col=mix(col,vec3(.72,.76,.78),1.-exp(-dist*.0028)); gl_FragColor=vec4(col,1.);
    } else { float c1=fbm(p*.8+uTime*.12), c2=fbm(p*1.7-uTime*.09); float caus=pow(abs(c1-c2),.35); vec3 col=vec3(.10,.58,.66)*(.55+.9*caus); col=mix(uFogCol,col,exp(-dist*uFogD)); gl_FragColor=vec4(col,1.);} }`}));
surf.rotation.x = -Math.PI / 2; scene.add(surf);
const skyU = {uDim: {value: 0}, uFogCol: {value: new THREE.Color(.04, .3, .36)}};
const sky = new THREE.Mesh(new THREE.SphereGeometry(1900, 24, 16), new THREE.ShaderMaterial({uniforms: skyU, side: THREE.BackSide, depthWrite: false, fog: false, vertexShader: "varying vec3 vD; void main(){vD=normalize(position);gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}",
  fragmentShader: "varying vec3 vD; uniform float uDim; uniform vec3 uFogCol; void main(){ float h=clamp(vD.y,0.,1.); vec3 c=mix(vec3(.88,.80,.72),vec3(.20,.34,.54),pow(h,.55)); vec3 sun=normalize(vec3(-.5,.22,-.8)); c+=vec3(1.,.7,.45)*pow(max(dot(vD,sun),0.),24.)*.9; c=mix(c,vec3(.55,.62,.66),(1.-smoothstep(0.,.12,vD.y))*.7); c=mix(vec3(.004,.012,.022),c,smoothstep(-.02,.02,vD.y)); gl_FragColor=vec4(mix(c,uFogCol*1.4,uDim),1.);}"}));
scene.add(sky);

/* ---------- partículas (nieve marina) ---------- */
const snow = (() => { const r = rng(21), n = 3200, p = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const y = -r() * 70, a = r() * 6.283, rr = Math.sqrt(r()) * (holeR(y) - .3); p[i * 3] = Math.cos(a) * rr; p[i * 3 + 1] = y; p[i * 3 + 2] = Math.sin(a) * rr; } const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); const m = new THREE.Points(g, new THREE.PointsMaterial({size: .05, sizeAttenuation: true, color: 0xcfe6e8, transparent: true, opacity: .55, depthWrite: false})); scene.add(m); return m; })();

/* ---------- instrumento CTD ---------- */
function makeCTD() { const g = new THREE.Group(), steel = new THREE.MeshStandardMaterial({color: 0x39424a, metalness: .7, roughness: .38}), amber = new THREE.MeshStandardMaterial({color: 0xe3a13b, metalness: .3, roughness: .5}), white = new THREE.MeshStandardMaterial({color: 0xd9dcd8, metalness: .1, roughness: .5});
  const body = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, .5, 20), steel); g.add(body);
  for (const y of [.27, -.27]) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.115, .115, .05, 20), amber); c.position.y = y; g.add(c); }
  for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283, b = new THREE.Mesh(new THREE.CylinderGeometry(.034, .034, .36, 10), white); b.position.set(Math.cos(a) * .2, 0, Math.sin(a) * .2); g.add(b); const rod = new THREE.Mesh(new THREE.CylinderGeometry(.006, .006, .6, 6), steel); rod.position.set(Math.cos(a + .52) * .25, 0, Math.sin(a + .52) * .25); g.add(rod); }
  for (const y of [.3, -.3]) { const rg = new THREE.Mesh(new THREE.TorusGeometry(.25, .008, 6, 32), steel); rg.rotation.x = Math.PI / 2; rg.position.y = y; g.add(rg); }
  const sen = new THREE.Mesh(new THREE.CylinderGeometry(.02, .02, .12, 8), steel); sen.position.set(.05, -.36, 0); g.add(sen);
  const led = new THREE.Mesh(new THREE.SphereGeometry(.02, 8, 8), new THREE.MeshBasicMaterial({color: 0x44e0ff, fog: false})); led.position.set(.1, .27, 0); g.add(led); g.userData.led = led;
  const led2 = new THREE.Mesh(new THREE.SphereGeometry(.016, 8, 8), new THREE.MeshBasicMaterial({color: 0xffb040, fog: false})); led2.position.set(-.1, .27, 0); g.add(led2); g.userData.led2 = led2;
  const bail = new THREE.Mesh(new THREE.TorusGeometry(.05, .008, 6, 16), steel); bail.position.y = .36; g.add(bail); return g; }
const ctd = makeCTD(); scene.add(ctd);
const ctdLight = new THREE.PointLight(0xffe9c8, 34, 0, 1.7); scene.add(ctdLight);
const cableMat = new THREE.MeshStandardMaterial({color: 0x15191c, roughness: .6, metalness: .3});
const cableGeo = new THREE.CylinderGeometry(1, 1, 1, 6); const cable = new THREE.Mesh(cableGeo, cableMat), cable2 = new THREE.Mesh(cableGeo, cableMat); scene.add(cable, cable2);
function seg(m, a, b, r) { const d = b.clone().sub(a), L = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(r, L, r); m.quaternion.setFromUnitVectors(V3(0, 1, 0), d.normalize()); }
const beamMat = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, fog: false, uniforms: {uA: {value: .22}, uCol: {value: new THREE.Color(1, .9, .72)}},
  vertexShader: "varying vec2 vU; varying vec3 vN; varying vec3 vV; void main(){vU=uv;vN=normalize(normalMatrix*normal);vec4 mv=modelViewMatrix*vec4(position,1.);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}",
  fragmentShader: "varying vec2 vU; varying vec3 vN; varying vec3 vV; uniform float uA; uniform vec3 uCol; void main(){float l=1.-vU.y; float f=pow(abs(dot(normalize(vN),normalize(vV))),1.5); gl_FragColor=vec4(uCol,uA*pow(l,1.6)*(.25+f));}"});
const beamGeo = new THREE.ConeGeometry(.8, 1, 28, 1, true); beamGeo.translate(0, -.5, 0); const beam = new THREE.Mesh(beamGeo, beamMat); scene.add(beam);
const beacon = new THREE.Sprite(new THREE.SpriteMaterial({map: canvasTex(64, 64, (c) => { const g = c.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, "rgba(255,240,210,1)"); g.addColorStop(.25, "rgba(255,200,120,.55)"); g.addColorStop(1, "rgba(255,160,60,0)"); c.fillStyle = g; c.fillRect(0, 0, 64, 64); }), blending: THREE.AdditiveBlending, depthWrite: false, fog: false, transparent: true})); scene.add(beacon);

/* profundidad del instrumento (m): interpolación Hermite con velocidades fijas */
const DK = [[12.35, 1, 0], [14.12, 200, 95], [15.72, 300, 62], [17.64, 400, 16], [20.72, 423, 0]];
function depthM(t) { if (t < DK[0][0]) return 0; if (t >= V["423"]) { const u = t - V["423"]; return 423 + 1.4 * Math.exp(-u * 1.7) * Math.sin(u * 15) * Math.min(1, u * 8) * 0 + 1.2 * Math.exp(-u * 1.6) * Math.sin(u * 13); }
  for (let k = 0; k < DK.length - 1; k++) { const [t0, d0, v0] = DK[k], [t1, d1, v1] = DK[k + 1]; if (t < t1) { const s = (t - t0) / (t1 - t0), T = t1 - t0, h00 = 2 * s ** 3 - 3 * s ** 2 + 1, h10 = s ** 3 - 2 * s ** 2 + s, h01 = -2 * s ** 3 + 3 * s ** 2, h11 = s ** 3 - s ** 2; return h00 * d0 + h10 * T * v0 + h01 * d1 + h11 * T * v1; } } return 423; }

/* ---------- barco (recreación) ---------- */
const BOFF = V3(300, 0, 0); const boat = new THREE.Group(); boat.position.copy(BOFF); scene.add(boat);
(() => { const wm = new THREE.MeshStandardMaterial({color: 0xe9e7e0, roughness: .55}), bl = new THREE.MeshStandardMaterial({color: 0x1d3b5c, roughness: .5}), dk = new THREE.MeshStandardMaterial({color: 0x8d9296, roughness: .7}), gl = new THREE.MeshStandardMaterial({color: 0x10181f, roughness: .2, metalness: .6});
  const sh = new THREE.Shape(); sh.moveTo(-2.4, -.9); sh.lineTo(1.4, -.9); sh.quadraticCurveTo(2.7, -.5, 3.0, 0); sh.quadraticCurveTo(2.7, .5, 1.4, .9); sh.lineTo(-2.4, .9); sh.lineTo(-2.4, -.9);
  const hull = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, {depth: .62, bevelEnabled: false}), wm); hull.rotation.x = -Math.PI / 2; hull.position.y = -.02; boat.add(hull);
  const stripe = new THREE.Mesh(new THREE.ExtrudeGeometry(sh, {depth: .12, bevelEnabled: false}), bl); stripe.rotation.x = -Math.PI / 2; stripe.position.y = .0; stripe.scale.set(1.01, 1.01, 1); boat.add(stripe);
  const deck = new THREE.Mesh(new THREE.BoxGeometry(5.3, .04, 1.7), dk); deck.position.set(.28, .62, 0); boat.add(deck);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(1.5, .95, 1.25), wm); cab.position.set(.7, 1.12, 0); boat.add(cab); const win = new THREE.Mesh(new THREE.BoxGeometry(1.52, .3, 1.0), gl); win.position.set(.7, 1.3, 0); boat.add(win);
  const roof = new THREE.Mesh(new THREE.BoxGeometry(1.7, .06, 1.45), dk); roof.position.set(.7, 1.62, 0); boat.add(roof);
  const mk = (a, b) => { const m = new THREE.Mesh(cableGeo, dk); seg(m, a, b, .045); boat.add(m); };
  mk(V3(-2.0, .64, .75), V3(-2.65, 2.2, .35)); mk(V3(-2.0, .64, -.75), V3(-2.65, 2.2, -.35)); mk(V3(-2.65, 2.2, .45), V3(-2.65, 2.2, -.45)); mk(V3(-2.65, 2.2, .35), V3(-3.25, 2.12, .0)); mk(V3(-2.65, 2.2, -.35), V3(-3.25, 2.12, 0));
  const drum = new THREE.Mesh(new THREE.CylinderGeometry(.34, .34, .7, 18), new THREE.MeshStandardMaterial({color: 0xc9892e, roughness: .5, metalness: .4})); drum.rotation.x = Math.PI / 2; drum.position.set(-1.45, .98, 0); boat.add(drum); boat.userData.drum = drum;
  const rail = new THREE.Mesh(new THREE.BoxGeometry(5.0, .04, .04), dk); rail.position.set(.1, 1.1, .82); boat.add(rail); const rail2 = rail.clone(); rail2.position.z = -.82; boat.add(rail2);
  const ant = new THREE.Mesh(cableGeo, dk); seg(ant, V3(1.0, 1.65, .3), V3(1.0, 2.6, .3), .02); boat.add(ant); })();
const miniBoat = boat.clone(true); miniBoat.position.set(7.4, 0, 1.2); miniBoat.rotation.y = .8; miniBoat.scale.setScalar(.2); scene.add(miniBoat);
const PUL = V3(-3.25, 2.12, 0), DRUM = V3(-1.45, 1.3, 0);
const splashN = 90, splashV = (() => { const r = rng(88), a = []; for (let i = 0; i < splashN; i++) { const th = r() * 6.283, sp = .5 + r() * 1.7; a.push([Math.cos(th) * sp * .6, 1.2 + r() * 2.6, Math.sin(th) * sp * .6]); } return a; })();
const splash = (() => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(splashN * 3), 3)); const m = new THREE.Points(g, new THREE.PointsMaterial({size: .07, sizeAttenuation: true, color: 0xf2fbff, transparent: true, opacity: .9, depthWrite: false})); m.frustumCulled = false; scene.add(m); return m; })();
const ringM = new THREE.Mesh(new THREE.RingGeometry(.95, 1, 48), new THREE.MeshBasicMaterial({color: 0xffffff, transparent: true, opacity: 0, side: THREE.DoubleSide, fog: false, depthWrite: false})); ringM.rotation.x = -Math.PI / 2; scene.add(ringM);
const T_SPL = 12.2;
const bubN = 160, bubT = Array.from({length: bubN}, (_, i) => V["423"] * 0 + 12.3 + i * (4.2 / bubN)), bubR = (() => { const r = rng(7); return Array.from({length: bubN}, () => [(r() - .5) * .3, (r() - .5) * .3, .3 + r() * .5]); })();
const bubbles = (() => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(bubN * 3), 3)); const m = new THREE.Points(g, new THREE.PointsMaterial({size: .06, sizeAttenuation: true, color: 0xdff6ff, transparent: true, opacity: .8, depthWrite: false})); m.frustumCulled = false; scene.add(m); return m; })();

/* ---------- corte transversal (concepto) ---------- */
const secG = new THREE.Group(); scene.add(secG);
const gridTex = canvasTex(256, 256, (c, w, h) => { c.fillStyle = "#05090d"; c.fillRect(0, 0, w, h); c.strokeStyle = "rgba(160,200,215,.10)"; c.lineWidth = 2; for (let i = 0; i <= 8; i++) { c.beginPath(); c.moveTo(i * w / 8, 0); c.lineTo(i * w / 8, h); c.stroke(); c.beginPath(); c.moveTo(0, i * h / 8); c.lineTo(w, i * h / 8); c.stroke(); } }, [20, 20]);
const back = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshBasicMaterial({map: gridTex, fog: false})); back.position.set(0, -50, -14); secG.add(back);
const seaMat = new THREE.MeshBasicMaterial({color: 0x1470a0, transparent: true, opacity: .26, fog: false, depthWrite: false}); const sea = new THREE.Mesh(new THREE.PlaneGeometry(60, 80), seaMat); sea.position.set(64, -40, -3); secG.add(sea);
const bay = new THREE.Mesh(new THREE.PlaneGeometry(80, .45), new THREE.MeshBasicMaterial({color: 0x39d0c0, transparent: true, opacity: .55, fog: false})); bay.position.set(-2, -.22, -2); secG.add(bay);
const lvl = new THREE.Mesh(new THREE.PlaneGeometry(240, .06), new THREE.MeshBasicMaterial({color: 0xf2ebdd, transparent: true, opacity: .5, fog: false})); lvl.position.set(0, 0, -2); secG.add(lvl);
const tunnelPaths = [[[4.6, -30, 0], [10, -33, 0], [16, -31, 0], [21, -34, 0], [27, -28, 0], [31, -20, 0], [33.5, -8, 0], [34.5, -.3, 0]], [[4.2, -37, 0], [11, -41, 0], [18, -40, 0], [24, -44, 0], [30, -41, 0], [35.5, -36, 0], [41, -27, 0]], [[4.4, -23, 0], [9, -21, 0], [14, -16.5, 0], [20, -17, 0], [25, -11, 0]]];
const tunnels = tunnelPaths.map((pts, k) => { const curve = new THREE.CatmullRomCurve3(pts.map((p) => V3(...p))), tg = new THREE.TubeGeometry(curve, 160, k ? .24 : .3, 10, false); const m = new THREE.Mesh(tg, new THREE.MeshBasicMaterial({color: k === 1 ? 0xffb347 : 0x4ee0ff, transparent: true, opacity: .95, fog: false})); const halo = new THREE.Mesh(new THREE.TubeGeometry(curve, 160, .75, 8, false), new THREE.MeshBasicMaterial({color: k === 1 ? 0xff8a1f : 0x1aa7e0, transparent: true, opacity: .14, blending: THREE.AdditiveBlending, depthWrite: false, fog: false})); secG.add(m, halo); const pulse = new THREE.Mesh(new THREE.SphereGeometry(.7, 12, 12), new THREE.MeshBasicMaterial({color: 0xffffff, transparent: true, opacity: .9, blending: THREE.AdditiveBlending, fog: false})); secG.add(pulse); return {curve, m, halo, pulse, n: tg.index.count, radial: 10}; });
const dashG = new THREE.BufferGeometry().setFromPoints([V3(0, -42.4, 0), V3(0, -62, 0)]); const dash = new THREE.Line(dashG, new THREE.LineDashedMaterial({color: 0xf2ebdd, dashSize: .5, gapSize: .5, transparent: true, opacity: .55, fog: false})); dash.computeLineDistances(); secG.add(dash);
const amb = new THREE.AmbientLight(0x2a5a66, 1.0); scene.add(amb); const dir = new THREE.DirectionalLight(0xbfe6ee, 1.0); dir.position.set(0, 20, 30); scene.add(dir);

/* ---------- cámara y entorno por plano ---------- */
const S = TL.shots; const inS = (n, t) => t >= S[n][0] && t < S[n][1]; const prog = (n, t) => cl((t - S[n][0]) / (S[n][1] - S[n][0]));
const P = (t) => V3(0, -depthM(t) / 10, 0);
let camPos = V3(), camLook = V3(), camUp = V3(0, 1, 0), camFov = 48, sectionMode = false;
const shake = (t, a) => V3(Math.sin(t * 37.3) + Math.sin(t * 23.1 + 1.7), Math.sin(t * 41.9 + .4) + Math.sin(t * 19.7), Math.sin(t * 31.1 + 2.2)).multiplyScalar(a * .5);
function aerialCam(t, h, roll) { camPos.set(0, h, .001); camLook.set(0, 0, 0); camUp.set(Math.sin(roll), 0, -Math.cos(roll)); camFov = 44; }
function planCam(t) { sectionMode = false; camUp.set(0, 1, 0); camFov = 48;
  if (inS("aerial_a", t)) { const p = prog("aerial_a", t); aerialCam(t, lerp(64, 17, eio(p)), .5 + .22 * t); }
  else if (inS("plunge", t)) { const p = prog("plunge", t), y = lerp(17, -17, eio(p)); camPos.set(2.2 * Math.sin(p * 2.4), y, 1.3 * Math.sin(p * 3)); camLook.set(0.4, y - 9, 0); camUp.set(Math.sin(.5 + .22 * 2.7 + p * 1.4), 0, -Math.cos(.5 + .22 * 2.7 + p * 1.4)); camFov = lerp(48, 62, eio(p)); }
  else if (inS("boat_wide", t)) { const p = prog("boat_wide", t); camPos.copy(BOFF).add(V3(lerp(6.8, 4.6, p), lerp(1.6, 1.2, p), lerp(9.5, 7.0, p))); camLook.copy(BOFF).add(V3(-.6, 1.05, 0)); camFov = 42; }
  else if (inS("boat_deck", t)) { const p = prog("boat_deck", t); camPos.copy(BOFF).add(V3(lerp(-6.4, -5.2, p), lerp(1.8, 1.55, p), lerp(4.4, 3.4, p))); camLook.copy(BOFF).add(V3(-2.6, 1.25, 0)); camFov = 40; }
  else if (inS("boat_low", t)) { const p = prog("boat_low", t), cy = ctdPos(t).y; camPos.copy(BOFF).add(V3(-4.7 + .3 * p, .5, 2.3)); camLook.copy(BOFF).add(V3(-3.0, Math.max(.2, cy * .8), 0)); camFov = 44; }
  else if (inS("under", t)) { const pm = P(t); const tt = t;
    if (tt < V["200"]) { const p = (tt - 12.35) / (V["200"] - 12.35); camPos.set(1.7, pm.y + .5 + .4 * p, 1.5); camLook.copy(pm); camFov = 56; }
    else if (tt < V["300"]) { const p = (tt - V["200"]) / (V["300"] - V["200"]); camPos.set(.8 + .7 * p, pm.y - 2.1, 1.0 + .4 * p); camLook.set(0, pm.y + 1.6, 0); camFov = 62; }
    else if (tt < V["400"]) { const p = (tt - V["300"]) / (V["400"] - V["300"]); const wr = holeR(pm.y) - .9; camPos.set(wr, pm.y + .1, .5 + .4 * p); camLook.set(0, pm.y - .15, 0); camFov = 58; }
    else if (tt < 20.0) { const p = (tt - V["400"]) / (20.0 - V["400"]); camPos.set(.9 - .3 * p, pm.y + 1.5 - .5 * p, 1.1); camLook.set(0, pm.y - .3, 0); camFov = 52; }
    else if (tt < V["423"]) { const p = (tt - 20.0) / (V["423"] - 20.0); camPos.set(.42 - .1 * p, pm.y + .12, .62 - .08 * p); camLook.set(.06, pm.y + .2, 0); camFov = 38; }
    else if (tt < V.abismo_continuaba) { const p = (tt - V["423"]) / (V.abismo_continuaba - V["423"]); camPos.set(.25 + .35 * p, pm.y + .3 + .5 * p, .9 + .5 * p); camLook.set(0, pm.y, 0); camFov = lerp(34, 46, p); camPos.add(shake(tt, .05 * Math.exp(-(tt - V["423"]) * 2.5))); }
    else { const p = eio((tt - V.abismo_continuaba) / (25 - V.abismo_continuaba)); camPos.set(lerp(.6, 0, p), pm.y + lerp(.8, 7.5, p), lerp(1.4, 3.4, p)); camLook.set(0, pm.y - lerp(0, 4.5, p), 0); camFov = lerp(46, 58, p); } }
  else if (S.section[0] <= t && t < S.karst[1]) { sectionMode = true; camUp.set(0, 1, 0);
    if (t < 27.6) { const p = (t - 25) / 2.6; camPos.set(0, lerp(-23.5, -25.5, p), 80); camLook.set(0, camPos.y, 0); camFov = 30; }
    else if (t < S.section[1]) { const p = eio((t - 27.6) / 7.9); camPos.set(Math.sin(p * 2) * .8, lerp(-25.5, -39, p), lerp(80, 36, p)); camLook.set(0, camPos.y - .3, 0); camFov = 30; }
    else { const p = (t - S.karst[0]) / (S.karst[1] - S.karst[0]); camPos.set(lerp(15, 17.5, p), lerp(-30, -31.5, p), 126); camLook.set(camPos.x, camPos.y, 0); camFov = 38; } }
  else if (inS("aerial_b", t)) { const p = prog("aerial_b", t); const h = lerp(58, 2.2, Math.pow(p, 1.6)); aerialCam(t, h, 1.2 + .1 * (t - 42.3) + .25 * Math.pow(p, 3)); camFov = 44; }
  else { aerialCam(t, 1.4, 4); } }
function ctdPos(t) { // posición del CTD en cubierta/agua y luego en el abismo
  if (t < 12.35) { const sw = sm(9.2, 10.2, t), x = lerp(-1.75, -3.05, sw), y = t < 10.4 ? 1.2 + .03 * Math.sin(t * 3) : 1.2 - .247 * (t - 10.4) ** 2; return BOFF.clone().add(V3(x + .04 * Math.sin(t * 2.1) * (1 - sm(10.2, 10.9, t)), y, 0)); }
  return P(t); }

/* ---------- overlays DOM ---------- */
const ov = document.getElementById("ov"); const els = {};
function mk(id, cls, css, html) { const d = document.createElement("div"); d.id = id; d.className = cls; Object.assign(d.style, css); d.innerHTML = html; ov.appendChild(d); els[id] = d; return d; }
const vig = document.createElement("div"); vig.id = "vig"; ov.appendChild(vig); const shade = document.createElement("div"); shade.id = "shade"; ov.appendChild(shade); const tint = document.createElement("div"); tint.id = "tint"; ov.appendChild(tint);
const C = {left: "70px"};
mk("kick", "a in", {left: "70px", top: "170px", font: "700 30px Manrope", letterSpacing: ".24em"}, "BAHÍA DE CHETUMAL · MÉXICO<div style='width:120px;height:3px;background:#C1272D;margin-top:14px'></div>");
mk("date", "a", {left: "70px", top: "1340px", font: "700 74px/1 Manrope", letterSpacing: ".02em"}, "DICIEMBRE 2023<div class='in' style='font:400 30px Inter;margin-top:16px;letter-spacing:0;opacity:.88'>Perfilador CTD · expedición científica</div><div class='in' style='font:400 24px Inter;margin-top:12px;opacity:.6;letter-spacing:0'>Recreación conceptual</div>");
mk("dnum", "a", {right: "130px", top: "170px", textAlign: "right", font: "700 120px/1 Manrope"}, "<span id='dv'>0</span><span style='font-size:52px;margin-left:10px'>m</span><div class='in' style='font:400 26px Inter;letter-spacing:.2em;text-transform:uppercase;opacity:.75;margin-top:6px'>profundidad</div>");
const gauge = mk("gauge", "a", {left: "0", top: "0", width: "1080px", height: "1920px", whiteSpace: "normal", textShadow: "none"}, ""); const gTop = 300, gBot = 1400, gX = 940, gMax = 450;
for (let m = 0; m <= 450; m += 50) { const y = gTop + (m / gMax) * (gBot - gTop), big = m % 100 === 0; gauge.insertAdjacentHTML("beforeend", `<div style="position:absolute;left:${gX - (big ? 34 : 18)}px;top:${y}px;width:${big ? 34 : 18}px;height:2px;background:rgba(242,235,221,${big ? .8 : .45})"></div>${big ? `<div class="in" style="position:absolute;left:${gX - 118}px;top:${y - 15}px;font:400 26px Inter;opacity:.8;width:70px;text-align:right">${m}</div>` : ""}`); }
gauge.insertAdjacentHTML("beforeend", `<div style="position:absolute;left:${gX}px;top:${gTop}px;width:2px;height:${gBot - gTop}px;background:rgba(242,235,221,.5)"></div><div id="gmk" style="position:absolute;left:${gX - 46}px;top:0;width:0;height:0;border-left:30px solid #E3A13B;border-top:14px solid transparent;border-bottom:14px solid transparent;margin-top:-14px;filter:drop-shadow(0 0 10px rgba(227,161,59,.9))"></div>`);
mk("pop", "a", {left: "0", width: "1080px", textAlign: "center", top: "700px", font: "700 200px/1 Manrope"}, "200<div style='font-size:50px;letter-spacing:.4em;margin-top:6px'>METROS</div>");
mk("slam", "a", {left: "0", width: "1080px", textAlign: "center", top: "640px", font: "700 470px/1 Manrope", color: "#fff"}, "423<div style='font-size:84px;letter-spacing:.45em;margin-top:0;padding-left:.45em'>METROS</div>");
mk("nofondo", "a", {left: "0", width: "1080px", textAlign: "center", top: "1190px", font: "700 128px/1 Manrope"}, "SIN FONDO<div class='in' style='font:400 32px Inter;letter-spacing:.28em;text-transform:uppercase;margin-top:22px;opacity:.85'>fondo no alcanzado</div><div id='nfl' style='width:0;height:4px;background:#C1272D;margin:20px auto 0'></div>");
const ruler = mk("ruler", "a", {left: "0", top: "0", width: "1080px", height: "1920px", textShadow: "none"}, "");
for (const m of [0, 100, 200, 300, 400]) ruler.insertAdjacentHTML("beforeend", `<div class="in" id="rl${m}" style="position:absolute;left:70px;font:400 28px Inter;color:#cfd8d8;width:150px"><span style="display:inline-block;width:46px;height:2px;background:#cfd8d8;vertical-align:middle;margin-right:14px"></span>${m} m</div>`);
ruler.insertAdjacentHTML("beforeend", `<div id="rtag" style="position:absolute;left:0;font:700 40px/1.1 Manrope;color:#fff;text-shadow:0 0 18px rgba(0,0,0,.8)">423 m<div class="in" style="font:400 26px Inter;letter-spacing:.12em;text-transform:uppercase;opacity:.8;margin-top:6px">fondo no alcanzado</div></div>`);
mk("src", "a in", {left: "70px", top: "1470px", font: "400 24px Inter", opacity: 0, color: "#b9c4c4"}, "Datos: Alcérreca-Huerta et al. · Frontiers in Marine Science (2023, 2024)");
const curvesBox = mk("curves", "a", {left: "70px", top: "1130px", width: "880px", height: "380px", whiteSpace: "normal", textShadow: "none", borderRadius: "22px", background: "linear-gradient(135deg,rgba(8,14,18,.86),rgba(4,8,11,.8))", border: "1.5px solid rgba(242,235,221,.25)"}, "<div style='position:absolute;left:34px;top:24px;font:700 28px Manrope;letter-spacing:.18em'>PERFIL CTD</div><div style='position:absolute;right:34px;top:26px;font:400 22px Inter;color:#E3A13B'>— TEMPERATURA</div><div style='position:absolute;right:34px;top:56px;font:400 22px Inter;color:#4ee0ff'>— SALINIDAD</div><div style='position:absolute;left:34px;bottom:20px;font:400 22px Inter;opacity:.7'>- - esperado   ━ medido</div><canvas id='cv' width='1760' height='560' style='position:absolute;left:0;top:70px;width:880px;height:280px'></canvas>");
const cv = curvesBox.querySelector("canvas").getContext("2d");
mk("hyp", "a", {left: "70px", top: "190px", font: "700 74px/1.04 Manrope", letterSpacing: ".01em"}, "<div class='in' style='display:inline-block;font:700 24px Manrope;letter-spacing:.24em;padding:10px 16px;border:1.5px solid #D8343B;color:#f0a9ad;border-radius:99px;margin-bottom:22px'>HIPÓTESIS</div><br>¿CONEXIONES<br><span class='red'>SUBTERRÁNEAS</span>?<div class='in' style='font:400 26px Inter;letter-spacing:0;margin-top:20px;opacity:.7'>Ilustración conceptual</div>");
mk("caribe", "a", {left: "640px", top: "1300px", font: "700 40px/1 Manrope", letterSpacing: ".2em", color: "#8fd8ff"}, "MAR<br>CARIBE");
mk("qm", "a", {left: "0", top: "0", font: "700 90px/1 Manrope", color: "#ffb347", textShadow: "0 0 24px rgba(255,170,60,.8)"}, "?");
mk("title", "a", {left: "0", width: "1080px", textAlign: "center", top: "780px", font: "700 214px/1 Manrope", letterSpacing: "-.01em"}, "TAAM JA’");
mk("ust", "a", {left: "0", width: "1080px", textAlign: "center", top: "176px", font: "700 78px/1 Manrope", letterSpacing: ".06em"}, "USTEDES ELIGIERON");
mk("sub", "a", {left: "0", width: "1080px", textAlign: "center", top: "440px", font: "700 52px/1.15 Manrope", letterSpacing: ".1em"}, "<span class='red'>—</span> EL ABISMO DE MÉXICO <span class='red'>—</span>");
mk("gracias", "a", {left: "0", width: "1080px", textAlign: "center", top: "1390px", font: "700 52px/1 Manrope", letterSpacing: ".2em"}, "GRACIAS POR PARTICIPAR");
const people = COMM.comments && COMM.comments.length ? COMM.comments : [{handle: "@ChabeloRomero-x9w"}, {handle: "@luisanzurez6739"}];
people.slice(0, 2).forEach((c, i) => { const d = document.createElement("div"); d.className = "card"; d.id = "card" + i; d.style.top = (590 + i * 400) + "px"; d.innerHTML = `<div class="h">${c.handle}</div>` + (c.image ? `<img src="${c.image}">` : c.text ? `<div class="t">“${c.text}”</div>` : `<div class="chip">Eligió este tema</div>`); ov.appendChild(d); els["card" + i] = d; });
mk("cta1", "a", {left: "0", width: "1080px", textAlign: "center", top: "610px", font: "700 104px/1.04 Manrope"}, "DESCUBRE<br>EL DOCUMENTAL<br>COMPLETO");
mk("cta2", "a", {left: "0", width: "1080px", textAlign: "center", top: "1010px", font: "700 66px/1 Manrope", letterSpacing: ".12em", color: "#F2EBDD"}, "<span style='display:inline-block;background:rgba(176,28,34,.94);padding:20px 36px 20px 46px;border-radius:14px;box-shadow:0 10px 40px rgba(0,0,0,.5)'>EN NUESTRO CANAL</span><div id='cta3' style='width:0;height:5px;background:#F2EBDD;margin:26px auto 0'></div>");
mk("open", "a", {left: "0", width: "1080px", textAlign: "center", top: "1240px", font: "700 56px/1.1 Manrope", letterSpacing: ".12em"}, "¿QUÉ HAY MÁS ABAJO?");
mk("tag", "a", {left: "0", width: "1080px", textAlign: "center", top: "1260px", font: "700 58px/1.15 Manrope", letterSpacing: ".04em"}, "TODA HISTORIA TIENE<br>ALGO OCULTO.<div id='tgl' style='width:0;height:4px;background:#C1272D;margin:26px auto 0'></div>");
const logo = document.createElement("img"); logo.src = "/scenes/taam_ja/assets/logo.png"; Object.assign(logo.style, {position: "absolute", left: "230px", top: "420px", width: "620px", height: "620px", opacity: 0, borderRadius: "50%"}); ov.appendChild(logo);
const flash = document.createElement("div"); flash.id = "flash"; ov.appendChild(flash); const blk = document.createElement("div"); blk.id = "blk"; ov.appendChild(blk);
const fade = (t, a, b, fi = .3, fo = .3) => Math.min(sm(a, a + fi, t), 1 - sm(b - fo, b, t));
const place = (el, o, x = 0, y = 0, s = 1) => { el.style.opacity = o.toFixed(3); el.style.transform = `translate(${x}px,${y}px) scale(${s})`; };
const dv = document.getElementById("dv"); els.gmk = document.getElementById("gmk"); els.rtag = document.getElementById("rtag");

function overlays(t) {
  place(els.kick, fade(t, .35, 3.0), -30 * (1 - eout((t - .35) / .6)), 0);
  place(els.date, fade(t, 7.25, 9.7), 0, 22 * (1 - eout((t - 7.25) / .6)));
  const D = depthM(t), dshow = t >= V["423"] ? 423 : Math.floor(D); dv.textContent = dshow; const hud = fade(t, 12.5, 25.0, .4, .5);
  place(els.dnum, hud, 0, 0, 1); place(els.gauge, hud); els.gmk.style.top = (gTop + cl(D / gMax, 0, 1) * (gBot - gTop)) + "px";
  let p = 0; for (const [k, sz] of [["200", 190], ["300", 240], ["400", 300]]) { const a = V[k] - .02, q = fade(t, a, a + .75, .06, .5); if (q > .01) { els.pop.firstChild.textContent = k; els.pop.style.font = `700 ${sz}px/1 Manrope`; place(els.pop, q, 0, 0, 1.12 - .12 * eout((t - a) / .35)); p = 1; } }
  if (!p) place(els.pop, 0);
  const s0 = V["423"], sq = t >= s0 - .02 && t < s0 + 2.1 ? Math.min(1, 1 - sm(s0 + 1.1, s0 + 1.9, t)) : 0; place(els.slam, sq, 0, 0, 1.18 - .18 * eout((t - s0) / .4));
  flash.style.opacity = t >= s0 - .02 && t < s0 + .4 ? (1 - sm(s0, s0 + .4, t)) * .75 : 0;
  place(els.nofondo, fade(t, 23.1, 25.0, .5, .3), 0, 0); document.getElementById("nfl").style.width = (560 * eout((t - 23.4) / .8)) + "px";
  /* sección */
  const secOn = fade(t, 25.0, 29.4, .5, .6), prj = (x, y) => { const v = V3(x, y, 0).project(cam); return [(v.x * .5 + .5) * W, (-v.y * .5 + .5) * H]; };
  if (secOn > .01 || sectionMode) { cam.updateMatrixWorld(); for (const m of [0, 100, 200, 300, 400]) { const [, py] = prj(-9, -m / 10); const e = document.getElementById("rl" + m); e.style.top = (py - 17) + "px"; } const [tx, ty] = prj(7.2, -42.35); els.rtag.style.left = Math.min(tx, 700) + "px"; els.rtag.style.top = (ty - 40) + "px"; }
  place(els.ruler, secOn); els.rtag.style.opacity = fade(t, 25.4, 29.0, .4, .5);
  place(els.src, fade(t, 25.6, 29.6, .5, .5) * .85);
  /* curvas */
  const cp = fade(t, 29.4, 35.4, .6, .6); place(els.curves, cp, 0, 14 * (1 - cp));
  if (cp > .01) { const w = 1760, h = 560; cv.clearRect(0, 0, w, h); const tt = t - 29.4; const draw = (fn, col, dashed) => { cv.beginPath(); cv.lineWidth = 7; cv.strokeStyle = col; cv.setLineDash(dashed ? [18, 16] : []); const upto = dashed ? 1 : cl(tt / 5.6); for (let i = 0; i <= 220; i++) { const u = i / 220; if (u > upto) break; const x = 40 + u * (w - 80), y = h * .5 - fn(u) * h * .36; i ? cv.lineTo(x, y) : cv.moveTo(x, y); } cv.stroke(); };
    const T = (u, dev) => .05 * Math.sin(u * 14) + (dev ? 1.1 * sm(.3, .62, u) - .55 * sm(.62, .9, u) : 0) - .4 + .45 * u * 0, Sl = (u, dev) => .05 * Math.sin(u * 11 + 1) + (dev ? -.95 * sm(.5, .74, u) + .6 * sm(.74, 1, u) : 0) + .35;
    cv.strokeStyle = "rgba(242,235,221,.18)"; cv.lineWidth = 2; cv.setLineDash([]); cv.beginPath(); cv.moveTo(40, h * .5); cv.lineTo(w - 40, h * .5); cv.stroke();
    cv.globalAlpha = .5; draw((u) => T(u, 0), "#E3A13B", true); draw((u) => Sl(u, 0), "#4ee0ff", true); cv.globalAlpha = 1; draw((u) => T(u, 1), "#E3A13B", false); draw((u) => Sl(u, 1), "#4ee0ff", false); }
  /* hipótesis */
  place(els.hyp, fade(t, 36.2, 41.6, .5, .6), 0, 20 * (1 - eout((t - 36.2) / .7))); place(els.caribe, fade(t, 39.25, 42.0, .5, .5));
  const qq = fade(t, 40.2, 42.2, .4, .4); if (qq > .01) { cam.updateMatrixWorld(); const [x, y] = prj(36.5, -2.2); els.qm.style.left = x - 30 + "px"; els.qm.style.top = y - 50 + "px"; } place(els.qm, qq * .0 + qq * (.5 + .5 * Math.sin(t * 6)));
  /* título y comunidad */
  const tt0 = V.taamja, tIn = sm(tt0 - .02, tt0 + .12, t), move = eio((t - 44.5) / .8), ty = lerp(0, -520, move), sc = lerp(1, .6, move);
  els.title.style.opacity = (tIn * (1 - sm(54.0, 54.5, t))).toFixed(3); els.title.style.transform = `translateY(${ty}px) scale(${sc * (1 + .14 * (1 - eout((t - tt0) / .45)))})`;
  place(els.ust, fade(t, V.votos - .05, 54.1, .35, .35), 0, 18 * (1 - eout((t - V.votos) / .5)));
  place(els.sub, fade(t, V.elegido - .6, 54.1, .45, .35));
  [0, 1].forEach((i) => { const el = els["card" + i]; if (el) { const a = 47.7 + i * 1.3; place(el, fade(t, a, 54.0, .45, .4), 0, 40 * (1 - eout((t - a) / .6))); } });
  place(els.gracias, fade(t, 50.2, 54.1, .5, .35));
  shade.style.opacity = (fade(t, 44.3, 57.6, .6, .8) * .85).toFixed(3);
  /* CTA */
  const c1 = fade(t, 54.5, 57.5, .2, .35); place(els.cta1, c1, 0, 20 * (1 - eout((t - 54.5) / .45)), 1); place(els.cta2, fade(t, V.canal - .2, 57.5, .3, .35)); document.getElementById("cta3").style.width = (560 * eout((t - 56.5) / .8)) + "px";
  place(els.open, fade(t, 59.8, 62.2, .5, .5)); place(els.tag, fade(t, 62.05, 66, .6, .01)); document.getElementById("tgl").style.width = (520 * eout((t - 62.5) / .9)) + "px";
  logo.style.opacity = (sm(62.6, 63.7, t)).toFixed(3); logo.style.transform = `scale(${1.05 - .05 * eout((t - 62.6) / 1.4)})`;
  blk.style.opacity = t > 65.2 ? sm(65.2, 65.48, t) : 0;
  const bk = t < .0001 ? 1 : 0; tint.style.opacity = 0;
}

/* ---------- actualización por fotograma ---------- */
function update(t) {
  planCam(t); camPos.add(shake(t, t > 20 && t < 20.72 ? .004 : .006)); cam.position.copy(camPos); cam.up.copy(camUp); cam.fov = camFov; cam.updateProjectionMatrix(); cam.lookAt(camLook); cam.updateMatrixWorld();
  const under = !sectionMode && cam.position.y < .05 && Math.abs(cam.position.x) < 30; const depthU = Math.max(0, -cam.position.y);
  const wt = sm(.4, -.3, cam.position.y); const aqua = new THREE.Color(.06, .5, .58), deepC = new THREE.Color(.004, .014, .022);
  const fogCol = deepC.clone().lerp(aqua, Math.exp(-depthU / 1.8)); const bright = sectionMode ? 0 : 1;
  surfU.uTime.value = t; surfU.uCam.value.copy(cam.position); surfU.uFogCol.value.copy(fogCol); surfU.uFogD.value = .05 + .03 * Math.min(1, depthU / 6);
  skyU.uDim.value = wt * (.55 + .45 * (1 - Math.exp(-depthU / 6))); skyU.uFogCol.value.copy(fogCol);
  const dpt = cam.position.y; const air = !sectionMode && !under;
  sky.position.copy(cam.position); sky.visible = !sectionMode; surf.visible = !sectionMode; secG.visible = sectionMode; snow.visible = !sectionMode && cam.position.y < 3 && cam.position.x < 50;
  boat.visible = miniBoat.visible = !sectionMode;
  scene.fog.color.copy(air ? new THREE.Color(.01, .05, .08) : fogCol); scene.fog.density = air ? .0006 : sectionMode ? 0 : (.055 + .035 * Math.min(1, depthU / 8) + (t > 19.6 && t < 25 ? .012 : 0));
  scene.background.copy(sectionMode ? new THREE.Color(.012, .02, .028) : air ? new THREE.Color(.004, .012, .022) : fogCol);
  amb.color.set(sectionMode ? 0x4a7f8c : air ? 0xbfd2d8 : 0x1b4a58); amb.intensity = sectionMode ? .7 : air ? .22 : .08 * Math.exp(-depthU / 5) + .02;
  dir.intensity = sectionMode ? 1.5 : air ? .25 : 1.4 * Math.exp(-depthU / 2.2); dir.color.set(air ? 0xffe6c8 : 0x8fd6e0); dir.position.set(sectionMode ? 0 : -6, sectionMode ? 10 : 20, sectionMode ? 40 : 4);
  wallU.uDay.value = sectionMode ? .5 : air ? 2.6 : .22; wallU.uK.value = sectionMode ? .05 : air ? .14 : .15;
  const sec = (t >= 25 ? 1 : 0); clip.constant = sectionMode ? 0 : 1e6; clip.normal.set(0, 0, -1);
  /* bandas de capas */
  const chg = sm(31.0, 34.8, t); bands.forEach((b, i) => { const base = fade(t, 27.4 + i * .35, 36.2, .8, .8) * (i === 0 ? .55 : .75); b.material.opacity = sectionMode ? base * (.55 + .45 * Math.sin(t * 2.2 + i * 1.7)) : 0; const col = [0x36d6c0, 0x8a5cff, 0x3aa8ff, 0xff9a3a, 0xd23a8a][i]; b.material.color.set(col); });
  /* instrumento, cable, luz, haz */
  const cp = ctdPos(t), onBoat = t < 12.35; ctd.position.copy(cp); ctd.visible = !(sectionMode && t >= 28); ctd.rotation.y = t * .22; ctd.rotation.z = onBoat ? .05 * Math.sin(t * 2.3) : .015 * Math.sin(t * 1.3);
  const blink = (Math.sin(t * 9) > .2 ? 1 : .15); ctd.userData.led.material.color.setRGB(.27 * blink, .88 * blink, 1 * blink); ctd.userData.led2.material.color.setRGB(1 * (1 - blink * .8), .69 * (1 - blink * .8), .25 * (1 - blink * .8));
  const topP = cp.clone().add(V3(0, .4, 0)); cable.visible = cable2.visible = !sectionMode;
  if (onBoat) { seg(cable, topP, PUL.clone().add(BOFF), .012); seg(cable2, PUL.clone().add(BOFF), DRUM.clone().add(BOFF), .012); boat.userData.drum && (boat.children.find((c) => c === boat.userData.drum).rotation.y = (t > 10.4 ? -1 : 0) * .247 * (t - 10.4) ** 2 * 4); }
  else { seg(cable, topP, V3(0, 12, 0), .012); cable2.visible = false; }
  ctdLight.position.copy(cp).add(V3(.12, .45, .4)); ctdLight.intensity = sectionMode ? 0 : onBoat ? 0 : (t > 19.9 && t < 22 ? 18 : 34); ctdLight.visible = !onBoat && !sectionMode;
  const bl = sectionMode ? 0 : (t >= 12.35 && t < 25 ? clamp01(1) : 0); const lbeam = lerp(1.4, 20, eio((t - V.abismo_continuaba) / 1.8)); beam.visible = !onBoat && !sectionMode && t >= 13; beam.position.copy(cp).add(V3(0, -.34, 0)); beam.scale.set(1 + .9 * sm(V.abismo_continuaba, 25, t), t < V["423"] ? 3.2 : lbeam, 1 + .9 * sm(V.abismo_continuaba, 25, t)); beamMat.uniforms.uA.value = .16;
  beacon.visible = sectionMode && t < 28.5; beacon.position.set(0, -42.4, 0); beacon.scale.setScalar(2.4 + .5 * Math.sin(t * 5));
  dash.visible = sectionMode && t < 29;
  /* salpicadura y burbujas */
  const ts = t - T_SPL, pos = splash.geometry.attributes.position.array; for (let i = 0; i < splashN; i++) { const v = splashV[i], k = ts > 0 ? ts : 0; pos[i * 3] = BOFF.x - 3.05 + v[0] * k; pos[i * 3 + 1] = Math.max(.0, v[1] * k - 4.4 * k * k) * (ts > 0 && ts < 1.3 ? 1 : -50); pos[i * 3 + 2] = v[2] * k; } splash.geometry.attributes.position.needsUpdate = true; splash.visible = !sectionMode;
  ringM.position.set(BOFF.x - 3.05, .02, 0); const rs = cl(ts / 1.6); ringM.scale.setScalar(.15 + 2.6 * eout(rs)); ringM.material.opacity = ts > 0 && ts < 1.6 ? .85 * (1 - rs) : 0;
  const bp = bubbles.geometry.attributes.position.array; for (let i = 0; i < bubN; i++) { const ts2 = bubT[i], age = t - ts2; if (age < 0 || age > 3.4 || onBoat) { bp[i * 3 + 1] = -9999; continue; } const q = P(ts2), r = bubR[i]; bp[i * 3] = q.x + r[0] * (1 + age); bp[i * 3 + 1] = q.y + age * (.6 + r[2]); bp[i * 3 + 2] = q.z + r[1] * (1 + age); } bubbles.geometry.attributes.position.needsUpdate = true; bubbles.visible = !sectionMode;
  snow.position.y = (t * .04) % 1;
  /* túneles (crecimiento y pulso) */
  tunnels.forEach((tn, k) => { const g = cl((t - (35.9 + k * .55)) / 2.9), cnt = Math.floor(g * (tn.n / (tn.radial * 6))) * tn.radial * 6; tn.m.geometry.setDrawRange(0, cnt); tn.halo.geometry.setDrawRange(0, cnt); tn.m.visible = tn.halo.visible = cnt > 0; const pu = ((t * .22 + k * .31) % 1) * g; tn.pulse.position.copy(tn.curve.getPoint(cl(pu, 0, .999))); tn.pulse.visible = g > .05; tn.pulse.scale.setScalar(.8 + .3 * Math.sin(t * 8)); });
  const sf = fade(t, 36.0, 42.3, .6, .5); seaMat.opacity = .26 * sm(38.8, 40.0, t); back.material.opacity = 1;
  overlays(t);
}
const clamp01 = (x) => cl(x);
window.renderAt = (t) => { update(t); renderer.render(scene, cam); return true; };
window.TLinfo = {depthM, ctdPos};
await document.fonts.ready; await Promise.all([document.fonts.load("700 20px Manrope"), document.fonts.load("400 20px Inter"), logo.decode().catch(() => {})]);
window.ready = true;
