#!/usr/bin/env python3
"""Música atmosférica y efectos de ALERTA GLOBAL 001, sintetizados desde cero (NumPy/SciPy). Sin muestras de terceros."""
import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; DUR = 157.667
N = int(DUR * SR); T = np.arange(N) / SR
rng = np.random.default_rng(11)
def env(pts):  # interpolación lineal por puntos (t, v)
    xs, ys = zip(*pts); return np.interp(T, xs, ys)
# ---------------- música ----------------
TN = env([(0, .45), (5.6, .5), (6.1, .3), (20, .4), (42, .55), (56, 1.0), (66, .85), (92, .65), (100, .55), (118, .5), (121, .3), (130, .3), (131, .6), (147, .9), (150, .5), (155.4, .25), (157.667, .1)])
CH = [(55.0, 82.41, 110.0, 130.81, 164.81), (43.65, 65.41, 87.31, 110.0, 130.81), (36.71, 73.42, 110.0, 146.83, 174.61), (41.2, 61.74, 82.41, 103.83, 123.47)]
SEC = 13.0
def pad(ch, phase):
    out = np.zeros(N)
    for i, f in enumerate(ch):
        vib = 1 + .0025 * np.sin(2 * np.pi * (.17 + .03 * i) * T + i + phase)
        for d, g in ((0, 1.0), (.0035, .8), (-.004, .8)):
            ph = 2 * np.pi * np.cumsum(f * (1 + d) * vib) / SR
            out += g * (np.sin(ph) + .38 * np.sin(2 * ph) + .16 * np.sin(3 * ph) + .06 * np.sin(5 * ph)) / (1 + i * .35)
    return out
def chord_weights():
    idx = (T / SEC); w = np.zeros((4, N))
    for k in range(4):
        d = np.abs(((idx - k + 2) % 4) - 2)       # distancia cíclica en secciones
        w[k] = np.clip(1.25 - d * 1.25, 0, 1) ** 2
    return w / np.maximum(w.sum(0), 1e-6)
W4 = chord_weights()
mus = np.zeros((2, N))
for c in range(2):
    p = np.zeros(N)
    for k in range(4): p += W4[k] * pad(CH[k], c * 1.7 + k)
    # brillo según tensión: mezcla de versión oscura y brillante
    sos_d = ss.butter(2, 380, "low", fs=SR, output="sos"); sos_b = ss.butter(2, 1500, "low", fs=SR, output="sos")
    dark = ss.sosfilt(sos_d, p); bright = ss.sosfilt(sos_b, p)
    mus[c] = dark * (1 - TN) + bright * TN
gain_pad = env([(0, .0), (.5, .7), (5.5, .8), (5.75, .06), (6.15, .06), (6.5, 1.0), (118.4, 1.0), (121, .7), (130.9, .9), (150, .9), (155.5, .6), (157.667, 0)])
mus *= (.25 + .75 * TN) * gain_pad
# subgrave + pulso de corazón (tensión creciente) en 42–56.5 y suave en 131–147
def thump(t0, f0=62, dur=.35, amp=1.0, buf=None):
    i0 = int(t0 * SR); n = int(dur * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (f0 * (1 + 1.2 * np.exp(-tt * 25))) * tt) * np.exp(-tt * 11) * amp
    buf[i0:i0 + n] += s[: max(0, min(n, len(buf) - i0))]
hb = np.zeros(N); t_ = 42.3; k = 0
while t_ < 56.5:
    prog = (t_ - 42.3) / 14.2; amp = .25 + .75 * prog ** 1.3
    thump(t_, 58, .4, amp, hb); thump(t_ + .26, 52, .3, amp * .6, hb); t_ += 1.0 - .45 * prog
t_ = 131.2
while t_ < 147.0: thump(t_, 55, .4, .35, hb); thump(t_ + .3, 50, .3, .2, hb); t_ += 1.5
mus += hb * .55
mus = mus / np.max(np.abs(mus)) * .8
# ---------------- efectos ----------------
sfx = np.zeros(N)
def mx(*ys):
    n = max(len(y) for y in ys); o = np.zeros(n)
    for y in ys: o[:len(y)] += y
    return o
def add(t0, y, g=1.0):
    i0 = int(t0 * SR)
    if i0 < 0 or i0 >= N: return
    y = y[: N - i0]; sfx[i0:i0 + len(y)] += y * g
def tone(f, dur, decay=8, harm=(1, .3, .1), attack=.003):
    tt = np.arange(int(dur * SR)) / SR; y = sum(h * np.sin(2 * np.pi * f * (i + 1) * tt) for i, h in enumerate(harm))
    return y * np.exp(-tt * decay) * np.minimum(1, tt / attack)
def click(dur=.025, lo=2500, hi=9000):
    n = int(dur * SR); x = rng.standard_normal(n); sos = ss.butter(2, [lo, hi], "band", fs=SR, output="sos")
    return ss.sosfilt(sos, x) * np.exp(-np.arange(n) / SR * 160)
def boom(dur=2.4):
    tt = np.arange(int(dur * SR)) / SR
    y = np.sin(2 * np.pi * (46 + 70 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 1.6) * 1.4
    nz = ss.sosfilt(ss.butter(2, 600, "low", fs=SR, output="sos"), rng.standard_normal(len(tt))) * np.exp(-tt * 3) * .5
    sh = (tone(880, dur, 2.2, (1, .5)) * .12 + tone(1318.5, dur, 2.6, (1, .4)) * .09 + tone(1760, dur, 3, (1,)) * .06) * np.minimum(1, tt / .08)
    return mx(y, nz, sh)
def glass(dur=1.2):
    n = int(dur * SR); tt = np.arange(n) / SR
    x = ss.sosfilt(ss.butter(2, [3000, 12000], "band", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-tt * 7) * .8
    return mx(x, tone(1500, dur, 6, (1, .3)) * .3, tone(420, dur, 5, (1,)) * .3)
def chime(f=880, dur=2.8): return tone(f, dur, 1.6, (1, .45, .2, .08), .01) * .6
sys.path.insert(0, HERE); import nexo_scenes as S
# --- cues ---
add(0.05, boom(1.6), .35)                                     # arranque suave del gancho
add(6.1, mx(tone(48, 1.8, 2.2, (1, .3)) * 1.3, chime(440, 2.2) * .35))    # tras el silencio: «Hasta esta semana»
for k in range(68): add(S.coin_time(k), tone(540 + k * 11, .22, 22, (1, .35)), .26)
add(56.62, boom(3.2), 1.0)                                    # acento principal: 3.400 BTC
for t0 in np.arange(9.6, 12.4, .07): add(t0, click(), .22 + .1 * rng.random())          # tecleo del comunicado
add(13.4, mx(tone(96, .5, 9, (1, .5)) * 1.1, click(.05, 800, 5000) * .6))                  # sello ADVERTENCIA
for t0 in (25.16, 26.38, 27.28): add(t0, tone(880, .4, 9, (1, .3)), .45)
for n, t0 in S.LIGHT.items(): add(t0, tone(660 + 40 * list(S.LIGHT).index(n), .35, 10, (1, .4, .15)), .5)
for t0 in (42.8, 47.3, 50.2): add(t0, tone(520, .6, 5, (1, .4)), .55)
add(73.6, tone(392, 1.4, 3, (1, .5)) * .6)
add(80.14, tone(330, 1.0, 4, (1, .5)) * .5); add(82.92, chime(587.3, 2.0), .5); add(90.04, tone(110, 1.6, 2.2, (1, .5)) * .8)
for t0 in (95.1, 96.5, 97.9): add(t0 + .5, tone(700, .3, 12), .4)
add(99.3, tone(180, 1.2, 3, (1, .6)) * .7)
add(108.6, glass(1.3), .9)
add(113.2, chime(659.3, 2.6), .5)
add(126.66, chime(523.3, 3.0) * .9)
for t0, f in ((136.2, 392), (138.74, 370), (140.18, 349)): add(t0, tone(f, 1.6, 2.6, (1, .5, .2)), .55)
add(155.46, chime(440, 4.0), .8); add(155.46, tone(55, 3.2, 1.1, (1, .2)) * 1.2)
for b in (7.5, 15.4, 28.4, 42.3, 51.0, 66.0, 74.7, 92.8, 118.4, 130.9, 147.8): add(b - .3, click(.12, 400, 6000) * .9, .45)   # barrido de cada corte
# reverberación ligera de efectos
ir = rng.standard_normal(int(1.6 * SR)) * np.exp(-np.arange(int(1.6 * SR)) / SR * 3.2); ir = ss.sosfilt(ss.butter(2, 4500, "low", fs=SR, output="sos"), ir) * .02
wet = ss.fftconvolve(sfx, ir)[:N]; sfx = sfx * .8 + wet * .55
sfx = sfx / np.max(np.abs(sfx)) * .9
st = lambda m: np.stack([m, m * .97 + np.roll(m, 90) * .03], 0)
wf.write(os.path.join(HERE, "musica.wav"), SR, (np.clip(mus.T, -1, 1) * 32767).astype(np.int16))
wf.write(os.path.join(HERE, "sfx.wav"), SR, (np.clip(st(sfx).T, -1, 1) * 32767).astype(np.int16))
print("ok", N / SR)
