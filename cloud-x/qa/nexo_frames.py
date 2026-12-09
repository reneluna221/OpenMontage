#!/usr/bin/env python3
"""Control de fotogramas fragmentados, duplicados y parpadeos (Studio 3.0, incidente MH370). Orienta la revisión visual; no la sustituye.
uso: nexo_frames.py video.mp4 [--fps 30] [--audio narracion.mp3] [--tol 0.05] [--sens 1.0] [--max-report 8]
Mide con FFmpeg/FFprobe (sin dependencias nuevas): (1) continuidad de PTS (huecos, duplicados, FPS variable);
(2) comparación ESPACIAL de fotogramas consecutivos sobre una malla de 32×18 celdas (diferencias absolutas por celda entre i-1, i e i+1):
    · anomalía transitoria: celdas que cambian en i y vuelven a su valor en i+1 (≠ corte legítimo, donde el cambio persiste); informa % de imagen y región
      → parpadeo global (>60 % de la imagen) / fragmentación o franja localizada (resto);
    · fotogramas duplicados con movimiento a su alrededor (repetición/congelación breve) y duplicación periódica (¿conversión de fps?);
(3) duración del video vs. MP3.
Estados y salida: OK (0) · ALERTA (1) · ERROR (2: ffmpeg/ffprobe falló o dato ilegible) · NO COMPROBADO (3: datos insuficientes). Nunca se imprime OK si el análisis no se completó."""
import argparse, json, subprocess, sys
W, H = 32, 18; N = W * H

def run(cmd):
    try: return subprocess.run(cmd, capture_output=True, text=True)
    except FileNotFoundError as e: raise SystemExit(end("ERROR", "no se encontró %s" % cmd[0], 2))

def end(state, msg, code):
    print("%-14s %s" % (state, msg)); return code

def probe(v):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,avg_frame_rate", "-show_entries", "format=duration", "-of", "json", v])
    if r.returncode != 0: raise SystemExit(end("ERROR", "ffprobe falló (rc=%d): %s" % (r.returncode, r.stderr.strip()[:200]), 2))
    try:
        j = json.loads(r.stdout); n, d = (int(x) for x in j["streams"][0]["r_frame_rate"].split("/")); return n / d, float(j["format"]["duration"])
    except (ValueError, KeyError, IndexError, ZeroDivisionError): raise SystemExit(end("ERROR", "ffprobe no devolvió fps/duración legibles", 2))

def pts(v):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time,best_effort_timestamp_time", "-of", "csv=p=0", v])
    if r.returncode != 0: raise SystemExit(end("ERROR", "ffprobe (PTS) falló (rc=%d): %s" % (r.returncode, r.stderr.strip()[:200]), 2))
    out = []
    for ln in r.stdout.split():
        for x in ln.split(","):
            if x not in ("", "N/A"):
                try: out.append(float(x))
                except ValueError: pass
                break
    return out

def grids(v):
    """Una malla gris W×H (promedio de área) por fotograma, sin duplicar ni soltar fotogramas (passthrough)."""
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-an", "-vf", "scale=%d:%d:flags=area,format=gray" % (W, H), "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    if p.returncode != 0: raise SystemExit(end("ERROR", "ffmpeg falló al decodificar (rc=%d): %s" % (p.returncode, p.stderr.decode(errors="replace").strip()[:200]), 2))
    b = p.stdout
    if len(b) % N or len(b) < 3 * N: raise SystemExit(end("NO COMPROBADO", "ffmpeg devolvió %d bytes: menos de 3 fotogramas completos o tamaño inesperado" % len(b), 3))
    return [b[i:i + N] for i in range(0, len(b), N)]

def ad(a, b): return [abs(x - y) for x, y in zip(a, b)]

def region(idx):
    cs = [i % W for i in idx]; rs = [i // W for i in idx]
    return "x %d–%d %%, y %d–%d %%" % (min(cs) * 100 // W, (max(cs) + 1) * 100 // W, min(rs) * 100 // H, (max(rs) + 1) * 100 // H)

def main():
    a = argparse.ArgumentParser(); a.add_argument("v"); a.add_argument("--fps", type=float); a.add_argument("--audio"); a.add_argument("--tol", type=float, default=0.05)
    a.add_argument("--sens", type=float, default=1.0, help="<1 más sensible, >1 menos"); a.add_argument("--max-report", type=int, default=8)
    g = a.parse_args(); alerts = []
    fps0, dur = probe(g.v); fps = g.fps or fps0; dt = 1 / fps
    ts = pts(g.v)
    if len(ts) < 3: return end("NO COMPROBADO", "menos de 3 fotogramas con PTS legible: no se puede analizar", 3)
    bad = [(ts[i], ts[i + 1] - ts[i]) for i in range(len(ts) - 1) if abs(ts[i + 1] - ts[i] - dt) > dt * 0.25]
    if bad: alerts.append("PTS irregular en %d fotograma(s) (huecos/duplicados/FPS variable); primeros: %s" % (len(bad), ", ".join("%.3fs (Δ%.1f ms)" % (t, x * 1000) for t, x in bad[:g.max_report])))
    fr = grids(g.v)
    if len(fr) != len(ts): alerts.append("el decodificador entregó %d fotogramas y ffprobe %d PTS (¿fotogramas descartados o duplicados al decodificar?)" % (len(fr), len(ts)))
    T = 24 * g.sens; glitches, dups, moving = [], [], []
    d = [ad(fr[i], fr[i + 1]) for i in range(len(fr) - 1)]; mean = [sum(x) / N for x in d]             # d[i]: cambio de i a i+1
    for i in range(1, len(fr) - 1):
        a_, b_ = d[i - 1], d[i]; c_ = ad(fr[i - 1], fr[i + 1])
        idx = [k for k in range(N) if a_[k] > T and b_[k] > T and c_[k] < T / 3]                   # cambia y vuelve
        if len(idx) >= max(6, N * 0.03): glitches.append((i, idx))
    ctx = 5
    for i, m in enumerate(mean):
        if m < 0.05 and max(d[i]) < 1.5:
            lo, hi = max(0, i - ctx), min(len(mean), i + ctx + 1); neigh = [mean[j] for j in range(lo, hi) if j != i]
            if neigh and sorted(neigh)[len(neigh) // 2] > 0.6: dups.append(i + 1)                     # fotograma i+1 repetido con movimiento alrededor
    for i, idx in glitches[:g.max_report]:
        pc = len(idx) * 100 // N; tipo = "parpadeo global" if pc > 60 else "anomalía espacial/fragmentación"
        alerts.append("%s en fotograma %d (%.2f s): %d %% de la imagen cambia y vuelve (%s) → revisar visualmente" % (tipo, i, ts[i] if i < len(ts) else i * dt, pc, region(idx)))
    if len(glitches) > g.max_report: alerts.append("… y %d anomalías transitorias más" % (len(glitches) - g.max_report))
    if dups:
        frac = len(dups) / len(fr)
        alerts.append("%d fotograma(s) duplicado(s) con movimiento alrededor%s; primeros: %s" % (len(dups), " (%.0f %% de los fotogramas: ¿duplicación periódica por conversión de fps?)" % (frac * 100) if frac > 0.2 else "", ", ".join("%.2fs" % (ts[i] if i < len(ts) else i * dt) for i in dups[:g.max_report])))
    print("MEDIDO         fotogramas=%d (PTS=%d) fps_nominal=%g duración_video=%.3fs malla=%dx%d" % (len(fr), len(ts), fps, dur, W, H))
    if g.audio:
        r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", g.audio])
        try:
            if r.returncode != 0: raise ValueError
            ad_ = float(r.stdout.strip()); print("MEDIDO         duración_MP3=%.3fs diferencia=%+.3fs" % (ad_, dur - ad_))
            if abs(dur - ad_) > max(g.tol, dt): alerts.append("duración del video difiere del MP3 en %+.3fs (tolerancia %.3fs)" % (dur - ad_, max(g.tol, dt)))
        except ValueError: return end("ERROR", "ffprobe no pudo leer la duración de %s" % g.audio, 2)
    nc = []
    if len(fr) < 2 * ctx + 3: nc.append("clip muy corto (%d fotogramas): la detección de duplicados con movimiento necesita contexto" % len(fr))
    for x in nc: print("NO COMPROBADO  " + x)
    if alerts: print("\n".join("ALERTA         " + x for x in alerts)); return 1
    if nc: return 3
    print("OK             sin alertas automáticas. Limitaciones: umbrales heurísticos; no ve artefactos de compresión sutiles ni errores dentro del contenido. La revisión visual de cortes y empalmes sigue siendo necesaria.")
    return 0
sys.exit(main())
