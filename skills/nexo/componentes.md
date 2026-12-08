# Componentes y producciones de referencia (registro ligero)
Antes de animar un mecanismo, busca aquí y en `cloud-x/components/`. Registra cada reutilización en `decision_log`.
| Producción | Dónde están sus fuentes (verificado 2026-12-08) | Estado |
|---|---|---|
| Short Europa | **recuperado (ligero, 22 archivos, ~66 KB, sesión de origen `…uTFd5ELPjDKNCuRxe`; paquete `europa_fuentes_ligeras.tgz` SHA-256 `1aefaf87…b004` entregado al usuario)**: `scenes/*.html` (hook, orbit, evidence, interior, tidal, vents, outro, overlay, cover), `lib.js`, `render.mjs` (Playwright→FFmpeg, alfa), `audio/sound_design.py`, `assemble.py`, `beats.md`, `decision_log.json`. Técnica: HTML/Canvas 2D + Playwright + Python + FFmpeg (válida). **Faltan para reconstruirlo** (~250 MB, no versionados): `assets/` (NASA, Flow, PIA, SVS, Clipper), fuentes Manrope/Inter junto a `scenes/`, MP4/WAV finales. No hay cuentas atrás. Antes: solo el compositor de portada: rama `claude/laughing-babbage-c3gtcq` de `archivo-nexo` (`miniaturas/proyectos/europa/`). Las fuentes del video no están en git | **faltan**: el usuario debe aportarlas o autorizar reconstruirlas |
| Short «La tormenta solar» | rama `claude/nexo-tormenta-solar-short-8cd210` de OpenMontage: solo biblioteca NASA SVS (biblioteca NASA SVS con `manifest.json` y `nexo_library.py`). Composición no versionada | **faltan** fuentes de composición |
| Short N6946-BH1 | rama `claude/nexo-n6946-bh1-short-o3qykp`: `projects/n6946_bh1/build/render.py` (24 KB), `audio.py`, `params.json`, beats, `decision_log.json` | fuente real; extraer componentes de `render.py` |
| Short Gaia «23 ocultos» | rama `claude/nexo-gaia-black-holes-66kixt`: `projects/gaia-23-ocultos/composition/index.html` (HyperFrames, 32 KB), `audio_gaia.py`, beats, `decision_log.json` | fuente real |
| Short Magnetar 2004 | rama `claude/magnetar-2004-short-emufr4`: `build_final.sh`, `beats.md`, `decision_log.md` (sin composición visible) | parcial |
| MH370 vertical | rama `claude/mh370-vertical-minidoc-lk5fca`: `remotion-composer/src/mh370/index.tsx` (Remotion, 495 líneas) | fuente real |
Sesiones de origen consultadas (sin respuesta aún): Europa `session_01MLhFfuTFd5ELPjDKNCuRxe`, La tormenta solar `session_01MLhFfrdkJyG54UgpHYD8zt`. Nada se da por recuperado hasta verlo en disco.
Estrategia: ver `creative-gate.md` §4 (snapshot ligero + manifiesto + recuperación por hash/URL).

| Documental apuestas | `productions/imperio-apuestas/` (56 fuentes ligeras, `production.manifest.json` con SHA-256 de 286 archivos) | **Faltan para reconstruir (no en git)**: narraciones `audio/b1..b4,b2c.mp3`, imágenes y 12 clips de Flow en `assets/`, masters V1/V2 (hashes en el respaldo del usuario), cachés de render |
