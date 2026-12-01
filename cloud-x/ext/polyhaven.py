"""Selector y descargador de Poly Haven (todo CC0 1.0): HDRI, texturas PBR y modelos. Registra cada uso en out/polyhaven_used.json.
  python3 ext/polyhaven.py list --type hdris|textures|models [--q industrial] [--n 20]
  python3 ext/polyhaven.py get <id> [--res 1k] [--out assets/polyhaven]      (hdri: .hdr · textura: Diffuse/nor_gl/Rough/AO jpg · modelo: gltf + recursos)"""
import json, os, sys, urllib.request
UA = {"User-Agent": "ArchivoNexoCloudX/1.0 (production research)"}; API = "https://api.polyhaven.com"; HERE = os.path.dirname(os.path.abspath(__file__))
USED = os.path.join(HERE, "..", "out", "polyhaven_used.json")
def get(url, binary=False):
    d = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read(); return d if binary else json.loads(d)
def save(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, "wb").write(get(url, True)); return dest
def main(a):
    opt = lambda k, d=None: a[a.index("--" + k) + 1] if "--" + k in a else d
    if not a: sys.exit(__doc__)
    if a[0] == "list":
        d = get(f"{API}/assets?t={opt('type', 'hdris')}"); q = (opt("q") or "").lower(); n = int(opt("n", 20)); c = 0
        for k, v in d.items():
            blob = (k + " " + v.get("name", "") + " " + " ".join(v.get("tags", [])) + " " + " ".join(v.get("categories", []))).lower()
            if q and q not in blob: continue
            print(f'{k:36} {v.get("name", "")[:34]:34} {",".join(v.get("categories", []))[:40]}'); c += 1
            if c >= n: break
    elif a[0] == "get":
        i = a[1]; res = opt("res", "1k"); out = os.path.join(opt("out", os.path.join(HERE, "..", "assets", "polyhaven")), i); info = get(f"{API}/info/{i}"); files = get(f"{API}/files/{i}"); got = []
        if "hdri" in files: got.append(save(files["hdri"][res]["hdr"]["url"], os.path.join(out, f"{i}_{res}.hdr")))
        elif "gltf" in files:
            g = files["gltf"][res]["gltf"]; got.append(save(g["url"], os.path.join(out, os.path.basename(g["url"]))))
            for rel, inc in g.get("include", {}).items(): got.append(save(inc["url"], os.path.join(out, rel)))
        else:
            for m in ("Diffuse", "nor_gl", "Rough", "AO", "arm"):
                if m in files and res in files[m]: got.append(save(files[m][res]["jpg"]["url"], os.path.join(out, f"{i}_{m}_{res}.jpg")))
        u = json.load(open(USED)) if os.path.exists(USED) else {}
        u[i] = {"licencia": "CC0 1.0", "fuente": f"https://polyhaven.com/a/{i}", "autores": list(info.get("authors", {}).keys()), "archivos": [os.path.relpath(p) for p in got]}
        os.makedirs(os.path.dirname(USED), exist_ok=True); json.dump(u, open(USED, "w"), ensure_ascii=False, indent=1)
        print("→", out, "· CC0 1.0 ·", ", ".join(info.get("authors", {}).keys()))
main(sys.argv[1:])
