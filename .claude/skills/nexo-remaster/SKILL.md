---
name: nexo-remaster
description: Mejora de un proyecto o video existente de Archivo Nexo sin regenerar innecesariamente sus recursos: inventaría, reutiliza por hash, corrige solo lo señalado y sube la calidad con las capacidades de Studio 2.0. Úsalo para remasterizar; para cambios puntuales ya revisados usa /nexo-refine.
argument-hint: '<proyecto o video> [qué mejorar]'
---

Extiende `/nexo-refine` (misma regla: mejorar no es reemplazar; lee la skill `/nexo-refine`, `skills/nexo/standard.md` y `skills/nexo/decisions.md`). No dupliques su procedimiento; añade esto:

1. **Inventario**: lista recursos del proyecto con SHA-256 (audios, narración, planos, animaciones). Lo aprobado y las narraciones/audios existentes se **conservan intactos**; ninguna llamada a ElevenLabs.
2. **Diagnóstico**: `/nexo-qa` sobre el corte actual + `python3 cloud-x/qa/nexo_scenes.py <video> --frames` para localizar planos débiles (fotos con zoom, repeticiones, mapas fijos).
3. **Selector** (`studio2.md`) solo sobre los beats débiles. Prioriza material auténtico y animaciones propias; no cambies una buena animación porque exista una foto real.
4. Trabaja sobre una **copia** de la composición; renderiza solo los bloques afectados (caché por hash). Conserva comandos, guiones y decisiones previas; registra los cambios en `decision_log`.
5. Entrega antes/después con tiempos y el informe `Medido / Revisado / No comprobado`.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; audita también contra el §8 (gancho, flashes, duración = MP3) y registra lo aprendido en `skills/nexo/learning/`; reutiliza por hash sin regenerar voz ni recursos.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
