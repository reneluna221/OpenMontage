# BACKROOMS · EL ORIGEN REAL (Archivo Nexo, NEXO SHORT)

Fuentes editables de la producción (código y documentación). **No incluidos en git** (pesados o con derechos por confirmar): MP4 final, `narracion.mp3` (SHA-256 en `narration.json`), clips de Google Flow, fotografías de Internet Archive (`assets/archive/`, `hf/assets/*.jpg`), intermedios (`out/`).

Reconstrucción: copiar el MP3, los 2 clips Flow y las fotos listadas en `REGISTRO_RECURSOS.md` → `python3 hf/build.py` (escenas en `hf/scenes.py`) → `hf/render_all.sh` → bases y `assemble.sh` → `python3 audio_bk.py` + `mix.sh`. Derechos pendientes: ver `entrega/REGISTRO_RECURSOS.md`.
