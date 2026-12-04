#!/usr/bin/env python3
"""Piloto EXPEDIENTE 08-2682 (Cap. II · Los compradores) — Archivo Nexo.
Narración real (bloque1.mp3 137.4–153.4) + recreación Flow (clip LLAMADA) + agenda auténtica (Saanich Police)
+ anotaciones editoriales + diseño sonoro sintetizado. 1920x1080, 30 fps. Python/PIL/numpy -> ffmpeg."""
import subprocess, math, random, wave, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/OpenMontage/projects/lindsay-buziak/"
OUT = ROOT + "pilot/"
W, H, FPS = 1920, 1080, 30
DUR = 17.6
CARBON = (20, 18, 17); CREAM = (238, 228, 208); RED = (214, 40, 57)
MANROPE = ROOT + "work/Manrope-Bold.ttf"; INTER = "/home/user/OpenMontage/cloud-x/fonts/Inter-Regular.otf"
f_title = ImageFont.truetype(MANROPE, 26); f_small = ImageFont.truetype(INTER, 22); f_tiny = ImageFont.truetype(INTER, 18)
f_call = ImageFont.truetype(MANROPE, 25)

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def ease_out(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3

# ---------- capas fijas ----------
rng = np.random.default_rng(8)
yy, xx = np.mgrid[0:H, 0:W]
vig = 1 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.1
vig = np.clip(vig, 0.25, 1)[..., None].astype(np.float32)
desk = np.zeros((H, W, 3), np.float32) + np.array([30, 27, 25], np.float32)
desk += (rng.normal(0, 3.2, (H, W, 1))).astype(np.float32)
desk *= (0.75 + 0.25 * vig)
desk = np.clip(desk, 0, 255).astype(np.uint8)

paper = Image.open(ROOT + "assets/images/IMG_5118_agenda_1feb2008.jpg").convert("RGB")
d = ImageDraw.Draw(paper)
d.rounded_rectangle((536, 531, 806, 594), 6, fill=(34, 31, 30))           # número de teléfono ocultado
d.text((552, 548), "NÚMERO OCULTADO", font=ImageFont.truetype(INTER, 22), fill=(190, 180, 160))
PW = 1120; PH = int(paper.height * PW / paper.width)
paper = paper.resize((PW, PH), Image.LANCZOS)
# papel ligeramente cálido
pa = np.asarray(paper).astype(np.float32) * np.array([0.9, 0.86, 0.79]); paper = Image.fromarray(np.clip(pa, 0, 255).astype(np.uint8))
pad = 60
sheet = Image.new("RGBA", (PW + 2 * pad, PH + 2 * pad), (0, 0, 0, 0))
sh = Image.new("RGBA", sheet.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((pad + 10, pad + 18, pad + PW + 10, pad + PH + 18), fill=(0, 0, 0, 170))
sh = sh.filter(ImageFilter.GaussianBlur(22)); sheet.alpha_composite(sh); sheet.paste(paper, (pad, pad))
sheet = sheet.rotate(-1.4, resample=Image.BICUBIC, expand=True)
SW, SH = sheet.size
sc = PW / 1000.0

def paper_xy(px, py, ox, oy):   # coordenadas de la imagen original -> pantalla (ignora la rotación pequeña, la compensa el trazo)
    cx, cy = SW / 2, SH / 2
    lx, ly = pad + px * sc - (PW + 2 * pad) / 2, pad + py * sc - (PH + 2 * pad) / 2
    a = math.radians(1.4)  # rotate(-1.4) = horario
    rx = lx * math.cos(a) - ly * math.sin(a); ry = lx * math.sin(a) + ly * math.cos(a)
    return ox + cx + rx, oy + cy + ry

def scribble(cx, cy, rx, ry, seed, turns=1.12, n=90):
    r = random.Random(seed); pts = []
    ph = r.uniform(0, 6.28)
    for i in range(n + 1):
        t = i / n; a = ph + t * turns * 2 * math.pi
        k = 1 + 0.06 * math.sin(3 * a + seed) + 0.1 * t   # espiral abierta, trazo a mano
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return pts

# marcas de tiempo (s de piloto) — voz empieza en 0.6 (bloque1 137.4)
T_PAPER = (6.5, 7.4)
C1 = dict(t0=8.35, t1=9.35, px=715, py=132, rx=88, ry=34, seed=3, label="PRESUPUESTO DECLARADO", sub="«1 million»")
C2 = dict(t0=14.45, t1=15.55, px=897, py=135, rx=104, ry=52, seed=9, label="URGENCIA DECLARADA", sub="«needs to buy in 2 days!»")

# ---------- vídeo Flow ----------
flow = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", "0.3", "-i", ROOT + "assets/flow/FLOW_LINDSAY_01_LLAMADA.mp4", "-t", "7.6", "-r", str(FPS),
                         "-vf", f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
FLOW_N = int(7.6 * FPS)
flow_frames = []
for _ in range(FLOW_N):
    b = flow.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    flow_frames.append(np.frombuffer(b, np.uint8).reshape(H, W, 3))
print("flow frames", len(flow_frames))

def grade(fr, k=1.0):
    f = fr.astype(np.float32)
    g = f.mean(axis=2, keepdims=True)
    f = g + (f - g) * 0.78
    f = f * np.array([1.05, 1.0, 0.92]) * (0.9 + 0.1 * vig) * vig ** 0.5
    return np.clip(f * k, 0, 255)

def text(img, xy, s, font, fill, anchor="la", alpha=1.0):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, s, font=font, fill=fill + (int(255 * alpha),), anchor=anchor)
    img.alpha_composite(lay)

def frame_at(t):
    # fase A: recreación Flow
    a_alpha = 1 - ease((t - 6.55) / 0.55)
    if t < 7.15:
        idx = min(int(t * FPS), len(flow_frames) - 1); base = grade(flow_frames[idx])
        # fundido de entrada desde carbón
        base *= ease(t / 0.9)
    else: base = np.zeros((H, W, 3), np.float32)
    # fase B: escritorio + agenda
    if t > 6.3:
        b_alpha = ease((t - 6.3) / 0.7)
        dk = desk.astype(np.float32)
        s = ease_out((t - T_PAPER[0]) / (T_PAPER[1] - T_PAPER[0]))
        drift = (t - 6.5) * 9
        ox = (700 - SW / 2) + (1 - s) * 520 - drift * 0.6
        oy = (H / 2 - SH / 2) + (1 - s) * 40 - 8 - drift * 0.15
        im = Image.fromarray(dk.astype(np.uint8)).convert("RGBA")
        im.alpha_composite(sheet, (int(ox), int(oy)))
        # trazos
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
        for C in (C1, C2):
            if t >= C["t0"]:
                p = ease((t - C["t0"]) / (C["t1"] - C["t0"]))
                cx, cy = paper_xy(C["px"], C["py"], ox, oy)
                pts = scribble(cx, cy, C["rx"] * sc, C["ry"] * sc, C["seed"])
                m = max(2, int(len(pts) * p))
                for i in range(m - 1):
                    w = 6 if i % 7 else 7
                    dr.line([pts[i], pts[i + 1]], fill=RED + (235,), width=w)
                    dr.ellipse((pts[i][0] - w / 2, pts[i][1] - w / 2, pts[i][0] + w / 2, pts[i][1] + w / 2), fill=RED + (235,))
        im.alpha_composite(lay)
        # llamadas en columna derecha (zona libre del escritorio)
        COLX = 1490
        for C, ly in ((C1, 60), (C2, 330)):
            ta = t - C["t1"] - 0.1
            if ta > 0:
                al = ease(ta / 0.5); cx, cy = paper_xy(C["px"], C["py"], ox, oy)
                lay2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay2); col = CREAM + (int(190 * al),)
                if C is C1:
                    top = cy - C["ry"] * sc - 6; d2.line([(cx, top), (cx, ly + 20), (COLX - 14, ly + 20)], fill=col, width=2)
                else:
                    d2.line([(cx + C["rx"] * sc + 4, cy + 10), (COLX - 14, ly + 20)], fill=col, width=2)
                im.alpha_composite(lay2)
                lay3 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay3).rectangle((COLX - 8, ly + 4, COLX - 4, ly + 66), fill=RED + (int(255 * al),)); im.alpha_composite(lay3)
                text(im, (COLX + 8, ly), C["label"], f_call, CREAM, "la", al); text(im, (COLX + 8, ly + 40), C["sub"], f_small, (200, 190, 170), "la", al)
        # pie de fuente
        al = ease((t - 7.6) / 0.6) * (1 - ease((t - 17.1) / 0.5))
        text(im, (96, H - 88), "AGENDA DE LINDSAY BUZIAK · 31 ENE – 1 FEB 2008", f_title if False else f_small, CREAM, "la", al)
        text(im, (96, H - 58), "Fuente: Saanich Police (difundida en 2010) · número telefónico ocultado por privacidad", f_tiny, (170, 160, 140), "la", al)
        arr = np.asarray(im.convert("RGB")).astype(np.float32)
        base = base * (1 - b_alpha) + arr * b_alpha if t < 7.0 else arr
        base *= (1 - 0.0)
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    # rótulo de capítulo + aviso de recreación
    if t < 6.9:
        al = ease((t - 0.5) / 0.6) * (1 - ease((t - 3.8) / 0.6))
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((96, 86, 102, 118), fill=RED + (int(255 * al),)); img.alpha_composite(lay)
        text(img, (118, 84), "CAPÍTULO II", f_tiny, (200, 190, 170), "la", al); text(img, (118, 104), "Los compradores", f_title, CREAM, "la", al)
        al2 = ease((t - 0.9) / 0.5) * (1 - ease((t - 4.4) / 0.6)) * a_alpha
        text(img, (96, H - 70), "RECREACIÓN ILUSTRATIVA", f_tiny, (210, 200, 180), "la", al2)
    # salida a carbón
    fo = ease((t - 16.9) / 0.7)
    if fo > 0:
        lay = Image.new("RGBA", img.size, CARBON + (int(255 * fo),)); img.alpha_composite(lay)
    return np.asarray(img.convert("RGB"))

# ---------- audio sintético ----------
SR = 48000
def tone_bed():
    n = int(DUR * SR); t = np.arange(n) / SR
    bed = 0.5 * np.sin(2 * np.pi * 55 * t) + 0.35 * np.sin(2 * np.pi * 82.4 * t + 0.4) + 0.22 * np.sin(2 * np.pi * 110.3 * t)
    bed *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * t)
    bed *= np.clip(t / 2.5, 0, 1) * np.clip((DUR - t) / 1.6, 0, 1) * (0.7 + 0.3 * np.clip((t - 6) / 10, 0, 1))
    return bed * 0.07
def noise(n): return np.random.default_rng(5).normal(0, 1, n)
def lowpass(x, fc):
    a = math.exp(-2 * math.pi * fc / SR); y = np.zeros_like(x); s = 0
    for i, v in enumerate(x): s = (1 - a) * v + a * s; y[i] = s
    return y
def bandish(x, fc1, fc2): return lowpass(x, fc2) - lowpass(x, fc1)
def build_audio():
    n = int(DUR * SR); t = np.arange(n) / SR; mix = np.zeros(n)
    mix += tone_bed()
    # ambiente de sala (muy bajo)
    room = lowpass(noise(n), 420) * 0.012 * np.clip(t / 1.5, 0, 1) * (1 - ease_arr((t - 6.5) / 1.5) * 0.4)
    mix += room
    # vibración BlackBerry (2 pulsos)
    for st in (0.12, 0.72):
        m = (t >= st) & (t < st + 0.42); tt = t - st
        buz = np.sign(np.sin(2 * np.pi * 168 * tt)) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * tt)); buz = lowpass(buz, 900)
        env = np.clip(tt / 0.02, 0, 1) * np.clip((0.42 - tt) / 0.05, 0, 1)
        mix += np.where(m, buz * env, 0) * 0.045
    # papel que se desliza
    m = (t >= 6.5) & (t < 7.45); tt = t - 6.5; env = np.sin(np.pi * np.clip(tt / 0.95, 0, 1)) ** 1.5
    mix += np.where(m, bandish(noise(n), 300, 3200) * env, 0) * 0.07
    # bolígrafo en los dos trazos
    for C in (C1, C2):
        m = (t >= C["t0"]) & (t < C["t1"]); tt = (t - C["t0"]) / (C["t1"] - C["t0"])
        env = np.sin(np.pi * np.clip(tt, 0, 1)) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 9 * tt)))
        mix += np.where(m, bandish(np.random.default_rng(int(C["seed"])).normal(0, 1, n), 2500, 7000) * env, 0) * 0.16
    # voz
    voice = subprocess.run(["ffmpeg", "-v", "error", "-ss", "137.40", "-t", "15.95", "-i", ROOT + "audio/bloque1.mp3", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout
    v = np.frombuffer(voice, np.float32).astype(np.float64)
    v *= np.clip(np.arange(len(v)) / (0.03 * SR), 0, 1) * np.clip((len(v) - np.arange(len(v))) / (0.25 * SR), 0, 1)
    # ducking suave del bed bajo la voz
    full = np.zeros(n); i0 = int(0.6 * SR); full[i0:i0 + len(v)] = v[: n - i0]
    duck = 1 - 0.45 * np.clip(lowpass(np.abs(full), 6) * 28, 0, 1)
    mix *= duck
    out = mix + full * 0.9
    return out
def ease_arr(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

if __name__ == "__main__":
    a = build_audio()
    a = np.clip(a, -1, 1)
    st = np.stack([a, a], 1)
    # leve ancho estéreo en ambientes: dejamos mono-compatible
    with wave.open(OUT + "pilot_raw.wav", "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((st * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", OUT + "pilot_raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", OUT + "pilot_audio.wav"], check=True)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", OUT + "pilot_audio.wav",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-movflags", "+faststart",
                            OUT + "PILOTO_LINDSAY_CAP2_1080p.mp4"], stdin=subprocess.PIPE)
    N = int(DUR * FPS)
    for i in range(N):
        enc.stdin.write(frame_at(i / FPS).tobytes())
        if i % 60 == 0: print("frame", i, "/", N, flush=True)
    enc.stdin.close(); enc.wait(); print("OK")
