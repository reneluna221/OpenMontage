#!/usr/bin/env python3
"""Diseño sonoro propio de GAIA · 23 OCULTOS (síntesis aditiva con numpy; sin muestras externas, sin licencias).
Capas: pad atmosférico con tensión progresiva → pulsos orbitales discretos → acentos puntuales (23, 37, 26, revelación y cierre) → pausas antes de revelaciones.
Sin whooshes ni risers. Salida: music_fx.wav estéreo 48 kHz (la mezcla con la voz y el ducking se hacen en FFmpeg)."""
import numpy as np, wave, sys
SR = 48000; DUR = 55.249; N = int(SR * DUR) + SR // 2
t = np.arange(N) / SR
rng = np.random.default_rng(2026)

def env(points, t=t):
    xs, ys = zip(*points)
    return np.interp(t, xs, ys)
def smooth(x, ms=60):
    k = int(SR * ms / 1000); k = max(k, 1)
    c = np.cumsum(np.insert(x, 0, 0)); return (c[k:] - c[:-k]) / k if False else np.convolve(x, np.ones(k) / k, mode="same")
def db(x): return 10 ** (x / 20)

L = np.zeros(N); Rr = np.zeros(N)
def add(sig, pan=0.0, gain=1.0):
    global L, Rr
    l = np.sqrt(.5 * (1 - pan)); r = np.sqrt(.5 * (1 + pan))
    L += sig * gain * l; Rr += sig * gain * r

# ---------- PAD: Re menor suspendido que se abre a Re mayor en el cierre ----------
notes_minor = [36.71, 55.0, 73.42, 110.0, 164.81, 220.0]          # D1 A1 D2 A2 E3 A3 (quintas, sin tercera: ambiguo)
third_minor, third_major = 174.61, 185.0                           # F3 (menor) → F#3 (mayor) hacia el cierre
pad = np.zeros(N)
for i, f in enumerate(notes_minor):
    for det in (-0.6, 0.0, 0.7):
        ph = rng.uniform(0, 6.28); lfo = rng.uniform(.03, .11); pad += (1 / (1 + i * .35)) * np.sin(2 * np.pi * (f + det * (1 + i * .1)) * t + ph + .6 * np.sin(2 * np.pi * lfo * t + ph))
mix_third = env([(0, 0), (49.5, 0), (52.5, 1), (60, 1)])
pad_third = np.sin(2 * np.pi * np.interp(t, [0, 49.5, 52.5, 60], [third_minor, third_minor, third_major, third_major]) * t) * (.35 + .65 * mix_third)
pad += 1.1 * pad_third * env([(0, .6), (30, 1), (60, 1)])
# brillo (parciales altos) que sube con la tensión
hi = np.zeros(N)
for f in (440.0, 659.25, 880.0, 1318.5):
    ph = rng.uniform(0, 6.28); hi += np.sin(2 * np.pi * f * t + ph + 2 * np.sin(2 * np.pi * .07 * t + ph)) / (1 + f / 440)
gain_pad = env([(0, .30), (3.5, .42), (7.2, .50), (7.4, .10), (7.86, .10), (8.4, .50), (14.2, .62), (14.7, .50), (22.5, .55),
                (23.5, .62), (30.0, .70), (32.8, .86), (32.95, .03), (33.35, .03), (33.4, .66), (35.5, .62), (41.0, .48), (41.3, .40), (44.2, .45),
                (44.7, .52), (49.7, .78), (51.6, .55), (52.5, .66), (54.3, .74), (54.9, .50), (55.25, .0)])
gain_hi = env([(0, 0), (11.0, .08), (14, .16), (23, .2), (33.3, .3), (33.4, .05), (35, .12), (44.7, .22), (49.7, .35), (52.5, .6), (54.4, .55), (55.25, 0)])
gain_pad = np.convolve(gain_pad, np.ones(int(SR * .05)) / int(SR * .05), mode="same")
pad_sig = pad * gain_pad * .035 + hi * gain_hi * .012
# apertura estéreo lenta
add(pad_sig * (.6 + .4 * np.sin(2 * np.pi * .05 * t)), -.35, 1); add(pad_sig * (.6 + .4 * np.cos(2 * np.pi * .05 * t)), .35, 1)

# ---------- eventos ----------
def place(sig, t0, gain_db, pan=0.0):
    i = int(t0 * SR); n = min(len(sig), N - i)
    if n > 0: add(np.pad(sig[:n], (i, N - i - n)), pan, db(gain_db))
def thump(f=62, dur=.9, drop=.35):
    tt = np.arange(int(SR * dur)) / SR; fr = f * (1 + drop * np.exp(-tt * 14))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    return (np.sin(ph) + .35 * np.sin(2 * ph)) * np.exp(-tt * 5.5) * (1 - np.exp(-tt * 400))
def ping(f, dur=.8, dec=5.0, h=0.25):
    tt = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * f * tt) + h * np.sin(2 * np.pi * f * 2.0 * tt)) * np.exp(-tt * dec) * (1 - np.exp(-tt * 900))
def tick(f=2600, dur=.05):
    tt = np.arange(int(SR * dur)) / SR; return np.sin(2 * np.pi * f * tt) * np.exp(-tt * 140)
def deep_hit(f0=58, dur=2.6):
    tt = np.arange(int(SR * dur)) / SR; fr = f0 * (1 + .55 * np.exp(-tt * 3))
    ph = 2 * np.pi * np.cumsum(fr) / SR
    body = np.sin(ph) + .5 * np.sin(1.5 * ph + .4) + .25 * np.sin(3 * ph)
    return body * np.exp(-tt * 1.5) * (1 - np.exp(-tt * 120))
def chime(f, dur=1.6, dec=2.6):
    tt = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 4) + .25 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 9)) * np.exp(-tt * dec) * (1 - np.exp(-tt * 700))

# pulso orbital: paso por el periastro de la órbita del gancho (1,65 s) y de su regreso en el cierre (51,65 s)
place(thump(62), 1.647, -21, -.1); place(thump(55, 1.0), 51.647, -17, .1)
# marcas de medición del gancho (muy suaves, aceleran con el tirón)
for k, tk in enumerate(np.arange(.35, 3.9, .35)): place(tick(2300 + 60 * k), tk, -40 + k * .6, .3 * np.sin(k))
# Gaia: barrido y bloqueos
for tl in (4.95, 5.35, 5.72, 6.05, 6.38, 6.62): place(ping(1568 + 190 * rng.random(), .5, 9), tl, -37, rng.uniform(-.6, .6))
place(ping(1046.5, 1.0, 4), 6.95, -27); place(ping(1568.0, 1.2, 3.4), 7.02, -29)
# 23: contador + golpe grave
for k in range(23): place(tick(3000 + 40 * k, .04), 9.95 + 1.15 * (k / 23) ** .7, -42, rng.uniform(-.5, .5))
place(deep_hit(55), 11.08, -15)
# barrido de reticula sin señal (B9)
for k, tk in enumerate(np.arange(39.5, 40.9, .21)): place(tick(1900 + 140 * (k % 3), .06), tk, -41, rng.uniform(-.5, .5))
# explicación (gravedad)
place(thump(58, .9), 19.64, -23); place(thump(58, .9), 20.55, -25)
# 650: sonar de medición
place(ping(880, 1.8, 2.8), 24.65, -27, .2); place(ping(587.3, 1.6, 3.0), 25.55, -29, -.2)
# masas: formación de discos
place(deep_hit(52, 2.2), 29.2, -21)
for i in range(37): place(tick(2800 + 20 * (i % 7), .04), 31.2 + i * .034, -43, rng.uniform(-.5, .5))
place(deep_hit(46, 3.4), 33.4, -12)                                   # acento tras el silencio previo
# pistas
for i in range(5): place(ping(988 + 80 * i, .6, 7), 43.68 + i * .07, -33, -.6 + i * .3)
# 26 sistemas
for k in range(23): place(tick(3200, .04), 44.64 + k * .07, -43, rng.uniform(-.6, .6))
for j, f in enumerate((659.25, 784.0, 987.77)): place(chime(f), 46.94 + j * .22, -27, -.3 + .3 * j)
place(chime(329.63, 2.4, 1.6), 47.68, -21); place(deep_hit(55, 2.0), 47.68, -21)
# cierre: se revela lo invisible, y tarjeta final
place(deep_hit(49, 3.2), 51.55, -14)
for j, f in enumerate((293.66, 369.99, 440.0, 587.33)): place(chime(f, 2.8, 1.1), 52.6 + j * .35, -30, -.4 + .27 * j)
place(deep_hit(43.65, 2.4), 54.38, -9)                                # único acento fuerte del cierre
for j, f in enumerate((293.66, 440.0, 587.33, 739.99)): place(chime(f, 2.0, 1.4), 54.45 + j * .02, -29, -.3 + .2 * j)

# fade final y salida
fade = env([(0, 0), (.05, 1), (54.85, 1), (55.249, 0)]); L *= fade; Rr *= fade
out = np.stack([L, Rr], 1)[: int(SR * DUR)]
peak = np.abs(out).max(); out = out / peak * .5               # pista de música/efectos normalizada; el nivel real lo fija la mezcla
pcm = (np.clip(out, -1, 1) * 32767).astype("<i2")
with wave.open(sys.argv[1] if len(sys.argv) > 1 else "music_fx.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok", out.shape, "pico antes de normalizar", round(float(peak), 4))
