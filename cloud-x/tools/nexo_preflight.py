#!/usr/bin/env python3
"""Preflight de Archivo Nexo: verifica rama, commit y versión EFECTIVA del estándar antes de cada producción.
uso: python3 cloud-x/tools/nexo_preflight.py [--project projects/<id>] [--allow-missing]
Falla (rc 2 = BLOQUEO) si el checkout no contiene el estándar vigente (studio3.md, contrato-studio3.md, creative-gate.md,
nexo_creative_lint.py, nexo_frames.py). Con --project escribe projects/<id>/PREFLIGHT.json (rama, commit, SHA-256 del estándar, fecha).
No usa red: si hay `origin/main` local, informa si el estándar ya está en main; si no, lo declara 'no comprobado'. Sin dependencias."""
import argparse, hashlib, json, os, subprocess, sys, datetime
REQ = ["skills/nexo/VERSION", "skills/nexo/studio3.md", "skills/nexo/contrato-studio3.md", "skills/nexo/creative-gate.md", "skills/nexo/standard.md",
       "skills/nexo/profiles.md", "cloud-x/tools/nexo_select.py", "cloud-x/tools/nexo_preflight.py",
       "cloud-x/qa/nexo_creative_lint.py", "cloud-x/qa/nexo_frames.py", "cloud-x/qa/nexo_qc.py"]
def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True, cwd=ROOT); return r.stdout.strip() if r.returncode == 0 else ""
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXPECT_STUDIO, MIN_GATE = "3.0", 2
def version():
    try: kv = dict(l.strip().split("=", 1) for l in open(os.path.join(ROOT, "skills/nexo/VERSION")) if "=" in l); return kv.get("studio"), int(kv.get("compuerta", 0))
    except Exception: return None, 0
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--project"); ap.add_argument("--allow-missing", action="store_true"); a = ap.parse_args()
    miss = [p for p in REQ if not os.path.isfile(os.path.join(ROOT, p))]
    sha = {p: hashlib.sha256(open(os.path.join(ROOT, p), "rb").read()).hexdigest()[:16] for p in REQ if p not in miss}
    info = {"fecha": datetime.datetime.now().isoformat(timespec="seconds"), "rama": git("rev-parse", "--abbrev-ref", "HEAD"), "commit": git("rev-parse", "HEAD")[:12],
            "sucio": bool(git("status", "--porcelain", "--untracked-files=no")), "faltan": miss, "sha256_estandar": sha}
    for ref in ("origin/main", "main"):
        if git("rev-parse", "--verify", "-q", ref):
            info["estandar_en_" + ref] = bool(git("cat-file", "-e", ref + ":skills/nexo/studio3.md") == "" and subprocess.run(["git", "cat-file", "-e", ref + ":skills/nexo/studio3.md"], cwd=ROOT, capture_output=True).returncode == 0)
            break
    else: info["estandar_en_main"] = "no comprobado"
    sv, gv = version(); info["version_estandar"] = {"studio": sv, "compuerta": gv, "requerida": {"studio": EXPECT_STUDIO, "compuerta_min": MIN_GATE}}
    if (sv != EXPECT_STUDIO or gv < MIN_GATE) and not a.allow_missing:
        print("BLOQUEO     versión del estándar incorrecta: studio=%s compuerta=%s; se requiere studio=%s compuerta>=%d (skills/nexo/VERSION)" % (sv, gv, EXPECT_STUDIO, MIN_GATE)); return 2
    print("PREFLIGHT  rama=%(rama)s commit=%(commit)s sucio=%(sucio)s" % info)
    for k in info:
        if k.startswith("estandar_en_"): print("PREFLIGHT  %s = %s  (si False: el estándar NO está integrado en main; la producción debe basarse en la rama/PR que lo contiene y declararlo)" % (k, info[k]))
    if a.project:
        os.makedirs(os.path.join(ROOT, a.project), exist_ok=True); json.dump(info, open(os.path.join(ROOT, a.project, "PREFLIGHT.json"), "w"), indent=1, ensure_ascii=False)
    if miss and not a.allow_missing:
        print("BLOQUEO     el checkout NO contiene el estándar vigente; faltan: " + ", ".join(miss)); print("            No produzcas: cambia a la rama que lo contiene (p. ej. PR de Studio 3.0) o pide al usuario autorización de integración."); return 2
    print("OK          estándar vigente presente (%d archivos verificados)" % len(sha)); return 0
def safe_main():
    try: return main()
    except SystemExit as e: return e.code if isinstance(e.code, int) else 2
    except Exception as e: print("BLOQUEO     preflight falló al ejecutarse: %r" % e); return 2
if __name__ == "__main__": sys.exit(safe_main())
