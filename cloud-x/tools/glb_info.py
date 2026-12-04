"""Inspecciona un .glb sin dependencias: clips de animación (con duración), mallas, esqueletos, materiales y copyright declarado.
uso: python3 tools/glb_info.py modelo.glb [...]   (útil para Khronos, Kenney, Quaternius UAL descargado a mano, etc.)"""
import json, struct, sys
for p in sys.argv[1:]:
    b = open(p, "rb").read(); assert b[:4] == b"glTF", "no es GLB"; ln = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + ln])
    acc = j.get("accessors", []); anims = []
    for a in j.get("animations", []):
        d = 0
        for s in a.get("samplers", []):
            m = acc[s["input"]].get("max"); d = max(d, m[0] if m else 0)
        anims.append((a.get("name", "?"), round(d, 2), len(a.get("channels", []))))
    print(f'{p}  {len(b)/1e6:.2f} MB · mallas {len(j.get("meshes", []))} · nodos {len(j.get("nodes", []))} · esqueletos {len(j.get("skins", []))} · materiales {len(j.get("materials", []))} · animaciones {len(anims)}')
    print("  copyright:", j.get("asset", {}).get("copyright", "(no declarado)"))
    for n, d, c in anims[:40]: print(f"  clip {n:28} {d:6.2f} s  canales {c}")
