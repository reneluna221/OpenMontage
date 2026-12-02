import {THREE, V, cl, lerp, rng, vnoise, canvasTex, sm} from "./common.js";
import {height, rimMask, bowl, R, FLOOR, BRINE_Y, rEff} from "./terrain.js";
// ---------- Crustáceo articulado (patas con cinemática inversa de dos huesos, marcha lateral) ----------
const UP = V(0, 1, 0);
function ik2(H, F, l1, l2, out) { const d = F.clone().sub(H); let dist = d.length(); dist = cl(dist, Math.abs(l1 - l2) + 1e-3, l1 + l2 - 1e-3); d.normalize(); const a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist); const hh = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  const perp = UP.clone().sub(d.clone().multiplyScalar(UP.dot(d))); if (perp.lengthSq() < 1e-6) perp.set(0, 0, 1); perp.normalize(); out.knee = H.clone().add(d.clone().multiplyScalar(a)).add(perp.multiplyScalar(hh)); out.foot = H.clone().add(d.clone().multiplyScalar(dist)); return out; }
const limb = (a, b, r0, r1, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, 1, 7), mat); m.castShadow = true; m._a = a; return m; };
function place(m, a, b) { const d = b.clone().sub(a), l = d.length(); m.position.copy(a.clone().add(b).multiplyScalar(0.5)); m.scale.set(1, l, m.userData.fl ?? 1); m.quaternion.setFromUnitVectors(UP, d.normalize()); }
export function buildCrab(s = 1, seed = 1, pale = false) {
  const g = new THREE.Group(), r = rng(seed);
  const tex = canvasTex(256, 256, (c, w, h) => { c.fillStyle = pale ? "#b9b0a2" : "#c98f78"; c.fillRect(0, 0, w, h); const q = rng(seed * 7 + 1); for (let i = 0; i < 2600; i++) { const v = q(); c.fillStyle = v < 0.5 ? `rgba(240,234,224,${0.05 + q() * 0.12})` : (pale ? `rgba(70,64,56,${0.05 + q() * 0.14})` : `rgba(110,52,40,${0.05 + q() * 0.14})`); c.beginPath(); c.arc(q() * w, q() * h, 0.8 + q() * 3.2, 0, 7); c.fill(); }
    for (let i = 0; i < 30; i++) { c.strokeStyle = `rgba(90,40,30,${0.08 + q() * 0.1})`; c.lineWidth = 1; c.beginPath(); c.moveTo(q() * w, q() * h); c.lineTo(q() * w, q() * h); c.stroke(); } }, [1, 1]);
  const shellM = new THREE.MeshStandardMaterial({color: 0xffffff, map: tex, bumpMap: tex, bumpScale: 2.2, roughness: 0.62, metalness: 0.02}), legM = new THREE.MeshStandardMaterial({color: pale ? 0xd0c8bc : 0xe0b9a6, map: tex, bumpMap: tex, bumpScale: 1.2, roughness: 0.6}), tipM = new THREE.MeshStandardMaterial({color: 0xf4eadc, roughness: 0.5}), eyeM = new THREE.MeshStandardMaterial({color: 0x0b0d10, roughness: 0.15, metalness: 0.4});
  const body = new THREE.Group(); g.add(body);
  // carapacho: supereclipse con borde frontal escotado, espinas laterales y granulado
  const cg = new THREE.SphereGeometry(1, 56, 34); const p = cg.attributes.position; const A = 0.42, B = 0.55, PW = 2.5;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const th = Math.atan2(z, x), rho = Math.min(1, Math.hypot(x, z)); const cx = Math.abs(Math.cos(th)), sz = Math.abs(Math.sin(th)); const rr = Math.pow(Math.pow(cx / A, PW) + Math.pow(sz / B, PW), -1 / PW);
    let px = rho * rr * Math.cos(th), pz = rho * rr * Math.sin(th); if (th > -0.5 && th < 0.5 && false) px += 0; const front = Math.max(0, Math.cos(th)) * Math.max(0, 1 - Math.abs(Math.sin(th)) * 2.2); px -= 0.035 * front * rho;
    const dome = Math.sqrt(Math.max(0, 1 - rho * rho)); const hh = y >= 0 ? 0.20 * dome * (1 + 0.15 * Math.cos(th * 2)) + 0.03 * (1 - rho) : -0.07 * dome; const gran = (vnoise(px * 22 + 3, pz * 22, hh * 20) - 0.5) * 0.012 * (y >= 0 ? 1 : 0.3); p.setXYZ(i, px, hh + gran, pz); }
  cg.computeVertexNormals(); const car = new THREE.Mesh(cg, shellM); car.castShadow = true; body.add(car);
  const spineG = new THREE.ConeGeometry(0.028, 0.12, 6); for (const sd of [-1, 1]) for (const [x, k] of [[0.05, 1], [-0.1, 0.8], [-0.24, 0.6]]) { const sp = new THREE.Mesh(spineG, tipM); sp.position.set(x, 0.05, sd * (B * 0.92 * Math.sqrt(Math.max(0.2, 1 - (x / A) ** 2)))); sp.rotation.set(sd * Math.PI / 2, 0, 0); sp.scale.setScalar(k); body.add(sp); }
  for (const sd of [-1, 1]) { const st = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.018, 0.12, 6), legM); st.position.set(A * 0.86, 0.13, sd * 0.17); body.add(st); const e = new THREE.Mesh(new THREE.SphereGeometry(0.036, 12, 10), eyeM); e.position.set(A * 0.9, 0.2, sd * 0.17); body.add(e); const an = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.008, 0.5, 4), tipM); an.position.set(A * 0.95 + 0.12, 0.1, sd * 0.1); an.rotation.set(0, 0, -1.25); body.add(an); }
  const seg = (r0, r1, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, 1, 9), mat); m.castShadow = true; m.userData.fl = 0.75; return m; };
  const legs = []; const hipX = [0.17, 0.02, -0.13, -0.27];
  for (const side of [-1, 1]) for (let i = 0; i < 4; i++) { const m1 = seg(0.052, 0.040, legM), m2 = seg(0.040, 0.022, legM), m3 = seg(0.022, 0.006, tipM); const kn = new THREE.Mesh(new THREE.SphereGeometry(0.052, 10, 8), legM), kn2 = new THREE.Mesh(new THREE.SphereGeometry(0.03, 8, 6), legM); g.add(m1, m2, m3, kn, kn2);
    legs.push({side, i, m1, m2, m3, kn, kn2, hip: V(hipX[i], 0.02, side * 0.46), rest: V(hipX[i] * 2.1 + (i < 2 ? 0.14 : -0.1), 0.02, side * 1.18), l1: 0.46, l2: 0.74}); }
  // quelípedos
  const claws = []; for (const side of [-1, 1]) { const arm = new THREE.Group(); arm.position.set(A * 0.78, 0.05, side * 0.36); body.add(arm);
    const mer = seg(0.058, 0.05, shellM); mer.userData.fl = 1; arm.add(mer); mer.position.set(0.14, 0.06, side * 0.1); mer.scale.set(1, 0.34, 1); mer.rotation.set(side * Math.PI / 2 * 0.0, 0, -Math.PI / 2 + 0.3); mer.quaternion.setFromUnitVectors(V(0, 1, 0), V(0.8, 0.45, side * 0.35).normalize());
    const car2 = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), shellM); car2.position.set(0.3, 0.17, side * 0.17); arm.add(car2);
    const palm = new THREE.Mesh(new THREE.SphereGeometry(0.11, 18, 12), shellM); palm.scale.set(2.1, 0.8, 1.0); palm.position.set(0.52, 0.17, side * 0.12); palm.castShadow = true; arm.add(palm);
    const fix = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.3, 8), tipM); fix.rotation.z = -Math.PI / 2; fix.position.set(0.84, 0.15, side * 0.12); arm.add(fix);
    const dac = new THREE.Group(); dac.position.set(0.66, 0.2, side * 0.12); const dm = new THREE.Mesh(new THREE.ConeGeometry(0.045, 0.28, 8), tipM); dm.rotation.z = -Math.PI / 2; dm.position.set(0.14, 0, 0); dac.add(dm); arm.add(dac); claws.push({arm, dac, side, mer}); }
  g.scale.setScalar(s); g.userData = {body, legs, claws};
  g.pose = (o) => { g.position.set(o.x, o.y ?? 0, o.z); g.rotation.set(0, o.yaw, 0); body.position.y = 0.30 + (o.drop ?? 0) + (o.moving ? 0.012 * Math.sin(o.t * 9) : 0); body.rotation.set(o.tilt?.[0] ?? 0, 0, o.tilt?.[1] ?? 0); g.updateMatrixWorld(true);
    const bm = new THREE.Matrix4().compose(body.position, new THREE.Quaternion().setFromEuler(body.rotation), V(1, 1, 1)); // cuerpo→g
    legs.forEach((L) => { const ph = ((o.phase ?? 0) + (L.i % 2 ? 0.5 : 0) + (L.side > 0 ? 0.25 : 0)) % 1; let fx = L.rest.x, fy = L.rest.y, fz = L.rest.z; const st = 0.30 * (o.moving ? 1 : 0);
      if (o.moving) { const sw = ph < 0.4; const u = sw ? ph / 0.4 : (ph - 0.4) / 0.6; fx += sw ? lerp(-st, st, u * u * (3 - 2 * u)) : lerp(st, -st, u); fy += sw ? 0.2 * Math.sin(u * Math.PI) : 0; }
      if (o.curl) { fx = L.rest.x * 0.55; fy = 0.17 + 0.03 * (L.i % 2); fz = L.rest.z * 0.52; }
      const hip = L.hip.clone().applyMatrix4(bm); const foot = V(fx, fy, fz); const res = {}; ik2(hip, foot.clone().add(V(0, 0.2, 0)), L.l1, L.l2, res);
      place(L.m1, hip, res.knee); place(L.m2, res.knee, res.foot); L.m3.position.copy(res.foot); place(L.m3, res.foot, foot.clone()); L.kn.position.copy(res.knee); L.kn2.position.copy(res.foot); });
    claws.forEach((c, i) => { const op = o.clawOpen ?? 0.2; c.dac.rotation.y = -c.side * (0.04 + op * 0.55); c.arm.rotation.z = (o.curl ? -0.3 : 0.04) + 0.05 * Math.sin(o.t * 2 + i * 2) * (o.moving ? 1 : 0.3); c.arm.rotation.y = c.side * (o.curl ? 0.45 : -0.1); }); };
  return g;
}
// ---------- Mejillones (instancias) ----------
export const shoreRadius = (a) => { for (let r = 2; r < R * 1.8 + 8; r += 0.1) if (height(Math.cos(a) * r, Math.sin(a) * r) > BRINE_Y + 0.35) return r; return R + 2; };
export function buildMussels() {
  // geometría: valva alargada, extremo puntiagudo (umbo), cresta de crecimiento
  const geo = new THREE.SphereGeometry(0.5, 22, 14); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const tx = x + 0.5; const w = 0.35 + 0.65 * Math.pow(tx, 0.7) * (1 - 0.25 * tx * tx); // estrecho en un extremo
    y = Math.max(y, -0.04) * (y > 0 ? 0.62 : 0.2); z *= w * 1.15; x *= 1.9; y *= 0.9 + 0.2 * tx; const ring = 0.012 * Math.sin(Math.hypot(x, z) * 38); p.setXYZ(i, x, y + ring, z); }
  geo.computeVertexNormals();
  const tex = canvasTex(256, 256, (c, w, h) => { c.fillStyle = "#1a1f2e"; c.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(${90 + (i % 5) * 14},${95 + (i % 3) * 18},${120},.${25 + (i % 5) * 6})`; c.lineWidth = 1.2; c.beginPath(); c.arc(w * 0.1, h / 2, 12 + i * 5, -1.1, 1.1); c.stroke(); } }, [1, 1]);
  const mat = new THREE.MeshStandardMaterial({color: 0xffffff, map: tex, bumpMap: tex, bumpScale: 1.2, roughness: 0.38, metalness: 0.05});
  const N = 3600, im = new THREE.InstancedMesh(geo, mat, N), d = new THREE.Object3D(), r = rng(1234), c = new THREE.Color(), pos = [];
  const clusters = []; for (let k = 0; k < 16; k++) { const a = r() * 6.283; const rr = shoreRadius(a) + 0.3 + r() * 1.4; clusters.push([Math.cos(a) * rr, Math.sin(a) * rr, 1.4 + r() * 2.4, 0.6 + r() * 0.5]); }
  [2.66, 3.12, 3.38, 3.64].forEach((a) => { const rr = shoreRadius(a) + 0.1; clusters.push([Math.cos(a) * rr, Math.sin(a) * rr, 1.3, 0.9]); });
  const crabXZ = [[2.55, 0.5], [2.78, 1.4], [2.98, 0.2], [3.25, 1.0], [3.5, 0.6], [3.78, 1.6]].map(([a, k]) => { const rr = shoreRadius(a) + 0.35 + k * 0.9; return [Math.cos(a) * rr, Math.sin(a) * rr]; });
  for (let i = 0; i < N; i++) { const cl_ = clusters[i % clusters.length]; let x, z; for (let tr = 0; tr < 12; tr++) { const a = r() * 6.283, rad = Math.sqrt(r()) * cl_[2]; x = cl_[0] + Math.cos(a) * rad; z = cl_[1] + Math.sin(a) * rad; if (height(x, z) > BRINE_Y + 0.12 && crabXZ.every(([cx, cz]) => Math.hypot(x - cx, z - cz) > 1.7)) break; }
    const y = height(x, z); const s = (0.15 + r() * 0.1) * cl_[3] * 1.1; d.position.set(x, y + 0.04 + r() * 0.1, z); d.rotation.set((r() - 0.5) * 0.9, r() * 6.283, (r() - 0.5) * 0.9); d.scale.setScalar(s); d.updateMatrix(); im.setMatrixAt(i, d.matrix); pos.push([x, y, z]);
    const v = 0.65 + r() * 0.5; c.setRGB(v * 0.9, v * 0.95, v * 1.1); im.setColorAt(i, c); }
  im.castShadow = true; im.receiveShadow = true; im.userData.clusters = clusters; return im;
}
// Tubos de gusano y manchas de bacterias blanquecinas (detalle de borde)
export function buildMats() {
  const geo = new THREE.CircleGeometry(1, 20); geo.rotateX(-Math.PI / 2); const N = 70, im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({color: 0xd8d4c6, roughness: 0.9, transparent: true, opacity: 0.22}), N); const r = rng(55), d = new THREE.Object3D();
  for (let i = 0; i < N; i++) { const a = r() * 6.283, rr = R + 0.2 + r() * 3.0; const x = Math.cos(a) * rr, z = Math.sin(a) * rr; d.position.set(x, height(x, z) + 0.03, z); d.scale.set(0.3 + r() * 0.9, 1, 0.3 + r() * 0.9); d.rotation.y = r() * 6; d.updateMatrix(); im.setMatrixAt(i, d.matrix); } im.receiveShadow = true; return im; }
