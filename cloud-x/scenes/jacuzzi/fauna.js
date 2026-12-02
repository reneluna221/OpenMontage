import {THREE, V, cl, lerp, rng, vnoise, canvasTex, sm} from "./common.js";
import {height, rimMask, bowl, R, FLOOR, BRINE_Y, rEff} from "./terrain.js";
// ---------- Crustáceo articulado (patas con cinemática inversa de dos huesos, marcha lateral) ----------
const UP = V(0, 1, 0);
function ik2(H, F, l1, l2, out) { const d = F.clone().sub(H); let dist = d.length(); dist = cl(dist, Math.abs(l1 - l2) + 1e-3, l1 + l2 - 1e-3); d.normalize(); const a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist); const hh = Math.sqrt(Math.max(0, l1 * l1 - a * a));
  const perp = UP.clone().sub(d.clone().multiplyScalar(UP.dot(d))); if (perp.lengthSq() < 1e-6) perp.set(0, 0, 1); perp.normalize(); out.knee = H.clone().add(d.clone().multiplyScalar(a)).add(perp.multiplyScalar(hh)); out.foot = H.clone().add(d.clone().multiplyScalar(dist)); return out; }
const limb = (a, b, r0, r1, mat) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r0, 1, 7), mat); m.castShadow = true; m._a = a; return m; };
function place(m, a, b) { const d = b.clone().sub(a), l = d.length(); m.position.copy(a.clone().add(b).multiplyScalar(0.5)); m.scale.set(1, l, 1); m.quaternion.setFromUnitVectors(UP, d.normalize()); }
export function buildCrab(s = 1, seed = 1) {
  const g = new THREE.Group(), r = rng(seed);
  const shellM = new THREE.MeshStandardMaterial({color: 0xd8a590, roughness: 0.5, metalness: 0.05}), legM = new THREE.MeshStandardMaterial({color: 0xc98f7a, roughness: 0.55}), pale = new THREE.MeshStandardMaterial({color: 0xf1e1d4, roughness: 0.45});
  const body = new THREE.Group(); g.add(body);
  const car = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 14), shellM); car.scale.set(1.0, 0.34, 1.12); car.position.y = 0.0; car.castShadow = true; body.add(car);
  const ridge = new THREE.Mesh(new THREE.TorusGeometry(0.46, 0.04, 6, 24, Math.PI), shellM); ridge.rotation.set(Math.PI / 2, 0, 0); ridge.position.set(0.0, 0.05, 0); ridge.scale.set(1.15, 0.9, 1); body.add(ridge);
  for (const sz of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(0.05, 8, 6), new THREE.MeshStandardMaterial({color: 0x111418, roughness: 0.2})); e.position.set(0.5, 0.17, sz * 0.2); body.add(e); const st = new THREE.Mesh(new THREE.CylinderGeometry(0.014, 0.014, 0.14, 5), pale); st.position.set(0.5, 0.1, sz * 0.2); body.add(st); }
  // 4 patas por lado
  const legs = []; const hipX = [0.34, 0.12, -0.12, -0.34];
  for (const side of [-1, 1]) for (let i = 0; i < 4; i++) { const m1 = limb(0, 0, 0.075, 0.06, legM), m2 = limb(0, 0, 0.06, 0.018, legM); const kn = new THREE.Mesh(new THREE.SphereGeometry(0.075, 8, 6), legM); g.add(m1, m2, kn); m1.userData.kn = kn; legs.push({side, i, m1, m2, hip: V(hipX[i] * 0.9, 0.0, side * 0.4), rest: V(hipX[i] * 1.7 + (i % 2 ? 0.12 : -0.12), 0.03, side * 1.05), l1: 0.56, l2: 0.86}); }
  // pinzas
  const claws = []; for (const side of [-1, 1]) { const arm = new THREE.Group(); arm.position.set(0.52, 0.0, side * 0.38); body.add(arm); const u = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.065, 0.5, 8), shellM); u.rotation.x = Math.PI / 2; u.rotation.z = 0; u.position.set(0.12, 0, side * 0.12); u.rotation.set(Math.PI / 2, 0, -side * 0.5); arm.add(u);
    const palm = new THREE.Mesh(new THREE.SphereGeometry(0.19, 12, 8), shellM); palm.scale.set(1.8, 0.85, 1.1); palm.position.set(0.3, 0.02, side * 0.28); arm.add(palm); const fing = []; for (const k of [-1, 1]) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.06, 0.4, 6), pale); f.rotation.z = -Math.PI / 2; f.position.set(0.55, 0.02 + k * 0.03, side * 0.3); arm.add(f); fing.push(f); } claws.push({arm, fing, side}); }
  g.scale.setScalar(s); g.userData = {body, legs, claws};
  // pose: {x,z (suelo), yaw, speed(phase advance), t, lift}
  g.pose = (o) => { const gy = o.y ?? 0; g.position.set(o.x, gy, o.z); g.rotation.set(0, o.yaw, 0); body.position.y = 0.34 + 0.015 * Math.sin(o.t * 9) * (o.moving ? 1 : 0) + (o.drop ?? 0); body.rotation.set(o.tilt?.[0] ?? 0, 0, o.tilt?.[1] ?? 0); g.updateMatrixWorld(true);
    legs.forEach((L, k) => { const ph = ((o.phase ?? 0) + (L.i % 2 ? 0.5 : 0) + (L.side > 0 ? 0.25 : 0)) % 1; let fx = L.rest.x, fy = L.rest.y, fz = L.rest.z; const st = 0.35 * (o.moving ? 1 : 0);
      if (o.moving) { const sw = ph < 0.4; const u = sw ? ph / 0.4 : (ph - 0.4) / 0.6; fx += sw ? lerp(-st, st, u * u * (3 - 2 * u)) : lerp(st, -st, u); fy += sw ? 0.22 * Math.sin(u * Math.PI) : 0; }
      if (o.curl) { fx = L.rest.x * 0.8; fy = 0.14; fz = L.rest.z * 0.55; }
      const foot = V(fx, fy, fz).add(body.position.clone().multiplyScalar(0)); const hip = L.hip.clone().add(body.position); const res = {}; ik2(hip, foot, L.l1, L.l2, res);
      const toW = (v) => v.clone().applyMatrix4(g.matrixWorld); const wa = toW(hip), wk = toW(res.knee), wf = toW(res.foot); place(L.m1, hip, res.knee); place(L.m2, res.knee, res.foot); L.m1.userData.kn.position.copy(res.knee); });
    claws.forEach((c, i) => { const op = o.clawOpen ?? 0.2; c.fing[0].position.y = 0.02 + 0.02 + op * 0.06; c.fing[1].position.y = 0.02 - 0.02 - op * 0.06; c.arm.rotation.z = (o.curl ? -0.2 : 0.05) + 0.06 * Math.sin(o.t * 2 + i * 2) * (o.moving ? 1 : 0.3); c.arm.rotation.y = c.side * (o.curl ? 0.2 : -0.15); }); };
  // las patas están en el espacio local del grupo g, no del cuerpo: se añadieron a g → usan coordenadas locales de g
  return g;
}
// ---------- Mejillones (instancias) ----------
export const shoreRadius = (a) => { for (let r = R - 4; r < R + 10; r += 0.1) if (height(Math.cos(a) * r, Math.sin(a) * r) > BRINE_Y + 0.35) return r; return R + 2; };
export function buildMussels() {
  // geometría: valva alargada, extremo puntiagudo (umbo), cresta de crecimiento
  const geo = new THREE.SphereGeometry(0.5, 22, 14); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const tx = x + 0.5; const w = 0.35 + 0.65 * Math.pow(tx, 0.7) * (1 - 0.25 * tx * tx); // estrecho en un extremo
    y = Math.max(y, -0.04) * (y > 0 ? 0.62 : 0.2); z *= w * 1.15; x *= 1.9; y *= 0.9 + 0.2 * tx; const ring = 0.012 * Math.sin(Math.hypot(x, z) * 38); p.setXYZ(i, x, y + ring, z); }
  geo.computeVertexNormals();
  const tex = canvasTex(256, 256, (c, w, h) => { c.fillStyle = "#1a1f2e"; c.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(${90 + (i % 5) * 14},${95 + (i % 3) * 18},${120},.${25 + (i % 5) * 6})`; c.lineWidth = 1.2; c.beginPath(); c.arc(w * 0.1, h / 2, 12 + i * 5, -1.1, 1.1); c.stroke(); } }, [1, 1]);
  const mat = new THREE.MeshStandardMaterial({color: 0xffffff, map: tex, bumpMap: tex, bumpScale: 1.2, roughness: 0.38, metalness: 0.05});
  const N = 3600, im = new THREE.InstancedMesh(geo, mat, N), d = new THREE.Object3D(), r = rng(1234), c = new THREE.Color(), pos = [];
  const clusters = []; for (let k = 0; k < 14; k++) { const a = r() * 6.283; const rr = R + 0.6 + r() * 1.6; clusters.push([Math.cos(a) * rr, Math.sin(a) * rr, 1.4 + r() * 2.4, 0.6 + r() * 0.5]); }
  [2.66, 3.12, 3.38, 3.64].forEach((a) => { const rr = shoreRadius(a) + 0.1; clusters.push([Math.cos(a) * rr, Math.sin(a) * rr, 1.3, 0.9]); });
  for (let i = 0; i < N; i++) { const cl_ = clusters[i % clusters.length]; let x, z; for (let tr = 0; tr < 12; tr++) { const a = r() * 6.283, rad = Math.sqrt(r()) * cl_[2]; x = cl_[0] + Math.cos(a) * rad; z = cl_[1] + Math.sin(a) * rad; if (height(x, z) > BRINE_Y + 0.12) break; }
    const y = height(x, z); const s = (0.15 + r() * 0.1) * cl_[3] * 1.1; d.position.set(x, y + 0.04 + r() * 0.1, z); d.rotation.set((r() - 0.5) * 0.9, r() * 6.283, (r() - 0.5) * 0.9); d.scale.setScalar(s); d.updateMatrix(); im.setMatrixAt(i, d.matrix); pos.push([x, y, z]);
    const v = 0.65 + r() * 0.5; c.setRGB(v * 0.9, v * 0.95, v * 1.1); im.setColorAt(i, c); }
  im.castShadow = true; im.receiveShadow = true; im.userData.clusters = clusters; return im;
}
// Tubos de gusano y manchas de bacterias blanquecinas (detalle de borde)
export function buildMats() {
  const geo = new THREE.CircleGeometry(1, 20); geo.rotateX(-Math.PI / 2); const N = 70, im = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({color: 0xd8d4c6, roughness: 0.9, transparent: true, opacity: 0.22}), N); const r = rng(55), d = new THREE.Object3D();
  for (let i = 0; i < N; i++) { const a = r() * 6.283, rr = R + 0.2 + r() * 3.0; const x = Math.cos(a) * rr, z = Math.sin(a) * rr; d.position.set(x, height(x, z) + 0.03, z); d.scale.set(0.3 + r() * 0.9, 1, 0.3 + r() * 0.9); d.rotation.y = r() * 6; d.updateMatrix(); im.setMatrixAt(i, d.matrix); } im.receiveShadow = true; return im; }
