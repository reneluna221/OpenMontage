#!/usr/bin/env python3
"""Traspaso con Google Flow (web, Veo). El USUARIO genera los clips con sus créditos; esta herramienta no llama a Flow ni consume créditos.
  pack    beats.json --profile short|documentary [--style "texto"] --out flow_pack.md   → paquete de prompts por beat (esqueleto para que el agente lo afine)
  import  clip.mp4 --shot b3 --prompt "..." [--registry flow_registry.json] [--rights-confirmed "plan, fecha"]  → valida y registra (hash, resolución, cortes internos)
  status  --registry flow_registry.json                                                        → qué clips pueden entrar al montaje
Reglas: todo clip de Flow es RECREACIÓN GENERATIVA (rotular; SynthID invisible de Google); sin --rights-confirmed el clip queda PENDIENTE y nexo_assemble lo rechaza."""
import argparse, json, subprocess, hashlib, pathlib, sys, datetime
PROF = {"short": (1080, 1920, "9:16"), "documentary": (1920, 1080, "16:9")}
STYLE = ("Archivo Nexo look: cinematic investigative documentary, charcoal-black shadows, warm cream highlights, restrained red accent, "
         "controlled dramatic low-key lighting, subtle film grain, slow deliberate camera, grounded realism")
NEG = "no on-screen text, no logos or brands, no real identifiable people, no deformed hands or anatomy, no object intersections, no rapid zooms, no stock-footage look"
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def probe(p):
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate,duration", "-of", "json", p], capture_output=True, text=True).stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video"); n, dd = map(int, v["r_frame_rate"].split("/"))
    return dict(width=v["width"], height=v["height"], fps=round(n / dd, 2), duration=float(v.get("duration") or 0), audio=any(s["codec_type"] == "audio" for s in d["streams"]))
def pack(a):
    W, H, ar = PROF[a.profile]; beats = json.load(open(a.beats)); beats = beats.get("beats", beats) if isinstance(beats, dict) else beats; sel = [b for b in beats if b.get("tool") == "flow" or b.get("kind") == "recreation" or b.get("flow")]
    L = [f"# Paquete Google Flow · {a.profile} ({ar})", "", f"**Estilo base (repetir en cada prompt):** {a.style or STYLE}", f"**Negativos:** {NEG}", "",
         "Ajustes sugeridos en Flow (verifica en tu interfaz, pueden cambiar): relación de aspecto " + ar + "; clips de 4–8 s; genera 2 variantes por plano y elige; descarga el MP4 de mayor calidad disponible.",
         f"Nombre de archivo al devolverlos: `flow_<shot>_v<N>.mp4`. Después: `python3 cloud-x/tools/nexo_flow.py import <clip> --shot <shot> --prompt \"…\" --rights-confirmed \"<tu plan, fecha>\"`.", "",
         "> Estos clips son **recreaciones generativas**: no sustituyen evidencia, se rotulan, y llevan SynthID invisible. Confirma en los términos de tu plan que el uso comercial está permitido antes de montarlos.", ""]
    if not sel: L.append("_Ningún beat requiere Flow (usa `tool: flow`, `kind: recreation` o `flow: true` en beats.json)._")
    for b in sel:
        dur = f"{b['end']-b['start']:.1f} s" if "start" in b and "end" in b else "según narración"
        L += [f"## {b.get('id')} · {dur}", f"- **Narración:** {b.get('text','')}", f"- **Acción visible (verbos):** {b.get('action','—')}", f"- **Emoción:** {b.get('emotion','—')}",
              f"- **Prompt (EN, afinar):** `{b.get('action','[SUBJECT + ACTION]')}. Camera: [slow push-in | static | handheld-subtle]. Light: [low-key, single motivated source]. Mood: {b.get('emotion','[mood]')}. {a.style or STYLE}. {NEG}.`",
              "- **Continuidad:** mismo vestuario/lugar/hora que el plano anterior; si Flow permite imagen de referencia, usa el fotograma previo.",
              f"- **Guardar como:** `flow_{b.get('id')}_v1.mp4`", ""]
    pathlib.Path(a.out).write_text("\n".join(L)); print(f"{len(sel)} planos → {a.out}")
def load(p): return json.load(open(p)) if pathlib.Path(p).exists() else {"clips": []}
def imp(a):
    W, H, ar = PROF[a.profile]; m = probe(a.clip); warn = []
    if (m["width"] > m["height"]) != (W > H): warn.append(f"orientación {m['width']}x{m['height']} no coincide con el perfil {a.profile}")
    if min(m["width"], m["height"]) < min(W, H): warn.append(f"resolución {m['width']}x{m['height']} < {W}x{H}: se escalará (lanczos); usar como acento, no como plano largo")
    cuts = 0
    try:
        from scenedetect import detect, ContentDetector; cuts = len(detect(a.clip, ContentDetector(threshold=27, min_scene_len=8))) - 1
        if cuts > 0: warn.append(f"{cuts} corte(s) interno(s): el clip no es un plano único; recortar en el inicio/fin del plano útil")
    except ImportError: warn.append("PySceneDetect no instalado: cortes internos no comprobados")
    if m["audio"]: warn.append("el clip trae audio: se descarta (la voz es el MP3 del usuario; el diseño sonoro es propio)")
    reg = load(a.registry); h = sha(a.clip)
    ok = bool(a.rights_confirmed)
    e = dict(file=a.clip, sha256=h, shot=a.shot, prompt=a.prompt, source="Google Flow (Veo)", generated_by="usuario", imported=datetime.date.today().isoformat(), **m,
             synthetic=True, synthid="invisible (Google)", label_required=True, internal_cuts=cuts,
             rights_confirmed=a.rights_confirmed or None, status="LISTO" if ok else "PENDIENTE: el usuario debe confirmar derechos de uso comercial (--rights-confirmed)", warnings=warn)
    reg["clips"] = [c for c in reg["clips"] if c["sha256"] != h] + [e]; pathlib.Path(a.registry).write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    print(f"{pathlib.Path(a.clip).name}: {m['width']}x{m['height']} {m['fps']} fps {m['duration']:.1f}s · {e['status']}"); [print("  AVISO:", w) for w in warn]
def status(a):
    for c in load(a.registry)["clips"]: print(f"{c['shot']:>6}  {c['status'][:40]:40}  {pathlib.Path(c['file']).name}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("pack"); p.add_argument("beats"); p.add_argument("--profile", default="documentary", choices=PROF); p.add_argument("--style"); p.add_argument("--out", default="flow_pack.md")
    i = sp.add_parser("import"); i.add_argument("clip"); i.add_argument("--shot", required=True); i.add_argument("--prompt", required=True); i.add_argument("--profile", default="documentary", choices=PROF)
    i.add_argument("--registry", default="flow_registry.json"); i.add_argument("--rights-confirmed")
    s = sp.add_parser("status"); s.add_argument("--registry", default="flow_registry.json")
    a = ap.parse_args(); {"pack": pack, "import": imp, "status": status}[a.cmd](a)
