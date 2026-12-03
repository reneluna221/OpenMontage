#!/usr/bin/env python3
"""Selector de recurso audiovisual por beat narrativo (Archivo Nexo Studio 2.0).
Propone, NO ejecuta ni cambia el motor aprobado: los recursos especializados salen como intermedios que se incorporan al motor principal.
uso: python3 tools/nexo_select.py beats.json --main-engine remotion|hyperframes|ffmpeg [--doctor doctor.json] [--md]
beats.json: [{"id","text","kind","emotion","authentic":"yes|no|unknown","action":"verbo/fenómeno visible"}]
kind: evidence|recreation|place|person_action|science|data|map|text_reveal|object_action|phenomenon|abstract   (si falta se infiere por palabras clave: confirmar)"""
import json, sys, argparse, re

# herramienta → (coste real en cloud, viabilidad, nota). Costes medidos en esta sesión o en cloud-x/docs.
TOOLS = {
 "real":        ("≈0 (descarga + ffmpeg)", "alta", "metraje/foto autorizado con procedencia y licencia registradas (skills/nexo/rigor.md)"),
 "manim":       ("6,5 s de animación ≈ 6 s de render CPU (Cairo)", "alta", "visualización científica/de magnitud; intermedio MP4 1920×1080"),
 "hyperframes": ("14 s con alfa ≈ 47 s CPU (3 trabajadores)", "alta", "tipografía, mapas SVG, diagramas, lemas, rótulos; intermedio WebM con alfa"),
 "remotion":    ("still ≈ 6 s; video por bloques en paralelo", "alta", "montaje multicapa, subtítulos, fotos/mapas, componentes existentes"),
 "threejs":     ("≈0,45 fps a 1080×1920, 4 núcleos (software)", "media-lenta", "solo acción 3D que lo justifique (maquinaria, macro, escala); nunca personajes humanos deformes"),
 "whatif":      ("≈2 s/fotograma a 540×960", "media", "fenómenos naturales/fuerzas con What If Video Kit (cloud-x/whatif)"),
 "flow":        ("créditos de Flow del usuario (manual; 0 consumo automático)", "manual", "recreación generativa con Google Flow/Veo: el usuario genera, Claude prepara el paquete (nexo_flow.py pack) y valida (import); rotular, SynthID, derechos a confirmar"),
}
RULES = {  # kind → (primario, alternativas, requiere_etiqueta_recreacion, notas)
 "evidence":      ("real", ["remotion"], False, "Prioridad absoluta a material auténtico; si no existe, declarar el hueco (no rellenar con stock por palabra clave)."),
 "place":         ("real", ["hyperframes"], False, "Plano real del lugar; mapa SVG animado (HyperFrames) solo para localizar."),
 "person_action": ("real", ["remotion"], False, "Personas: material real o ilustrado con mesura; evitar 3D humano. Si es ilustrativo, rotular «imagen ilustrativa»."),
 "science":       ("manim", ["hyperframes", "threejs"], False, "Magnitud/fenómeno/mecanismo; sin fórmulas innecesarias ni fondo escolar (paleta Nexo)."),
 "data":          ("hyperframes", ["manim", "remotion"], False, "Cifra con jerarquía editorial; Manim si la magnitud necesita movimiento continuo."),
 "map":           ("hyperframes", ["remotion"], False, "Mapa que evoluciona narrativamente (no el mismo mapa repetido)."),
 "text_reveal":   ("hyperframes", ["remotion"], False, "Rótulo/cita/lema; uso breve y con propósito."),
 "object_action": ("threejs", ["real", "flow", "hyperframes"], True, "Solo si la acción lo justifica; coste alto en CPU: preferir foto/metraje del objeto real si existe."),
 "phenomenon":    ("whatif", ["manim", "flow", "real"], True, "Recreación: etiquetar para no confundirla con evidencia."),
 "abstract":      ("hyperframes", ["manim", "flow"], False, "Concepto sin imagen literal: composición propia, no stock."),
 "recreation":    ("flow", ["hyperframes", "manim"], True, "Escena histórica/atmosférica sin material auténtico: recreación generativa (Flow) como acento breve; nunca como evidencia."),
}
KW = [("phenomenon", r"terremoto|tsunami|incendio|tornado|explosi[oó]n|volc[aá]n|inundaci[oó]n"),
      ("science", r"onda|frecuencia|escala|distancia|velocidad|temperatura|presi[oó]n|masa|luz|orbita|órbita|planeta|minutos?|segundos?|horas?|magnitud|mecanismo|fuerza"),
      ("data", r"\d+\s?%|millones|miles|cifra|cuesta|precio|aument|cay[oó]|ventas|ingresos"),
      ("map", r"mapa|ruta|frontera|pa[ií]s|ciudad|isla|viaj"),
      ("evidence", r"documento|foto(graf[ií]a)?|video|grabaci[oó]n|testimonio|informe|archivo|registro"),
      ("person_action", r"camina|corre|abre|mira|llama|toma|usa|sostiene|despierta")]

def infer(b):
    for k, rx in KW:
        if re.search(rx, b.get("text", "").lower()): return k, True
    return "abstract", True

def select(beats, main, ok):
    out = []
    for b in beats:
        kind, inferred = (b["kind"], False) if b.get("kind") in RULES else infer(b)
        prim, alts, label, note = RULES[kind]
        auth = b.get("authentic", "unknown")
        if auth == "yes" and kind not in ("evidence", "place", "person_action"): prim, alts = "real", [prim] + alts[:1]
        chain = [prim] + alts; avail = [t for t in chain if ok.get(t, True) and ok.get("_any", True)]
        pick = avail[0] if avail else None
        flags = []
        if inferred: flags.append("kind inferido por palabras clave: confirmar")
        if label or pick in ("threejs", "whatif", "flow"): flags.append("RECREACIÓN: rotular de forma discreta")
        if pick == "flow": flags.append("FLOW (manual): preparar paquete con nexo_flow.py pack; el usuario genera; sin derechos confirmados el clip no entra")
        if pick == "real" and auth != "yes": flags.append("material real SIN confirmar: buscar y verificar licencia; si no hay, degradar a " + (avail[1] if len(avail) > 1 else "composición propia"))
        if pick and pick != main and pick not in ("real",): flags.append(f"intermedio: renderizar aparte e incorporar en {main}; el motor principal NO cambia")
        if pick is None: flags.append("BLOQUEADO: ninguna herramienta disponible → escalar al usuario")
        out.append({"id": b.get("id"), "text": b.get("text"), "kind": kind, "emotion": b.get("emotion"), "action": b.get("action"),
                    "tool": pick, "alternatives": [t for t in avail[1:]], "cost": TOOLS[pick][0] if pick else None,
                    "cloud_viability": TOOLS[pick][1] if pick else "bloqueada", "why": note, "flags": flags})
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("beats"); ap.add_argument("--main-engine", required=True, choices=["remotion", "hyperframes", "ffmpeg"])
    ap.add_argument("--doctor"); ap.add_argument("--md", action="store_true"); a = ap.parse_args()
    ok = {}
    if a.doctor:   # salida de nexo_doctor.sh --json: herramienta no OK → no elegible
        st = {r["tool"]: r["status"] for r in json.load(open(a.doctor))}
        ok = {"manim": st.get("Manim CE (Cairo, CPU)") == "OK", "hyperframes": st.get("HyperFrames CLI (pin 0.10.4)") == "OK",
              "remotion": st.get("Remotion (render real de un still)") == "OK", "threejs": st.get("WebGL2 por software (ANGLE/SwiftShader)") == "OK",
              "whatif": st.get("WebGL2 por software (ANGLE/SwiftShader)") == "OK"}
    res = select(json.load(open(a.beats)), a.main_engine, ok)
    if a.md:
        print("| beat | tipo | herramienta | coste | banderas |\n|---|---|---|---|---|")
        for r in res: print(f"| {r['id']} | {r['kind']} | **{r['tool']}** | {r['cost']} | {'; '.join(r['flags']) or '—'} |")
    else: print(json.dumps({"main_engine": a.main_engine, "decision_log_hint": {"category": "render_runtime_selection", "note": "registrar opciones consideradas; intermedios no sustituyen al motor principal"}, "beats": res}, ensure_ascii=False, indent=1))
