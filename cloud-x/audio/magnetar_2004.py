"""Diseño sonoro del Short «El día que una estrella muerta golpeó la Tierra».
Narración del usuario (MP3) al frente; ambientes y golpes CC0 (ANVEAI/motion-pack, vía mp_sfx) + síntesis propia (numpy).
Uso: python3 audio/magnetar_2004.py <narracion.mp3> <salida.wav>   (después: loudnorm a −14 LUFS en FFmpeg)"""
import sys, os, numpy as np, subprocess
from scipy.signal import fftconvolve, butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mp_sfx
SR = 48000; DUR = 128.32; N = int(DUR * SR); rng = np.random.default_rng(2004)
T = np.arange(N) / SR
def env(pts, n=N):  # envolvente lineal por tramos [(t, v), ...]
    t = [p[0] for p in pts]; v = [p[1] for p in pts]; return np.interp(T, t, v)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def tone(f, t0, t1, harm=6, det=0.0, amp=1.0, saw=True):
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for h in range(1, harm + 1):
        y += np.sin(2 * np.pi * f * h * (1 + det) * tt + rng.uniform(0, 6.28)) / (h if saw else h * h)
    out = np.zeros(N); k = int(t0 * SR); out[k:k + n] = y[: N - k] * amp; return out
def at(buf, y, t0, g=1.0):
    k = int(t0 * SR); n = min(len(y), len(buf) - k)
    if n > 0 and k >= 0: buf[k:k + n] += y[:n] * g
def db(x): return 10 ** (x / 20)
def loop(i, t0, t1, gdb, fade=1.5):
    y = mp_sfx.load(i, SR); n = int((t1 - t0) * SR); xf = int(0.5 * SR); out = np.zeros(n); pos = 0
    while pos < n:
        seg = y.copy(); seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf); m = min(len(seg), n - pos); out[pos:pos + m] += seg[:m]; pos += len(y) - xf
    e = np.ones(n); f = int(fade * SR); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f); buf = np.zeros(N); at(buf, out * e * db(gdb), t0); return buf
def reverb(x, rt=3.2, wet=1.0):
    n = int(rt * SR); t = np.arange(n) / SR; irs = []
    for s in (1, 2):
        r = np.random.default_rng(s * 17).standard_normal(n) * np.exp(-t * 6.9 / rt); r = lp(r, 5500); irs.append(r / np.sqrt((r ** 2).sum()))
    return np.stack([fftconvolve(x, irs[0])[:N], fftconvolve(x, irs[1])[:N]])
def bell(f, g=1.0, d=3.0):  # campana FM suave
    n = int(d * SR); t = np.arange(n) / SR; m = 2.0 * np.exp(-t * 3.0); y = np.sin(2 * np.pi * f * t + m * np.sin(2 * np.pi * f * 1.4142 * t)) * np.exp(-t * 1.5) * g
    y[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR)); return y
def sub(f0, f1, d, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t * 6); ph = 2 * np.pi * np.cumsum(f) / SR; return np.sin(ph) * np.exp(-t * (4.0 / d)) * g

nar = mp_sfx.load.__globals__["subprocess"].run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
nar = np.frombuffer(nar, dtype=np.float32).copy(); voice = np.zeros(N); voice[: min(N, len(nar))] = nar[:N]
vrms = np.sqrt((voice ** 2).mean()); voice *= db(-18) / vrms * 1.0  # nivel de referencia de voz
venv = lp(np.abs(voice), 6, 1); venv = np.clip(venv / (np.percentile(venv, 95) + 1e-9), 0, 1)  # actividad de la voz

M = np.zeros(N)   # bus de música/atmósfera (mono, luego reverb)
A = np.zeros(N)   # ambientes (ya estéreo simple)
F = np.zeros(N)   # golpes / foley, sin ducking fuerte

# ---------- ambientes de la ciudad (0–10): se quedan en silencio durante «nadie escuchó una detonación»
city = loop("snd.amb.city", 0.0, 10.4, -21, 0.6); city *= env([(0, 1), (7.6, 1), (8.6, 0.06), (9.8, 0.06), (10.4, 0)]); A += city
A += loop("snd.amb.night", 0.0, 10.0, -26, 1.0) * env([(0, 1), (5.4, 1), (6.3, 0.0)])
# ---------- tonalidad base: re (D) menor, oscuro
D1, A1, F1 = 36.71, 55.0, 43.65
pad = (tone(D1 * 2, 0, DUR, 5, 0.003, 0.5) + tone(D1 * 2, 0, DUR, 5, -0.004, 0.5) + tone(A1 * 2, 0, DUR, 4, 0.002, 0.28) + tone(F1 * 4, 0, DUR, 3, 0.0, 0.22))
pad = lp(pad, 520, 2) * 0.35
swell = env([(0, 0), (1.5, 0.18), (5.2, 0.28), (8.0, 0.04), (9.8, 0.1), (10.6, 0.5), (19.8, 0.7), (22.9, 0.5), (24.4, 0.15), (24.8, 0.55), (30.4, 0.5), (31.0, 0.35), (33.1, 0.8), (34.2, 0.5), (40.5, 0.5), (44, 0.35), (48.8, 0.5), (56.4, 0.95), (56.62, 0.04), (57.12, 0.04), (57.5, 0.95), (63.0, 0.8), (65.0, 0.3), (67.3, 0.2), (67.5, 0.05), (68.3, 0.45), (73.3, 0.6), (74.4, 0.3), (79.0, 0.2), (79.2, 0.0), (80.0, 0.38), (86.7, 0.5), (91.4, 0.3), (92.0, 0.5), (97.0, 0.45), (104.0, 0.8), (105.4, 0.4), (112.0, 0.28), (120, 0.2), (125.4, 0.12), (127.9, 0.0)])
M += pad * swell * db(-6)
M += loop("snd.trailer.drone_dark_loop", 9.8, 31.0, -16, 2) * 1.0 + loop("snd.trailer.drone_dark_loop", 91.5, 105.4, -13, 2) + loop("snd.amb.tension_drone", 40.4, 56.5, -17, 3)
M += loop("snd.trailer.drone_dark_loop", 105.0, 127.9, -18, 3) * env([(105, 1), (118, 0.5), (127.9, 0.0)])
# campo magnético: zumbido grave con batido lento (44–57) que gana tensión
hum = (tone(110, 40.5, 57.0, 3, 0.0, 0.5, False) + tone(110, 40.5, 57.0, 3, 0.0042, 0.5, False) + tone(165, 40.5, 57.0, 3, 0.003, 0.2, False)); M += lp(hum, 400) * env([(40.5, 0), (44.7, 0.35), (48.8, 0.45), (56.3, 0.9), (56.62, 0.0)]) * db(-24)
# ionosfera: brillo agudo con batido (80–91)
sh = tone(880, 79.8, 91.8, 2, 0.0, 0.5, False) + tone(880, 79.8, 91.8, 2, 0.006, 0.5, False) + tone(1320, 79.8, 91.8, 2, 0.004, 0.3, False) + tone(1760, 79.8, 91.8, 2, 0.002, 0.2, False)
M += lp(sh, 3500) * env([(79.8, 0), (82.5, 0.5), (85.0, 1.0), (87.0, 0.6), (91.4, 0.0)]) * (0.6 + 0.4 * np.sin(T * 0.9)) * db(-31)
# ondulación invisible sobre la ciudad (6.6–9): brillo casi inaudible que sube y se va
rip = tone(1320, 6.5, 9.2, 2, 0.003, 0.5, False) + tone(1980, 6.5, 9.2, 2, 0.0, 0.3, False); M += lp(rip, 3000) * env([(6.5, 0), (7.8, 1), (9.2, 0)]) * db(-36)

# ---------- campanas instrumentales escasas (se espacian al final: la música «se apaga»)
notes = [(2.6, 293.66), (4.4, 440.0), (12.45, 1760.0), (24.9, 293.66), (26.6, 349.23), (28.4, 440.0), (29.9, 261.63), (36.0, 293.66), (38.2, 349.23), (41.0, 220.0), (44.9, 293.66), (68.5, 587.33), (70.0, 440.0), (71.3, 349.23), (72.6, 523.25), (73.2, 880.0), (92.4, 220.0), (96.0, 233.08), (100.5, 220.0)]
notes += [(105.8, 293.66), (108.4, 440.0), (111.6, 349.23), (115.4, 293.66), (120.0, 220.0), (125.5, 146.83)]
B = np.zeros(N)
for t0, f in notes: at(B, bell(f, 0.5 if f < 700 else 0.28, 4.5), t0)
M += B * db(-12)
# arpegio de «generaciones» (68.4–73.6) muy suave, pulso lento
for i, tt in enumerate(np.arange(68.6, 73.4, 0.8)): at(B, bell([293.66, 349.23, 440.0, 523.25][i % 4], 0.22, 2.2), tt)
M += B * db(-14) * 0.0
# ---------- caída de la estrella (22.9) y colapso (31–34.3)
at(F, sub(70, 28, 3.0, 0.9), 22.95, db(-19))
for k, tt in enumerate(np.cumsum([0.0] + list(np.linspace(0.95, 0.28, 8)))): at(F, mp_sfx.load("snd.hw.sub_pulse", SR), 31.1 + tt, db(-14 + k * 0.6))
at(F, mp_sfx.load("snd.hit.explosion_small", SR), 34.18, db(-14)); at(F, sub(60, 30, 2.2, 0.8), 34.2, db(-12))
# sismo sordo de la ciudad: suena al comparar con 20 km
at(F, sub(50, 34, 2.4, 0.5), 36.2, db(-20))
# ---------- tensión previa y golpe controlado (el pico visual está en 57.15)
hb = mp_sfx.load("snd.riser.heartbeat", SR); k = int(np.argmax(np.abs(hb[int(len(hb) * 0.6):])) + int(len(hb) * 0.6)); hbt = 57.12 - k / SR  # alinea el golpe final con el estallido
hbt = max(hbt, 52.9); at(F, hb[: int((56.6 - hbt) * SR)] * np.linspace(1, 1, int((56.6 - hbt) * SR)), hbt, db(-13))
cin = mp_sfx.load("snd.hit.cinema", SR); idx = int(np.argmax(np.abs(cin))); at(F, cin, 57.12 - idx / SR * 0.0 - 0.0, db(-9))
at(F, sub(46, 27, 4.5, 1.0), 57.12, db(-9)); at(F, mp_sfx.load("snd.hit.deep_impact", SR), 57.3, db(-17))
# eco de energía tras el golpe: tonos agudos que se apagan (sin estática)
at(F, bell(1174.7, 0.45, 5.0), 57.9, db(-20)); at(F, bell(880, 0.4, 5.0), 59.6, db(-22)); at(F, bell(587.3, 0.4, 5.0), 61.5, db(-23))
# parpadeo: latidos suaves y silencio posterior
at(F, mp_sfx.load("snd.hw.sub_pulse", SR), 65.95, db(-14)); at(F, mp_sfx.load("snd.hw.sub_pulse", SR), 66.2, db(-17)); at(F, sub(60, 36, 1.6, 0.6), 67.3, db(-14))
# ---------- viaje: llegada de la señal (73.15)
at(F, bell(293.66, 0.5, 5.0) + bell(440.0, 0.4, 5.0) + bell(739.99, 0.2, 5.0), 73.1, db(-17))
# ---------- detección: pulsos que se aceleran hasta saturar (limpio, sin estática)
pt = 74.5; gap = 0.95; ping = mp_sfx.load("snd.ui.camera_ping", SR)
while pt < 78.6:
    at(F, ping, pt, db(-24 + (pt - 74.5) * 0.9)); pt += gap; gap = max(0.14, gap * 0.8)
sat = tone(660, 77.6, 79.0, 8, 0.0, 1.0, False); sat = np.tanh(3.5 * sat) * 0.5 * env([(77.6, 0), (78.0, 1), (78.9, 1), (79.0, 0)]); F += lp(sat, 4200) * db(-27)
# ---------- ionosfera → cada vez más lejos
at(F, sub(52, 30, 3.0, 0.4), 80.0, db(-23))
# ---------- escenario hipotético: golpe grave a la llegada de la radiación y silencio
at(F, sub(50, 30, 3.2, 0.6), 99.3, db(-21)); at(F, sub(40, 26, 4.0, 0.7), 103.4, db(-20))
# ---------- final: la música se apaga; último tono largo y silencio
at(F, sub(36.71, 36.71, 3.4, 0.8), 125.5, db(-23)); at(F, bell(146.83, 0.5, 4.0), 125.5, db(-24))

# ---------- mezcla: ducking por la voz, reverberación y masterización
duck = 1 - 0.58 * venv
Mst = reverb(M * duck, 3.4) * 0.8 + np.stack([M * duck, M * duck]) * 0.2
Fst = reverb(F, 2.6) * 0.35 + np.stack([F, F]) * 0.9 * (1 - 0.30 * venv)
Ast = np.stack([A * (1 - 0.4 * venv)] * 2)
mix = Mst + Fst + Ast + np.stack([voice, voice]) * 1.0
mix *= env([(0, 0), (0.15, 1), (127.9, 1), (128.3, 0)])
np.save('out/stem_voice.npy', voice.astype(np.float32)); np.save('out/stem_rest.npy', (mix - np.stack([voice, voice])).mean(0).astype(np.float32))
pk = np.abs(mix).max(); mix = mix / pk * 0.89
import scipy.io.wavfile as W; W.write(sys.argv[2], SR, (np.clip(mix.T, -1, 1) * 32767).astype(np.int16)); print("OK", sys.argv[2], "pico", pk)
