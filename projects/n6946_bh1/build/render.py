"""N6946-BH1 · NEXO SHORT · renderer procedural (numpy+OpenCV+PIL) → FFmpeg. 1080x1920@30.
uso: render.py chunk <f0> <f1> <out.mp4>   |   render.py still <t> <out.png>"""
import os, sys, math, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = HERE + "/../raw"; AS = HERE + "/../assets"
ROOT = os.path.abspath(HERE + "/../../..")
NOTEXT = False
W, H, FPS = 1080, 1920, 30; DUR = 65.4; N = round(DUR * FPS)
CREAM = (242, 235, 221); GOLD = (237, 191, 115); RED = (229, 81, 63); WHITE = (255, 255, 255)
# ---- parámetros de encuadre (tras revisar las imágenes reales) ----
P = dict(
  TA=(0.60, 0.30),          # estrella señalada en el cielo (Paranal)
  MARK_KPNO=(0.62, 0.40), MARK_HUB=(0.60, 0.38),  # ubicación APROXIMADA en NGC 6946
  BET=(0.48, 0.50), BETZ=(0.72, 1.05), LBT=(0.5, 0.45), STS=(0.5, 0.5), CASA=(0.5, 0.5), ATA=(0.5, 0.5), ATA_STAR=(0.5, 0.42),
)
try:
    import json; P.update({k: tuple(v) if isinstance(v, list) else v for k, v in json.load(open(HERE + "/params.json")).items()})
except Exception: pass
def sm(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def lin(t, a, b): return min(max((t - a) / (b - a), 0.0), 1.0)
def eo(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def nz(*a): return np.random.default_rng(abs(hash(a)) % (2**32))
# ---- imágenes reales ----
_I = {}
def img(name):
    if name not in _I:
        a = cv2.cvtColor(cv2.imread(f"{RAW}/{name}.jpg", cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB); _I[name] = a
        _I[name + "@.5"] = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    return _I[name]
def view(name, cx, cy, z, rot=0.0):
    a = img(name); ih, iw = a.shape[:2]; s0 = max(W / iw, H / ih); s = s0 * z
    if rot == 0 and s < 1:
        cw, ch = int(round(W / s)), int(round(H / s)); x0 = int(round(cx * iw - cw / 2)); y0 = int(round(cy * ih - ch / 2))
        x0 = min(max(x0, 0), max(iw - cw, 0)); y0 = min(max(y0, 0), max(ih - ch, 0))
        return cv2.resize(a[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)
    src, k = (_I[name + "@.5"], .5) if s < .6 else (a, 1.0)
    M = cv2.getRotationMatrix2D((cx * iw * k, cy * ih * k), rot, s / k); M[0, 2] += W / 2 - cx * iw * k; M[1, 2] += H / 2 - cy * ih * k
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def spos(name, p, cx, cy, z):
    ih, iw = img(name).shape[:2]; s = max(W / iw, H / ih) * z
    return W / 2 + (p[0] - cx) * iw * s, H / 2 + (p[1] - cy) * ih * s
# ---- primitivas ----
def glow(cv, x, y, amp, r, col, spikes=0.0):
    R = int(r * 6); x0, x1, y0, y1 = max(int(x) - R, 0), min(int(x) + R + 1, W), max(int(y) - R, 0), min(int(y) + R + 1, H)
    if x1 <= x0 or y1 <= y0 or amp <= 0: return
    xs = np.arange(x0, x1, dtype=np.float32) - x; ys = np.arange(y0, y1, dtype=np.float32) - y; d2 = xs[None, :] ** 2 + ys[:, None] ** 2
    g = amp * (np.exp(-d2 / (2 * (r * .30) ** 2)) + .35 * np.exp(-d2 / (2 * r ** 2)) + .10 * np.exp(-np.sqrt(d2) / (r * 2.2)))
    if spikes: g = g + spikes * amp * (np.exp(-np.abs(xs[None, :]) / (r * 2.4)) * np.exp(-ys[:, None] ** 2 / 2.2) + np.exp(-np.abs(ys[:, None]) / (r * 2.4)) * np.exp(-xs[None, :] ** 2 / 2.2))
    cv[y0:y1, x0:x1] += g[..., None] * np.array(col, np.float32)[None, None, :]
def radial(cv, x, y, rad, col, a):
    R = int(rad); x0, x1, y0, y1 = max(int(x) - R, 0), min(int(x) + R, W), max(int(y) - R, 0), min(int(y) + R, H)
    xs = np.arange(x0, x1, dtype=np.float32) - x; ys = np.arange(y0, y1, dtype=np.float32) - y
    g = np.exp(-(xs[None, :] ** 2 + ys[:, None] ** 2) / (2 * (rad * .45) ** 2)) * a
    cv[y0:y1, x0:x1] += g[..., None] * np.array(col, np.float32)[None, None, :]
_SF = {}
def starfield(seed, w=W, h=H, n=1900):
    k = (seed, w, h)
    if k in _SF: return _SF[k]
    rng = np.random.default_rng(seed); a = np.zeros((h, w, 3), np.float32)
    xs = rng.integers(2, w - 2, n); ys = rng.integers(2, h - 2, n); br = np.minimum(rng.pareto(2.0, n) + .25, 7.0); tt = rng.random(n)
    for x, y, b, c in zip(xs, ys, br, tt): a[y, x] += (np.array([255, 235, 215]) * c + np.array([190, 215, 255]) * (1 - c)) * b * .55
    a = cv2.GaussianBlur(a, (0, 0), 1.0) * 7.0
    neb = cv2.resize(rng.random((14, 9)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) ** 3
    a += neb[..., None] * np.array([12, 11, 18], np.float32)
    _SF[k] = a; return a
_T = {}
FM = AS + "/Manrope-Bold.ttf"; FI = ROOT + "/cloud-x/fonts/Inter-Regular.otf"
def tl(lines, size, col=CREAM, font="m", track=0, lh=1.1):
    key = (tuple(lines), size, col, font, track)
    if key in _T: return _T[key]
    f = ImageFont.truetype(FM if font == "m" else FI, size)
    lw = lambda s: (sum(f.getlength(c) for c in s) + track * (len(s) - 1)) if track else f.getlength(s)
    ws = [lw(s) for s in lines]; pad = int(size * .9); w = int(max(ws)) + 2 * pad; h = int(size * lh * len(lines)) + 2 * pad
    im = Image.new("L", (w, h)); d = ImageDraw.Draw(im)
    for i, s in enumerate(lines):
        x = pad + (max(ws) - ws[i]) / 2; y = pad + i * size * lh
        if track:
            for c in s: d.text((x, y), c, font=f, fill=255); x += f.getlength(c) + track
        else: d.text((x, y), s, font=f, fill=255)
    m = np.asarray(im, np.float32) / 255; sh = cv2.GaussianBlur(m, (0, 0), size * .16) * .75
    _T[key] = (m, sh, np.array(col, np.float32)); return _T[key]
def put(cv, L, cx, y, a=1.0, dy=0.0):
    if a <= 0.003: return
    m, sh, col = L; h, w = m.shape; x0 = int(cx - w / 2); y0 = int(y + dy)
    X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + w, W), min(y0 + h, H)
    if X1 <= X0 or Y1 <= Y0: return
    mm = m[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * a; ss = sh[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * a
    r = cv[Y0:Y1, X0:X1]; r *= (1 - ss); r *= (1 - mm); r += col[None, None, :] * mm
def txt(cv, t, t0, t1, lines, size, y, col=CREAM, font="m", track=0, cx=W // 2, maxa=1.0, rise=26):
    if NOTEXT or t < t0 or t > t1: return
    a = sm(lin(t, t0, t0 + .32)) * (1 - sm(lin(t, t1 - .3, t1))) * maxa
    put(cv, tl(lines, size, col, font, track), cx, y, a, (1 - eo(lin(t, t0, t0 + .55))) * rise)
def line(ov, p, q, col, th=3, a=1.0):
    cv2.line(ov, (int(p[0]), int(p[1])), (int(q[0]), int(q[1])), tuple(float(c * a) for c in col), th, cv2.LINE_AA)
def reticle(ov, x, y, half, col=CREAM, a=1.0, th=3, frac=.34):
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        px, py = x + sx * half, y + sy * half; ln = half * 2 * frac
        line(ov, (px, py), (px - sx * ln, py), col, th, a); line(ov, (px, py), (px, py - sy * ln), col, th, a)
def dashed_circle(ov, x, y, r, col, a, rot, n=28, th=2):
    for i in range(n):
        a0 = rot + i * 2 * math.pi / n; a1 = a0 + math.pi / n * .9
        cv2.ellipse(ov, (int(x), int(y)), (int(r), int(r)), 0, math.degrees(a0), math.degrees(a1), tuple(float(c * a) for c in col), th, cv2.LINE_AA)
def small(cv, t, t0, t1, s, y, col=CREAM, size=28, track=6, a=.85, cx=W // 2): txt(cv, t, t0, t1, [s], size, y, col, "i", track, cx, a, 10)
# ======================== ESCENAS ========================
def sc_A(t):   # 0–3.8 gancho: cielo real, una estrella señalada
    u = sm(lin(t, 0, 3.8)); TA = P["TA"]; cx = .5 + (TA[0] - .5) * .55 * u; cy = .5 + (TA[1] - .5) * .55 * u; z = 1.02 + .5 * u
    cv = view("milkyway_paranal", cx, cy, z) * .66; sx, sy = spos("milkyway_paranal", TA, cx, cy, z)
    pul = .5 + .5 * math.sin(t * 7); glow(cv, sx, sy, 1.5 + .8 * pul, 11 + 5 * pul, (255, 120, 80), .5)
    ov = np.zeros_like(cv); half = 46 + 330 * (1 - eo(lin(t, 0, 1.7))) ** 1.6; reticle(ov, sx, sy, half, CREAM, .9, 3)
    dashed_circle(ov, sx, sy, 78, GOLD, sm(lin(t, 1.4, 1.9)) * .9, t * 1.3); cv += ov
    txt(cv, t, .12, 3.9, ["UNA ESTRELLA", "DESAPARECIÓ"], 108, 880, CREAM, "m", 0)
    small(cv, t, .5, 3.8, "CIELO REAL (ESO) · ESTRELLA SIMBÓLICA", 1225, CREAM, 22, 4, .75); return cv
_BETP = None
def sc_B(t):   # 3.8–6.8 expectativa: supergigante roja (referencia) late y se hincha
    p = t - 3.8; phi = 1.1 * p + .25 * p * p / 3; beat = abs(math.sin(math.pi * phi)) ** 8
    z = P["BETZ"][0] + (P["BETZ"][1] - P["BETZ"][0]) * sm(lin(p, 0, 3.0)) + .05 * beat
    cv = view("betelgeuse", P["BET"][0], P["BET"][1], z) * (0.85 + .25 * beat)
    radial(cv, W / 2, H / 2, 620 + 60 * beat, (255, 60, 20), .35 * sm(lin(p, 0, 2.5)) + .35 * beat)
    ov = np.zeros_like(cv); r0 = 330 + 40 * sm(lin(p, 0, 3)); rr = lin(p, 1.7, 3.0)
    if 0 < rr < 1: cv2.circle(ov, (W // 2, H // 2), int(r0 + rr * 520), tuple(float(c * (1 - rr) ** 1.5 * .9) for c in (255, 190, 140)), 3, cv2.LINE_AA)
    cv += ov; small(cv, t, 3.95, 6.8, "REFERENCIA · BETELGEUSE · ALMA/ESO", 330, GOLD, 26, 5); small(cv, t, 3.95, 6.8, "NO ES N6946-BH1", 375, CREAM, 22, 5, .8); return cv
def sc_C(t):   # 6.8–10.9 la estrella se apaga
    cv = starfield(7) * (1.5 + .15 * math.sin(t * 3)); cx, cy = W // 2, 860
    k = max(0.0, 1 - sm(lin(t, 7.7, 9.2))); fl = 1.0 if t < 8.0 else (.55 + .45 * (math.sin(t * 38) > -.3)) ; I = k * fl
    if I > 0: glow(cv, cx, cy, 1.8 * I, 13 * (.6 + .4 * I), (255, 150, 100), .5 * I)
    ov = np.zeros_like(cv); half = 52 + 28 * lin(t, 9.2, 10.9); reticle(ov, cx, cy, half, CREAM, .85, 3)
    sc = lin(t, 9.4, 10.9); dashed_circle(ov, cx, cy, 90 + 200 * sc * sc, GOLD, .8 * (1 - sc * .6), -t * 1.1, 30); cv += ov
    txt(cv, t, 9.15, 10.95, ["DESAPARECIÓ."], 112, 1010, CREAM, "m", 0)
    small(cv, t, 7.0, 10.9, "ILUSTRACIÓN", 1200, GOLD, 22, 8, .8); return cv
def sc_D(t):   # 10.9–15.5 dónde y cuánto (sin señalar una posición concreta: no hay respaldo documental)
    if t < 12.8:
        u = sm(lin(t, 10.9, 12.9)); cv = view("ngc6946_kpno", .5, .5 + .04 * u, 1.0 + .35 * u)
    else:
        u = lin(t, 12.8, 15.6); cv = view("fireworks_hubble", .5, .5, 1.0 + .45 * sm(u))
    cv *= .8
    g = np.linspace(1, 0, 700, dtype=np.float32)[:, None, None]; cv[:700] *= (1 - .55 * g); cv[-700:] *= (1 - .55 * g[::-1])
    txt(cv, t, 11.0, 15.6, ["N6946-BH1"], 118, 300, GOLD, "m", 4)
    txt(cv, t, 11.4, 15.6, ["2009"], 70, 475, CREAM, "m", 12, maxa=.9)
    small(cv, t, 11.9, 15.6, "IMAGEN REAL · NGC 6946 · 25 M DE AÑOS LUZ", 1170, CREAM, 24, 4, .8)
    small(cv, t, 11.9, 15.6, "LA ESTRELLA NO SE DISTINGUE EN ESTA IMAGEN", 1215, GOLD, 22, 4, .7)
    if t > 12.6:
        n = min(25, int(1 + 24 * lin(t, 12.76, 14.9) ** .8)); L = tl([f"{n}×"], 190, CREAM, "m", 0); a_ = sm(lin(t, 12.6, 12.9)) * (1 - sm(lin(t, 15.3, 15.6)))
        put(cv, L, W // 2, 560, a_); txt(cv, t, 13.3, 15.6, ["LA MASA DEL SOL"], 52, 940, GOLD, "m", 8)
    return cv
def sc_E1(t):  # 15.5–19.0 telescopio real
    u = sm(lin(t, 15.5, 19.2)); cv = view("lbt", P["LBT"][0], P["LBT"][1] - .05 * u, 1.0 + .35 * u) * .78
    g = np.linspace(1, 0, 650, dtype=np.float32)[:, None, None]; cv[:650] *= (1 - .6 * g); cv[-650:] *= (1 - .6 * g[::-1])
    txt(cv, t, 15.62, 19.3, ["BRILLÓ", "INTENSAMENTE", "EN 2009"], 100, 330 + 140, CREAM, "m", 0)
    small(cv, t, 15.9, 19.3, "IMAGEN DE ARCHIVO · LARGE BINOCULAR TELESCOPE", 1180, GOLD, 24, 5, .8); return cv
GX0, GX1, GY0, GY1 = 120, 960, 760, 1220
def curve(u):
    return .06 + .94 * sm(lin(u, .28, .46)) - .06 * sm(lin(u, .52, .62)) - 1.0 * sm(lin(u, .64, .9)) * .96
def sc_G(t):   # 19.0–28.8 curva de luz + supernova esperada que no ocurre
    cv = starfield(11) * .95; ov = np.zeros_like(cv)
    top = [GX0, GY1 - int((GY1 - GY0) * 1.0)]
    # ejes
    line(ov, (GX0, GY0 - 20), (GX0, GY1), CREAM, 2, .45); line(ov, (GX0, GY1), (GX1, GY1), CREAM, 2, .45)
    line(ov, (GX0, GY1 - 18), (GX1, GY1 - 18), CREAM, 1, .0)
    base_y = GY1 - .06 * (GY1 - GY0) * 1.0
    for xx in range(GX0, GX1, 22): line(ov, (xx, base_y), (xx + 10, base_y), GOLD, 1, .35)
    if t < 24.6: hu = .62 * eo(lin(t, 19.0, 22.3)) + .02 * lin(t, 22.3, 24.6) if t < 22.3 else .62 * 1.0 * .0 + .52 + .12 * sm(lin(t, 22.3, 26.8))
    else: hu = .52 + .12 * sm(lin(t, 22.3, 26.8))
    if t > 26.8: hu = .64 + .26 * sm(lin(t, 26.8, 28.8))
    pts = [(GX0 + (GX1 - GX0) * uu, GY1 - (GY1 - GY0) * max(curve(uu), -.0) - 0) for uu in np.linspace(0, hu, 160)]
    ok = [(int(x), int(y)) for x, y in pts]
    for a_, b_ in zip(ok[:-1], ok[1:]): line(ov, a_, b_, (255, 190, 120), 5, 1.0)
    hx, hy = ok[-1]
    if t > 26.8:  # cae por debajo de la línea base: ya no hay luz visible
        pass
    cv += ov; glow(cv, hx, hy, 1.4, 16, (255, 170, 110), .6)
    # ghost: supernova esperada
    if 25.4 < t < 27.6:
        px = GX0 + (GX1 - GX0) * .60; py = GY1 - (GY1 - GY0) * 1.0; g = eo(lin(t, 25.5, 26.7)); fl = 1.0 if t < 26.8 else max(0, 1 - lin(t, 26.8, 27.6)) * (.6 + .4 * (math.sin(t * 45) > 0))
        ov2 = np.zeros_like(cv); tipy = py - 330 * g
        for yy in range(int(py), int(tipy), -18): line(ov2, (px, yy), (px, yy - 9), RED, 4, fl)
        cv += ov2; glow(cv, px, tipy, 1.7 * fl * g, 26, (255, 90, 60), .8 * fl)
        small(cv, t, 25.7, 27.6, "SUPERNOVA ESPERADA", int(tipy - 70), RED, 26, 5, fl)
    if t > 19.2: small(cv, t, 19.1, 28.9, "BRILLO DE LA ESTRELLA  →  TIEMPO", GY1 + 50, CREAM, 22, 4, .6); small(cv, t, 19.1, 28.9, "CURVA ILUSTRATIVA · NO SON DATOS MEDIDOS", GY0 - 70, GOLD, 22, 4, .85)
    if t > 20.8: small(cv, t, 20.9, 24.6, "2009", GY1 + 110, CREAM, 30, 8, .9, GX0 + int((GX1 - GX0) * .46))
    if t < 24.8 and t > 19.3:
        v = int(10 ** (6 * eo(lin(t, 19.3, 22.3)))); s = f"{v:,}".replace(",", " ") + "×"
        a = sm(lin(t, 19.3, 19.6)) * (1 - sm(lin(t, 24.3, 24.8))); put(cv, tl([s], 150, GOLD, "m", 0), W // 2, 330, a)
        txt(cv, t, 22.7, 24.8, ["LA LUMINOSIDAD DEL SOL"], 44, 585, CREAM, "m", 6)
    txt(cv, t, 26.7, 28.9, ["PERO NUNCA", "EXPLOTÓ"], 100, 300, CREAM, "m", 0); return cv
def sc_H(t):   # 28.8–36.7 Hubble (imagen de archivo) y el antes/después (ilustración, no la imagen original)
    if t < 31.0:
        u = sm(lin(t, 28.8, 31.2)); cv = view("hubble_sts125", P["STS"][0], P["STS"][1], 1.0 + .45 * u) * .85
        g = np.linspace(1, 0, 600, dtype=np.float32)[:, None, None]; cv[-600:] *= (1 - .6 * g[::-1])
        small(cv, t, 29.0, 31.1, "TELESCOPIO ESPACIAL HUBBLE · IMAGEN DE ARCHIVO", 1160, GOLD, 24, 5, .9); return cv
    cv = starfield(31) * 1.5; sx, sy = W // 2, 860; gone = sm(lin(t, 33.3, 33.9))
    if gone < .5: glow(cv, sx, sy, 1.8 * (1 - gone * 2), 13, (255, 150, 110), .5)
    ov = np.zeros_like(cv); reticle(ov, sx, sy, 110, CREAM if t < 33.5 else GOLD, .9, 3)
    if 33.3 < t < 34.1:
        xw = int(W * (1 - lin(t, 33.3, 33.9))); cv2.line(ov, (xw, 0), (xw, H), (250., 245., 230.), 3, cv2.LINE_AA)
    cv += ov
    txt(cv, t, 31.1, 36.8, ["ILUSTRACIÓN"], 40, 330, GOLD, "m", 12)
    txt(cv, t, 31.1, 33.6, ["ANTES"], 70, 420, CREAM, "m", 14); txt(cv, t, 33.6, 36.8, ["DESPUÉS"], 70, 420, CREAM, "m", 14)
    txt(cv, t, 34.0, 36.8, ["SIN RASTRO EN", "LUZ VISIBLE"], 88, 1010, CREAM, "m", 0)
    small(cv, t, 31.3, 36.8, "NO ES LA IMAGEN ORIGINAL DEL HUBBLE", 1200, CREAM, 22, 4, .75); return cv
_BG = None
def sc_I(t):   # 36.7–46.7 colapso → agujero negro (recreación)
    global _BG
    if _BG is None: _BG = starfield(23, int(W * 1.5), int(H * 1.5), 4200)
    p = t - 36.7; cx, cy = W // 2, P.get("BHCY", 880)
    ox, oy = int((W * .25) + 6 * math.sin(t * .3)), int((H * .25) + 4 * math.cos(t * .27))
    bg = np.ascontiguousarray(_BG[oy:oy + H, ox:ox + W]) * 1.4; 
    R = 6 + 290 * (1 - sm(lin(t, 39.6, 43.3))) ** 1.4 if t < 43.4 else 0
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dx = xx - cx; dy = yy - cy; r = np.sqrt(dx * dx + dy * dy) + 1e-3
    if t < 43.5:
        cv = bg.copy(); bright = 1.0 - .55 * sm(lin(t, 39.0, 43.3))
        d = np.clip(r / max(R, 1), 0, 4); lim = np.sqrt(np.clip(1 - d * d, 0, 1)); n1 = cv2.GaussianBlur(np.random.default_rng(int(t * 6)).random((H // 8, W // 8)).astype(np.float32), (0, 0), 1.2)
        gr = cv2.resize(n1, (W, H), interpolation=cv2.INTER_LINEAR)
        disc = (.30 + .70 * lim) * (.82 + .36 * gr) * (d < 1)
        col = np.array([255, 125, 55], np.float32); cv += disc[..., None] * col * bright * 1.0
        cv += np.exp(-np.clip(r - R, 0, None) / (R * .35 + 8))[..., None] * (r > R)[..., None] * np.array([210, 70, 25], np.float32) * .45 * bright
        ov = np.zeros_like(cv); rng = np.random.default_rng(5); ang = rng.random(260) * 6.283; r0 = 380 + rng.random(260) * 520; ph = rng.random(260)
        for a_, rr_, ph_ in zip(ang, r0, ph):
            f = ((p * .33 + ph_) % 1.0); rr = max(R * .9, rr_ * (1 - f ** 1.3)); r2 = rr + 26 + 30 * f
            if f > .02: line(ov, (cx + rr * math.cos(a_), cy + rr * math.sin(a_)), (cx + r2 * math.cos(a_), cy + r2 * math.sin(a_)), (255, 190, 140), 2, .6 * sm(lin(p, 2.2, 3.0)) * (1 - f) ** .5)
        cv += ov
        if t > 43.0 and t < 43.5: cv *= 1 - sm(lin(t, 43.1, 43.5))
    else:
        q = lin(t, 43.5, 45.6); thE = 60 + 95 * eo(q); rs = thE * .78
        beta = r - thE * thE / r; k = beta / r; sx_ = (cx + dx * k).astype(np.float32); sy_ = (cy + dy * k).astype(np.float32)
        big = np.ascontiguousarray(_BG) * 1.4; sx2 = sx_ + (W * .25); sy2 = sy_ + (H * .25)
        cv = cv2.remap(big, sx2, sy2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        mag = 1 + 1.4 * np.exp(-np.abs(r - thE) / (thE * .18)); cv *= mag[..., None].astype(np.float32) ** .8 * .9
        ring = np.exp(-((r - thE * 1.0) / (6 + 2 * q)) ** 2); phi = np.arctan2(dy, dx); dop = .6 + .4 * np.cos(phi - t * .6)
        cv += (ring * dop * 330 * q)[..., None] * np.array([1.0, .68, .38], np.float32)
        cv += (np.exp(-((r - thE * 1.0) / (36)) ** 2) * 55 * q)[..., None] * np.array([1.0, .5, .2], np.float32)
        cv *= (1 - np.exp(-np.clip(r - rs * .85, 0, None) ** 2 * 0 - 0) * 0)[..., None] if False else 1
        cv *= np.clip((r - rs) / 6, 0, 1)[..., None]
    small(cv, t, 36.85, 46.95, "RECREACIÓN · NO ES UNA IMAGEN REAL", 1240, GOLD, 22, 5, .85)
    txt(cv, t, 45.35, 46.95, ["¿AGUJERO NEGRO", "SIN SUPERNOVA?"], 86, 1000, CREAM, "m", 0); return cv
def sc_J(t):   # 46.7–54.6 explicaciones, misterio sin resolver
    u = lin(t, 46.7, 54.8); cv = view("casa", P["CASA"][0], P["CASA"][1], 1.0 + .22 * u, rot=-8 * u) * .42
    g = np.linspace(1, 0, 500, dtype=np.float32)[:, None, None]; cv[:500] *= (1 - .5 * g)
    ov = np.zeros_like(cv); a1 = sm(lin(t, 47.9, 48.5))
    cv2.rectangle(ov, (90, 300), (96, 380), tuple(float(c * a1) for c in RED), -1)
    cv += ov; txt(cv, t, 47.9, 54.8, ["NUEVAS", "OBSERVACIONES"], 70, 296, CREAM, "m", 8, cx=W // 2 + 40)
    for i, (s, t0) in enumerate([("¿UNA FUSIÓN DE ESTRELLAS?", 49.6), ("UN TENUE BRILLO INFRARROJO", 50.6)]):
        txt(cv, t, t0, 51.8, [s], 46, 640 + i * 150, GOLD if i == 0 else CREAM, "m", 2)
    txt(cv, t, 52.0, 54.8, ["EL MISTERIO", "SIGUE ABIERTO"], 104, 640, CREAM, "m", 0)
    small(cv, t, 47.3, 54.8, "CASSIOPEIA A · IMAGEN REAL DE UN REMANENTE", 1190, GOLD, 22, 4, .75); return cv
def sc_K(t):   # 54.6–65.4 cielo real; una luz se apaga; llamada final
    u = sm(lin(t, 54.6, 62.0)); ATA = P["ATA"]; z = 1.5 + .6 * u; cv = view("milkyway_atacama", ATA[0], ATA[1], z) * (.62 - .25 * sm(lin(t, 61.2, 62.4)))
    sx, sy = spos("milkyway_atacama", P["ATA_STAR"], ATA[0], ATA[1], z)
    fade = 1 - sm(lin(t, 58.3, 58.9)); fl = 1 if t < 58.2 else (.6 + .4 * (math.sin(t * 50) > 0))
    ov = np.zeros_like(cv)
    if fade * fl > 0: glow(cv, sx, sy, 1.9 * fade * fl, 12, (255, 235, 210), .6)
    reticle(ov, sx, sy, 58 - 6 * lin(t, 55, 58), CREAM, .85 * (1 - sm(lin(t, 61.2, 61.9))), 3)
    if t > 59.5:  # su última luz viaja hacia nosotros: estela radial
        k = lin(t, 59.5, 62.6); 
        for a_ in np.linspace(0, 6.283, 36, endpoint=False):
            r1 = 30 + 700 * k ** 2; r2 = r1 + 60 + 340 * k; line(ov, (sx + r1 * math.cos(a_), sy + r1 * math.sin(a_)), (sx + r2 * math.cos(a_), sy + r2 * math.sin(a_)), (255, 245, 225), 2, .35 * (1 - k) * k * 4 * .5)
    cv += ov
    if t > 58.4: glow(cv, sx, sy, .5 * sm(lin(t, 59.8, 62.4)) * (1 - sm(lin(t, 62.4, 63.0))), 22, (255, 240, 220), .5)
    txt(cv, t, 58.7, 62.1, ["UNA ESTRELLA QUE", "MURIÓ EN SILENCIO"], 84, 560, CREAM, "m", 0)
    small(cv, t, 55.0, 62.0, "CIELO REAL (ESO) · ESTRELLA SIMBÓLICA", 1200, CREAM, 22, 4, .7)
    if t > 62.0:  # tarjeta final
        a = sm(lin(t, 62.0, 62.9)); cv *= (1 - .0)
        ov = np.zeros_like(cv); cv2.rectangle(ov, (W // 2 - 85, 560), (W // 2 + 85, 566), tuple(float(c * a) for c in RED), -1); cv += ov
        put(cv, tl(["ARCHIVO NEXO"], 66, GOLD, "m", 10), W // 2, 600, a, (1 - eo(lin(t, 62.0, 62.9))) * 20)
        txt(cv, t, 62.7, 65.5, ["Si te intrigan los", "misterios del universo,", "sigue Archivo Nexo."], 62, 770, CREAM, "m", 0)
    return cv
SCENES = [(0, 3.8, sc_A, 0), (3.8, 6.8, sc_B, 0), (6.8, 10.9, sc_C, .45), (10.9, 15.5, sc_D, 0), (15.5, 19.0, sc_E1, 0), (19.0, 28.8, sc_G, 0), (28.8, 36.7, sc_H, .3), (36.7, 46.7, sc_I, .5), (46.7, 54.6, sc_J, .6), (54.6, 65.5, sc_K, 0)]
_V = None; _WM = None
def frame(i):
    global _V, _WM
    t = i / FPS; cv = None
    for k, (a, b, fn, xf) in enumerate(SCENES):
        if a <= t < b + 1e-9 or k == len(SCENES) - 1:
            cv = fn(t)
            nxt = SCENES[k + 1] if k + 1 < len(SCENES) else None
            if nxt and nxt[3] > 0 and t > b - nxt[3] and False: pass
            break
    # fundido de entrada a la escena siguiente (cruzado): la escena entrante se funde sobre la anterior
    for k, (a, b, fn, xf) in enumerate(SCENES):
        if xf > 0 and a - 1e-9 <= t < a + xf:
            prev = SCENES[k - 1][2](t) if False else None
    if _V is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)); _V = (1 - .42 * np.clip(r - .35, 0, 1) ** 1.6)[..., None].astype(np.float32)
    cv = cv * _V
    if _WM is None: _WM = tl(["ARCHIVO NEXO"], 26, GOLD, "i", 9)
    if t < 61.8: put(cv, _WM, W // 2, 168, .55)
    g = np.random.default_rng(i).standard_normal((H // 3, W // 3)).astype(np.float32); cv += cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * 2.4
    return np.clip(cv, 0, 255).astype(np.uint8)
def frame_x(i):  # con disolvencias
    t = i / FPS
    for k, (a, b, fn, xf) in enumerate(SCENES):
        if k > 0 and xf > 0 and a <= t < a + xf:
            al = sm((t - a) / xf); prev = SCENES[k - 1][2]
            return prev, fn, al
    return None
def render(i):
    t = i / FPS; x = frame_x(i)
    global _FN
    if x:
        prev, fn, al = x; SC = lambda tt: prev(min(tt, 1e9)) * (1 - al) + fn(tt) * al
        orig = None
    return None
def compose(i):
    t = i / FPS; x = frame_x(i)
    def pick(tt):
        for a, b, fn, xf in SCENES:
            if a <= tt < b: return fn
        return SCENES[-1][2]
    if x: prev, fn, al = x; cv = prev(t) * (1 - al) + fn(t) * al
    else: cv = pick(t)(t)
    global _V, _WM
    if _V is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)); _V = (1 - .42 * np.clip(r - .35, 0, 1) ** 1.6)[..., None].astype(np.float32)
    cv = cv * _V
    if _WM is None: _WM = tl(["ARCHIVO NEXO"], 26, GOLD, "i", 9)
    if t < 61.8: put(cv, _WM, W // 2, 168, .55)
    g = np.random.default_rng(i).standard_normal((H // 3, W // 3)).astype(np.float32); cv += cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * 2.4
    return np.clip(cv, 0, 255).astype(np.uint8)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "still":
        for tt in a[1].split(","):
            cv2.imwrite(f"{a[2]}_{float(tt):05.2f}.png", cv2.cvtColor(compose(int(float(tt) * FPS)), cv2.COLOR_RGB2BGR))
    else:
        f0, f1, out = int(a[1]), int(a[2]), a[3]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(f0, min(f1, N)): p.stdin.write(compose(i).tobytes())
        p.stdin.close(); p.wait()
