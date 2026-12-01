// Escenas 3D del Short «El día que una estrella muerta golpeó la Tierra» (cada una: {scene, cam, update(t)})
import {THREE, cl, lerp, sm, eo, ei, rng, V, canvasTex, glow, glowTex, starfield, starSurface, planet, fieldLines, magnetarBody, windowTex, cityBoxes, camPath, applyCam, NOISE} from "./lib.js";
import {LineSegments2} from "three/addons/lines/LineSegments2.js";
import {LineSegmentsGeometry} from "three/addons/lines/LineSegmentsGeometry.js";
import {LineMaterial} from "three/addons/lines/LineMaterial.js";

export const RES = {w: 720, h: 1280};
const mkCam = (fov = 50, far = 8000) => new THREE.PerspectiveCamera(fov, 9 / 16, 0.05, far);
const stars = (n, R, seed, size) => { const s = starfield(n, R, seed, size); s.userData.mat.uniforms.uPx.value = RES.h / 1280; return s; };
const fatMat = (w, color) => new LineMaterial({color, linewidth: w, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, vertexColors: true, resolution: new THREE.Vector2(RES.w, RES.h)});
function beams(n) { const g = new LineSegmentsGeometry(); const m = fatMat(2.2, 0xffffff); const o = new LineSegments2(g, m); o.frustumCulled = false; o.userData.n = n; return o; }

/* =============== 1 · CIUDAD (0–10.4) =============== */
export function cityScene() {
  const scene = new THREE.Scene(), cam = mkCam(58); scene.fog = new THREE.FogExp2(0x0a0b24, 0.014);
  const sky = new THREE.Mesh(new THREE.SphereGeometry(3000, 32, 24), new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false, uniforms: {uA: {value: 0}},
    vertexShader: `varying vec3 vD; void main(){vD=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader: `varying vec3 vD; uniform float uA; void main(){float y=vD.y; vec3 hor=vec3(.20,.12,.34), mid=vec3(.03,.05,.16), top=vec3(.004,.006,.02); vec3 c=mix(hor,mid,smoothstep(-.05,.28,y)); c=mix(c,top,smoothstep(.2,.8,y)); c=mix(c,vec3(.01,.012,.03),smoothstep(0.,-.4,y)); c+=vec3(.9,.5,.4)*.06*smoothstep(.12,0.,abs(y)); gl_FragColor=vec4(c,1.);}`}));
  scene.add(sky); const st = stars(7000, 2800, 11, 3.0); scene.add(st);
  const tex = [1, 2, 3, 4].map((s) => windowTex(s * 7, 0.78));
  const plaza = (x, z) => z > -16 && z < 20;
  const L = cityBoxes({cx0: -90, cx1: -9, cz0: -260, cz1: 30, step: 7, hMin: 12, hMax: 80, seed: 3, tex, gap: 0.05, win: 2.4, skip: plaza}); scene.add(L);
  const R = cityBoxes({cx0: 9, cx1: 90, cz0: -260, cz1: 30, step: 7, hMin: 12, hMax: 90, seed: 4, tex, gap: 0.05, win: 2.4, skip: plaza}); scene.add(R);
  const far = cityBoxes({cx0: -900, cx1: 900, cz0: -1400, cz1: 300, step: 22, hMin: 14, hMax: 130, seed: 9, tex, win: 3.5, gap: 0.2, skip: (x, z) => Math.abs(x) < 100 && z > -270 && z < 40}); scene.add(far);
  // calle
  const road = canvasTex(512, 1024, (c, w, h) => { c.fillStyle = "#0b0c14"; c.fillRect(0, 0, w, h); const r = rng(8); for (let i = 0; i < 4000; i++) { c.fillStyle = `rgba(${40 + r() * 40},${40 + r() * 40},${60 + r() * 40},.18)`; c.fillRect(r() * w, r() * h, 2, 2); }
    c.fillStyle = "rgba(230,200,120,.8)"; for (let y = 0; y < h; y += 128) c.fillRect(w / 2 - 3, y, 6, 64); c.fillStyle = "rgba(255,255,255,.35)"; c.fillRect(24, 0, 4, h); c.fillRect(w - 28, 0, 4, h); });
  road.wrapS = road.wrapT = THREE.RepeatWrapping; road.repeat.set(1, 60);
  const rd = new THREE.Mesh(new THREE.PlaneGeometry(14, 600), new THREE.MeshBasicMaterial({map: road})); rd.rotation.x = -Math.PI / 2; rd.position.set(0, 0, -250); scene.add(rd);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000), new THREE.MeshBasicMaterial({color: 0x07070f})); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.05; scene.add(ground);
  // red de luces vista desde la altura
  const grid = canvasTex(2048, 2048, (c, w, h) => { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); const r = rng(5); for (let i = 0; i < 70; i++) { c.strokeStyle = `rgba(255,${150 + r() * 70 | 0},${70 + r() * 50 | 0},${0.25 + r() * 0.5})`; c.lineWidth = 1 + r() * 2.5; c.beginPath(); const p = r() * w; if (r() < 0.5) { c.moveTo(p, 0); c.lineTo(p + (r() - 0.5) * 300, h); } else { c.moveTo(0, p); c.lineTo(w, p + (r() - 0.5) * 300); } c.stroke(); }
    for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(255,${190 + r() * 60 | 0},${120 + r() * 80 | 0},${r() * 0.9})`; c.fillRect(r() * w, r() * h, 1.6, 1.6); } });
  const gp = new THREE.Mesh(new THREE.PlaneGeometry(3600, 3600), new THREE.MeshBasicMaterial({map: grid, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: 0.0})); gp.rotation.x = -Math.PI / 2; gp.position.set(0, 4, -600); scene.add(gp);
  // farolas
  const lamps = []; for (let z = 20; z > -250; z -= 16) for (const sx of [-1, 1]) { const g = glow(0xffc27a, 5.5, 0.9); g.position.set(sx * 7.2, 7.4, z); scene.add(g); const g2 = glow(0xffa860, 14, 0.18); g2.position.set(sx * 6.4, 6.0, z); scene.add(g2); const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.1, 7.4, 6), new THREE.MeshBasicMaterial({color: 0x1a1c28})); pole.position.set(sx * 7.2, 3.7, z); scene.add(pole); lamps.push(g); }
  // luces de neón de comercios
  const neon = [0xff3a7a, 0x3ac8ff, 0xb066ff, 0xffb347]; const rn = rng(77); for (let i = 0; i < 26; i++) { const g = glow(neon[i % 4], 7 + rn() * 5, 0.55); g.position.set((rn() < 0.5 ? -1 : 1) * 8.8, 2.5 + rn() * 3, 15 - i * 9.5); scene.add(g); }
  // iluminación para figuras y autos
  scene.add(new THREE.HemisphereLight(0x8f9cff, 0x302048, 1.9)); const dl = new THREE.DirectionalLight(0xffc89a, 1.6); dl.position.set(-3, 6, 12); scene.add(dl); const dl2 = new THREE.DirectionalLight(0xc060ff, 1.3); dl2.position.set(5, 3, -10); scene.add(dl2);
  // autos
  const cars = []; const rc = rng(21); const carCols = [0x1c2540, 0x4a1020, 0x1d3a3a, 0x30303a, 0x6a6a74, 0x1a1020];
  for (let i = 0; i < 16; i++) {
    const g = new THREE.Group(); const col = carCols[i % carCols.length];
    const body = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.62, 4.5), new THREE.MeshStandardMaterial({color: col, metalness: 0.7, roughness: 0.35})); body.position.y = 0.55; g.add(body);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.5, 2.3), new THREE.MeshStandardMaterial({color: 0x0a0c14, metalness: 0.9, roughness: 0.12})); cab.position.set(0, 1.05, -0.15); g.add(cab);
    for (const sx of [-0.65, 0.65]) { const h1 = glow(0xfff0d0, 2.6, 1), t1 = glow(0xff2030, 1.7, 0.9); h1.position.set(sx, 0.62, 2.3); t1.position.set(sx, 0.7, -2.3); g.add(h1, t1); const w1 = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.25, 12), new THREE.MeshBasicMaterial({color: 0x050508})); w1.rotation.z = Math.PI / 2; w1.position.set(sx * 1.45, 0.34, 1.5); const w2 = w1.clone(); w2.position.z = -1.5; g.add(w1, w2); }
    const dir = i % 2 ? 1 : -1; g.rotation.y = dir > 0 ? 0 : Math.PI; const lane = dir > 0 ? -2.2 : 2.2; scene.add(g); cars.push({g, dir, lane, off: rc() * 200, sp: 9 + rc() * 5});
  }
  // personas
  const peds = []; const rp = rng(31); const jackets = [0x7a2a4a, 0x2a4a7a, 0x8a6a2a, 0x3a3a48, 0x2a6a5a, 0x6a2a7a, 0xb0b0c0, 0x222232];
  function person(col) { const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({color: col, roughness: 0.8}); const sk = new THREE.MeshStandardMaterial({color: 0xb08a70, roughness: 0.7});
    const torso = new THREE.Mesh(new THREE.CapsuleGeometry(0.2, 0.55, 4, 10), m); torso.position.y = 1.18; g.add(torso); const head = new THREE.Mesh(new THREE.SphereGeometry(0.16, 14, 12), sk); head.position.y = 1.78; g.add(head);
    const mkL = (x) => { const p = new THREE.Group(); p.position.set(x, 0.88, 0); const l = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.82, 0.16), new THREE.MeshStandardMaterial({color: 0x15151f})); l.position.y = -0.41; p.add(l); g.add(p); return p; };
    const mkA = (x) => { const p = new THREE.Group(); p.position.set(x, 1.5, 0); const a = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.6, 0.12), m); a.position.y = -0.3; p.add(a); g.add(p); return p; };
    g.userData = {l1: mkL(-0.1), l2: mkL(0.1), a1: mkA(-0.28), a2: mkA(0.28), head}; return g; }
  for (let i = 0; i < 34; i++) { const g = person(jackets[i % jackets.length]); const side = i % 2 ? 1 : -1; const dir = i < 8 ? -1 : (rp() < 0.5 ? 1 : -1); const x = side * (4.6 + rp() * 1.6); g.rotation.y = dir > 0 ? 0 : Math.PI; g.scale.setScalar(1.0 + rp() * 0.08); scene.add(g); peds.push({g, x, dir, z0: i < 8 ? 3 - i * 4.2 : 20 - rp() * 90, sp: 1.1 + rp() * 0.5, ph: rp() * 6, fixed: i < 8}); }
  // observadores (plano 2): miran al cielo
  const watchers = []; [[-1.3, -0.6], [0.2, -1.6], [1.5, -0.9], [-0.4, 0.4]].forEach(([x, z], i) => { const g = person(jackets[(i * 3) % jackets.length]); g.position.set(x, 0, z); g.rotation.y = Math.PI; scene.add(g); watchers.push(g); });
  const keys = [[0, 0.0, 1.5, 11, 0, 2.6, -30, 58], [2.7, 0.2, 2.1, 4.5, 0, 4, -44, 58], [4.2, 0, 16, -4, 0, 12, -70, 62], [5.15, 0, 42, -20, 0, 26, -110, 64]];
  const cam2 = [[5.7, 0.0, 1.4, 6.5, 0, 6.0, -40, 62], [7.3, 0.0, 1.45, 6.4, 0, 30, -34, 62], [8.2, 0.0, 1.5, 6.4, 0, 70, -20, 62]];
  const lift = [[8.2, 0, 60, -10, 0, 30, -80, 64], [9.2, 0, 400, -40, 0, 0, -200, 64], [10.4, 0, 3200, -300, 0, 0, -700, 64]];
  function update(t) {
    sky.position.copy(cam.position); st.position.copy(cam.position);
    const mat = st.userData.mat; mat.uniforms.uT.value = t;
    let k; if (t < 5.4) k = camPath(keys, Math.min(t, 5.15)); else if (t < 8.2) k = camPath(cam2, t); else k = camPath(lift, t);
    if (t >= 5.4 && t < 8.2) { /* plano de observadores */ }
    applyCam(cam, k, t < 2.7 ? 0.015 : 0.006, t);
    const alt = cam.position.y; scene.fog.density = lerp(0.014, 0.00042, cl(alt / 700)); gp.material.opacity = sm(40, 450, alt) * 0.9; scene.fog.color.setRGB(0.04 + 0.09 * sm(100, 1800, alt), 0.045 + 0.07 * sm(100, 1800, alt), 0.14 + 0.12 * sm(100, 1800, alt));
    for (const c of cars) { const z = ((c.off + (c.dir > 0 ? t : -t) * c.sp * 1.0) % 300 + 300) % 300; c.g.position.set(c.lane, 0, c.dir > 0 ? 30 - (300 - z) + 150 - 150 : 30 - z); if (c.dir > 0) c.g.position.z = -270 + z; else c.g.position.z = 30 - z; }
    for (const p of peds) { const z = p.z0 + p.dir * p.sp * t * 0.75; if (p.fixed) p.g.position.set(p.x, 0, z); else p.g.position.set(p.x, 0, ((z + 130) % 260 + 260) % 260 - 230 + 20); const ph = t * 6.2 * p.sp + p.ph, u = p.g.userData; u.l1.rotation.x = Math.sin(ph) * 0.55; u.l2.rotation.x = -Math.sin(ph) * 0.55; u.a1.rotation.x = -Math.sin(ph) * 0.5; u.a2.rotation.x = Math.sin(ph) * 0.5; p.g.position.y = Math.abs(Math.sin(ph)) * 0.04; }
    for (const w of watchers) { w.visible = t > 5.2 && t < 8.6; const tilt = sm(5.9, 6.8, t); w.userData.head.rotation.x = -tilt * 0.9; w.userData.a1.rotation.x = 0; w.userData.a2.rotation.x = 0; w.userData.l1.rotation.x = 0; w.userData.l2.rotation.x = 0; }
    // el desfile de peatones/autos desaparece de la zona de observadores
    st.userData.mat.uniforms.uA.value = 1; mat.uniforms.uA.value = 1.7; mat.uniforms.uRip.value = sm(6.6, 7.2, t) * (1 - sm(8.6, 9.0, t)); mat.uniforms.uRipPos.value = lerp(0.1, 0.95, sm(6.6, 8.8, t));
  }
  return {scene, cam, update};
}

/* =============== 2 · TIERRA + RADIACIÓN INVISIBLE (9.8–20.4) =============== */
export function earthScene() {
  const scene = new THREE.Scene(), cam = mkCam(40, 400); const st = stars(5000, 260, 21, 2.0); scene.add(st);
  const E = planet(6.37, {}); scene.add(E); E.userData.u.uSun.value.set(-0.95, 0.25, 0.3).normalize(); E.userData.au.uSun.value.copy(E.userData.u.uSun.value);
  scene.add(new THREE.AmbientLight(0x6070a0, 0.6)); const sun = new THREE.DirectionalLight(0xfff0e0, 2.6); sun.position.set(-9, 3.5, 5.5); scene.add(sun);
  const Dr = V(0.62, 0.52, 0.2).normalize(); E.userData.u.uHitDir.value.copy(Dr); E.userData.au.uHitDir.value.copy(Dr);
  // satélite
  const sat = new THREE.Group(); const gold = new THREE.MeshStandardMaterial({color: 0xd9b25a, metalness: 0.9, roughness: 0.32});
  sat.add(new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.5, 0.75), gold));
  const pan = canvasTex(256, 128, (c, w, h) => { c.fillStyle = "#0a1a46"; c.fillRect(0, 0, w, h); c.strokeStyle = "#5f86d6"; c.lineWidth = 2; for (let x = 0; x <= w; x += 32) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); } for (let y = 0; y <= h; y += 32) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } });
  for (const sx of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(1.7, 0.03, 0.7), new THREE.MeshStandardMaterial({map: pan, metalness: 0.4, roughness: 0.3, emissive: 0x0b1a40})); p.position.x = sx * 1.25; sat.add(p); const a = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.8, 6), gold); a.rotation.z = Math.PI / 2; a.position.x = sx * 0.55; sat.add(a); }
  const dish = new THREE.Mesh(new THREE.ConeGeometry(0.28, 0.2, 20, 1, true), new THREE.MeshStandardMaterial({color: 0xeeeeee, metalness: 0.6, roughness: 0.3, side: THREE.DoubleSide})); dish.rotation.x = -Math.PI / 2; dish.position.set(0, 0.2, 0.55); sat.add(dish);
  const ping = []; for (let i = 0; i < 3; i++) { const r = new THREE.Mesh(new THREE.RingGeometry(0.95, 1, 64), new THREE.MeshBasicMaterial({color: 0x7be8ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide})); sat.add(r); ping.push(r); }
  scene.add(sat);
  // lámina de radiación: fotones como segmentos finos
  const N = 420, B = beams(N); scene.add(B); const rr = rng(9); const ph = []; for (let i = 0; i < N; i++) { const a = rr() * 6.2831, rho = Math.sqrt(rr()) * 11; ph.push([rho * Math.cos(a), rho * Math.sin(a), rr(), 1.2 + rr() * 2.2]); }
  const e1 = V(0, 1, 0).cross(Dr).normalize(), e2 = Dr.clone().cross(e1).normalize();
  const ring = []; for (let i = 0; i < 4; i++) { const m = new THREE.Mesh(new THREE.RingGeometry(1, 1.04, 128), new THREE.MeshBasicMaterial({color: 0xb08cff, transparent: true, opacity: 0.0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide})); m.lookAt(Dr); scene.add(m); ring.push(m); }
  const keys = [[9.8, 0, 7.3, 0.6, 0, 6.37, -0.4, 74], [11.6, 0, 8.4, 4.8, 0, 5.4, 0, 60], [14.0, 0.4, 5.2, 14, 0.7, 2.6, 0, 46], [18.5, 0.4, 1.4, 23, 0.9, 1.0, 0, 40], [20.4, 0.4, 0.7, 26, 0.9, 0.6, 0, 40]];
  const tmpA = new THREE.Vector3(), tmpB = new THREE.Vector3();
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; E.userData.u.uT.value = t; E.rotation.y = -0.4 + t * 0.022;
    const k = camPath(keys, t); applyCam(cam, k, 0.004, t);
    // satélite orbita cerca de la cámara al inicio, luego se aleja
    const sp = t * 0.06; sat.position.set(-2.2 + (t - 10) * 0.25, 6.9 + 0.2 * Math.sin(t * 0.6), 6.8 - (t - 10) * 0.45); sat.rotation.set(0.3 + t * 0.05, 0.6 + t * 0.08, 0.1); sat.visible = t < 17;
    sat.scale.setScalar(lerp(0.32, 0.6, sm(11, 13, t)) * (1 - sm(14.6, 16.6, t)));
    const front = 44 - 12.5 * Math.max(0, t - 10.3); // posición axial del frente (decrece)
    const hit = sm(6.8, 6.3, front) * (1 - 0.0); const R = 6.55;
    const arr = new Float32Array(N * 6), col = new Float32Array(N * 6);
    for (let i = 0; i < N; i++) { const [a, b, kk, sl] = ph[i]; const s0 = front + kk * 12, len = sl; let s1 = s0 + len, s2 = s0; const rho = Math.hypot(a, b); const sh = rho < R ? Math.sqrt(R * R - rho * rho) : -999;
      if (sh > -900 && s2 < sh) s2 = sh; if (s1 <= s2) { continue; } if (t < 10.2) continue;
      tmpA.set(0, 0, 0).addScaledVector(e1, a).addScaledVector(e2, b).addScaledVector(Dr, s2); tmpB.set(0, 0, 0).addScaledVector(e1, a).addScaledVector(e2, b).addScaledVector(Dr, s1);
      arr.set([tmpA.x, tmpA.y, tmpA.z, tmpB.x, tmpB.y, tmpB.z], i * 6); const f = (1 - kk) * 0.8 + 0.1; col.set([0.55 * f, 0.4 * f, 1.0 * f, 0.9 * f, 0.7 * f, 1.0 * f], i * 6);
    }
    B.geometry.setPositions(arr); B.geometry.setColors(col); B.material.linewidth = 2.0 * RES.h / 1280;
    const ionA = sm(6.9, 6.3, front) * (1 - 0.35 * sm(16, 20, t)); E.userData.u.uHit.value = ionA; E.userData.au.uHit.value = ionA;
    ring.forEach((m, i) => { const fr = front + i * 3.5; m.position.copy(Dr).multiplyScalar(fr); const sc = 9.5; m.scale.setScalar(sc * (1 - 0.0)); m.material.opacity = (fr > 7.2 ? 0.2 : 0) * sm(10.2, 11, t) * (0.9 - i * 0.2); m.lookAt(0, 0, 0); });
    ping.forEach((m, i) => { const q = cl((t - (12.45 + i * 0.28)) / 1.25); m.scale.setScalar(0.3 + q * 1.9); m.material.opacity = q > 0 && q < 1 ? (1 - q) * 0.9 : 0; m.lookAt(cam.position.clone().sub(sat.position).add(sat.position)); });
  }
  return {scene, cam, update, E, sat};
}

/* =============== 3 · ESPACIO PROFUNDO: estrella → cadáver → magnetar (20.3–30.4) y núcleo del campo (40.7–68) =============== */
export function magScene() {
  const scene = new THREE.Scene(), cam = mkCam(40, 3000); const st = stars(5500, 900, 31, 2.1); scene.add(st);
  scene.add(new THREE.AmbientLight(0x303050, 0.5));
  const M = magnetarBody(1); scene.add(M);
  const FL = fieldLines(30, 5); scene.add(FL); const haloB = glow(0x6a9cff, 7, 0.35), haloM = glow(0xff4fa8, 20, 0.12); scene.add(haloB, haloM);
  // estrella ordinaria que muere
  const S = starSurface(1.7, 0x6fa6ff, 0xdfeaff); scene.add(S); const Sh = glow(0x7aa8ff, 9, 0.9); scene.add(Sh); const Sc = glow(0xb7ccff, 18, 0.3); scene.add(Sc);
  // anillos de la erupción + chorros
  const shells = []; for (let i = 0; i < 4; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.FrontSide, uniforms: {uA: {value: 0}, uC: {value: new THREE.Color(0xff6fc0)}},
    vertexShader: `varying vec3 vN,vV; void main(){vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vV=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `varying vec3 vN,vV; uniform float uA; uniform vec3 uC; void main(){float f=1.-abs(dot(normalize(vN),normalize(vV))); float a=pow(f,2.6)*uA; gl_FragColor=vec4(uC*a,1.);}`})); m.visible = false; scene.add(m); shells.push(m); }
  const NJ = 5200, jg = new THREE.BufferGeometry(); jg.setAttribute("position", new THREE.BufferAttribute(new Float32Array(NJ * 3), 3)); jg.setAttribute("color", new THREE.BufferAttribute(new Float32Array(NJ * 3), 3));
  const jm = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uPx: {value: RES.h / 1280}}, vertexShader: `attribute vec3 color; varying vec3 vC; uniform float uPx; void main(){vC=color; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=uPx*clamp(46./(-mv.z),1.5,7.); gl_Position=projectionMatrix*mv;}`, fragmentShader: `varying vec3 vC; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); gl_FragColor=vec4(vC*a,1.);}`});
  const jets = new THREE.Points(jg, jm); jets.frustumCulled = false; scene.add(jets); const rj = rng(55), jd = []; for (let i = 0; i < NJ; i++) { const u = rj() * 2 - 1, a = rj() * 6.2831, s = Math.sqrt(1 - u * u); const pole = rj() < 0.45; const d = pole ? V(0.16 * Math.cos(a) * rj(), Math.sign(u || 1), 0.16 * Math.sin(a) * rj()).normalize() : V(s * Math.cos(a), u, s * Math.sin(a)); jd.push([d, 5 + rj() * 22, rj()]); }
  const keys = [
    [20.3, 0.3, 0.2, 9.5, 0, 0, 0, 40], [22.8, 0.1, 0.05, 6.6, 0, 0, 0, 40], [24.7, 0, 0, 5.0, 0, 0, 0, 40], // estrella ordinaria → muerta (el objeto cambia)
    [25.5, 3.0, 0.6, 7.5, 0, 0, 0, 40], [27.5, 5.4, 1.2, 4.6, 0, 0, 0, 40], [30.4, 4.0, 2.0, 5.8, 0, 0, 0, 40], [30.98, 3.5, 2.0, 6.0, 0, 0, 0, 40],
    [40.7, 3.8, 3.0, 17.0, 0, 0, 0, 40], [44.0, 7.0, 2.0, 12.0, 0, 0, 0, 40],
    [44.8, 4.0, 0.7, 5.8, 0, 0, 0, 44], [48.4, -3.6, 1.4, 4.0, 0, 0, 0, 44],
    [48.9, 0.3, 1.45, 3.1, 0.2, 1.0, 0, 38], [51.0, -0.15, 1.35, 2.5, 0.2, 1.0, 0, 38], [52.5, 0.15, 1.3, 2.25, 0.2, 1.0, 0, 38],
    [52.9, 3.0, 1.6, 12.0, 0, 0, 0, 40], [54.0, 4.2, 1.8, 11.0, 0, 0, 0, 40], [56.4, 4.0, 1.5, 8.5, 0, 0, 0, 40],
    [57.2, 2.0, 1.1, 9.0, 0, 0, 0, 40], [58.8, 0.9, 0.6, 14.0, 0, 0, 0, 44], [61.0, -0.3, -0.5, 24.0, 0, 0, 0, 48], [63.4, -1.0, -1.0, 44.0, 0, 0, 0, 50]];
  const FLv = {twist: 0, open: 0, spin: 0, color: [0.7, 0.45, 1], bright: 1, flow: 0.2};
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; const uTm = M.material.uniforms; uTm.uT.value = t; S.material.uniforms.uT.value = t;
    // ---- estado del campo y la corteza según el tiempo
    const dying = sm(22.75, 24.5, t); // 20.3–24.7 muerte de la estrella
    const isStar = t < 24.7;
    S.visible = isStar; Sh.visible = isStar; Sc.visible = isStar; M.visible = !isStar || t > 24.0; FL.visible = t > 24.6;
    const sR = lerp(1.7, 0.2, ei(22.75, 24.55, t)); S.scale.setScalar(sR / 1.7); S.material.uniforms.uBright.value = lerp(1.1, 0.0, dying) + 0.5 * (1 - dying) * 0; S.material.uniforms.uA.value.set(dying > 0.5 ? 0x3a1030 : 0x6fa6ff); S.material.uniforms.uB.value.copy(new THREE.Color(0xdfeaff).lerp(new THREE.Color(0x8a2a50), dying));
    Sh.material.opacity = (1 - dying) * 0.9; Sh.scale.setScalar(lerp(10, 2, dying)); Sc.material.opacity = (1 - dying) * 0.35;
    M.scale.setScalar(t < 24.7 ? 0.2 + 0.0 : 1); if (t >= 24.7) M.scale.setScalar(lerp(0.2, 1.0, eo(24.7, 25.5, t)));
    let tw = 0, op = 0, stress = 0, hot = 0, bright = 1;
    const reveal = sm(24.7, 26.3, t); bright = reveal;
    if (t > 40.7 && t < 44.5) { bright = sm(40.9, 44.0, t); tw = 0; }
    if (t >= 44.5 && t < 48.8) { bright = 1.3; tw = 0.15; }
    if (t >= 48.8 && t < 57.1) { const p = sm(48.8, 56.9, t); tw = lerp(0.15, 2.6, p * p); stress = 0.28 + 0.72 * sm(48.8, 56.9, t); bright = 1.1 + 0.4 * p; hot = 0.0; }
    if (t >= 24.7 && t < 40) { bright = 1.0; tw = 0.1 + 0.05 * Math.sin(t * 0.7); stress = 0.12 + 0.1 * Math.sin(t * 2); }
    // ---- erupción: el pico visual se sincroniza con «décimas» (57.2 s)
    const burstT = t - 57.15; let flash = 0, jetAmt = 0;
    if (t >= 56.95) { const rise = sm(57.0, 57.38, t); const decay = Math.exp(-Math.max(0, burstT - 0.1) * 1.55); flash = rise * decay; op = sm(57.15, 58.6, t) * (1 - sm(61.5, 64, t) * 0.0); tw = lerp(tw, 2.0, 0.0); stress = lerp(stress, 1, 1) * (1 - sm(58, 62, t) * 0.6); hot = flash; jetAmt = sm(57.1, 57.6, t); bright = 1.5 + 0.8 * flash; }
    FLv.twist = tw + (t > 52.5 && t < 57 ? 0.08 * Math.sin(t * 38) * sm(52.5, 56.5, t) : 0); FLv.open = op; FLv.spin = t * 0.1; FLv.bright = bright; FLv.color = op > 0.01 ? [1.0, 0.35 + 0.4 * (1 - op), 0.85] : [0.62, 0.45, 1.0]; FL.userData.update(t, FLv); FL.userData.pm.uniforms.uPx.value = RES.h / 1280 * 1.0; FL.userData.pm.uniforms.uS.value = 1.3;
    uTm.uStress.value = stress; uTm.uHot.value = hot; M.rotation.y = t * 0.35;
    haloB.material.opacity = (0.25 + 0.55 * flash) * (t < 24.7 ? 0 : 1); haloB.scale.setScalar(4.5 + 7 * flash + 2 * stress); haloM.material.opacity = (0.1 + 0.3 * flash) * (t < 24.7 ? 0 : 1); haloM.scale.setScalar(14 + 26 * sm(57.1, 61, t));
    // capas esféricas de radiación (finas) y chorros de partículas
    shells.forEach((m, i) => { const q = burstT - i * 0.28; m.visible = q > 0; const r = 1.0 + q * (5.5 + i * 1.8); m.scale.setScalar(r); m.material.uniforms.uA.value = Math.max(0, 1.1 * Math.exp(-q * 0.2) * (1 - i * 0.16)) * sm(0, 0.15, q); m.material.uniforms.uC.value.set(i % 2 ? 0xff7ac0 : 0x8ab4ff); });
    { const pa = jg.attributes.position.array, pc = jg.attributes.color.array; for (let i = 0; i < NJ; i++) { const [d, sp, k] = jd[i]; const q = burstT - k * 0.35; if (q < 0 || jetAmt === 0) { pa[i * 3] = pa[i * 3 + 1] = pa[i * 3 + 2] = 0; pc[i * 3] = pc[i * 3 + 1] = pc[i * 3 + 2] = 0; continue; } const r = 1.1 + q * sp * 0.35 * (0.8 + 0.4 * k); pa[i * 3] = d.x * r; pa[i * 3 + 1] = d.y * r; pa[i * 3 + 2] = d.z * r; const f = Math.exp(-q * 0.25) * 0.9; pc[i * 3] = f; pc[i * 3 + 1] = f * (0.6 + 0.3 * k); pc[i * 3 + 2] = f * 0.95; } jg.attributes.position.needsUpdate = true; jg.attributes.color.needsUpdate = true; }
    let kk = camPath(keys, t); applyCam(cam, [kk[0] * 1, kk[1], kk[2], kk[3], kk[4], kk[5], kk[6]], 0, t);
    if (t > 20.2 && t < 24.7) { cam.position.set(Math.sin(t * 0.5) * 0.4, 0.2, lerp(15, 9.5, sm(20.3, 24.6, t))); cam.lookAt(0, 0, 0); cam.fov = 40; cam.updateProjectionMatrix(); }
    else if (t >= 24.7 && t < 31) { const a = (t - 24.7) * 0.3, d = camPath(keys, t); const R2 = lerp(11.5, 6.4, sm(25, 28, t)); cam.position.set(Math.sin(a) * R2, 0.8 + (t - 24.7) * 0.1, Math.cos(a) * R2); cam.lookAt(0, 0, 0); cam.fov = 40; cam.updateProjectionMatrix(); }
    else if (t >= 40.5 && t < 57) { const d = kk; const cx = d[0], cy = d[1], cz = d[2]; // esféricas (az, el, dist)
      const az = cx + t * 0.06, el = cy, dist = cz; cam.position.set(Math.sin(az) * Math.cos(el * 0.5) * dist, Math.sin(el * 0.5) * dist, Math.cos(az) * Math.cos(el * 0.5) * dist); cam.lookAt(d[3], d[4], d[5]); cam.fov = d[6]; cam.updateProjectionMatrix(); }
    else if (t >= 57) { const az = kk[0] + t * 0.05, el = kk[1], dist = kk[2]; cam.position.set(Math.sin(az) * Math.cos(el * 0.5) * dist, Math.sin(el * 0.5) * dist, Math.cos(az) * Math.cos(el * 0.5) * dist); cam.lookAt(0, 0, 0); cam.fov = kk[6]; cam.updateProjectionMatrix(); if (t > 56.9 && t < 59.5) { const sh = 0.05 * Math.exp(-burstT * 1.8); cam.position.x += Math.sin(t * 61) * sh; cam.position.y += Math.sin(t * 47) * sh; } }
    st.position.copy(cam.position);
  }
  return {scene, cam, update, M, FL};
}

/* =============== 4 · NACIMIENTO: colapso de una estrella masiva (30.98–35.3) =============== */
export function birthScene() {
  const scene = new THREE.Scene(), cam = mkCam(42, 3000); const st = stars(5000, 800, 41, 2.0); scene.add(st); scene.add(new THREE.AmbientLight(0x404060, 0.4));
  const S = starSurface(3.2, 0xff5a2a, 0xffc070); scene.add(S); const sh = glow(0xff7a3a, 16, 0.6); scene.add(sh); const sh2 = glow(0xffd6a0, 30, 0.14); scene.add(sh2);
  // capas de la estrella (cebolla) semitransparentes alrededor, visibles durante el colapso
  const lay = []; [[2.7, 0xffcf70], [2.2, 0xff8a4a], [1.7, 0xd05aff], [1.15, 0x7ab4ff]].forEach(([r, c], i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 40, 28), new THREE.MeshBasicMaterial({color: c, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false})); scene.add(m); lay.push(m); });
  const core = starSurface(0.14, 0x7ab4ff, 0xffffff, 24); scene.add(core); const cg = glow(0x9cc4ff, 3, 0); scene.add(cg);
  const NJ = 7000, jg = new THREE.BufferGeometry(); jg.setAttribute("position", new THREE.BufferAttribute(new Float32Array(NJ * 3), 3)); jg.setAttribute("color", new THREE.BufferAttribute(new Float32Array(NJ * 3), 3));
  const jm = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uPx: {value: RES.h / 1280}}, vertexShader: `attribute vec3 color; varying vec3 vC; uniform float uPx; void main(){vC=color; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=uPx*clamp(60./(-mv.z),1.5,9.); gl_Position=projectionMatrix*mv;}`, fragmentShader: `varying vec3 vC; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); gl_FragColor=vec4(vC*a,1.);}`});
  const pts = new THREE.Points(jg, jm); pts.frustumCulled = false; scene.add(pts); const rj = rng(64), jd = []; for (let i = 0; i < NJ; i++) { const u = rj() * 2 - 1, a = rj() * 6.2831, s = Math.sqrt(1 - u * u); jd.push([V(s * Math.cos(a), u, s * Math.sin(a)), 2 + rj() * 7, rj(), rj()]); }
  const shocks = []; for (let i = 0; i < 3; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uA: {value: 0}, uC: {value: new THREE.Color(i ? 0xffa060 : 0x9cc8ff)}}, vertexShader: `varying vec3 vN,vV; void main(){vN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.); vV=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w;}`, fragmentShader: `varying vec3 vN,vV; uniform float uA; uniform vec3 uC; void main(){float f=1.-abs(dot(normalize(vN),normalize(vV))); gl_FragColor=vec4(uC*pow(f,2.4)*uA,1.);}`})); m.visible = false; scene.add(m); shocks.push(m); }
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; S.material.uniforms.uT.value = t; core.material.uniforms.uT.value = t;
    const tc = 33.15, tf = 34.25; const pr = ei(tc, tf, t); // colapso
    const swell = 1 + 0.06 * sm(30.98, 33.1, t) + 0.05 * Math.sin(t * 5) * sm(31, 33.1, t); const R = pr < 1 ? 3.2 * swell * (1 - pr * 0.98) : 0.001;
    S.scale.setScalar(Math.max(0.001, R / 3.2)); S.visible = t < tf + 0.02; sh.scale.setScalar(16 * Math.max(0.05, R / 3.2) + 1); sh.material.opacity = 0.6 * (1 - pr * 0.3);
    lay.forEach((m, i) => { const s = Math.max(0.001, (1 - pr) * swell); m.scale.setScalar(s); m.material.opacity = sm(32.3 + i * 0.1, 33.0, t) * 0.12 * (1 - pr); });
    const bt = t - tf; const flash = bt > 0 ? Math.exp(-bt * 2.2) * sm(0, 0.08, bt) : 0; core.visible = t > tc + 0.5; core.scale.setScalar(lerp(1.4, 1.0, sm(tc + 0.5, tf, t)) * (1 + 0.2 * flash)); cg.material.opacity = 0.6 * sm(tc + 0.3, tf + 0.5, t) + flash * 0.4; cg.scale.setScalar(2.6 + 6 * flash);
    shocks.forEach((m, i) => { const q = bt - i * 0.35; m.visible = q > 0; m.scale.setScalar(0.3 + q * (7 + i * 2)); m.material.uniforms.uA.value = Math.max(0, 1.4 * Math.exp(-q * 0.5)) * sm(0, 0.12, q); });
    { const pa = jg.attributes.position.array, pc = jg.attributes.color.array; for (let i = 0; i < NJ; i++) { const [d, sp, k, k2] = jd[i]; const q = bt - k * 0.25; if (q < 0) { pa[i * 3] = pa[i * 3 + 1] = pa[i * 3 + 2] = 0; pc[i * 3] = pc[i * 3 + 1] = pc[i * 3 + 2] = 0; continue; } const r = 0.3 + q * sp * (0.6 + 0.4 * k2); pa[i * 3] = d.x * r; pa[i * 3 + 1] = d.y * r * 0.9; pa[i * 3 + 2] = d.z * r; const f = Math.exp(-q * 0.35); pc[i * 3] = f * (0.9 + 0.1 * k); pc[i * 3 + 1] = f * (0.45 + 0.45 * k2); pc[i * 3 + 2] = f * (0.25 + 0.5 * (1 - k)); } jg.attributes.position.needsUpdate = true; jg.attributes.color.needsUpdate = true; }
    const dist = lerp(21, 15, sm(30.98, 33.2, t)) + 8 * sm(34.2, 35.2, t); const az = 0.4 + (t - 30.98) * 0.12, el = 0.22; cam.position.set(Math.sin(az) * dist, 1.0 + el * 2, Math.cos(az) * dist); cam.lookAt(0, 0, 0); cam.fov = 42; cam.updateProjectionMatrix();
    if (t > tc && t < tf + 0.7) { const sh2 = 0.03 * Math.sin(t * 50) * sm(tc, tf, t) * (1 - sm(tf, tf + 0.7, t)); cam.position.y += sh2; cam.position.x += sh2; }
    st.position.copy(cam.position);
  }
  return {scene, cam, update};
}

/* =============== 5 · 20 km sobre una ciudad (35.2–40.6) =============== */
export function scaleScene() {
  const scene = new THREE.Scene(), cam = mkCam(46, 4000); scene.fog = new THREE.FogExp2(0x070818, 0.0048);
  const st = stars(4500, 1500, 51, 2.0); scene.add(st);
  const tex = [1, 2, 3].map((s) => windowTex(s * 13, 0.7));
  const city = cityBoxes({cx0: -11, cx1: 11, cz0: -11, cz1: 11, step: 0.8, hMin: 0.06, hMax: 0.9, seed: 12, tex, win: 0.14, gap: 0.06}); scene.add(city);
  const core = cityBoxes({cx0: -3, cx1: 3, cz0: -3, cz1: 3, step: 0.7, hMin: 0.5, hMax: 2.8, seed: 14, tex, win: 0.12, gap: 0.2}); scene.add(core);
  const out = cityBoxes({cx0: -60, cx1: 60, cz0: -60, cz1: 60, step: 3, hMin: 0.05, hMax: 0.5, seed: 15, tex, win: 0.3, gap: 0.45, skip: (x, z) => Math.abs(x) < 12 && Math.abs(z) < 12}); scene.add(out);
  const gl = new THREE.Mesh(new THREE.PlaneGeometry(1500, 1500), new THREE.MeshBasicMaterial({color: 0x050610})); gl.rotation.x = -Math.PI / 2; gl.position.y = -0.02; scene.add(gl);
  const NS = magnetarBody(10); NS.position.set(0, 11.8, 0); scene.add(NS); NS.material.uniforms.uStress.value = 0.25; const glo = glow(0x6a9cff, 46, 0.5); glo.position.copy(NS.position); scene.add(glo); const glo2 = glow(0xff5aa8, 80, 0.12); glo2.position.copy(NS.position); scene.add(glo2);
  const FL = fieldLines(22, 8); FL.scale.setScalar(10); FL.position.copy(NS.position); scene.add(FL); scene.add(new THREE.AmbientLight(0x404060, 0.5));
  const vo = [[35.2, -34, 3.0, 66, 0, 6.0, 0, 46], [37.8, -14, 2.4, 60, 0, 6.6, 0, 46], [40.6, 16, 3.0, 62, 0, 7.0, 0, 48]];
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; NS.material.uniforms.uT.value = t; NS.rotation.y = t * 0.2; NS.position.y = 11.5 + 0.2 * Math.sin(t * 1.5);
    FL.position.copy(NS.position); glo.position.copy(NS.position); glo2.position.copy(NS.position); FL.userData.update(t, {twist: 0.1, open: 0, spin: t * 0.08, color: [0.65, 0.45, 1], bright: 0.7 * sm(35.4, 36.5, t), flow: 0.15});
    const reveal = sm(35.2, 36.4, t); NS.scale.setScalar(lerp(0.01, 1, eo(35.2, 36.3, t))); glo.material.opacity = 0.5 * reveal;
    applyCam(cam, camPath(vo, t), 0.01, t); st.position.copy(cam.position);
  }
  return {scene, cam, update, NS};
}

/* =============== 6 · GALAXIA: la radiación atraviesa la Vía Láctea (68.3–74.4; 112–128 reutilizada) =============== */
export function galaxyScene() {
  const scene = new THREE.Scene(), cam = mkCam(48, 6000); const st = stars(4000, 2500, 61, 1.7); scene.add(st);
  const N = 150000, r = rng(71), pos = new Float32Array(N * 3), col = new Float32Array(N * 3), sz = new Float32Array(N);
  for (let i = 0; i < N; i++) { let x, y, z, c; const k = r(); if (k < 0.2) { const rad = Math.pow(r(), 2.2) * 9, a = r() * 6.28, u = r() * 2 - 1; x = rad * Math.cos(a) * Math.sqrt(1 - u * u); z = rad * Math.sin(a) * Math.sqrt(1 - u * u); y = rad * u * 0.55; c = [1, 0.78, 0.5]; } else { const arm = (r() < 0.5 ? 0 : 3.14159); const rad = 4 + Math.pow(r(), 0.8) * 46, a = arm + Math.log(rad / 3.5) * 2.1 + (r() - 0.5) * (0.5 + 3.0 / Math.sqrt(rad)); x = rad * Math.cos(a); z = rad * Math.sin(a); y = (r() - 0.5) * 1.3 * Math.exp(-rad / 25); c = r() < 0.15 ? [1, 0.45, 0.7] : r() < 0.5 ? [0.65, 0.78, 1] : [0.95, 0.9, 0.85]; }
    pos.set([x, y, z], i * 3); const b = 0.22 + Math.pow(r(), 4) * 1.0; col.set([c[0] * b, c[1] * b, c[2] * b], i * 3); sz[i] = 1 + Math.pow(r(), 5) * 3.4; }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setAttribute("aSize", new THREE.BufferAttribute(sz, 1));
  const gm = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uPx: {value: RES.h / 1280}, uM: {value: V(-13, 0, -6)}, uR: {value: 0}, uW: {value: 2.5}, uA: {value: 1}},
    vertexShader: `attribute float aSize; attribute vec3 color; varying vec3 vC; uniform float uPx,uR,uW,uA; uniform vec3 uM; void main(){float d=distance(position,uM); float w=exp(-pow((d-uR)/uW,2.)); vC=color*uA*(1.+5.*w)+vec3(.5,.35,1.)*w*.9; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=uPx*aSize*clamp(40./(-mv.z),.8,1.7)*(1.+1.4*w); gl_Position=projectionMatrix*mv;}`,
    fragmentShader: `varying vec3 vC; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); gl_FragColor=vec4(vC*a,1.);}`});
  const gal = new THREE.Points(g, gm); gal.frustumCulled = false; scene.add(gal);
  const core = glow(0xffd6a0, 22, 0.7); scene.add(core); const dust = glow(0x7060c0, 70, 0.08); scene.add(dust);
  const Mpos = V(-13, 0, -6), Spos = V(26, 0, 0);
  const mk = glow(0xff4fa8, 3.4, 1); mk.position.copy(Mpos); scene.add(mk); const sk = glow(0xffe8a0, 2.2, 1); sk.position.copy(Spos); scene.add(sk);
  const mkRing = (w) => { const g = new LineSegmentsGeometry(); const m = fatMat(w, 0xffffff); const o = new LineSegments2(g, m); o.frustumCulled = false; scene.add(o); return o; }; const ringL = mkRing(4.5), ringL2 = mkRing(2.2);
  const dist = Spos.clone().sub(Mpos).length(); const tArr = 73.15;
  const kA = [[68.3, -12, 3.5, 3.5, -13, 0, -6, 56], [69.4, -4, 24, 28, -6, 0, -2, 54], [71.2, 20, 58, 66, 8, 0, -2, 50], [72.7, 30, 22, 22, 26, 0, 0, 48], [73.3, 26.6, 3.2, 5, 26, 0, 0, 46], [74.4, 25.8, 1.8, 4, 26, 0, 0, 44]];
  const kB = [[105.0, 70, 52, 112, 0, 0, 0, 44], [112.0, 70, 52, 112, 0, 0, 0, 44], [115.0, 52, 46, 78, 10, 0, -2, 44], [118.4, 26, 7, 26, 24, 0, 0, 40]];
  let mode = "A";
  function update(t) {
    const A = t < 90; gm.uniforms.uT && 0; st.userData.mat.uniforms.uT.value = t;
    const R = A ? lerp(0.5, dist, cl((t - 68.3) / (tArr - 68.3))) : lerp(dist * 0.95, dist * 2.2, cl((t - 112) / 8)); gm.uniforms.uR.value = R; gm.uniforms.uW.value = A ? 2.6 : 3.5;
    for (const [L, mul, br] of [[ringL, 1, 1], [ringL2, 0.9, 0.5]]) { const n = 180, pp = new Float32Array(n * 6), cc = new Float32Array(n * 6); for (let i = 0; i < n; i++) { const q0 = i / n * 6.2831, q1 = (i + 1) / n * 6.2831; pp.set([Mpos.x + Math.cos(q0) * R * mul, 0, Mpos.z + Math.sin(q0) * R * mul, Mpos.x + Math.cos(q1) * R * mul, 0, Mpos.z + Math.sin(q1) * R * mul], i * 6); const f = br * (0.55 + 0.45 * Math.sin(q0 * 3 + t)) * 0.9 * cl(R / 3); cc.set([0.75 * f, 0.6 * f, f, 0.75 * f, 0.6 * f, f], i * 6); } L.geometry.setPositions(pp); L.geometry.setColors(cc); L.material.linewidth = (L === ringL ? 4.5 : 2.2) * RES.h / 1280; }
    mk.scale.setScalar(3 + 0.8 * Math.sin(t * 6)); const k = A ? camPath(kA, t) : camPath(kB, Math.max(105, t)); applyCam(cam, k, 0.0, t); st.position.copy(cam.position); core.visible = true; core.material.opacity = 0.7;
    const arrive = sm(tArr - 0.2, tArr + 0.5, t) * (A ? 1 : 0); sk.scale.setScalar(2.2 + 4 * arrive * (1 - sm(73.8, 74.4, t)));
  }
  return {scene, cam, update, Mpos, Spos, dist};
}

/* =============== 7 · IONOSFERA: corte de atmósfera (79.8–91.4) =============== */
export function ionoScene() {
  const scene = new THREE.Scene(), cam = mkCam(52, 3000); scene.fog = new THREE.FogExp2(0x070a1e, 0.0075); const st = stars(3500, 1500, 81, 1.8); scene.add(st);
  const sky = new THREE.Mesh(new THREE.SphereGeometry(1400, 32, 24), new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false, vertexShader: `varying vec3 vD; void main(){vD=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`, fragmentShader: `varying vec3 vD; void main(){float y=vD.y; vec3 c=mix(vec3(.12,.1,.30),vec3(.012,.018,.06),smoothstep(-.02,.45,y)); c=mix(c,vec3(.003,.004,.012),smoothstep(.4,.95,y)); c=mix(c,vec3(.01,.01,.03),smoothstep(0.,-.3,y)); gl_FragColor=vec4(c,1.);}`})); scene.add(sky);
  const tex = [1, 2, 3].map((s) => windowTex(s * 9, 0.8)); const town = cityBoxes({cx0: -40, cx1: 40, cz0: -90, cz1: -10, step: 3.6, hMin: 0.8, hMax: 4.5, seed: 91, tex, win: 1.2, gap: 0.25}); scene.add(town);
  const gr = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshBasicMaterial({color: 0x04040a})); gr.rotation.x = -Math.PI / 2; scene.add(gr);
  const lights = canvasTex(1024, 1024, (c, w, h) => { c.fillStyle = "#000"; c.fillRect(0, 0, w, h); const r = rng(6); for (let i = 0; i < 5000; i++) { c.fillStyle = `rgba(255,${180 + r() * 60 | 0},${100 + r() * 80 | 0},${r() * 0.9})`; c.fillRect(r() * w, r() * h, 2, 2); } });
  const lp = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), new THREE.MeshBasicMaterial({map: lights, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false})); lp.rotation.x = -Math.PI / 2; lp.position.y = 0.03; scene.add(lp);
  // capas de ionosfera (D/E/F esquemáticas) con ondulación fbm
  const layers = []; [[6.4, 0x4adfff, 1.0], [7.6, 0x6a8cff, 0.7], [9.0, 0x9a6cff, 0.55]].forEach(([y, c, a], i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(900, 900, 1, 1), new THREE.ShaderMaterial({transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false, uniforms: {uT: {value: 0}, uC: {value: new THREE.Color(c)}, uA: {value: a * 0.9}, uI: {value: 0}, uH: {value: new THREE.Color(0xb86cff)}},
    vertexShader: `varying vec3 vW; void main(){vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w;}`,
    fragmentShader: `${NOISE} varying vec3 vW; uniform float uT,uA,uI; uniform vec3 uC,uH; void main(){ vec2 p=vW.xz*.05; float n=fbm(vec3(p,uT*.08)); float v=smoothstep(.35,.8,n); float d=length(vW.xz-cameraPosition.xz); float fade=exp(-d*.006); float ripple=.5+.5*sin(d*.35-uT*6.); vec3 c=mix(uC,uH,uI*(.5+.5*ripple)); float a=(.03+.26*v)*uA*fade*(1.+uI*.8); gl_FragColor=vec4(c*a,1.);} `})); m.rotation.x = -Math.PI / 2; m.position.y = y; scene.add(m); layers.push(m); });
  // iones/electrones como puntos en el volumen de las capas
  const NI = 7000, ri = rng(33), ip = new Float32Array(NI * 3), ic = new Float32Array(NI * 3), isd = []; for (let i = 0; i < NI; i++) { const x = (ri() - 0.5) * 120, z = -ri() * 90 + 10, y = 5.8 + ri() * 3.6; ip.set([x, y, z], i * 3); isd.push([ri(), ri()]); }
  const ig = new THREE.BufferGeometry(); ig.setAttribute("position", new THREE.BufferAttribute(ip, 3)); ig.setAttribute("color", new THREE.BufferAttribute(ic, 3)); const im = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uPx: {value: RES.h / 1280}}, vertexShader: `attribute vec3 color; varying vec3 vC; uniform float uPx; void main(){vC=color; vec4 mv=modelViewMatrix*vec4(position,1.); gl_PointSize=uPx*clamp(30./(-mv.z),1.,6.); gl_Position=projectionMatrix*mv;}`, fragmentShader: `varying vec3 vC; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); gl_FragColor=vec4(vC*a,1.);}`});
  const ions = new THREE.Points(ig, im); ions.frustumCulled = false; scene.add(ions);
  const B = beams(60); scene.add(B); const rb = rng(12), bd = []; for (let i = 0; i < 60; i++) bd.push([(rb() - 0.5) * 80, -rb() * 80 + 5, rb(), 0.6 + rb() * 0.8]);
  scene.add(new THREE.AmbientLight(0x6070a0, 1)); const person = new THREE.Group(); const pm = new THREE.MeshBasicMaterial({color: 0x0a0a12}); const bd0 = new THREE.Mesh(new THREE.CapsuleGeometry(0.1, 0.28, 4, 8), pm); bd0.position.y = 0.55; const hd = new THREE.Mesh(new THREE.SphereGeometry(0.08, 10, 8), pm); hd.position.y = 0.92; person.add(bd0, hd); person.position.set(0.0, 0, -5); scene.add(person);
  const pr = glow(0xffc27a, 2.4, 0.8); pr.position.set(0, 0.7, -5); scene.add(pr);
  const keys = [[79.8, -1.6, 1.0, 1.4, 0.4, 3.2, -20, 56], [82.2, -1.2, 1.3, 1.8, 0.3, 5.0, -24, 58], [84.6, -0.6, 1.8, 2.4, 0.2, 6.2, -28, 60], [87.0, 0.6, 2.6, 3.4, 0.0, 6.8, -32, 62], [91.4, 1.8, 3.6, 5.4, 0, 7.2, -36, 62]];
  const Dr = V(0.5, -1, -0.35).normalize();
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; const ion = sm(80.6, 84.2, t) * (1 - 0.0 * sm(87, 91, t)); const fade = 1 - 0.55 * sm(87.2, 91, t);
    layers.forEach((m) => { m.material.uniforms.uT.value = t; m.material.uniforms.uI.value = ion * fade; });
    const ic2 = ig.attributes.color.array; for (let i = 0; i < NI; i++) { const [a, b] = isd[i]; const on = b < 0.35 + 0.65 * ion; const f = on ? (0.25 + 0.65 * a) * (0.6 + 0.9 * ion * fade) * (0.8 + 0.2 * Math.sin(t * 5 + i)) : 0; ic2[i * 3] = f * (0.25 + 0.9 * ion * fade); ic2[i * 3 + 1] = f * (0.85 - 0.55 * ion * fade); ic2[i * 3 + 2] = f; } ig.attributes.color.needsUpdate = true;
    // rayos descendentes (impacto de radiación)
    const arr = new Float32Array(60 * 6), col = new Float32Array(60 * 6); const on = sm(79.9, 80.6, t) * (1 - sm(86.2, 87.4, t)); for (let i = 0; i < 60; i++) { const [x, z, k, ln] = bd[i]; const s = ((t * 0.9 * (0.6 + k) + k * 5) % 1); const y1 = 15 - s * 11, y0 = y1 + 3 * ln; const p0 = V(x + Dr.x * -(y0 - 15), y0, z + Dr.z * -(y0 - 15)), p1 = V(x - Dr.x * (y1 - 15) * -1, y1, z); const px = x + (15 - y0) * 0.38, px1 = x + (15 - y1) * 0.38; arr.set([px, y0, z, px1, y1, z], i * 6); const f = on * (0.9 - 0.6 * Math.abs(s - 0.5)); col.set([0.7 * f, 0.55 * f, 1 * f, 1 * f, 0.7 * f, 1 * f], i * 6); } B.geometry.setPositions(arr); B.geometry.setColors(col); B.material.linewidth = 2.2 * RES.h / 1280;
    const k = camPath(keys, t); applyCam(cam, k, 0.004, t); sky.position.copy(cam.position); st.position.copy(cam.position);
  }
  return {scene, cam, update, layers};
}

/* =============== 8 · PLANETA HIPOTÉTICO + ESTRELLA DISTANTE (91.9–105) =============== */
export function worldScene() {
  const scene = new THREE.Scene(), cam = mkCam(40, 800); const st = stars(5000, 500, 91, 2.0); scene.add(st);
  const P = planet(5, {city: 0, landA: 0x5a3a22, landB: 0xb0805a, ocean: 0x0a3a40, water: 0.52, atm: 0x6fe0c0, clouds: 0.9}); scene.add(P); const u = P.userData.u, au = P.userData.au;
  const sun = new THREE.DirectionalLight(0xffeedd, 2.2); sun.position.set(6, 2, 8); scene.add(sun); scene.add(new THREE.AmbientLight(0x4050a0, 0.5)); u.uSun.value.set(0.6, 0.2, 0.8).normalize(); au.uSun.value.copy(u.uSun.value);
  const src = new THREE.Group(); const sb = magnetarBody(0.5); src.add(sb); const sg = glow(0x8ab8ff, 7, 0.9), sg2 = glow(0xff5aa8, 22, 0.22); src.add(sg, sg2); src.position.set(-34, 14, -22); scene.add(src);
  const dirTo = V(0, 0, 0).sub(src.position).normalize(); u.uHitDir.value.copy(dirTo.clone().negate()); au.uHitDir.value.copy(dirTo.clone().negate());
  const N = 360, B = beams(N); scene.add(B); const rb = rng(20), bd = []; for (let i = 0; i < N; i++) { const a = rb() * 6.2831, rho = Math.sqrt(rb()) * 6.2; bd.push([rho * Math.cos(a), rho * Math.sin(a), rb(), 1 + rb() * 2]); }
  const e1 = V(0, 1, 0).cross(dirTo).normalize(), e2 = dirTo.clone().cross(e1).normalize(); const shock = []; for (let i = 0; i < 3; i++) { const m = new THREE.Mesh(new THREE.RingGeometry(1, 1.03, 96), new THREE.MeshBasicMaterial({color: 0xb08cff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide})); scene.add(m); shock.push(m); }
  const keys = [[91.9, 0, 0.2, 34, 0, 0, 0, 36], [94.0, 2.6, 1.5, 31, 0, 0, 0, 36], [97.4, 5.4, 1.8, 28, 0, 0, 0, 36], [100.0, 12, 3.4, 31, -2, 1.0, 0, 38], [105.0, 16, 3.0, 31, -1.5, 0.6, 0, 38]];
  const tmpA = new THREE.Vector3(), tmpB = new THREE.Vector3();
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; u.uT.value = t; au.uT.value = t; P.rotation.y = t * 0.05; sb.material.uniforms.uT.value = t;
    const front = 60 - 17.0 * Math.max(0, t - 99.2); const hitT = sm(7.2, 5.6, front); u.uHit.value = hitT; au.uHit.value = hitT;
    const thin = 1 - 0.9 * sm(101.0, 104.8, t); au.uThin.value = thin; u.uClouds.value = 0.9 * (1 - 0.8 * sm(101.3, 104.8, t)); u.uWater.value = 0.52; u.uLandA.value.set(0x5a3a22).lerp(new THREE.Color(0x2a2a30), sm(101.5, 105, t) * 0.7); au.uTint.value.set(0x6fe0c0).lerp(new THREE.Color(0xd0a0ff), sm(101, 104, t));
    sg.material.opacity = 0.9; sb.material.uniforms.uStress.value = 0.3; src.rotation.y = t * 0.4;
    const arr = new Float32Array(N * 6), col = new Float32Array(N * 6); const Rr = 5.4; for (let i = 0; i < N; i++) { const [a, b, kk, sl] = bd[i]; const s0 = front + kk * 14, s1 = s0 + sl; if (t < 99.2) continue; const rho = Math.hypot(a, b); const sh = rho < Rr ? Math.sqrt(Rr * Rr - rho * rho) : -999; let s2 = s0; if (sh > -900 && s2 < sh) s2 = sh; if (s1 <= s2) continue; tmpA.set(0, 0, 0).addScaledVector(e1, a).addScaledVector(e2, b).addScaledVector(dirTo.clone().negate(), s2); tmpB.set(0, 0, 0).addScaledVector(e1, a).addScaledVector(e2, b).addScaledVector(dirTo.clone().negate(), s1); arr.set([tmpA.x, tmpA.y, tmpA.z, tmpB.x, tmpB.y, tmpB.z], i * 6); const f = (1 - kk) * 0.8 + 0.1; col.set([0.55 * f, 0.4 * f, f, 0.9 * f, 0.7 * f, f], i * 6); }
    B.geometry.setPositions(arr); B.geometry.setColors(col); B.material.linewidth = 2.0 * RES.h / 1280;
    shock.forEach((m, i) => { const fr = front + i * 4; m.position.copy(dirTo).multiplyScalar(-fr); m.scale.setScalar(7); m.material.opacity = t > 99.2 && fr > 6.0 ? 0.5 * (0.9 - i * 0.2) : 0; m.lookAt(0, 0, 0); });
    const k = camPath(keys, t); const az = k[0] * 0.1, el = k[1] * 0.1, d = k[2]; cam.position.set(Math.sin(az) * d * Math.cos(el * 0.3), Math.sin(el * 0.3) * d, Math.cos(az) * d * Math.cos(el * 0.3)); cam.lookAt(k[3], k[4], k[5]); cam.fov = k[6]; cam.updateProjectionMatrix();
    st.position.copy(cam.position);
  }
  return {scene, cam, update, P, src};
}

/* =============== 9 · TIERRA NOCTURNA → SISTEMA SOLAR → ESTRELLAS (105–128) =============== */
export function pullbackScene() {
  const scene = new THREE.Scene(), cam = mkCam(40, 20000); const st = stars(16000, 3000, 101, 2.6); scene.add(st);
  const E = planet(6.37, {}); scene.add(E); const u = E.userData.u, au = E.userData.au; u.uSun.value.set(-0.95, 0.1, -0.5).normalize(); au.uSun.value.copy(u.uSun.value);
  scene.add(new THREE.AmbientLight(0x6070a0, 0.8)); const sunL = new THREE.DirectionalLight(0xfff0e0, 2.2); sunL.position.set(-9, 1, -4); scene.add(sunL);
  // sistema solar esquemático: órbitas + planetas con sombreado
  const SS = new THREE.Group(); scene.add(SS); const AU = 40; const sunM = starSurface(3.0, 0xff9a30, 0xffe9a0, 40); const sunG = glow(0xffc070, 40, 0.8); SS.add(sunM, sunG);
  const pls = [[0.39, 0.5, 0xb0a090], [0.72, 0.9, 0xd8b070], [1.0, 1.0, 0x4a80d0], [1.52, 0.7, 0xc06040], [5.2, 2.9, 0xd0b090], [9.5, 2.5, 0xe0d0a0]].map(([a, r, c]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 28, 20), new THREE.MeshStandardMaterial({color: c, roughness: 0.8})); SS.add(m); const o = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(Array.from({length: 180}, (_, i) => V(Math.cos(i / 180 * 6.2831) * a * AU, 0, Math.sin(i / 180 * 6.2831) * a * AU))), new THREE.LineBasicMaterial({color: 0x6a7fb8, transparent: true, opacity: 0.35})); SS.add(o); return {m, a, ph: a * 2}; });
  const Lt = new THREE.PointLight(0xfff0d8, 4, 0, 0); SS.add(Lt);
  SS.position.set(0, 0, 0); SS.visible = false;
  // estrellas cercanas con etiquetas (posiciones proyectadas en el overlay)
  const named = {sol: V(0, 0, 0)}; const lab = [["Alfa Centauri", V(-26, 18, -90)], ["Sirio", V(30, 34, -150)], ["Vega", V(-38, -4, -220)], ["Sol", V(22, 66, -90)]];
  const lgl = lab.map(([n, p]) => { const g = glow(0xcfe0ff, 6, 0.95); g.position.copy(p); scene.add(g); return g; });
  const NB = 42000, rbd = rng(404), bp = new Float32Array(NB * 3), bc = new Float32Array(NB * 3), bs = new Float32Array(NB); const nrm = V(0.45, 0.89, 0.02).normalize(), ax1 = V(1, 0, 0).cross(nrm).normalize(), ax2 = nrm.clone().cross(ax1);
  for (let i = 0; i < NB; i++) { const a = rbd() * 6.2832, off = (rbd() + rbd() + rbd() - 1.5) * 0.28 * (0.5 + 0.5 * Math.cos(a * 2)), R = 2600; const p = ax1.clone().multiplyScalar(Math.cos(a)).addScaledVector(ax2, Math.sin(a)).addScaledVector(nrm, off).normalize().multiplyScalar(R); bp.set([p.x, p.y, p.z], i * 3); const dens = 0.35 + 0.65 * Math.pow(0.5 + 0.5 * Math.cos(a - 1.0), 2), k = (0.1 + rbd() * 0.5) * dens, w = rbd(); bc.set(w < 0.3 ? [k * 1.0, k * 0.8, k * 0.6] : [k * 0.7, k * 0.8, k * 1.0], i * 3); bs[i] = 1 + rbd() * 1.6; }
  const bg = new THREE.BufferGeometry(); bg.setAttribute("position", new THREE.BufferAttribute(bp, 3)); bg.setAttribute("color", new THREE.BufferAttribute(bc, 3)); bg.setAttribute("aSize", new THREE.BufferAttribute(bs, 1));
  const bmat = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uPx: {value: RES.h / 1280}, uA: {value: 0}}, vertexShader: `attribute float aSize; attribute vec3 color; varying vec3 vC; uniform float uPx,uA; void main(){vC=color*uA; gl_PointSize=aSize*uPx*1.4; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`, fragmentShader: `varying vec3 vC; void main(){float d=length(gl_PointCoord-.5)*2.; float a=smoothstep(1.,0.,d); gl_FragColor=vec4(vC*a,1.);}`});
  const mw = new THREE.Points(bg, bmat); mw.frustumCulled = false; scene.add(mw);
  const cams = {}; const trails = beams(60); scene.add(trails); const rt = rng(5), td = []; for (let i = 0; i < 60; i++) td.push([V((rt() - 0.5) * 220, (rt() - 0.5) * 360, -40 - rt() * 380), V(rt() - 0.5, (rt() - 0.5) * 0.5, rt() - 0.5).normalize(), rt()]);
  function update(t) {
    st.userData.mat.uniforms.uT.value = t; u.uT.value = t; E.rotation.y = 2.2 + t * 0.012; const ph = t;
    // Tierra de noche: las luces se apagan de forma retrospectiva mientras suena «antes de que existiera nuestra civilización moderna»
    u.uCity.value = 1.2 * (1 - sm(108.6, 111.4, t)); const eVis = t < 113.3; E.visible = eVis; SS.visible = false;
    const kk = [[105.0, 0, 3.0, 15, 0, 1.2, 0, 42], [108.0, 0, 3.2, 20, 0, 0.8, 0, 42], [111.5, 0, 2.2, 28, 0, 0.4, 0, 42], [113.2, 0, 1.0, 40, 0, 0.2, 0, 42]];
    const k = camPath(kk, Math.min(t, 113.2)); applyCam(cam, k, 0.0, t);
    if (t >= 118.5) { // campo de estrellas con etiquetas
      E.visible = false; const p = (t - 118.5) / 10; cam.position.set(Math.sin(t * 0.04) * 3, Math.cos(t * 0.03) * 2, 40 + p * 90); cam.lookAt(0, 0, -150); cam.fov = 44; cam.updateProjectionMatrix(); }
    lgl.forEach((g, i) => { g.visible = t >= 118.5; g.material.opacity = sm(118.8 + i * 0.3, 119.8 + i * 0.3, t) * 0.95; g.scale.setScalar(5 + 2.0 * Math.sin(t * 3 + i * 2)); });
    // trazos de luz «en tránsito» (último tramo)
    const arr = new Float32Array(60 * 6), col = new Float32Array(60 * 6); const on = sm(124.0, 125.6, t); for (let i = 0; i < 60; i++) { const [p0, d, k2] = td[i]; const s = ((t - 124.6) * (6 + k2 * 8) + k2 * 200); const a = p0.clone().addScaledVector(d, s % 380 - 100), b = a.clone().addScaledVector(d, 8 + k2 * 14); arr.set([a.x, a.y, a.z, b.x, b.y, b.z], i * 6); const f = on * (0.3 + 0.7 * k2); col.set([0.3 * f, 0.4 * f, 0.9 * f, 0.8 * f, 0.9 * f, f], i * 6); } trails.geometry.setPositions(arr); trails.geometry.setColors(col); trails.material.linewidth = 1.8 * RES.h / 1280; trails.visible = t > 124.0; mw.position.copy(cam.position); bmat.uniforms.uA.value = sm(118.5, 120.5, t) * 1.5 * (1 - 0.4 * sm(126, 128, t)); st.userData.mat.uniforms.uA.value = 1.9;
    st.position.copy(cam.position);
  }
  return {scene, cam, update, lab};
}
