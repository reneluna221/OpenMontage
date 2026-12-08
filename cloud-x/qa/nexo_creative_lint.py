#!/usr/bin/env python3
"""Lint creativo ESTRUCTURAL de Archivo Nexo (Studio 3.0). Lee el manifiesto de montaje (edl/.shots.json), NO el video.
Controles PREVENTIVOS: no sustituyen el criterio artístico ni piden cortes para cumplir una métrica. NUNCA aprueba creativamente (revisión visual humana siempre pendiente).
uso: python3 cloud-x/qa/nexo_creative_lint.py manifiesto.json [--profile short|documentary] [--reference <capitulo>] [--json]
manifiesto = {"profile","beats":[{"id","kind","engine_planned"}],"substitutions":[{"shot","from","to","decision_log_id"}],
 "shots":[{"id","t0","t1","chapter","beat","type":"footage|photo|flow_image|flow_clip|animation|graphic|document|3d","motion":"static|zoom_pan|mechanism|transform",
   "engine_planned","engine_used" (None = no verificable),"asset","transformation":"qué cambia visiblemente y qué explica"}]}
Comprueba, GLOBALMENTE Y POR CAPÍTULO: fotos consecutivas · % foto y zoom/paneo · reutilización de assets · tramos sin transformación DECLARADA (zoom, paneo, transición y
diferencia de fotogramas NO cuentan). Además: beats vacíos/incompletos/sin correspondencia con los planos · motor planificado vs usado (sin evidencia = NO VERIFICABLE, bloquea) · paridad entre capítulos.
rc: 0 sin alertas · 1 alertas · 2 error de datos."""
import json, sys, argparse, collections
PHOTO = {"photo", "flow_image"}
LIM = {"documentary": dict(max_run=2, max_photo_share=0.25, max_asset_use=2, max_gap=8.0, parity=0.7),
       "short": dict(max_run=1, max_photo_share=0.15, max_asset_use=1, max_gap=4.0, parity=0.7)}
def transform(s):  # única definición de «transformación»: declarada, mecanismo/transformación, con texto, y no foto
    return s.get("motion") in ("mechanism", "transform") and len((s.get("transformation") or "").strip()) >= 12 and s.get("type") not in PHOTO
def dur(s): return s["t1"] - s["t0"]
def scope_checks(S, L, tag):
    """Controles de variedad sobre un conjunto de planos (global o un capítulo)."""
    al = []; tot = S[-1]["t1"] - S[0]["t0"]
    if tot <= 0: return ["%s: duración nula" % tag], {}
    run = []
    for s in S + [None]:
        if s and s["type"] in PHOTO: run.append(s); continue
        if len(run) > L["max_run"]: al.append("FOTOS CONSECUTIVAS [%s]: %d seguidas desde %.1fs (%s…) [máx %d]" % (tag, len(run), run[0]["t0"], run[0]["id"], L["max_run"]))
        run = []
    ph = sum(dur(s) for s in S if s["type"] in PHOTO) / tot; zp = sum(dur(s) for s in S if s.get("motion") == "zoom_pan") / tot
    if ph > L["max_photo_share"]: al.append("FOTO [%s]: %.0f%% del tiempo [máx %.0f%%]" % (tag, 100 * ph, 100 * L["max_photo_share"]))
    if zp > L["max_photo_share"]: al.append("ZOOM/PANEO [%s]: %.0f%% del tiempo [máx %.0f%%]" % (tag, 100 * zp, 100 * L["max_photo_share"]))
    for x, n in collections.Counter(s["asset"] for s in S if s.get("asset")).items():
        if n > L["max_asset_use"]: al.append("REPETICIÓN [%s]: asset %s usado %d veces [máx %d]" % (tag, x, n, L["max_asset_use"]))
    last = S[0]["t0"]; gaps = []
    for s in S:
        if transform(s):
            if s["t0"] - last > L["max_gap"]: gaps.append((last, s["t0"]))
            last = s["t1"]
    if S[-1]["t1"] - last > L["max_gap"]: gaps.append((last, S[-1]["t1"]))
    if gaps: al.append("SIN TRANSFORMACIÓN DECLARADA [%s]: %d tramos > %.0fs (peor %.0fs desde %.1fs)" % (tag, len(gaps), L["max_gap"], max(g[1] - g[0] for g in gaps), max(gaps, key=lambda g: g[1] - g[0])[0]))
    return al, {"foto_%": round(100 * ph, 1), "zoom_pan_%": round(100 * zp, 1), "transf_por_min": round(60 * sum(transform(s) for s in S) / tot, 1), "seg_sin_transf_%": round(100 * sum(g[1] - g[0] for g in gaps) / tot, 1)}
def analyze(d, prof=None, reference=None):
    S = sorted(d.get("shots") or [], key=lambda s: s["t0"]); prof = prof or d.get("profile", "documentary"); L = LIM[prof]; al = []; m = {}
    if not S: raise ValueError("manifiesto sin planos")
    for s in S:
        if not all(k in s for k in ("id", "t0", "t1", "type")) or s["t1"] <= s["t0"]: raise ValueError("plano incompleto o sin duración: %s" % s.get("id"))
    # beats: no vacíos, completos y con correspondencia real
    B = d.get("beats") or []
    if not B: al.append("BEATS VACÍOS: el manifiesto no declara beats (cada beat necesita id, kind y engine_planned)")
    ids = {b.get("id") for b in B}
    for b in B:
        if not b.get("id") or not b.get("kind") or not b.get("engine_planned"): al.append("BEAT INCOMPLETO %s: falta id, kind o engine_planned" % b.get("id"))
    if B:
        sin = [s["id"] for s in S if s.get("beat") not in ids]
        if sin: al.append("PLANOS SIN BEAT VÁLIDO: %d de %d (p. ej. %s)" % (len(sin), len(S), ", ".join(sin[:3])))
        usados = {s.get("beat") for s in S}
        huecos = [b["id"] for b in B if b.get("id") not in usados]
        if huecos: al.append("BEATS SIN PLANOS: %s" % ", ".join(map(str, huecos[:5])))
    # motores: planificado vs usado; sin evidencia = no verificable (bloquea)
    subs = {x.get("shot") for x in d.get("substitutions", []) if x.get("decision_log_id")}
    noep = [s["id"] for s in S if not s.get("engine_planned")]
    if noep: al.append("MOTOR NO DECLARADO: %d planos sin engine_planned (p. ej. %s)" % (len(noep), ", ".join(noep[:3])))
    nov = [s["id"] for s in S if not s.get("engine_used")]
    if nov: al.append("MOTOR NO VERIFICABLE: %d planos sin evidencia del motor usado (p. ej. %s); no se asume el planificado → no aprobable" % (len(nov), ", ".join(nov[:3])))
    for s in S:
        ep, eu = s.get("engine_planned"), s.get("engine_used")
        if ep and eu and ep != eu and s["id"] not in subs: al.append("SUSTITUCIÓN NO AUTORIZADA %s: %s → %s (sin decision_log)" % (s["id"], ep, eu))
    # variedad: global y por capítulo
    a, m["global"] = scope_checks(S, L, "global"); al += a
    ch = collections.defaultdict(list)
    for s in S: ch[s.get("chapter", "?")].append(s)
    m["capitulos"] = {}
    for c, v in ch.items():
        a, mm = scope_checks(v, L, "cap " + str(c)); al += a; m["capitulos"][c] = mm
    dens = {c: mm.get("transf_por_min", 0) for c, mm in m["capitulos"].items()}
    ref = dens.get(reference) if reference else max(dens.values())
    for c, x in dens.items():
        if ref and x < L["parity"] * ref: al.append("PARIDAD: capítulo %s tiene %.1f transf./min frente a %.1f de referencia (<%.0f%%)" % (c, x, ref, 100 * L["parity"]))
    return al, m, prof, len(S), S[-1]["t1"] - S[0]["t0"]
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("edl"); ap.add_argument("--profile"); ap.add_argument("--reference"); ap.add_argument("--json", action="store_true"); a = ap.parse_args()
    try: d = json.load(open(a.edl)); al, m, prof, nS, tot = analyze(d, a.profile, a.reference)
    except Exception as e: print("ERROR  manifiesto ilegible o incompleto: %s" % e); return 2
    if a.json: print(json.dumps({"alertas": al, "metricas": m}, ensure_ascii=False, indent=1))
    else:
        print("== AUTOMÁTICO (estructural y preventivo, perfil %s, %d planos, %.0fs)" % (prof, nS, tot))
        print("MEDIDO   global = %s" % m["global"])
        for c, mm in m["capitulos"].items(): print("MEDIDO   cap %s = %s" % (c, mm))
        for x in al: print("ALERTA   " + x)
        print("ALERTA   %d alertas" % len(al) if al else "OK       sin alertas estructurales")
        print("== CREATIVO: PENDIENTE DE REVISIÓN VISUAL HUMANA (semántica voz↔imagen, dirección de arte, si la animación explica, paridad). Los umbrales son preventivos; no sustituyen el criterio artístico.")
    return 1 if al else 0
if __name__ == "__main__": sys.exit(main())
