#!/usr/bin/env python3
"""Analiza el MP3 de narración del usuario y sincroniza beats con lo narrado. SOLO LEE el audio: no lo modifica, no regenera voz, no usa APIs.
uso: python3 nexo_narration.py narracion.mp3 [--script guion.txt | --srt narracion.srt | --whisper tiny|base] [--beats beats.json] [--out narration.json]
Salida: duración, SHA-256 (huella para caché/procedencia), loudness, segmentos de habla, pausas y frases con tiempos; con --beats añade start/end a cada beat.
Método de las frases (campo "method"): srt (exacto) > whisper (palabras) > script+pausas (1:1 si coincide el número de frases; si no, reparto proporcional ajustado a pausas, "estimado")."""
import argparse, json, re, subprocess, hashlib, difflib, pathlib, sys

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def duration(p): return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)
def loudness(p):
    o = sh(["ffmpeg", "-nostats", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", o); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)
    return {"lufs": float(i[-1]) if i else None, "peak_dbfs": float(pk[-1]) if pk else None}
def silences(p, noise_db, min_pause, dur):
    o = sh(["ffmpeg", "-nostats", "-hide_banner", "-i", p, "-af", f"silencedetect=noise={noise_db}dB:d={min_pause}", "-f", "null", "-"]).stderr
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", o)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", o)]
    pauses = []
    for i, s in enumerate(st):
        e = en[i] if i < len(en) else dur; pauses.append((max(0.0, s), min(e, dur)))
    speech, t = [], 0.0
    for s, e in pauses:
        if s - t > 0.08: speech.append((t, s))
        t = e
    if dur - t > 0.08: speech.append((t, dur))
    return pauses, speech
def split_sentences(txt):
    parts = [l.strip() for l in txt.splitlines() if l.strip()]
    if len(parts) == 1: parts = [s.strip() for s in re.split(r"(?<=[.!?…])\s+", parts[0]) if s.strip()]
    return parts
def parse_srt(p):
    out = []
    for blk in re.split(r"\n\s*\n", pathlib.Path(p).read_text(encoding="utf-8-sig").strip()):
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)", blk)
        if not m: continue
        g = list(map(int, m.groups()))
        text = " ".join(l.strip() for l in blk.splitlines() if "-->" not in l and not l.strip().isdigit()).strip()
        out.append({"text": text, "start": g[0]*3600+g[1]*60+g[2]+g[3]/1000, "end": g[4]*3600+g[5]*60+g[6]+g[7]/1000})
    return out
def from_whisper(p, size):
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel(size, device="cpu", compute_type="int8").transcribe(p, language="es", vad_filter=True)
    return [{"text": s.text.strip(), "start": s.start, "end": s.end} for s in segs]
def align_script(sents, speech, pauses, dur):
    method = "script+pausas"
    if len(sents) == len(speech): return [{"text": t, "start": a, "end": b} for t, (a, b) in zip(sents, speech)], method
    method = "script+pausas (estimado: nº de frases ≠ nº de bloques de habla)"
    total = sum(b - a for a, b in speech) or dur; w = [max(1, len(s)) for s in sents]; W = sum(w)
    # posiciones acumuladas en "tiempo de habla" → tiempo real saltando pausas
    def real(tspeech):
        acc = 0.0
        for a, b in speech:
            if tspeech <= acc + (b - a): return a + (tspeech - acc)
            acc += b - a
        return speech[-1][1]
    out, cum = [], 0.0
    for t, wi in zip(sents, w):
        s, e = real(cum / W * total), real((cum + wi) / W * total); cum += wi; out.append({"text": t, "start": s, "end": e})
    for i in range(len(out) - 1):             # ajusta cada frontera al comienzo/fin de pausa más cercano (±0.5 s)
        b = out[i]["end"]; cand = [(abs(b - p[0]), p) for p in pauses if abs(b - p[0]) <= .5]
        if cand: p = min(cand)[1]; out[i]["end"] = p[0]; out[i + 1]["start"] = p[1]
    return out, method
norm = lambda s: re.sub(r"[^a-záéíóúñü0-9 ]", "", s.lower())
def assign_beats(beats, phrases):
    if len(beats) == len(phrases): return [(b, phrases[i]["start"], phrases[i]["end"], "1:1") for i, b in enumerate(beats)]
    res, i = [], 0
    for b in beats:
        target = norm(b.get("text", "")); acc = ""; j = i
        while j < len(phrases) and (not acc or difflib.SequenceMatcher(None, norm(acc), target).ratio() < .85 and len(norm(acc)) < len(target)):
            acc += " " + phrases[j]["text"]; j += 1
        if j == i: j = min(i + 1, len(phrases))
        res.append((b, phrases[i]["start"], phrases[j - 1]["end"], "texto")); i = min(j, len(phrases) - 1) if j < len(phrases) else len(phrases) - 1
    return res
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("mp3"); ap.add_argument("--script"); ap.add_argument("--srt"); ap.add_argument("--whisper")
    ap.add_argument("--beats"); ap.add_argument("--out", default="narration.json"); ap.add_argument("--noise-db", type=float, default=-35); ap.add_argument("--min-pause", type=float, default=0.35)
    a = ap.parse_args(); dur = duration(a.mp3); pauses, speech = silences(a.mp3, a.noise_db, a.min_pause, dur); warn = []
    if a.srt: phrases, method = parse_srt(a.srt), "srt"
    elif a.whisper:
        try: phrases, method = from_whisper(a.mp3, a.whisper), f"whisper-{a.whisper}"
        except ImportError: sys.exit("faster-whisper no instalado (pip install faster-whisper; modelo gratuito, se descarga una vez). Alternativa: --srt o --script.")
    elif a.script and speech: phrases, method = align_script(split_sentences(open(a.script, encoding="utf-8").read()), speech, pauses, dur)
    else: phrases, method = [{"text": "", "start": s, "end": e} for s, e in speech], "solo-pausas"
    if not speech: warn.append("no se detectó habla: revisar umbral --noise-db")
    if loudness(a.mp3)["peak_dbfs"] is not None and loudness(a.mp3)["peak_dbfs"] > -0.1: warn.append("pico ≈ 0 dBFS (posible recorte en el original; no se corrige: la voz no se procesa)")
    for i, p in enumerate(phrases, 1): p.update(id=i, start=round(p["start"], 3), end=round(p["end"], 3))
    rep = {"file": a.mp3, "sha256": sha256(a.mp3), "duration": round(dur, 3), "loudness": loudness(a.mp3), "phrase_method": method,
           "pauses": [[round(s, 3), round(e, 3)] for s, e in pauses], "speech": [[round(s, 3), round(e, 3)] for s, e in speech], "phrases": phrases,
           "policy": "Narración del usuario: fuente oficial; no se regenera ni se procesa; los tiempos del MP3 mandan.", "warnings": warn}
    if a.beats:
        beats = json.load(open(a.beats)); rep["beats"] = []
        for b, s, e, how in assign_beats(beats, phrases):
            nb = dict(b); nb.update(start=round(s, 3), end=round(e, 3), sync=how); rep["beats"].append(nb)
        if len(beats) != len(phrases): rep["warnings"].append("beats≠frases: asignación por texto; revisar los empalmes")
    pathlib.Path(a.out).write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    print(f"{dur:.2f} s · {len(speech)} bloques de habla · {len(pauses)} pausas · frases por {method} · LUFS {rep['loudness']['lufs']} → {a.out}")
    for p in phrases: print(f"  #{p['id']:02d} {p['start']:7.2f}–{p['end']:7.2f}  {p['text'][:70]}")
