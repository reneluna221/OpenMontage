# Componentes y producciones de referencia (registro ligero)
Antes de animar un mecanismo, busca aquí y en `cloud-x/components/`. Registra cada reutilización en `decision_log`.
| Producción | Dónde están sus fuentes (verificado 2026-12-08) | Estado |
|---|---|---|
| Short Europa | solo el compositor de portada: rama `claude/laughing-babbage-c3gtcq` de `archivo-nexo` (`miniaturas/proyectos/europa/`). Las fuentes del video no están en git | **faltan**: el usuario debe aportarlas o autorizar reconstruirlas |
| Short «La tormenta solar» | rama `claude/nexo-tormenta-solar-short-8cd210` de OpenMontage: solo biblioteca NASA SVS (biblioteca NASA SVS con `manifest.json` y `nexo_library.py`). Composición no versionada | **faltan** fuentes de composición |
| Shorts magnetar, N6946, Gaia, MH370 | ramas `claude/magnetar-2004-short-emufr4`, `…n6946-bh1-short…`, `…gaia-black-holes…`, `…mh370-vertical-minidoc…` (`projects/*`, `remotion-composer/src/mh370`) | por inspeccionar y extraer componentes |
Estrategia: ver `creative-gate.md` §4 (snapshot ligero + manifiesto + recuperación por hash/URL).
