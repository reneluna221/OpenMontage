"""Selector de sonidos CC0 de ANVEAI/motion-pack (356 sonidos con metadatos) para las mezclas de Cloud X.
Requisito: bash ext/fetch.sh. Usa las vistas previas MP3 del repositorio (licencia CC0 1.0, LICENSE-MEDIA).
CLI:  python3 audio/mp_sfx.py list [--category hw] [--q click] | info <id> | export <id> salida.wav [--gain -6]
Uso en una mezcla:  from mp_sfx import load, place;  place(buf, 48000, "snd.hw.click_latch", at=5.0, gain_db=-8)"""
import json, os, subprocess, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); VENDOR = os.path.join(HERE, "..", "ext", "vendor", "anveai-motion-pack")
LICENSE = "CC0 1.0 (ANVEAI/motion-pack, LICENSE-MEDIA, commit 33f36b3)"
USED = os.path.join(HERE, "..", "out", "sfx_used.json")
def manifest():
    p = os.path.join(VENDOR, "sfx", "manifest.json")
    if not os.path.exists(p): sys.exit("Falta el repositorio: ejecuta  bash cloud-x/ext/fetch.sh")
    m = json.load(open(p)); return m.get("sounds") or m.get("items")
def info(i): return next(x for x in manifest() if x["id"] == i)
def path(i): return os.path.join(VENDOR, "sfx", "previews", info(i)["category"], i + ".mp3")
def load(i, sr=48000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path(i), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
    _register(i); return np.frombuffer(raw, dtype=np.float32).copy()
def place(buf, sr, i, at, gain_db=0.0, dur=None):
    y = load(i, sr) * 10 ** (gain_db / 20); y = y[: int(dur * sr)] if dur else y; k = int(at * sr); n = min(len(y), len(buf) - k)
    if n > 0 and k >= 0: buf[k:k + n] += y[:n]
def _register(i):
    os.makedirs(os.path.dirname(USED), exist_ok=True); u = json.load(open(USED)) if os.path.exists(USED) else {}
    u[i] = {"licencia": LICENSE, "descripcion": info(i)["desc"]}; json.dump(u, open(USED, "w"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k, d=None: a[a.index("--" + k) + 1] if "--" + k in a else d
    if not a: sys.exit(__doc__)
    if a[0] == "list":
        for x in manifest():
            if opt("category") and x["category"] != opt("category"): continue
            if opt("q") and opt("q").lower() not in (x["id"] + " " + x["desc"]).lower(): continue
            print(f'{x["id"]:34} {x["duration_s"]:5.2f}s  {x["desc"][:80]}')
    elif a[0] == "info": print(json.dumps(info(a[1]), ensure_ascii=False, indent=1))
    elif a[0] == "export":
        import scipy.io.wavfile as W; y = load(a[1]) * 10 ** (float(opt("gain", 0)) / 20); W.write(a[2], 48000, (np.clip(y, -1, 1) * 32767).astype(np.int16)); print("→", a[2], LICENSE)
