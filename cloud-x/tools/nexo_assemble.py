#!/usr/bin/env python3
"""Ensamblador de montaje dirigido por la narración (FFmpeg). Convierte una EDL JSON + narration.json en el MP4 del perfil.
La narración del usuario entra SIN procesar (solo ganancia común de masterización); música/ambiente bajan automáticamente bajo la voz (ducking).
Es un ensamblador de apoyo: el runtime aprobado del proyecto (Remotion/HyperFrames/FFmpeg) manda; úsalo cuando el runtime aprobado sea FFmpeg o para ensamblar intermedios.
uso: python3 nexo_assemble.py edl.json [--dry-run] [--waive-auth autorizacion.json]
COMPUERTA (Studio 3.0, creative-gate.md): antes de renderizar ejecuta preflight y lint creativo sobre el montaje REAL medido (hash de cada archivo, tipo detectado por extensión/ffprobe,
motor realmente usado) y escribe <salida>.shots.json. Con alertas o requisitos ausentes sale con error. Excepción SOLO con --waive-auth <json> del USUARIO: {"autorizado_por":"usuario","mensaje_literal":"<texto del usuario>","fecha","alcance":["FOTOS CONSECUTIVAS",...],"motivo"}; solo exime alertas cuyo prefijo esté en "alcance"; nunca exime BEATS, MOTOR NO VERIFICABLE ni SUSTITUCIÓN NO AUTORIZADA. El agente no puede concederse excepciones.
Cada clip del EDL declara además: "type","motion","engine_planned","chapter","transformation" (si aplica); zoom/paneo/transición NO cuentan como transformación.
EDL: {"profile":"documentary|short","fps":30,"narration":"x.mp3","narration_json":"narration.json","output":"out.mp4","lufs":-14,
 "clips":[{"src":"a.mp4","in":0,"beat":"b1" | "start":0.0,"grade":"nexo|none","fit":"cover"}],
 "overlays":[{"src":"t.webm","start":0.0}],
 "beds":[{"src":"musica.wav","gain_db":-18,"duck":true,"fade_in":1.0,"fade_out":1.5}],
 "sfx":[{"src":"clic.wav","at":7.5,"gain_db":-12}], "tail":0.6}"""
import json, sys, subprocess, pathlib, shlex, hashlib, importlib.util
_HERE = pathlib.Path(__file__).resolve().parent
def _load(rel, name):
    sp = importlib.util.spec_from_file_location(name, _HERE / rel); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
IMG = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
PROFILES = {"documentary": (1920, 1080), "short": (1080, 1920)}
GRADE = "eq=saturation=.82:contrast=1.06:brightness=-.03,colorbalance=rs=.03:bs=-.04"
def probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of", "json", p], capture_output=True, text=True)
    d = json.loads(o.stdout); return float(d["format"]["duration"]), any(s["codec_type"] == "video" for s in d["streams"])
def gate(E, clips, total, r, base, path, warns, waive):
    pr = subprocess.run([sys.executable, str(_HERE / "nexo_preflight.py")], capture_output=True, text=True)
    if pr.returncode != 0: sys.exit("BLOQUEO preflight (rc=%d): %s" % (pr.returncode, (pr.stdout + pr.stderr).strip()[-400:]))
    lint = _load("../qa/nexo_creative_lint.py", "nx_lint"); shots = []; miss = []
    for i, c in enumerate(clips):
        end = clips[i + 1]["start"] if i + 1 < len(clips) else total; f = r(c["src"]); ext = pathlib.Path(f).suffix.lower()
        for k in ("type", "motion", "engine_planned"):
            if not c.get(k): miss.append(f"clip {i+1} ({pathlib.Path(f).name}) sin '{k}'")
        typ = c.get("type", "?")
        if ext in IMG and typ not in ("photo", "flow_image"): warns.append(f"clip {i+1}: archivo de imagen declarado como '{typ}' → se mide como photo"); typ = "photo"
        eu = c.get("engine_used")
        if not eu:
            sc = pathlib.Path(f + ".meta.json"); eu = json.loads(sc.read_text()).get("engine") if sc.exists() else None
        if not eu and ext in IMG: eu = "still-image"
        if not eu: warns.append(f"clip {i+1}: motor usado NO VERIFICABLE (sin 'engine_used' ni {pathlib.Path(f).name}.meta.json); no se asume el planificado")
        shots.append(dict(id=f"c{i+1:03d}", t0=c["start"], t1=end, chapter=c.get("chapter", "?"), beat=c.get("beat"), type=typ, motion=c.get("motion", "static"),
            engine_planned=c.get("engine_planned"), engine_used=eu, asset=hashlib.sha256(open(f, "rb").read()).hexdigest()[:16], src=f, transformation=c.get("transformation")))
    man = {"profile": E.get("profile", "documentary"), "beats": E.get("beats") or [], "substitutions": E.get("substitutions", []), "shots": shots}
    pathlib.Path(r(E["output"]) + ".shots.json").parent.mkdir(parents=True, exist_ok=True); pathlib.Path(r(E["output"]) + ".shots.json").write_text(json.dumps(man, ensure_ascii=False, indent=1))
    try: al, m, *_ = lint.analyze(man, None, E.get("reference_chapter"))
    except Exception as e: sys.exit(f"BLOQUEO compuerta creativa: manifiesto inválido: {e}")
    al = miss + al
    NOWAIVE = ("BEATS", "BEAT INCOMPLETO", "PLANOS SIN BEAT", "MOTOR NO", "SUSTITUCIÓN")
    if al:
        for x in al[:25]: print("ALERTA creativa:", x)
        W = None
        if waive:
            try: W = json.load(open(waive))
            except Exception as e: sys.exit(f"BLOQUEO: autorización ilegible: {e}")
            if W.get("autorizado_por") != "usuario" or len(str(W.get("mensaje_literal", ""))) < 20 or not W.get("alcance") or not W.get("motivo") or not W.get("fecha"):
                sys.exit("BLOQUEO: la autorización debe traer autorizado_por='usuario', mensaje_literal (texto del usuario), fecha, alcance y motivo. El agente no puede concederse excepciones.")
        rest = [x for x in al if x.startswith(NOWAIVE) or not (W and any(x.startswith(a) for a in W["alcance"]))]
        if rest: sys.exit(f"BLOQUEO compuerta creativa: {len(rest)} alertas sin exención válida (manifiesto: {r(E['output'])}.shots.json); p. ej. {rest[0]}")
        warns.append("COMPUERTA EXIMIDA por autorización del usuario (%s): %s" % (W["fecha"], W["motivo"])); E["_waived"] = {k: W[k] for k in ("autorizado_por", "mensaje_literal", "fecha", "alcance", "motivo")}
    warns.append("CREATIVO: PENDIENTE de revisión visual humana (el lint no aprueba)")
def main(path, dry):
    E = json.load(open(path)); base = pathlib.Path(path).resolve().parent; r = lambda p: str((base / p).resolve()) if p and not pathlib.Path(p).is_absolute() else p
    W, H = PROFILES[E.get("profile", "documentary")]; fps = E.get("fps", 30); warns = []
    nj = json.load(open(r(E["narration_json"]))) if E.get("narration_json") else None
    beats = {b["id"]: b for b in (nj or {}).get("beats", [])}
    ndur = (nj or {}).get("duration") or (probe(r(E["narration"]))[0] if E.get("narration") else None)
    clips = []
    for c in E["clips"]:
        s = c.get("start"); 
        if "beat" in c and nj:
            if c["beat"] not in beats: sys.exit(f"beat {c['beat']} no está en narration.json (ejecuta nexo_narration.py --beats)")
            s = beats[c["beat"]]["start"] if s is None else s
        clips.append(dict(c, start=float(s)))
    clips.sort(key=lambda c: c["start"]); clips[0]["start"] = 0.0           # el primer plano cubre desde 0
    total = (ndur + E.get("tail", 0.6)) if ndur else E.get("duration")
    if not total: sys.exit("sin narración ni 'duration' en la EDL")
    import math; total = math.ceil(total * fps) / fps          # límite de fotograma
    fr = lambda t: round(t * fps)
    if E.get("flow_registry") and pathlib.Path(r(E["flow_registry"])).exists():      # clips de Google Flow: solo con derechos confirmados
        import hashlib; reg = {c["sha256"]: c for c in json.load(open(r(E["flow_registry"])))["clips"]}
        for c in clips:
            h = hashlib.sha256(open(r(c["src"]), "rb").read()).hexdigest()
            if h in reg and reg[h]["status"] != "LISTO": sys.exit(f"{c['src']}: clip de Flow sin derechos confirmados ({reg[h]['status']})")
            if h in reg: warns.append(f"{pathlib.Path(c['src']).name}: recreación generativa (Flow) → rotular en pantalla")
    gate(E, clips, total, r, base, path, warns, WAIVE)
    ins, fc, labels = [], [], []
    for i, c in enumerate(clips):
        end = clips[i + 1]["start"] if i + 1 < len(clips) else total; need = (fr(end) - fr(c["start"])) / fps
        sd, hasv = probe(r(c["src"])); avail = sd - c.get("in", 0)
        if not hasv: sys.exit(f"{c['src']} no tiene video")
        if need > avail + 0.1: warns.append(f"clip {i+1} ({pathlib.Path(c['src']).name}): fuente corta, faltan {need-avail:.2f} s → se congela el último fotograma (considerar otro plano o ampliar)")
        ins += ["-ss", str(c.get("in", 0)), "-t", str(min(need, avail)), "-i", r(c["src"])]
        g = (GRADE + ",") if c.get("grade", "nexo") == "nexo" else ""
        pad = f",tpad=stop_mode=clone:stop_duration={max(0, need-avail):.3f}" if need > avail + 0.001 else ""
        fc.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},{g}fps={fps},format=yuv420p,setsar=1,setpts=PTS-STARTPTS{pad},trim=0:{need},setpts=PTS-STARTPTS[v{i}]"); labels.append(f"[v{i}]")
    n = len(clips); fc.append("".join(labels) + f"concat=n={n}:v=1:a=0[base]"); last = "base"
    for k, o in enumerate(E.get("overlays", [])):
        ins += ["-c:v", "libvpx-vp9", "-itsoffset", str(o["start"]), "-i", r(o["src"])]; idx = len(ins and [x for x in ins if x == "-i"]) - 1
        fc.append(f"[{idx}:v]format=yuva420p[o{k}];[{last}][o{k}]overlay=format=auto:eof_action=pass[ov{k}]"); last = f"ov{k}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    ai = len([x for x in ins if x == "-i"]); mix = []
    def add_in(p): 
        nonlocal ai; ins.extend(["-i", r(p)]); ai += 1; return ai - 1
    voice = None
    if E.get("narration"): vi = add_in(E["narration"]); fc.append(f"[{vi}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={total},asplit={1+len(E.get('beds', []))}[voice]" + "".join(f"[vkey{k}]" for k in range(len(E.get('beds', []))))); voice = True; mix.append("[voice]")
    for k, b in enumerate(E.get("beds", [])):
        bi = add_in(b["src"]); f = f"[{bi}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total},volume={b.get('gain_db',-18)}dB"
        if b.get("fade_in"): f += f",afade=t=in:d={b['fade_in']}"
        if b.get("fade_out"): f += f",afade=t=out:st={total-b['fade_out']:.3f}:d={b['fade_out']}"
        if b.get("duck", True) and voice: fc.append(f + f"[bd{k}raw];[bd{k}raw][vkey{k}]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=450[bd{k}]")
        else: fc.append(f + f"[bd{k}]")
        mix.append(f"[bd{k}]")
    for k, s in enumerate(E.get("sfx", [])):
        si = add_in(s["src"]); fc.append(f"[{si}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(s['at']*1000)}|{int(s['at']*1000)},volume={s.get('gain_db',-12)}dB[sx{k}]"); mix.append(f"[sx{k}]")
    if not mix: sys.exit("sin audio: añade narration o beds")
    for k, b in enumerate(E.get("beds", [])):          # copias de la voz sin usar (fondo sin ducking) → descartar
        if voice and not b.get("duck", True): fc.append(f"[vkey{k}]anullsink")
    fc.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,loudnorm=I={E.get('lufs',-14)}:TP=-1.5:LRA=9,atrim=0:{total},aresample=48000[aout]")
    out = r(E["output"]); pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{total:.3f}", "-r", str(fps), "-c:v", "libx264", "-crf", str(E.get("crf", 18)), "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    rep = {"output": out, "profile": E.get("profile", "documentary"), "duration": round(total, 3), "clips": [{"src": c["src"], "start": c["start"], "beat": c.get("beat")} for c in clips], "warnings": warns, "creative_gate": {"waived": E.get("_waived"), "manifest": out + ".shots.json", "visual_review": "PENDIENTE", "creative_approval": "NO APROBADO (requiere revisión visual registrada en <mp4>.review.json)"},
           "voice_policy": "narración sin procesar; solo ganancia común de masterización (loudnorm sobre la mezcla)", "narration_sha256": (nj or {}).get("sha256")}
    pathlib.Path(out + ".json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    if dry: print(shlex.join(cmd)); return
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode: sys.exit("ffmpeg falló:\n" + p.stderr[-1500:])
    print(f"→ {out} ({total:.2f} s, {n} planos)"); [print("AVISO:", w) for w in warns]
WAIVE = sys.argv[sys.argv.index("--waive-auth") + 1] if "--waive-auth" in sys.argv else None
if __name__ == "__main__": main(sys.argv[1], "--dry-run" in sys.argv)
