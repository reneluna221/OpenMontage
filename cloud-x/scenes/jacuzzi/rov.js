import {THREE, V, lightCone, cl, lerp} from "./common.js";
const M = (c, r = 0.5, m = 0.2, extra = {}) => new THREE.MeshStandardMaterial({color: c, roughness: r, metalness: m, ...extra});
export function buildROV() {
  const g = new THREE.Group(), body = new THREE.Group(); g.add(body);
  const frameM = M(0x9aa3a8, 0.4, 0.75), foamM = M(0xf0a02e, 0.7, 0.05), darkM = M(0x23282c, 0.6, 0.4), glassM = M(0x0a1519, 0.08, 0.1, {transparent: true, opacity: 0.85});
  const box = (w, h, d, m, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = true; body.add(o); return o; };
  const tube = (a, b, r = 0.045, m = frameM) => { const d = b.clone().sub(a), o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, d.length(), 8), m); o.position.copy(a.clone().add(b).multiplyScalar(0.5)); o.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); o.castShadow = true; body.add(o); };
  // chasis (largo en +Z: el frente del vehículo mira a +Z)
  const L = 1.7, W = 1.05, H0 = -0.55, H1 = 0.5;
  for (const sx of [-1, 1]) for (const y of [H0, H1]) tube(V(sx * W, y, -L), V(sx * W, y, L)); 
  for (const sz of [-1, 1]) for (const y of [H0, H1]) tube(V(-W, y, sz * L), V(W, y, sz * L));
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) tube(V(sx * W, H0, sz * L), V(sx * W, H1, sz * L));
  tube(V(-W, H0, 0), V(W, H0, 0)); tube(V(-W, H1, 0), V(W, H1, 0));
  // flotabilidad (espuma), batea, núcleo electrónico
  box(2.0, 0.55, 2.9, foamM, 0, 0.78, -0.1); box(1.5, 0.12, 2.2, M(0xd9a53a, 0.7, 0.05), 0, 1.1, -0.1);
  box(1.35, 0.55, 1.1, darkM, 0, -0.2, -0.6); box(1.1, 0.4, 0.9, M(0x2f3a40, 0.5, 0.5), 0, -0.2, 0.55);
  for (const sx of [-1, 1]) box(0.5, 0.35, 0.8, M(0x55616a, 0.4, 0.6), sx * 0.55, -0.42, 0.4);
  // cesta de muestras y pata de apoyo
  for (let i = 0; i < 5; i++) tube(V(-0.75 + i * 0.375, -0.7, 0.95), V(-0.75 + i * 0.375, -0.7, 1.7), 0.02, M(0x6a747a, 0.5, 0.7));
  tube(V(-0.75, -0.7, 0.95), V(0.75, -0.7, 0.95), 0.025, M(0x6a747a, 0.5, 0.7)); tube(V(-0.75, -0.7, 1.7), V(0.75, -0.7, 1.7), 0.025, M(0x6a747a, 0.5, 0.7));
  // propulsores: [x,y,z, eje]
  const props = []; const th = (x, y, z, axis) => { const s = new THREE.Group(); const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.38, 20, 1, true), M(0x1d2225, 0.6, 0.3, {side: THREE.DoubleSide})); s.add(sh); const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.42, 10), M(0x666f75, 0.4, 0.8)); s.add(hub);
    const pr = new THREE.Group(); for (let k = 0; k < 4; k++) { const bl = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.012, 0.075), M(0x3a4045, 0.5, 0.3)); bl.position.x = 0.17; const gp = new THREE.Group(); gp.rotation.y = k * Math.PI / 2; gp.add(bl); bl.rotation.x = 0.4; pr.add(gp); } s.add(pr);
    if (axis === "z") s.rotation.x = Math.PI / 2; if (axis === "x") s.rotation.z = Math.PI / 2; s.position.set(x, y, z); body.add(s); props.push(pr); };
  for (const sx of [-1, 1]) { th(sx * 0.92, 0.5, 1.5, "y"); th(sx * 0.92, 0.5, -1.5, "y"); th(sx * 1.12, -0.2, -1.1, "z"); }
  // brazo manipulador (2 articulaciones + pinza)
  const arm = new THREE.Group(); arm.position.set(0.8, -0.35, 1.25); body.add(arm);
  const seg = (len, r) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 10), M(0xd9d2c0, 0.5, 0.35)); o.rotation.x = Math.PI / 2; o.position.z = len / 2; o.castShadow = true; return o; };
  const s1 = new THREE.Group(); s1.add(seg(0.9, 0.07)); arm.add(s1); const s2 = new THREE.Group(); s2.position.z = 0.9; s1.add(s2); s2.add(seg(0.8, 0.055)); const wr = new THREE.Group(); wr.position.z = 0.8; s2.add(wr);
  const claws = []; for (const sx of [-1, 1]) { const c = new THREE.Mesh(new THREE.BoxGeometry(0.035, 0.03, 0.28), M(0x333a3e, 0.4, 0.7)); c.position.set(sx * 0.05, 0, 0.14); wr.add(c); claws.push(c); }
  // domo de cámara (pan/tilt) y sensores
  const cam = new THREE.Group(); cam.position.set(0, 0.35, 1.45); body.add(cam); const dome = new THREE.Mesh(new THREE.SphereGeometry(0.2, 18, 12), glassM); cam.add(dome); const lens = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.22, 12), M(0x111, 0.2, 0.5)); lens.rotation.x = Math.PI / 2; lens.position.z = 0.15; cam.add(lens);
  box(0.22, 0.3, 0.22, darkM, 0, 0.2, 1.4);
  // luces: 4 lámparas con disco emisivo, SpotLight y cono volumétrico
  const lamps = []; const lampDefs = [[-0.75, 0.62, 1.7], [0.75, 0.62, 1.7], [-0.4, 0.62, 1.78], [0.4, 0.62, 1.78]];
  lampDefs.forEach(([x, y, z], i) => { const hs = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.2, 0.28, 16), M(0x3b4348, 0.4, 0.6)); hs.rotation.x = Math.PI / 2; hs.position.set(x, y, z - 0.04); body.add(hs);
    const em = new THREE.MeshBasicMaterial({color: 0x30363a}); const disc = new THREE.Mesh(new THREE.CircleGeometry(0.15, 18), em); disc.position.set(x, y, z + 0.11); body.add(disc);
    const sp = new THREE.SpotLight(0xdff2ff, 0, 300, i < 2 ? 0.85 : 0.5, 0.8, 1.6); sp.position.set(x, y, z + 0.1); const tg = new THREE.Object3D(); tg.position.set(x, y - 0.18 * (i < 2 ? 1 : 0.6), z + 12); body.add(sp, tg); sp.target = tg;
    const cone = lightCone(i < 2 ? 46 : 34, i < 2 ? 0.52 : 0.36, 0xcfe9ff, 0); cone.position.set(x, y, z + 0.12); cone.lookAt; cone.rotation.x = 0.08; body.add(cone); lamps.push({sp, em, cone, i}); });
  // LEDs de estado
  const leds = []; for (let i = 0; i < 3; i++) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.035, 8, 6), new THREE.MeshBasicMaterial({color: [0xff3b30, 0x3bff7a, 0xffb84a][i]})); l.position.set(-0.35 + i * 0.35, 0.28, 1.06); body.add(l); leds.push(l); }
  // punto de amarre del cable
  const eye = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.03, 8, 14), frameM); eye.position.set(0, 1.12, -0.1); eye.rotation.x = Math.PI / 2; body.add(eye);
  g.userData = {body, props, arm: {s1, s2, wr, claws}, cam, lamps, leds, eye};
  g.update = (t, o) => { // o: {lights 0..1, thr 0..1, armPose, camPan}
    const th = 0.2 + 28 * (o.thr ?? 0.4); props.forEach((p, i) => { p.rotation.y = (i % 2 ? -1 : 1) * t * th; });
    lamps.forEach((l) => { const I = o.lights; l.sp.intensity = I * 1800 * (l.i < 2 ? 1 : 0.5); l.cone.material.uniforms.uI.value = I * (l.i < 2 ? 1.0 : 0.6); l.cone.material.uniforms.uT.value = t; l.em.color.setRGB(0.19 + I * 1.6, 0.21 + I * 1.55, 0.22 + I * 1.4); });
    leds.forEach((l, i) => { const on = 0.35 + 0.65 * (Math.sin(t * (3 + i) + i * 2) > 0.2 ? 1 : 0); l.material.color.setRGB(...[[1, 0.2, 0.15], [0.2, 1, 0.45], [1, 0.7, 0.3]][i]).multiplyScalar(on); });
    const a = o.arm ?? 0; s1.rotation.x = 0.55 + 0.25 * Math.sin(t * 0.6) * a - 0.15; s2.rotation.x = -0.9 + 0.3 * Math.sin(t * 0.8 + 1) * a; wr.rotation.z = Math.sin(t * 0.5) * 0.4 * a; claws.forEach((c, i) => c.position.x = (i ? 1 : -1) * (0.05 + 0.04 * (0.5 + 0.5 * Math.sin(t * 1.1)) * a));
    cam.rotation.y = (o.camPan ?? 0) + Math.sin(t * 0.4) * 0.15; cam.rotation.x = 0.15 + Math.sin(t * 0.3) * 0.08; };
  return g;
}
