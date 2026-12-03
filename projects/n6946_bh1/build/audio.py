"""Banda sonora sintetizada (propia) + narración del usuario → mix.wav (48 kHz estéreo). Sin whooshes ni risers; foley ligado a la imagen."""
import numpy as np, subprocess, wave, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = HERE + "/../raw"; SR = 48000; DUR = 65.4 + .6
n = int(SR * DUR); t = np.arange(n) / SR; rng = np.random.default_rng(3)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def lin(a, b): return np.clip((t - a) / (b - a), 0, 1)
def env_pts(pts): return np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def place(buf, y, at, g=1.0):
    k = int(at * SR); m = min(len(y), len(buf) - k)
    if m > 0: buf[k:k + m] += y[:m] * g
def thump(f0=62, f1=34, d=1.1, amp=1.0, L=1.6):
    x = np.arange(int(SR * L)) / SR; ph = 2 * np.pi * (f1 * x + (f0 - f1) * (1 - np.exp(-x / .12)) * .12); return np.sin(ph) * np.exp(-x / d) * amp
def tone(f, d, amp, L, att=.02):
    x = np.arange(int(SR * L)) / SR; return np.sin(2 * np.pi * f * x) * np.exp(-x / d) * amp * np.minimum(1, x / att)
def glide(f0, f1, dur, amp):
    x = np.arange(int(SR * dur)) / SR; f = f0 * (f1 / f0) ** (x / dur); return np.sin(2 * np.pi * np.cumsum(f) / SR) * amp * np.sin(np.pi * x / dur) ** 1.5
# ---- lecho: drone ----
L = env_pts([(0, .55), (3.8, .45), (6.7, .55), (6.85, .0), (9.3, .0), (10.6, .35), (15, .6), (24, .8), (25.5, .5), (28.8, .5), (31, .3), (36.7, .45), (40, .6), (43.2, .9), (43.4, 0), (44.2, 0), (44.8, .55), (46.7, .45), (54.6, .5), (58.4, .5), (58.7, .8), (62, .5), (66, .25)])
d = (np.sin(2 * np.pi * 55 * t) + .7 * np.sin(2 * np.pi * 55.35 * t) + .45 * np.sin(2 * np.pi * 82.5 * t + 1) + .25 * np.sin(2 * np.pi * 110.4 * t)) * (.8 + .2 * np.sin(2 * np.pi * .11 * t))
d2 = (np.sin(2 * np.pi * 54.7 * t + 2) + .7 * np.sin(2 * np.pi * 82.2 * t) + .3 * np.sin(2 * np.pi * 164.9 * t + .5)) * (.8 + .2 * np.sin(2 * np.pi * .09 * t + 1))
air = lp(rng.standard_normal(n), 900) * 4.5 * (.5 + .5 * np.sin(2 * np.pi * .05 * t))
brightness = env_pts([(0, .4), (10, .5), (20, 1.0), (24, 1.2), (30, .6), (46.7, .9), (54.6, 1.0), (62, 1.2), (66, .6)])
shim = (np.sin(2 * np.pi * 440 * t) + .6 * np.sin(2 * np.pi * 660.5 * t) + .4 * np.sin(2 * np.pi * 880.7 * t)) * (.5 + .5 * np.sin(2 * np.pi * .13 * t + 2)) * .02 * brightness
bedL = (d * .20 + air * .05 + shim) * L; bedR = (d2 * .20 + air[::-1] * .05 + shim[::-1]) * L
# ---- eventos ----
ev = np.zeros(n)
place(ev, thump(64, 34, 1.0, 1.0), 0.0, .75)                       # gancho: único acento fuerte al inicio
# latidos 3.8–6.7 (la estrella late, se hincha): lub-dub; velocidad creciente como en la imagen
p = np.linspace(0, 3.0, 4000); phi = 1.1 * p + .25 * p * p / 3
for k in range(1, int(phi[-1]) + 1):
    tb = 3.8 + p[np.searchsorted(phi, k)]; g = .25 + .6 * (tb - 3.8) / 3.0
    place(ev, thump(78, 40, .13, 1.0, .7), tb, g); place(ev, thump(66, 38, .11, 1.0, .6), tb + .17, g * .6)
place(ev, tone(3150, 2.0, .004, 3.0), 6.9, 1.0)                   # silencio sin estática: apenas un zumbido agudo
# ticks del contador 19.3–22.3
tt = 19.3
while tt < 22.3:
    u = (tt - 19.3) / 3.0; place(ev, tone(900 + 1500 * u, .012, .05, .08, .001), tt, 1.0); tt += 1 / (5 + 28 * u ** 1.5)
place(ev, tone(110, 1.4, .30, 3.0, .08), 22.15, 1.0); place(ev, tone(220, 1.6, .18, 3.0, .08), 22.15, 1.0)   # cumbre: un solo acorde grave
place(ev, glide(520, 70, 1.0, .12), 26.8, 1.0)                    # supernova que no llega: tono que cae
place(ev, thump(52, 36, .6, 1.0, 1.0), 33.55, .35)                # «después»: golpe sordo
place(ev, glide(160, 26, 3.3, .22), 40.1, 1.0)                    # colapso: tono grave descendente
for k in range(4): place(ev, thump(40, 32, 1.8, 1.0, 2.4), 44.2 + k * 2.2, .22 if k else .5)   # latido profundo del agujero negro
place(ev, tone(220, 3.0, .06, 6.0, .5), 47.0, 1.0); place(ev, tone(330, 3.0, .04, 6.0, .5), 47.4, 1.0)
place(ev, glide(900, 260, .7, .05), 58.3, 1.0)                     # la luz se apaga
place(ev, thump(58, 28, 1.6, 1.0, 2.6), 58.7, .8)                  # revelación final
for f, g in ((523.25, .07), (783.99, .045), (1046.5, .02)): place(ev, tone(f, 2.2, g, 4.0, .05), 62.3, 1.0)
# ---- voz + mezcla ----
v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", RAW + "/narracion.mp3", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
voice = np.zeros(n); voice[:len(v)] = v
rms = np.sqrt(lp(voice ** 2, 6)); duck = 1 - .55 * np.clip(rms / .06, 0, 1)
bedL = bedL * duck; bedR = bedR * duck; evd = ev * (1 - .25 * np.clip(rms / .06, 0, 1))
mixL = voice * 1.0 + bedL + evd * .9; mixR = voice * 1.0 + bedR + evd * .9
st = np.stack([mixL, mixR], 1); peak = np.abs(st).max(); st = st / max(peak, 1e-6) * .89
out = HERE + "/mix_raw.wav"
with wave.open(out, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype("<i2").tobytes())
print("ok", out, peak)
