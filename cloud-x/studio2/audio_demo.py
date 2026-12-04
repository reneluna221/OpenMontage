"""Mezcla sonora de la prueba integrada (14 s). Reutiliza los stems originales de Hawái 004 (síntesis propia de Archivo Nexo)
y añade foley sincronizado con el contador de Manim. Pista de voz: ranura vacía (no hay locución aprobada; no se generó voz).
uso: python3 audio_demo.py media/ out/demo_mix.wav"""
import sys, wave, numpy as np
src, out = sys.argv[1], sys.argv[2]; SR = 48000; N = 14 * SR
def load(n):
    w = wave.open(f"{src}/{n}.wav"); d = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float64) / 32768
    return np.pad(d, ((0, max(0, N - len(d))), (0, 0)))[:N]
db = lambda x: 10 ** (x / 20)
def env(t0, t1, pts):                        # envolvente lineal por puntos (segundo, dB)
    t = np.arange(N) / SR; return db(np.interp(t, [p[0] for p in pts], [p[1] for p in pts]))[:, None]
amb, mus, vib = load("01_ambientes"), load("02_musica_original"), load("03_vibracion_telefono")
# ambiente: oleaje de fondo, silencio narrativo 7.30–7.50 antes de la vibración, regresa muy bajo bajo el gráfico
amb *= env(0, 14, [(0, -60), (0.6, 0), (7.1, 0), (7.35, -40), (7.5, -40), (8.6, -12), (13, -12), (14, -30)])
# música: entra bajo el gancho visual, se retira en el silencio, vuelve grave y tensa con el reloj
mus *= env(0, 14, [(0, -60), (1.2, -3), (6.8, -3), (7.3, -50), (7.5, -50), (9.0, -4), (12.6, 0), (14, -12)])
# vibración: estructura original; el primer pulso (7.605 s) pasa a 7.50 s para coincidir con el corte de imagen
sh = int(0.105 * SR); vib = np.roll(vib, -sh, axis=0); vib[-sh:] = 0
rng = np.random.default_rng(7); fol = np.zeros((N, 2))
def tick(at, g):                              # clic seco de reloj (ruido filtrado + tono corto), sin whoosh
    n = int(0.018 * SR); t = np.arange(n) / SR; s = (np.sin(2 * np.pi * 2400 * t) * 0.6 + rng.standard_normal(n) * 0.4) * np.exp(-t * 260)
    i = int(at * SR); fol[i:i + n] += (s * db(g))[:, None]
# 38 clics: el minuto k se alcanza cuando el contador de Manim (ease_in_out_sine, 3.4 s desde 8.9 s) llega a k
for k in range(1, 39):
    p = np.arccos(1 - 2 * k / 38) / np.pi; tick(7.5 + 1.4 + 3.4 * p, -30 + (3 if k % 5 == 0 else 0))
# llegada a 08:45 (12.3 s): golpe grave único (reserva el acento para la revelación)
n = int(1.3 * SR); t = np.arange(n) / SR; hit = np.sin(2 * np.pi * (52 - 14 * t) * t) * np.exp(-t * 2.6) * db(-14)
i = int(12.3 * SR); fol[i:i + n] += hit[:, None]
mix = amb + mus + vib * db(-3) + fol
mix = mix * env(0, 14, [(0, -60), (0.15, 0), (13.2, 0), (14, -40)])      # fundido final
m = np.abs(mix).max(); mix = mix / m * 0.9 if m > 0.9 else mix
w = wave.open(out, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
print("ok", out)
