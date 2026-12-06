#!/usr/bin/env python3
"""Biblioteca permanente de recursos de Archivo Nexo (NASA SVS). Consultar ANTES de buscar o descargar material.
  python3 cloud-x/tools/nexo_library.py list [--q texto]     lista recursos (clase, resolución, crédito)
  python3 cloud-x/tools/nexo_library.py ensure <archivo|all> recupera desde la URL del manifiesto si falta o su SHA-256 no coincide
  python3 cloud-x/tools/nexo_library.py path <archivo>        imprime la ruta verificada (la recupera si hace falta)
Los medios no se versionan en Git (.gitignore); el manifiesto (URL directa, crédito, licencia, datos FFprobe, SHA-256) permite reconstruirlos."""
import hashlib, json, os, subprocess, sys
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "library", "nasa_svs")
MAN = os.path.join(LIB, "manifest.json")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def load(): return json.load(open(MAN, encoding="utf-8"))

def ensure(o):
    p = os.path.join(LIB, o["archivo"])
    if os.path.exists(p) and sha(p) == o["sha256"]: return p, "caché OK"
    r = subprocess.run(["curl", "-s", "-f", "-L", "--retry", "3", "-o", p + ".part", o["url_descarga"]])
    if r.returncode != 0 or not os.path.exists(p + ".part"):
        return None, f"FALLO descarga ({o['url_descarga']}); alternativa oficial: {o['pagina_svs']}"
    if sha(p + ".part") != o["sha256"]:
        os.replace(p + ".part", p + ".NUEVA_VERSION"); return None, "SHA-256 distinto (NASA actualizó el archivo): revisar y actualizar el manifiesto"
    os.replace(p + ".part", p); return p, "recuperado"

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    m = load()
    if a[0] == "list":
        q = a[a.index("--q") + 1].lower() if "--q" in a else ""
        for o in m:
            if q and q not in (o["archivo"] + o["titulo"] + o["clase"]).lower(): continue
            f = o["ffprobe"]; print(f'{o["archivo"]:46} {o["clase"]:10} {f["ancho"]}x{f["alto"]} {float(f["duracion_s"] or 0):6.1f}s  {o["credito"][:60]}')
    elif a[0] in ("ensure", "path"):
        t = [o for o in m if a[1] == "all" or o["archivo"] == a[1]]
        if not t: sys.exit("no está en el manifiesto: " + a[1])
        rc = 0
        for o in t:
            p, msg = ensure(o)
            print(p if (a[0] == "path" and p) else f'{o["archivo"]}: {msg}')
            rc |= p is None
        sys.exit(rc)
if __name__ == "__main__": main()
