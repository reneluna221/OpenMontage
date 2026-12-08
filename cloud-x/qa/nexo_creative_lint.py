#!/usr/bin/env python3
"""Lint creativo ESTRUCTURAL de Archivo Nexo (Studio 3.0). Lee el manifiesto de montaje (edl.json), NO el video.
NUNCA aprueba creativamente: solo detecta síntomas objetivos. La revisión visual (creative-gate.md §3) queda siempre PENDIENTE.
uso: python3 cloud-x/qa/nexo_creative_lint.py edl.json [--profile short|documentary] [--reference <capitulo>] [--json]
edl.json = {"profile":"documentary","beats":[{"id","kind","engine_planned"}],"substitutions":[{"shot","from","to","decision_log_id"}],
 "shots":[{"id","t0","t1","chapter","beat","type":"footage|photo|flow_image|flow_clip|animation|graphic|document|3d",
   "motion":"static|zoom_pan|mechanism|transform","engine_planned","engine_used","asset","transformation":"qué cambia visiblemente y qué explica"}]}
Reglas (umbrales editables en LIM): fotos consecutivas · % tiempo de foto/zoom · reutilización de assets · motor declarado y sustituciones sin registro ·
segmentos sin transformación DECLARADA (zoom/paneo y diferencia de fotogramas NO cuentan como transformación) · paridad entre capítulos.
Salida rc: 0 sin alertas · 1 alertas · 2 error de datos."""
import json, sys, argparse, collections
PHOTO = {"photo", "flow_image"}
LIM = {"documentary": dict(max_run=2, max_photo_share=0.25, max_asset_use=2, max_gap=8.0, parity=0.7, min_transform_per_min=3),
       "short": dict(max_run=1, max_photo_share=0.15, max_asset_use=1, max_gap=4.0, parity=0.7, min_transform_per_min=10)}
def transform(s):  # única definición de «transformación»: declarada, de tipo mecanismo/transformación, con texto y NO zoom/paneo
    return s.get("motion") in ("mechanism", "transform") and len((s.get("transformation") or "").strip()) >= 12 and s.get("type") not in PHOTO
def analyze(d, prof=None, reference=None):
    S = sorted(d["shots"], key=lambda s: s["t0"]); prof = prof or d.get("profile", "documentary"); L = LIM[prof]; al = []; m = {}
    tot = S[-1]["t1"] - S[0]["t0"]; dur = lambda s: s["t1"] - s["t0"]
    # 1 fotos consecutivas
    run = []; 
    for s in S + [None]:
        if s and s["type"] in PHOTO: run.append(s); continue
        if len(run) > L["max_run"]: al.append("FOTOS CONSECUTIVAS: %d seguidas desde %.1fs (%s…) [máx %d]" % (len(run), run[0]["t0"], run[0]["id"], L["max_run"]))
        run = []
    # 2 proporción foto / zoom-pan
    ph = sum(dur(s) for s in S if s["type"] in PHOTO); zp = sum(dur(s) for s in S if s.get("motion") == "zoom_pan")
    m["foto_%"] = round(100 * ph / tot, 1); m["zoom_pan_%"] = round(100 * zp / tot, 1)
    if ph / tot > L["max_photo_share"]: al.append("FOTO %.0f%% del tiempo [máx %.0f%%]" % (100 * ph / tot, 100 * L["max_photo_share"]))
    if zp / tot > L["max_photo_share"]: al.append("ZOOM/PANEO %.0f%% del tiempo [máx %.0f%%]" % (100 * zp / tot, 100 * L["max_photo_share"]))
    # 3 reutilización
    use = collections.Counter((s.get("chapter"), s.get("asset")) for s in S if s.get("asset"))
    for (c, x), n in use.items():
        if n > L["max_asset_use"]: al.append("REPETICIÓN: %s usado %d veces en %s [máx %d]" % (x, n, c, L["max_asset_use"]))
    # 4 motores declarados y sustituciones
    for b in d.get("beats", []):
        if not b.get("kind") or not b.get("engine_planned"): al.append("BEAT %s sin kind/engine_planned declarado" % b.get("id"))
    subs = {x.get("shot") for x in d.get("substitutions", []) if x.get("decision_log_id")}
    noep = [s["id"] for s in S if not s.get("engine_planned")]
    if noep: al.append("MOTOR NO DECLARADO: %d de %d planos sin engine_planned (p. ej. %s)" % (len(noep), len(S), ", ".join(noep[:3])))
    for s in S:
        ep, eu = s.get("engine_planned"), s.get("engine_used")
        if not ep: continue
        if eu and ep != eu and s["id"] not in subs: al.append("SUSTITUCIÓN NO AUTORIZADA %s: %s → %s (sin decision_log)" % (s["id"], ep, eu))
    al = al[:60]
    # 5 huecos sin transformación declarada (zoom/paneo no cuenta)
    last = S[0]["t0"]; gaps = []
    for s in S:
        if transform(s):
            if s["t0"] - last > L["max_gap"]: gaps.append((last, s["t0"]))
            last = s["t1"]
    if S[-1]["t1"] - last > L["max_gap"]: gaps.append((last, S[-1]["t1"]))
    m["transformaciones/min"] = round(60 * sum(transform(s) for s in S) / tot, 1); m["segundos_sin_transformacion_%"] = round(100 * sum(g[1] - g[0] for g in gaps) / tot, 1)
    if gaps: al.append("SIN TRANSFORMACIÓN DECLARADA: %d tramos > %.0fs (peor %.0fs desde %.1fs) [zoom y diferencia de fotogramas no cuentan]" % (len(gaps), L["max_gap"], max(g[1] - g[0] for g in gaps), max(gaps, key=lambda g: g[1] - g[0])[0]))
    # 6 paridad por capítulo
    ch = collections.defaultdict(list)
    for s in S: ch[s.get("chapter", "?")].append(s)
    dens = {c: 60 * sum(transform(s) for s in v) / max(1e-9, sum(dur(s) for s in v)) for c, v in ch.items()}; m["densidad_por_capitulo"] = {c: round(x, 1) for c, x in dens.items()}
    ref = dens.get(reference) if reference else max(dens.values())
    for c, x in dens.items():
        if ref and x < L["parity"] * ref: al.append("PARIDAD: capítulo %s tiene %.1f transf./min frente a %.1f de referencia (<%.0f%%)" % (c, x, ref, 100 * L["parity"]))
    return al, m, prof, len(S), tot
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("edl"); ap.add_argument("--profile"); ap.add_argument("--reference"); ap.add_argument("--json", action="store_true"); a = ap.parse_args()
    try: d = json.load(open(a.edl)); al, m, prof, nS, tot = analyze(d, a.profile, a.reference)
    except Exception as e: print("ERROR  manifiesto ilegible o incompleto: %s" % e); return 2
    if a.json: print(json.dumps({"alertas": al, "metricas": m}, ensure_ascii=False, indent=1))
    else:
        print("== AUTOMÁTICO (estructural, perfil %s, %d planos, %.0fs)" % (prof, nS, tot))
        for k, v in m.items(): print("MEDIDO   %s = %s" % (k, v))
        for x in al: print("ALERTA   " + x)
        print("%s" % ("ALERTA   %d alertas" % len(al) if al else "OK       sin alertas estructurales"))
        print("== CREATIVO: PENDIENTE DE REVISIÓN VISUAL HUMANA (correspondencia semántica, dirección de arte, si la animación explica, paridad con la referencia). Este script no lo aprueba.")
    return 1 if al else 0
if __name__ == "__main__": sys.exit(main())
