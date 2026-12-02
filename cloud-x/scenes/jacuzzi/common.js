// Utilidades compartidas · Archivo Nexo · Jacuzzi de la Desesperación (Three r170, determinista por fotograma)
import * as THREE from "three";
export {THREE};
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, p) => a + (b - a) * p;
export const sm = (a, b, t) => { const p = cl((t - a) / (b - a)); return p * p * (3 - 2 * p); };
export const sm5 = (a, b, t) => { const p = cl((t - a) / (b - a)); return p * p * p * (p * (p * 6 - 15) + 10); };
export const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
// ruido de valor 2D/3D determinista
const hash = (x, y, z) => { let h = (x * 374761393 + y * 668265263 + z * 2147483647) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
const fade = (t) => t * t * t * (t * (t * 6 - 15) + 10);
export function vnoise(x, y, z = 0) { const xi = Math.floor(x), yi = Math.floor(y), zi = Math.floor(z); const xf = x - xi, yf = y - yi, zf = z - zi; const u = fade(xf), v = fade(yf), w = fade(zf);
  const l = (a, b, t) => a + (b - a) * t;
  return l(l(l(hash(xi, yi, zi), hash(xi + 1, yi, zi), u), l(hash(xi, yi + 1, zi), hash(xi + 1, yi + 1, zi), u), v), l(l(hash(xi, yi, zi + 1), hash(xi + 1, yi, zi + 1), u), l(hash(xi, yi + 1, zi + 1), hash(xi + 1, yi + 1, zi + 1), u), v), w); }
export function fbm(x, y, z = 0, o = 5) { let a = 0.5, s = 0, f = 1; for (let i = 0; i < o; i++) { s += a * vnoise(x * f, y * f, z * f); f *= 2.03; a *= 0.5; } return s; }
export function canvasTex(w, h, draw, rep = [1, 1], srgb = true) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); t.anisotropy = 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; }
// Curva por claves: cada clave [t, ...valores]; interpolación Hermite (Catmull-Rom con tangentes finitas) y suavizado entre claves
export function track(keys) { const n = keys[0].length - 1;
  return (t) => { if (t <= keys[0][0]) return keys[0].slice(1); const L = keys.length; if (t >= keys[L - 1][0]) return keys[L - 1].slice(1);
    let i = 0; while (i < L - 2 && t > keys[i + 1][0]) i++; const k0 = keys[Math.max(0, i - 1)], k1 = keys[i], k2 = keys[i + 1], k3 = keys[Math.min(L - 1, i + 2)];
    const h = k2[0] - k1[0], u = (t - k1[0]) / h, u2 = u * u, u3 = u2 * u; const out = [];
    for (let j = 1; j <= n; j++) { const m1 = (k2[j] - k0[j]) / Math.max(1e-6, (k2[0] - k0[0])) * h, m2 = (k3[j] - k1[j]) / Math.max(1e-6, (k3[0] - k1[0])) * h;
      out.push((2 * u3 - 3 * u2 + 1) * k1[j] + (u3 - 2 * u2 + u) * m1 + (-2 * u3 + 3 * u2) * k2[j] + (u3 - u2) * m2); } return out; }; }
// Camino de cámara: claves [t, px,py,pz, tx,ty,tz, fov, roll]; rel → posición relativa al ancla
export function shot(keys, opt = {}) { const f = track(keys); return (t) => { const v = f(t); return {p: V(v[0], v[1], v[2]), t: V(v[3], v[4], v[5]), fov: v[6] ?? 35, roll: v[7] ?? 0}; }; }
// Textura radial suave (nieve marina, destellos)
export const softDot = canvasTex(64, 64, (c, w, h) => { const g = c.createRadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w / 2); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.35, "rgba(255,255,255,.55)"); g.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = g; c.fillRect(0, 0, w, h); });
// Cono de luz volumétrico (aditivo): eje +Z local de un Object3D; pensado para colgarse de la luz
export function lightCone(len = 40, ang = 0.5, color = 0xcfeeff, op = 1) {
  const g = new THREE.CylinderGeometry(0.15, Math.tan(ang) * len, len, 40, 1, true); g.translate(0, -len / 2, 0); g.rotateX(-Math.PI / 2); // eje hacia +Z? (cilindro apunta -Y → rotado a +Z)
  const m = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: {uC: {value: new THREE.Color(color)}, uI: {value: op}, uLen: {value: len}, uT: {value: 0}},
    vertexShader: `varying vec3 vN; varying vec3 vV; varying float vZ; varying float vD; void main(){ vec4 wp = modelMatrix*vec4(position,1.); vD = length(cameraPosition-wp.xyz); vN = normalize(mat3(modelMatrix)*normal); vV = normalize(cameraPosition-wp.xyz); vZ = position.z; gl_Position = projectionMatrix*viewMatrix*wp; }`,
    fragmentShader: `uniform vec3 uC; uniform float uI; uniform float uLen; uniform float uT; varying vec3 vN; varying vec3 vV; varying float vZ; varying float vD;
      void main(){ float e = abs(dot(normalize(vN), normalize(vV))); float edge = pow(e, 1.6); float ax = clamp(vZ/uLen,0.,1.); float fall = (1.-ax)*(1.-ax)*smoothstep(0.,0.05,ax); float flick = .92+.08*sin(uT*3.+vZ*.2);
        gl_FragColor = vec4(uC*uI*edge*fall*flick*0.17*smoothstep(1.5,9.,vD), 1.); }`});
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; mesh.renderOrder = 5; return mesh; }
