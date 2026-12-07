#!/usr/bin/env python3
"""Neuroretention Engine: plantilla y linter del plan de retención (retention.json). Solo lee; las alertas orientan el rediseño.
uso: nexo_retention.py --template short|documentary > retention.json
     nexo_retention.py retention.json [--narration narration.json] [--json]
Sale con código 1 si hay ERROR (falta algo obligatorio); las ALERTAS no fallan."""
import argparse, json, sys

LIM = {"short": dict(reveal=5.0, gap=4.0, seq=6.0, cta=4.0), "documentary": dict(reveal=15.0, gap=12.0, seq=20.0, cta=12.0)}
SEQ_F = ("context", "action", "consequence", "discovery")
HOOK_F = ("frame0", "frame0_meaning", "mental_question", "promise", "t3_curiosity")
BAD = ("logo", "saludo", "greeting", "intro", "title_card", "fondo negro")
REW = ("evidencia", "dato", "revelación", "revelacion", "contraste")

def template(fmt):
    s = fmt == "short"
    seqs = [dict(id=f"s{i+1}", t0=a, t1=b, context="", action="", consequence="", discovery="", emotion="", tool="", beats=[],
                 reward=dict(type="revelación", t=b - 0.5)) for i, (a, b) in enumerate([(0, 4), (4, 9), (9, 14)] if s else [(0, 15), (15, 45), (45, 75)])]
    return dict(format=fmt, duration=14.0 if s else 75.0,
                hook=dict(frame0="", frame0_meaning="", mental_question="", promise="", t3_curiosity="", first_reveal_t=3.0, filler=[]),
                sequences=seqs, payoff=dict(t=11.0 if s else 65.0, fulfills_promise="", reward_type="revelación"),
                cta=dict(t=13.0 if s else 72.0, text="", organic=True, interrupts_immersion=False))

def lint(p, narr=None):
    E, A, f = [], [], p.get("format", "short"); L = LIM.get(f, LIM["short"]); dur = p.get("duration", 0)
    if narr and abs(narr["duration"] - dur) > 0.5: A.append(f"duration {dur}s ≠ MP3 {narr['duration']:.2f}s: ajusta el plan a la narración real")
    if narr: dur = narr["duration"]
    h = p.get("hook", {})
    for k in HOOK_F:
        if not str(h.get(k, "")).strip(): E.append(f"hook.{k} vacío")
    r = h.get("first_reveal_t")
    if r is None: E.append("hook.first_reveal_t ausente")
    elif r > L["reveal"]: A.append(f"primera revelación a {r}s (> {L['reveal']}s)")
    for x in h.get("filler", []):
        if any(b in str(x).lower() for b in BAD): E.append(f"relleno inicial prohibido: {x}")
    sq = sorted(p.get("sequences", []), key=lambda s: s.get("t0", 0))
    if not sq: E.append("sin sequences")
    prev_end, last_rw, kinds = 0.0, 0.0, []
    if sq and sq[0].get("t0", 0) > 0.05: E.append("la primera secuencia no empieza en 0 s")
    for s in sq:
        i = s.get("id", "?"); t0, t1 = s.get("t0", 0), s.get("t1", 0)
        miss = [k for k in SEQ_F if not str(s.get(k, "")).strip()]
        if miss: E.append(f"{i}: faltan {', '.join(miss)} (contexto→acción→consecuencia→descubrimiento)")
        if abs(t0 - prev_end) > 0.3 and prev_end: A.append(f"{i}: hueco/solape con la anterior ({prev_end:.1f}→{t0:.1f}s)")
        if t1 - t0 > L["seq"]: A.append(f"{i}: dura {t1-t0:.1f}s (> {L['seq']}s): ¿sigue aportando algo nuevo?")
        rw = s.get("reward") or {}
        if str(rw.get("type", "")).lower() not in REW: A.append(f"{i}: sin microrecompensa válida ({'/'.join(REW[:4])})")
        else:
            if rw.get("t", t1) - last_rw > L["gap"]: A.append(f"{i}: {rw.get('t', t1)-last_rw:.1f}s sin recompensa (> {L['gap']}s)")
            last_rw = rw.get("t", t1)
        if not s.get("beats"): A.append(f"{i}: sin beats enlazados (sincronía voz–imagen)")
        if not s.get("emotion"): A.append(f"{i}: sin emoción objetivo para el sonido")
        kinds.append((s.get("tool", ""), str(rw.get("type", "")).lower())); prev_end = t1
        if len(kinds) >= 3 and kinds[-1] == kinds[-2] == kinds[-3] and kinds[-1][0]: A.append(f"{i}: tercer patrón idéntico seguido {kinds[-1]}: previsible")
    if sq and dur and abs(sq[-1].get("t1", 0) - dur) > 0.6: A.append(f"las secuencias terminan en {sq[-1].get('t1')}s, la duración es {dur}s")
    po = p.get("payoff", {})
    if not str(po.get("fulfills_promise", "")).strip(): E.append("payoff.fulfills_promise vacío: la resolución debe cumplir la promesa")
    elif dur and po.get("t", 0) < dur * 0.5: A.append("la resolución llega antes de la mitad: ¿qué sostiene el resto?")
    c = p.get("cta", {})
    if c.get("interrupts_immersion"): E.append("el CTA interrumpe la inmersión")
    if c.get("organic") is not True: A.append("CTA no marcado como orgánico")
    if c and po and c.get("t", 0) < po.get("t", 0): A.append("el CTA llega antes de la resolución")
    if c and dur and dur - c.get("t", dur) > L["cta"] + 2: A.append("CTA demasiado temprano/largo")
    return E, A

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("plan", nargs="?"); ap.add_argument("--template", choices=list(LIM)); ap.add_argument("--narration"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.template: print(json.dumps(template(a.template), ensure_ascii=False, indent=1)); sys.exit(0)
    if not a.plan: ap.error("indica retention.json o --template")
    E, A = lint(json.load(open(a.plan, encoding="utf-8")), json.load(open(a.narration, encoding="utf-8")) if a.narration else None)
    if a.json: print(json.dumps(dict(errors=E, alerts=A), ensure_ascii=False, indent=1))
    else:
        for e in E: print("ERROR ", e)
        for x in A: print("ALERTA", x)
        print(f"== retención: {len(E)} errores · {len(A)} alertas (orientan el rediseño; la mirada del espectador decide)")
    sys.exit(1 if E else 0)
