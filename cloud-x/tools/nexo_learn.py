#!/usr/bin/env python3
"""Registro histórico de métricas, experimentos y aprendizajes (Studio 3.0). Solo biblioteca estándar; sin red ni APIs.
uso: nexo_learn.py validate | summary | add-metric --video-id X --window 48h --source "YouTube Studio · CSV" [--ctr-pct 5.1 …]
     nexo_learn.py add-experiment --variable V --hypothesis H --variants "A|B" --metric M --rule R
     nexo_learn.py add-learning --level hipotesis|observacion|regla --text T --origin O [--notes N]
Reglas: nada se inventa (celda vacía = desconocido); toda métrica exige --source; porcentajes 0–100; negativos rechazados."""
import argparse, csv, datetime, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parents[2] / "skills/nexo/learning"
M, E, L = D / "metrics.csv", D / "experiments.md", D / "learnings.md"
COLS = "date_recorded,video_id,title,format,publish_date,window,impressions,ctr_pct,views,avg_view_duration_s,avg_pct_viewed,initial_retention_pct,likes,subs_gained,hook_type,thumbnail_variant,experiment_id,source,notes".split(",")
NUM = {"impressions", "ctr_pct", "views", "avg_view_duration_s", "avg_pct_viewed", "initial_retention_pct", "likes", "subs_gained"}
PCT = {"ctr_pct", "avg_pct_viewed", "initial_retention_pct"}
WIN = {"48h", "7d", "28d", "otra"}; LEVELS = {"hipotesis", "observacion", "regla"}
today = lambda: datetime.date.today().isoformat()

def check_row(r, n):
    err = []
    if not r.get("video_id"): err.append("sin video_id")
    if not r.get("source", "").strip(): err.append("sin source (los datos deben ser reales y trazables)")
    if r.get("window") not in WIN: err.append(f"window ∉ {sorted(WIN)}")
    for k in NUM:
        v = r.get(k, "")
        if v == "": continue
        try: x = float(v)
        except ValueError: err.append(f"{k} no numérico"); continue
        if x < 0: err.append(f"{k} negativo")
        if k in PCT and x > 100: err.append(f"{k} > 100")
    return [f"metrics.csv fila {n}: {e}" for e in err]

def rows():
    with open(M, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))

def validate():
    err = []
    with open(M, newline="", encoding="utf-8") as f:
        if next(csv.reader(f), None) != COLS: err.append("metrics.csv: cabecera distinta de la esperada")
    for i, r in enumerate(rows(), 2): err += check_row(r, i)
    for p, pat in ((E, r"^\| EXP-\d+ \|"), (L, r"^\| L-\d+ \|")):
        for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if ln.startswith("| ") and not ln.startswith("| id") and not ln.startswith("|---") and not re.match(pat, ln): err.append(f"{p.name}:{i}: fila sin id válido")
    for ln in L.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| L-\d+ \|", ln) and ln.split("|")[3].strip() not in LEVELS: err.append(f"learnings.md: nivel inválido en {ln.split('|')[1].strip()}")
    print("\n".join(err) if err else f"OK · {len(rows())} filas de métricas · {sum(1 for l in E.read_text(encoding='utf-8').splitlines() if re.match(r'^\| EXP-', l))} experimentos · {sum(1 for l in L.read_text(encoding='utf-8').splitlines() if re.match(r'^\| L-', l))} aprendizajes")
    return 1 if err else 0

def summary():
    rs = rows()
    if not rs: print("Sin datos todavía: no hay base para comparar. No se afirma ninguna tendencia."); return 0
    vids = {r["video_id"] for r in rs}
    print(f"{len(rs)} mediciones de {len(vids)} video(s). " + ("Muestra pequeña (<5 videos): diferencias solo orientativas." if len(vids) < 5 else ""))
    for k in ("ctr_pct", "avg_pct_viewed", "initial_retention_pct"):
        v = [float(r[k]) for r in rs if r[k] != ""]
        if v: print(f"  {k}: n={len(v)} min={min(v):g} media={sum(v)/len(v):.2f} max={max(v):g}")
    return 0

def nextid(p, pre, width=3):
    ids = [int(m.group(1)) for l in p.read_text(encoding="utf-8").splitlines() if (m := re.match(rf"^\| {pre}-(\d+) \|", l))]
    return f"{pre}-{(max(ids) + 1 if ids else 1):0{width}d}"

def cell(s): return (s or "").replace("|", "/").replace("\n", " ").strip()

def main():
    a = argparse.ArgumentParser(); s = a.add_subparsers(dest="c", required=True)
    s.add_parser("validate"); s.add_parser("summary")
    m = s.add_parser("add-metric")
    for k in COLS:
        if k != "date_recorded": m.add_argument("--" + k.replace("_", "-"), default="")
    e = s.add_parser("add-experiment")
    for k in ("variable", "hypothesis", "variants", "metric", "rule"): e.add_argument("--" + k, required=True)
    l = s.add_parser("add-learning")
    l.add_argument("--level", required=True, choices=sorted(LEVELS)); l.add_argument("--text", required=True); l.add_argument("--origin", required=True); l.add_argument("--notes", default="")
    g = a.parse_args()
    if g.c == "validate": return validate()
    if g.c == "summary": return summary()
    if g.c == "add-metric":
        r = {k: getattr(g, k) for k in COLS if k != "date_recorded"}; r["date_recorded"] = today()
        err = check_row(r, 0)
        if err: print("\n".join(err)); return 1
        with open(M, "a", newline="", encoding="utf-8") as f: csv.DictWriter(f, COLS).writerow(r)
        print("métrica registrada"); return 0
    if g.c == "add-experiment":
        i = nextid(E, "EXP"); row = f"| {i} | {today()} | {cell(g.variable)} | {cell(g.hypothesis)} | {cell(g.variants)} | {cell(g.metric)} | {cell(g.rule)} | abierto | |\n"
    else:
        if g.level == "regla": print("AVISO: «regla» exige evidencia repetida (≥2 videos o experimentos); cítala en --origin.", file=sys.stderr)
        i = nextid(L, "L"); row = f"| {i} | {today()} | {g.level} | {cell(g.text)} | {cell(g.origin)} | {cell(g.notes)} |\n"
    p = E if g.c == "add-experiment" else L; t = p.read_text(encoding="utf-8")
    p.write_text(t + ("" if t.endswith("\n") else "\n") + row, encoding="utf-8"); print("registrado", i); return 0
sys.exit(main())
