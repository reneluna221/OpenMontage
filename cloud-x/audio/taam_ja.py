"""Mezcla de TAAM JA' OFFICIAL TRAILER: voz del usuario (MP3) + ambiente/foley/música sintetizados + SFX CC0 (mp_sfx).
Voz dominante: la cama (música/ambiente) se atenúa con la envolvente de la voz. Salida: WAV 48 kHz estéreo (-14 LUFS lo ajusta ffmpeg)."""
import sys, os, subprocess, numpy as np, scipy.signal as sg, scipy.io.wavfile as wv
sys.path.insert(0, os.path.dirname(__file__)); from mp_sfx import load, place
SR = 48000; DUR = 65.5; N = int(DUR * SR); rs = np.random.RandomState(7)
VOZ = sys.argv[1]; OUT = sys.argv[2]
def sec(a, b=None): return int(a * SR) if b is None else slice(int(a * SR), int(b * SR))
def env(a, b, fi, fo, dur=DUR):  # ventana de volumen
    t = np.arange(N) / SR; e = np.clip((t - a) / max(fi, 1e-3), 0, 1) * np.clip((b - t) / max(fo, 1e-3), 0, 1); return e * ((t >= a) & (t <= b))
def lp(x, fc, o=2): return sg.sosfilt(sg.butter(o, fc, "low", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sg.sosfilt(sg.butter(o, [a, b], "band", fs=SR, output="sos"), x)
voz = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", VOZ, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, dtype=np.float32).copy()
voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
# normaliza la voz a ~ -16 dBFS RMS
rms = np.sqrt(np.mean(voz[np.abs(voz) > 0.01] ** 2)); voz *= 10 ** (-17 / 20) / rms
t = np.arange(N) / SR
bed = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
# --- cama: drone oscuro en bucle, con evolución dramática ---
d = load("snd.trailer.drone_dark_loop", SR); loop = np.tile(d, int(DUR * SR / len(d)) + 2)[:N]
lvl = -25 + 0 * t; lvl = lvl + 6 * np.clip((t - 12) / 8, 0, 1) - 7 * np.clip((t - 19.4) / .5, 0, 1) * (t < 20.7) + 4 * np.clip((t - 23) / 3, 0, 1) * (t < 36) + 4 * np.clip((t - 61) / 2, 0, 1)
bed += loop * 10 ** (lvl / 20) * (1 - .93 * ((t > 19.9) & (t < 20.72)))
# profundidad: oscilación sub grave que crece 12–20
sub = np.sin(2 * np.pi * 41 * t + 3 * np.sin(2 * np.pi * .13 * t)) * env(12.4, 25.5, 6, 2) * .06 + np.sin(2 * np.pi * 55 * t) * env(26, 42, 4, 3) * .025 + np.sin(2 * np.pi * 36 * t) * env(56, 64.5, 3, 2) * .05
bed += sub.astype(np.float32) * (1 - ((t > 19.9) & (t < 20.72)) * .9)
# --- ambientes por lugar ---
sea = lp(rs.randn(N), 900) * (.5 + .5 * np.sin(2 * np.pi * .11 * t)) ** 1.5 * .03 + bp(rs.randn(N), 300, 1800) * .004                  # superficie: oleaje y brisa
amb = sea * env(0, 12.6, .2, 1.2) + sea * .6 * env(42, 62.5, 1.5, 1.5)
under = lp(rs.randn(N), 220) * .06 + lp(rs.randn(N), 90) * .1                                                                       # inmersión: cuerpo de agua profundo
amb = amb + under * env(12.2, 25.5, .4, 1.0) * (1 - ((t > 19.9) & (t < 20.72)) * .85) + lp(rs.randn(N), 140) * .05 * env(25.5, 42, 1.5, 1.2)
bed += amb.astype(np.float32)
# --- foley sincronizado con la acción ---
for i, a in enumerate(np.arange(9.15, 12.1, .24 - .045 * np.arange(0, 12)[:int((12.1 - 9.15) / .2)].max() * 0)):  # trinquete del winche
    pass
tt = 9.2; k = 0
while tt < 12.15:                                                                                                                  # clics del winche: más rápidos al descender
    click = (rs.randn(int(.012 * SR)) * np.exp(-np.arange(int(.012 * SR)) / (.002 * SR))).astype(np.float32); click = bp(click, 1200, 5200); g = (.5 if tt < 10.4 else .8) * (.8 + .2 * rs.rand()); i0 = sec(tt); fx[i0:i0 + len(click)] += click * g * .25
    tt += .22 if tt < 10.4 else max(.07, .22 - .1 * (tt - 10.4)); k += 1
place(fx, SR, "snd.wood.creak", 9.5, -20); place(fx, SR, "snd.wood.creak", 10.45, -22)
place(fx, SR, "snd.liquid.splash", 12.2, -9); place(fx, SR, "snd.liquid.bubbles_run", 12.4, -16)
for k_ in ("200", "300", "400"):
    tm = {"200": 14.12, "300": 15.72, "400": 17.64}[k_]; place(fx, SR, "snd.metal.ping", tm, -19 - 0 * 1); place(fx, SR, "snd.hw.sub_pulse", tm, -12)
# latidos de tensión (cada vez más seguidos) 17.7 → 19.9, luego silencio
b = 17.7; gap = .9
while b < 19.85: place(fx, SR, "snd.hw.sub_pulse", b, -11); b += gap; gap = max(.34, gap * .8)
# impacto principal 423 m (el único acento fuerte del tráiler)
place(fx, SR, "snd.hit.deep_impact", 20.72, -4); place(fx, SR, "snd.hw.sub_hit", 20.72, -3)
place(fx, SR, "snd.hw.sub_pulse", 23.0, -14); place(fx, SR, "snd.hw.sub_pulse", 24.6, -16)
for tm in (28.2, 30.6, 33.0, 35.2): place(fx, SR, "snd.hw.sub_pulse", tm, -15)
for tm in (36.2, 37.5, 39.0, 40.4): place(fx, SR, "snd.metal.ping", tm, -24)                                                       # túneles: pulsos lejanos
place(fx, SR, "snd.trailer.boom_metal", 43.3, -11); place(fx, SR, "snd.hw.sub_hit", 43.3, -7)
place(fx, SR, "snd.ui.drop_snap", 47.7, -18); place(fx, SR, "snd.ui.drop_snap", 49.0, -18); place(fx, SR, "snd.ui.camera_ping", 54.54, -22)
place(fx, SR, "snd.hw.sub_pulse", 61.4, -9)
# sting de marca (propio) bajo la voz final
sting = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "/home/user/archivo-nexo/branding/public/audio/intro-corta.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, dtype=np.float32).copy()
i0 = sec(62.6); n = min(len(sting), N - i0); fx[i0:i0 + n] += sting[:n] * 10 ** (-13 / 20)
# --- ducking por voz ---
ve = np.abs(voz); w = int(.06 * SR); ve = np.convolve(ve, np.ones(w) / w, "same"); ve = sg.sosfilt(sg.butter(1, 6, "low", fs=SR, output="sos"), ve)
duck = 1 - np.clip(ve / (np.percentile(ve, 90) + 1e-6), 0, 1) * (1 - 10 ** (-9 / 20))
# el impacto 423 debe atravesar la voz: menos ducking en 20.6–21.6
duck[sec(20.6, 21.6)] = np.maximum(duck[sec(20.6, 21.6)], .7)
mix = voz + (bed + fx) * duck.astype(np.float32) * 1.0
mix = np.tanh(mix * .9) / .9 * .0 + mix
mono = np.clip(mix, -1, 1); wv.write(OUT, SR, (np.stack([mono, mono], 1) * 32767).astype(np.int16)); print("mezcla →", OUT)
