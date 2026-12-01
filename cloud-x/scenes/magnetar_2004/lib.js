// Archivo Nexo · Magnetar 2004 · utilidades 3D compartidas (Three.js 0.170, determinista por t)
import * as THREE from "three";
export {THREE};
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, p) => a + (b - a) * p;
export const sm = (a, b, t) => { const p = cl((t - a) / (b - a)); return p * p * (3 - 2 * p); };
export const eo = (a, b, t) => { const p = cl((t - a) / (b - a)); return 1 - Math.pow(1 - p, 3); };
export const ei = (a, b, t) => { const p = cl((t - a) / (b - a)); return p * p * p; };
export const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const V = (x, y, z) => new THREE.Vector3(x, y, z);

export function canvasTex(w, h, draw, srgb = true) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
export const glowTex = canvasTex(128, 128, (c, w, h) => {
  const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2);
  g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.15, "rgba(255,255,255,.55)"); g.addColorStop(0.4, "rgba(255,255,255,.16)"); g.addColorStop(1, "rgba(255,255,255,0)");
  c.fillStyle = g; c.fillRect(0, 0, w, h);
});
export function glow(color, size, opacity = 1) {
  const m = new THREE.SpriteMaterial({map: glowTex, color, transparent: true, opacity, blending: THREE.AdditiveBlending, depthWrite: false});
  const s = new THREE.Sprite(m); s.scale.set(size, size, 1); return s;
}

/* ---------- GLSL común ---------- */
export const NOISE = `
float h31(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float vn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),
mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s;}
vec3 h33(vec3 p){p=vec3(dot(p,vec3(127.1,311.7,74.7)),dot(p,vec3(269.5,183.3,246.1)),dot(p,vec3(113.5,271.9,124.6)));return fract(sin(p)*43758.5453);}
vec2 worley(vec3 x){vec3 i=floor(x),f=fract(x);float d1=9.,d2=9.;
for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++)for(int c=-1;c<=1;c++){vec3 g=vec3(a,b,c);vec3 o=h33(i+g);float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}return vec2(d1,d2);}
`;

/* ---------- campo de estrellas (puntos con parpadeo) ---------- */
export function starfield(n, R, seed = 1, size = 2.2) {
  const r = rng(seed), pos = new Float32Array(n * 3), col = new Float32Array(n * 3), sz = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const u = r() * 2 - 1, a = r() * 6.2831, s = Math.sqrt(1 - u * u), rr = R * (0.85 + r() * 0.3);
    pos.set([s * Math.cos(a) * rr, u * rr, s * Math.sin(a) * rr], i * 3);
    const k = r(), tint = r(); const c = tint < 0.15 ? [0.65, 0.75, 1] : tint < 0.3 ? [1, 0.82, 0.65] : tint < 0.38 ? [1, 0.7, 0.9] : [0.92, 0.94, 1];
    const b = 0.25 + Math.pow(k, 5) * 1.6; col.set([c[0] * b, c[1] * b, c[2] * b], i * 3); sz[i] = size * (0.55 + Math.pow(r(), 6) * 2.4);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setAttribute("aSize", new THREE.BufferAttribute(sz, 1));
  const m = new THREE.ShaderMaterial({
    uniforms: {uT: {value: 0}, uPx: {value: 1}, uA: {value: 1}, uRip: {value: 0}, uRipPos: {value: 0}}, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: `attribute float aSize; attribute vec3 color; varying vec3 vC; uniform float uT,uPx,uRip,uRipPos; void main(){float rp=exp(-pow((normalize(position).y-uRipPos)/.07,2.))*uRip; vC=color*(.82+.18*sin(uT*1.3+position.x*3.1+position.y*7.7))*(1.+3.2*rp); gl_PointSize=aSize*uPx; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec3 vC; uniform float uA; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); a*=a; gl_FragColor=vec4(vC*a*uA,1.);}`,
  });
  const p = new THREE.Points(g, m); p.frustumCulled = false; p.userData.mat = m; return p;
}

/* ---------- superficie estelar (convección fbm) ---------- */
export function starSurface(R, colA, colB, seg = 64) {
  const m = new THREE.ShaderMaterial({
    uniforms: {uT: {value: 0}, uA: {value: new THREE.Color(colA)}, uB: {value: new THREE.Color(colB)}, uBright: {value: 1}, uScale: {value: 3.2}},
    vertexShader: `varying vec3 vO,vN,vV; void main(){vO=normalize(position); vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vV=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `${NOISE} varying vec3 vO,vN,vV; uniform float uT,uBright,uScale; uniform vec3 uA,uB;
void main(){ float n=fbm(vO*uScale+vec3(0.,uT*.07,uT*.05)); float g=fbm(vO*uScale*3.3+vec3(uT*.15,0.,0.)); float cell=vn(vO*uScale*7.+uT*.3);
 vec3 c=mix(uA,uB,smoothstep(.25,.75,n)); c*=.65+g*.9; c+=uB*pow(cell,6.)*.6;
 float f=clamp(dot(normalize(vN),normalize(vV)),0.,1.); c*=mix(.28,1.25,pow(f,.55)); gl_FragColor=vec4(c*uBright,1.);}`,
  });
  return new THREE.Mesh(new THREE.SphereGeometry(R, seg, seg), m);
}

/* ---------- Tierra / planeta procedural ---------- */
export function planet(R, opt = {}) {
  const u = {uT: {value: 0}, uSun: {value: V(1, 0.15, 0.6).normalize()}, uHitDir: {value: V(0, 1, 0)}, uHit: {value: 0}, uCity: {value: opt.city ?? 1}, uWater: {value: opt.water ?? 0.5},
    uLandA: {value: new THREE.Color(opt.landA ?? 0x24502c)}, uLandB: {value: new THREE.Color(opt.landB ?? 0x7a6e42)}, uOcean: {value: new THREE.Color(opt.ocean ?? 0x07224a)}, uClouds: {value: opt.clouds ?? 1}, uIon: {value: new THREE.Color(0x66e0ff)}};
  const surf = new THREE.Mesh(new THREE.SphereGeometry(R, 96, 96), new THREE.ShaderMaterial({
    uniforms: u,
    vertexShader: `varying vec3 vO,vN,vW; void main(){vO=normalize(position); vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `${NOISE} varying vec3 vO,vN,vW; uniform vec3 uSun,uLandA,uLandB,uOcean,uHitDir,uIon; uniform float uT,uCity,uWater,uClouds,uHit;
void main(){ vec3 N=normalize(vN); vec3 V=normalize(cameraPosition-vW);
 float h=fbm(vO*3.1+3.); float land=smoothstep(uWater-.02,uWater+.03,h);
 float rough=fbm(vO*9.);
 vec3 lc=mix(uLandA,uLandB,smoothstep(.45,.8,rough+h*.6)); lc=mix(lc,vec3(.9),smoothstep(.82,.93,abs(vO.y)));
 vec3 base=mix(uOcean*(.6+.7*fbm(vO*14.)),lc,land);
 float cl=fbm(vO*5.2+vec3(uT*.012,0.,uT*.006)); cl=smoothstep(.55,.8,cl)*uClouds*.8;
 float d=dot(N,uSun); float day=smoothstep(-.12,.22,d);
 vec3 spec=vec3(0.); vec3 R=reflect(-uSun,N); float sp=pow(max(dot(R,V),0.),240.)*(1.-land)*(1.-cl)*day; spec=vec3(.7,.8,1.)*sp*.35;
 vec3 dayc=(base*(.14+.85*max(d,0.))+spec); dayc=mix(dayc,vec3(.95,.97,1.)*(.15+max(d,0.)),cl*.85);
 vec3 night=base*.035+vec3(.01,.015,.03);
 float cn=fbm(vO*46.+7.)*.7+fbm(vO*130.)*.5; float reg=smoothstep(.42,.68,fbm(vO*7.+9.)); float lights=smoothstep(.60,.78,cn)*land*uCity*(1.-cl*.8)*reg; night+=vec3(1.,.72,.38)*lights*1.5+vec3(1.,.8,.55)*smoothstep(.0,1.,reg)*land*uCity*.05;
 vec3 col=mix(night,dayc,day);
 float tw=pow(1.-max(dot(N,V),0.),2.5); vec3 haze=mix(vec3(.12,.3,.8),vec3(.25,.55,1.),day)*tw*(.4+day*.9); col+=haze;
 float hv=max(dot(normalize(vO),normalize(uHitDir)),0.); col+=uIon*pow(hv,3.)*uHit*(.5+.5*sin(acos(clamp(dot(normalize(vO),normalize(uHitDir)),-1.,1.))*38.-uT*5.))*.7;
 gl_FragColor=vec4(col,1.);}`,
  }));
  const au = {uSun: u.uSun, uHitDir: u.uHitDir, uHit: u.uHit, uT: u.uT, uTint: {value: new THREE.Color(opt.atm ?? 0x4f9bff)}, uThin: {value: 1}};
  const atm = new THREE.Mesh(new THREE.SphereGeometry(R * 1.045, 96, 96), new THREE.ShaderMaterial({
    uniforms: au, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.FrontSide,
    vertexShader: `varying vec3 vN,vW,vO; void main(){vO=normalize(position); vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `varying vec3 vN,vW,vO; uniform vec3 uSun,uHitDir,uTint; uniform float uT,uHit,uThin;
void main(){ vec3 N=normalize(vN),V=normalize(cameraPosition-vW); float f=1.-max(dot(N,V),0.); float d=smoothstep(-.35,.4,dot(N,uSun));
 vec3 c=uTint*pow(f,3.2)*(.25+1.6*d)*uThin; float hv=max(dot(normalize(vO),normalize(uHitDir)),0.);
 float rip=.55+.45*sin(acos(clamp(dot(normalize(vO),normalize(uHitDir)),-1.,1.))*42.-uT*6.); c+=vec3(.55,.35,1.)*pow(f,2.)*pow(hv,2.5)*uHit*rip*1.6+vec3(.3,.9,1.)*pow(f,1.6)*pow(hv,5.)*uHit*.8;
 gl_FragColor=vec4(c,1.);}`,
  }));
  const g = new THREE.Group(); g.add(surf, atm); g.userData = {u, au, surf, atm}; return g;
}

/* ---------- Campo dipolar (líneas curvas animadas) ---------- */
// i-ésima línea: L (alcance ecuatorial), phi (azimut). twist: torsión; open: 0..1 expansión/reconexión
export function fieldLines(n, seed = 5) {
  const r = rng(seed), L = [], PH = [];
  for (let i = 0; i < n; i++) { L.push(2.2 + Math.pow(r(), 1.4) * 7.5); PH.push((i / n) * 6.2831 + r() * 0.3); }
  const seg = 72, geoms = [], group = new THREE.Group();
  const lines = L.map(() => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(seg * 3), 3)); g.setAttribute("color", new THREE.BufferAttribute(new Float32Array(seg * 3), 3)); const m = new THREE.LineBasicMaterial({vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false}); const l = new THREE.Line(g, m); l.frustumCulled = false; group.add(l); return l; });
  const np = n * 7, pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.BufferAttribute(new Float32Array(np * 3), 3)); pg.setAttribute("color", new THREE.BufferAttribute(new Float32Array(np * 3), 3));
  const pm = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uPx: {value: 1}, uS: {value: 1}}, vertexShader: `attribute vec3 color; varying vec3 vC; uniform float uPx,uS; void main(){vC=color; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=uS*uPx*(60./(-mv.z)); gl_Position=projectionMatrix*mv;}`, fragmentShader: `varying vec3 vC; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); gl_FragColor=vec4(vC*a*a,1.);}`});
  const pts = new THREE.Points(pg, pm); pts.frustumCulled = false; group.add(pts);
  const tmp = new THREE.Vector3();
  function pos(i, u, p, out) {
    const th0 = Math.asin(Math.sqrt(1 / L[i])); const th = th0 + (Math.PI - 2 * th0) * u; const s = Math.sin(th);
    let rr = L[i] * s * s; const open = p.open * (0.35 + 0.65 * (L[i] / 9.7));
    rr *= 1 + open * open * 3.2 * Math.pow(s, 4);
    const ph = PH[i] + p.twist * Math.cos(th) * (1 + 0.15 * L[i]) * (0.4 + 0.6 * s) + p.spin;
    out.set(rr * s * Math.cos(ph), rr * Math.cos(th), rr * s * Math.sin(ph)); return out;
  }
  function update(t, p) { // p: {twist, open, spin, color:[r,g,b], bright, flow}
    const c = p.color, bright = p.bright ?? 1;
    for (let i = 0; i < n; i++) {
      const a = lines[i].geometry.attributes.position.array, k = lines[i].geometry.attributes.color.array;
      for (let j = 0; j < seg; j++) { const u = j / (seg - 1); pos(i, u, p, tmp); a[j * 3] = tmp.x; a[j * 3 + 1] = tmp.y; a[j * 3 + 2] = tmp.z; const e = Math.sin(u * Math.PI); const f = e * 0.55 * bright * (1 - 0.6 * p.open); k[j * 3] = c[0] * f; k[j * 3 + 1] = c[1] * f; k[j * 3 + 2] = c[2] * f; }
      lines[i].geometry.attributes.position.needsUpdate = true; lines[i].geometry.attributes.color.needsUpdate = true;
      for (let q = 0; q < 7; q++) {
        const idx = i * 7 + q; const u = ((t * (p.flow ?? 0.18) * (1 + 2.2 * p.open) + q / 7 + i * 0.137) % 1 + 1) % 1; pos(i, u, p, tmp);
        const pa = pg.attributes.position.array, pc = pg.attributes.color.array; pa[idx * 3] = tmp.x; pa[idx * 3 + 1] = tmp.y; pa[idx * 3 + 2] = tmp.z; const e = Math.sin(u * Math.PI) * bright * 1.4 * (1 - 0.7 * p.open); pc[idx * 3] = 0.55 * e + c[0] * 0.4 * e; pc[idx * 3 + 1] = 0.7 * e; pc[idx * 3 + 2] = e;
      }
    }
    pg.attributes.position.needsUpdate = true; pg.attributes.color.needsUpdate = true;
  }
  group.userData = {update, pm}; return group;
}

/* ---------- Magnetar: esfera con corteza agrietada ---------- */
export function magnetarBody(R = 1) {
  const m = new THREE.ShaderMaterial({
    uniforms: {uT: {value: 0}, uStress: {value: 0}, uHot: {value: 0}},
    vertexShader: `varying vec3 vO,vN,vV; void main(){vO=normalize(position); vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vV=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `${NOISE} varying vec3 vO,vN,vV; uniform float uT,uStress,uHot;
void main(){ vec3 N=normalize(vN),V=normalize(vV); float f=clamp(dot(N,V),0.,1.);
 vec2 w=worley(vO*5.5); float edge=w.y-w.x; float crack=smoothstep(.12,.0,edge);
 float g=fbm(vO*14.); vec3 base=mix(vec3(.05,.07,.13),vec3(.22,.3,.55),g)*(.55+fbm(vO*30.)*.6);
 float rim=pow(1.-f,2.2); vec3 col=base*(.4+f*1.0)+vec3(.35,.55,1.)*rim*1.25;
 float pulse=.75+.25*sin(uT*3.+vO.y*5.); vec3 hot=mix(vec3(1.,.35,.55),vec3(1.,.9,.8),uHot);
 col+=hot*crack*uStress*(1.6+2.*uHot)*pulse; col+=vec3(.8,.4,1.)*smoothstep(.55,.95,fbm(vO*4.+uT*.1))*uStress*.35;
 col+=vec3(1.,.85,.9)*uHot*(.25+.35*f)*(.6+.8*fbm(vO*9.+uT)); gl_FragColor=vec4(col,1.);}`,
  });
  return new THREE.Mesh(new THREE.SphereGeometry(R, 96, 96), m);
}

/* ---------- ciudad nocturna (texturas de ventanas) ---------- */
export const windowTex = (seed, warm = 0.8) => canvasTex(256, 512, (c, w, h) => {
  const r = rng(seed); c.fillStyle = "#06070d"; c.fillRect(0, 0, w, h);
  for (let y = 6; y < h - 6; y += 16) for (let x = 8; x < w - 8; x += 14) {
    const on = r() < 0.55; if (!on) { c.fillStyle = "rgba(20,26,44,.8)"; c.fillRect(x, y, 8, 10); continue; }
    const k = r(); c.fillStyle = k < warm ? `rgba(255,${170 + (r() * 60) | 0},${90 + (r() * 60) | 0},${0.55 + r() * 0.45})` : `rgba(${150 + (r() * 60) | 0},${190 + (r() * 40) | 0},255,${0.5 + r() * 0.4})`; c.fillRect(x, y, 8, 10);
  }
});
import {mergeGeometries} from "three/addons/utils/BufferGeometryUtils.js";
export function cityBoxes(opts) { // edificios con ventanas encendidas (geometría fusionada por textura)
  const {cx0, cx1, cz0, cz1, step, hMin, hMax, seed, tex} = opts; const r = rng(seed); const per = tex.map(() => []);
  for (let x = cx0; x < cx1; x += step) for (let z = cz0; z < cz1; z += step) {
    if (opts.skip && opts.skip(x, z)) continue; if (r() < (opts.gap ?? 0.12)) continue;
    const w = step * (0.5 + r() * 0.3), d = step * (0.5 + r() * 0.3), hh = hMin + Math.pow(r(), 2.2) * (hMax - hMin);
    const geo = new THREE.BoxGeometry(w, hh, d); const uv = geo.attributes.uv; for (let q = 8; q < 16; q++) uv.setXY(q, 0.003, 0.003); const ku = Math.max(1, Math.round(w / (opts.win ?? 3))) * 0.5, kv = Math.max(1, Math.round(hh / (opts.win ?? 3) * 1.4)) * 0.5;
    for (let i = 0; i < uv.count; i++) if (i < 8 || i >= 16) uv.setXY(i, uv.getX(i) * ku, uv.getY(i) * kv);
    geo.translate(x + (r() - 0.5) * step * 0.2, hh / 2, z + (r() - 0.5) * step * 0.2);
    const c = new THREE.Color().setHSL(0.58 + r() * 0.12, 0.3, 0.38 + r() * 0.4), n = geo.attributes.position.count, ca = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { ca[i * 3] = c.r; ca[i * 3 + 1] = c.g; ca[i * 3 + 2] = c.b; } geo.setAttribute("color", new THREE.BufferAttribute(ca, 3));
    per[(r() * tex.length) | 0].push(geo);
  }
  const g = new THREE.Group(); per.forEach((arr, k) => { if (arr.length) g.add(new THREE.Mesh(mergeGeometries(arr), new THREE.MeshBasicMaterial({map: tex[k], vertexColors: true}))); }); return g;
}
export function camPath(keys, t) { // keys: [t,px,py,pz,tx,ty,tz,fov] Catmull-Rom
  let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const k0 = keys[Math.max(0, i - 1)], k1 = keys[i], k2 = keys[i + 1], k3 = keys[Math.min(keys.length - 1, i + 2)]; const p = cl((t - k1[0]) / (k2[0] - k1[0]));
  const out = []; for (let j = 1; j < k1.length; j++) { const a = k0[j], b = k1[j], c = k2[j], d = k3[j]; out.push(0.5 * ((2 * b) + (-a + c) * p + (2 * a - 5 * b + 4 * c - d) * p * p + (-a + 3 * b - 3 * c + d) * p * p * p)); }
  return out;
}
export function applyCam(cam, k, shake = 0, t = 0) {
  const sx = shake * (Math.sin(t * 13.1) + Math.sin(t * 7.3 + 1)) * 0.5, sy = shake * (Math.sin(t * 11.7 + 2) + Math.sin(t * 5.9)) * 0.5;
  cam.position.set(k[0] + sx, k[1] + sy, k[2]); cam.lookAt(k[3], k[4], k[5]); cam.fov = k[6]; cam.updateProjectionMatrix();
}
