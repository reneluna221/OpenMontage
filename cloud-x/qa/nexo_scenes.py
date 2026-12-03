#!/usr/bin/env python3
"""Análisis de escenas para referencias y metraje (PySceneDetect, CPU). Conserva procedencia.
uso: python3 qa/nexo_scenes.py VIDEO [--out DIR] [--frames] [--source URL] [--license TXT] [--threshold 27]
Salida: DIR/scenes.json (cortes, duración por plano, procedencia) y, con --frames, un fotograma central por plano.
Sin PySceneDetect cae a ffmpeg (select='gt(scene,..)'), con menor precisión."""
import argparse, json, subprocess, sys, pathlib, re, hashlib

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def detect(path, thr):
    try:
        from scenedetect import detect as sd, ContentDetector
        sc = sd(str(path), ContentDetector(threshold=thr, min_scene_len=8))
        return "pyscenedetect/content", [(a.seconds, b.seconds) for a, b in sc]
    except ImportError:
        out = subprocess.run(["ffmpeg", "-i", str(path), "-vf", f"select='gt(scene,{thr/100})',showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr
        cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", out)]
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]))
        pts = [0.0] + cuts + [dur]; return "ffmpeg/select", list(zip(pts, pts[1:]))

ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--out", default="out/scenes"); ap.add_argument("--frames", action="store_true")
ap.add_argument("--source", default="NO REGISTRADA"); ap.add_argument("--license", default="NO VERIFICADA"); ap.add_argument("--threshold", type=float, default=27.0)
a = ap.parse_args(); v = pathlib.Path(a.video); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
method, scenes = detect(v, a.threshold)
shots = []
for i, (s, e) in enumerate(scenes, 1):
    d = {"shot": i, "start": round(s, 3), "end": round(e, 3), "duration": round(e - s, 3)}
    if a.frames:
        f = out / f"{v.stem}_shot{i:03d}.jpg"; mid = (s + e) / 2
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(mid), "-i", str(v), "-frames:v", "1", "-vf", "scale=640:-1", str(f)], check=True); d["frame"] = str(f)
    shots.append(d)
rep = {"file": str(v), "sha256": sha(v), "method": method, "threshold": a.threshold, "shots": shots,
       "provenance": {"source": a.source, "license": a.license, "note": "No reutilizar un plano sin source y license verificadas (skills/nexo/rigor.md)."}}
(out / "scenes.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False)); print(f"{method}: {len(shots)} planos → {out/'scenes.json'}")
for s in shots: print(f"  #{s['shot']:02d} {s['start']:7.2f}–{s['end']:7.2f}  ({s['duration']:.2f}s)")
