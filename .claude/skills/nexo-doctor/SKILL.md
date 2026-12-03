---
name: nexo-doctor
description: Diagnóstico real del entorno cloud de Archivo Nexo: recursos, motores (HyperFrames, Manim, Remotion, Three.js/WebGL, PySceneDetect, FFmpeg), dependencias, restricciones y qué está operativo, bloqueado o no instalado. Úsalo al iniciar una sesión o ante fallos.
argument-hint: '[--json] [instalar-faltantes]'
---

Ejecuta `bash cloud-x/nexo_doctor.sh` (≈7 s; prueba cada herramienta ejecutándola, no solo comprobando que existe).

- Si algo crítico sale `BLOQUEADO`, repara **solo eso**; no reinstales lo que funciona. Recetas verificadas: Manim → `uv venv /root/.venvs/nexo-manim` + `uv pip install manim` (necesita `apt-get install -y libcairo2-dev libpango1.0-dev pkg-config`; el pip del sistema falla con Python 3.13 por setuptools de Debian); PySceneDetect → `pip install scenedetect opencv-python-headless`; Remotion → `cd remotion-composer && npm ci`; Cloud X → `bash cloud-x/bootstrap.sh`; HyperFrames se resuelve con `npx --yes hyperframes@0.10.4`.
- Los estados `NO_INSTALADO`, `NO_DISPONIBLE` y `SIN_CLAVE` son límites declarados (p. ej. sin GPU no hay FLUX/Depth Anything; ElevenLabs sin clave → pedir MP3). No instales modelos pesados.
- Reporta la tabla corta y qué cambia en el plan de producción. Diagnóstico de referencia: `docs/nexo-studio-2.md`.

Encargo: $ARGUMENTS
