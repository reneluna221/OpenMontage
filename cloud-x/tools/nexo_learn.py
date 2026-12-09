#!/usr/bin/env python3
"""Registro histórico de métricas, experimentos y aprendizajes (Studio 3.0). Solo biblioteca estándar; sin red ni APIs.
uso: nexo_learn.py validate | summary [--format short|documental] [--window 24h|48h|7d|28d] | video --video-id X
     nexo_learn.py add-metric --video-id X --format short|documental --window 24h|48h|7d|28d|otra --source "YouTube Studio · CSV" [--ctr-pct 5.1 …]
     nexo_learn.py add-experiment --variable V --hypothesis H --variants "A|B" --metric M --rule R
     nexo_learn.py add-learning --level hipotesis|observacion|regla --text T --origin O [--notes N]
Reglas: nada se inventa (celda vacía = desconocido, nunca 0); toda métrica exige --source.
Rangos: ctr_pct, initial_retention_pct, stayed_to_watch_pct, swiped_away_pct ∈ [0,100]; avg_pct_viewed NO tiene tope (un Short con repeticiones supera 100 %);
subs_net y subs_per_1000_views pueden ser negativos (suscriptores netos); el resto de conteos/horas no pueden ser negativos.
Los resúmenes separan formato, ventana y duración comparable; nunca mezclan antigüedades distintas."""
import argparse, csv, datetime, pathlib, re, statistics, sys
D = pathlib.Path(__file__).resolve().parents[2] / "skills/nexo/learning"
M, E, L = D / "metrics.csv", D / "experiments.md", D / "learnings.md"
COLS = ("date_recorded,video_id,title,format,publish_date,window,video_duration_s,impressions,ctr_pct,views,engaged_views,stayed_to_watch_pct,swiped_away_pct,"
        "avg_view_duration_s,avg_pct_viewed,initial_retention_pct,likes,shares,subs_net,subs_per_1000_views,watch_hours,valid_hours,"
        "hook_type,thumbnail_variant,experiment_id,source,notes").split(",")
NUM = set(COLS[6:22])                                        # video_duration_s … valid_hours
PCT = {"ctr_pct", "initial_retention_pct", "stayed_to_watch_pct", "swiped_away_pct"}   # 0–100
SIGNED = {"subs_net", "subs_per_1000_views"}                 # pueden ser negativos
WIN = ("24h", "48h", "7d", "28d"); WINOK = set(WIN) | {"otra"}
FMT = {"short", "documental"}; LEVELS = {"hipotesis", "observacion", "regla"}
BUCKETS = {"short": [(30, "≤30 s"), (60, "31–60 s"), (180, "61–180 s"), (float("inf"), ">180 s")],
           "documental": [(300, "≤5 min"), (900, "5–15 min"), (1800, "15–30 min"), (float("inf"), ">30 min")]}
SUMMARY_FIELDS = ("ctr_pct", "avg_pct_viewed", "avg_view_duration_s", "initial_retention_pct", "stayed_to_watch_pct", "swiped_away_pct", "subs_per_1000_views")
today = lambda: datetime.date.today().isoformat()

def check_row(r, n):
    err = []
    if not r.get("video_id"): err.append("sin video_id")
    if not r.get("source", "").strip(): err.append("sin source (los datos deben ser reales y trazables)")
    if r.get("window") not in WINOK: err.append("window ∉ " + str(sorted(WINOK)))
    if r.get("format") not in FMT: err.append("format ∉ " + str(sorted(FMT)) + " (necesario para no mezclar Shorts y documentales)")
    for k in NUM | SIGNED:
        v = r.get(k, "")
        if v == "": continue
        try: x = float(v)
        except ValueError: err.append(k + " no numérico"); continue
        if x != x or x in (float("inf"), float("-inf")): err.append(k + " no finito"); continue
        if x < 0 and k not in SIGNED: err.append(k + " negativo")
        if k in PCT and x > 100: err.append(k + " > 100")
    return ["metrics.csv fila %s: %s" % (n, e) for e in err]

def warnings(r, n):
    w = []
    try:
        if r.get("avg_pct_viewed") and float(r["avg_pct_viewed"]) > 100 and r.get("format") == "documental":
            w.append("metrics.csv fila %s: avg_pct_viewed > 100 en documental (posible pero raro; confirma contra YouTube Studio)" % n)
    except ValueError: pass
    return w

def rows():
    with open(M, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))

def count(p, pat): return sum(1 for ln in p.read_text(encoding="utf-8").splitlines() if re.match(pat, ln))

def validate():
    err, warn = [], []
    with open(M, newline="", encoding="utf-8") as f:
        if next(csv.reader(f), None) != COLS: err.append("metrics.csv: cabecera distinta de la esperada")
    for i, r in enumerate(rows(), 2): err += check_row(r, i); warn += warnings(r, i)
    for p, pat in ((E, r"^\| EXP-\d+ \|"), (L, r"^\| L-\d+ \|")):
        for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if ln.startswith("| ") and not ln.startswith("| id") and not ln.startswith("|---") and not re.match(pat, ln): err.append("%s:%d: fila sin id válido" % (p.name, i))
    for ln in L.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| L-\d+ \|", ln) and ln.split("|")[3].strip() not in LEVELS: err.append("learnings.md: nivel inválido en " + ln.split("|")[1].strip())
    for w in warn: print("AVISO " + w)
    print("\n".join(err) if err else "OK · %d filas de métricas · %d experimentos · %d aprendizajes" % (len(rows()), count(E, r"^\| EXP-"), count(L, r"^\| L-")))
    return 1 if err else 0

def bucket(r):
    try: d = float(r["video_duration_s"])
    except (ValueError, KeyError): return "duración sin dato"
    for top, name in BUCKETS[r["format"]]:
        if d <= top: return name

def summary(fmt=None, window=None):
    rs = [r for r in rows() if (not fmt or r["format"] == fmt) and (not window or r["window"] == window)]
    if not rs: print("Sin datos para ese filtro: no hay base para comparar. No se afirma ninguna tendencia."); return 0
    excl = [r for r in rs if r["window"] == "otra"]; rs = [r for r in rs if r["window"] != "otra"]
    groups = {}
    for r in rs: groups.setdefault((r["format"], r["window"], bucket(r)), []).append(r)
    print("Cada bloque es un grupo comparable (mismo formato, misma ventana de antigüedad y duración similar). Los bloques NO se combinan ni se comparan entre sí para inferir tendencias.")
    for (f, w, b) in sorted(groups, key=lambda k: (k[0], WIN.index(k[1]), k[2])):
        g = groups[(f, w, b)]; vids = {r["video_id"] for r in g}
        nota = "una sola muestra: sin comparación posible" if len(vids) < 2 else ("muestra pequeña (<5 videos): orientativo" if len(vids) < 5 else "")
        print("\n[%s · %s · %s] %d video(s) %s" % (f, w, b, len(vids), ("— " + nota) if nota else ""))
        for k in SUMMARY_FIELDS:
            v = [float(r[k]) for r in g if r.get(k, "") != ""]
            if v: print("  %s: n=%d min=%g mediana=%g max=%g" % (k, len(v), min(v), statistics.median(v), max(v)))
        if b == "duración sin dato": print("  (sin video_duration_s no se puede afirmar comparabilidad de duración)")
    if excl: print("\n%d medición(es) con window=otra excluidas del resumen (antigüedad no comparable)." % len(excl))
    return 0

def video(vid):
    rs = sorted((r for r in rows() if r["video_id"] == vid), key=lambda r: WIN.index(r["window"]) if r["window"] in WIN else 99)
    if not rs: print("Sin mediciones de", vid); return 0
    print("Mediciones de %s (evolución del mismo video; no se infiere tendencia entre videos):" % vid)
    for r in rs: print("  %-5s %s" % (r["window"], ", ".join("%s=%s" % (k, r[k]) for k in SUMMARY_FIELDS + ("views", "engaged_views", "watch_hours", "valid_hours", "shares", "subs_net") if r.get(k, "") != "")))
    return 0

def nextid(p, pre, width=3):
    ids = [int(m.group(1)) for ln in p.read_text(encoding="utf-8").splitlines() for m in [re.match(r"^\| %s-(\d+) \|" % pre, ln)] if m]
    return "%s-%0*d" % (pre, width, (max(ids) + 1 if ids else 1))

def cell(s): return (s or "").replace("|", "/").replace("\n", " ").strip()

def main():
    a = argparse.ArgumentParser(); s = a.add_subparsers(dest="c", required=True)
    s.add_parser("validate")
    sm = s.add_parser("summary"); sm.add_argument("--format", choices=sorted(FMT)); sm.add_argument("--window", choices=WIN)
    vd = s.add_parser("video"); vd.add_argument("--video-id", required=True)
    m = s.add_parser("add-metric")
    for k in COLS:
        if k != "date_recorded": m.add_argument("--" + k.replace("_", "-"), default="")
    e = s.add_parser("add-experiment")
    for k in ("variable", "hypothesis", "variants", "metric", "rule"): e.add_argument("--" + k, required=True)
    lr = s.add_parser("add-learning")
    lr.add_argument("--level", required=True, choices=sorted(LEVELS)); lr.add_argument("--text", required=True); lr.add_argument("--origin", required=True); lr.add_argument("--notes", default="")
    g = a.parse_args()
    if g.c == "validate": return validate()
    if g.c == "summary": return summary(g.format, g.window)
    if g.c == "video": return video(g.video_id)
    if g.c == "add-metric":
        r = {k: getattr(g, k) for k in COLS if k != "date_recorded"}; r["date_recorded"] = today()
        err = check_row(r, 0)
        if err: print("\n".join(err)); return 1
        for w in warnings(r, 0): print("AVISO " + w)
        with open(M, "a", newline="", encoding="utf-8") as f: csv.DictWriter(f, COLS).writerow(r)
        print("métrica registrada"); return 0
    if g.c == "add-experiment":
        i = nextid(E, "EXP"); row = "| %s | %s | %s | %s | %s | %s | %s | abierto | |\n" % (i, today(), cell(g.variable), cell(g.hypothesis), cell(g.variants), cell(g.metric), cell(g.rule)); p = E
    else:
        if g.level == "regla": print("AVISO: «regla» exige evidencia repetida (≥2 videos o experimentos); cítala en --origin.", file=sys.stderr)
        i = nextid(L, "L"); row = "| %s | %s | %s | %s | %s | %s |\n" % (i, today(), g.level, cell(g.text), cell(g.origin), cell(g.notes)); p = L
    t = p.read_text(encoding="utf-8"); p.write_text(t + ("" if t.endswith("\n") else "\n") + row, encoding="utf-8"); print("registrado", i); return 0
sys.exit(main())
