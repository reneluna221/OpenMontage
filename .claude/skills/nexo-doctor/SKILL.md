---
name: nexo-doctor
description: Diagnóstico real del entorno cloud de Archivo Nexo: recursos, motores (HyperFrames, Manim, Remotion, Three.js/WebGL, PySceneDetect, FFmpeg), dependencias, restricciones y qué está operativo, bloqueado o no instalado. Úsalo al iniciar una sesión o ante fallos.
argument-hint: '[--json] [instalar-faltantes]'
---

En una sesión nueva primero `bash cloud-x/nexo_bootstrap.sh --check` (y sin `--check` para reinstalar lo no persistente); luego `bash cloud-x/nexo_doctor.sh` (≈7 s; prueba cada herramienta ejecutándola, no solo comprobando que existe).

- Si algo crítico sale `BLOQUEADO`, repara **solo eso**; no reinstales lo que funciona. Recetas verificadas: Manim → `uv venv /root/.venvs/nexo-manim` + `uv pip install manim` (necesita `apt-get install -y libcairo2-dev libpango1.0-dev pkg-config`; el pip del sistema falla con Python 3.13 por setuptools de Debian); PySceneDetect → `pip install scenedetect opencv-python-headless`; Remotion → `cd remotion-composer && npm ci`; Cloud X → `bash cloud-x/bootstrap.sh`; HyperFrames se resuelve con `npx --yes hyperframes@0.10.4`.
- Los estados `NO_INSTALADO` y `NO_DISPONIBLE` son límites declarados (p. ej. sin GPU no hay FLUX/Depth Anything). **No evalúa ElevenLabs**: la narración es el MP3 del usuario y su ausencia de API no es un error. No instales modelos pesados.
- Recepción de recursos de Google Flow (imágenes/videos que genera el usuario): `python3 cloud-x/tools/nexo_assets.py doctor [--project projects/<id>]` (prueba real con archivos sintéticos; con proyecto, cuántos están pendientes de revisión). No evalúa autenticación ni saldo de Flow: no hay conexión, lo opera el usuario.
- Reporta la tabla corta y qué cambia en el plan de producción. Diagnóstico de referencia: `docs/nexo-studio-2.md`.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; el doctor sigue siendo la fuente de verdad de lo disponible (§0): herramientas no operativas o no justificadas se declaran como límite y no bloquean; no se instala nada por Studio 3.0.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
