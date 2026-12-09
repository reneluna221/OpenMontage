#!/usr/bin/env python3
"""Versionado ligero de una producción: copia SOLO fuentes editables (scripts, composiciones, beats, edl, decision_log, manifiestos) y genera
`production.manifest.json` con SHA-256 y tamaño de TODO el proyecto (incluidos los pesados, que NO se copian). Sin dependencias.
uso: python3 cloud-x/tools/nexo_snapshot.py projects/<id> --out <carpeta PRIVADA fuera del repositorio público> [--max-kb 256]
Se copian extensiones de texto/código/datos (.py .js .mjs .ts .tsx .html .css .json .md .txt .sh .yaml .srt .csv) menores de --max-kb; nunca media
(.mp4 .mov .wav .mp3 .png .jpg .webp .glb .zip) ni caches. Los pesados quedan referenciados por hash para recuperarse desde su fuente (p. ej. NASA SVS vía nexo_library.py)."""
import argparse, hashlib, json, os, shutil, subprocess, sys
TXT = {".py", ".js", ".mjs", ".ts", ".tsx", ".html", ".css", ".json", ".md", ".txt", ".sh", ".yaml", ".yml", ".srt", ".csv"}
SKIP = {"node_modules", "__pycache__", ".git", "cache", "clips", "clips2", "parts", "parts2", "frames", "tmp"}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--out", required=True); ap.add_argument("--max-kb", type=int, default=256); a = ap.parse_args()
    src = os.path.abspath(a.project); pid = os.path.basename(src.rstrip("/")); out = os.path.abspath(a.out)
    top = subprocess.run(["git", "-C", os.path.dirname(out) if os.path.isdir(os.path.dirname(out)) else ".", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    if top and os.path.abspath(out).startswith(top + os.sep): sys.exit("BLOQUEO: --out está dentro de un repositorio git (%s); usa almacenamiento privado fuera del repositorio público" % top)
    man = {"id": pid, "ligero": [], "pesado_referenciado": []}
    for r, ds, fs in os.walk(src):
        ds[:] = [d for d in ds if d not in SKIP and not d.startswith("sheet")]
        for f in fs:
            p = os.path.join(r, f); rel = os.path.relpath(p, src); sz = os.path.getsize(p); ext = os.path.splitext(f)[1].lower()
            h = hashlib.sha256(open(p, "rb").read()).hexdigest() if sz < 64 * 2**20 else "omitido(>64MiB)"
            if ext in TXT and sz <= a.max_kb * 1024:
                os.makedirs(os.path.dirname(os.path.join(out, rel)), exist_ok=True); shutil.copy2(p, os.path.join(out, rel)); man["ligero"].append({"p": rel, "sha256": h, "bytes": sz})
            elif sz > 100 * 1024: man["pesado_referenciado"].append({"p": rel, "sha256": h, "bytes": sz})
    os.makedirs(out, exist_ok=True); json.dump(man, open(os.path.join(out, "production.manifest.json"), "w"), indent=1, ensure_ascii=False)
    print("OK  copiados %d ligeros (%.1f KiB) · %d pesados solo referenciados → %s" % (len(man["ligero"]), sum(x["bytes"] for x in man["ligero"]) / 1024, len(man["pesado_referenciado"]), out)); return 0
if __name__ == "__main__": sys.exit(main())
