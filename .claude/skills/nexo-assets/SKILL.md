---
name: nexo-assets
description: Planifica, recibe, valida, clasifica e incorpora recursos visuales de Archivo Nexo; incluye las imágenes y videos que el usuario genera en Google Flow (Nano Banana/Veo). Úsalo para pedir recursos por beat o para procesar archivos entregados.
argument-hint: '<proyecto> [carpeta con archivos de Flow] [perfil short|documentary]'
---

Lee `skills/nexo/flow.md` (fuente única de reglas; no las repitas aquí), `skills/nexo/standard.md` y `skills/nexo/rigor.md`. No pidas credenciales de Google/ElevenLabs ni uses servicios de pago.

**A. Selección (antes de generar).** Con los beats (`beats.md`) decide por función qué beats se resuelven con material auténtico, HyperFrames, Manim, Remotion, Three.js o animación propia (`tools.md`) y cuáles ganan con Flow. Entrega la **tabla de pedido** de `flow.md` (beat · acción · tipo · formato · duración · nombre de archivo esperado · identificación) para que ChatGPT redacte los prompts. Lo generativo complementa; no sustituye.

**B. Recepción.** Cuando el usuario entregue archivos (adjuntos o subidos al repositorio; confirma la ruta): `python3 cloud-x/tools/nexo_assets.py ingest <carpeta> --project projects/<id> --profile <perfil> [--prompts prompts.csv]`. Los nombres se conservan; lo ya recibido se reutiliza por hash.

**C. Revisión.** Mira cada hoja de contactos de `projects/<id>/assets/flow/_review/` contra la narración del beat con el checklist de `flow.md`. Clasifica con `nexo_assets.py label …` (aprobado / retoque / rechazado + identificación). `nexo_assets.py report --project …` muestra cobertura por beat, alertas y continuidad.

**D. Incorporación.** Solo los aprobados figuran en `artifacts/asset_manifest.json`; úsalos en el montaje según `flow.md` (audio silenciado, sin recortar, rótulo discreto de recreación). Informa en formato `qc.md` (`Medido · Revisado · No comprobado · Problemas · Decisión`), con los beats sin cubrir y qué debe regenerar el usuario (nombre de archivo exacto).

Encargo: $ARGUMENTS
