import {THREE, fbm, vnoise, sm, cl, canvasTex, rng, V} from "./common.js";
export const FLOOR = -140;   // y del fondo marino (el viaje de descenso se comprime a ~140 u; el indicador mapea a 1 000 m)
export const R = 14.5;         // radio medio de la orilla del lago
export const BRINE_Y = FLOOR - 0.9; // nivel de la superficie de salmuera (con la cubeta llena)
export const BOWL_FLOOR = FLOOR - 3.2;
const ang = (x, z) => Math.atan2(z, x);
export function rEff(x, z) { const ca = Math.cos(0.55), sa = Math.sin(0.55); const xr = (x * ca + z * sa) * 0.80, zr = (-x * sa + z * ca); const r = Math.hypot(xr, zr), a = Math.atan2(zr, xr);
  const lobes = 0.46 * (fbm(Math.cos(a) * 1.9 + 3, Math.sin(a) * 1.9 + 7, 1.7, 3) - 0.5) + 0.20 * (fbm(Math.cos(a) * 4.3 + 9, Math.sin(a) * 4.3 + 1, 5.1, 2) - 0.5) + 0.07 * Math.sin(3 * a + 1.0);
  return r / (1 + lobes); }
export function rimMask(x, z) { const r = rEff(x, z); return Math.exp(-Math.pow((r - (R + 1.0)) / 1.9, 2)); }
export function bowl(x, z) { const r = rEff(x, z); return sm(R + 2.6, R - 2.4, r); }
export function height(x, z) {
  const b = bowl(x, z), rim = rimMask(x, z);
  const macro = (fbm(x * 0.028 + 11, z * 0.028 + 5, 0, 4) - 0.5) * 9 * (1 - b * 0.85);
  const meso = (fbm(x * 0.2 + 2, z * 0.2 + 9, 3, 4) - 0.5) * 0.9;
  const micro = (fbm(x * 1.1, z * 1.1, 8, 3) - 0.5) * 0.18;
  const terr = (fbm(x * 0.5 + 40, z * 0.5 - 20, 0, 3) - 0.5) * 0.9 * rim;
  const wave = Math.sin((x * 0.8 + z * 0.35) * 1.6 + fbm(x * 0.1, z * 0.1, 2, 2) * 9) * 0.07 * (1 - b) * (0.4 + fbm(x * 0.05, z * 0.05, 6, 2));
  const pit = -Math.max(0, vnoise(x * 0.9 + 70, z * 0.9 + 12, 3) - 0.78) * 1.4 * (1 - b); // costra mineral irregular en el borde
  return FLOOR + macro * 1.2 + meso * (1 - b * 0.7) * 1.2 + micro + rim * 1.15 + terr + wave + pit - b * 3.0;
}
export function buildTerrain() {
  const S = 420, N = 420; const g = new THREE.PlaneGeometry(S, S, N, N); g.rotateX(-Math.PI / 2);
  const pos = g.attributes.position, col = new Float32Array(pos.count * 3); const c = new THREE.Color();
  for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), z = pos.getZ(i); const h = height(x, z); pos.setY(i, h);
    const b = bowl(x, z), rim = rimMask(x, z), n = fbm(x * 0.07, z * 0.07, 2, 3), n2 = vnoise(x * 0.9, z * 0.9, 4);
    // sedimento pardo-verdoso oscuro; costra mineral clara en el borde; fondo de la cubeta oscuro y frío
    const patch = fbm(x * 0.22 + 5, z * 0.22 - 3, 7, 3), dark = fbm(x * 0.6, z * 0.6, 9, 3); c.setRGB(0.36 + 0.20 * n + 0.10 * patch, 0.34 + 0.17 * n + 0.08 * patch, 0.27 + 0.12 * n + 0.04 * patch); c.multiplyScalar(0.72 + 0.5 * dark);
    const crustN = fbm(x * 0.45 + 31, z * 0.45 - 8, 2, 4); const crust = Math.min(1, rim * Math.max(0, (crustN - 0.34) * 3.0)); c.lerp(new THREE.Color(0.66, 0.62, 0.52), crust * 0.85); if (rim > 0.1 && crustN > 0.62) c.lerp(new THREE.Color(0.70, 0.56, 0.30), 0.35); // óxidos amarillentos
    c.lerp(new THREE.Color(0.10, 0.17, 0.19), b * 0.7);
    c.multiplyScalar(0.8 + 0.4 * n2); col.set([c.r, c.g, c.b], i * 3); }
  g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.computeVertexNormals();
  const tex = canvasTex(512, 512, (ctx, w, h) => { const r = rng(21); ctx.fillStyle = "#8d8d86"; ctx.fillRect(0, 0, w, h);
    for (let i = 0; i < 9000; i++) { const v = 70 + r() * 150 | 0; ctx.fillStyle = `rgba(${v},${v},${v - 4},${.12 + r() * .25})`; ctx.beginPath(); ctx.arc(r() * w, r() * h, .6 + r() * 3.4, 0, 7); ctx.fill(); }
    ctx.strokeStyle = "rgba(30,30,28,.18)"; for (let i = 0; i < 60; i++) { ctx.lineWidth = .6 + r() * 1.2; ctx.beginPath(); let x = r() * w, y = r() * h; ctx.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (r() - .5) * 60; y += (r() - .5) * 60; ctx.lineTo(x, y); } ctx.stroke(); } }, [90, 90]);
  g.setAttribute("uv", new THREE.BufferAttribute(new Float32Array([...g.attributes.uv.array]), 2));
  const m = new THREE.MeshStandardMaterial({vertexColors: true, map: tex, bumpMap: tex, bumpScale: 4.0, roughness: 0.96, metalness: 0});
  const mesh = new THREE.Mesh(g, m); mesh.receiveShadow = true; mesh.castShadow = false; return mesh;
}
// rocas y fragmentos de costra en instancias
export function buildRocks() {
  const geo = new THREE.IcosahedronGeometry(1, 2); const p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const k = 0.7 + 0.5 * vnoise(x * 2.1 + 5, y * 2.1, z * 2.1); p.setXYZ(i, x * k, y * k * 0.7, z * k); } geo.computeVertexNormals();
  const mat = new THREE.MeshStandardMaterial({color: 0xffffff, roughness: 0.92, metalness: 0}); const N = 340, im = new THREE.InstancedMesh(geo, mat, N); const r = rng(77), d = new THREE.Object3D(), c = new THREE.Color();
  for (let i = 0; i < N; i++) { let x, z; do { const a = r() * 6.283, rr = 5 + Math.pow(r(), 0.7) * 150; x = Math.cos(a) * rr; z = Math.sin(a) * rr; } while (bowl(x, z) > 0.25); const rim = rimMask(x, z); const s = 0.12 + Math.pow(r(), 3) * 1.6 * (0.5 + rim);
    d.position.set(x, height(x, z) + s * 0.15, z); d.rotation.set(r() * 3, r() * 6, r() * 3); d.scale.set(s * (0.8 + r() * 0.6), s * (0.6 + r() * 0.5), s * (0.8 + r() * 0.6)); d.updateMatrix(); im.setMatrixAt(i, d.matrix);
    const pale = rim > 0.25 ? 0.5 + r() * 0.3 : 0.14 + r() * 0.1; c.setRGB(pale, pale * 0.97, pale * 0.9); im.setColorAt(i, c); }
  im.castShadow = true; im.receiveShadow = true; return im;
}
// Superficie de salmuera (sombreador propio: espejo oscuro, Fresnel, ondulaciones lentas en la interfaz, destellos de los reflectores)
export function buildBrine() {
  const g = new THREE.CircleGeometry(R * 1.75 + 6, 256, 0, Math.PI * 2); g.rotateX(-Math.PI / 2);
  const HN = 256, HR = 38, hd = new Float32Array(HN * HN); for (let j = 0; j < HN; j++) for (let i = 0; i < HN; i++) hd[j * HN + i] = height(-HR + 2 * HR * i / (HN - 1), -HR + 2 * HR * j / (HN - 1)); const htex = new THREE.DataTexture(hd, HN, HN, THREE.RedFormat, THREE.FloatType); htex.magFilter = htex.minFilter = THREE.LinearFilter; htex.needsUpdate = true;
  const u = {uT: {value: 0}, uLevel: {value: BRINE_Y}, uLamp: {value: [0, 1, 2, 3].map(() => new THREE.Vector4(0, 0, 0, 0))}, uDir: {value: [0, 1, 2, 3].map(() => new THREE.Vector3(0, -1, 0))}, uCol: {value: [0, 1, 2, 3].map(() => new THREE.Color(1, 1, 1))}, uFogC: {value: new THREE.Color(0x03121a)}, uFogD: {value: 0.02}, uAmp: {value: 1}, uRip: {value: [0, 1, 2, 3].map(() => new THREE.Vector4(0, 0, -99, 0))}, uAmb: {value: 0.2}, uCut: {value: -1e5}, uH: {value: htex}, uHR: {value: HR}};
  const m = new THREE.ShaderMaterial({uniforms: u, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    vertexShader: `uniform float uT; uniform float uLevel; uniform float uAmp; varying vec3 vW; varying vec3 vN;
      float wv(vec2 p){ return sin(p.x*0.55+uT*0.35)*0.5 + sin(p.y*0.43-uT*0.28+1.7)*0.5 + sin((p.x+p.y)*0.9+uT*0.5)*0.25 + sin((p.x-p.y)*1.7-uT*0.6)*0.12; }
      void main(){ vec4 w = modelMatrix*vec4(position,1.); float h = wv(w.xz)*0.07*uAmp; w.y = uLevel + h; vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `uniform float uT; uniform vec4 uLamp[4]; uniform vec3 uDir[4]; uniform vec3 uCol[4]; uniform vec3 uFogC; uniform float uFogD; uniform float uAmp; uniform vec4 uRip[4]; uniform float uAmb; uniform float uCut; uniform sampler2D uH; uniform float uHR; varying vec3 vW;
      float wv(vec2 p){ return sin(p.x*0.55+uT*0.35)*0.5 + sin(p.y*0.43-uT*0.28+1.7)*0.5 + sin((p.x+p.y)*0.9+uT*0.5)*0.25 + sin((p.x-p.y)*1.7-uT*0.6)*0.12; }
      float wf(vec2 p){ return wv(p)*0.07*uAmp + sin(p.x*3.1+uT*.9)*sin(p.y*2.7-uT*.7)*0.012*uAmp; }
      void main(){ if(vW.x<uCut) discard; vec2 e = vec2(0.06,0.); float h0=wf(vW.xz); float hx=wf(vW.xz+e.xy); float hz=wf(vW.xz+e.yx);
        vec3 n = normalize(vec3(-(hx-h0)/e.x*1.6, 1., -(hz-h0)/e.x*1.6));
        for(int i=0;i<4;i++){ vec2 d = vW.xz-uRip[i].xy; float r=length(d); float age=uT-uRip[i].z; if(age>0. && age<9.){ float ring = sin((r-age*0.8)*6.)*exp(-pow((r-age*0.8)*1.3,2.))*exp(-age*0.45)*uRip[i].w; n.xz += normalize(d+1e-4)*ring*0.5; } }
        n = normalize(n);
        vec3 V = normalize(cameraPosition-vW); float ndv = max(dot(n,V),0.); float fres = pow(1.-ndv, 2.2)*0.8+0.16;
        vec3 R = reflect(-V,n); vec3 env = mix(vec3(0.10,0.30,0.36), vec3(0.62,0.90,0.98), smoothstep(-.1,.9,R.y))*(0.75+uAmb*1.6); 
        vec2 huv = (vW.xz/uHR)*0.5+0.5; float hb = texture2D(uH, huv).r; float dep = vW.y - hb; float shallow = 1.-smoothstep(0.0,2.4,dep);
        float cell = sin(vW.x*0.35+uT*0.05)*sin(vW.z*0.29-uT*0.04)+0.5*sin((vW.x+vW.z)*0.8+uT*0.1); vec3 deepC = vec3(0.035,0.15,0.20)+vec3(0.01,0.04,0.03)*cell; vec3 shalC = vec3(0.30,0.36,0.30);
        vec3 base = mix(deepC, shalC, shallow*0.7); vec3 col = mix(base, env, fres*(1.-shallow*0.6));
        // brillo de reflectores
        for(int i=0;i<4;i++){ if(uLamp[i].w<=0.) continue; vec3 L = uLamp[i].xyz - vW; float dist=length(L); L/=dist; float cosA = dot(-L, normalize(uDir[i])); float spot = smoothstep(0.80,0.93,cosA); float att = uLamp[i].w/(1.+0.0045*dist*dist);
          float diff = max(dot(n,L),0.); vec3 H = normalize(L+V); float spec = pow(max(dot(n,H),0.), 220.)*5. + pow(max(dot(n,H),0.), 36.)*0.55;
          col += uCol[i]*spot*att*(diff*0.18 + spec*(0.4+fres)); }
        float fog = 1.-exp(-uFogD*length(cameraPosition-vW)); col = mix(col, uFogC, clamp(fog,0.,1.)); float alpha = smoothstep(-0.05,0.55,dep)*(0.55+0.45*(1.-shallow)); gl_FragColor = vec4(col,alpha); }`});
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; mesh.renderOrder = 1; mesh.userData.u = u; return mesh;
}
// Cara de corte geológico (perfil real del terreno + estratos + conducto de salmuera)
export function buildCut() {
  const NZ = 512, ZR = 80, data = new Float32Array(NZ); const tex = new THREE.DataTexture(data, NZ, 1, THREE.RedFormat, THREE.FloatType); tex.magFilter = tex.minFilter = THREE.LinearFilter; tex.needsUpdate = true;
  const g = new THREE.PlaneGeometry(2 * ZR, 110, 1, 1); g.rotateY(Math.PI / 2); g.translate(0, FLOOR - 40, 0);
  const u = {tH: {value: tex}, uT: {value: 0}, uBrine: {value: BRINE_Y}, uFloor: {value: FLOOR}, uZR: {value: ZR}, uFogC: {value: new THREE.Color(0x04222d)}, uFogD: {value: 0.012}, uLevel: {value: 1}, uFlow: {value: 0}};
  const m = new THREE.ShaderMaterial({uniforms: u, side: THREE.DoubleSide,
    vertexShader: `varying vec3 vW; void main(){ vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `uniform sampler2D tH; uniform float uT; uniform float uBrine; uniform float uFloor; uniform float uZR; uniform vec3 uFogC; uniform float uFogD; uniform float uLevel; uniform float uFlow; varying vec3 vW;
      float h21(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
      float vn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); }
      void main(){ float z=vW.z; float u=(z+uZR)/(2.*uZR); float h=texture2D(tH, vec2(u,.5)).r; float y=vW.y; vec3 col;
        float brineLvl = mix(uBrine-2.5, uBrine, uLevel);
        if(y>h){ if(h<brineLvl && y<brineLvl){ float dd=(brineLvl-y)/max(brineLvl-h,0.01); col=mix(vec3(0.10,0.55,0.60),vec3(0.03,0.22,0.30),dd); col+=0.05*sin(y*6.+uT*.8); } else discard; }
        else { float dd = uFloor - y + 3.0*(vn(vec2(z*0.06,3.))-.5)*2.; float n=vn(vec2(z*0.9,y*2.4)); float band=vn(vec2(z*0.04,y*1.3));
          vec3 c1=vec3(0.58,0.52,0.42), c2=vec3(0.42,0.33,0.24), c3=vec3(0.24,0.20,0.18), c4=vec3(0.95,0.92,0.88), c5=vec3(0.16,0.17,0.19);
          col = c1; col=mix(col,c2*(0.8+0.4*band),smoothstep(8.,10.,dd)); col=mix(col,c3*(0.85+0.3*n),smoothstep(22.,24.,dd)); float salt=smoothstep(34.,36.,dd)*(1.-smoothstep(52.,54.,dd)); vec3 sc=c4*(0.88+0.2*vn(vec2(z*2.2,y*2.2))); sc*=0.92+0.08*step(0.7,vn(vec2(z*5.,y*5.))); col=mix(col,sc,salt); col=mix(col,c5*(0.8+0.4*n),smoothstep(52.,54.,dd));
          col*= 0.85+0.3*n; col*=1.-0.18*smoothstep(0.,2.,abs(sin(dd*0.9))*0.2);
          // conducto de salmuera: del cuerpo de sal al fondo de la cubeta
          float cx = 2.6*sin(dd*0.14+1.)+1.5*sin(dd*0.33); float dz=abs(z-cx); float inCh = (1.-smoothstep(0.5,1.1,dz))*step(dd,52.)*step(-1.,dd); float pulse = 0.55+0.45*sin(dd*0.5-uT*3.2*uFlow); col = mix(col, vec3(0.15,0.95,0.85)*(0.7+0.5*pulse), inCh*(0.25+0.75*uFlow));
          // brillo cálido en la sal que se disuelve
          col += vec3(0.0,0.35,0.3)*salt*uFlow*0.25*(0.5+0.5*sin(uT*1.4+z*0.3));
          col = mix(col, col*vec3(0.55,0.75,0.85), smoothstep(0.,60.,dd)); }
        float dist=length(cameraPosition-vW); col=mix(col,uFogC,clamp(1.-exp(-uFogD*dist),0.,1.)*0.8); gl_FragColor=vec4(col,1.); }`});
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; mesh.userData = {u, data, tex, NZ, ZR}; return mesh;
}
export function updateCut(cut, xc) { const {data, tex, NZ, ZR} = cut.userData; for (let i = 0; i < NZ; i++) { const z = -ZR + (2 * ZR) * i / (NZ - 1); data[i] = height(xc, z); } tex.needsUpdate = true; cut.position.x = xc; }
