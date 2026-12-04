// Archivo Nexo — Expedientes Abiertos 001 · composición determinista (render(t))
const W = 1080, H = 1920, CX = 510;            // CX = centro de la zona segura x 60–960
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const prog = (t, a, b) => clamp((t - a) / (b - a));
const eo = x => 1 - Math.pow(1 - clamp(x), 3);
const ei = x => Math.pow(clamp(x), 3);
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const lerp = (a, b, k) => a + (b - a) * k;
function RNG(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const IMG = {};
const PAL = {
  e1: { acc: '#e0a93f', dim: '#7a5a1e', bg: '#0b0805', ink: '#f1e3c4' },
  e2: { acc: '#78d4e0', dim: '#1f5766', bg: '#04090d', ink: '#dcefff' },
  e3: { acc: '#b79bff', dim: '#4a3585', bg: '#07050d', ink: '#efe8ff' },
};
const FM = '"Manrope"', FI = '"Inter"';

// ---------- utilidades de texto ----------
function T(txt, x, y, o = {}) {
  const { size = 48, font = FM, w = 700, color = '#fff', align = 'center', sp = 0, a = 1, maxW = 860, lh = 1.12, shadow = true, base = 'alphabetic' } = o;
  if (a <= 0.001) return 0;
  ctx.save(); ctx.globalAlpha *= a; ctx.font = `${font === FM ? w : 400} ${size}px ${font}`; ctx.textAlign = align; ctx.textBaseline = base;
  ctx.letterSpacing = sp + 'px'; ctx.fillStyle = color;
  if (shadow) { ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = size * .25; ctx.shadowOffsetY = 2; }
  const words = String(txt).split(' '); const lines = []; let cur = '';
  for (const wd of words) { const tt = cur ? cur + ' ' + wd : wd; if (ctx.measureText(tt).width > maxW && cur) { lines.push(cur); cur = wd; } else cur = tt; }
  lines.push(cur);
  lines.forEach((l, i) => ctx.fillText(l, x, y + i * size * lh));
  ctx.restore(); return lines.length * size * lh;
}
const fadeW = (t, a, b, f = .25) => Math.min(prog(t, a, a + f), 1 - prog(t, b - f, b)); // ventana con fundidos
function typed(txt, t, t0, cps = 28) { return txt.slice(0, Math.max(0, Math.floor((t - t0) * cps))); }

// ---------- fondos, grano, viñeta ----------
let grainTile;
function makeGrain() {
  grainTile = document.createElement('canvas'); grainTile.width = grainTile.height = 384;
  const g = grainTile.getContext('2d'), id = g.createImageData(384, 384), r = RNG(7);
  for (let i = 0; i < id.data.length; i += 4) { const v = r() * 255; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 34; }
  g.putImageData(id, 0, 0);
}
function grain(t) {
  const r = RNG(Math.floor(t * 24) + 1);
  ctx.save(); ctx.globalCompositeOperation = 'overlay';
  const ox = -r() * 384, oy = -r() * 384;
  for (let x = ox; x < W; x += 384) for (let y = oy; y < H; y += 384) ctx.drawImage(grainTile, x, y);
  ctx.restore();
}
function vignette(k = .75) {
  const g = ctx.createRadialGradient(W / 2, H / 2, H * .25, W / 2, H / 2, H * .72);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${k})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function fill(c) { ctx.fillStyle = c; ctx.fillRect(0, 0, W, H); }
function vgrad(c0, c1, y0 = 0, y1 = H) { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, c0); g.addColorStop(1, c1); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
function glow(x, y, r, col, a = 1) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col.replace('A', a)); g.addColorStop(1, col.replace('A', 0)); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); }
function beam(x, y, r, a = .96) { // oscuridad con agujero de luz
  const g = ctx.createRadialGradient(x, y, r * .08, x, y, r); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.55, `rgba(0,0,0,${a * .55})`); g.addColorStop(1, `rgba(0,0,0,${a})`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

// ---------- dibujo de imágenes reales ----------
function note(img, cx, cy, w, rot = 0, alpha = 1, dim = 1) {
  const h = w * img.height / img.width;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.globalAlpha *= alpha;
  ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.drawImage(img, -w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  if (dim < 1) { ctx.fillStyle = `rgba(0,0,0,${1 - dim})`; ctx.fillRect(-w / 2, -h / 2, w, h); }
  ctx.restore(); return h;
}
function lens(img, cx, cy, w, rot, fx, fy, rad, zoom, col) { // lupa sobre texto real: fx,fy en 0..1 de la nota
  const h = w * img.height / img.width, sx = fx * img.width, sy = fy * img.height, sr = rad / zoom * (img.width / w);
  const px = cx + (fx - .5) * w, py = cy + (fy - .5) * h; // sin rotación aplicada a la lupa (rot pequeño)
  ctx.save(); ctx.beginPath(); ctx.arc(px, py, rad, 0, 7); ctx.clip();
  ctx.drawImage(img, sx - sr, sy - sr, sr * 2, sr * 2, px - rad, py - rad, rad * 2, rad * 2);
  ctx.restore(); ctx.save(); ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(px, py, rad, 0, 7); ctx.stroke();
  ctx.strokeStyle = col; ctx.globalAlpha *= .5; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(px, py, rad + 14, 0, 7); ctx.stroke(); ctx.restore();
}
function noteScan(img, cx, cy, w, p, col, rot = 0) { // banda de escaneo + marcas por línea
  const h = w * img.height / img.width, y = cy - h / 2 + h * p;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.translate(-cx, -cy);
  const g = ctx.createLinearGradient(0, y - 90, 0, y + 4); g.addColorStop(0, col.replace('A', 0)); g.addColorStop(1, col.replace('A', .38));
  ctx.fillStyle = g; ctx.fillRect(cx - w / 2, y - 90, w, 94);
  ctx.fillStyle = col.replace('A', 1); ctx.fillRect(cx - w / 2 - 14, y, w + 28, 3);
  const n = 17; ctx.fillStyle = col.replace('A', .75);
  for (let i = 0; i < n; i++) { const yy = cy - h / 2 + h * (.08 + .86 * i / (n - 1)); if (yy < y) ctx.fillRect(cx - w / 2 - 30, yy, 16, 3); }
  ctx.restore();
}

const FBI = location.hash !== '#nofbi';
function photo(k, cx, cy, h, a = 1, gray = 0) {
  const im = IMG[k], w = h * im.width / im.height; ctx.save(); ctx.globalAlpha *= a; ctx.filter = `grayscale(${gray}) contrast(1.05)`;
  ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 14; ctx.fillStyle = '#f2efe8'; ctx.fillRect(cx - w / 2 - 8, cy - h / 2 - 8, w + 16, h + 16); ctx.shadowColor = 'transparent'; ctx.drawImage(im, cx - w / 2, cy - h / 2, w, h); ctx.restore(); return w;
}
// ---------- objetos vectoriales (recreación) ----------
function rr(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
function car(x, y, s, col, lights = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = col;
  rr(-150, -40, 300, 56, 18); ctx.fill(); ctx.beginPath(); ctx.moveTo(-95, -40); ctx.lineTo(-62, -84); ctx.lineTo(70, -84); ctx.lineTo(108, -40); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#050607'; [-98, 98].forEach(wx => { ctx.beginPath(); ctx.arc(wx, 18, 26, 0, 7); ctx.fill(); });
  ctx.fillStyle = 'rgba(160,190,210,.12)'; ctx.beginPath(); ctx.moveTo(-80, -44); ctx.lineTo(-56, -78); ctx.lineTo(0, -78); ctx.lineTo(0, -44); ctx.fill(); ctx.beginPath(); ctx.moveTo(10, -44); ctx.lineTo(10, -78); ctx.lineTo(64, -78); ctx.lineTo(96, -44); ctx.fill();
  if (lights) { ctx.fillStyle = `rgba(255,244,210,${lights})`; ctx.beginPath(); ctx.arc(150, -14, 9, 0, 7); ctx.fill(); }
  ctx.restore();
}
function house(x, y, s, lit, col = '#0a1218') { // fachada recreada de barrio residencial
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = col;
  ctx.fillRect(-300, -250, 600, 250); ctx.beginPath(); ctx.moveTo(-340, -250); ctx.lineTo(0, -430); ctx.lineTo(340, -250); ctx.closePath(); ctx.fill();
  ctx.fillRect(-300, -20, 330, 20); // porche
  [[-250, -190], [150, -190], [-250, -90]].forEach(([wx, wy], i) => { ctx.fillStyle = lit[i] ? 'rgba(255,200,120,.9)' : 'rgba(110,150,170,.12)'; ctx.fillRect(wx, wy, 90, 70); ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.fillRect(wx + 43, wy, 4, 70); ctx.fillRect(wx, wy + 33, 90, 4); });
  ctx.fillStyle = '#05090d'; ctx.fillRect(-60, -150, 100, 150); ctx.restore();
}
function trees(r, y, col, n) { ctx.fillStyle = col; for (let i = 0; i < n; i++) { const x = r() * W, h = 260 + r() * 360; ctx.beginPath(); ctx.ellipse(x, y - h * .5, 70 + r() * 70, h * .5, 0, 0, 7); ctx.fill(); ctx.fillRect(x - 8, y - h * .3, 16, h * .3); } }
function bag(x, y, s, col) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = col; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(0, -60, 55, Math.PI, 0); ctx.stroke(); ctx.fillStyle = col; rr(-95, -60, 190, 150, 26); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,.08)'; rr(-95, -60, 190, 40, 20); ctx.fill(); ctx.restore(); }
function keys(x, y, s, col, rot = 0) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(0, 0, 38, 0, 7); ctx.stroke();
  for (let i = 0; i < 3; i++) { ctx.save(); ctx.rotate(.5 + i * .5); ctx.fillRect(34, -10, 150 - i * 10, 20); ctx.fillRect(130 - i * 10, 10, 14, 26); ctx.fillRect(100 - i * 10, 10, 12, 20); ctx.restore(); } ctx.restore(); }
function bills(x, y, s, col) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); for (let i = 0; i < 4; i++) { ctx.save(); ctx.rotate((i - 1.5) * .09); ctx.fillStyle = col; rr(-120, -60 + i * 6, 240, 120, 8); ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 3; ctx.strokeRect(-104, -44 + i * 6, 208, 88); ctx.beginPath(); ctx.arc(0, i * 6, 24, 0, 7); ctx.stroke(); ctx.restore(); } ctx.restore(); }
function bowl(x, y, s, col) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = col; ctx.beginPath(); ctx.ellipse(0, 0, 130, 36, 0, 0, 7); ctx.fill(); ctx.fillStyle = 'rgba(0,0,0,.45)'; ctx.beginPath(); ctx.ellipse(0, -4, 104, 24, 0, 0, 7); ctx.fill();
  ctx.fillStyle = col; [[-40, -110], [0, -130], [40, -110]].forEach(([a, b]) => { ctx.beginPath(); ctx.ellipse(a, b, 14, 20, 0, 0, 7); ctx.fill(); }); ctx.beginPath(); ctx.ellipse(0, -80, 28, 24, 0, 0, 7); ctx.fill(); ctx.restore(); }
function chain(x0, y0, x1, y1, sag, links, col, ph = 1) { // collar dorado
  const n = Math.floor(links * ph);
  for (let i = 0; i <= n; i++) { const u = i / links, x = lerp(x0, x1, u), y = lerp(y0, y1, u) + Math.sin(u * Math.PI) * sag;
    ctx.save(); ctx.translate(x, y); ctx.rotate(i % 2 ? .6 : -.6 + Math.atan2(y1 - y0, x1 - x0));
    const g = ctx.createLinearGradient(-9, -5, 9, 5); g.addColorStop(0, '#fff2b0'); g.addColorStop(.5, col); g.addColorStop(1, '#6b4a10'); ctx.strokeStyle = g; ctx.lineWidth = 4.5; ctx.beginPath(); ctx.ellipse(0, 0, 11, 6, 0, 0, 7); ctx.stroke(); ctx.restore(); } }
function heart(x, y, s, col, shine) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(0, 40); ctx.bezierCurveTo(-90, -20, -50, -80, 0, -34); ctx.bezierCurveTo(50, -80, 90, -20, 0, 40); ctx.closePath();
  const g = ctx.createLinearGradient(-60, -60, 60, 50); g.addColorStop(0, '#fff3b8'); g.addColorStop(.45, col); g.addColorStop(1, '#6b4a10'); ctx.fillStyle = g; ctx.shadowColor = 'rgba(255,200,80,.5)'; ctx.shadowBlur = 40; ctx.fill(); ctx.shadowBlur = 0;
  ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 0, 0, 0, 7); ctx.stroke();
  ctx.globalCompositeOperation = 'lighter'; const sx = lerp(-80, 80, shine); const sg = ctx.createLinearGradient(sx - 22, 0, sx + 22, 0); sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(.5, 'rgba(255,255,255,.7)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.clip(); ctx.fillStyle = sg; ctx.fillRect(-100, -100, 200, 160); ctx.restore();
}
function flame(x, y, s, t, seed = 1) { // fuego procedural
  const r = RNG(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 14; i++) { const ph = r() * 6.28, fl = .7 + .3 * Math.sin(t * (9 + r() * 6) + ph), xx = x + (r() - .5) * 160 * s, rad = (70 + r() * 90) * s * fl;
    glow(xx, y - (30 + r() * 80) * s * fl, rad, 'rgba(255,' + (90 + (r() * 90 | 0)) + ',20,A)', .5); }
  ctx.restore();
}
function embers(t, seed, x, y, n, spread) { const r = RNG(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const sp = .3 + r() * .7, ph = r(), u = (t * sp * .35 + ph) % 1, ex = x + (r() - .5) * spread + Math.sin(u * 9 + i) * 24, ey = y - u * 700 * (.6 + r() * .6); ctx.fillStyle = `rgba(255,${120 + (r() * 100 | 0)},40,${(1 - u) * .85})`; ctx.fillRect(ex, ey, 3, 3); } ctx.restore(); }
function dust(t, seed, n, a = .35) { const r = RNG(seed); ctx.save(); for (let i = 0; i < n; i++) { const x = (r() * W + Math.sin(t * .4 + i) * 30 + t * 6 * (r() - .3)) % W, y = (r() * H - t * 12 * r() + H * 4) % H; ctx.fillStyle = `rgba(255,255,255,${a * r()})`; ctx.beginPath(); ctx.arc(x < 0 ? x + W : x, y, 1 + r() * 2, 0, 7); ctx.fill(); } ctx.restore(); }

// ---------- escenas ----------
const S = [];
const scene = (a, b, fn) => S.push({ a, b, fn });

// HOOK A · pasillo, puerta que se abre, linterna
scene(0, 4.02, (t) => {
  const u = t / 4.02, z = 1 + .16 * u; ctx.save(); ctx.translate(W / 2, 900); ctx.scale(z, z); ctx.translate(-W / 2, -900);
  const bx0 = 380, bx1 = 700, by0 = 640, by1 = 1270;
  vgrad('#05080b', '#0b1117'); const poly = (pts, fillS) => { ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); ctx.fillStyle = fillS; ctx.fill(); };
  poly([[-300, -300], [W + 300, -300], [bx1, by0], [bx0, by0]], '#111a22'); poly([[-300, H + 300], [W + 300, H + 300], [bx1, by1], [bx0, by1]], '#18232d');
  poly([[-300, -300], [bx0, by0], [bx0, by1], [-300, H + 300]], '#16212b'); poly([[W + 300, -300], [bx1, by0], [bx1, by1], [W + 300, H + 300]], '#16212b');
  ctx.fillStyle = '#0a1015'; ctx.fillRect(bx0, by0, bx1 - bx0, by1 - by0);
  const open = eio(prog(t, .5, 2.6)); const dx0 = 460, dx1 = 620, dy0 = 760;
  // luz detrás de la puerta
  const lg = ctx.createLinearGradient(0, dy0, 0, by1); lg.addColorStop(0, `rgba(255,214,150,${.15 + .85 * open})`); lg.addColorStop(1, `rgba(255,170,90,${.1 + .5 * open})`); ctx.fillStyle = lg; ctx.fillRect(dx0, dy0, dx1 - dx0, by1 - dy0);
  // derrame de luz sobre el suelo
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const sp = ctx.createLinearGradient(0, by1, 0, H); sp.addColorStop(0, `rgba(255,190,110,${.38 * open})`); sp.addColorStop(1, 'rgba(255,190,110,0)');
  ctx.fillStyle = sp; ctx.beginPath(); ctx.moveTo(dx0, by1); ctx.lineTo(dx1, by1); ctx.lineTo(W * .8, H + 200); ctx.lineTo(W * .2, H + 200); ctx.fill(); ctx.restore();
  // hoja de la puerta
  const pw = (dx1 - dx0) * (1 - open * .92); ctx.fillStyle = '#05080b'; ctx.fillRect(dx0, dy0, pw, by1 - dy0); ctx.fillStyle = 'rgba(255,255,255,.04)'; ctx.fillRect(dx0 + 6, dy0 + 10, Math.max(0, pw - 12), 4);
  ctx.restore();
  const fx = W / 2 + Math.sin(t * 1.7) * 150 + Math.sin(t * 6) * 8, fy = 1100 + Math.cos(t * 1.3) * 90;
  ctx.save(); beam(fx, fy, 700, .8); ctx.restore(); dust(t, 3, 70, .5);
  T('ARCHIVO NEXO', CX, 230, { size: 34, sp: 14, color: 'rgba(255,255,255,.8)', a: prog(t, .3, 1.2) });
  T('EXPEDIENTES ABIERTOS · 001', CX, 285, { size: 26, font: FI, sp: 8, color: PAL.e1.acc, a: prog(t, .6, 1.5) });
  T('Recreación ambiental', CX, 1510, { size: 22, font: FI, sp: 3, color: 'rgba(255,255,255,.55)', a: prog(t, 1.5, 2.2) * (1 - prog(t, 3.5, 4)), shadow: false });
});

// HOOK B · el haz revela la nota real
scene(4.02, 9.32, (t) => {
  const u = t - 4.02; fill('#030303'); const k = eo(prog(u, 0, 1.2));
  note(IMG.n1, 520, 900, 800, -.02 + Math.sin(u * .5) * .006, 1, .8); ctx.save(); ctx.globalAlpha = .0; ctx.restore();
  const lx = 520 + Math.sin(u * 1.1) * 280 * (1 - prog(u, 3.2, 5)), ly = 760 + u * 70 + Math.cos(u * .9) * 90;
  const a = lerp(1, .78, prog(u, 3.2, 5.3)); beam(lx, ly, lerp(520, 1100, prog(u, 3.3, 5.3)), a);
  T('UNA DE LAS DOS NOTAS', CX, 1385, { size: 30, sp: 8, color: PAL.e1.acc, a: fadeW(u, .5, 5.2), font: FM, w: 700 });
  T('HALLADAS EN SUS BOLSILLOS · FBI', CX, 1432, { size: 26, font: FI, sp: 5, color: 'rgba(255,255,255,.78)', a: fadeW(u, .8, 5.2) });
  T('Documento original publicado por el FBI (2011)', CX, 1494, { size: 22, font: FI, color: 'rgba(255,255,255,.5)', a: fadeW(u, 1.4, 5.2), shadow: false });
});

// HOOK C · tres expedientes, tres identidades
scene(9.32, 15.5, (t) => {
  const u = t - 9.32; fill('#050505');
  const rows = [
    { n: '01', ti: 'EL CÓDIGO DEL\nHOMBRE MUERTO', sub: 'MISURI · 1999', p: PAL.e1, g0: '#2b1d07', g1: '#0b0805' },
    { n: '02', ti: 'LAS TRES\nDESAPARECIDAS', sub: 'SPRINGFIELD · 1992', p: PAL.e2, g0: '#0a2530', g1: '#04090d' },
    { n: '03', ti: 'LA MUJER SIN\nIDENTIDAD', sub: 'ÁMSTERDAM · 1998', p: PAL.e3, g0: '#241846', g1: '#07050d' },
  ];
  rows.forEach((r, i) => {
    const st = .25 + i * .85, k = eo(prog(u, st, st + .7)), y0 = 190 + i * 450, h = 420, xo = (1 - k) * (i % 2 ? 1100 : -1100);
    ctx.save(); ctx.translate(xo, 0); const g = ctx.createLinearGradient(0, y0, W, y0 + h); g.addColorStop(0, r.g0); g.addColorStop(1, r.g1); ctx.fillStyle = g; ctx.fillRect(0, y0, W, h);
    ctx.fillStyle = r.p.acc; ctx.fillRect(0, y0, 10, h); ctx.restore();
    T(r.n, 112, y0 + 290, { size: 210, align: 'left', color: r.p.acc, a: k * .95 });
    r.ti.split('\n').forEach((l, j) => T(l, 420, y0 + 160 + j * 62, { size: 54, align: 'left', color: '#fff', a: k, maxW: 560 }));
    T(r.sub, 422, y0 + 280, { size: 26, font: FI, sp: 6, align: 'left', color: r.p.acc, a: k });
    if (u > st + .7) { ctx.save(); ctx.globalAlpha = (1 - prog(u, st + .7, st + 1.1)) * .5; ctx.fillStyle = r.p.acc; ctx.fillRect(0, y0, W, h); ctx.restore(); }
  });
  T('DÉCADAS DESPUÉS · SIN RESPUESTA', CX, 1580, { size: 28, sp: 8, color: 'rgba(255,255,255,.85)', a: prog(u, 3.2, 4) * (1 - prog(u, 5.8, 6.18)) });
});

// ============ EXPEDIENTE 01 ============
function titleCard(t, a, b, n, l1, l2, loc, P, bk) {
  const u = t - a, d = b - a; fill(P.bg); if (bk) { bk(t, u); ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.fillRect(0, 0, W, H); } dust(t, 11, 40, .25);
  const k = eo(prog(u, .05, .8)); ctx.fillStyle = P.acc; ctx.fillRect(CX - 420, 840, 840 * k, 3);
  T('EXPEDIENTE ' + n, CX, 800, { size: 32, sp: 14, color: P.acc, a: prog(u, .1, .6) });
  const jit = u < .5 ? (Math.random() * 0) : 0;
  T(l1, CX, 960, { size: 76, a: prog(u, .3, .9), color: '#fff' }); T(l2, CX, 1048, { size: 76, a: prog(u, .5, 1.1), color: '#fff' });
  T(loc, CX, 1150, { size: 30, font: FI, sp: 10, color: P.acc, a: prog(u, 1, 1.6) });
  ctx.fillStyle = P.acc; ctx.fillRect(CX - 420, 1196, 840 * k, 2); vignette(.6);
}
scene(15.5, 18.72, (t) => titleCard(t, 15.5, 18.72, '01', 'EL CÓDIGO DEL', 'HOMBRE MUERTO', 'MISURI · 1999', PAL.e1, (t, u) => { ctx.save(); ctx.globalAlpha = .9; note(IMG.n2, 560 - u * 25, 960 + u * 20, 1900, -.1 + u * .01, 1, .38); ctx.restore(); }));

// E1-A · el campo, marcador de evidencia
scene(18.72, 27.72, (t) => {
  const u = t - 18.72, z = 1 + u * .012; ctx.save(); ctx.translate(W / 2, 1000); ctx.scale(z, z); ctx.translate(-W / 2, -1000);
  vgrad('#0b0a08', '#2a2012', 0, 1180); const sg = ctx.createRadialGradient(780, 640, 10, 780, 640, 360); sg.addColorStop(0, 'rgba(230,200,140,.55)'); sg.addColorStop(1, 'rgba(230,200,140,0)'); ctx.fillStyle = sg; ctx.fillRect(0, 300, W, 700);
  ctx.fillStyle = 'rgba(235,215,170,.8)'; ctx.beginPath(); ctx.arc(780, 640, 38, 0, 7); ctx.fill();
  const r0 = RNG(5); trees(r0, 1120, '#080706', 7);
  ctx.fillStyle = '#0a0907'; ctx.fillRect(0, 1100, W, H);
  const r = RNG(21); ctx.lineWidth = 2.5; for (let i = 0; i < 520; i++) { const x = r() * (W + 60) - 30, y = 1080 + r() * 800, h = 50 + (y - 1080) * .35 + r() * 40, sw = Math.sin(t * 1.2 + x * .01 + r() * 6) * (10 + (y - 1080) * .02);
    ctx.strokeStyle = `rgba(${60 + r() * 50 | 0},${50 + r() * 30 | 0},${24},${.55 + r() * .4})`; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + sw * .4, y - h * .5, x + sw, y - h); ctx.stroke(); }
  // marcador de evidencia
  const mk = eo(prog(u, 4.2, 5.2)); if (mk > 0) { ctx.save(); ctx.translate(500, 1250 - (1 - mk) * 80); ctx.globalAlpha = mk; ctx.fillStyle = '#e0a93f'; ctx.beginPath(); ctx.moveTo(-60, 0); ctx.lineTo(60, 0); ctx.lineTo(24, -120); ctx.lineTo(-24, -120); ctx.fill(); ctx.fillStyle = '#1a1205'; ctx.font = '700 62px Manrope'; ctx.textAlign = 'center'; ctx.fillText('1', 0, -34); ctx.restore(); glow(500, 1170, 260, 'rgba(255,190,80,A)', .22 * mk); }
  ctx.restore(); dust(t, 9, 60, .4); vignette(.8);
  T('30 · JUN · 1999', CX, 360, { size: 54, color: PAL.e1.acc, sp: 8, a: fadeW(u, 0.8, 6.2) });
  T('CAMPO DE MISURI', CX, 420, { size: 26, font: FI, sp: 10, color: '#fff', a: fadeW(u, 1.2, 6.2) });
  T('41 AÑOS', CX, 1480, { size: 66, color: '#fff', sp: 6, a: fadeW(u, 5.4, 9.0) }); T('Recreación ambiental · no se muestra el hallazgo', CX, 1530, { size: 21, font: FI, color: 'rgba(255,255,255,.5)', a: fadeW(u, 5.8, 9.0), shadow: false });
});

// E1-B · los bolsillos: las notas emergen
scene(27.72, 32.04, (t) => {
  const u = t - 27.72; vgrad('#14100b', '#060504'); const r = RNG(2);
  for (let i = 0; i < 900; i++) { ctx.fillStyle = `rgba(${40 + r() * 40 | 0},${34 + r() * 30 | 0},${28 + r() * 24 | 0},${.1 + r() * .25})`; ctx.fillRect(r() * W, r() * H, 3 + r() * 20, 1.5); }
  ctx.strokeStyle = 'rgba(0,0,0,.7)'; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(60, 760); ctx.lineTo(W - 60, 760); ctx.stroke();
  ctx.setLineDash([16, 12]); ctx.strokeStyle = 'rgba(210,170,100,.28)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(60, 774); ctx.lineTo(W - 60, 774); ctx.stroke(); ctx.setLineDash([]);
  const k1 = eo(prog(u, .5, 2.1)), k2 = eo(prog(u, 1.4, 3.0));
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, 770); ctx.clip();
  note(IMG.n1, 360, 770 - k1 * 700 + 640, 520, -.09, 1); note(IMG.n2, 690, 770 - k2 * 760 + 640, 520, .08, 1); ctx.restore();
  ctx.fillStyle = '#0a0806'; ctx.fillRect(0, 770, W, 1200); const g = ctx.createLinearGradient(0, 760, 0, 900); g.addColorStop(0, 'rgba(0,0,0,.6)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 770, W, 130);
  vignette(.7);
  T('DOS NOTAS', CX, 1030, { size: 78, a: prog(u, 1.4, 2.0), sp: 4 }); T('EN SUS BOLSILLOS', CX, 1104, { size: 40, sp: 10, color: PAL.e1.acc, a: prog(u, 1.8, 2.4) });
});

// E1-C · primera nota: lupa + escaneo
scene(32.04, 38.16, (t) => {
  const u = t - 32.04, d = 6.12; vgrad('#0e0b07', '#050403'); dust(t, 4, 40, .3);
  const sw = lerp(820, 880, u / d), rot = -.015; note(IMG.n1, 520, 840, sw, rot, 1, .8);
  const ph = eio(prog(u, .4, 5.6)); noteScan(IMG.n1, 520, 840, sw, ph, 'rgba(224,169,63,A)', rot);
  const fy = .12 + ph * .74; lens(IMG.n1, 520, 840, sw, 0, .5 + Math.sin(u * 2) * .18, fy, 170, 2.6, PAL.e1.acc);
  vignette(.6);
  T('NOTA 1', 100, 190, { size: 28, sp: 10, align: 'left', color: PAL.e1.acc, a: fadeW(u, .1, d) }); T('Fuente: FBI · dominio público', 100, 232, { size: 21, font: FI, align: 'left', color: 'rgba(255,255,255,.55)', a: fadeW(u, .2, d), shadow: false });
  T('MÁS DE 30 LÍNEAS', CX, 1440, { size: 52, a: fadeW(u, 1.8, d, .3) }); T('letras · números · caracteres', CX, 1496, { size: 26, font: FI, sp: 6, color: PAL.e1.acc, a: fadeW(u, 2.2, d, .3) });
});
// E1-C2 · segunda nota + contador
scene(38.16, 44.34, (t) => {
  const u = t - 38.16, d = 6.18; vgrad('#0e0b07', '#050403'); dust(t, 5, 40, .3);
  const sw = lerp(880, 820, u / d), rot = .014; note(IMG.n2, 520, 840, sw, rot, 1, .8);
  const ph = eio(prog(u, .3, 5.4)); noteScan(IMG.n2, 520, 840, sw, ph, 'rgba(224,169,63,A)', rot);
  lens(IMG.n2, 520, 840, sw, 0, .5 - Math.sin(u * 1.7) * .2, .12 + ph * .74, 170, 2.6, PAL.e1.acc); vignette(.6);
  T('NOTA 2', 100, 190, { size: 28, sp: 10, align: 'left', color: PAL.e1.acc, a: fadeW(u, .1, d) });
  const cnt = Math.min(31, Math.floor(eo(prog(u, .3, 5.2)) * 31)); T(cnt >= 31 ? '30+' : String(cnt).padStart(2, '0'), 150, 1470, { size: 120, align: 'left', color: PAL.e1.acc });
  T('LÍNEAS', 330, 1420, { size: 30, sp: 8, align: 'left' }); T('EXAMINADAS', 330, 1462, { size: 30, sp: 8, align: 'left', color: 'rgba(255,255,255,.6)' });
  T('«aparentemente cifrados»', CX, 1534, { size: 24, font: FI, color: 'rgba(255,255,255,.55)', a: prog(u, 1.4, 2.2), shadow: false });
});
// E1-D · años de análisis: línea de tiempo 1999 → 2011
scene(44.34, 49.8, (t) => {
  const u = t - 44.34, d = 5.46; fill('#070605'); ctx.save(); ctx.globalAlpha = .35; note(IMG.n1, 300, 760, 560, -.12 + u * .01, 1, .55); note(IMG.n2, 760, 1000, 560, .1 - u * .01, 1, .55); ctx.restore(); vignette(.85);
  const p = eio(prog(u, .2, 4.8)), y = 960, x0 = 110, x1 = 910;
  ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.fillRect(x0, y, x1 - x0, 3); ctx.fillStyle = PAL.e1.acc; ctx.fillRect(x0, y - 1, (x1 - x0) * p, 5);
  for (let i = 0; i <= 12; i++) { const x = lerp(x0, x1, i / 12); ctx.fillStyle = i / 12 <= p ? PAL.e1.acc : 'rgba(255,255,255,.3)'; ctx.fillRect(x, y - (i % 4 == 0 ? 22 : 11), 3, (i % 4 == 0 ? 44 : 22)); }
  const yr = 1999 + Math.round(p * 12); T(String(yr), CX, 800, { size: 190, color: '#fff' });
  ctx.beginPath(); ctx.fillStyle = PAL.e1.acc; const cx = lerp(x0, x1, p); ctx.moveTo(cx, y + 18); ctx.lineTo(cx - 14, y + 48); ctx.lineTo(cx + 14, y + 48); ctx.fill();
  T('AÑOS DE ANÁLISIS', CX, 1130, { size: 42, sp: 12, a: fadeW(u, .5, d) }); T('distintas técnicas · sin solución', CX, 1186, { size: 26, font: FI, sp: 6, color: PAL.e1.acc, a: fadeW(u, 1.2, d) });
});
// E1-E · desde niño
scene(49.8, 54.12, (t) => {
  const u = t - 49.8, d = 4.32; vgrad('#0d0a06', '#050403'); const sw = 1500; note(IMG.n2, 520 - u * 18, 700 + u * 22, sw, -.03, 1, .9);
  ctx.fillStyle = 'rgba(0,0,0,.62)'; ctx.fillRect(0, 0, W, H); const hl = prog(u, .3, 2.6);
  lens(IMG.n2, 520, 900, 820, 0, .35 + hl * .3, .28 + hl * .1, 230, 3, PAL.e1.acc); vignette(.75);
  T('SEGÚN SUS FAMILIARES', CX, 300, { size: 34, sp: 10, color: PAL.e1.acc, a: fadeW(u, .1, d) });
  T('escribía mensajes en código desde niño', CX, 360, { size: 38, font: FI, a: fadeW(u, .5, d), maxW: 800 });
  T('NADIE SABÍA\nINTERPRETARLOS'.split('\n')[0], CX, 1340, { size: 64, a: prog(u, 2.2, 2.9) }); T('INTERPRETARLOS', CX, 1414, { size: 64, a: prog(u, 2.6, 3.2) });
});
// E1-F · 2011, el FBI pide ayuda
scene(54.12, 63.82, (t) => {
  const u = t - 54.12, d = 9.7; fill('#060504'); ctx.save(); ctx.globalAlpha = .55; note(IMG.n1, 480 - u * 6, 960, 1700, -.08 + u * .004, 1, .3); ctx.restore(); dust(t, 8, 50, .3);
  const yv = 1999 + Math.floor(eo(prog(u, 0, 1.6)) * 12); T(String(yv), CX, 620, { size: 250, color: u > 1.7 ? PAL.e1.acc : '#fff', a: 1 });
  T('EL FBI PUBLICA LAS NOTAS', CX, 760, { size: 44, a: prog(u, 3.9, 4.5) }); T('Y PIDE AYUDA AL PÚBLICO', CX, 822, { size: 44, color: PAL.e1.acc, a: prog(u, 4.3, 4.9) });
  const k = eo(prog(u, 4.4, 5.6)); ctx.save(); ctx.globalAlpha = k; note(IMG.n1, 300, 1230 + (1 - k) * 120, 440, -.05, 1, .8); note(IMG.n2, 720, 1230 + (1 - k) * 160, 440, .05, 1, .8); ctx.restore();
  const pulse = (u * 1.4) % 1; ctx.save(); ctx.strokeStyle = PAL.e1.acc; ctx.globalAlpha = (1 - pulse) * k * .7; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(CX, 1230, 120 + pulse * 380, 0, 7); ctx.stroke(); ctx.restore();
  T('2011 · SOLICITUD DE AYUDA PÚBLICA', CX, 1520, { size: 24, font: FI, sp: 5, color: 'rgba(255,255,255,.6)', a: prog(u, 5.4, 6), shadow: false }); vignette(.7);
});
// E1-G · dónde había estado / sin solución confirmada
scene(63.82, 73.64, (t) => {
  const u = t - 63.82, d = 9.82; fill('#060504'); ctx.save(); ctx.globalAlpha = .5; note(IMG.n2, 600 + u * 6, 900, 1700, .07, 1, .28); ctx.restore(); const r = RNG(14);
  ctx.save(); ctx.strokeStyle = 'rgba(224,169,63,.1)'; ctx.lineWidth = 1; for (let x = 0; x < W; x += 60) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 60) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } ctx.restore();
  // ruta de puntos que se interrumpe: sus últimas horas, ubicación desconocida
  const pts = []; let px = 140, py = 1260; for (let i = 0; i < 26; i++) { px += 24 + r() * 26; py += (r() - .62) * 70; pts.push([px, py]); }
  const nshow = Math.floor(eo(prog(u, .3, 3.6)) * pts.length); ctx.strokeStyle = PAL.e1.acc; ctx.lineWidth = 3; ctx.setLineDash([2, 12]); ctx.lineCap = 'round'; ctx.beginPath(); pts.slice(0, nshow).forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); ctx.setLineDash([]);
  pts.slice(0, nshow).forEach(([x, y], i) => { ctx.fillStyle = i == nshow - 1 ? '#fff' : PAL.e1.acc; ctx.beginPath(); ctx.arc(x, y, i == nshow - 1 ? 8 : 4, 0, 7); ctx.fill(); });
  if (nshow > 1) { const [lx, ly] = pts[nshow - 1]; for (let i = 0; i < 3; i++) { const q = ((u * 1.2 + i / 3) % 1); ctx.strokeStyle = `rgba(255,255,255,${(1 - q) * .6})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(lx, ly, 10 + q * 60, 0, 7); ctx.stroke(); } }
  if (nshow >= pts.length) { const [lx, ly] = pts[pts.length - 1]; T('?', lx + 90, ly + 40, { size: 190, color: PAL.e1.acc, a: prog(u, 3.6, 4.2) }); }
  T('¿DÓNDE HABÍA ESTADO', CX, 330, { size: 56, a: fadeW(u, .1, 4.8) }); T('ANTES DE MORIR?', CX, 396, { size: 56, color: PAL.e1.acc, a: fadeW(u, .4, 4.8) });
  T('Los investigadores consideraban que el contenido podría revelarlo', CX, 470, { size: 25, font: FI, color: 'rgba(255,255,255,.65)', a: fadeW(u, 1.2, 4.8), maxW: 780, shadow: false });
  const st = eo(prog(u, 4.9, 5.4)); if (st > 0) { ctx.save(); ctx.translate(CX, 1000); ctx.rotate(-.07); ctx.scale(1.4 - .4 * st, 1.4 - .4 * st); ctx.globalAlpha = st; ctx.strokeStyle = '#d6533b'; ctx.lineWidth = 6; ctx.strokeRect(-380, -120, 760, 240); ctx.fillStyle = '#d6533b'; ctx.font = '700 58px Manrope'; ctx.textAlign = 'center'; ctx.fillText('SIN SOLUCIÓN PÚBLICA', 0, -6); ctx.fillText('CONFIRMADA', 0, 62); ctx.restore(); }
  vignette(.7);
});
// E1-H · pregunta final
scene(73.64, 74.18, (t) => { const u = t - 73.64; fill('#050403'); note(IMG.n1, 300, 900, 520, -.04, 1); note(IMG.n2, 740, 900, 520, .04, 1); vignette(.8); });

// ============ EXPEDIENTE 02 ============
scene(74.18, 77.86, (t) => titleCard(t, 74.18, 77.86, '02', 'LAS TRES', 'DESAPARECIDAS', 'SPRINGFIELD · 1992', PAL.e2, (t, u) => street(t, u)));

// E2-A · graduación: luz cálida, luego se apaga
scene(77.86, 83.9, (t) => {
  const u = t - 77.86, d = 6.04; vgrad('#2a1030', '#0a0614'); const r = RNG(33);
  for (let i = 0; i < 46; i++) { const x = r() * W, y = 250 + r() * 1300, rad = 30 + r() * 110, ph = r() * 6, c = [[255, 120, 160], [255, 200, 90], [120, 200, 255], [255, 255, 255]][i % 4], a = (.12 + .1 * Math.sin(u * 2 + ph)) * (1 - eio(prog(u, 4.2, 5.8)));
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(x + Math.sin(u + ph) * 20, y, rad, `rgba(${c},A)`.replace('${c}', c.join(',')), a * 3); ctx.restore(); }
  const cold = eio(prog(u, 4.2, 5.8)); ctx.fillStyle = `rgba(4,9,13,${cold * .92})`; ctx.fillRect(0, 0, W, H);
  T('6 · JUN · 1992', CX, 640, { size: 66, a: prog(u, .3, .9), sp: 6 }); T('NOCHE DE GRADUACIÓN', CX, 710, { size: 32, sp: 10, color: '#ffd37a', a: prog(u, .6, 1.2) * (1 - cold) });
  if (FBI) { const ka = eo(prog(u, 1.4, 2.2)), kb = eo(prog(u, 2.2, 3.0)), fade = 1 - cold * .8, gr = cold;
    photo('streeter_orig', 290, 1010 + (1 - ka) * 40, 430, ka * fade, gr); photo('mccall_orig', 730, 1010 + (1 - kb) * 40, 430, kb * fade, gr);
    T('SUZANNE E. STREETER · 19', 290, 1290, { size: 24, font: FI, sp: 2, a: ka * fade, maxW: 400 }); T('STACY K. McCALL · 18', 730, 1290, { size: 24, font: FI, sp: 2, a: kb * fade, maxW: 400 });
    T('Fotografías: ficha FBI ViCAP', CX, 1350, { size: 19, font: FI, color: 'rgba(255,255,255,.5)', a: kb * fade, shadow: false }); }
  else { T('SUZANNE STREETER', CX, 1010, { size: 46, a: prog(u, 1.6, 2.2) }); T('STACY McCALL', CX, 1076, { size: 46, a: prog(u, 2.2, 2.8) }); }
  T('Recreación ambiental', CX, 1520, { size: 21, font: FI, color: 'rgba(255,255,255,.55)', a: prog(u, 2.4, 3), shadow: false }); vignette(.6);
});
function street(t, u, headlights) {
  vgrad('#02050a', '#0c1b26', 0, 1300); const r = RNG(4); trees(r, 1180, '#04080b', 6);
  glow(CX, 900, 560, 'rgba(90,150,190,A)', .12);
  house(CX, 1180, 1.45, [0, 0, 0], '#071017'); ctx.fillStyle = '#05080b'; ctx.fillRect(0, 1180, W, H);
  const lg = ctx.createLinearGradient(0, 1180, 0, 1920); lg.addColorStop(0, '#0a141b'); lg.addColorStop(1, '#030507'); ctx.fillStyle = lg; ctx.fillRect(0, 1190, W, 740);
}
// E2-B · llegan a casa: faros recorren la fachada
scene(83.9, 89.92, (t) => {
  const u = t - 83.9, d = 6.02; street(t, u);
  const cx = lerp(-300, 330, eo(prog(u, .2, 3.4))); car(cx, 1500, 1.5, '#0a1319', .95 * (1 - prog(u, 3.4, 4.2)));
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const sw = 1 - prog(u, 3.2, 4.2); const gg = ctx.createLinearGradient(cx + 200, 0, cx + 900, 0); gg.addColorStop(0, `rgba(255,240,200,${.28 * sw})`); gg.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = gg; ctx.beginPath(); ctx.moveTo(cx + 210, 1470); ctx.lineTo(cx + 1000, 1050); ctx.lineTo(cx + 1000, 1700); ctx.fill(); ctx.restore();
  const lamp = prog(u, 4, 4.4); glow(300, 1000, 260, 'rgba(255,214,150,A)', .5 * lamp); vignette(.7);
  T('REGRESARON A CASA DE SUZANNE', CX, 330, { size: 36, sp: 6, a: fadeW(u, .5, d), maxW: 820 });
  T('donde también vivía su madre', CX, 380, { size: 26, font: FI, color: PAL.e2.acc, a: fadeW(u, 1.5, d), shadow: false });
});
// E2-C · ausencias: tres siluetas vacías
scene(89.92, 96.74, (t) => {
  const u = t - 89.92, d = 6.82; vgrad('#071018', '#02050a'); const win = ctx.createLinearGradient(0, 0, 0, H);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const sx = ctx.createLinearGradient(0, 0, 700, 1200); sx.addColorStop(0, 'rgba(160,200,230,.22)'); sx.addColorStop(1, 'rgba(160,200,230,0)'); ctx.fillStyle = sx; ctx.beginPath(); ctx.moveTo(100, 150); ctx.lineTo(420, 150); ctx.lineTo(1000, 1500); ctx.lineTo(300, 1500); ctx.fill(); ctx.restore();
  const names = [['SUZANNE E. STREETER', '19 años', 'streeter_orig'], ['STACY K. McCALL', '18 años', 'mccall_orig'], ['SHERILL E. LEVITT', '47 años', 'levitt_orig']];
  names.forEach(([n, ag, key], i) => { const st = 1.2 + i * 1.5, k = eo(prog(u, st, st + .8)), x = 190 + i * 320, y = 980, vanish = eio(prog(u, st + 1.0, st + 1.9));
    ctx.save(); ctx.translate(x, y); ctx.strokeStyle = PAL.e2.acc; ctx.setLineDash([8, 10]); ctx.lineWidth = 3; ctx.globalAlpha = k * (.35 + .55 * vanish);
    ctx.beginPath(); ctx.arc(0, -150, 55, 0, 7); ctx.moveTo(-80, 0); ctx.quadraticCurveTo(-95, -90, -50, -100); ctx.lineTo(50, -100); ctx.quadraticCurveTo(95, -90, 80, 0); ctx.stroke(); ctx.setLineDash([]); ctx.restore();
    if (FBI) photo(key, x, y - 130, 380, k * (1 - vanish * .97), vanish * .8);
    T(n, x, y + 130, { size: 21, font: FI, sp: 1, color: PAL.e2.ink, a: k * .95, maxW: 290, lh: 1.2 }); T(ag + ' · al momento', x, y + 192, { size: 19, font: FI, color: PAL.e2.acc, a: k * .8, maxW: 290, shadow: false }); });
  T('Entre las 02:15 y las 07:30 · 7 jun 1992 (ficha FBI ViCAP)', CX, 1400, { size: 21, font: FI, color: 'rgba(255,255,255,.7)', a: fadeW(u, 3.5, d), maxW: 800, shadow: false });
  vignette(.8); dust(t, 12, 60, .4);
  T('A LA MAÑANA SIGUIENTE', CX, 330, { size: 40, sp: 8, a: fadeW(u, .2, d) }); T('LAS TRES HABÍAN DESAPARECIDO', CX, 396, { size: 34, color: PAL.e2.acc, a: fadeW(u, .8, d), maxW: 820 });
  T('fotografías de la ficha del FBI · sin reconstrucción de los hechos', CX, 1450, { size: 21, font: FI, color: 'rgba(255,255,255,.45)', a: fadeW(u, 4, d), shadow: false });
});
// E2-D · objetos que se quedaron (cenital, un objeto por cada palabra)
scene(96.74, 102.6, (t) => {
  const u = t - 96.74, d = 5.86; vgrad('#0a141b', '#04080b'); ctx.save(); ctx.globalAlpha = .12; ctx.strokeStyle = '#9ec7da'; for (let i = 0; i < 40; i++) { ctx.beginPath(); ctx.moveTo(0, i * 52 + 40); ctx.lineTo(W, i * 52 + 40); ctx.stroke(); } ctx.restore();
  const items = [
    { n: 'AUTOMÓVILES', t0: .3, f: (a) => { car(CX, 990, 1.7 + .1 * a, '#16252e'); } },
    { n: 'BOLSOS', t0: 1.4, f: (a) => bag(CX, 1000, 2.1, '#1d3341') },
    { n: 'DINERO', t0: 2.5, f: (a) => bills(CX, 960, 1.9, '#23473d') },
    { n: 'LLAVES', t0: 3.5, f: (a) => keys(CX - 110, 940, 2.1, '#8aa4b3', .3 + a * .2) },
    { n: 'EL PERRO', t0: 4.6, f: (a) => bowl(CX, 1030, 2.0, '#25404d') },
  ];
  items.forEach((it, i) => { const nx = items[i + 1] ? items[i + 1].t0 : d, k = fadeW(u, it.t0, nx + .05, .15); if (k <= 0) return; ctx.save(); ctx.globalAlpha = k; const sp = ctx.createRadialGradient(CX, 1000, 20, CX, 1000, 520); sp.addColorStop(0, 'rgba(190,225,245,.3)'); sp.addColorStop(1, 'rgba(190,225,245,0)'); ctx.fillStyle = sp; ctx.fillRect(0, 400, W, 1200); ctx.translate(0, (1 - eo(prog(u, it.t0, it.t0 + .3))) * 30); it.f(prog(u, it.t0, nx)); ctx.restore();
    T(it.n, CX, 1330, { size: 54, sp: 10, a: k, color: '#fff' }); T('PERMANECÍAN ALLÍ', CX, 1384, { size: 26, font: FI, sp: 8, color: PAL.e2.acc, a: k * prog(u, it.t0 + .2, it.t0 + .6) }); });
  vignette(.7);
});
// E2-E · lámpara del porche, vidrio roto
scene(102.6, 111.58, (t) => {
  const u = t - 102.6, d = 8.98; fill('#02050a'); const z = 1 + eo(prog(u, 0, 6)) * .35; ctx.save(); ctx.translate(CX, 760); ctx.scale(z, z); ctx.translate(-CX, -760);
  vgrad('#04080c', '#0b161d', -400, 1700); ctx.fillStyle = '#0a1014'; ctx.fillRect(130, 120, 780, 1400); ctx.strokeStyle = 'rgba(255,255,255,.04)'; for (let i = 0; i < 14; i++) { ctx.beginPath(); ctx.moveTo(130, 120 + i * 100); ctx.lineTo(910, 120 + i * 100); ctx.stroke(); }
  const fl = u > 4.2 ? (Math.sin(u * 40) > .4 ? .4 : 1) * (1 - prog(u, 7, 8.4) * .6) : 1; glow(CX, 700, 520, 'rgba(255,214,150,A)', .42 * fl);
  ctx.fillStyle = '#1a252c'; ctx.fillRect(CX - 14, 520, 28, 70); ctx.fillStyle = '#101a20'; ctx.beginPath(); ctx.moveTo(CX - 90, 590); ctx.lineTo(CX + 90, 590); ctx.lineTo(CX + 70, 540); ctx.lineTo(CX - 70, 540); ctx.fill();
  // globo de vidrio con grietas
  const br = eo(prog(u, 2.6, 3.2)); ctx.save(); ctx.beginPath(); ctx.moveTo(CX - 90, 590); ctx.lineTo(CX - 120, 760); ctx.quadraticCurveTo(CX, 880, CX + 120, 760); ctx.lineTo(CX + 90, 590); ctx.closePath(); ctx.clip();
  const gb = ctx.createRadialGradient(CX, 690, 10, CX, 690, 150); gb.addColorStop(0, `rgba(255,236,190,${.95 * fl})`); gb.addColorStop(1, `rgba(255,190,110,${.35 * fl})`); ctx.fillStyle = gb; ctx.fillRect(CX - 140, 560, 280, 340);
  ctx.strokeStyle = 'rgba(40,30,20,.9)'; ctx.lineWidth = 2.5; const rc = RNG(6); for (let i = 0; i < 14; i++) { const a = rc() * 6.28, l = (30 + rc() * 130) * br; ctx.beginPath(); ctx.moveTo(CX + 30, 760); let x = CX + 30, y = 760; for (let j = 0; j < 4; j++) { x += Math.cos(a + (rc() - .5)) * l / 4; y += Math.sin(a + (rc() - .5)) * l / 4; ctx.lineTo(x, y); } ctx.stroke(); }
  ctx.globalCompositeOperation = 'destination-out'; if (br > .5) { ctx.beginPath(); ctx.moveTo(CX + 40, 880); ctx.lineTo(CX + 130, 770); ctx.lineTo(CX + 150, 900); ctx.fill(); } ctx.restore();
  // fragmentos que caen
  const rs = RNG(31); for (let i = 0; i < 12; i++) { const q = prog(u, 2.7 + rs() * .25, 5.5), x = CX + 20 + (rs() - .5) * 220 * q, y = 840 + q * q * 560 + rs() * 20; if (q > 0 && q < 1) { ctx.save(); ctx.translate(x, y); ctx.rotate(q * 8 + i); ctx.fillStyle = 'rgba(255,236,190,.75)'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(12, 5); ctx.lineTo(3, 15); ctx.fill(); ctx.restore(); } }
  ctx.restore(); vignette(.78);
  T('SEGÚN LOS REPORTES POLICIALES', CX, 330, { size: 30, sp: 8, a: fadeW(u, .2, 4.0), color: PAL.e2.acc, maxW: 830 });
  T('uno de los pocos elementos alterados', CX, 380, { size: 28, font: FI, a: fadeW(u, .6, 4.0), shadow: false });
  T('LA LÁMPARA DEL PORCHE', CX, 1360, { size: 56, a: prog(u, 3.4, 4.0) }); T('VIDRIO ROTO', CX, 1430, { size: 40, sp: 14, color: PAL.e2.acc, a: prog(u, 4.3, 4.9) });
  T('Dato atribuido a reportes policiales difundidos · recreación ambiental', CX, 1500, { size: 19, font: FI, color: 'rgba(255,255,255,.45)', a: prog(u, 5, 5.6), shadow: false });
});
// E2-F · la casa que queda: se apagan las luces
scene(111.58, 122.14, (t) => {
  const u = t - 111.58, d = 10.56; street(t, u);
  const lit = [prog(u, 4, 4.2) < 1 ? 1 : 0, prog(u, 6, 6.2) < 1 ? 1 : 0, prog(u, 8, 8.2) < 1 ? 1 : 0];
  ctx.save(); ctx.translate(CX, 1180); const z = 1 + u * .02; ctx.scale(z, z); ctx.translate(-CX, -1180); ctx.restore();
  house(CX, 1180, 1.45, [u < 4, u < 6, u < 8], '#071017'); glow(CX, 960, 520, 'rgba(255,200,120,A)', .14 * ((u < 4) + (u < 6) + (u < 8)) / 3);
  car(210, 1530, 1.1, '#0a1319'); car(800, 1520, 1.1, '#0a1319');
  vignette(.8);
  T('UNA CELEBRACIÓN QUE DEBÍA MARCAR', CX, 330, { size: 34, a: fadeW(u, .3, 5.2), maxW: 820 }); T('EL COMIENZO DE UNA NUEVA ETAPA', CX, 420, { size: 34, color: PAL.e2.acc, a: fadeW(u, 1, 5.2), maxW: 820 });
  T('SIN RESOLVERSE', CX, 740, { size: 76, a: prog(u, 5.4, 6.2) * (1 - prog(u, 8.3, 9)) });
  if (FBI) { const kk = eo(prog(u, 5.4, 6.4)) * (1 - prog(u, 8.2, 8.7)); [['streeter_ap', 190], ['mccall_ap', 510], ['levitt_ap', 830]].forEach(([k, x], i) => photo(k, x, 1130, 330, kk * eo(prog(u, 5.4 + i * .3, 6.2 + i * .3)), .15));
    T('PROGRESIÓN DE EDAD 2022 · FBI', CX, 1390, { size: 24, font: FI, sp: 6, color: PAL.e2.acc, a: kk, shadow: false }); }
  T('¿QUÉ OCURRIÓ', CX, 330, { size: 70, a: prog(u, 8.2, 8.9) }); T('DENTRO DE AQUELLA CASA?', CX, 408, { size: 56, color: PAL.e2.acc, a: prog(u, 8.7, 9.4), maxW: 860 });
});

// ============ EXPEDIENTE 03 ============
scene(122.14, 126.04, (t) => titleCard(t, 122.14, 126.04, '03', 'LA MUJER SIN', 'IDENTIDAD', 'ÁMSTERDAM · 1998', PAL.e3, (t, u) => canal(t, 0, 0)));

function canal(t, fire, smoke) {
  vgrad('#05030c', '#150d2b', 0, 1000); const r = RNG(77); const wy = 1030;
  // fachadas
  let x = -40; const bl = []; while (x < W + 40) { const w = 120 + r() * 90, h = 380 + r() * 330; bl.push([x, w, h, r() < .4]); x += w + 4 + r() * 6; }
  const drawB = (flip) => bl.forEach(([x, w, h, g], i) => { ctx.fillStyle = `rgb(${14 + i % 3 * 5},${9 + i % 3 * 3},${26 + i % 3 * 6})`; const y0 = wy - h; ctx.fillRect(x, y0, w, h); ctx.beginPath(); ctx.moveTo(x, y0); ctx.lineTo(x + w / 2, y0 - 70); ctx.lineTo(x + w, y0); ctx.fill();
    const rw = RNG(i * 13 + 5); for (let yy = y0 + 40; yy < wy - 60; yy += 80) for (let xx = x + 18; xx < x + w - 30; xx += 46) { const on = rw() < .22; ctx.fillStyle = on ? 'rgba(255,196,110,.85)' : 'rgba(160,140,220,.08)'; ctx.fillRect(xx, yy, 24, 40); } });
  ctx.save(); drawB(false); ctx.restore();
  ctx.fillStyle = '#04030a'; ctx.fillRect(0, wy, W, H);
  // reflejo ondulado
  ctx.save(); ctx.beginPath(); ctx.rect(0, wy, W, 900); ctx.clip(); for (let yy = 0; yy < 900; yy += 6) { const off = Math.sin(yy * .06 + t * 1.6) * (3 + yy * .03); ctx.save(); ctx.globalAlpha = .55 * (1 - yy / 900); ctx.translate(off, wy + yy); ctx.beginPath(); ctx.rect(-40, 0, W + 80, 6); ctx.clip(); ctx.translate(0, -(wy - yy)); ctx.scale(1, -1); ctx.translate(0, -wy * 0); ctx.restore(); }
  ctx.globalAlpha = .4; ctx.translate(0, wy * 2); ctx.scale(1, -1); drawB(true); ctx.restore();
  const wv = ctx.createLinearGradient(0, wy, 0, H); wv.addColorStop(0, 'rgba(5,3,12,.15)'); wv.addColorStop(1, 'rgba(5,3,12,.95)'); ctx.fillStyle = wv; ctx.fillRect(0, wy, W, H);
  ctx.strokeStyle = 'rgba(190,170,255,.07)'; ctx.lineWidth = 2; for (let i = 0; i < 22; i++) { const yy = wy + 20 + i * i * 2.2; ctx.beginPath(); for (let xx = 0; xx <= W; xx += 30) ctx.lineTo(xx, yy + Math.sin(xx * .02 + t * 1.4 + i) * 4); ctx.stroke(); }
  // casa flotante
  const hx = 520, hw = 420, hy = wy + 40; ctx.fillStyle = '#0c0916'; ctx.fillRect(hx - hw / 2, hy - 130, hw, 150); ctx.fillStyle = '#080611'; ctx.beginPath(); ctx.moveTo(hx - hw / 2 - 20, hy - 130); ctx.lineTo(hx + hw / 2 + 20, hy - 130); ctx.lineTo(hx + hw / 2 - 30, hy - 190); ctx.lineTo(hx - hw / 2 + 30, hy - 190); ctx.fill(); ctx.fillStyle = '#03020a'; ctx.fillRect(hx - hw / 2 - 30, hy + 14, hw + 60, 30);
  if (fire > 0) { ctx.save(); ctx.globalAlpha = fire; ctx.save(); ctx.globalCompositeOperation = 'lighter'; flame(hx, hy + 10, 1.5, t, 9); flame(hx - 120, hy + 5, 1.0, t, 4); glow(hx, hy - 60, 620, 'rgba(255,110,30,A)', .35); ctx.restore(); embers(t, 12, hx, hy - 100, 60, 280);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = fire * .45; ctx.translate(0, wy * 2 + 20); ctx.scale(1, -1); flame(hx, hy + 10, 1.2, t, 9); ctx.restore(); ctx.restore(); }
  if (smoke > 0) { const rs = RNG(8); for (let i = 0; i < 26; i++) { const q = ((t * .12 + rs()) % 1), x = hx + (rs() - .5) * 200 + Math.sin(q * 5 + i) * 60, y = hy - 160 - q * 800, rad = 60 + q * 220; ctx.save(); glow(x, y, rad, 'rgba(160,150,190,A)', .13 * smoke * (1 - q)); ctx.restore(); } }
}
// E3-A · canal nocturno, tranquilo → incendio
scene(126.04, 132.62, (t) => {
  const u = t - 126.04, d = 6.58; ctx.save(); const z = 1 + u * .014; ctx.translate(W / 2, 1000); ctx.scale(z, z); ctx.translate(-W / 2, -1000); canal(t, eio(prog(u, 3.3, 4.8)), eio(prog(u, 4, 6))); ctx.restore(); vignette(.7);
  T('ÁMSTERDAM', CX, 330, { size: 56, sp: 12, a: fadeW(u, .3, 3.3) }); T('CANAL JACOB VAN LENNEPKADE', CX, 462, { size: 24, font: FI, sp: 6, color: 'rgba(255,255,255,.8)', a: fadeW(u, 1, 3.3), shadow: false }); T('16 · ENE · 1998', CX, 396, { size: 34, sp: 10, color: PAL.e3.acc, a: fadeW(u, .7, 3.3) });
  T('UNA CASA FLOTANTE', CX, 330, { size: 52, a: prog(u, 3.6, 4.2) }); T('EN LLAMAS', CX, 396, { size: 52, color: '#ff9b4a', a: prog(u, 4, 4.6) });
  T('Recreación ambiental', CX, 1520, { size: 21, font: FI, color: 'rgba(255,255,255,.5)', a: prog(u, 1.2, 1.8), shadow: false });
});
// E3-B · después del incendio: humo, interior ennegrecido
scene(132.62, 136.7, (t) => {
  const u = t - 132.62, d = 4.08; vgrad('#07050d', '#0f0b1a'); const r = RNG(15);
  ctx.save(); const sx = ctx.createLinearGradient(0, 0, 500, 1400); sx.addColorStop(0, 'rgba(210,190,255,.2)'); sx.addColorStop(1, 'rgba(210,190,255,0)'); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = sx; ctx.beginPath(); ctx.moveTo(200, 0); ctx.lineTo(520, 0); ctx.lineTo(980, 1500); ctx.lineTo(300, 1500); ctx.fill(); ctx.restore();
  for (let i = 0; i < 40; i++) { const q = (u * .1 + r()) % 1, x = r() * W, y = H - q * H * 1.2, rad = 120 + r() * 260; glow(x, y, rad, 'rgba(120,110,150,A)', .14); }
  ctx.fillStyle = '#05040a'; for (let i = 0; i < 7; i++) { const x = 90 + i * 140 + r() * 30, h = 400 + r() * 700; ctx.save(); ctx.translate(x, 1500); ctx.rotate((r() - .5) * .25); ctx.fillRect(-18, -h, 36, h); ctx.restore(); }
  embers(t, 3, CX, 1500, 36, 900); vignette(.8); dust(t, 21, 60, .4);
  T('DESPUÉS DE EXTINGUIRLO', CX, 330, { size: 40, sp: 6, a: fadeW(u, .1, d), maxW: 840 }); T('LAS AUTORIDADES ENCONTRARON', CX, 392, { size: 30, font: FI, a: fadeW(u, .5, d), shadow: false });
  T('EL CUERPO DE UNA MUJER', CX, 1330, { size: 46, a: prog(u, 1.3, 1.9) }); T('25–35 AÑOS', CX, 1400, { size: 56, sp: 8, color: PAL.e3.acc, a: prog(u, 2.2, 2.8) });
});
// E3-C · nombres: Karen / Catherine, identidad falsa
scene(136.7, 144.38, (t) => {
  const u = t - 136.7, d = 7.68; fill('#07050d'); canal(t, 0, 0); ctx.fillStyle = 'rgba(5,3,12,.8)'; ctx.fillRect(0, 0, W, H); dust(t, 6, 40, .25); const r = RNG(2);
  ctx.save(); ctx.globalAlpha = .07; ctx.fillStyle = PAL.e3.acc; for (let i = 0; i < 16; i++) { ctx.font = '700 110px Manrope'; ctx.textAlign = 'left'; ctx.fillText(i % 2 ? 'KAREN' : 'CATHERINE', -60 + (i % 3) * 60 - u * 20, 160 + i * 110); } ctx.restore();
  const sw = (u * 1.3) % 2 < 1 ? 0 : 1; const nm = u < 2.2 ? 'KAREN' : u < 3.8 ? 'CATHERINE' : null;
  T('ERA CONOCIDA COMO', CX, 520, { size: 34, sp: 10, color: PAL.e3.acc, a: fadeW(u, .1, 4.9) });
  const k1 = prog(u, .5, 1), k2 = prog(u, 2, 2.6); T('KAREN', CX, 720, { size: 150, a: k1 * (1 - prog(u, 4.2, 4.8)), color: '#fff' }); T('o', CX, 830, { size: 54, font: FI, color: PAL.e3.acc, a: k2 * (1 - prog(u, 4.2, 4.8)) });
  T('CATHERINE', CX, 950, { size: 120, a: k2 * (1 - prog(u, 4.2, 4.8)), color: '#fff' });
  const st = eo(prog(u, 4.7, 5.3)); if (st > 0) { ctx.save(); ctx.translate(CX, 860); ctx.rotate(-.06); ctx.scale(1.5 - .5 * st, 1.5 - .5 * st); ctx.globalAlpha = st; ctx.strokeStyle = '#d6533b'; ctx.lineWidth = 7; ctx.strokeRect(-390, -130, 780, 260); ctx.fillStyle = '#d6533b'; ctx.font = '700 66px Manrope'; ctx.textAlign = 'center'; ctx.fillText('IDENTIDAD', 0, -6); ctx.fillText('FALSA', 0, 66); ctx.restore(); }
  T('pero vivía bajo una identidad falsa', CX, 1340, { size: 30, font: FI, a: prog(u, 4.9, 5.6), color: 'rgba(255,255,255,.75)', shadow: false }); vignette(.7);
});
// E3-D · los dos collares dorados, el dije en forma de corazón
scene(144.38, 149.36, (t) => {
  const u = t - 144.38, d = 4.98; vgrad('#0a0716', '#030208'); ctx.save(); const sp = ctx.createRadialGradient(CX, 800, 20, CX, 800, 620); sp.addColorStop(0, 'rgba(255,225,150,.2)'); sp.addColorStop(1, 'rgba(255,225,150,0)'); ctx.fillStyle = sp; ctx.fillRect(0, 100, W, 1400); ctx.restore();
  const p1 = eo(prog(u, .1, 1.2)), p2 = eo(prog(u, 1.0, 2.2)); chain(150, 420, 870, 420, 420, 46, '#d9ac3e', p1); chain(230, 560, 790, 560, 300, 36, '#c99a30', p2);
  const hk = eo(prog(u, 2.3, 3.2)); ctx.save(); ctx.globalAlpha = hk; heart(CX, 1040 - (1 - hk) * 60, 2.5, '#e2b648', prog(u, 3.0, 4.4)); ctx.restore();
  if (hk > 0) { ctx.save(); ctx.strokeStyle = '#d9ac3e'; ctx.globalAlpha = hk * .6; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(CX, 990 - 100); ctx.lineTo(CX, 970 - 100); ctx.stroke(); ctx.restore(); }
  vignette(.7); T('DOS COLLARES DORADOS', CX, 250, { size: 44, sp: 6, a: fadeW(u, .3, d), maxW: 840 }); T('UN PEQUEÑO DIJE EN FORMA DE CORAZÓN', CX, 1480, { size: 30, sp: 4, color: '#e2b648', a: prog(u, 2.6, 3.2), maxW: 800 });
  T('Recreación · Interpol describe dos cadenas finas doradas', CX, 1535, { size: 19, font: FI, color: 'rgba(255,255,255,.45)', a: prog(u, 2.8, 3.4), shadow: false });
});
// E3-E · retrato: el marco queda vacío (Interpol no se reproduce)
scene(149.36, 158.58, (t) => {
  const u = t - 149.36, d = 9.22; fill('#06040b'); canal(t, 0, 0); ctx.fillStyle = 'rgba(5,3,12,.84)'; ctx.fillRect(0, 0, W, H); dust(t, 16, 40, .3);
  const k = eo(prog(u, .3, 1.4)); ctx.save(); ctx.globalAlpha = k; const fw = 520, fh = 680, fx = CX - fw / 2, fy = 450 - (1 - k) * 40;
  ctx.fillStyle = '#0d0a17'; ctx.fillRect(fx, fy, fw, fh); ctx.strokeStyle = PAL.e3.acc; ctx.lineWidth = 3; ctx.strokeRect(fx, fy, fw, fh); ctx.strokeStyle = 'rgba(183,155,255,.3)'; ctx.strokeRect(fx - 14, fy - 14, fw + 28, fh + 28);
  const c = prog(u, 1.2, 4.4); ctx.strokeStyle = PAL.e3.acc; ctx.lineWidth = 3; ctx.setLineDash([10, 9]); ctx.beginPath(); ctx.ellipse(CX, fy + 270, 140, 175, 0, -1.57, -1.57 + 6.28 * c); ctx.stroke(); ctx.beginPath(); ctx.moveTo(fx + 70, fy + fh); ctx.quadraticCurveTo(CX, fy + 470, fx + fw - 70, fy + fh); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = PAL.e3.acc; ctx.font = '700 22px Inter'; ctx.textAlign = 'left'; ctx.fillText('NL06 · LA MUJER DEL BARCO', fx, fy - 28); ctx.restore();
  T('LA POLICÍA ELABORÓ UN RETRATO', CX, 1250, { size: 36, a: fadeW(u, 1, 5.2), maxW: 820 }); T('DE CÓMO PUDO HABER SIDO SU ROSTRO EN VIDA', CX, 1330, { size: 26, font: FI, color: 'rgba(255,255,255,.75)', a: fadeW(u, 1.6, 5.2), maxW: 780, shadow: false });
  T('Retrato oficial: Interpol · interpol.int / Identify Me', CX, 1420, { size: 22, font: FI, sp: 2, color: PAL.e3.acc, a: prog(u, 2.2, 2.9), shadow: false });
  T('No se reproduce aquí: derechos de reutilización no verificados', CX, 1458, { size: 19, font: FI, color: 'rgba(255,255,255,.4)', a: prog(u, 2.6, 3.2), shadow: false });
  // red internacional (campaña de identificación)
  const kk = prog(u, 5.2, 6.4); if (kk > 0) { ctx.save(); ctx.fillStyle = '#06040b'; ctx.fillRect(0, 140, W, 1400); const r = RNG(40), nodes = []; for (let i = 0; i < 46; i++) nodes.push([120 + r() * 800, 220 + r() * 1100]); ctx.globalAlpha = kk;
    for (let i = 0; i < nodes.length; i++) for (let j = i + 1; j < nodes.length; j++) { const dx = nodes[i][0] - nodes[j][0], dy = nodes[i][1] - nodes[j][1]; if (dx * dx + dy * dy < 62000) { ctx.strokeStyle = 'rgba(183,155,255,.28)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(...nodes[i]); ctx.lineTo(...nodes[j]); ctx.stroke(); } }
    nodes.forEach(([x, y], i) => { const q = Math.sin(u * 2 + i) * .5 + .5; ctx.fillStyle = i == 0 ? '#fff' : PAL.e3.acc; ctx.globalAlpha = kk * (.4 + q * .6); ctx.beginPath(); ctx.arc(x, y, i == 0 ? 11 : 5, 0, 7); ctx.fill(); }); ctx.restore();
    T('INTERPOL', CX, 1400, { size: 60, sp: 14, a: fadeW(u, 5.5, d, .3) }); T('NOTIFICACIÓN NEGRA · NL06', CX, 1510, { size: 22, font: FI, sp: 6, color: 'rgba(255,255,255,.6)', a: fadeW(u, 6.4, d, .3), shadow: false }); T('CAMPAÑA INTERNACIONAL PARA IDENTIFICAR MUJERES FALLECIDAS', CX, 1458, { size: 24, font: FI, sp: 3, color: PAL.e3.acc, a: fadeW(u, 5.9, d, .3), maxW: 820, shadow: false }); }
  vignette(.7);
});
// E3-F · el nombre sigue siendo desconocido / ¿accidente o asesinato?
scene(158.58, 166.4, (t) => {
  const u = t - 158.58, d = 7.82; fill('#06040b'); canal(t, prog(u, 3.6, 5) * .6, 0); ctx.fillStyle = `rgba(5,3,12,${.82 - .2 * prog(u, 3.6, 5)})`; ctx.fillRect(0, 0, W, H); dust(t, 18, 40, .3);
  const k = prog(u, .1, .7); T('NOMBRE', CX, 540, { size: 36, sp: 14, color: PAL.e3.acc, a: k * (1 - prog(u, 3.3, 3.6))});
  const qs = '? ? ? ? ? ?'; T(qs, CX, 720, { size: 130, sp: 10, a: k * (1 - prog(u, 3.3, 3.6)) * (.75 + .25 * Math.sin(u * 5)) });
  T('SU VERDADERO NOMBRE SIGUE SIENDO DESCONOCIDO', CX, 1000, { size: 34, a: fadeW(u, 1.2, 3.6, .2), maxW: 800 });
  const sp = eo(prog(u, 3.8, 4.6)); if (sp > 0) { ctx.save(); ctx.globalAlpha = sp; ctx.fillStyle = 'rgba(255,100,30,.12)'; ctx.fillRect(60, 380, 450, 1100); ctx.fillStyle = 'rgba(183,155,255,.12)'; ctx.fillRect(570, 380, 390, 1100); ctx.fillStyle = '#ff9b4a'; ctx.fillRect(514, 380, 2, 1100); ctx.restore();
    T('¿ACCIDENTE?', 285, 930, { size: 56, color: '#ff9b4a', a: sp * (.6 + .4 * Math.sin(u * 7)), maxW: 420 }); T('¿ASESINATO?', 765, 930, { size: 50, color: PAL.e3.acc, a: sp * (.6 + .4 * Math.sin(u * 7 + 3)), maxW: 380 });
    T('EL INCENDIO', CX, 520, { size: 42, sp: 8, a: sp, color: '#fff' }); T('ni siquiera está claro', CX, 590, { size: 28, font: FI, a: sp, color: 'rgba(255,255,255,.7)', shadow: false }); ctx.save(); ctx.globalCompositeOperation = 'lighter'; flame(285, 1300, .8, t, 3); ctx.restore(); }
  vignette(.7);
});

// ============ CIERRE · VOTACIÓN ============
scene(166.4, 178.8, (t) => {
  const u = t - 166.4, d = 12.4; fill('#040404'); const P = [PAL.e1, PAL.e2, PAL.e3];
  const cards = [
    { n: '01', ti: 'EL CÓDIGO IMPOSIBLE', sub: 'Misuri · 1999', g0: '#3a2508', g1: '#0b0805' },
    { n: '02', ti: 'LAS TRES DESAPARECIDAS', sub: 'Springfield · 1992', g0: '#0c3442', g1: '#04090d' },
    { n: '03', ti: 'LA MUJER SIN IDENTIDAD', sub: 'Ámsterdam · 1998', g0: '#33225f', g1: '#07050d' },
  ];
  const hd = prog(u, 0, .6); T('USTEDES ELIGEN', CX, 250, { size: 62, sp: 4, a: hd }); T('EL PRÓXIMO DOCUMENTAL', CX, 322, { size: 40, sp: 6, color: '#fff', a: hd * .9 });
  cards.forEach((c, i) => { const st = .3 + i * .5, k = eo(prog(u, st, st + .55)), y0 = 420 + i * 330, h = 300, xo = (1 - k) * 900 * (i % 2 ? 1 : -1);
    const pulse = (u > 5.4 && ((Math.floor((u - 5.4) / 1.4) % 3) === i)) ? 1 : 0;
    ctx.save(); ctx.translate(xo, 0); const g = ctx.createLinearGradient(60, y0, 960, y0 + h); g.addColorStop(0, c.g0); g.addColorStop(1, c.g1); ctx.fillStyle = g; ctx.fillRect(60, y0, 900, h); ctx.strokeStyle = P[i].acc; ctx.lineWidth = pulse ? 5 : 2; ctx.strokeRect(60, y0, 900, h); ctx.fillStyle = P[i].acc; ctx.fillRect(60, y0, 12, h); ctx.restore();
    T(c.n, 100, y0 + 220, { size: 190, align: 'left', color: P[i].acc, a: k * .95 }); T(c.ti, 380, y0 + 140, { size: 34, align: 'left', maxW: 560, a: k }); T(c.sub, 382, y0 + 232, { size: 24, font: FI, sp: 4, align: 'left', color: P[i].acc, a: k }); });
  T('COMENTA 1 · 2 · 3', CX, 1478, { size: 40, sp: 10, color: '#fff', a: prog(u, 3.2, 4) * (1 - prog(u, 8.6, 9.2)) });
  const lg = prog(u, 8.6, 9.6); T('ARCHIVO NEXO', CX, 1430, { size: 54, sp: 16, a: lg }); T('Toda historia tiene algo oculto.', CX, 1488, { size: 28, font: FI, color: 'rgba(255,255,255,.75)', a: prog(u, 9.4, 10.4), shadow: false });
  vignette(.55);
});

// ---------- render principal ----------
const END = 178.6;
function render(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.clearRect(0, 0, W, H);
  const sc = S.find(s => t >= s.a && t < s.b) || S[S.length - 1];
  sc.fn(t);
  // entrada breve desde negro en cada escena
  const fi = 1 - prog(t - sc.a, 0, .14); if (fi > 0) { ctx.fillStyle = `rgba(0,0,0,${fi * .9})`; ctx.fillRect(0, 0, W, H); }
  if (t > END - .6) { ctx.fillStyle = `rgba(0,0,0,${prog(t, END - .6, END)})`; ctx.fillRect(0, 0, W, H); }
  grain(t);
}
async function init() {
  makeGrain();
  await Promise.all([new FontFace('Manrope', 'url(manrope-latin-700-normal.woff2)', { weight: '700' }).load().then(f => document.fonts.add(f)), new FontFace('Inter', 'url(Inter-Regular.otf)').load().then(f => document.fonts.add(f))]);
  const load = (k, src) => new Promise((res, rej) => { const i = new Image(); i.onload = () => { IMG[k] = i; res(); }; i.onerror = rej; i.src = src; });
  await Promise.all(Object.keys(IMGDATA).map(k => load(k, IMGDATA[k])));
  window.READY = true;
}
init();
