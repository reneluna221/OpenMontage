#!/usr/bin/env python3
"""ARCHIVO NEXO · ALERTA GLOBAL 001 — escenas originales 1080x1920 (Pillow/NumPy, CPU).
Todo es animación propia sin recursos de terceros. Uso:
  python3 nexo_scenes.py frames A B out.mp4     # renderiza fotogramas [A,B) a MP4
  python3 nexo_scenes.py still T out.png        # un fotograma en el segundo T
"""
import sys, math, random, subprocess, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
DUR = 157.649
NF = math.ceil(DUR * FPS)
CX = 510                       # centro de la zona segura (x 60–960)
CY_ = (60, 960)
BG = (4, 8, 16); CY = (64, 214, 255); AM = (247, 147, 26); RD = (255, 84, 84)
WH = (236, 244, 255); GR = (104, 126, 154); DK = (12, 22, 38); GN = (90, 230, 170)

_fc = {}
def MAN(sz):
    k = ("m", sz)
    if k not in _fc:
        f = ImageFont.truetype(os.path.join(HERE, "assets/Manrope-Bold.ttf"), sz)
        try: f.set_variation_by_axes([800])
        except Exception: pass
        _fc[k] = f
    return _fc[k]
def INT(sz, w="SemiBold"):
    k = ("i", sz, w)
    if k not in _fc: _fc[k] = ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", sz)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def sm(x): x = clamp(x); return x * x * (3 - 2 * x)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def C(c, a=1.0): return (c[0], c[1], c[2], int(255 * clamp(a)))
def lerp(a, b, k): return a + (b - a) * k
def mix(c1, c2, k): return tuple(int(lerp(c1[i], c2[i], k)) for i in range(3))
def fmt(n): return f"{int(n):,}".replace(",", ".")

# ---------- fondo (calculado una vez) ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .42) / (H * .6)) ** 2)
BGARR = np.zeros((H, W, 3), np.float32)
for i, c in enumerate((BG[0] + 6, BG[1] + 14, BG[2] + 30)): BGARR[..., i] = c * np.clip(1.15 - _r, 0, 1) + BG[i] * .5
VIG = np.clip(1.08 - 0.55 * _r ** 2.2, .25, 1).astype(np.float32)[..., None]
def _rain():
    random.seed(7); im = Image.new("RGB", (W, H * 2)); d = ImageDraw.Draw(im, "RGBA"); f = INT(22, "Medium")
    for x in range(40, W, 56):
        y0 = random.randint(0, H); n = random.randint(16, 40)
        for j in range(n):
            ch = random.choice("0123456789abcdef"); a = 22 + int(50 * j / n)
            for off in (0, H):
                y = (y0 + j * 30) % H + off
                d.text((x, y), ch, font=f, fill=(64, 214, 255, a))
    return np.asarray(im, np.float32)
RAIN = _rain()

class Cv:
    def __init__(s, t, tint=0.0):
        off = int((t * 36) % H)
        a = BGARR + RAIN[off:off + H] * (0.55 - 0.25 * tint)
        s.im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        s.d = ImageDraw.Draw(s.im, "RGBA")
        s.g = Image.new("RGB", (W // 4, H // 4)); s.gd = ImageDraw.Draw(s.g, "RGBA")
    # texto
    def text(s, xy, txt, font, col=WH, a=1.0, anchor="mm"):
        if a > .01: s.d.text(xy, txt, font=font, fill=C(col, a), anchor=anchor)
    def gtext(s, xy, txt, sz, col, a=1.0, man=True):
        if a <= .01: return
        f = (MAN if man else INT)(max(6, sz // 4)); s.gd.text((xy[0] / 4, xy[1] / 4), txt, font=f, fill=C(col, a), anchor="mm")
    def line(s, pts, col, w=4, a=1.0, glow=0.0):
        if a <= .01: return
        s.d.line(pts, fill=C(col, a), width=w, joint="curve")
        if glow: s.gd.line([(x / 4, y / 4) for x, y in pts], fill=C(col, a * glow), width=max(1, w // 3), joint="curve")
    def gcirc(s, x, y, r, col, a=1.0): s.gd.ellipse([(x - r) / 4, (y - r) / 4, (x + r) / 4, (y + r) / 4], fill=C(col, a))
    def circ(s, x, y, r, col, a=1.0, glow=0.0, outline=None, ow=3):
        if a <= .01: return
        s.d.ellipse([x - r, y - r, x + r, y + r], fill=C(col, a) if col else None, outline=C(outline, a) if outline else None, width=ow)
        if glow: s.gd.ellipse([(x - r) / 4, (y - r) / 4, (x + r) / 4, (y + r) / 4], fill=C(col or outline, a * glow))
    def rrect(s, box, r, fill=None, outline=None, ow=2, a=1.0, glow=0.0):
        if a <= .01 or box[2] <= box[0] + 14 or box[3] <= box[1] + 14: return
        s.d.rounded_rectangle(box, r, fill=C(fill, a) if fill else None, outline=C(outline, a) if outline else None, width=ow)
        if glow: s.gd.rounded_rectangle([v / 4 for v in box], r / 4, outline=C(outline or fill, a * glow), width=max(1, ow // 3))
    def dashed(s, box, col, w=3, a=1.0, dash=16, gap=10):
        if a <= .01: return
        x0, y0, x1, y1 = box
        def hl(y):
            x = x0
            while x < x1: s.d.line([(x, y), (min(x + dash, x1), y)], fill=C(col, a), width=w); x += dash + gap
        def vl(x):
            y = y0
            while y < y1: s.d.line([(x, y), (x, min(y + dash, y1))], fill=C(col, a), width=w); y += dash + gap
        hl(y0); hl(y1); vl(x0); vl(x1)
    def finish(s, gain=1.7):
        gb = s.g.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR).point(lambda v: min(255, int(v * gain)))
        im = ImageChops.add(s.im, gb)
        return np.asarray(im, np.float32) * VIG

def wrap(txt, font, maxw):
    out, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) <= maxw: cur = t
        else: out.append(cur); cur = w
    return out + [cur]

def heading(cv, txt, y, t, t0, col=WH, sz=60, sub=None, subcol=CY):
    k = eo(seg(t, t0, t0 + .5))
    if k <= 0: return
    lines = wrap(txt, MAN(sz), 860)
    for i, l in enumerate(lines): cv.text((CX, y + i * (sz + 10) + (1 - k) * 20), l, MAN(sz), col, k)
    if sub: cv.text((CX, y + len(lines) * (sz + 10) + 8), sub, INT(34, "SemiBold"), subcol, k)

def tag(cv, txt, t, t0, y=1296):
    k = eo(seg(t, t0, t0 + .6))
    if k > 0:
        for i, l in enumerate(wrap(txt, INT(28, "Medium"), 860)): cv.text((CX, y + i * 36), l, INT(28, "Medium"), GR, k * .95)

def legend(cv, t, t0, y=1352):
    k = eo(seg(t, t0, t0 + .6))
    if k <= 0: return
    cv.circ(CX - 330, y, 11, CY, k); cv.text((CX - 304, y), "HECHO REPORTADO", INT(28, "SemiBold"), WH, k, "lm")
    cv.circ(CX + 40, y, 11, None, k, outline=AM, ow=3); cv.text((CX + 66, y), "HIPÓTESIS", INT(28, "SemiBold"), AM, k, "lm")

# ---------- iconos ----------
def padlock(cv, x, y, sz, col, a=1.0, opn=0.0, glow=0.0):
    bw, bh = sz, sz * .8
    cv.rrect([x - bw / 2, y, x + bw / 2, y + bh], sz * .12, fill=mix(DK, col, .22), outline=col, ow=5, a=a, glow=glow)
    sh = sz * .32; lift = opn * sz * .28
    cv.d.arc([x - sh, y - sh * 1.7 - lift, x + sh, y + sh * .3 - lift], 180, 360, fill=C(col, a), width=7)
    cv.d.line([(x - sh, y - sh * .7 - lift), (x - sh, y + 2 - lift * .0 - (0 if opn < .5 else sz * .05))], fill=C(col, a), width=7)
    cv.d.line([(x + sh, y - sh * .7 - lift), (x + sh, y + 2 if opn < .5 else y - sz * .1)], fill=C(col, a), width=7)
    cv.circ(x, y + bh * .42, sz * .08, col, a); cv.d.line([(x, y + bh * .42), (x, y + bh * .72)], fill=C(col, a), width=6)
    if glow: cv.gd.arc([(x - sh) / 4, (y - sh * 1.7 - lift) / 4, (x + sh) / 4, (y + sh * .3 - lift) / 4], 180, 360, fill=C(col, a * glow), width=2)
def icon_env(cv, x, y, s, col, a):
    cv.rrect([x - s, y - s * .65, x + s, y + s * .65], 8, outline=col, ow=4, a=a)
    cv.d.line([(x - s, y - s * .65), (x, y + s * .1), (x + s, y - s * .65)], fill=C(col, a), width=4)
def icon_doc(cv, x, y, s, col, a):
    cv.rrect([x - s * .7, y - s * .85, x + s * .7, y + s * .85], 8, outline=col, ow=4, a=a)
    for i in range(4): cv.d.line([(x - s * .4, y - s * .4 + i * s * .35), (x + s * .4 - (i == 3) * s * .4, y - s * .4 + i * s * .35)], fill=C(col, a), width=4)
def icon_tx(cv, x, y, s, col, a):
    cv.d.line([(x - s, y - s * .3), (x + s * .6, y - s * .3)], fill=C(col, a), width=5); cv.d.polygon([(x + s * .6, y - s * .55), (x + s, y - s * .3), (x + s * .6, y - s * .05)], fill=C(col, a))
    cv.d.line([(x + s, y + s * .3), (x - s * .6, y + s * .3)], fill=C(col, a), width=5); cv.d.polygon([(x - s * .6, y + s * .05), (x - s, y + s * .3), (x - s * .6, y + s * .55)], fill=C(col, a))

# ---------- curva elíptica y^2 = x^3 + 7 ----------
def ec_add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if abs(x1 - x2) < 1e-9 and abs(y1 + y2) < 1e-9: return None
    m = 3 * x1 * x1 / (2 * y1) if abs(x1 - x2) < 1e-9 else (y2 - y1) / (x2 - x1)
    x3 = m * m - x1 - x2; return (x3, m * (x1 - x3) - y1)
def pick_G():
    for i in range(0, 90):
        x0 = -1.85 + i * .01; G = (x0, math.sqrt(x0 ** 3 + 7)); pts = [G]; ok = True
        for n in range(2, 6):
            p = ec_add(pts[-1], G)
            if p is None or not (-1.9 < p[0] < 2.6 and abs(p[1]) < 5.0): ok = False; break
            pts.append(p)
        if ok: return pts
    return [(-1.0, math.sqrt(6)), (0.5, 2.7), (1.0, -2.8), (-1.5, 1.9), (2.0, 3.3)]
EC = pick_G()
ECX0, ECY0, ECSX, ECSY = 130, 700, 160, 60      # píxeles de (x=0,y=0) y escala
def e2p(p): return (ECX0 + (p[0] + 1.0) * ECSX * .85 + 130, ECY0 - p[1] * ECSY)
def curve_pts(prog=1.0):
    pts = []; n = 150
    xs = np.linspace(-(7 ** (1 / 3)) + 1e-6, 2.55, n)
    top = [(x, math.sqrt(x ** 3 + 7)) for x in xs]; bot = [(x, -y) for x, y in reversed(top)]
    allp = [e2p(p) for p in (list(reversed(top)) + bot[::-1][::-1][::-1] if False else list(reversed(top)) + [(x, -math.sqrt(x ** 3 + 7)) for x in xs])]
    return allp[: max(2, int(len(allp) * prog))]
def draw_curve(cv, prog, col=CY, a=1.0, w=6):
    p = curve_pts(prog); cv.line(p, col, w, a, glow=.9)

# =========================================================================================
#  ESCENAS
# =========================================================================================
def s1(t):  # 0–7.5  GANCHO: vuelo por la cadena inmóvil
    cv = Cv(t, tint=0); lit = seg(t, 6.1, 6.5)
    vp = (CX, 860); cam = t * 1.35
    k0 = int(cam)
    for j in range(13, -1, -1):
        z = j - (cam - k0) + .65; n = k0 + j; s = 1 / (.55 * z + .30)
        cx = CX + math.sin(n * .8) * 170 * s * .9; cy = vp[1] + math.cos(n * .6) * 110 * s * .7 + 40 * s
        bw, bh = 330 * s, 210 * s; fade = clamp(1.3 - z / 11) * clamp((z - .65) / .5 + .15)
        near = (j == 0 and lit > 0)
        col = mix((70, 120, 175), AM, lit) if near else (70, 120, 175)
        if z < 5 and n > 0:  # eslabón hacia el bloque siguiente
            z2 = z + 1; s2 = 1 / (.55 * z2 + .30); n2 = n + 1
            c2 = (CX + math.sin(n2 * .8) * 170 * s2 * .9, vp[1] + math.cos(n2 * .6) * 110 * s2 * .7 + 40 * s2)
            cv.line([(cx, cy), c2], (70, 120, 175), max(2, int(5 * s)), fade * .6)
        x0, y0, x1, y1 = cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2
        cv.rrect([x0, y0, x1, y1], 14 * s, fill=(10, 20, 38), outline=col, ow=max(2, int(5 * s)), a=fade * .9, glow=.8 if near else .35)
        if s > .5:
            random.seed(n)
            for r in range(3):
                hx = "".join(random.choice("0123456789abcdef") for _ in range(10))
                cv.text((x0 + 20 * s, y0 + (40 + 36 * r) * s), hx, INT(max(10, int(26 * s)), "Medium"), col, fade * .8, "lm")
            cv.text((x1 - 18 * s, y1 - 24 * s), f"#{n:03d}", INT(max(10, int(24 * s)), "Medium"), col, fade * .8, "rm")
        if near: [cv.gcirc(cx, cy, 190 * s * lit * (1 - i / 7), AM, .045) for i in range(7)]
    # título legible sin sonido
    f = 1 - seg(t, 6.1, 6.3)
    cv.text((CX, 330), "+16 AÑOS", MAN(190), WH, f); cv.text((CX, 470), "SIN MOVERSE", MAN(78), CY, f)
    p = seg(t, .3, 5.8); yr = int(2009 + 17 * eo(p))
    cv.line([(110, 560), (910, 560)], GR, 3, f * .6); cv.line([(110, 560), (110 + 800 * eo(p), 560)], CY, 5, f, glow=1)
    cv.circ(110 + 800 * eo(p), 560, 12, CY, f, glow=1)
    cv.text((110, 600), "2009", INT(34, "SemiBold"), GR, f, "lm"); cv.text((910, 600), str(yr) if p < 1 else "2026", INT(34, "SemiBold"), CY, f, "rm")
    if lit > 0:
        a = eo(seg(t, 6.35, 6.9)); jit = int(6 * math.sin(t * 90) * (1 - a))
        cv.text((CX + jit, 330), "HASTA ESTA", MAN(100), AM, a); cv.text((CX - jit, 450), "SEMANA", MAN(150), WH, a)
    return cv.finish()

def s2(t):  # 7.5–15.4  comunicado de la NSA
    L = t - 7.5; cv = Cv(t, tint=.2); k = eo(seg(L, .2, 1.0))
    y0 = 330 + (1 - k) * 160; x0, x1 = 100, 920; yb = y0 + 760
    amb = .5 + .5 * math.sin(t * 5) if t > 12.0 else 0
    cv.rrect([x0, y0, x1, yb], 26, fill=(10, 20, 36), outline=mix(CY, AM, seg(t, 13.4, 14.2)), ow=3, a=k, glow=.6 + .5 * amb)
    cv.rrect([x0, y0, x1, y0 + 92], 26, fill=(22, 40, 66), a=k)
    cv.text((x0 + 36, y0 + 46), "COMUNICADO OFICIAL", INT(32, "Bold"), CY, k, "lm")
    cv.text((x1 - 36, y0 + 46), "2 DIC 2026", INT(32, "Bold"), WH, k, "rm")
    cv.text((x0 + 36, y0 + 150), "Agencia de Seguridad Nacional · EE. UU.", INT(34, "Medium"), GR, eo(seg(L, 1.2, 1.8)), "lm")
    tt = "Recomienda acelerar la transición a la criptografía poscuántica"
    lines = wrap(tt, MAN(60), 730); ch = int(len(tt) * seg(L, 2.0, 5.0)); sh = 0
    for i, l in enumerate(lines):
        part = tt[sh:sh + len(l) + 1][:max(0, ch - sh)].strip(); sh += len(l) + 1
        cv.text((x0 + 44, y0 + 250 + i * 76), part, MAN(60), WH, k, "lm")
    hl = seg(L, 5.0, 6.4)                                  # subrayado de resalte
    cv.d.rectangle([x0 + 44, y0 + 250 + 3 * 76 - 20, x0 + 44 + 730 * hl, y0 + 250 + 3 * 76 - 14], fill=C(AM, k))
    for i in range(5):                                     # líneas de texto (representación)
        w = [700, 640, 720, 560, 380][i] * eo(seg(L, 2.4 + i * .25, 3.4 + i * .25))
        cv.rrect([x0 + 44, y0 + 540 + i * 34, x0 + 44 + w, y0 + 552 + i * 34], 6, fill=(60, 84, 120), a=k * .8)
    st = eo(seg(t, 13.4, 13.9))
    if st > 0:
        cv.rrect([x0 + 440, y0 + 600, x0 + 780, y0 + 690], 12, outline=AM, ow=5, a=st, glow=1)
        cv.text((x0 + 610, y0 + 645), "ADVERTENCIA", MAN(48), AM, st)
    cv.text((CX, yb + 52), "Representación editorial · resumen propio, no es una cita literal", INT(28, "Medium"), GR, k)
    tag(cv, "Fuente: comunicado de la NSA (nsa.gov)", t, 9.0, yb + 102)
    return cv.finish()

def s3(t):  # 15.4–28.4  IA → sistemas criptográficos → qué protegen
    L = t - 15.4; cv = Cv(t, tint=.3)
    conv = sm(seg(t, 20.2, 22.0)); layers = [3, 5, 5, 3]; nodes = []
    for li, n in enumerate(layers):
        for i in range(n):
            x = 190 + li * 240; y = 560 + (i - (n - 1) / 2) * 120
            nodes.append((x, y, li))
    lk = seg(t, 20.8, 22.2)
    for k_, (x, y, li) in enumerate(nodes):          # conexiones y señales
        for (x2, y2, l2) in nodes:
            if l2 == li + 1 and (k_ * 7 + int(x2 + y2)) % 3 == 0:
                a = .35 * (1 - conv) * eo(seg(L, .3, 1.5))
                cv.line([(x, y), (x2, y2)], CY, 2, a)
                ph = (t * .9 + (k_ * .13)) % 1
                cv.circ(lerp(x, x2, ph), lerp(y, y2, ph), 5, CY, a * 2.5, glow=1)
    for (x, y, li) in nodes:
        px = lerp(x, CX, conv); py = lerp(y, 560, conv)
        cv.circ(px, py, 13 * (1 - .6 * conv), WH, eo(seg(L, .2, 1.2)) * (1 - conv * .85), glow=.9)
    if t >= 15.6 and t < 21.2: cv.text((CX, 340), "INTELIGENCIA ARTIFICIAL", MAN(54), CY, eo(seg(t, 15.6, 16.1)) * (1 - seg(t, 20.4, 21.0)))
    if conv < 1: cv.text((CX, 1000), "descubrimientos que afectan a ciertos sistemas", INT(36, "Medium"), GR, eo(seg(t, 18.8, 19.6)) * (1 - conv)) if False else None
    py_ = 700 if t < 23.6 else lerp(700, 660, sm(seg(t, 23.6, 24.4)))
    if lk > 0:
        padlock(cv, CX, py_ - 140, 230, CY, a=eo(lk), glow=1)
        for i in range(10):                              # flujo de hexadecimal a través del candado
            ph = (t * .6 + i * .1) % 1; random.seed(i + int(t * 6))
            cv.text((CX - 260 + 520 * ph, py_ + 120 + 14 * math.sin(i)), random.choice("0123456789abcdef") * 2, INT(30, "Medium"), CY, .5 * eo(lk) * (1 - abs(ph - .5) * 1.6))
    if t >= 21.2: heading(cv, "SISTEMAS CRIPTOGRÁFICOS", 340, t, 21.2, CY, 54) if False else None
    if 21.2 <= t < 23.6: cv.text((CX, 960), "SISTEMAS CRIPTOGRÁFICOS", MAN(54), WH, eo(seg(t, 21.2, 21.8)) * (1 - seg(t, 23.2, 23.6)))
    if t >= 23.64:
        a = eo(seg(t, 23.64, 24.4)); cv.text((CX, 960), "LA TECNOLOGÍA QUE PROTEGE", MAN(46), WH, a);
        for (x, tx, ic, lab) in ((205, 25.16, icon_env, "COMUNICACIONES"), (CX, 26.38, icon_doc, "DOCUMENTOS"), (815, 27.28, icon_tx, "TRANSACCIONES")):
            k = eo(seg(t, tx, tx + .5))
            if k > 0:
                cv.rrect([x - 135, 1030 + (1 - k) * 30, x + 135, 1260 + (1 - k) * 30], 22, fill=(12, 26, 46), outline=CY, ow=3, a=k, glow=.6)
                ic(cv, x, 1105 + (1 - k) * 30, 50, CY, k); cv.text((x, 1215 + (1 - k) * 30), lab, INT(27, "Bold"), WH, k)
    return cv.finish()

COMP = ["Amazon", "Anthropic", "Apple", "Cloudflare", "Google", "Microsoft", "OpenAI", "Oracle"]
LIGHT = {"Google": 37.26, "Microsoft": 38.06, "Apple": 39.06, "Amazon": 39.72, "Anthropic": 40.46, "OpenAI": 41.4, "Cloudflare": 41.95, "Oracle": 42.1}
def s4(t):  # 28.4–42.3  ocho empresas
    L = t - 28.4; cv = Cv(t, tint=.2)
    heading(cv, "DECLARACIÓN CONJUNTA", 330, t, 28.7, WH, 62, "2 DIC 2026 · 8 EMPRESAS")
    cnt = eo(seg(t, 30.2, 30.9))
    for i, name in enumerate(COMP):
        col_, row = i % 2, i // 2
        x0 = 78 + col_ * 444; y0 = 520 + row * 156; x1, y1 = x0 + 420, y0 + 134
        appear = eo(seg(t, 30.4 + i * .12, 31.0 + i * .12)); lt = eo(seg(t, LIGHT[name], LIGHT[name] + .4))
        if appear <= 0: continue
        cv.rrect([x0, y0, x1, y1], 20, fill=mix((10, 20, 36), (20, 70, 100), lt), outline=mix(GR, CY, lt), ow=3, a=appear, glow=.9 * lt)
        cv.text(((x0 + x1) / 2, (y0 + y1) / 2), name, MAN(52), mix(GR, WH, lt), appear)
        if lt > 0: cv.rrect([x0 - 6 * lt, y0 - 6 * lt, x1 + 6 * lt, y1 + 6 * lt], 24, outline=CY, ow=2, a=(1 - lt) * .8)
    # hilo central: apoyo a una transición acelerada
    pr = sm(seg(t, 32.8, 35.6))
    cv.rrect([100, 1170, 920, 1182], 6, fill=(30, 50, 80), a=eo(seg(t, 32.8, 33.4)))
    cv.rrect([100, 1170, 100 + 820 * pr, 1182], 6, fill=CY, a=eo(seg(t, 32.8, 33.4)), glow=1)
    if t >= 33.0:
        cv.text((CX, 1224), "Respaldan acelerar la migración a criptografía poscuántica", INT(29, "SemiBold"), WH, eo(seg(t, 33.0, 33.8)))
    tag(cv, "Fuente: declaración conjunta publicada por OpenAI, 2 dic 2026", t, 36.0, 1290)
    return cv.finish()

def s5(t):  # 42.3–51.0  cronología documental
    L = t - 42.3; cv = Cv(t, tint=.5)
    heading(cv, "CRONOLOGÍA", 330, t, 42.4, WH, 62)
    top, bot = 450, 1180; xl = 150
    pr = sm(seg(t, 42.6, 50.6)); cv.line([(xl, top), (xl, bot)], (40, 62, 96), 6, 1)
    cv.line([(xl, top), (xl, top + (bot - top) * pr)], CY, 6, 1, glow=1); cv.circ(xl, top + (bot - top) * pr, 10, WH, 1, glow=1)
    items = [(480, 42.8, "2 DIC", "La NSA recomienda acelerar la transición poscuántica.", "Ocho empresas respaldan la recomendación.", True),
             (790, 47.3, "3–4 DIC", "Se reportan movimientos de 3.400 BTC antiguos.", "Datos de Arkham, publicados por CoinDesk.", True),
             (1100, 50.2, "¿RELACIÓN?", "No hay evidencia pública concluyente", "de que una cosa causara la otra.", False)]
    for (y, tt, dte, l1, l2, fact) in items:
        k = eo(seg(t, tt, tt + .6))
        if k <= 0: continue
        col = CY if fact else AM
        if fact: cv.circ(xl, y, 20, col, k, glow=1)
        else: cv.circ(xl, y, 20, BG, k, outline=AM, ow=5, glow=1)
        cv.text((xl + 60, y - 56 + (1 - k) * 14), dte, MAN(66), col, k, "lm")
        ll = wrap(l1, INT(33, "SemiBold"), 740); l2s = wrap(l2, INT(33, "Medium"), 740)
        for i, l in enumerate(ll): cv.text((xl + 60, y + 6 + i * 42 + (1 - k) * 14), l, INT(33, "SemiBold"), WH, k, "lm")
        for i, l in enumerate(l2s): cv.text((xl + 60, y + 6 + (len(ll) + i) * 42 + 8 + (1 - k) * 14), l, INT(33, "Medium"), GR, k, "lm")
        if not fact: cv.dashed([xl + 40, y - 100, xl + 770, y + 92], AM, 3, k * .8)
    legend(cv, t, 43.4, 1352)
    return cv.finish()

# bóvedas de monedas: 68 = 8+14+20+26
RINGS = [(8, 100), (14, 190), (20, 280), (26, 370)]
def coins():
    out = []
    for ri, (n, R) in enumerate(RINGS):
        for i in range(n):
            a = 2 * math.pi * i / n + ri * .4; out.append((a, R, ri))
    out.sort(key=lambda c: (c[0] % (2 * math.pi)) + c[2] * .15)
    return out
COINS = coins()
COIN_T0, COIN_T1 = 51.3, 56.55
def coin_time(k): return COIN_T0 + (COIN_T1 - COIN_T0) * k / 67
def s6(t):  # 51.0–66.0  revelación: 68 × 50 BTC
    cv = Cv(t, tint=.8); vc = (CX, 740)
    lit_n = sum(1 for k in range(68) if t >= coin_time(k))
    for k, (a, R, ri) in enumerate(COINS):
        x = vc[0] + R * math.cos(a); y = vc[1] + R * math.sin(a); ct = coin_time(k); on = eo(seg(t, ct, ct + .35))
        pulse = 1 + .08 * math.sin(t * 3 + k)
        col = mix((34, 56, 84), AM, on); r = 32 * (1 + .35 * (1 - seg(t, ct, ct + .3)) * (t >= ct))
        cv.circ(x, y, r * pulse, mix((10, 20, 36), (80, 48, 6), on), 1, outline=col, ow=4, glow=.9 * on)
        if on > .1: cv.text((x, y), "50", INT(24, "Bold"), mix(GR, (255, 214, 140), on), 1)
        if t >= ct and t < ct + .25: cv.circ(x, y, 60 * (t - ct) / .25 + 10, None, 1 - (t - ct) / .25, outline=AM, ow=3)
    heading(cv, "SE MUEVEN MONEDAS ANTIGUAS", 262, t, 51.2, WH, 50) if t < 56.5 else None
    if t >= 56.5:
        a = eo(seg(t, 56.5, 57.0)); cv.text((CX, 262), "68 TRANSFERENCIAS × 50 BTC", MAN(52), AM, a)
    n_show = 50 * lit_n if t < 56.62 else 3400 * (1 if t > 57.4 else 1)
    if t >= 51.3:
        big = 1 + .25 * (1 - seg(t, 56.62, 57.5)) if t >= 56.62 else 1
        cv.text((CX, 1200), f"{fmt(n_show)} BTC", MAN(int(128 * big)), WH if t < 56.62 else AM, 1)
        if t >= 56.62: cv.gtext((CX, 1200), f"{fmt(n_show)} BTC", int(128 * big), AM, .9)
    if t >= 59.6:
        a = eo(seg(t, 59.6, 60.4)); cv.text((CX, 1304), "≈ US$ 183 MILLONES", INT(66, "ExtraBold"), WH, a)
        cv.text((CX, 1368), "al momento de las transferencias", INT(34, "Medium"), GR, eo(seg(t, 62.0, 62.8)))
    tag(cv, "Datos de Arkham · reportados por CoinDesk y Crypto Briefing", t, 60.5, 1420)
    return cv.finish()

def s7(t):  # 66.0–74.7  inactividad
    L = t - 66.0; cv = Cv(t, tint=.4)
    heading(cv, "RECOMPENSAS DE MINERÍA ANTIGUAS", 320, t, 66.2, WH, 50)
    p = sm(seg(t, 67.0, 73.6)); x0, x1, y = 110, 910, 700
    yrs = list(range(2009, 2027)); n = len(yrs)
    cv.text((CX, 470), "+16 AÑOS", MAN(150), WH, eo(seg(t, 66.6, 67.4)))
    cv.text((CX, 575), "INACTIVAS", MAN(64), CY, eo(seg(t, 66.8, 67.6)))
    cv.line([(x0, y), (x1, y)], (40, 62, 96), 6, 1); cv.line([(x0, y), (x0 + (x1 - x0) * p, y)], GR, 6, 1)
    for i, yr in enumerate(yrs):
        xx_ = x0 + (x1 - x0) * i / (n - 1); done = p >= i / (n - 1)
        cv.line([(xx_, y - 16), (xx_, y + 16)], CY if done else (50, 76, 110), 4, 1)
        if i % 3 == 0 or i == n - 1: cv.text((xx_, y + 52), str(yr), INT(26, "Medium"), WH if done else GR, 1)
    # años acumulándose como bloques
    for i in range(n - 1):
        k = eo(seg(p, i / (n - 1), (i + 1) / (n - 1)))
        bx = x0 + (x1 - x0) * i / (n - 1)
        cv.rrect([bx + 4, 1000 - 140 * k, bx + (x1 - x0) / (n - 1) - 4, 1000], 5, fill=mix(DK, GR, .25), outline=GR, ow=2, a=k * .9)
    cv.circ(x0 + (x1 - x0) * p, y, 12, WH, 1, glow=1)
    cv.text((x0, y - 70), "2009", MAN(40), AM, eo(seg(t, 66.8, 67.4)), "lm")
    if t >= 73.6:
        a = eo(seg(t, 73.6, 74.2)); cv.circ(x1, y, 24 + 14 * math.sin(t * 8), AM, a * .5, glow=1); cv.text((x1 - 10, y - 70), "3–4 DIC 2026", MAN(36), AM, a, "rm")
    tag(cv, "Monedas minadas como recompensas de 50 BTC · inactivas más de 16 años", t, 68.0, 1090)
    return cv.finish()

def bez(p0, p1, p2, k): return ((1 - k) ** 2 * p0[0] + 2 * (1 - k) * k * p1[0] + k * k * p2[0], (1 - k) ** 2 * p0[1] + 2 * (1 - k) * k * p1[1] + k * k * p2[1])
def s8(t):  # 74.7–92.8  hacia nuevas direcciones
    L = t - 74.7; cv = Cv(t, tint=.5)
    heading(cv, "¿ADÓNDE FUERON?", 320, t, 74.9, WH, 66)
    random.seed(4); left = [(180 + random.uniform(-90, 90), 640 + random.uniform(-110, 110)) for _ in range(18)]
    right = [(840 + random.uniform(-70, 70), 640 + random.uniform(-110, 110)) for _ in range(18)]
    cv.text((255, 840), "DIRECCIONES ANTIGUAS", INT(30, "Bold"), GR, eo(seg(t, 75.2, 75.8)))
    nw = eo(seg(t, 80.14, 81.0))
    for (x, y) in left: cv.circ(x, y, 9, GR, .8 * eo(seg(t, 75.0, 75.8)), glow=.2)
    for i, (x, y) in enumerate(right): cv.circ(x, y, 9 + 3 * math.sin(t * 4 + i), CY, nw, glow=1)
    if nw > 0: cv.text((770, 840), "NUEVAS DIRECCIONES", INT(30, "Bold"), CY, nw)
    # plataformas de compraventa: sin flujo hacia allí
    ex = eo(seg(t, 77.0, 77.8))
    if ex > 0:
        cv.dashed([310, 930, 710, 1030], GR, 3, ex * .7); cv.text((510, 980), "PLATAFORMAS DE COMPRAVENTA", INT(26, "SemiBold"), GR, ex)
        cv.text((510, 1062), "no parecían dirigirse hacia aquí", INT(28, "Medium"), GR, eo(seg(t, 78.6, 79.4)) * .9)
    fl = seg(t, 80.14, 82.0)
    if fl > 0:
        for i in range(36):
            ph = ((t - 80.14) * .45 + i / 36) % 1; a, b = left[i % 18], right[(i * 5) % 18]
            ctrl = ((a[0] + b[0]) / 2, 500 - (i % 5) * 20)
            x, y = bez(a, ctrl, b, ph)
            cv.circ(x, y, 6, AM, fl * (1 - abs(ph - .5) * .6), glow=1)
        for i in range(10):
            a, b = left[i], right[(i * 5) % 18]; ctrl = ((a[0] + b[0]) / 2, 500 - (i % 5) * 20)
            cv.line([bez(a, ctrl, b, q / 14) for q in range(15)], AM, 2, fl * .25)
    if t >= 82.92:
        k = eo(seg(t, 82.92, 83.6)); cv.dashed([90, 1130, 930, 1340], AM, 3, k)
        cv.text((110, 1160), "HIPÓTESIS DE ESPECIALISTAS", INT(28, "Bold"), AM, k, "lm")
        [cv.text((CX, 1222 + i * 44), l, INT(36, "SemiBold"), WH, k) for i, l in enumerate(wrap("¿Protegerse frente a futuras amenazas criptográficas?", INT(36, "SemiBold"), 780))]
        cv.text((CX, 1308), "(según el reporte de CoinDesk, un aparente movimiento defensivo)", INT(25, "Medium"), GR, eo(seg(t, 85.5, 86.5)))
    if t >= 90.04:
        k = eo(seg(t, 90.04, 90.7))
        cv.rrect([210, 1380, 810, 1470], 16, fill=(40, 20, 6), outline=AM, ow=4, a=k, glow=1); cv.text((CX, 1425), "MOTIVACIÓN: DESCONOCIDA", MAN(40), AM, k)
    return cv.finish()

def s9(t):  # 92.8–118.4  matemática de hoy vs amenaza futura vs poscuántica
    cv = Cv(t, tint=.3)
    if t < 103.0:   # A: curva elíptica
        a_ = 1 - seg(t, 102.7, 103.2)
        heading(cv, "HOY: MATEMÁTICA DIFÍCIL DE INVERTIR", 310, t, 93.0, WH, 50)
        box = [90, 470, 930, 1010]; cv.rrect(box, 20, outline=(40, 62, 96), ow=2, a=a_ * eo(seg(t, 93.2, 93.8)))
        draw_curve(cv, eo(seg(t, 93.6, 95.0)), CY, a_)
        G = EC[0]; gp = e2p(G)
        hops = [(95.1, 96.2), (96.5, 97.6), (97.9, 99.0)]
        cv.circ(*gp, 12, WH, a_ * eo(seg(t, 94.6, 95.0)), glow=1); cv.text((gp[0] - 28, gp[1] - 26), "G", INT(30, "Bold"), WH, a_ * eo(seg(t, 94.8, 95.2)))
        for h, (ta, tb) in enumerate(hops):
            P, Q = EC[h], EC[h + 1]; k = eo(seg(t, ta, tb))
            if k <= 0: continue
            pa = e2p(P); pb = e2p(Q); m1 = e2p((Q[0], -Q[1]))
            # cuerda desde P (y G) hasta el tercer punto de intersección, y reflejo
            cv.line([pa, (lerp(pa[0], m1[0], k), lerp(pa[1], m1[1], k))], AM, 3, a_ * .8)
            if k > .6: cv.line([m1, (lerp(m1[0], pb[0], (k - .6) / .4), lerp(m1[1], pb[1], (k - .6) / .4))], AM, 3, a_ * .8)
            cv.circ(*pb, 11, AM, a_ * clamp((k - .6) / .4), glow=1)
            cv.text((pb[0] + 34, pb[1] - 26), f"{h + 2}G", INT(30, "Bold"), AM, a_ * clamp((k - .6) / .4))
        if t >= 99.3:
            kq = eo(seg(t, 99.3, 100.2)); K = e2p(EC[4]); cv.circ(*K, 18 + 6 * math.sin(t * 6), RD, a_ * kq * .6, glow=1)
            cv.text((K[0] + 40, K[1] - 4), "k × G = ?", INT(32, "Bold"), RD, a_ * kq, "lm")
        cv.text((CX, 1090), "Multiplicar un punto: fácil", INT(40, "SemiBold"), WH, a_ * eo(seg(t, 97.3, 98.0)))
        cv.text((CX, 1150), "Deshacerlo: extremadamente difícil", INT(40, "SemiBold"), CY, a_ * eo(seg(t, 100.4, 101.2)))
        tag(cv, "Curva elíptica (y² = x³ + 7): la familia de matemática usada en las firmas de Bitcoin", t, 95.5, 1240)
    elif t < 111.0:  # B: escenario hipotético
        L = t - 103.0
        k = eo(seg(t, 103.1, 103.8)) * (1 - seg(t, 110.8, 111.3))
        cv.rrect([620, 300, 930, 366], 14, fill=(40, 20, 6), outline=AM, ow=3, a=k); cv.text((775, 333), "ESCENARIO HIPOTÉTICO", INT(24, "Bold"), AM, k)
        cv.text((CX, 410), "SI UN AVANCE FUTURO…", MAN(52), WH, k)
        crack = seg(t, 108.5, 109.2)
        padlock(cv, CX, 700, 260, mix(CY, RD, crack), a=k, opn=sm(seg(t, 108.6, 109.4)), glow=1)
        if crack > 0:
            random.seed(2)
            for i in range(26):
                ang = random.uniform(0, 6.28); r = 40 + 380 * crack * random.uniform(.4, 1); cv.circ(CX + r * math.cos(ang), 740 + r * math.sin(ang) * .7, random.randint(3, 8), RD, (1 - crack) * k, glow=1)
        gt = sm(seg(t, 104.9, 107.6)); gw = lerp(800, 40, gt)
        cv.text((110, 1010), "TIEMPO NECESARIO PARA RESOLVER EL PROBLEMA", INT(28, "Bold"), GR, k * eo(seg(t, 103.8, 104.4)), "lm")
        cv.rrect([110, 1060, 910, 1100], 10, fill=(20, 34, 56), a=k * eo(seg(t, 103.8, 104.4)))
        cv.rrect([110, 1060, 110 + gw, 1100], 10, fill=mix(CY, RD, gt), a=k * eo(seg(t, 103.8, 104.4)), glow=1)
        if t >= 108.58:
            cv.text((CX, 1200), "PROTECCIONES COMPROMETIDAS", MAN(46), RD, eo(seg(t, 108.6, 109.3)) * k)
            cv.text((CX, 1260), "…solo si ocurriera: no es un hecho comprobado", INT(30, "Medium"), GR, eo(seg(t, 109.8, 110.6)) * k)
    else:  # C: criptografía poscuántica (retícula)
        L = t - 111.0; k = eo(seg(t, 111.1, 111.8))
        heading(cv, "CRIPTOGRAFÍA POSCUÁNTICA", 320, t, 111.2, CY, 56, "Nuevos estándares del NIST", WH)
        ang = .25 + .08 * math.sin(t * .8); ca, sa = math.cos(ang), math.sin(ang); n = 9
        pts = []
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                bx, by = i * 70 + j * 24, j * 66 - i * 18; px, py = CX + ca * bx - sa * by, 790 + sa * bx + ca * by
                if 100 < px < 920 and 520 < py < 1060: pts.append((px, py, i, j))
        for (px, py, i, j) in pts:
            d = math.hypot(px - CX, py - 790); a = k * clamp(1.1 - d / 520)
            cv.circ(px, py, 7, CY, a * .9, glow=.7)
        sec = seg(t, 113.2, 115.0)
        padlock(cv, CX, 700, 150, GN, a=eo(sec), glow=1)
        [cv.text((CX, 1120 + i * 42), l, INT(33, "SemiBold"), WH, eo(seg(t, 114.6, 115.6))) for i, l in enumerate(wrap("Diseñada para resistir a las futuras computadoras cuánticas", INT(33, "SemiBold"), 860))]
        cv.text((CX, 1215), "Matemática de retículas: un problema distinto", INT(29, "Medium"), GR, eo(seg(t, 116.4, 117.4)))
    return cv.finish()

def s10(t):  # 118.4–130.9  lo que sabemos y lo que no
    L = t - 118.4; cv = Cv(t, tint=.1)
    heading(cv, "LO QUE SABEMOS Y LO QUE NO", 320, t, 118.6, WH, 54)
    k = eo(seg(t, 118.8, 119.6)); sx, sy = CX, 680
    shield = [(sx, sy - 190), (sx + 150, sy - 130), (sx + 150, sy + 20), (sx, sy + 190), (sx - 150, sy + 20), (sx - 150, sy - 130), (sx, sy - 190)]
    cv.line(shield, CY, 8, k, glow=1)
    sc = seg(t, 119.6, 125.0); yline = sy - 190 + 380 * ((t * .5) % 1)
    cv.d.line([(sx - 140, yline), (sx + 140, yline)], fill=C(CY, k * .5 * (1 if sc > 0 else 0)), width=3)
    ck = eo(seg(t, 126.66, 127.4))
    if ck > 0: cv.line([(sx - 60, sy), (sx - 15, sy + 50), (sx + 70, sy - 50)], GN, 12, ck, glow=1)
    if t >= 126.66:
        a = eo(seg(t, 126.66, 127.4)); cv.rrect([80, 960, 940, 1130], 20, fill=(10, 30, 36), outline=GN, ow=3, a=a, glow=.5)
        for i, l in enumerate(wrap("NO HAY EVIDENCIA PÚBLICA CONCLUYENTE DE QUE LA IA HAYA VULNERADO BITCOIN", MAN(36), 780)): cv.text((CX, 1000 + i * 46), l, MAN(36), WH, a)
    if t >= 128.6:
        a = eo(seg(t, 128.6, 129.4)); cv.dashed([80, 1170, 940, 1290], AM, 3, a)
        for i, l in enumerate(wrap("Tampoco se ha demostrado que las advertencias causaran directamente las transferencias", INT(31, "SemiBold"), 780)): cv.text((CX, 1208 + i * 42), l, INT(31, "SemiBold"), WH, a)
    return cv.finish()

def s11(t):  # 130.9–147.8  ¿por qué ahora?
    cv = Cv(t, tint=.9)
    a = eo(seg(t, 131.0, 131.8)); cv.text((CX, 340), "¿POR QUÉ AHORA?", MAN(86), WH, a)
    cv.text((CX, 460), "+16 AÑOS DESPUÉS", MAN(52), AM, eo(seg(t, 134.5, 135.3)))
    cards = [("HIPÓTESIS 1", "¿Coincidencia?", 136.2), ("HIPÓTESIS 2", "¿Medida preventiva?", 138.74), ("HIPÓTESIS 3", "¿Señal de preparación?", 140.18)]
    for i, (lab, q, tt) in enumerate(cards):
        k = eo(seg(t, tt, tt + .6)); y = 580 + i * 250
        if k <= 0: continue
        pulse = .5 + .5 * math.sin(t * 3 + i)
        cv.rrect([90, y, 930, y + 210], 22, fill=(18, 14, 8), a=k * .8)
        cv.dashed([90, y, 930, y + 210], AM, 3, k * (.7 + .3 * pulse))
        cv.text((130, y + 52), lab, INT(28, "Bold"), AM, k, "lm"); cv.text((130, y + 128), q, MAN(54), WH, k, "lm")
        cv.circ(868, y + 105, 38, None, k, outline=AM, ow=4, glow=.9); cv.text((868, y + 105), "?", MAN(52), AM, k)
    if t >= 144.9:
        a2 = eo(seg(t, 144.9, 146.0)) * (1 - seg(t, 147.0, 147.8))
        cv.text((CX, 1380), "Una transformación tecnológica mucho más grande", INT(32, "SemiBold"), CY, a2) if False else None
    return cv.finish()

def s12(t, still_end=False):  # 147.8–fin  cierre
    L = t - 147.8; cv = Cv(t, tint=.2)
    fin = eo(seg(t, 155.2, 156.2)); a = 1 - fin
    cv.line(curve_pts(1.0), CY, 6, a * .85, glow=.9) if False else None
    draw_curve(cv, eo(seg(t, 147.9, 149.4)), CY, a * .8)
    cv.text((CX, 262), "EL DINERO DIGITAL DEPENDE DE LAS", INT(38, "Bold"), WH, a * eo(seg(t, 147.95, 148.6)))
    cv.text((CX, 340), "MATEMÁTICAS", MAN(76), CY, a * eo(seg(t, 149.86, 150.6)))
    tk = eo(seg(t, 151.2, 152.0))
    cv.text((CX, 1100), "TECNOLOGÍA", MAN(76), AM, a * tk)
    # la tecnología «erosiona» la curva: partículas ámbar que avanzan
    if tk > 0:
        random.seed(5); pts = curve_pts(1.0)
        for i in range(40):
            ph = ((t - 151.2) * .35 + i / 40) % 1; p = pts[int(ph * (len(pts) - 1))]
            cv.circ(p[0] + random.uniform(-6, 6), p[1] + random.uniform(-6, 6), 5, AM, a * tk * .9, glow=1)
    cv.text((CX, 1190), "nunca deja de evolucionar", INT(38, "SemiBold"), WH, a * eo(seg(t, 153.6, 154.5)))
    if fin > 0:
        cv.line([(CX - 200, 790), (CX + 200, 790)], AM, 4, fin, glow=1)
        cv.text((CX, 720), "ARCHIVO NEXO", MAN(112), WH, fin); cv.gtext((CX, 720), "ARCHIVO NEXO", 112, CY, fin * .6)
        cv.text((CX, 860), "Toda historia tiene algo oculto.", INT(44, "SemiBold"), CY, eo(seg(t, 156.0, 156.8)))
    return cv.finish()

SCENES = [(0, 7.5, s1), (7.5, 15.4, s2), (15.4, 28.4, s3), (28.4, 42.3, s4), (42.3, 51.0, s5), (51.0, 66.0, s6), (66.0, 74.7, s7),
          (74.7, 92.8, s8), (92.8, 118.4, s9), (118.4, 130.9, s10), (130.9, 147.8, s11), (147.8, 999, s12)]
TR = .32
def frame(t):
    for i, (a, b, fn) in enumerate(SCENES):
        if a <= t < b: break
    arr = fn(t)
    if i + 1 < len(SCENES) and t > b - TR:
        k = sm((t - (b - TR)) / TR); nxt = SCENES[i + 1][2](max(t, SCENES[i + 1][0]))
        arr = arr * (1 - k) + nxt * k
        # destello de barrido motivado por el corte
        row = int(H * (1 - k)); arr[max(0, row - 3):row + 3] += np.array([40, 120, 160], np.float32) * (1 - abs(k - .5) * 2)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA")
    d.text((70, 1478), "ARCHIVO NEXO · ALERTA GLOBAL 001", font=INT(24, "Bold"), fill=(104, 126, 154, 200), anchor="lm")
    d.rectangle([70, 1500, 950, 1503], fill=(40, 62, 96, 200)); d.rectangle([70, 1500, 70 + 880 * min(1, t / DUR), 1503], fill=(64, 214, 255, 230))
    return np.asarray(im)

if __name__ == "__main__":
    m = sys.argv[1]
    if m == "still":
        Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
    elif m == "frames":
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-g", "30", "-an", out], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait()
