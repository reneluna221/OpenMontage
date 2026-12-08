---
name: nexo-assets
description: Planifica, recibe, valida, clasifica e incorpora recursos visuales de Archivo Nexo; incluye las imágenes y videos que el usuario genera en Google Flow (Nano Banana/Veo). Úsalo para pedir recursos por beat o para procesar archivos entregados.
argument-hint: '<proyecto> [carpeta con archivos de Flow] [perfil short|documentary]'
---

Lee `skills/nexo/flow.md` (fuente única de reglas; no las repitas aquí), `skills/nexo/standard.md` y `skills/nexo/rigor.md`. No pidas credenciales de Google/ElevenLabs ni uses servicios de pago.

**A. Selección.** ChatGPT prepara guion, prompt maestro y prompts de Flow; el usuario genera. Con los beats (`beats.md`/`beats.json`) decide por función qué se resuelve con material auténtico, HyperFrames, Manim, Remotion, Three.js o animación propia (`tools.md`) y qué beats ganan con Flow; avisa al usuario de los huecos (beat · qué debe verse · formato · nombre de archivo esperado). Lo generativo complementa; no sustituye.

**B. Recepción.** Cuando el usuario entregue archivos (adjuntos o subidos al repositorio; confirma la ruta): `python3 cloud-x/tools/nexo_assets.py ingest <carpeta> --project projects/<id> --profile <perfil> [--prompts prompts.csv] [--rights-confirmed "<plan, fecha>"]` (los derechos los confirma el usuario; pregúntalo una vez). Los nombres se conservan; lo ya recibido se reutiliza por hash.

**C. Revisión.** Mira cada hoja de contactos de `projects/<id>/assets/flow/_review/` contra la narración del beat con el checklist de `flow.md`. Clasifica con `nexo_assets.py label …` (aprobado / retoque / rechazado + identificación). `nexo_assets.py report --project …` muestra cobertura por beat, alertas y continuidad.

**D. Incorporación.** Solo los aprobados (con identificación, beat y derechos del usuario) figuran en `artifacts/asset_manifest.json` y quedan `LISTO` en `flow_registry.json`, que `nexo_assemble.py` exige; úsalos en el montaje según `flow.md` (audio silenciado, sin recortar, rótulo discreto de recreación). Informa en formato `qc.md` (`Medido · Revisado · No comprobado · Problemas · Decisión`), con los beats sin cubrir y qué debe regenerar el usuario (nombre de archivo exacto).

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; cada recurso registra autor, fuente/URL, licencia, condiciones de atribución y estatus (`hecho`/`inferencia`/`hipotesis`/`recreacion`, §3 y §6); si no es utilizable legalmente se sustituye por alternativa original o autorizada sin bloquear la producción; las recreaciones que puedan confundirse con evidencia se identifican; no se generan clips nuevos ni se gastan créditos sin autorización.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
