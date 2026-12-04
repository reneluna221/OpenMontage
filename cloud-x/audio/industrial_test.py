"""Audio sintético de la prueba industrial (sin muestras de terceros). uso: python3 audio/industrial_test.py [salida.wav]"""
import json, sys, os, numpy as np, scipy.io.wavfile as W, scipy.signal as S
here = os.path.dirname(os.path.abspath(__file__)); TL = json.load(open(os.path.join(here, "..", "scenes", "industrial_test", "timeline.json")))
E_ = TL["events"]; SR = 48000; D = TL["duration"]; N = int(SR * D); t = np.arange(N) / SR; rng = np.random.default_rng(5)
def bp(x, lo, hi, o=2): b, a = S.butter(o, [lo / (SR / 2), hi / (SR / 2)], "band"); return S.lfilter(b, a, x)
def lp(x, f, o=2): b, a = S.butter(o, f / (SR / 2), "low"); return S.lfilter(b, a, x)
def put(buf, y, at, g=1.0):
    i = int(at * SR); n = min(len(y), N - i)
    if i >= 0 and n > 0: buf[i:i + n] += y[:n] * g
def env(a, b, f=0.4): return np.clip(np.minimum((t - a) / f, (b - t) / f), 0, 1)
# ambiente de nave: zumbido eléctrico, aire, maquinaria lejana y claridad de la puerta al final
amb = (np.sin(2 * np.pi * 50 * t) * 0.5 + np.sin(2 * np.pi * 100.2 * t) * 0.3 + np.sin(2 * np.pi * 150.5 * t) * 0.12) * 0.012 * (0.9 + 0.1 * np.sin(2 * np.pi * 0.3 * t))
amb += lp(rng.standard_normal(N), 700) * 0.035 + bp(rng.standard_normal(N), 1500, 5000) * 0.004
for at in [1.1, 2.9, 4.2, 8.4, 11.9]:
    n = int(0.35 * SR); x = np.arange(n) / SR; put(amb, (np.sin(2 * np.pi * 410 * x) + 0.6 * np.sin(2 * np.pi * 617 * x)) * np.exp(-x * 14) * 0.018, at)   # golpes metálicos lejanos
amb += lp(rng.standard_normal(N), 420) * 0.05 * env(5.9, D, 0.8)                                  # cinta en movimiento
amb += bp(rng.standard_normal(N), 800, 3000) * 0.02 * env(11.0, D, 1.2)                           # apertura de la puerta
# música mínima por debajo del ambiente (pad Am, muy baja)
mus = np.zeros(N)
for f in [110, 164.81, 220, 261.63]: mus += np.sin(2 * np.pi * f * t) * 0.012 + np.sin(2 * np.pi * f * 1.003 * t + 1) * 0.008
mus *= np.clip(t / 2.5, 0, 1) * np.clip((D - t) / 2.0, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.08 * t))
# efectos ligados a acciones
fx = np.zeros(N)
for a, b, g in TL["servo"]:                                                                       # servos: tono que sube y baja con el movimiento
    n = int((b - a) * SR); x = np.arange(n) / SR; p = x / (b - a); f = 180 + 260 * np.sin(np.pi * p) ** 1.2 * g; ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.sin(np.pi * p) ** 0.7; put(fx, (np.sin(ph) * 0.5 + np.sin(2 * ph) * 0.2 + bp(rng.standard_normal(n), 900, 2500) * 0.15) * e, a, 0.05 * g)
def click(at, g=1.0, f=2300):
    n = int(0.09 * SR); x = np.arange(n) / SR; put(fx, (rng.standard_normal(n) * 0.35 + np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 2.7 * x)) * np.exp(-x * 90), at, g)
click(E_["contact"], 0.55)                                                                        # CLIC del encaje (sincronizado con el contacto)
n = int(0.5 * SR); x = np.arange(n) / SR; put(fx, np.sin(2 * np.pi * 3100 * x) * np.exp(-x * 12) * 0.035, E_["contact"] + 0.01)  # resonancia metálica corta
n = int(0.3 * SR); put(fx, bp(rng.standard_normal(n), 2500, 9000) * np.exp(-np.arange(n) / SR * 14), E_["stopper"], 0.08)       # tope neumático
for k in range(2): n = int(0.14 * SR); x = np.arange(n) / SR; put(fx, np.sin(2 * np.pi * 1240 * x) * np.exp(-x * 20), E_["scan"] + 0.16 * k, 0.06)   # pitido del escáner
n = int(0.4 * SR); put(fx, bp(rng.standard_normal(n), 1200, 6000) * np.exp(-np.arange(n) / SR * 7), E_["c_pick"] + 0.25, 0.07)   # ventosa
n = int(0.5 * SR); x = np.arange(n) / SR; put(fx, np.sin(2 * np.pi * (70 + 30 * np.exp(-x * 20)) * x) * np.exp(-x * 9), E_["c_drop"], 0.2)   # pieza cae en la caja
for k in range(3): n = int(0.22 * SR); put(fx, bp(rng.standard_normal(n), 600, 5000) * np.exp(-np.arange(n) / SR * 12), E_["lid"] + 0.17 * k, 0.05)   # solapas
n = int(0.5 * SR); x = np.arange(n) / SR; put(fx, bp(rng.standard_normal(n), 2000, 7000) * np.exp(-x * 3) * np.minimum(x / 0.05, 1), E_["lid"] + 0.5, 0.045)  # cinta adhesiva
voz = np.zeros(N)
mix = amb + mus + fx
mix *= np.clip(t / 0.2, 0, 1) * np.clip((D - t) / 0.5, 0, 1)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "out", "industrial_test.wav"); os.makedirs(os.path.dirname(out), exist_ok=True)
st = np.stack([mix, mix], 1); W.write(out, SR, (np.clip(st, -1, 1) * 32767).astype(np.int16)); print("audio →", out)
