"""Diseño sonoro · Archivo Nexo · El lago mortal debajo del océano (síntesis propia + muestras CC0 de ANVEAI/motion-pack).
Capas: ambiente submarino, propulsores del ROV, foley sincronizado, música de suspenso evolutiva, silencios narrativos.
V3: apertura en el lago (sub grave + deriva), superficie/barco con aire y casco, cable sin ascenso vacío. V2: añade crujidos lejanos del casco, oleadas de presión sub-grave, silencios narrativos y menos brillo en tensión.
Salida: mezcla sin voz (stereo 48 kHz) y mezcla final con la narración dominante (ducking por envolvente de la voz)."""
import sys, os, json, subprocess, numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt
sys.path.insert(0, os.path.dirname(__file__)); import mp_sfx
SR = 48000; DUR = 121.63; N = int(DUR * SR); HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.join(HERE, "..", "..", "projects", "jacuzzi-desesperacion"); AUD = os.path.join(PROJ, "audio")
rs = np.random.RandomState(7)
t_ = np.arange(N) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def env(t0, t1, a=1.0, r=1.0, peak=1.0):  # envolvente suave trapezoidal
    e = np.zeros(N); i0, i1 = int(t0 * SR), min(N, int(t1 * SR)); n = i1 - i0
    if n <= 0: return e
    x = np.linspace(0, 1, n); up = np.clip(x * (t1 - t0) / a, 0, 1); dn = np.clip((1 - x) * (t1 - t0) / r, 0, 1); e[i0:i1] = peak * (up * up * (3 - 2 * up)) * (dn * dn * (3 - 2 * dn)); return e
def curve(pts):  # [(t, valor)] → vector por muestra
    pts = sorted(pts); return np.interp(t_, [p[0] for p in pts], [p[1] for p in pts])
def db(x): return 10 ** (x / 20)
def stereo(x, pan=0.0): return np.stack([x * np.sqrt(0.5 * (1 - pan)), x * np.sqrt(0.5 * (1 + pan))], 1)
def pad(freqs, t0, t1, amp, cutoff=900, att=2.5, rel=3.0, detune=0.004):
    out = np.zeros(N); e = env(t0, t1, att, rel)
    for f in freqs:
        for d in (-detune, 0, detune):
            ph = rs.rand() * 6.28; out += ((2 * ((t_ * f * (1 + d) + ph / 6.28) % 1) - 1) * 0.5 + np.sin(2 * np.pi * f * (1 + d) * t_ + ph)) / (3 * len(freqs))
    return lp(out, cutoff) * e * amp
def ping(t, f, amp, dur=1.2):
    x = np.zeros(N); i = int(t * SR); n = int(dur * SR); n = min(n, N - i)
    if n <= 0: return x
    tt = np.arange(n) / SR; x[i:i + n] = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.01 * tt)) * np.exp(-tt * 3.2) * amp; return x
def place(x, buf, at, gain_db=0, stereo_w=0.0):
    k = int(at * SR); n = min(len(x), N - k)
    if n > 0 and k >= 0: buf[k:k + n] += x[:n] * db(gain_db)
def sfx(buf, i, at, g=0.0, pan=0.0):
    y = mp_sfx.load(i, SR) * db(g); k = int(at * SR); n = min(len(y), N - k)
    if n > 0:
        buf[k:k + n, 0] += y[:n] * np.sqrt(0.5 * (1 - pan)); buf[k:k + n, 1] += y[:n] * np.sqrt(0.5 * (1 + pan))
def sm_(a, b, x):
    p = np.clip((x - a) / (b - a), 0, 1); return p * p * (3 - 2 * p)
def build():
    mix = np.zeros((N, 2)); amb = np.zeros((N, 2)); mus = np.zeros((N, 2)); fx = np.zeros((N, 2))
    # ---------- ambiente ----------
    air = bp(rs.randn(N), 250, 3000) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.17 * t_)) ** 1.5; win = sm_(2.9, 3.2, t_) * (1 - sm_(4.1, 4.6, t_)) * 0.9 + sm_(25.4, 25.9, t_) * (1 - sm_(31.2, 31.6, t_)) * 1.0
    amb += stereo(air * win * 0.11, 0.0)
    eng = (np.sin(2 * np.pi * 52 * t_) * 0.5 + np.sin(2 * np.pi * 104.6 * t_ + 1) * 0.25) * 0.05 * sm_(25.4, 26.2, t_) * (1 - sm_(31.0, 31.5, t_)); amb += stereo(eng + lp(rs.randn(N), 140) * 0.05 * sm_(25.4, 26.2, t_) * (1 - sm_(31.0, 31.5, t_)))
    wl = [lp(rs.randn(N), c) for c in (160,)]; cut = curve([(0, 400), (3, 380), (13, 120), (40, 90), (122, 80)])
    UW = curve([(0, 1), (2.85, 1), (3.1, 0.12), (3.6, 0.12), (4.3, 1), (25.3, 1), (25.7, 0.15), (31.2, 0.15), (31.6, 1), (125, 1)]); uw = lp(rs.randn(N), 220) * 0.16 * UW; uwR = lp(rs.randn(N), 200) * 0.16 * UW
    amb[:, 0] += uw * curve([(0, 1), (13, 0.7), (122, 0.55)]); amb[:, 1] += uwR * curve([(0, 1), (13, 0.7), (122, 0.55)])
    hum = (np.sin(2 * np.pi * 41 * t_) + 0.5 * np.sin(2 * np.pi * 82.3 * t_ + 1)) * 0.04 * curve([(0, 0), (4, 0.3), (7, 1), (38, 1), (60, 0.5), (122, 0.8)]); amb += stereo(hum)
    # ---------- propulsores ----------
    th = bp(rs.randn(N), 140, 330) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t_)); thr = th * curve([(0, 0.03), (3.0, 0.03), (3.4, 0.0), (3.7, 0.05), (6.0, 0.08), (6.6, 0.16), (9.0, 0.2), (9.8, 0.07), (13, 0.07), (17, 0.05), (24, 0.05), (25.4, 0.04), (25.8, 0.0), (31.2, 0.0), (31.5, 0.05), (38, 0.04), (38.6, 0), (62, 0), (69.0, 0), (69.8, 0.025), (121, 0.025), (121.6, 0)])
    whine = (np.sin(2 * np.pi * (230 + 30 * np.sin(2 * np.pi * 0.3 * t_)) * t_)) * 0.012 * curve([(0, 0.4), (2.9, 0.4), (3.4, 0), (3.8, 1), (9.5, 1.6), (14, 0.7), (25.4, 0.5), (25.8, 0), (31.2, 0), (31.5, 0.5), (38, 0.5), (38.6, 0), (69.8, 0.0), (70, 0.3), (121, 0.3), (121.6, 0)])
    amb += stereo(thr + whine, 0.1)
    # ---------- música ----------
    A1, E2, A2, C3, E3, G3, B3, A3, E4, C4, Cs4, D3 = 55.0, 82.41, 110.0, 130.81, 164.81, 196.0, 246.94, 220.0, 329.63, 261.63, 277.18, 146.83
    m = np.zeros((N, 2))
    m += stereo(pad([A1, E2, Cs4 * 0.5], 0.0, 3.2, 0.30, 380, 0.6, 1.0) * 1.0, 0.0)
    m += stereo(pad([A1, E2], 3.0, 12.5, 0.34, 420, 3.5, 2.0) * curve([(3, 0.4), (5.0, 0.9), (5.4, 0.15), (6.6, 0.15), (9.8, 1.0), (12.5, 1.0)]), -0.1)
    m += stereo(pad([A1, E2, C3, E3], 12.2, 24.5, 0.42, 1100, 2.5, 3.0), 0.0)      # revelación: se abre el pad
    m += stereo(pad([A2, E3, G3, B3], 14.0, 24.5, 0.20, 1800, 2.0, 3.0), 0.15)      # brillo del lago
    m += stereo(pad([A1, E2, A2, E3], 24.5, 38.8, 0.38, 900, 2.5, 2.5), 0.0)
    m += stereo(pad([A1, E2, D3], 38.2, 46.6, 0.38, 700, 2.5, 3.0), -0.1)
    m += stereo(pad([A1, E2, C3], 46.0, 62.5, 0.34, 800, 3.0, 2.0), 0.1)
    m += stereo(pad([E2, A2, E3, A3], 57.1, 62.2, 0.2, 2500, 1.5, 2.0), 0.0)
    m += stereo(pad([A1, E2, A2, C3], 61.8, 70.0, 0.4, 1000, 2.0, 2.0), 0.0)
    m += stereo(pad([A1, E2, Cs4 * 0.5], 69.6, 87.6, 0.30, 420, 1.5, 3.0) * curve([(69, 1), (80, 1), (85, 0.2), (87.5, 0.1)]), -0.05)
    # giro: llega la vida (mayor, cálido)
    m += stereo(pad([A2, E3, Cs4, A3, E4], 87.5, 109.0, 0.34, 2600, 4.0, 3.5), 0.0) * 1.0
    m += stereo(pad([A1, E2], 87.5, 109.0, 0.3, 300, 3, 3), 0)
    m += stereo(pad([A1, E2, A2, C3], 108.0, 119.5, 0.30, 600, 3.0, 5.0) * curve([(108, 1), (113.4, 0.7), (118, 0.2), (119.5, 0.0)]), 0.0)
    # notas sueltas del final (reverberantes, escasas)
    for tt, f in ((111.2, A3), (115.0, E3), (118.0, A2)): m += stereo(ping(tt, f, 0.10, 4.5), 0.2)
    # pulsos de corazón (tensión): descenso/oscuridad y trampa
    for tt in list(np.arange(6.7, 10.0, 1.65)) + list(np.arange(70.0, 79.5, 2.2)): sfx(fx, "snd.hw.sub_pulse", tt, -11)
    sfx(fx, "snd.hw.sub_hit", 0.12, -4)
    # ---------- foley y eventos ----------
    sfx(fx, "snd.liquid.splash", 3.5, -4, -0.15); sfx(fx, "snd.liquid.bubbles_run", 3.75, -8, 0.15); sfx(fx, "snd.liquid.bubbles_run", 4.4, -12, -0.2)
    sfx(fx, "snd.hw.led_on", 10.15, -8); sfx(fx, "snd.hw.click_latch", 10.44, -6); sfx(fx, "snd.hw.click_latch", 10.52, -9, 0.3)
    hm = mp_sfx.load("snd.hw.hum_loop", SR); hm = np.tile(hm, int(N / len(hm)) + 1)[:N]; amb += stereo(hm * 0.07 * curve([(10.3, 0), (10.8, 1), (24, 1), (24.6, 0.45), (25.4, 0.45), (25.8, 0.0), (31.2, 0), (31.6, 0.45), (38, 0.45), (38.6, 0), (69.5, 0), (70, 0.4), (121, 0.4), (121.6, 0)]))
    sfx(fx, "snd.hw.light_sweep", 13.6, -12); sfx(fx, "snd.hw.chime_reveal", 14.9, -13, 0.1)
    sfx(fx, "snd.hw.sub_hit", 35.3, -12)
    for tt in (8.05, 31.9, 33.1): # servo del brazo
        x = np.sin(2 * np.pi * np.cumsum(500 + 450 * np.linspace(0, 1, int(0.5 * SR)) ** 1.0) / SR) * np.hanning(int(0.5 * SR)) * 0.03; place(x, fx[:, 0], tt, 0); place(x, fx[:, 1], tt, 0)
    # geología: rebobinado (ruido invertido filtrado), evaporación, capas, goteo
    rew = bp(rs.randn(N), 400, 3500) * env(43.0, 46.2, 2.8, 0.3, 0.07); rew = rew * (0.5 + 0.5 * np.sin(2 * np.pi * np.linspace(0, 1, N) * 0 + t_ * 9)) ; amb += stereo(rew)
    evap = hp(rs.randn(N), 3500) * env(46.4, 50.4, 1.0, 1.5, 0.018); amb += stereo(evap, 0.2)
    for k in range(5): sfx(fx, "snd.hw.sub_hit", 50.0 + 0.72 * k + 0.35, -17 - k * 0.3)
    for tt in np.sort(rs.uniform(54.0, 57.3, 22)): sfx(fx, "snd.liquid.drip", tt, -17 + rs.uniform(-3, 2), rs.uniform(-0.5, 0.5))
    for tt in np.sort(rs.uniform(57.3, 61.6, 26)): m += stereo(ping(tt, rs.choice([1318, 1568, 1760, 2093, 1175, 988]), 0.012 + rs.rand() * 0.01, 1.6), rs.uniform(-0.6, 0.6))
    rum = lp(rs.randn(N), 90) * env(61.8, 66.0, 1.5, 1.2, 0.22); amb += stereo(rum)
    sfx(fx, "snd.liquid.pour", 66.2, -16); sfx(fx, "snd.liquid.glug", 67.6, -20, 0.2)
    # pasos del crustáceo (clics pequeños en la arena) y gotas en la interfaz
    for a, b in ((69.9, 72.6), (76.45, 79.0)):
        for tt in np.arange(a, b, 0.11): 
            k = int(tt * SR); n = int(0.012 * SR); x = bp(rs.randn(n), 1800, 5200) * np.hanning(n) * 0.028 * rs.uniform(0.4, 1); fx[k:k + n, 0] += x * 0.6; fx[k:k + n, 1] += x * 0.6
    sfx(fx, "snd.liquid.drip", 77.45, -19, 0.1); sfx(fx, "snd.liquid.drip", 78.25, -20, -0.1)
    dk = mp_sfx.load("snd.trailer.drone_dark_loop", SR); dk = np.tile(dk, int(N / len(dk)) + 1)[:N]; dk = dk * curve([(69.2, 0), (70.3, 1), (84, 1), (87.6, 0), (88.0, 0)]) * 0.16; amb += stereo(dk, 0.0)
    # célula: borboteo grave
    cell = lp(rs.randn(N), 180) * env(72.6, 76.4, 0.6, 0.6, 0.10) * (0.5 + 0.5 * np.sin(2 * np.pi * 1.3 * t_)); amb += stereo(cell)
    # vida: destello cálido, quimiosíntesis (pings suaves)
    sfx(fx, "snd.sparkle.shimmer", 88.3, -16); sfx(fx, "snd.sparkle.shimmer", 92.7, -18)
    for tt in np.sort(rs.uniform(96.0, 102.0, 36)): m += stereo(ping(tt, rs.choice([880, 1047, 1319, 1568, 1760]), 0.016 + rs.rand() * 0.012, 1.4), rs.uniform(-0.5, 0.5))

    # ---------- V2 · talasofobia: aislamiento, presión y silencios ----------
    def creak(t0, dur=1.6, f0=210, f1=95, amp=0.05, pan=0.0):
        k = int(t0 * SR); n = int(dur * SR); n = min(n, N - k)
        if n <= 0: return
        x = rs.randn(n); fc = np.linspace(f0, f1, n); y = np.zeros(n); b = 0
        # resonador de estado variable de frecuencia deslizante
        q = 0.015; lowv = 0.0; band = 0.0
        for i in range(0, n, 1):
            f = 2 * np.sin(np.pi * fc[i] / SR); hi = x[i] - lowv - q * 40 * band; band += f * hi; lowv += f * band; y[i] = band
        am = 0.5 + 0.5 * np.sin(2 * np.pi * (7 + 5 * rs.rand()) * np.arange(n) / SR); y = y * am * np.hanning(n); y = y / (np.abs(y).max() + 1e-9) * amp
        amb[k:k + n, 0] += y * np.sqrt(0.5 * (1 - pan)); amb[k:k + n, 1] += y * np.sqrt(0.5 * (1 + pan))
    for tt, pn in ((5.55, -0.5), (8.7, 0.4), (1.9, -0.4), (21.2, -0.3), (27.6, 0.3), (36.8, 0.5), (71.3, -0.4), (83.1, 0.3), (85.7, -0.2), (111.9, 0.4), (116.6, -0.5)): creak(tt, 1.7, 215, 90, 0.06, pn)
    sw = np.sin(2 * np.pi * 33 * t_) * 0.16; swell = (env(3.4, 6.6, 2.4, 1.2, 1.0) + env(69.2, 72.4, 2.6, 1.2, 1.0) + env(104.5, 109.5, 3.0, 2.5, 0.8) + env(112.0, 119.0, 3.0, 4.5, 0.7)); amb += stereo(sw * swell)
    # silencios narrativos: se vacía el lecho sonoro
    quiet = 1 - 0.85 * (sm_(4.9, 5.2, t_) * (1 - sm_(6.3, 6.6, t_))) - 0.80 * (sm_(69.45, 69.75, t_) * (1 - sm_(70.35, 70.7, t_))) - 0.9 * sm_(119.4, 120.2, t_)
    amb *= quiet[:, None]; m *= quiet[:, None]
    mus = m
    return amb, mus, fx
if __name__ == "__main__":
    amb, mus, fx = build()
    voice = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(AUD, "narracion.mp3"), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout; voice = np.frombuffer(voice, dtype=np.float32)
    v = np.zeros(N); v[:min(N, len(voice))] = voice[:N]
    # ducking: envolvente suavizada de la voz
    e = np.abs(v); e = sosfiltfilt(butter(2, 3.5, "low", fs=SR, output="sos"), e); e = np.clip(e / (np.percentile(e, 95) + 1e-6), 0, 1); duck = 1 - 0.50 * e
    bed = (amb * 1.0 + mus * 1.0) * duck[:, None]; sfxl = fx * (1 - 0.30 * e)[:, None]
    nov = bed + sfxl; vm = np.stack([v, v], 1) * 1.0
    final = nov * 0.9 + vm * 1.55
    # fundido final y silencio
    final *= np.clip((DUR - t_) / 0.7, 0, 1)[:, None]
    import soundfile as sf
    sf.write(os.path.join(AUD, "v3_mix_sin_voz.wav"), (nov * 0.9).astype(np.float32), SR); sf.write(os.path.join(AUD, "v3_mezcla_cruda.wav"), final.astype(np.float32), SR)
    print("OK", np.abs(final).max())
