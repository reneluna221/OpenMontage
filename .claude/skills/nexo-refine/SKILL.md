---
name: nexo-refine
description: Mejora selectiva de un video o proyecto existente de Archivo Nexo: conserva lo aprobado y corrige solo lo señalado, sobre una copia de la composición. Úsalo tras una revisión o cuando el usuario pida cambios puntuales.
argument-hint: '<proyecto o video> <qué corregir>'
---

Principio: **mejorar no significa reemplazar.** Lee `skills/nexo/standard.md` y `skills/nexo/decisions.md`.

1. **Delimita** con el usuario (o con la salida de `/nexo-review`) qué escenas están aprobadas (no se tocan) y qué se corrige. Si no hay lista, propón una breve y avanza con ella.
2. **Duplica** la composición/línea de tiempo (copia con nuevo nombre, p. ej. `Short3.tsx → Short4.tsx`, composición nueva); conserva las versiones anteriores y la narración (duración, orden y pausas intactas).
3. **Corrige solo lo señalado.** Cada cambio responde a un beat concreto (`skills/nexo/beats.md`): sustituye por una acción o una evidencia que aporte, nunca por una foto con zoom por defecto. No reemplaces animaciones buenas por fotos reales.
4. **Render incremental:** vuelve a renderizar únicamente los segmentos afectados (bloques de fotogramas) y reensambla con FFmpeg; vista previa ligera antes del render final si cambia la técnica.
5. **QC antes/después:** `python3 cloud-x/qa/nexo_qc.py` en ambos; confirma que lo aprobado no cambió. Informa `Medido · Revisado · No comprobado`.
6. Registra en `skills/nexo/decisions.md` cualquier decisión nueva aprobada. Autorización antes de cualquier push.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; antes de proponer cambios lee `skills/nexo/learning/` (qué se probó y qué dijeron los datos reales); una sola variable por experimento nuevo (§7); conserva lo aprobado.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
