#!/usr/bin/env python3
"""Control de fotogramas fragmentados / parpadeos (Studio 3.0, incidente MH370). Orienta la revisión visual; no la sustituye.
uso: nexo_frames.py video.mp4 [--fps 30] [--audio narracion.mp3] [--flash 40] [--tol 0.05]
Mide: (1) continuidad de PTS (huecos, duplicados, FPS variable) (2) saltos bruscos de luminancia entre fotogramas consecutivos que vuelven enseguida (flash/parpadeo) (3) duración de video vs. MP3. Salida 0 = sin alertas."""
import argparse, json, re, subprocess, sys
def run(c): return subprocess.run(c, capture_output=True, text=True)
def main():
    a = argparse.ArgumentParser(); a.add_argument("v"); a.add_argument("--fps", type=float); a.add_argument("--audio"); a.add_argument("--flash", type=float, default=40.0, help="salto de luma (0-255) que cuenta como flash"); a.add_argument("--tol", type=float, default=0.05, help="tolerancia de duración, s")
    g = a.parse_args(); alerts = []
    p = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate,r_frame_rate,nb_frames", "-show_entries", "format=duration", "-of", "json", g.v]).stdout)
    n, d = (int(x) for x in p["streams"][0]["r_frame_rate"].split("/")); fps = g.fps or n / d; dur = float(p["format"]["duration"])
    fr = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time,pkt_pts_time,best_effort_timestamp_time", "-of", "csv=p=0", g.v]).stdout.split()
    ts = []
    for l in fr:
        for x in l.split(","):
            if x not in ("", "N/A"): ts.append(float(x)); break
    dt = 1 / fps; bad = [(ts[i], ts[i + 1] - ts[i]) for i in range(len(ts) - 1) if abs(ts[i + 1] - ts[i] - dt) > dt * 0.25]
    if bad: alerts.append(f"PTS irregular en {len(bad)} fotograma(s); primeros: " + ", ".join(f"{t:.3f}s (Δ{x*1000:.1f} ms)" for t, x in bad[:6]))
    sig = run(["ffmpeg", "-hide_banner", "-nostats", "-i", g.v, "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-an", "-f", "null", "-"]).stdout
    y = [float(x) for x in re.findall(r"YAVG=([\d.]+)", sig)]; flashes = []
    for i in range(1, len(y) - 1):
        if abs(y[i] - y[i - 1]) > g.flash and abs(y[i + 1] - y[i]) > g.flash and abs(y[i + 1] - y[i - 1]) < g.flash / 2: flashes.append(i / fps)
    if flashes: alerts.append(f"posibles flashes/parpadeos de 1 fotograma en: " + ", ".join(f"{t:.2f}s" for t in flashes[:8]) + " → revisar visualmente")
    out = [f"MEDIDO  fotogramas={len(ts)} fps_nominal={fps:g} duración_video={dur:.3f}s"]
    if g.audio:
        ad = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", g.audio]).stdout); out.append(f"MEDIDO  duración_MP3={ad:.3f}s diferencia={dur-ad:+.3f}s")
        if abs(dur - ad) > max(g.tol, dt): alerts.append(f"duración del video difiere del MP3 en {dur-ad:+.3f}s (tolerancia {max(g.tol, dt):.3f}s)")
    print("\n".join(out)); print("\n".join("ALERTA  " + x for x in alerts) if alerts else "OK      sin alertas automáticas (la revisión visual de cortes y empalmes sigue siendo necesaria)")
    return 1 if alerts else 0
sys.exit(main())
