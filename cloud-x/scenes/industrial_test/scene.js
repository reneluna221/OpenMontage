// Archivo Nexo · Cloud X · Prueba industrial (Three.js 0.170, render determinista por fotograma: renderAt(t))
import * as THREE from "three";
import {RoomEnvironment} from "three/addons/environments/RoomEnvironment.js";
import {RoundedBoxGeometry} from "three/addons/geometries/RoundedBoxGeometry.js";
import {EffectComposer} from "three/addons/postprocessing/EffectComposer.js";
import {RenderPass} from "three/addons/postprocessing/RenderPass.js";
import {UnrealBloomPass} from "three/addons/postprocessing/UnrealBloomPass.js";
import {BokehPass} from "three/addons/postprocessing/BokehPass.js";
import {OutputPass} from "three/addons/postprocessing/OutputPass.js";

const TL = await (await fetch("/scenes/industrial_test/timeline.json")).json();
const E = TL.events, W = TL.width, H = TL.height;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, p) => a + (b - a) * p;
const sm = (a, b, t) => { const p = cl((t - a) / (b - a)); return p * p * (3 - 2 * p); };
const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const V = (x, y, z) => new THREE.Vector3(x, y, z);

const renderer = new THREE.WebGLRenderer({antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance"});
renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05; document.body.insertBefore(renderer.domElement, document.getElementById("ov"));
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x0b1016); scene.fog = new THREE.FogExp2(0x0e151c, 0.032);
const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.32;
const cam = new THREE.PerspectiveCamera(36, W / H, 0.05, 80);

/* ---------- texturas procedurales (deterministas) ---------- */
function canvasTex(w, h, draw, rep = [1, 1], srgb = true) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); t.anisotropy = 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; }
const noise = (ctx, w, h, base, v, n, seed) => { const r = rng(seed); ctx.fillStyle = base; ctx.fillRect(0, 0, w, h); for (let i = 0; i < n; i++) { const g = Math.floor(128 + (r() - 0.5) * v); ctx.fillStyle = `rgba(${g},${g},${g},${0.05 + r() * 0.1})`; ctx.beginPath(); ctx.arc(r() * w, r() * h, 2 + r() * 40, 0, 6.283); ctx.fill(); } };
const floorTex = canvasTex(1024, 1024, (c, w, h) => { noise(c, w, h, "#4a5057", 90, 900, 3); const r = rng(9); c.strokeStyle = "rgba(20,24,28,.35)"; for (let i = 0; i < 40; i++) { c.lineWidth = 1 + r() * 2; c.beginPath(); c.moveTo(r() * w, r() * h); c.lineTo(r() * w, r() * h); c.stroke(); } c.strokeStyle = "rgba(15,18,22,.8)"; c.lineWidth = 3; c.strokeRect(0, 0, w, h); }, [10, 8]);
const floorRough = canvasTex(512, 512, (c, w, h) => noise(c, w, h, "#9a9a9a", 120, 500, 5), [10, 8], false);
const beltTex = canvasTex(256, 256, (c, w, h) => { c.fillStyle = "#15181b"; c.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? "#1c2024" : "#101316"; c.fillRect(0, i * 16, w, 16); } c.fillStyle = "rgba(255,255,255,.04)"; for (let i = 0; i < 16; i++) c.fillRect(0, i * 16, w, 2); }, [1, 12]);
const wallTex = canvasTex(1024, 512, (c, w, h) => { c.fillStyle = "#222c36"; c.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? "#26313c" : "#1f2831"; c.fillRect(i * 64, 0, 64, h); } c.fillStyle = "rgba(255,255,255,.05)"; for (let i = 0; i < 16; i++) c.fillRect(i * 64, 0, 3, h); c.fillStyle = "#c8962a"; c.fillRect(0, h - 60, w, 14); }, [3, 1]);
const mat = (o) => new THREE.MeshStandardMaterial(o);
const M = {
  floor: mat({map: floorTex, roughnessMap: floorRough, roughness: 0.78, metalness: 0.1, color: 0xffffff}),
  wall: mat({map: wallTex, roughness: 0.8, metalness: 0.2}), steel: mat({color: 0x8c949b, metalness: 0.75, roughness: 0.42}), dark: mat({color: 0x1d2227, metalness: 0.5, roughness: 0.55}),
  orange: mat({color: 0xe4641f, metalness: 0.5, roughness: 0.36}), belt: mat({map: beltTex, roughness: 0.85, metalness: 0.05}), yellow: mat({color: 0xe0a91c, roughness: 0.6, metalness: 0.2}),
  lamp: mat({color: 0x111111, emissive: 0xfff0cf, emissiveIntensity: 4.2}), carton: mat({color: 0xb98a55, roughness: 0.9}), pin: mat({color: 0xd6dbe0, metalness: 1, roughness: 0.2}),
  housing: mat({color: 0xe4641f, metalness: 0.55, roughness: 0.34}), green: mat({color: 0x113311, emissive: 0x20ff6a, emissiveIntensity: 0}), door: mat({color: 0x222222, emissive: 0xfff1d2, emissiveIntensity: 4.2}),
};
const add = (g, parent = scene) => { parent.add(g); return g; };
const box = (w, h, d, m, x = 0, y = 0, z = 0, parent = scene, shadow = true) => { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); o.castShadow = shadow; o.receiveShadow = true; parent.add(o); return o; };
const cyl = (r, h, m, x = 0, y = 0, z = 0, parent = scene, rot = null, seg = 28) => { const o = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, seg), m); o.position.set(x, y, z); if (rot) o.rotation.set(...rot); o.castShadow = true; o.receiveShadow = true; parent.add(o); return o; };

/* ---------- nave: suelo, muros, estructura, lámparas, puerta ---------- */
const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), M.floor); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
const back = new THREE.Mesh(new THREE.PlaneGeometry(40, 8), M.wall); back.position.set(0, 4, -6.2); scene.add(back);
const left = new THREE.Mesh(new THREE.PlaneGeometry(30, 8), M.wall); left.rotation.y = Math.PI / 2; left.position.set(-7.5, 4, 0); scene.add(left);
const front = new THREE.Mesh(new THREE.PlaneGeometry(40, 8), M.wall); front.rotation.y = Math.PI; front.position.set(0, 4, 6.4); scene.add(front);
const ceil = new THREE.Mesh(new THREE.PlaneGeometry(40, 30), M.dark); ceil.rotation.x = Math.PI / 2; ceil.position.y = 5.6; scene.add(ceil);
for (let x = -6.5; x <= 8; x += 2.5) { box(0.14, 0.3, 12.5, M.dark, x, 5.3, 0, scene, false); for (const z of [-4.2, 0, 4.2]) { const lamp = box(1.4, 0.06, 0.34, M.lamp, x, 4.45, z, scene, false); cyl(0.012, 0.85, M.dark, x - 0.5, 4.9, z, scene); cyl(0.012, 0.85, M.dark, x + 0.5, 4.9, z, scene); } }
for (const [x, z] of [[-6, -3.4], [-1, -3.4], [4, -3.4], [-6, 3.6], [-1, 3.6], [4, 3.6]]) box(0.4, 5.6, 0.4, M.steel, x, 2.8, z);
for (let x = -5; x <= 7; x += 1.2) { box(0.5, 0.012, 0.09, M.yellow, x, 0.006, -1.75, scene, false); box(0.5, 0.012, 0.09, M.yellow, x, 0.006, 1.75, scene, false); }
// puerta de muelle al fondo de la línea (luz natural)
box(0.3, 5.6, 14, M.wall, 7.9, 2.8, -4.4, scene, false); box(0.3, 5.6, 6.5, M.wall, 7.9, 2.8, 3.8, scene, false); box(0.3, 2.9, 2.6, M.wall, 7.9, 4.1, -0.45 + 0.3, scene, false);
const door = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.7), M.door); door.rotation.y = -Math.PI / 2; door.position.set(8.2, 1.35, -0.4); scene.add(door);
const doorLight = new THREE.PointLight(0xffe8c0, 26, 12, 1.6); doorLight.position.set(7.0, 1.7, -0.3); scene.add(doorLight);
for (let i = 0; i < 6; i++) box(0.012, 0.012, 2.6, M.yellow, 7.78, 0.02, -0.4, scene, false);
// cables y tuberías
for (const [z, y] of [[-5.2, 3.6], [-5.5, 3.2]]) cyl(0.07, 16, M.steel, 0, y, z, scene, [0, 0, Math.PI / 2]);
/* ---------- transportador principal y lateral ---------- */
const BELT_Y = 0.9, BELT_V = 1.4;
box(12.2, 0.1, 0.78, M.steel, 1.5, 0.84, 0); box(12.2, 0.12, 0.05, M.dark, 1.5, 0.9, 0.36); box(12.2, 0.12, 0.05, M.dark, 1.5, 0.9, -0.36);
const belt = new THREE.Mesh(new THREE.PlaneGeometry(12.1, 0.64), M.belt); belt.rotation.x = -Math.PI / 2; belt.position.set(1.5, BELT_Y + 0.001, 0); belt.receiveShadow = true; scene.add(belt); belt.material.map.repeat.set(36, 1); belt.material.map.rotation = Math.PI / 2;
for (let x = -4.4; x <= 7.4; x += 1.3) { box(0.07, 0.8, 0.07, M.steel, x, 0.4, 0.33); box(0.07, 0.8, 0.07, M.steel, x, 0.4, -0.33); box(0.06, 0.06, 0.7, M.dark, x, 0.25, 0); }
// mesa de alimentación (bandeja de pines)
box(0.55, 0.06, 0.5, M.steel, -2.1, 0.88, -0.95); for (const [dx, dz] of [[-.24, -.2], [.24, -.2], [-.24, .2], [.24, .2]]) box(0.05, 0.85, 0.05, M.dark, -2.1 + dx, 0.43, -0.95 + dz);
box(0.46, 0.025, 0.4, M.dark, -2.1, 0.925, -0.95);
const tray = []; for (let i = 0; i < 6; i++) { const p = pinMesh(); p.position.set(-2.28 + (i % 3) * 0.12 + 0.0, 0.925 + 0.0125 + 0.05, -1.05 + Math.floor(i / 3) * 0.2); scene.add(p); tray.push(p); }
function pinMesh() { const g = new THREE.Group(); const sh = cyl(0.03, 0.1, M.pin, 0, -0.065, 0, g); const fl = cyl(0.05, 0.015, M.pin, 0, -0.0075, 0, g); const tip = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.022, 0.012, 24), M.pin); tip.position.set(0, -0.121, 0); g.add(tip); const top = cyl(0.026, 0.004, M.dark, 0, 0.0005, 0, g); return g; }
// pallet + pieza
function makePallet() { const g = new THREE.Group(); box(0.52, 0.035, 0.42, M.dark, 0, 0.0175, 0, g); box(0.52, 0.006, 0.05, M.yellow, 0, 0.037, 0.19, g, false); box(0.52, 0.006, 0.05, M.yellow, 0, 0.037, -0.19, g, false); for (const [dx, dz] of [[-.22, -.16], [.22, -.16], [-.22, .16], [.22, .16]]) cyl(0.012, 0.03, M.steel, dx, 0.05, dz, g); return g; }
const HOUSING_TOP = 0.2, HOUSING_H = 0.18;
function makeHousing() { const g = new THREE.Group(); const b = new THREE.Mesh(new RoundedBoxGeometry(0.3, HOUSING_H, 0.22, 4, 0.018), M.housing); b.castShadow = true; b.receiveShadow = true; b.position.y = HOUSING_H / 2; g.add(b); const ring = new THREE.Mesh(new THREE.RingGeometry(0.034, 0.05, 40), M.steel); ring.rotation.x = -Math.PI / 2; ring.position.y = HOUSING_H + 0.0008; g.add(ring); const hole = new THREE.Mesh(new THREE.CircleGeometry(0.034, 40), mat({color: 0x000000, roughness: 1})); hole.rotation.x = -Math.PI / 2; hole.position.y = HOUSING_H + 0.001; g.add(hole); for (const [dx, dz] of [[-.115, -.07], [.115, -.07], [-.115, .07], [.115, .07]]) cyl(0.011, 0.006, M.steel, dx, HOUSING_H + 0.002, dz, g); const led = new THREE.Mesh(new THREE.SphereGeometry(0.01, 12, 12), M.green); led.position.set(0.1, HOUSING_H - 0.02, 0.112); g.add(led); g.userData.led = led; return g; }
const pallet = makePallet(); scene.add(pallet); const housing = makeHousing(); housing.position.y = 0.038; pallet.add(housing);
const pin = pinMesh(); scene.add(pin);
// pallets de relleno (cola aguas arriba + salida) 
const queue = [-2.9, -3.7].map((x) => { const p = makePallet(); p.position.set(x, BELT_Y, 0); const h = makeHousing(); h.position.y = 0.038; h.rotation.y = 0.05 * x; p.add(h); scene.add(p); return p; });
const outbound = [2.0, 4.6].map((x) => { const p = makePallet(); p.userData.x0 = x; const h = makeHousing(); h.position.y = 0.038; p.add(h); h.userData.led.material = M.green.clone(); h.userData.led.material.emissiveIntensity = 3; scene.add(p); return p; });
// tope neumático en A
const stopperA = box(0.04, 0.12, 0.2, M.steel, -0.72, BELT_Y + 0.06, 0.22);
/* ---------- estación B: escáner ---------- */
const SCAN_X = 1.2; box(0.08, 1.2, 0.08, M.steel, SCAN_X, 1.5, 0.56); box(0.08, 1.2, 0.08, M.steel, SCAN_X, 1.5, -0.56); box(0.1, 0.1, 1.28, M.dark, SCAN_X, 2.15, 0); box(0.3, 0.1, 0.5, M.steel, SCAN_X, 2.02, 0);
const laser = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.62), new THREE.MeshBasicMaterial({color: 0x39ff7a, transparent: true, opacity: 0, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false})); laser.rotation.y = Math.PI / 2; laser.position.set(SCAN_X, 1.2, 0); scene.add(laser);
const scanLight = new THREE.PointLight(0x39ff7a, 0, 3, 2); scanLight.position.set(SCAN_X, 1.3, 0); scene.add(scanLight);
/* ---------- robot articulado con IK analítica (2 eslabones + herramienta vertical) ---------- */
function makeRobot(x, z, tint = M.orange, S_Y = 0.95) {
  const root = new THREE.Group(); root.position.set(x, 0, z); scene.add(root);
  box(0.46, 0.5, 0.46, M.dark, 0, 0.25, 0, root); cyl(0.19, 0.12, M.steel, 0, 0.56, 0, root);
  const turret = new THREE.Group(); turret.position.set(0, 0.62, 0); root.add(turret); box(0.3, 0.3, 0.3, tint, 0, 0.16, 0, turret);
  const sh = new THREE.Group(); sh.position.set(0, S_Y - 0.62, 0); turret.add(sh); cyl(0.095, 0.26, M.steel, 0, 0, 0, sh, [Math.PI / 2, 0, 0]);
  const L1 = 0.62, L2 = 0.62; const l1 = new THREE.Group(); sh.add(l1); box(L1, 0.15, 0.17, tint, L1 / 2, 0, 0, l1);
  const el = new THREE.Group(); el.position.set(L1, 0, 0); l1.add(el); cyl(0.082, 0.24, M.steel, 0, 0, 0, el, [Math.PI / 2, 0, 0]); box(L2, 0.12, 0.14, tint, L2 / 2, 0, 0, el);
  const wr = new THREE.Group(); wr.position.set(L2, 0, 0); el.add(wr); cyl(0.065, 0.18, M.steel, 0, 0, 0, wr, [Math.PI / 2, 0, 0]);
  box(0.1, 0.1, 0.12, M.dark, 0.06, 0, 0, wr); cyl(0.035, 0.02, M.steel, 0.12, 0, 0, wr, [0, 0, Math.PI / 2]); box(0.07, 0.06, 0.16, M.dark, 0.16, 0, 0, wr);
  const fA = box(0.12, 0.02, 0.014, M.steel, 0.235, 0, 0.05, wr), fB = box(0.12, 0.02, 0.014, M.steel, 0.235, 0, -0.05, wr);
  const api = {root, TOOL: 0.235, S: V(x, S_Y, z), grip(g) { fA.position.z = 0.049 + g * 0.035; fB.position.z = -(0.049 + g * 0.035); }, aim(T) {
    const W = V(T.x, T.y + 0.235, T.z), dx = W.x - x, dz = W.z - z, r = Math.hypot(dx, dz), dy = W.y - S_Y; let D = Math.hypot(r, dy); D = Math.min(D, L1 + L2 - 0.002);
    turret.rotation.y = -Math.atan2(dz, dx); const a = Math.acos(cl((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1)); const th1 = Math.atan2(dy, r) + a;
    const Er = L1 * Math.cos(th1), Ey = L1 * Math.sin(th1); const th2 = Math.atan2(dy - Ey, Math.min(r, D) - Er); sh.rotation.z = th1; el.rotation.z = th2 - th1; wr.rotation.z = -Math.PI / 2 - th2; }};
  return api;
}
const robotA = makeRobot(-1.45, -0.62), robotC = makeRobot(3.7, -0.62, M.orange);
const robotD = makeRobot(-4.4, -2.6, mat({color: 0x2f7fb3, metalness: .5, roughness: .38})), robotE = makeRobot(6.0, 2.5, mat({color: 0x2f7fb3, metalness: .5, roughness: .38}));
box(0.5, 0.5, 0.5, M.dark, -4.4, 0.25, -2.6); 
/* ---------- recorrido de las piezas ---------- */
const track = []; { let x = -1.0, dt = 1 / 240; for (let t = 0; t <= 14; t += dt) { track.push([t, x]); const v = BELT_V * sm(E.pallet_go, E.pallet_go + 0.5, t) * (1 - sm(9.0, 9.35, t)) + BELT_V * sm(10.55, 11.0, t) * 0; x += v * dt; } const xe = track[track.length - 1][1]; /* corrige para detener en C */ const k = (3.05 - (-1.0)) / (xe - (-1.0)); for (const p of track) p[1] = -1.0 + (p[1] + 1.0) * k; }
const palletX = (t) => { if (t <= E.pallet_go) return -1.0; const i = Math.min(track.length - 1, Math.floor(t * 240)); return track[i][1]; };
// pallet vuelve a salir tras el soltado de C
const palletOutX = (t) => 3.05 + BELT_V * sm(10.7, 11.2, t) * (t - 10.7);
const lastPalletX = (t) => (t < 10.7 ? palletX(t) : palletOutX(t));
// carton en la línea (aguas abajo de C)
const CARTON_X = 4.15; const cartonG = new THREE.Group(); scene.add(cartonG); const cw = 0.46, cd = 0.34, ch = 0.26;
box(cw, 0.012, cd, M.carton, 0, 0.006, 0, cartonG); box(cw, ch, 0.012, M.carton, 0, ch / 2, cd / 2, cartonG); box(cw, ch, 0.012, M.carton, 0, ch / 2, -cd / 2, cartonG); box(0.012, ch, cd, M.carton, cw / 2, ch / 2, 0, cartonG); box(0.012, ch, cd, M.carton, -cw / 2, ch / 2, 0, cartonG);
const flapA = new THREE.Group(); flapA.position.set(0, ch, cd / 2); box(cw, 0.008, cd / 2, M.carton, 0, 0, -cd / 4, flapA); cartonG.add(flapA); const flapB = new THREE.Group(); flapB.position.set(0, ch, -cd / 2); box(cw, 0.008, cd / 2, M.carton, 0, 0, cd / 4, flapB); cartonG.add(flapB);
const tape = box(0.06, 0.003, cd * 0.98, mat({color: 0xd9cfa8, roughness: .4}), 0, ch + 0.007, 0, cartonG, false); tape.visible = false;
const cartonX = (t) => CARTON_X + 1.4 * sm(E.carton_go, E.carton_go + 0.55, t) * (t - E.carton_go);
/* ---------- luces clave ---------- */
scene.add(new THREE.HemisphereLight(0x8aa0b8, 0x22252a, 0.62));
const keyA = new THREE.SpotLight(0xfff0d8, 95, 14, 0.5, 0.55, 1.6); keyA.position.set(-0.3, 4.2, 1.8); keyA.target.position.set(-1.1, 1.0, -0.2); keyA.castShadow = true; keyA.shadow.mapSize.set(2048, 2048); keyA.shadow.bias = -0.0004; scene.add(keyA, keyA.target);
const keyC = new THREE.SpotLight(0xfff0d8, 80, 14, 0.5, 0.55, 1.6); keyC.position.set(3.4, 4.2, 1.8); keyC.target.position.set(3.6, 1.0, -0.2); keyC.castShadow = true; keyC.shadow.mapSize.set(1024, 1024); keyC.shadow.bias = -0.0004; scene.add(keyC, keyC.target);
for (let x = -3.5; x <= 7; x += 2.5) { const pl = new THREE.PointLight(0xffe2b8, 5, 7.5, 1.7); pl.position.set(x, 3.6, 0.2); scene.add(pl); }
const rim = new THREE.PointLight(0x6aa8ff, 14, 8, 2); rim.position.set(-2.4, 2.4, -2.4); scene.add(rim);
const flash = new THREE.PointLight(0xffd9a0, 0, 2.2, 2); scene.add(flash);
const warm = new THREE.PointLight(0xffb06a, 2, 7, 2); warm.position.set(1.5, 1.6, 1.0); scene.add(warm);
/* ---------- partículas: polvo en el aire y chispas de contacto ---------- */
const dustN = 500, dustP = new Float32Array(dustN * 3), dr = rng(21); for (let i = 0; i < dustN; i++) { dustP[i * 3] = -5 + dr() * 13; dustP[i * 3 + 1] = 0.3 + dr() * 3.8; dustP[i * 3 + 2] = -3 + dr() * 6; }
const dustG = new THREE.BufferGeometry(); dustG.setAttribute("position", new THREE.BufferAttribute(new Float32Array(dustP), 3)); const dust = new THREE.Points(dustG, new THREE.PointsMaterial({color: 0xffe7c0, size: 0.012, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending})); scene.add(dust);
const spN = 40, spG = new THREE.BufferGeometry(); spG.setAttribute("position", new THREE.BufferAttribute(new Float32Array(spN * 3), 3)); const sparks = new THREE.Points(spG, new THREE.PointsMaterial({color: 0xffc46a, size: 0.016, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending})); scene.add(sparks); const sv = []; { const r = rng(77); for (let i = 0; i < spN; i++) { const a = r() * 6.283, s = 0.3 + r() * 0.9; sv.push([Math.cos(a) * s, 0.2 + r() * 0.8, Math.sin(a) * s]); } }
const ringM = new THREE.Mesh(new THREE.RingGeometry(0.045, 0.052, 48), new THREE.MeshBasicMaterial({color: 0xffd28a, transparent: true, opacity: 0, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false})); ringM.rotation.x = -Math.PI / 2; scene.add(ringM);
/* ---------- trayectorias de los robots ---------- */
const JIG = V(-1.0 - 0.0, BELT_Y + 0.038 + HOUSING_TOP - 0.02, 0); // centro del orificio (altura de la cara superior)
const topY = BELT_Y + 0.038 + HOUSING_H; const SEAT = topY + 0.015, HOVER = SEAT + 0.19;
const wpA = [[0.0, V(-2.12, 1.12, -0.88)], [1.0, V(-1.75, 1.5, -0.5)], [2.0, V(-1.12, 1.55, -0.08)], [2.8, V(-1.0, HOVER + 0.05, 0.0)], [3.8, V(-1.0, HOVER, 0.0)], [4.6, V(-1.0, SEAT + 0.12, 0.0)], [E.contact, V(-1.0, SEAT, 0.0)], [E.release_open + 0.5, V(-1.0, SEAT + 0.01, 0.0)], [6.3, V(-1.0, HOVER + 0.25, 0.0)], [7.3, V(-1.6, 1.4, -0.7)], [8.2, V(-2.12, 1.15, -0.88)], [13, V(-2.12, 1.15, -0.88)]];
function pathAt(w, t) { if (t <= w[0][0]) return w[0][1].clone(); for (let i = 0; i < w.length - 1; i++) { const [a, pa] = w[i], [b, pb] = w[i + 1]; if (t <= b) return pa.clone().lerp(pb, sm(a, b, t)); } return w[w.length - 1][1].clone(); }
const wpC = [[0.0, V(3.2, 1.6, -0.5)], [8.6, V(3.2, 1.6, -0.5)], [9.3, V(3.05, 1.3, 0.0)], [9.55, V(3.05, BELT_Y + 0.038 + HOUSING_H + 0.06, 0.0)], [9.95, V(3.05, 1.5, 0.0)], [10.3, V(CARTON_X, 1.5, 0.0)], [10.55, V(CARTON_X, 1.22, 0.0)], [10.9, V(CARTON_X, 1.6, 0.0)], [11.8, V(3.2, 1.6, -0.5)], [13, V(3.2, 1.6, -0.5)]];
function loopWp(t, base, amp, ph) { return V(base.x + amp * Math.sin(t * 0.9 + ph), base.y + 0.25 * Math.sin(t * 1.3 + ph * 2), base.z + amp * Math.cos(t * 0.7 + ph)); }
const GRIP_A = (t) => (t < E.release_open ? 0 : sm(E.release_open, E.release_open + 0.3, t)) * 1;
/* ---------- cámara cinematográfica ---------- */
const SH1 = [[0, V(-2.9, 1.5, 3.0), V(-1.55, 1.15, -0.3), 40], [3.8, V(-2.1, 1.48, 2.1), V(-1.2, 1.2, -0.15), 36]];
function orbit(target, az, el, dist) { return V(target.x + dist * Math.sin(az) * Math.cos(el), target.y + dist * Math.sin(el), target.z + dist * Math.cos(az) * Math.cos(el)); }
const WORLD = [[9.6, V(-1.4, 2.1, 2.0), V(3.0, 0.95, 0), 40], [11.4, V(-2.7, 2.4, 1.7), V(3.8, 0.95, 0), 42], [13.01, V(-3.5, 2.7, 1.5), V(4.6, 0.95, 0), 44]];
function worldCam(t) { let a = WORLD[0]; if (t <= a[0]) return [a[1].clone(), a[2].clone(), a[3]]; for (let i = 0; i < WORLD.length - 1; i++) { const b = WORLD[i + 1]; if (t <= b[0]) { const p = sm(WORLD[i][0], b[0], t); return [WORLD[i][1].clone().lerp(b[1], p), WORLD[i][2].clone().lerp(b[2], p), lerp(WORLD[i][3], b[3], p)]; } } const z = WORLD[WORLD.length - 1]; return [z[1].clone(), z[2].clone(), z[3]]; }
let bokeh = null;
function cameraAt(t) {
  let pos, look, fov;
  if (t < TL.cuts.macro_in) { const p = sm(0, TL.cuts.macro_in, t); [pos, look, fov] = [SH1[0][1].clone().lerp(SH1[1][1], p), SH1[0][2].clone().lerp(SH1[1][2], p), lerp(SH1[0][3], SH1[1][3], p)]; }
  else {
    const px = lastPalletX(t); const follow = sm(5.7, 6.4, t);                 // el macro termina siguiendo a la pieza
    const tgt0 = V(-1.0, topY + 0.01, 0.0), tgtF = V(px, topY - 0.02, 0.0); const tgt = tgt0.clone().lerp(tgtF, follow);
    const mp = sm(TL.cuts.macro_in, 6.0, t); const az = lerp(0.35, 1.15, mp) + 0.8 * sm(6.0, 8.6, t); const el = lerp(0.42, 0.28, mp) + 0.12 * sm(6.4, 8.6, t); const dist = lerp(0.98, 0.72, mp) + 0.9 * sm(6.2, 8.8, t);
    const fpos = orbit(tgt, az, el, dist); const w = worldCam(t); const s = sm(8.3, 10.2, t);
    pos = fpos.lerp(w[0], s); look = tgt.lerp(w[1], s); fov = lerp(lerp(38, 40, sm(6.0, 8.8, t)), w[2], s);
  }
  const sway = (TL.cuts.macro_in <= t && t < 6.4) ? 0.0012 : 0.0025; pos.x += sway * Math.sin(t * 2.1); pos.y += sway * Math.sin(t * 1.7 + 1); look.y += sway * Math.sin(t * 1.3);
  cam.position.copy(pos); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(look); return pos.distanceTo(look);
}
/* ---------- postproceso: bloom + profundidad de campo en el macro ---------- */
const composer = new EffectComposer(renderer, new THREE.WebGLRenderTarget(W, H, {type: THREE.HalfFloatType, samples: 4})); composer.setSize(W, H); composer.setPixelRatio(1);
composer.addPass(new RenderPass(scene, cam)); const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.3, 0.6, 0.93); composer.addPass(bloom);
bokeh = new BokehPass(scene, cam, {focus: 1, aperture: 0.0, maxblur: 0.01}); bokeh.enabled = false; composer.addPass(bokeh); composer.addPass(new OutputPass());
/* ---------- actualización por tiempo ---------- */
const ov = {lab: document.getElementById("lab"), rec: document.getElementById("rec")};
function update(t) {
  // robots
  const Ta = pathAt(wpA, t); if (t > 4.6 && t < E.contact + 0.05) { const k = sm(4.55, 4.75, t) * (1 - sm(4.75, E.contact - 0.08, t)); Ta.x += 0.006 * k * Math.sin(t * 40); Ta.z += 0.005 * k; } // corrección fina antes de entrar
  if (t > E.contact - 0.04 && t < E.contact + 0.08) Ta.y -= 0.004 * Math.sin(((t - (E.contact - 0.04)) / 0.12) * Math.PI);                                       // rebote del asiento
  robotA.aim(Ta); robotA.grip(GRIP_A(t)); const pinT = V(Ta.x, Ta.y, Ta.z);
  const held = t < E.release_open + 0.05; pin.visible = true; pin.position.copy(pinT);
  tray.forEach((p, i) => { p.visible = !(i === 5 && t < 0.01) ; });
  const Tc = pathAt(wpC, t); robotC.aim(Tc); const cGrab = t > 9.45 && t < 10.38; robotC.grip(cGrab ? (t < 9.55 ? 0.0 : 0.0) : 0.8 * (t < 9.4 ? 1 : sm(10.38, 10.6, t)) ); if (!cGrab && t >= 10.38) robotC.grip(0.8 * sm(10.38, 10.6, t)); if (t < 9.3) robotC.grip(0.8);
  robotD.aim(loopWp(t, V(-4.4, 1.3, -1.7), 0.35, 0.3)); robotD.grip(0.5 + 0.4 * Math.sin(t * 2)); robotE.aim(loopWp(t, V(6.0, 1.3, 1.65), 0.3, 1.4)); robotE.grip(0.5 + 0.4 * Math.sin(t * 2.3 + 1));
  // pieza/pallet
  const px = lastPalletX(t); pallet.position.set(px, BELT_Y, 0);
  stopperA.position.y = BELT_Y + 0.06 - 0.14 * sm(E.stopper, E.stopper + 0.2, t);
  // la pieza principal: si C la levantó, sigue la herramienta; luego vive en la caja
  const tipC = V(Tc.x, Tc.y, Tc.z); if (t >= 9.5 && t < E.c_drop + 0.05) { housing.position.set(0, 0, 0); pallet.remove(housing); scene.add(housing); housing.position.set(tipC.x, tipC.y - 0.22, tipC.z); }
  else if (t >= E.c_drop + 0.05) { if (housing.parent !== cartonG) { scene.remove(housing); cartonG.add(housing); housing.position.set(0, 0.012, 0); } }
  else if (housing.parent !== pallet) { scene.remove(housing); pallet.add(housing); housing.position.set(0, 0.038, 0); }
  if (!held) { housing.updateWorldMatrix(true, false); const hp = new THREE.Vector3(); housing.getWorldPosition(hp); pin.position.set(hp.x, hp.y + HOUSING_H + 0.015, hp.z); }
  outbound.forEach((p, i) => { const x = p.userData.x0 + BELT_V * t; p.visible = x < 7.3; p.position.set(x, BELT_Y, 0); });
  // carton
  cartonG.position.set(cartonX(t), BELT_Y, 0); const lid = sm(E.lid, E.lid + 0.5, t); flapA.rotation.x = lerp(-1.65, 0.0, lid); flapB.rotation.x = lerp(1.65, 0.0, lid); tape.visible = lid > 0.95;
  // LED de ensamblado correcto
  M.green.emissiveIntensity = 0; housing.userData.led.material = housing.userData.led.material; const ok = sm(E.contact + 0.05, E.contact + 0.2, t); housing.userData.led.material = ok > 0.5 ? ledOn : ledOff;
  // cinta, laser, contacto
  belt.material.map.offset.x = -(t * BELT_V) / (12.1 / 36) * 0.0 + (t * BELT_V) * (36 / 12.1);
  const sc = Math.abs(px - SCAN_X); const scOn = t > 6.0 && t < 12 && sc < 0.45 ? 1 - sc / 0.45 : 0; laser.material.opacity = 0.75 * scOn; scanLight.intensity = 6 * scOn; laser.position.y = BELT_Y + 0.12 + 0.12 * Math.sin(t * 18);
  const cd0 = t - E.contact; const fl = cd0 > 0 && cd0 < 0.25 ? Math.exp(-cd0 * 22) : 0; flash.position.set(-1.0, SEAT + 0.03, 0.06); flash.intensity = 14 * fl;
  const rp = cl(cd0 / 0.55); ringM.position.set(-1.0, topY + 0.003, 0); ringM.scale.setScalar(1 + rp * 3.2); ringM.material.opacity = cd0 > 0 && cd0 < 0.55 ? 0.9 * (1 - rp) : 0;
  const sp = spG.attributes.position; for (let i = 0; i < spN; i++) { const tt = Math.max(0, cd0); const v = sv[i]; sp.setXYZ(i, -1.0 + v[0] * tt * 0.35, topY + 0.01 + v[1] * tt * 0.5 - 4.0 * tt * tt * 0.5 * 0.4, v[2] * tt * 0.35); } sp.needsUpdate = true; sparks.material.opacity = cd0 > 0 && cd0 < 0.5 ? 0.95 * (1 - cd0 / 0.5) : 0;
  // polvo
  const dp = dustG.attributes.position; for (let i = 0; i < dustN; i++) { dp.setXYZ(i, dustP[i * 3] + 0.05 * Math.sin(t * 0.4 + i), dustP[i * 3 + 1] + 0.04 * Math.sin(t * 0.6 + i * 1.7) - 0.01 * t, dustP[i * 3 + 2] + 0.05 * Math.cos(t * 0.5 + i * 0.7)); } dp.needsUpdate = true;
  doorLight.intensity = 26 + 3 * Math.sin(t * 3); M.door.emissiveIntensity = 4.2 + 0.25 * Math.sin(t * 2);
  // texto discreto
  const recO = sm(0.3, 0.7, t) * (1 - sm(2.0, 2.4, t)); ov.rec.style.opacity = recO * 0.9; const lo = sm(4.2, 4.6, t) * (1 - sm(6.0, 6.3, t)); ov.lab.style.opacity = lo; ov.lab.style.transform = `translateY(${(1 - lo) * 14}px)`;
  keyA.intensity = lerp(95, 42, sm(3.6, 4.0, t)) * (1 + 0.0) + 40 * sm(6.4, 7.5, t); bloom.strength = lerp(0.3, 0.2, sm(3.6, 4.0, t) * (1 - sm(6.4, 7.5, t))); const d = cameraAt(t); const inMacro = t >= TL.cuts.macro_in && t < 6.6; bokeh.enabled = inMacro; if (inMacro) { bokeh.uniforms.focus.value = d; bokeh.uniforms.aperture.value = 0.0042; bokeh.uniforms.maxblur.value = 0.012; }
}
const ledOn = new THREE.MeshStandardMaterial({color: 0x113311, emissive: 0x20ff6a, emissiveIntensity: 5}); const ledOff = new THREE.MeshStandardMaterial({color: 0x331111, emissive: 0xff3a2a, emissiveIntensity: 1.2});
window.renderAt = (t) => { update(t); composer.render(); return true; };
window.TLinfo = {palletAt: (x) => { for (const [t, px] of track) if (px >= x) return t; return null; }, stopAt: palletX(9.8)};
window.ready = true;
