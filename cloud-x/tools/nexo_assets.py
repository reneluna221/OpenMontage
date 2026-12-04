#!/usr/bin/env python3
"""Archivo Nexo · recepción de recursos generativos (imágenes/videos que el usuario genera en Google Flow).

No llama a ningún servicio ni pide credenciales: solo lee archivos que el usuario entrega.
  ingest <inbox> --project DIR --profile short|documentary [--prompts FILE]   recibe, mide, registra
  label  --project DIR ID [--status ..] [--identificacion ..] [--beat ..] [--model ..] [--notes ..]
  report --project DIR                                                          cobertura, alertas y continuidad
  doctor [--project DIR]                                                        autocomprobación real (archivos sintéticos)
Estado en DIR/assets/flow/flow_import.json; deriva DIR/artifacts/asset_manifest.json (esquema de OpenMontage),
la sección «Flow» de DIR/REGISTRO_RECURSOS.md y DIR/publish/declaracion_sintetica.md.
"""
from __future__ import annotations

import argparse, csv, datetime as dt, hashlib, json, os, re, shutil, statistics, subprocess, sys, tempfile
from pathlib import Path

IMG = {".png", ".jpg", ".jpeg", ".webp"}
VID = {".mp4", ".mov", ".webm", ".m4v"}
CANVAS = {"short": (1080, 1920), "documentary": (1920, 1080)}
STATUS = ("pendiente_revision", "approved", "retouch", "rejected")
IDENT = ("recreacion", "conceptual", "ilustrativo")  # nunca "evidencia": lo generado no es evidencia
SOURCE = "Google Flow (generado por el usuario con su cuenta)"
LICENSE = "Salida propia del usuario; titularidad y uso comercial según los Términos de Google (no verificados por Nexo). SynthID invisible."


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def probe(p: Path) -> dict:
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)])
    if r.returncode != 0:
        return {}
    d = json.loads(r.stdout)
    v = next((s for s in d.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not v:
        return {}
    num, den = (v.get("avg_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    dur = float(v.get("duration") or d.get("format", {}).get("duration") or 0)
    return {"width": int(v["width"]), "height": int(v["height"]), "codec": v.get("codec_name"), "fps": round(fps, 2),
            "duration": round(dur, 2), "audio": bool(a)}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def raw_frame(p: Path, vf: str, at: float | None) -> bytes:
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{at:.2f}"] if at else []) + ["-i", str(p), "-frames:v", "1", "-vf", vf, "-f", "rawvideo", "-"]
    return subprocess.run(cmd, capture_output=True).stdout


def dhash(p: Path, mid: float | None) -> int | None:
    b = raw_frame(p, "scale=9:8:flags=area,format=gray", mid)
    if len(b) != 72:
        return None
    bits = 0
    for y in range(8):
        for x in range(8):
            bits = (bits << 1) | (b[y * 9 + x] > b[y * 9 + x + 1])
    return bits


def color(p: Path, mid: float | None) -> dict:
    b = raw_frame(p, "scale=1:1:flags=area,format=rgb24", mid)
    if len(b) != 3:
        return {}
    r, g, bl = b
    return {"brillo": round((0.2126 * r + 0.7152 * g + 0.0722 * bl) / 255, 3), "calidez": round((r - bl) / 255, 3)}


def video_alerts(p: Path) -> tuple[list[str], dict]:
    e = run(["ffmpeg", "-hide_banner", "-v", "info", "-i", str(p), "-vf", "blackdetect=d=0.3:pix_th=0.10,freezedetect=n=-60dB:d=1.5", "-an", "-f", "null", "-"]).stderr
    out, info = [], {}
    blk = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)
    frz = list(zip(re.findall(r"freeze_start: ([\d.]+)", e), re.findall(r"freeze_duration: ([\d.]+)", e)))
    info["negros"], info["congelados"] = len(blk), len(frz)
    out += [f"NEGRO {float(s):.1f}–{float(t):.1f} s (¿involuntario?)" for s, t in blk[:3]]
    out += [f"CONGELADO desde {float(s):.1f} s durante {float(d):.1f} s (¿sin movimiento real?)" for s, d in frz[:3]]
    return out, info


def decode_errors(p: Path) -> str:
    return run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "null", "-"]).stderr.strip()[:160]


def contact_sheet(p: Path, out: Path, kind: str, dur: float) -> bool:
    out.parent.mkdir(parents=True, exist_ok=True)
    if kind == "image":
        r = run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-vf", "scale='min(900,iw)':-2", "-frames:v", "1", str(out)])
    else:
        r = run(["ffmpeg", "-v", "error", "-y", "-i", str(p), "-vf", f"fps={6 / max(dur, 0.5):.4f},scale=360:-2,tile=3x2", "-frames:v", "1", str(out)])
    return r.returncode == 0 and out.exists()


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")


def paths(project: Path) -> dict:
    return {"state": project / "assets/flow/flow_import.json", "dir": project / "assets/flow", "review": project / "assets/flow/_review",
            "manifest": project / "artifacts/asset_manifest.json", "registro": project / "REGISTRO_RECURSOS.md",
            "decl": project / "publish/declaracion_sintetica.md"}


def load(project: Path) -> dict:
    s = paths(project)["state"]
    return json.loads(s.read_text(encoding="utf-8")) if s.exists() else {"version": 1, "profile": None, "assets": []}


def save(project: Path, st: dict) -> None:
    s = paths(project)["state"]
    s.parent.mkdir(parents=True, exist_ok=True)
    s.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    sync(project, st)


def norm_beat(b: str | None) -> str | None:
    """Mismo formato que beats.json/Studio 2.0 (`b3`, `r1`): minúsculas y sin ceros a la izquierda."""
    if not b: return None
    b = b.strip().lower()
    m = re.fullmatch(r"([a-z]+)0*(\d+)", b)
    return f"{m.group(1)}{m.group(2)}" if m else b


def infer_beat(stem: str) -> tuple[str | None, str | None]:
    b = re.search(r"(?i)(?:^|[_\-\s])(?:b|beat|esc|escena|sc)[_\-]?(\d{1,3})(?=$|[_\-\s])", stem)
    c = re.search(r"(?i)(?:^|[_\-\s])(?:cap|ch|c)[_\-]?(\d{1,2})(?=[_\-\s])", stem)
    return (f"b{int(b.group(1))}" if b else None, f"C{int(c.group(1)):02d}" if c else None)


def infer_model(stem: str, kind: str) -> str | None:
    s = stem.lower()
    for k, v in (("veo", "Veo"), ("nano", "Nano Banana"), ("banana", "Nano Banana"), ("omni", "Omni"), ("imagen", "Imagen")):
        if k in s:
            return v
    return None


def read_prompts(f: Path | None) -> dict:
    if not f:
        return {}
    rows = {}
    with open(f, encoding="utf-8-sig", newline="") as fh:
        sample = fh.read(2048); fh.seek(0)
        rd = csv.DictReader(fh, dialect=csv.Sniffer().sniff(sample, delimiters=",;\t") if sample else csv.excel)
        for r in rd:
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
            key = r.get("archivo") or r.get("file") or r.get("nombre") or r.get("id") or ""
            if key:
                rows[Path(key).stem.lower()] = r
    return rows


def ingest(a) -> int:
    project, inbox = Path(a.project), Path(a.inbox)
    P = paths(project)
    st = load(project)
    if st["profile"] and st["profile"] != a.profile:
        print(f"AVISO  el proyecto ya usa el perfil {st['profile']}; se mantiene.")
    st["profile"] = st["profile"] or a.profile
    if getattr(a, "rights_confirmed", None): st["rights_confirmed"] = a.rights_confirmed
    prof = st["profile"]
    cw, ch = CANVAS[prof]
    prompts = read_prompts(Path(a.prompts) if a.prompts else None)
    files = sorted(f for f in inbox.rglob("*") if f.is_file() and f.suffix.lower() in IMG | VID)
    if not files:
        print(f"Sin imágenes ni videos en {inbox}"); return 1
    known = {x["sha256"]: x for x in st["assets"]}
    new = 0
    for f in files:
        h = sha256(f)
        if h in known:
            k = known[h]
            if f.name != k["original_name"] and f.name not in [q["name"] for q in k.setdefault("aliases", [])]:
                ab, _ = infer_beat(f.stem)
                k["aliases"].append({"name": f.name, "beat": norm_beat(prompts.get(f.stem.lower(), {}).get("beat")) or ab})
                print(f"CACHÉ   {f.name}: contenido idéntico a {k['id']}; registrado como uso alterno (beat {k['aliases'][-1]['beat'] or '—'})")
            else:
                print(f"CACHÉ   {f.name}: ya recibido como {k['id']} (sin reprocesar)")
            continue
        kind = "image" if f.suffix.lower() in IMG else "video"
        t = probe(f)
        al: list[str] = []
        if not t:
            al.append("ILEGIBLE: ffprobe no reconoce el archivo")
            t = {"width": 0, "height": 0, "fps": 0.0, "duration": 0.0, "audio": False, "codec": None}
        mid = t["duration"] / 2 if kind == "video" else None
        if t["width"]:
            ar, want = t["width"] / t["height"], cw / ch
            if abs(ar - want) / want > 0.02:
                al.append(f"FORMATO: {t['width']}x{t['height']} no es {'9:16' if prof == 'short' else '16:9'} (perfil {prof}); no recortar del otro formato: regenerar en la proporción correcta o usar como inserto compuesto")
            sc = max(cw / t["width"], ch / t["height"])
            if sc > 1.25:
                al.append(f"RESOLUCIÓN: cubrir {cw}x{ch} exige ampliar ×{sc:.2f} (pérdida de nitidez)")
            err = decode_errors(f)
            if err:
                al.append(f"DECODIFICACIÓN: {err}")
        info = {}
        if kind == "video" and t["width"]:
            if t["duration"] < 1.0: al.append(f"DURACIÓN: {t['duration']} s (muy corto)")
            if 0 < t["fps"] < 24: al.append(f"FPS: {t['fps']} (<24)")
            v_al, info = video_alerts(f); al += v_al
            if t["audio"]: al.append("AUDIO: el clip trae audio; se silencia por defecto (manda el MP3 del usuario)")
        if f.stat().st_size < 8 * 1024: al.append("TAMAÑO: <8 KB (¿vacío o corrupto?)")
        sig = dhash(f, mid) if t["width"] else None
        col = color(f, mid) if t["width"] else {}
        stem = f.stem
        row = prompts.get(stem.lower(), {})
        beat, cap = infer_beat(stem)
        beat = norm_beat(row.get("beat")) or beat
        model = row.get("modelo") or row.get("model") or infer_model(stem, kind)
        ident = (row.get("identificacion") or "").lower() or None
        if ident and ident not in IDENT: ident = None
        if not model: al.append("PROCEDENCIA: modelo no declarado (usa el nombre del archivo o --prompts)")
        if not beat: al.append("BEAT: sin beat asignado (nombre sin B## y sin fila en --prompts)")
        if not row.get("prompt"): al.append("PROCEDENCIA: prompt no registrado (anótalo en --prompts o con label --prompt)")
        # duplicados cercanos (en lote y proyecto)
        for o in st["assets"]:
            if sig is not None and o.get("dhash") is not None and bin(sig ^ o["dhash"]).count("1") <= 5:
                al.append(f"DUPLICADO CERCANO con {o['id']} (revisa si es variante útil o repetición)")
        dest = P["dir"] / f.name
        if dest.exists() and sha256(dest) != h:
            dest = P["dir"] / f"{f.stem}__{h[:6]}{f.suffix}"
            al.append(f"NOMBRE: existía otro archivo distinto con ese nombre; guardado como {dest.name}")
        P["dir"].mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest)
        sheet = P["review"] / f"{dest.stem}.jpg"
        has_sheet = contact_sheet(dest, sheet, kind, t["duration"]) if t["width"] else False
        st["assets"].append({"id": dest.stem, "file": f"assets/flow/{dest.name}", "original_name": f.name, "sha256": h, "kind": kind,
                             "source": SOURCE, "imported_at": now(), "beat": beat, "chapter": cap, "model": model, "prompt": row.get("prompt"),
                             "identificacion": ident, "status": "pendiente_revision", "notes": "", "tech": {**t, **info},
                             "dhash": sig, "color": col, "alerts": al, "review_sheet": f"assets/flow/_review/{sheet.name}" if has_sheet else None})
        known[h] = st["assets"][-1]
        new += 1
        print(f"RECIBIDO {dest.name} · {kind} {t['width']}x{t['height']}" + (f" {t['fps']:.0f} fps {t['duration']} s" if kind == "video" else "") + (f" · {len(al)} alerta(s)" if al else " · sin alertas"))
    save(project, st)
    print(f"\n{new} nuevo(s), {len(files) - new} ya conocido(s). Hojas de contacto en {P['review']} (revisión visual pendiente).")
    return 0


def label(a) -> int:
    project = Path(a.project)
    st = load(project)
    x = next((q for q in st["assets"] if q["id"] == a.id), None)
    if not x:
        print(f"No existe el recurso {a.id}"); return 2
    if a.identificacion: x["identificacion"] = a.identificacion
    if a.beat: x["beat"] = norm_beat(a.beat)
    if a.model: x["model"] = a.model
    if a.prompt: x["prompt"] = a.prompt
    if a.notes is not None: x["notes"] = a.notes
    if getattr(a, "rights_confirmed", None): x["rights_confirmed"] = a.rights_confirmed
    if a.status:
        if a.status == "approved" and not x.get("identificacion"):
            print("No se puede aprobar sin --identificacion (recreacion|conceptual|ilustrativo): lo generado nunca se presenta como evidencia."); return 2
        if a.status == "approved" and not x.get("beat"):
            print("No se puede aprobar sin beat asignado (--beat B##)."); return 2
        if a.status == "approved" and not (x.get("rights_confirmed") or st.get("rights_confirmed")):
            print("No se puede aprobar sin derechos confirmados POR EL USUARIO (--rights-confirmed \"<plan de Flow, fecha>\"): Nexo no los verifica."); return 2
        x["status"] = a.status
    x["alerts"] = [al for al in x["alerts"] if not (al.startswith("BEAT:") and x.get("beat")) and not (al.startswith("PROCEDENCIA: modelo") and x.get("model")) and not (al.startswith("PROCEDENCIA: prompt") and x.get("prompt"))]
    save(project, st)
    print(f"OK {x['id']}: estado={x['status']} identificación={x.get('identificacion')} beat={x.get('beat')}")
    return 0


def block(text: str, start: str, end: str, body: str) -> str:
    sec = f"{start}\n{body}\n{end}"
    if start in text and end in text:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda m: sec, text, flags=re.S)
    return (text.rstrip() + "\n\n" if text.strip() else "") + sec + "\n"


def sync(project: Path, st: dict) -> None:
    P = paths(project)
    live = [x for x in st["assets"] if x["status"] != "rejected"]
    # asset_manifest.json (esquema de OpenMontage): solo aprobados; el resto sigue en flow_import.json
    entries = []
    for x in st["assets"]:
        if x["status"] != "approved": continue
        t = x["tech"]
        e = {"id": x["id"], "type": x["kind"], "path": x["file"], "source_tool": "manual_import_google_flow", "scene_id": x.get("beat") or "sin_beat",
             "subtype": "generated", "provider": "google_flow", "license": LICENSE, "resolution": f"{t['width']}x{t['height']}",
             "format": Path(x["file"]).suffix.lstrip("."), "generation_summary": f"{x.get('model') or 'modelo no declarado'}; generado por el usuario en Google Flow; identificación: {x['identificacion']}"}
        if x.get("prompt"): e["prompt"] = x["prompt"]
        if x.get("model"): e["model"] = x["model"]
        if x["kind"] == "video": e["duration_seconds"] = t["duration"]
        entries.append(e)
    m = json.loads(P["manifest"].read_text(encoding="utf-8")) if P["manifest"].exists() else {"version": "1.0", "assets": []}
    m["assets"] = [q for q in m["assets"] if q.get("source_tool") != "manual_import_google_flow"] + entries
    P["manifest"].parent.mkdir(parents=True, exist_ok=True)
    P["manifest"].write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # flow_registry.json (mismo formato que nexo_flow.py; nexo_assemble.py rechaza lo que no esté LISTO)
    rp = project / "flow_registry.json"
    reg = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {"clips": []}
    mine = {x["sha256"] for x in st["assets"]}
    clips = [c for c in reg.get("clips", []) if c.get("sha256") not in mine]
    for x in live:
        t, rights = x["tech"], x.get("rights_confirmed") or st.get("rights_confirmed")
        ok = x["status"] == "approved" and bool(rights)
        clips.append({"file": x["file"], "sha256": x["sha256"], "shot": x.get("beat") or "sin_beat", "prompt": x.get("prompt") or "", "source": "Google Flow",
                      "generated_by": "usuario", "imported": x["imported_at"], "width": t["width"], "height": t["height"], "fps": t["fps"], "duration": t["duration"],
                      "audio": t["audio"], "synthetic": True, "synthid": "invisible (Google)", "label_required": x.get("identificacion") == "recreacion", "internal_cuts": 0,
                      "rights_confirmed": rights or None, "via": "nexo_assets",
                      "status": "LISTO" if ok else "PENDIENTE: requiere aprobación visual y derechos confirmados por el usuario", "warnings": x["alerts"]})
    rp.write_text(json.dumps({"clips": clips}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    # REGISTRO_RECURSOS.md
    rows = ["### Recursos generativos (Google Flow)", "", "| Recurso | Uso (beat) | Autor | Fuente | Fecha | Licencia | Identificación | Estado |", "|---|---|---|---|---|---|---|---|"]
    for x in live:
        rows.append(f"| {x['original_name']} | {x.get('beat') or '—'} | Usuario con Google Flow ({x.get('model') or 'modelo no declarado'}) | {SOURCE} | {x['imported_at']} | {LICENSE} | {x.get('identificacion') or 'sin clasificar'} | {x['status']} |")
    P["registro"].write_text(block(P["registro"].read_text(encoding="utf-8") if P["registro"].exists() else "# Registro de recursos\n", "<!-- flow:start -->", "<!-- flow:end -->", "\n".join(rows)), encoding="utf-8")
    # declaración de contenido sintético
    ap = [x for x in st["assets"] if x["status"] == "approved"]
    body = "### Recursos generativos usados (Google Flow)\n\n" + ("\n".join(f"- {x['original_name']} · beat {x.get('beat')} · {x['identificacion']} · {x.get('model') or 'modelo no declarado'}" for x in ap) if ap else "- (ninguno aprobado todavía)") + "\n\nLas recreaciones se identifican en pantalla de forma discreta; no son material histórico ni evidencia."
    P["decl"].parent.mkdir(parents=True, exist_ok=True)
    P["decl"].write_text(block(P["decl"].read_text(encoding="utf-8") if P["decl"].exists() else "# Declaración de contenido sintético\n", "<!-- flow:start -->", "<!-- flow:end -->", body), encoding="utf-8")


def report(a) -> int:
    st = load(Path(a.project))
    xs = st["assets"]
    if not xs:
        print("Sin recursos recibidos."); return 0
    print(f"Perfil: {st['profile']} · {len(xs)} recurso(s)")
    by = {}
    for x in xs: by.setdefault(x.get("beat") or "sin beat", []).append(x)
    for b in sorted(by):
        print(f"\n{b}")
        for x in by[b]:
            print(f"  {x['status']:<18} {x['original_name']}  [{x['kind']} {x['tech']['width']}x{x['tech']['height']}] ident={x.get('identificacion') or '—'}")
            for q in x.get("aliases", []): print(f"      MISMO CONTENIDO también como {q['name']} (beat {q['beat'] or '—'})")
            for al in x["alerts"]: print(f"      ALERTA {al}")
    # continuidad (orienta; no decide)
    grp = {}
    for x in xs:
        if x["status"] != "rejected" and x.get("color"): grp.setdefault(x.get("chapter") or "todo", []).append(x)
    flagged = []
    for g, items in grp.items():
        if len(items) < 3: continue
        mb = statistics.median(i["color"]["brillo"] for i in items); mw = statistics.median(i["color"]["calidez"] for i in items)
        flagged += [f"{i['original_name']} (grupo {g}): brillo {i['color']['brillo']} vs {mb:.2f}, calidez {i['color']['calidez']} vs {mw:.2f}" for i in items if abs(i["color"]["brillo"] - mb) > 0.25 or abs(i["color"]["calidez"] - mw) > 0.25]
    print("\nCONTINUIDAD (heurística de color; la decisión es de la revisión visual): " + ("sin valores atípicos" if not flagged else ""))
    for f in flagged: print("  posible discontinuidad:", f)
    pend = [x for x in xs if x["status"] == "pendiente_revision"]
    unl = [x for x in xs if x["status"] == "approved" and not x.get("identificacion")]
    print(f"\nPendientes de revisión visual: {len(pend)} · aprobados: {sum(x['status']=='approved' for x in xs)} · retoque: {sum(x['status']=='retouch' for x in xs)} · rechazados: {sum(x['status']=='rejected' for x in xs)}" + (f" · SIN identificación: {len(unl)}" if unl else ""))
    print("NO COMPROBADO  anatomía, texto ilegible, coherencia histórica y correspondencia con la narración (requieren mirar las hojas de contactos); marca de agua visible; derechos comerciales (Términos de Google).")
    return 0


def doctor(a) -> int:
    ok = bad = 0
    def chk(n, cond, extra=""):
        nonlocal ok, bad
        print(("PASS  " if cond else "FAIL  ") + n + (f" — {extra}" if extra and not cond else "")); ok += cond; bad += (not cond)
    chk("ffmpeg y ffprobe disponibles", bool(shutil.which("ffmpeg") and shutil.which("ffprobe")), "instala ffmpeg")
    with tempfile.TemporaryDirectory() as td:
        td = Path(td); inbox = td / "in"; inbox.mkdir()
        v = lambda name, size, dur: run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s={size}:d={dur}:r=24", "-f", "lavfi", "-i", "sine=f=300:d=" + str(dur), "-shortest", "-pix_fmt", "yuv420p", str(inbox / name)])
        v("prueba_B01_veo.mp4", "720x1280", 2); v("prueba_B02_veo.mp4", "1280x720", 2)
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=1080x1920", "-frames:v", "1", str(inbox / "prueba_B03_nano.png")])
        shutil.copy2(inbox / "prueba_B03_nano.png", inbox / "copia_B03_nano.png")
        proj = td / "p"
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ingest(argparse.Namespace(project=str(proj), inbox=str(inbox), profile="short", prompts=None, rights_confirmed=None))
            ingest(argparse.Namespace(project=str(proj), inbox=str(inbox), profile="short", prompts=None, rights_confirmed=None))
        st = load(proj); by = {x["original_name"]: x for x in st["assets"]}
        chk("ingest recibe 3 recursos únicos (la copia idéntica se reutiliza por hash)", rc == 0 and len(st["assets"]) == 3, buf.getvalue()[-200:])
        chk("detecta formato horizontal en perfil SHORT", any(al.startswith("FORMATO") for al in by.get("prueba_B02_veo.mp4", {}).get("alerts", [])))
        chk("infiere beat y modelo desde el nombre", by["prueba_B01_veo.mp4"]["beat"] == "b1" and by["prueba_B01_veo.mp4"]["model"] == "Veo")
        chk("genera hoja de contactos", (proj / by["prueba_B01_veo.mp4"]["review_sheet"]).exists() if by["prueba_B01_veo.mp4"].get("review_sheet") else False)
        with contextlib.redirect_stdout(buf):
            r1 = label(argparse.Namespace(project=str(proj), id="prueba_B01_veo", status="approved", identificacion=None, beat=None, model=None, prompt=None, notes=None, rights_confirmed=None))
            r1b = label(argparse.Namespace(project=str(proj), id="prueba_B01_veo", status="approved", identificacion="recreacion", beat=None, model=None, prompt="p", notes="", rights_confirmed=None))
            r2 = label(argparse.Namespace(project=str(proj), id="prueba_B01_veo", status="approved", identificacion="recreacion", beat=None, model=None, prompt="p", notes="", rights_confirmed="prueba, hoy"))
        chk("no permite aprobar sin identificación ni sin derechos del usuario; con ambos sí", r1 == 2 and r1b == 2 and r2 == 0)
        rg = json.loads((proj / "flow_registry.json").read_text())["clips"]
        chk("flow_registry.json compatible con nexo_assemble (solo el aprobado con derechos = LISTO)", sorted(c["status"][:6] for c in rg) == ["LISTO", "PENDIE", "PENDIE"] and len(rg) == 3, str([c["status"][:6] for c in rg]))
        m = json.loads((proj / "artifacts/asset_manifest.json").read_text())
        chk("asset_manifest.json solo con aprobados", [e["id"] for e in m["assets"]] == ["prueba_B01_veo"])
        try:
            import jsonschema
            jsonschema.validate(m, json.loads((Path(__file__).resolve().parents[2] / "schemas/artifacts/asset_manifest.schema.json").read_text()))
            chk("asset_manifest.json valida contra el esquema de OpenMontage", True)
        except ImportError:
            print("SKIP  jsonschema no instalado (validación de esquema omitida)")
        except Exception as e:
            chk("asset_manifest.json valida contra el esquema de OpenMontage", False, str(e)[:150])
        chk("REGISTRO y declaración sintética generados", "Google Flow" in (proj / "REGISTRO_RECURSOS.md").read_text() and "recreacion" in (proj / "publish/declaracion_sintetica.md").read_text())
    if a.project:
        st = load(Path(a.project))
        pend = sum(x["status"] == "pendiente_revision" for x in st["assets"])
        print(f"INFO  proyecto {a.project}: {len(st['assets'])} recursos, {pend} pendientes de revisión")
    print(f"== {ok} PASS · {bad} FAIL")
    return 0 if bad == 0 else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    i = sp.add_parser("ingest"); i.add_argument("inbox"); i.add_argument("--project", required=True); i.add_argument("--profile", choices=CANVAS, required=True); i.add_argument("--prompts"); i.add_argument("--rights-confirmed")
    l = sp.add_parser("label"); l.add_argument("id"); l.add_argument("--project", required=True); l.add_argument("--status", choices=STATUS); l.add_argument("--identificacion", choices=IDENT)
    l.add_argument("--beat"); l.add_argument("--model"); l.add_argument("--prompt"); l.add_argument("--notes"); l.add_argument("--rights-confirmed")
    r = sp.add_parser("report"); r.add_argument("--project", required=True)
    d = sp.add_parser("doctor"); d.add_argument("--project")
    a = ap.parse_args()
    return {"ingest": ingest, "label": label, "report": report, "doctor": doctor}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
