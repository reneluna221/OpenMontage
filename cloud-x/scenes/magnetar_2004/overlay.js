// Capa 2D: rótulos, HUD científico, ojo, líneas de tiempo. Manrope (títulos) + Inter (texto). Zona segura Shorts x 60–960, y 140–1540.
import {THREE, cl, lerp, sm, eo, rng, V} from "./lib.js";
export const W = 1080, H = 1920, SX = 90, EX = 990;
const INK = "#EEF2FF", MUTE = "rgba(214,222,250,.74)", MAG = "#FF5FB0", VIO = "#9A7BFF", CY = "#66E0FF", AMB = "#FFC27A";
const vis = (t, a, b, fi = 0.35, fo = 0.4) => Math.min(sm(a, a + fi, t), 1 - sm(b - fo, b, t));
export const proj = (v, cam, vs = 0) => { const p = v.clone().project(cam); return [(p.x * 0.5 + 0.5) * W, (-p.y * 0.5 + 0.5 + vs) * H, p.z]; };

function pill(c, x, y, w, h, a, fill = "rgba(7,9,22,.55)", stroke = "rgba(160,170,255,.28)") { c.save(); c.globalAlpha *= a; c.beginPath(); c.roundRect(x, y, w, h, h / 2.6); c.fillStyle = fill; c.fill(); c.lineWidth = 1.5; c.strokeStyle = stroke; c.stroke(); c.restore(); }
function txt(c, s, x, y, size, a, o = {}) { c.save(); c.globalAlpha *= a; c.font = `${o.w ?? 700} ${size}px ${o.f ?? "Manrope"}, Inter, sans-serif`; c.fillStyle = o.color ?? INK; c.textAlign = o.align ?? "left"; c.textBaseline = o.base ?? "alphabetic"; try { c.letterSpacing = (o.ls ?? 0) + "px"; } catch (e) {} if (o.shadow !== false) { c.shadowColor = "rgba(0,0,0,.75)"; c.shadowBlur = o.blur ?? 18; } c.fillText(s, x, y); c.restore(); }
function measure(c, s, size, o = {}) { c.save(); c.font = `${o.w ?? 700} ${size}px ${o.f ?? "Manrope"}, Inter, sans-serif`; try { c.letterSpacing = (o.ls ?? 0) + "px"; } catch (e) {} const m = c.measureText(s).width; c.restore(); return m; }
function chip(c, s, x, y, a, o = {}) { const size = o.size ?? 30, w = measure(c, s, size, {ls: o.ls ?? 2.5}) + 54; pill(c, x, y, w, size + 34, a, o.fill); const dot = o.dot ?? CY; c.save(); c.globalAlpha *= a; c.fillStyle = dot; c.beginPath(); c.arc(x + 26, y + (size + 34) / 2, 6, 0, 6.2832); c.fill(); c.restore(); txt(c, s, x + 46, y + size + 11, size, a, {ls: o.ls ?? 2.5, color: o.color ?? INK, shadow: false}); return w; }
function body(c, lines, x, y, size, a, o = {}) { lines.forEach((l, i) => txt(c, l, x, y + i * size * 1.28, size, a, {f: "Inter", w: 400, color: o.color ?? MUTE, align: o.align, ...o})); }
function line(c, x0, y0, x1, y1, a, col = "rgba(190,200,255,.7)", w = 2, dash = []) { c.save(); c.globalAlpha *= a; c.strokeStyle = col; c.lineWidth = w; c.setLineDash(dash); c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); c.restore(); }
function scrim(c, y0, y1, a) { const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, "rgba(3,4,12,0)"); g.addColorStop(0.5, `rgba(3,4,12,${0.6 * a})`); g.addColorStop(1, "rgba(3,4,12,0)"); c.fillStyle = g; c.fillRect(0, y0, W, y1 - y0); }
function caption(c, s, a, y = 1425) { // subtítulo selectivo, corto, dentro de la zona segura
  const size = 46, wmax = EX - SX; const words = s.split(" "); const ls = []; let cur = ""; for (const w of words) { const t2 = cur ? cur + " " + w : w; if (measure(c, t2, size) > wmax) { ls.push(cur); cur = w; } else cur = t2; } ls.push(cur);
  scrim(c, y - 90, y + ls.length * 60 + 40, a); ls.forEach((l, i) => txt(c, l, W / 2, y + i * 60, size, a, {align: "center", blur: 22}));
}
function arrowDown(c, x, y, a) { c.save(); c.globalAlpha *= a; c.strokeStyle = MAG; c.fillStyle = MAG; c.lineWidth = 3; c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 50); c.stroke(); c.beginPath(); c.moveTo(x - 10, y + 40); c.lineTo(x, y + 56); c.lineTo(x + 10, y + 40); c.fill(); c.restore(); }

/* ---------------- ojo (parpadeo ≈ 0.1–0.4 s) ---------------- */
function eye(c, t, a) {
  const cx = W / 2, cy = 880, ew = 780, eh = 360; const open = (() => { // 0 cerrado → 1 abierto
    let o = 0.0; if (t < 63.4) o = 0; else if (t < 64.7) o = sm(63.5, 64.7, t); else o = 1;
    if (t >= 65.95 && t < 66.32) o = 1 - sm(65.95, 66.12, t) * 1 + sm(66.12, 66.32, t) * 1 - 0 * 1; // parpadeo rápido (~0,35 s)
    if (t >= 65.95 && t < 66.12) o = 1 - sm(65.95, 66.12, t); else if (t >= 66.12 && t < 66.35) o = sm(66.12, 66.35, t);
    if (t >= 67.28) o = (1 - sm(67.28, 67.5, t)); return cl(o); })();
  const lid = (top, bot) => { const x0 = cx - ew / 2, x1 = cx + ew / 2; c.beginPath(); c.moveTo(x0, cy); c.bezierCurveTo(cx - ew * 0.25, cy - top, cx + ew * 0.25, cy - top, x1, cy); c.bezierCurveTo(cx + ew * 0.25, cy + bot, cx - ew * 0.25, cy + bot, x0, cy); c.closePath(); };
  c.save(); c.globalAlpha *= a; const glowA = 0.5 + 0.5 * sm(64.5, 67, t);
  const bg = c.createRadialGradient(cx, cy, 20, cx, cy, 700); bg.addColorStop(0, `rgba(255,90,170,${0.22 * glowA})`); bg.addColorStop(0.5, `rgba(90,60,200,${0.12 * glowA})`); bg.addColorStop(1, "rgba(0,0,0,0)"); c.fillStyle = bg; c.fillRect(0, 0, W, H);
  const oh = eh * 0.55 * open + 2; c.save(); lid(oh * 1.0, oh * 0.85); c.clip();
  const sc = c.createLinearGradient(0, cy - oh, 0, cy + oh); sc.addColorStop(0, "#c9cfe8"); sc.addColorStop(0.5, "#f1f3ff"); sc.addColorStop(1, "#b9bfdc"); c.fillStyle = sc; c.fillRect(cx - ew / 2, cy - eh, ew, eh * 2);
  const ir = 190, ix = cx + Math.sin(t * 0.8) * 10, iy = cy + 6; const ig = c.createRadialGradient(ix, iy, 10, ix, iy, ir); ig.addColorStop(0, "#07061a"); ig.addColorStop(0.28, "#1a1860"); ig.addColorStop(0.6, "#3b49c8"); ig.addColorStop(0.9, "#7a5cf0"); ig.addColorStop(1, "#1a1040"); c.fillStyle = ig; c.beginPath(); c.arc(ix, iy, ir, 0, 6.2832); c.fill();
  c.strokeStyle = "rgba(190,210,255,.25)"; c.lineWidth = 2; for (let i = 0; i < 90; i++) { const q = i / 90 * 6.2832; c.beginPath(); c.moveTo(ix + Math.cos(q) * 62, iy + Math.sin(q) * 62); c.lineTo(ix + Math.cos(q + 0.05) * ir * 0.96, iy + Math.sin(q + 0.05) * ir * 0.96); c.stroke(); }
  c.fillStyle = "#020208"; c.beginPath(); c.arc(ix, iy, 66 - 14 * sm(64.6, 67, t), 0, 6.2832); c.fill();
  // la energía se refleja en la pupila: un núcleo que crece, contenido en menos de un parpadeo
  const rg = c.createRadialGradient(ix - 40, iy - 52, 2, ix - 40, iy - 52, 40 + 120 * sm(64.5, 67.2, t)); rg.addColorStop(0, "rgba(255,255,255,.95)"); rg.addColorStop(0.3, "rgba(255,120,200,.7)"); rg.addColorStop(1, "rgba(120,80,255,0)"); c.fillStyle = rg; c.beginPath(); c.arc(ix, iy, ir, 0, 6.2832); c.fill();
  c.restore(); c.strokeStyle = "rgba(235,238,255,.85)"; c.lineWidth = 6; lid(oh * 1.0, oh * 0.85); c.stroke();
  c.lineWidth = 3; c.strokeStyle = "rgba(210,215,255,.55)"; for (let i = 0; i < 24; i++) { const q = i / 23, x = cx - ew / 2 + 30 + q * (ew - 60), yy = cy - oh * 0.95 * Math.sin(q * Math.PI) * 1.0 - 4; c.beginPath(); c.moveTo(x, yy); c.lineTo(x + (q - 0.5) * 36, yy - 38 * Math.sin(q * Math.PI) - 8); c.stroke(); }
  c.restore();
}

/* ---------------- tiras de «generaciones» ---------------- */
function generations(c, t, a) {
  const y0 = 1330, prog = sm(68.4, 73.6, t); const n = 46; const speed = prog * 8200; txt(c, "MILES DE GENERACIONES", SX, y0 - 64, 28, a, {ls: 4, color: VIO});
  c.save(); c.globalAlpha *= a; c.beginPath(); c.rect(SX - 10, y0 - 40, EX - SX + 20, 150); c.clip();
  for (let i = 0; i < n; i++) { const x = SX + 40 + i * 62 - (speed % 62) + 62; const ph = (i + Math.floor(speed / 62)); const age = ph % 40; const fx = x, fy = y0 + 60; const h = 62 + (ph % 5) * 6; const era = Math.floor(prog * 5.99);
    const col = `hsla(${230 + (ph * 17) % 80},50%,${62 + (ph % 4) * 6}%,.85)`; c.fillStyle = col; c.beginPath(); c.arc(fx, fy - h, 9, 0, 6.2832); c.fill(); c.fillRect(fx - 7, fy - h + 12, 14, h * 0.55); c.fillRect(fx - 7, fy - h * 0.45 + 8, 5, h * 0.45); c.fillRect(fx + 2, fy - h * 0.45 + 8, 5, h * 0.45); }
  c.restore(); line(c, SX, y0 + 62, EX, y0 + 62, a * 0.6, "rgba(170,180,255,.5)", 2);
  const eras = ["Prehistoria", "Primeras ciudades", "Imperios", "Edad Media", "Industria", "Era espacial"]; const era = Math.min(5, Math.floor(prog * 5.999)); txt(c, eras[era].toUpperCase(), SX, y0 + 118, 24, a, {ls: 3, color: MUTE, f: "Inter", w: 400});
  const bar = EX - SX; line(c, SX, y0 + 140, EX, y0 + 140, a * 0.35, "rgba(170,180,255,.4)", 4); line(c, SX, y0 + 140, SX + bar * prog, y0 + 140, a, MAG, 4);
}

/* ---------------- detección: gráfica saturada ---------------- */
function detector(c, t, a) {
  const x0 = SX, y0 = 780, w = EX - SX, h = 380; pill(c, x0 - 10, y0 - 66, w + 20, h + 150, a, "rgba(5,7,20,.62)");
  txt(c, "TASA DE FOTONES", x0 + 12, y0 - 18, 26, a, {ls: 4, color: CY}); txt(c, "representación esquemática", EX - 12, y0 - 18, 22, a, {f: "Inter", w: 400, color: MUTE, align: "right", shadow: false});
  const lim = y0 + 70; line(c, x0, lim, EX, lim, a * 0.95, MAG, 2, [10, 8]); txt(c, "LÍMITE DEL DETECTOR", EX - 8, lim - 10, 21, a, {align: "right", color: MAG, ls: 2, shadow: false});
  const p = cl((t - 74.4) / 4.0); const spikeX = x0 + w * 0.3; c.save(); c.globalAlpha *= a; c.beginPath(); c.rect(x0, y0 - 10, w, h + 20); c.clip();
  const base = y0 + h - 40; c.lineWidth = 4; c.strokeStyle = CY; c.beginPath(); let started = false;
  for (let i = 0; i <= 300; i++) { const q = i / 300; const x = x0 + w * q * Math.min(1, p * 1.15); if (q * 1.0 > 1) break; const xx = x0 + w * q; if (xx > x0 + w * p * 1.0) break; let v = 8 + 10 * Math.sin(q * 90) * (0.4 + q); const d = q - 0.3; if (d > 0) v += 520 * Math.exp(-d * 10) * (0.92 + 0.08 * Math.sin(q * 400)); let yy = base - v; if (yy < lim) yy = lim; if (!started) { c.moveTo(xx, yy); started = true; } else c.lineTo(xx, yy); }
  c.stroke(); c.restore();
  const sat = sm(0.3, 0.38, p); txt(c, "SATURADO", x0 + 24, lim + 54, 34, a * sat, {ls: 5, color: AMB}); body(c, ["la señal superó lo que podían medir"], x0 + 24, lim + 94, 25, a * sat, {color: MUTE});
  txt(c, "tiempo →", EX - 12, y0 + h + 42, 22, a, {f: "Inter", w: 400, color: MUTE, align: "right", shadow: false});
}

/* ---------------- cuenta de años solares (hero) ---------------- */
function heroNumbers(c, t, a) {
  const up = sm(56.4, 57.2, t); const grow = sm(57.2, 57.9, t);
  // 0,2 s
  const big = lerp(100, 150, grow); const alpha = a * Math.max(sm(56.3, 56.9, t), 0) * (1 - sm(63.0, 63.4, t));
  const sec = 0.2 * cl((t - 57.1) / 0.2); const label = (t < 57.1 ? "0.0" : sec.toFixed(1));
  scrim(c, 220, 520, alpha);
  txt(c, "EN APENAS", SX, 262, 28, alpha, {ls: 6, color: MUTE, f: "Inter", w: 400}); txt(c, label, SX - 4, 262 + big * 0.95, big, alpha, {color: INK, ls: -2}); txt(c, "SEGUNDOS", SX, 262 + big * 0.95 + 56, 30, alpha * sm(57.2, 57.8, t), {ls: 4, color: MAG});
  // años de energía solar
  const ya = a * sm(58.9, 59.6, t) * (1 - sm(63.0, 63.4, t)); if (ya > 0.001) {
    const yr = Math.floor(250000 * eo(60.5, 62.5, t) / 100) * 100; const s = yr.toLocaleString("es-MX").replace(/,/g, " ").replace(/ /g, " ");
    scrim(c, 1190, 1520, ya); txt(c, "= " + s, SX - 4, 1330, 118, ya, {color: AMB, ls: -2}); txt(c, "AÑOS DE ENERGÍA SOLAR", SX, 1392, 36, ya, {ls: 5, color: INK});
    body(c, ["Estimación original de 2005 · Hurley et al., Nature"], SX, 1446, 25, ya * sm(61.5, 62.2, t), {color: MUTE});
    // barra-calendario de años
    const p = eo(60.5, 62.5, t); line(c, SX, 1468, EX, 1468, ya * 0.35, "rgba(255,200,120,.35)", 5); line(c, SX, 1468, SX + (EX - SX) * p, 1468, ya, AMB, 5);
  }
}

/* ---------------- ruler de altura (ionosfera) ---------------- */
function ionoLabels(c, t, a, S) {
  const cam = S.iono.cam; const pts = [[0, "0 km", false], [6.0, "60 km", true], [7.6, "", false], [9.0, "90 km", true]];
  for (const [y, s, show] of pts) { const [x, yy, z] = proj(V(-3.2, y, -10), cam); if (z > 1 || yy < 120 || yy > 1560) continue; line(c, SX, yy, SX + 54, yy, a * 0.8, "rgba(190,205,255,.8)", 2); if (s) txt(c, s, SX + 66, yy + 8, 26, a, {f: "Inter", w: 400, color: MUTE, shadow: false}); }
  const [px, py, pz] = proj(V(0, 1.1, -5), cam); const vis1 = a * sm(79.9, 80.6, t) * (1 - sm(86.5, 87.2, t)); if (pz < 1) { txt(c, "TÚ", px, py - 28, 22, vis1, {align: "center", ls: 4, color: AMB}); arrowDown(c, px, py - 20, vis1 * 0.0); }
  const [lx, ly, lz] = proj(V(-3.2, 7.2, -10), cam); if (lz < 1 && ly > 140 && ly < 1500) { txt(c, "IONOSFERA", SX + 66, ly - 18, 40, a * sm(80.4, 81.4, t), {ls: 4, color: CY}); body(c, ["región de la atmósfera con partículas cargadas"], SX + 66, ly + 26, 24, a * sm(82.0, 83.0, t)); }
  const ion = sm(80.9, 84.0, t); txt(c, "IONIZACIÓN ↑", EX, 330, 30, a * ion * (1 - sm(87, 89, t)), {align: "right", ls: 4, color: MAG});
}

/* ---------------- línea de tiempo principal ---------------- */
export function drawOverlay(c, t, S) {
  c.save();
  // 1 · gancho
  { const a = vis(t, 0.35, 3.4, 0.5, 0.5); if (a > 0) { chip(c, "27 · DIC · 2004", SX, 210, a, {dot: AMB}); body(c, ["una noche cualquiera"], SX + 4, 318, 28, a); } }
  { const a = vis(t, 2.9, 5.0, 0.4, 0.4); if (a > 0) caption(c, "Una explosión invisible alcanzó la Tierra", a); }
  { const a = vis(t, 5.7, 9.6, 0.5, 0.5); if (a > 0) { caption(c, "Nadie vio el cielo incendiarse.", a * sm(5.7, 6.2, t) * (1 - sm(7.5, 7.9, t))); caption(c, "Nadie escuchó una detonación.", a * sm(8.2, 8.6, t)); } }
  // 2 · Tierra y detección
  { const a = vis(t, 10.7, 14.0, 0.4, 0.5); if (a > 0) { chip(c, "INSTRUMENTOS CIENTÍFICOS", SX, 210, a, {dot: CY}); body(c, ["algo apareció en sus registros"], SX + 4, 318, 28, a); } }
  { const a = vis(t, 14.2, 20.0, 0.5, 0.6); if (a > 0) { chip(c, "ORIGEN: DECENAS DE MILES DE AÑOS LUZ", SX, 210, a, {dot: MAG, size: 27}); const [x, y] = proj(V(0.62, 0.52, 0.2).normalize().multiplyScalar(11), S.earth.cam); body(c, ["radiación invisible · representación"], SX + 4, 316, 26, a); } }
  // 3 · estrella ordinaria y cadáver
  { const a = vis(t, 20.5, 22.7, 0.4, 0.4); if (a > 0) chip(c, "UNA ESTRELLA ORDINARIA", SX, 210, a, {dot: "#9cc4ff"}); const b = vis(t, 22.9, 24.7, 0.4, 0.3); if (b > 0) { chip(c, "EL CADÁVER DE UNA ESTRELLA", SX, 210, b, {dot: MAG}); } }
  { const a = vis(t, 23.7, 24.7, 0.2, 0.2); if (a > 0) caption(c, "provenía del cadáver de una", a); }
  // 4 · título SGR
  { const a = vis(t, 25.4, 30.5, 0.7, 0.6); if (a > 0) { scrim(c, 190, 560, a); txt(c, "SGR 1806-20", SX - 2, 330, 104, a, {ls: -2}); txt(c, "MAGNETAR", SX, 396, 38, a, {ls: 12, color: MAG}); body(c, ["constelación de Sagitario · Vía Láctea"], SX + 2, 450, 27, a * sm(26.5, 27.4, t)); } }
  // 5 · estrella masiva y colapso
  { const a = vis(t, 31.1, 33.2, 0.4, 0.3); if (a > 0) chip(c, "ESTRELLA MASIVA", SX, 210, a, {dot: AMB}); const b = vis(t, 33.3, 34.6, 0.2, 0.3); if (b > 0) chip(c, "EL NÚCLEO COLAPSA", SX, 210, b, {dot: MAG}); const d = vis(t, 34.6, 35.3, 0.2, 0.3); if (d > 0) chip(c, "EXPULSIÓN DE MATERIA", SX, 210, d, {dot: AMB}); }
  // 6 · 20 km sobre una ciudad
  { const a = vis(t, 36.3, 40.6, 0.6, 0.5); if (a > 0) {
    const ns = S.scale.NS; const cam = S.scale.cam; const [lx, ly] = proj(V(-10, ns.position.y, 0), cam); const [rx, ry] = proj(V(10, ns.position.y, 0), cam);
    line(c, lx, ly, rx, ry, a, "rgba(255,255,255,.92)", 3); line(c, lx, ly - 22, lx, ly + 22, a, "rgba(255,255,255,.92)", 3); line(c, rx, ry - 22, rx, ry + 22, a, "rgba(255,255,255,.92)", 3);
    txt(c, "≈ 20 km", (lx + rx) / 2, ly - 34, 64, a, {align: "center", ls: 1});
    chip(c, "UNA CIUDAD ENTERA, COMPRIMIDA EN UNA ESFERA", SX, 210, a * sm(36.6, 37.3, t), {dot: CY, size: 24, ls: 1.6});
  } }
  { const a = vis(t, 38.2, 40.5, 0.5, 0.4); if (a > 0) { scrim(c, 1210, 1520, a); txt(c, "MÁS MASA QUE EL SOL", SX, 1330, 50, a, {ls: 2}); body(c, ["El Sol es unas 70,000 veces más ancho."], SX + 2, 1386, 30, a * sm(38.9, 39.6, t)); } }
  // 7 · campos magnéticos
  { const a = vis(t, 41.0, 44.3, 0.5, 0.4); if (a > 0) { chip(c, "ALGO TODAVÍA MÁS INQUIETANTE", SX, 210, a, {dot: MAG}); } }
  { const a = vis(t, 44.9, 48.5, 0.5, 0.45); if (a > 0) { scrim(c, 1200, 1500, a); txt(c, "≈ 10¹⁵ GAUSS", SX, 1330, 92, a, {ls: -1}); body(c, ["intensidad estimada del campo magnético · fuente: NASA HEASARC"], SX + 2, 1384, 25, a * sm(45.6, 46.4, t)); } }
  { const a = vis(t, 49.0, 52.6, 0.5, 0.4); if (a > 0) { chip(c, "HIPÓTESIS", SX, 210, a, {dot: AMB}); body(c, ["Fractura global de la corteza", "y reconexión de líneas magnéticas", "(Hurley et al., Nature, 2005)"], SX + 4, 330, 30, a * sm(49.4, 50.2, t)); } }
  { const a = vis(t, 52.9, 56.8, 0.5, 0.35); if (a > 0) { chip(c, "LA TENSIÓN SE ACUMULA", SX, 210, a, {dot: MAG}); } }
  // 8 · hero
  heroNumbers(c, t, 1);
  { const a = vis(t, 57.6, 63.0, 0.5, 0.4); if (a > 0) { chip(c, "OBSERVADO: RÁFAGA DE RAYOS X Y GAMMA", SX, 210, a, {dot: CY, size: 25, ls: 1.8}); } }
  // 9 · parpadeo
  { const a = vis(t, 63.4, 68.35, 0.2, 0.35); if (a > 0) { c.save(); c.fillStyle = `rgba(2,3,10,${0.96 * a})`; c.fillRect(0, 0, W, H); c.restore(); c.save(); c.globalAlpha = 1; eye(c, t, a); c.restore(); scrim(c, 1230, 1500, a); txt(c, "UN PARPADEO: ≈ 0.1–0.4 s", SX, 1330, 46, a * sm(64.6, 65.3, t), {ls: 1}); body(c, ["la fase inicial de la erupción duró 0.2 s"], SX + 2, 1384, 28, a * sm(65.0, 65.8, t)); } }
  // 10 · viaje
  { const a = vis(t, 68.6, 74.2, 0.5, 0.4); if (a > 0) {
    const G = S.galaxy; const [mx, my, mz] = proj(G.Mpos, G.cam), [sx, sy, sz] = proj(G.Spos, G.cam);
    if (mz < 1 && mx > 60 && mx < 1020 && my > 200 && my < 1250) { chip(c, "SGR 1806-20", Math.min(mx + 30, 740), Math.max(my - 90, 200), a * sm(68.5, 69.2, t) * (1 - sm(70.6, 71.2, t)), {dot: MAG, size: 26}); }
    if (sz < 1 && sx > 60 && sx < 1020 && sy > 200 && sy < 1250) { chip(c, "SISTEMA SOLAR", Math.min(Math.max(sx - 180, 70), 700), Math.max(sy - 100, 200), a * sm(71.8, 72.6, t), {dot: AMB, size: 26}); }
    generations(c, t, a); } }
  // 11 · detección
  { const a = vis(t, 74.5, 79.7, 0.6, 0.5); if (a > 0) { chip(c, "INSTRUMENTOS EN ÓRBITA", SX, 200, a * 0, {}); detector(c, t, a); } }
  { const a = vis(t, 76.8, 79.4, 0.3, 0.3); if (a > 0) caption(c, "Varios instrumentos quedaron saturados", a, 1330); }
  // 12 · ionosfera
  { const a = vis(t, 80.0, 91.5, 0.5, 0.5); if (a > 0) { ionoLabels(c, t, a, S); } }
  { const a = vis(t, 84.2, 87.0, 0.5, 0.4); if (a > 0) { scrim(c, 1330, 1540, a); txt(c, "DECENAS DE KILÓMETROS SOBRE NUESTRAS CABEZAS", W / 2, 1450, 30, a, {align: "center", ls: 2}); } }
  { const a = vis(t, 87.5, 91.4, 0.6, 0.5); if (a > 0) { chip(c, "LA DISTANCIA DILUYE LA ENERGÍA", SX, 210, a, {dot: CY, size: 26, ls: 1.8}); const p = sm(87.6, 91.0, t); const x0 = SX, x1 = EX, y = 1330; line(c, x0, y, x1, y, a * 0.5, "rgba(170,180,255,.6)", 3); const g = c.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, "rgba(255,95,176,.95)"); g.addColorStop(1, "rgba(255,95,176,0)"); c.save(); c.globalAlpha *= a; c.fillStyle = g; c.fillRect(x0, y - 14, (x1 - x0), 28); c.restore(); txt(c, "SGR 1806-20", x0, y + 52, 24, a, {ls: 3, color: MAG, shadow: false}); txt(c, "TIERRA", x1, y + 52, 24, a, {ls: 3, color: CY, align: "right", shadow: false}); } }
  // 13 · hipótesis
  { const a = vis(t, 92.0, 93.8, 0.4, 0.4); if (a > 0) caption(c, "Pero aquí viene lo inquietante.", a, 1330); }
  { const a = vis(t, 93.8, 105.2, 0.5, 0.5); if (a > 0) { chip(c, "ESCENARIO HIPOTÉTICO · NO OCURRIÓ", SX, 210, a, {dot: AMB, size: 24, ls: 1.6}); } }
  { const a = vis(t, 94.2, 97.6, 0.4, 0.4); if (a > 0) { // colisión tachada
    const x = SX + 4, y = 1320; scrim(c, y - 90, y + 160, a); c.save(); c.globalAlpha *= a; c.fillStyle = "#aab0cc"; c.beginPath(); c.moveTo(x + 14, y - 32); c.lineTo(x + 46, y - 44); c.lineTo(x + 78, y - 24); c.lineTo(x + 70, y + 6); c.lineTo(x + 36, y + 14); c.lineTo(x + 8, y - 6); c.closePath(); c.fill(); c.restore(); txt(c, "COLISIÓN", x + 106, y, 42, a, {ls: 4}); line(c, x + 100, y - 14, x + 330, y - 14, a, MAG, 5); c.save(); c.strokeStyle = MAG; c.lineWidth = 6; c.globalAlpha *= a; c.beginPath(); c.moveTo(x - 6, y - 52); c.lineTo(x + 92, y + 22); c.stroke(); c.restore(); body(c, ["no es la única forma"], x + 4, y + 66, 30, a * sm(95.6, 96.4, t)); } }
  { const a = vis(t, 98.1, 105.0, 0.5, 0.4); if (a > 0) { const near = sm(98.4, 102.0, t); scrim(c, 1200, 1520, a); txt(c, "RADIACIÓN CERCANA", SX, 1296, 44, a, {ls: 3}); const x0 = SX, x1 = EX, y = 1366; line(c, x0, y, x1, y, a * 0.5, "rgba(170,180,255,.6)", 3); txt(c, "LEJANA", x0, y + 44, 22, a, {ls: 3, color: MUTE, shadow: false}); txt(c, "CERCANA", x1, y + 44, 22, a, {ls: 3, color: MAG, align: "right", shadow: false}); const mx = x0 + (x1 - x0) * near; c.save(); c.globalAlpha *= a; c.fillStyle = MAG; c.beginPath(); c.arc(mx, y, 13, 0, 6.2832); c.fill(); c.restore(); txt(c, "ATMÓSFERA DAÑADA", EX, 1470, 28, a * sm(103.2, 104.2, t), {align: "right", ls: 3, color: AMB}); } }
  // 14 · final
  { const a = vis(t, 105.7, 108.6, 0.5, 0.5); if (a > 0) chip(c, "LAS LUCES DE LA CIVILIZACIÓN MODERNA", SX, 210, a, {dot: AMB, size: 24, ls: 1.6}); const b = vis(t, 109.0, 112.0, 0.5, 0.5); if (b > 0) chip(c, "ANTES DE QUE EXISTIERAN", SX, 210, b, {dot: MAG}); }
  { const a = vis(t, 112.7, 118.4, 0.6, 0.5); if (a > 0) { const G = S.galaxy; const [mx, my, mz] = proj(G.Mpos, G.cam), [sx, sy, sz] = proj(G.Spos, G.cam); line(c, mx, my, sx, sy, a * 0.5, "rgba(255,255,255,.5)", 2, [8, 10]);
    if (mz < 1) chip(c, "HACE DECENAS DE MILES DE AÑOS", Math.min(Math.max(mx - 120, 70), 560), Math.max(my - 100, 200), a * sm(113, 113.8, t), {dot: MAG, size: 23, ls: 1.4}); if (sz < 1) chip(c, "LLEGADA · 27 DIC 2004", Math.min(Math.max(sx - 260, 70), 640), Math.min(sy + 56, 1300), a * sm(115.6, 116.4, t), {dot: AMB, size: 23, ls: 1.4}); } }
  { const a = vis(t, 118.7, 125.4, 0.6, 0.5); if (a > 0) { const P = S.pull; const info = [["Alfa Centauri", "luz de hace 4.4 años"], ["Sirio", "luz de hace 8.6 años"], ["Vega", "luz de hace 25 años"], ["Sol", "luz de hace 8 minutos"]]; P.lab.forEach(([n, p], i) => { const [x, y, z] = proj(p, P.cam); if (z > 1 || x < 70 || x > 1010 || y < 220 || y > 1480) return; const al = a * sm(119.2 + i * 0.35, 120.1 + i * 0.35, t); const rx = Math.min(x + 40, 680); txt(c, info[i][0].toUpperCase(), rx, y - 6, 30, al, {ls: 4}); txt(c, info[i][1], rx, y + 32, 26, al, {f: "Inter", w: 400, color: MUTE, shadow: false}); line(c, x + 14, y, rx - 8, y - 12, al * 0.5, "rgba(190,205,255,.6)", 1.5); }); } }
  { const a = vis(t, 119.0, 121.7, 0.4, 0.4); if (a > 0) caption(c, "El universo que observamos nunca es el presente", a, 1335); const b = vis(t, 122.3, 125.2, 0.4, 0.4); if (b > 0) caption(c, "Una colección de acontecimientos que ya sucedieron", b, 1335); }
  { const a = sm(125.45, 126.2, t) * (1 - sm(127.95, 128.3, t)); if (a > 0) { scrim(c, 1160, 1560, a); txt(c, "Y algunos de ellos", W / 2, 1320, 62, a, {align: "center", blur: 26}); txt(c, "todavía están en camino.", W / 2, 1396, 62, a * sm(126.3, 127.0, t), {align: "center", color: "#FFC8E6", blur: 26}); body(c, ["Ilustración conceptual. No se conoce ninguna explosión dirigida hacia la Tierra."], W / 2, 1476, 22, a * sm(126.9, 127.6, t) * 0.8, {align: "center", shadow: false}); } }
  { const a = sm(127.2, 127.8, t) * (1 - sm(128.1, 128.3, t)); if (a > 0) txt(c, "ARCHIVO NEXO", W / 2, 1530, 22, a * 0.85, {align: "center", ls: 9, color: "rgba(220,226,255,.8)", shadow: false}); }
  c.restore();
}
export {eye};
