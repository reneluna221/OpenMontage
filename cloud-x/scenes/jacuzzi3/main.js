import {THREE, V, cl, lerp, sm, sm5, track, shot, rng} from "./common.js";
import {createWorld} from "./world.js";
import {FLOOR, R, BRINE_Y, height} from "./terrain.js"; import {shoreRadius} from "./fauna.js";
import {createGeo} from "./geo.js"; import {createMicro} from "./micro.js";
const W_ = 1080, H_ = 1920, RS = +(new URLSearchParams(location.search).get("rs") || 0.6); // escala interna de 3D (1080×1920 × RS); rótulos a resolución completa
const canvas = document.createElement("canvas"); canvas.id = "gl"; document.body.insertBefore(canvas, document.getElementById("ov"));
const renderer = new THREE.WebGLRenderer({canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance"});
renderer.setPixelRatio(1); renderer.setSize(W_ * RS, H_ * RS, false); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.5; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const world = createWorld(renderer); const geo = createGeo(renderer); const micro = createMicro(renderer);
const SEG = {}; // secuencias registradas

/* ========= ROV (trayectoria) ========= */
const SHIP = V(-20, 0, 6);
const rovT = track([ // t, x,y,z, yaw,pitch,roll
  [0.0, -41.5, 8.2, 6.0, 1.45, 0.0, 0.0], [3.0, -41.5, 7.0, 6.0, 1.50, 0.02, 0.02], [3.5, -41.5, -0.3, 6.0, 1.55, 0.0, 0.0], [4.2, -41.5, -11, 6.0, 1.5, 0.05, 0.0],
  [6.0, -41.3, -47, 6.1, 1.55, 0.04, 0.0], [9.0, -41.0, -96, 6.2, 1.5, 0.02, 0.0], [11.0, -39.5, -118, 6.0, 1.5, 0.05, 0.0], [12.9, -33.5, -127.2, 5.6, 1.46, 0.10, 0.0],
  [14.6, -29.0, -129.0, 4.4, 1.34, 0.12, 0.0], [16.7, -25.0, -129.4, 3.4, 1.25, 0.10, 0.02], [20.0, -23.0, -129.6, 3.0, 1.10, 0.08, 0.0], [24.0, -22.0, -129.4, 2.8, 1.2, 0.08, 0.0],
  [30.0, -22.0, -129.0, 3.0, 1.2, 0.08, 0.0], [34.5, -22.0, -129.2, 3.0, 1.2, 0.08, 0.0], [40, -22, -129.4, 3.0, 1.2, 0.08, 0.0]]);
const lightsAt = (t) => t < 10.15 ? 0 : t < 10.3 ? 0.9 : t < 10.38 ? 0.0 : t < 10.5 ? 0.7 : Math.min(1, 0.7 + (t - 10.5) * 1.2);
function rovState(t, o = {}) { const v = rovT(t); return {pos: V(v[0], v[1], v[2]), yaw: v[3], pitch: v[4], roll: v[5], lights: lightsAt(t), thr: o.thr ?? (t < 12 ? 0.55 : 0.3), arm: 0.7, ...o}; }
// cámara en coordenadas locales del ROV
function localShot(keys, rovS) { const f = track(keys); const m = new THREE.Matrix4().compose(rovS.pos, new THREE.Quaternion().setFromEuler(new THREE.Euler(rovS.pitch, rovS.yaw, rovS.roll, "YXZ")), V(1, 1, 1)); return (t) => { const v = f(t); return {p: V(v[0], v[1], v[2]).applyMatrix4(m), t: V(v[3], v[4], v[5]).applyMatrix4(m), fov: v[6], roll: v[7] ?? 0}; }; }

/* ========= Secuencia 1 · descenso y revelación (0–38.3) ========= */

const HOOK_ROV = {pos: V(-25.0, -129.4, 3.4), yaw: 1.25, pitch: 0.10, roll: 0.02, lights: 1, thr: 0.2, arm: 0.4};
const hookShot = (t) => localShot([[0.0, -12, 20, -34, 3, -10, 26, 46], [1.6, -10.5, 16.5, -29, 3, -10, 24, 42], [3.05, -8.5, 12.5, -23, 3, -10.5, 22, 38]], rovState(16.7))(t);
const shotsA = shot([[3.0, -86, 20, 62, -40, 7, 6, 38], [3.4, -58, 8, 30, -41, 4, 6, 34], [3.75, -48, 2.2, 15, -41.5, 1.0, 6, 33], [4.1, -46.5, -3.5, 11, -41.5, -6.5, 6, 36], [4.4, -46, -8, 10, -41.5, -11, 6, 38]]);
const shotsB = (t, r) => localShot([[4.3, 7.0, 2.4, 6.5, 0, 0.2, 0, 34], [4.9, 6.0, -5.5, 8.0, 0, 3.2, 0, 36], [5.6, 26, -32, 30, 0, 9, 0, 40], [6.7, 38, -46, 42, 0, 13, 0, 42]], r)(t);
const shotsC = (t, r) => localShot([[6.6, 2.6, 1.1, -3.6, 0.9, 0.5, -1.5, 30], [7.6, 2.3, 0.6, -2.8, 0.8, 0.4, -1.3, 30], [7.7, 2.1, 0.55, 2.4, 0.6, 0.35, 1.5, 28], [8.6, 1.4, 0.45, 3.0, 0.2, 0.3, 1.6, 26], [9.0, 0.7, 0.35, 3.3, 0.0, 0.3, 1.7, 24]], r)(t);
const shotsD = (t, r) => localShot([[9.8, 0.4, 1.0, -7.0, 0.0, -0.2, 3, 36], [11.0, -4, 3.2, -15, 0.3, -1.6, 6, 38], [12.95, -9, 6.0, -26, 0.0, -6.5, 10, 40]], r)(t);
const shotsE = (t, r) => localShot([[12.9, 0, 2.4, -10.5, 0, -1.8, 6, 36], [14.3, -3, 5.5, -13, 0.5, -3.5, 9, 38], [15.6, -7, 11, -22, 1, -9, 16, 40], [16.7, -11, 19, -33, 3, -9, 25, 42]], r)(t);
const shotsF1 = shot([[16.7, 6, -137.2, -2, -22, -131.5, 3.4, 40], [19.0, -2, -137.5, 1.0, -23, -131.0, 3.4, 34], [21.4, -9.5, -138.2, 3.2, -22, -134, 3.4, 30]]);
const shotsF2 = shot([[21.4, -9.5, -138.2, 3.2, -22, -134, 3.4, 30], [22.4, -9.0, -138.0, 7.5, -16.0, -140.0, 4.0, 34], [24.0, -8.5, -137.8, 8.5, -16.6, -140.0, 2.0, 34], [25.65, -9.0, -138.0, 9.5, -17.0, -140.2, -1.5, 30]]);
const shotsG = (t) => { const a = rovT(24.7), R0 = V(a[0], a[1], a[2]), A = V(-38.3, 10.6, 6); const u = sm5(24.7, 29.2, t); const P = R0.clone().lerp(A, u); const dist = lerp(7.5, 11, u);
  return {p: P.clone().add(V(5.5 * (dist / 7.5), -2.0, 8 * (dist / 9))), t: P.clone().add(V(0, lerp(-0.4, 10, Math.min(1, u * 2.2)), 0)), fov: lerp(34, 42, u)}; };

const SUN = V(-0.55, 0.42, -0.72).normalize();
const stern = V(-41.5, 5.2, 6.0);
const shotsH1 = (t) => { const k = sm(25.65, 27.0, t); const p = V(-30, 3.2, 38).lerp(V(-30, 6.5, 33), sm(25.65, 28.4, t)); const aim = V(-30, 3.2, 38).add(SUN.clone().multiplyScalar(100)).lerp(V(-30, 8.5, 6), k); return {p, t: aim, fov: lerp(46, 38, k)}; };
const shotsH2 = shot([[28.4, -60, 2.6, 20, -41, 4.2, 6, 36], [29.8, -52.5, 1.5, 15, -41.5, 3.4, 6, 33], [31.45, -49, 1.0, 12, -41.5, 2.8, 6, 30]]);
const shotsH = shot([[29.3, -58, 4.5, 40, -33, 7, 6, 40], [31.4, -48, 14, 40, -26, 6, 6, 40]]);
const shotsI = (t, r) => localShot([[31.4, 5.8, 1.6, 4.2, 0, 0.2, 0.6, 31], [34.6, 6.8, 1.0, 0.4, 0, 0.1, 1.0, 29]], r)(t);
const shotsJ = shot([[34.9, -20, -112, -26, 0, -140, 0, 38], [38.4, -9, -96, -38, 0, -140, 0, 42]]);
SEG.world1 = (t) => {
  let s = {rov: rovState(t), tether: true, ship: true}; let c;
  if (t < 3.0) { s.rov = {...HOOK_ROV}; s.tether = true; s.ship = false; c = hookShot(t); s.dead = true; s.fill = 0.5; s.amb = 0.45; s.camLight = 0.25; s.snow = 0.9; s.rays = 0; s.fill1 = 1; s.ripples = [[3.0, -4.0, 1.2, 1.4], [0.5, 2.0, 2.0, 1.0]]; s.brineAmp = 1.6; }
  else if (t < 4.4) { c = shotsA(t); s.splash = [-41.5, 6.0, 3.5]; s.snow = 0.6; }
  else if (t < 6.6) { c = shotsB(t, s.rov); s.camLight = 0.8 + 3.2 * sm(4.4, 5.2, t); s.fogColor = new THREE.Color(0x0a3550).lerp(new THREE.Color(0x0d4a66), sm(4.4, 5.6, t)).getHex(); s.amb = 0.8; s.rays = 1.4; } else if (t < 9.8) { c = shotsC(t, s.rov); s.snow = 1.4; s.camLight = 0.9; s.amb = 0.5; } else if (t < 12.9) { c = shotsD(t, s.rov); s.snow = 1.5; }
  else if (t < 16.7) { c = shotsE(t, s.rov); s.streams = 0; s.camLight = 0.25; }
  else if (t < 21.4) { c = shotsF1(t); s.camLight = 0.35; s.amb = 0.7; } else if (t < 25.65) { c = shotsF2(t); s.dead = true; s.camLight = 0.8; s.amb = 0.7; s.rov = {...s.rov, yaw: 1.2 + 0.45 * sm(21.4, 25.5, t), lights: 1}; }
  else if (t < 28.4) { c = shotsH1(t); s.rov = {pos: V(stern.x, 5.6 - 0.35 * (t - 25.65), stern.z), yaw: 1.5, pitch: 0, roll: 0.02, lights: 0, thr: 0, arm: 0.2}; s.dead = false; }
  else if (t < 31.4) { c = shotsH2(t); s.rov = {pos: V(stern.x, 4.6 - 0.35 * (t - 28.4), stern.z), yaw: 1.5, pitch: 0, roll: 0.02, lights: 0, thr: 0, arm: 0.2}; s.dead = false; }
  else if (t < 34.9) { c = shotsI(t, s.rov); } else { c = shotsJ(t); }
  if (t >= 16.7) s.dead = true; s.cam = c;
  return s;
};
SEG.world1.range = [0, 38.4];


/* ========= Corte geológico (38.4–42.9) ========= */
const cutShot = shot([[38.4, -9, -96, -38, 0, -140, 0, 42], [39.6, -22, -118, -40, 0, -142, 0, 38], [41.0, -34, -148, -26, 0, -158, 0, 40], [42.95, -40, -170, -14, 0, -176, 2, 40]]);
SEG.cut = (t) => ({rov: {pos: V(0, 10, 0), visible: false, lights: 0}, tether: false, ship: false, cut: lerp(-70, 0, sm5(38.5, 40.4, t)), cutFlow: sm(41.6, 42.6, t), cam: cutShot(t), fill: 0.75, amb: 0.5, dead: false, snow: 0.7, fogMul: 0.7});
SEG.cut.range = [38.4, 42.95];
/* ========= Geología (42.95–57.1) y migración (62.0–65.8) ========= */
const geoShot = shot([
  [42.9, 38, 30, 78, 0, 26, 0, 34], [44.5, 30, 34, 80, 0, 22, 0, 36], [46.0, 26, 22, 66, 0, 14, 0, 34],
  [46.9, -16, 11.5, 22, 2, 10.5, 2, 52], [48.5, 2, 11.2, 14, 8, 10.8, 0, 46], [49.9, 12, 11.6, 10, 2, 11.2, 0, 44],
  [50.2, 34, 22, 44, 0, 18, 0, 38], [51.6, 20, 28, 70, 0, 22, 0, 40], [53.9, 0, 34, 98, 0, 24, 0, 42], [54.4, -6, 14, 30, 2, 12, 0, 44], [55.5, 6, 11, 22, 3, 12, 0, 40], [57.1, 8, 14, 36, 2, 13, 0, 34]]);
SEG.geo = (t) => ({geo: true, cam: geoShot(t)}); SEG.geo.range = [42.95, 57.1];
const geo2Shot = shot([[62.0, 4, 16, 44, 2, 14, 0, 36], [63.6, 6, 32, 52, 3, 30, 0, 36], [65.8, 6, 44, 60, 3, 46, 0, 38]]);
SEG.geo2 = (t) => ({geo: true, cam: geo2Shot(t)}); SEG.geo2.range = [62.0, 65.8];
/* ========= Micro: sal disuelta (57.1–62.0) ========= */
const saltShot = shot([[57.1, 9, 5, 15, 1, 0, 0, 38], [59.2, -5, 2, 12, 0, 0, 0, 36], [60.6, -3, -2, 17, 0, -2, 0, 40], [62.05, 0, -3, 24, 0, -4, 0, 42]]);
SEG.salt = (t) => ({micro: "salt", t0: 57.1, cam: saltShot(t)}); SEG.salt.range = [57.1, 62.0];
/* ========= Llenado de la cubeta (65.8–69.75) ========= */
const fillShot = shot([[65.8, -34, -112, 24, -12, -139, 0, 40], [67.4, -26, -128, 20, -10, -140.5, 0, 38], [68.4, -14, -139.3, 14, 4, -141.2, 0, 32], [69.78, -8, -138.2, 20, 4, -141, 0, 36]]);
SEG.fill = (t) => ({camLight: 0.5, rov: rovState(65, {visible: false, lights: 0}), tether: false, ship: false, dead: false, streams: sm(65.9, 66.6, t) * (1 - sm(68.8, 69.6, t)), fill1: sm5(65.9, 69.0, t), cam: fillShot(t), fill: 1.0, amb: 0.7, snow: 0.9, brineAmp: 1.2,
  ripples: [[-8, 3, 66.5, 1], [4, -6, 67.6, 1]]}); SEG.fill.range = [65.8, 69.78];
/* ========= Crustáceo y trampa (69.78–87.5) ========= */
const CRAB_S = 1.0;
const CA = Math.PI + 0.12, CSR = shoreRadius(CA), CDX = Math.cos(CA), CDZ = Math.sin(CA);
const crabPath = (t) => { const u = sm(0, 1, (t - 69.78) / 3.0); const u2 = cl((t - 76.0) / 2.0, 0, 1); const rr = lerp(CSR + 9.0, CSR + 0.9, u) - 0.5 * u2;
  const moving = t < 72.6 ? true : (t > 76.0 && t < 79.0); const ph = ((t - 69.78) * 0.9) % 1; const lat = lerp(2.0, 0.0, u);
  return {x: CDX * rr - CDZ * lat, z: CDZ * rr + CDX * lat, yaw: -Math.atan2(-CDZ, -CDX), phase: moving ? ph : 0, moving, claw: 0.25 + 0.2 * Math.sin(t * 1.3)}; };
const crabCamA = (t, c) => { const g = world.groundAt(c.x, c.z); const k = track([[69.78, 2.2, 0.7, -6.8, 0.2, 0.5, 0, 30], [71.0, 0.6, 0.8, -6.0, 0.8, 0.55, 0, 30], [72.7, -1.6, 0.9, -7.2, 1.2, 0.5, 0, 32]])(t); return {p: V(c.x + k[0], g.y + k[1], c.z + k[2]), t: V(c.x + k[3], g.y + k[4], c.z + k[5]), fov: k[6]}; };
const cellShot = shot([[72.6, 0, 0.5, 6.2, 0, 0, 0, 36], [74.5, 3.5, 1.2, 4.6, 0, 0, 0, 32], [76.45, 4.6, -0.6, 4.2, 0, 0, 0, 32]]);
SEG.crab1 = (t) => { const c = crabPath(t); const g = world.groundAt(c.x, c.z); const lights = 0.95; const rovp = V(c.x - 3.5, g.y + 6.2, c.z + 5.5);
  const s = {camLight: 0.6, crab: c, dead: false, rov: {pos: rovp, yaw: 1.2, pitch: 0.35, lights, thr: 0.25, arm: 0.5}, tether: false, ship: false, fill: 0.5, amb: 0.35, snow: 1.0, brineAmp: 1.0, fill1: 1};
  s.cam = crabCamA(t, c); return s; }; SEG.crab1.range = [69.78, 72.6];
SEG.cell = (t) => ({micro: "cell", t0: 72.6, cam: cellShot(t)}); SEG.cell.range = [72.6, 76.45];
const crabCamB = (t, c) => { const g = world.groundAt(c.x, c.z); return track([[76.45, c.x + 1.5, g.y + 0.35, c.z - 0.2, c.x + 0.2, g.y + 0.2, c.z + 0.3, 30, 0]])(t); };
SEG.crab2 = (t) => { const c = crabPath(t); const g = world.groundAt(c.x, c.z); const rovp = V(c.x - 6, g.y + 7.5, c.z + 6); const lx = CDX * (CSR - 0.1), lz = CDZ * (CSR - 0.1); const ripples = [[lx, lz, 77.9, 1], [lx + 0.5, lz + 0.4, 78.6, 1]];
  let cam; if (t < 78.0) { cam = {p: V(c.x - CDX * 9, g.y + 0.9, c.z - CDZ * 9 - 2.5), t: V(c.x + CDX * 2, g.y + 0.3, c.z + CDZ * 2), fov: 30}; }
  else if (t < 79.2) { const by = BRINE_Y + 0.12; cam = {p: V(lx - CDX * 2.4 + 0.3, by + 0.22, lz - CDZ * 2.4 - 0.9), t: V(lx + 0.6, by, lz + 0.2), fov: 24}; }
  else { const k = track([[79.2, c.x - 14, g.y + 12, c.z - 20, c.x + 5, g.y - 2, c.z, 38], [80.35, c.x - 17, g.y + 20, c.z - 28, c.x + 8, g.y - 3, c.z, 42]])(t); cam = {p: V(k[0], k[1], k[2]), t: V(k[3], k[4], k[5]), fov: k[6]}; }
  return {camLight: 0.5, crab: t < 79.0 ? c : null, dead: false, rov: {pos: rovp, yaw: 1.1, pitch: 0.4, lights: 0.95, thr: 0.25, arm: 0.5}, tether: false, ship: false, fill: 0.5, amb: 0.3, snow: 1.0, ripples, fill1: 1, cam}; }; SEG.crab2.range = [76.45, 80.35];
const deadCam = (t) => { const B = world.deadXZ(2);
  if (t < 82.3) { const u = sm(80.35, 82.3, t); return {p: V(lerp(-29, -23, u), -136.2 + 0.4 * u, lerp(-3, 1, u)), t: V(lerp(-13, -15, u), -140.3, lerp(3, 2, u)), fov: 34}; }
  if (t < 83.8) { const u = (t - 82.3) / 1.5; return {p: V(B.x + B.ox * lerp(9.8, 8.2, u), B.y + 1.0, B.z + B.oz * lerp(9.8, 8.2, u) - 1.2), t: V(B.x, B.y + 0.2, B.z), fov: 30}; }
  if (t < 85.9) { const u = sm(83.8, 85.9, t); return {p: V(lerp(-32, -29, u), -132.5 + u, lerp(14, 9, u)), t: V(lerp(-15, -14, u), -140.4, lerp(0, -3, u)), fov: 40}; }
  const u = sm(85.9, 87.85, t); return {p: V(lerp(6, 3, u), -139.9, lerp(-6, -4, u)), t: V(lerp(-12, -13, u), -140.6, lerp(1, 0, u)), fov: lerp(34, 30, u)}; };
SEG.dead = (t) => ({camLight: 0.7, dead: true, rov: {pos: V(-24.5, FLOOR + 9.6, 0.0 + 2 * Math.sin(t * 0.3)), yaw: 1.4, pitch: 0.28, lights: 0.95, thr: 0.25, arm: 0.5}, tether: false, ship: false, fill: 0.5, amb: 0.45, snow: 1.0, fill1: 1, cam: deadCam(t)}); SEG.dead.range = [80.35, 87.85];
/* ========= Vida en lo imposible (87.85–108.5) ========= */
const lifeCam1 = (t) => { const A = world.deadXZ(2), a = 3.12; const rr = 16.9; const mx = Math.cos(a) * rr, mz = Math.sin(a) * rr; const my = height(mx, mz);
  if (t < 92.4) { const u = sm(87.85, 92.4, t); const x = lerp(A.x, mx, u), z = lerp(A.z, mz, u), y = lerp(A.y, my, u); const dd = lerp(4.6, 3.0, u); return {p: V(x - dd + 0.0, y + lerp(1.0, 0.8, u), z + 1.4 * (1 - u) - 0.5), t: V(x + 0.2, y + 0.25, z), fov: lerp(32, 28, u)}; }
  const u = sm(92.4, 95.55, t); return {p: V(mx - 2.0 + u * 0.4, my + 0.5, mz - 1.6 + u * 0.6), t: V(mx + 0.3, my + 0.18, mz + 0.2), fov: lerp(26, 22, u)}; };
SEG.life1 = (t) => ({camLight: 0.6, dead: true, rov: {pos: V(-24.5, FLOOR + 9.6, 2.0), yaw: 1.4, pitch: 0.25, lights: 0.95, thr: 0.25, arm: 0.5}, tether: false, ship: false, fill: 0.5, amb: 0.45, snow: 1.0, fill1: 1, cam: lifeCam1(t)}); SEG.life1.range = [87.85, 95.55];
const chemoShot = shot([[95.5, 0, 0.5, 9.0, 0, 0, 0, 38], [98.5, 4.5, 1.0, 6.0, 0, 0, 0, 34], [102.15, 2.0, -0.6, 5.0, 0, 0, 0, 30]]);
SEG.chemo = (t) => ({micro: "chemo", t0: 95.55, cam: chemoShot(t)}); SEG.chemo.range = [95.55, 102.15];
const lifeCam3 = (t) => { const A = world.deadXZ(2), B = V(Math.cos(3.12) * 16.9, 0, Math.sin(3.12) * 16.9); const u = sm(102.15, 108.55, t); const cx = (A.x + B.x) / 2, cz = (A.z + B.z) / 2, cy = (A.y + height(B.x, B.z)) / 2;
  const base = V(cx - 4.2, cy + 1.0, cz); const far = V(cx - 20, cy + 14, cz + 10); const p = base.clone().lerp(far, u * u); return {p, t: V(cx + lerp(0.5, 7, u), cy + lerp(0.3, -1.5, u), cz), fov: lerp(34, 44, u)}; };
SEG.life2 = (t) => ({camLight: 0.5 * (1 - sm(104, 108, t)), dead: true, rov: {pos: V(-24.5, FLOOR + 9.6, 2.0), yaw: 1.4, pitch: 0.25, lights: 0.95, thr: 0.25, arm: 0.5}, tether: false, ship: false, fill: 0.5, amb: 0.45, snow: 1.0, fill1: 1, cam: lifeCam3(t)}); SEG.life2.range = [102.15, 108.6];
/* ========= Final · lo que todavía no conocemos (108.6–121.7) ========= */
const finRov = track([[108.6, -24, -129.4, 3.0, 1.2, 0.08, 0], [112, -24, -129.4, 3.0, 1.1, 0.06, 0], [121.7, -24, -129.6, 3.0, 0.9, 0.04, 0]]);
const finShot = shot([[108.6, -33, -125, 18, -24, -129.5, 3, 34], [113.4, -33, -125, 18, -24, -129.5, 3, 34], [115.0, -40, -122, 25, -24, -130, 3, 36], [117.0, -56, -106, 52, -22, -134, 2, 40], [119.4, -80, -70, 110, -18, -138, 0, 46], [121.7, -96, -40, 165, -18, -138, 0, 48]]);
SEG.fin = (t) => { const v = finRov(t); const fade = 1; return {dead: true, rov: {pos: V(v[0], v[1], v[2]), yaw: v[3], pitch: v[4], roll: v[5], lights: 1, thr: 0.2, arm: 0.4}, tether: false, ship: false, fill: 0.04, amb: 0.04, snow: 1.0, fill1: 1, rays: 0, cam: finShot(t), fogMul: 0.55, fogColor: 0x021019}; }; SEG.fin.range = [108.6, 121.8];
/* ========= despacho ========= */
const T = {fps: 30};
const params = new URLSearchParams(location.search);
window.renderAt = (t) => { let seg = null; for (const k in SEG) { const r = SEG[k].range; if (t >= r[0] && t < r[1]) seg = SEG[k]; } seg = seg || SEG.fin; const s = seg(t);
  if (s.geo) geo.update(t, s.cam, {}); else if (s.micro) micro.update(s.micro, t, s.cam, s.t0); else world.update(t, s);
  drawOverlay(t); };

/* ========= rótulos (Manrope/Inter; zona segura y 269–1248) ========= */
const ov = document.getElementById("ov");
const L = []; // {t0,t1,el}
function lab(t0, t1, html, css = "", cls = "lab") { const el = document.createElement("div"); el.className = cls; el.style.cssText = "position:absolute;opacity:0;" + css; el.innerHTML = html; ov.appendChild(el); L.push({t0, t1, el}); return el; }
const st = document.createElement("style"); st.textContent = `.lab{font:700 54px/1.05 Manrope,sans-serif;letter-spacing:3px;text-transform:uppercase;color:#EAF3F2;text-shadow:0 2px 26px rgba(0,8,14,.75),0 0 2px rgba(0,8,14,.5)}
.lab small{display:block;margin-top:14px;font:400 30px/1.25 Inter,sans-serif;letter-spacing:.5px;text-transform:none;opacity:.88}
.tag{font:400 25px/1.2 Inter,sans-serif;color:#cfe2e0;letter-spacing:1px;text-shadow:0 1px 14px rgba(0,8,14,.9)}
#fade{position:absolute;left:0;top:0;width:1080px;height:1920px;background:#020a10;opacity:0}
#vig{position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 46%,rgba(0,0,0,0) 52%,rgba(0,6,10,.55) 100%)}
#depth{position:absolute;left:70px;top:300px;opacity:0}
#depth .k{font:400 22px Inter,sans-serif;letter-spacing:5px;color:#9fc7cc;text-shadow:0 1px 12px rgba(0,8,14,.9)}
#depth .n{font:700 92px/1 Manrope,sans-serif;color:#EAF3F2;text-shadow:0 2px 26px rgba(0,8,14,.8);font-variant-numeric:tabular-nums}
#depth .n i{font:400 36px Inter,sans-serif;font-style:normal;margin-left:10px;opacity:.8}
#bar{position:absolute;left:70px;top:430px;width:3px;height:520px;background:rgba(190,230,235,.22);opacity:0}
#bar b{position:absolute;left:-5px;width:13px;height:3px;background:#EAF3F2;box-shadow:0 0 12px #9fe;}
`; document.head.appendChild(st);
const depthEl = document.createElement("div"); depthEl.id = "depth"; depthEl.innerHTML = '<div class="k">PROFUNDIDAD</div><div class="n"><span id="dn">0</span><i>m</i></div>'; const barEl = document.createElement("div"); barEl.id = "bar"; barEl.innerHTML = "<b id='bm'></b>"; ov.appendChild(barEl); ov.appendChild(depthEl);
const fadeEl = document.createElement("div"); fadeEl.id = "fade"; const vigEl = document.createElement("div"); vigEl.id = "vig"; ov.appendChild(vigEl); ov.appendChild(fadeEl);
const BOT = "left:70px;top:1090px;width:900px;"; const BOTR = "left:70px;top:1180px;width:900px;";
lab(27.9, 31.3, "Golfo de México<small>Mayo de 2015 · expedición del E/V Nautilus</small>", BOT);
lab(31.5, 34.5, "ROV Hércules<small>Vehículo operado remotamente · recreación</small>", BOT);
lab(35.2, 38.4, "Hot Tub<br>of Despair<small>Golfo de México</small>", "left:70px;top:340px;width:900px;font-size:96px;line-height:1");
lab(21.6, 24.6, "Recreación", "left:70px;top:1210px;", "tag");
lab(43.2, 46.6, "Hace millones de años", BOT);
lab(47.0, 50.0, "Un mar antiguo se evapora", BOT);
lab(50.4, 53.8, "Sal enterrada bajo el fondo marino", BOT);
lab(58.2, 61.2, "Salmuera<small>sal disuelta · líquido mucho más denso</small>", BOT);
lab(62.3, 65.6, "Migración hacia el fondo", BOT);
lab(66.8, 69.5, "La salmuera se acumula<small>forma orillas submarinas</small>", BOT);
lab(72.9, 76.2, "Salinidad extrema<small>recreación conceptual a escala microscópica</small>", BOT);
lab(70.2, 72.4, "Recreación", "left:70px;top:1210px;", "tag");
lab(80.6, 86.8, "Crustáceos muertos<small>reconstrucción ilustrativa del hallazgo</small>", BOT);
lab(92.6, 95.4, "Mejillones<small>comunidades vivas junto a la salmuera</small>", BOT);
lab(96.0, 101.6, "Quimiosíntesis<small>energía a partir de sustancias químicas · recreación</small>", BOT);
lab(118.6, 121.63, "Toda historia<br>tiene algo oculto.", "left:70px;top:820px;width:900px;font-size:66px;line-height:1.15;letter-spacing:4px");
const DIPS = [42.95, 57.1, 62.0, 65.8, 69.78, 72.6, 76.45, 87.85 * 0, 95.55, 102.15, 38.4 * 0]; // cortes con respiro de color
const tri = (x, w) => Math.max(0, 1 - Math.abs(x) / w);
function drawOverlay(t) {
  L.forEach(({t0, t1, el}) => { const o = Math.min(sm(t0, t0 + 0.45, t), 1 - sm(t1 - 0.45, t1, t)); el.style.opacity = o.toFixed(3); el.style.transform = `translateY(${((1 - o) * 14).toFixed(1)}px)`; });
  // indicador de profundidad (0–17)
  const rv = rovT(Math.min(t, 40)); const dm = Math.max(0, Math.min(1000, -rv[1] * (1000 / 129.4))); const dOn = Math.min(sm(4.5, 5.1, t), 1 - sm(16.2, 17.2, t));
  depthEl.style.opacity = dOn.toFixed(3); barEl.style.opacity = (dOn * 0.9).toFixed(3); document.getElementById("dn").textContent = Math.round(dm).toLocaleString("es-MX").replace(/,/g, " "); document.getElementById("bm").style.top = (dm / 1000 * 520 - 1) + "px";
  let f = 0; for (const d of DIPS) if (d > 0) f = Math.max(f, tri(t - d, 0.2)); fadeEl.style.opacity = Math.min(0.95, f * 0.95).toFixed(3);
  const endF = sm(120.9, 121.55, t); if (endF > 0) fadeEl.style.opacity = Math.max(+fadeEl.style.opacity, endF).toFixed(3);
}
window.ready = true;
