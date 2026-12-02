import {THREE, V, sm} from "./common.js";
const M = (c, r = 0.6, m = 0.1) => new THREE.MeshStandardMaterial({color: c, roughness: r, metalness: m});
export function buildShip() {
  const g = new THREE.Group();
  const sh = new THREE.Shape(); sh.moveTo(-19, -2.8); sh.lineTo(-19, 3.4); sh.lineTo(9, 3.4); sh.lineTo(19.5, 4.6); sh.lineTo(22, 2.4); sh.lineTo(15, -2.8); sh.closePath();
  const hg = new THREE.ExtrudeGeometry(sh, {depth: 9, bevelEnabled: false, steps: 1}); hg.translate(0, 0, -4.5);
  const p = hg.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i); const taper = 1 - 0.88 * sm(4, 22, x); const keel = 0.5 + 0.5 * sm(-2.8, 2.0, y); p.setZ(i, z * taper * keel); } hg.computeVertexNormals();
  const hull = new THREE.Mesh(hg, M(0x1d3252, 0.55, 0.2)); hull.castShadow = hull.receiveShadow = true; g.add(hull);
  const stripe = new THREE.Mesh(new THREE.BoxGeometry(38, 0.45, 9.05), M(0xc9482c, 0.6, 0.1)); stripe.position.set(0, 0.05, 0); stripe.scale.z = 1; // franja
  const add = (w, h, d, m, x, y, z) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; g.add(o); return o; };
  const white = M(0xeceff2, 0.6, 0.05), glass = M(0x15222c, 0.1, 0.7), grey = M(0x808890, 0.5, 0.5);
  add(11, 3.2, 7.4, white, 4, 5.0, 0); add(8, 2.6, 6.6, white, 5.5, 7.9, 0); add(5, 2.0, 7, white, 6.6, 10.2, 0);
  for (let i = 0; i < 8; i++) add(0.1, 0.5, 6.7, glass, -0.9 + i * 1.3 - 0.0, 5.3, 0).scale.set(0.2, 1, 1.0 + 0.0);
  add(0.1, 0.9, 7.1, glass, 9.2, 10.4, 0); add(5.1, 0.9, 0.1, glass, 6.6, 10.4, 3.52); add(5.1, 0.9, 0.1, glass, 6.6, 10.4, -3.52);
  add(0.3, 6, 0.3, grey, 6, 14, 0); add(0.12, 0.12, 5, grey, 6, 14.8, 0); add(2.2, 1.6, 2.2, M(0xc9482c, 0.5, 0.1), 0.5, 8.0, 0);
  // cubierta de popa con pórtico en A
  add(14, 0.25, 8.4, M(0x3a4a5a, 0.8, 0.1), -12, 3.52, 0);
  for (const sz of [-1, 1]) add(0.35, 7.5, 0.35, M(0xc9a52c, 0.6, 0.2), -18.3, 7.0, sz * 3.2);
  add(0.4, 0.4, 6.8, M(0xc9a52c, 0.6, 0.2), -18.3, 10.8, 0);
  add(2.6, 2.3, 2.6, M(0xe9ecee, 0.6, 0.05), -10, 4.8, 2.2); add(3.0, 2.0, 2.4, M(0xc9482c, 0.7, 0.1), -9, 4.6, -2.4);
  g.userData.tetherAnchor = V(-18.3, 10.6, 0);
  return g;
}
