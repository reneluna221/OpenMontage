# Componentes y producciones de referencia (registro ligero)
Antes de animar un mecanismo, busca aquí y en `cloud-x/components/`. Registra cada reutilización en `decision_log`.
| Producción | Dónde están sus fuentes (verificado 2026-12-08) | Estado |
|---|---|---|
| Short Europa | solo el compositor de portada: rama `claude/laughing-babbage-c3gtcq` de `archivo-nexo` (`miniaturas/proyectos/europa/`). Las fuentes del video no están en git | **faltan**: el usuario debe aportarlas o autorizar reconstruirlas |
| Short «La tormenta solar» | rama `claude/nexo-tormenta-solar-short-8cd210` de OpenMontage: solo biblioteca NASA SVS (biblioteca NASA SVS con `manifest.json` y `nexo_library.py`). Composición no versionada | **faltan** fuentes de composición |
| Short N6946-BH1 | rama `claude/nexo-n6946-bh1-short-o3qykp`: `projects/n6946_bh1/build/render.py` (24 KB), `audio.py`, `params.json`, beats, `decision_log.json` | fuente real; extraer componentes de `render.py` |
| Short Gaia «23 ocultos» | rama `claude/nexo-gaia-black-holes-66kixt`: `projects/gaia-23-ocultos/composition/index.html` (HyperFrames, 32 KB), `audio_gaia.py`, beats, `decision_log.json` | fuente real |
| Short Magnetar 2004 | rama `claude/magnetar-2004-short-emufr4`: `build_final.sh`, `beats.md`, `decision_log.md` (sin composición visible) | parcial |
| MH370 vertical | rama `claude/mh370-vertical-minidoc-lk5fca`: `remotion-composer/src/mh370/index.tsx` (Remotion, 495 líneas) | fuente real |
Sesiones de origen consultadas (sin respuesta aún): Europa `session_01MLhFfuTFd5ELPjDKNCuRxe`, La tormenta solar `session_01MLhFfrdkJyG54UgpHYD8zt`. Nada se da por recuperado hasta verlo en disco.
Estrategia: ver `creative-gate.md` §4 (snapshot ligero + manifiesto + recuperación por hash/URL).
