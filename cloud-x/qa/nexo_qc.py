#!/usr/bin/env python3
"""Control de calidad ligero de Archivo Nexo (solo ffprobe/ffmpeg + mp_lint opcional). Orienta la revisión creativa; NO impone cortes.
uso: python3 cloud-x/qa/nexo_qc.py video.mp4 [short|documentary] [--lint]
Separa lo MEDIDO de lo NO COMPROBADO. Salida de código: 1 solo si falla el formato o hay audio saturado/faltante."""
import json, re, subprocess, sys, os
PROF = {"short": (1080, 1920), "documentary": (1920, 1080)}
def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; v = a[0]; prof = a[1] if len(a) > 1 else "short"; W, H = PROF[prof]; bad = 0; alerts = []
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v]).stdout)
    vs = next(s for s in pr["streams"] if s["codec_type"] == "video"); au = next((s for s in pr["streams"] if s["codec_type"] == "audio"), None); dur = float(pr["format"]["duration"])
    fps = eval(vs["r_frame_rate"]); head = open(v, "rb").read(400000); fast = 0 <= head.find(b"moov") < head.find(b"mdat")
    print(f"MEDIDO  formato: {vs['width']}x{vs['height']} {fps:.0f} fps {vs['codec_name']} {vs['pix_fmt']} · audio {au['codec_name'] if au else 'AUSENTE'} · {dur:.2f} s · faststart {'sí' if fast else 'NO'}")
    for ok, msg in [((vs["width"], vs["height"]) == (W, H), f"resolución distinta de {W}x{H} ({prof})"), (vs["codec_name"] == "h264", "video no H.264"), (au is not None and au["codec_name"] == "aac", "audio AAC ausente"), (fast, "sin faststart"), (vs["pix_fmt"] == "yuv420p", "pix_fmt no yuv420p")]:
        if not ok: alerts.append("FORMATO: " + msg); bad = 1
    r = run(["ffmpeg", "-hide_banner", "-i", v, "-vf", "blackdetect=d=0.3:pix_th=0.10,freezedetect=n=-60dB:d=2.5", "-an", "-f", "null", "-"]).stderr
    blk = [(float(s), float(e)) for s, e in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r)]
    frz = [(float(s), float(d)) for s, d in zip(re.findall(r"freeze_start: ([\d.]+)", r), re.findall(r"freeze_duration: ([\d.]+)", r))]
    print(f"MEDIDO  negros ≥0,3 s: {len(blk)} {[(round(s,1), round(e,1)) for s,e in blk][:6]} · planos congelados ≥2,5 s: {len(frz)} {[(round(s,1), round(d,1)) for s,d in frz][:6]}")
    for s, e in blk: alerts.append(f"NEGRO {s:.1f}–{e:.1f} s (¿involuntario?)")
    for s, d in frz: alerts.append(f"CONGELADO {s:.1f} s durante {d:.1f} s (¿sin acción significativa?)")
    r = run(["ffmpeg", "-hide_banner", "-i", v, "-vf", "select='gt(scene,0.35)',showinfo", "-an", "-f", "null", "-"]).stderr
    cuts = [0.0] + [float(t) for t in re.findall(r"pts_time:([\d.]+)", r)] + [dur]; gaps = [b - a_ for a_, b in zip(cuts, cuts[1:])]
    print(f"MEDIDO  cortes detectados: {len(cuts)-2} · plano medio {sum(gaps)/len(gaps):.1f} s · más largo {max(gaps):.1f} s (en animación continua los cortes no aplican)")
    lim = 8 if prof == "short" else 20
    if max(gaps) > lim: alerts.append(f"RITMO: tramo de {max(gaps):.1f} s sin corte detectable (>{lim} s): revisar que ocurra una acción nueva")
    if au:
        e = run(["ffmpeg", "-hide_banner", "-i", v, "-af", "ebur128=peak=true,silencedetect=n=-50dB:d=2", "-vn", "-f", "null", "-"]).stderr
        I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); P = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1]); lra = float(re.findall(r"LRA:\s+([\d.]+) LU", e)[-1]); sil = re.findall(r"silence_start: ([\d.]+)", e)
        print(f"MEDIDO  audio: {I:.1f} LUFS integrado · pico {P:.1f} dBFS · LRA {lra:.1f} LU · silencios ≥2 s: {len(sil)}")
        if P > -0.5: alerts.append(f"AUDIO: pico {P:.1f} dBFS (saturación)"); bad = 1
        if abs(I + 14) > 1.0: alerts.append(f"AUDIO: {I:.1f} LUFS (objetivo −14 ±1; la prueba industrial aprobada es una excepción histórica)")
        for s in sil[:3]: alerts.append(f"SILENCIO largo desde {float(s):.1f} s (¿intencional?)")
    if "--lint" in sys.argv:
        l = run(["bash", os.path.join(os.path.dirname(os.path.abspath(__file__)), "mp_lint.sh"), v, "proof-clip" if dur < 20 else "explainer"]).stdout.strip().splitlines()
        print("MEDIDO  mp lint: " + (l[-1] if l else "sin salida")); alerts += ["LINT " + x.split()[0] + " " + x.split()[2] for x in l if " FAIL " in x][:6]
    print("\n".join("ALERTA  " + x for x in alerts) if alerts else "ALERTA  ninguna")
    man = v + ".shots.json"
    print("MEDIDO  QA TÉCNICO únicamente; NO implica aprobación creativa")
    print("CREATIVO  manifiesto de montaje %s: %s · lint: python3 cloud-x/qa/nexo_creative_lint.py <manifiesto> · revisión visual humana: PENDIENTE (obligatoria)" % (os.path.basename(man), "presente" if os.path.exists(man) else "AUSENTE → ALERTA: montaje sin manifiesto (no pasó por nexo_assemble.py)"))
    rv = v + ".review.json"; ok = False
    try:
        R = json.load(open(rv)); ok = R.get("revisor") == "usuario" and R.get("resultado") == "aprobado" and R.get("fecha") and R.get("capitulos_revisados")
    except Exception: pass
    print("CREATIVO  aprobación: " + ("APROBADO por revisión visual registrada (%s)" % os.path.basename(rv) if ok else "NO APROBADO — falta %s con revisor='usuario', resultado='aprobado', fecha y capitulos_revisados; un MP4 técnicamente válido no está creativamente aprobado" % os.path.basename(rv)))
    if not ok: alerts.append("sin aprobación creativa registrada")
    if not os.path.exists(man): alerts.append("sin manifiesto de montaje (compuerta creativa no ejecutada)")
    print("NO COMPROBADO  textos empalmados/márgenes (usar validate_text del proyecto), sincronía voz–imagen, calidad creativa y variedad real, licencias y hechos (ver skills/nexo/qc.md: revisión perceptual obligatoria)")
    sys.exit(bad)
main()
