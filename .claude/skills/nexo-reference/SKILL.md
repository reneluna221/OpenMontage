---
name: nexo-reference
description: Analiza un video de referencia (archivo o URL) y registra en la biblioteca de Archivo Nexo qué funciona y qué evitar, con notas concretas. Úsalo cuando el usuario aporte una referencia audiovisual.
argument-hint: '<archivo o URL del video> [aprobada|rechazada] [notas]'
---

Lee `skills/meta/video-reference-analyst.md` (flujo de análisis de referencias de OpenMontage) y `skills/nexo/references.md`.

1. **Accesibilidad:** si el archivo o la URL no se pueden abrir, dilo y **no afirmes haberlo analizado**. Pide el archivo o trabaja solo con lo que el usuario describa, marcándolo como «descrito, no analizado».
2. **Medición:** `python3 cloud-x/qa/nexo_qc.py <video> short|documentary` (formato, cortes, audio) y las herramientas del Video Reference Analyst (`video_analyzer`, `scene_detect`, `frame_sampler`, transcripción).
3. **Observación:** mira hojas de contactos y fotogramas clave. Identifica acciones, composición, iluminación, ritmo, perspectiva, movimientos de cámara, montaje y técnicas narrativas; separa lo medido de lo visto y de lo no analizado (sonido si no lo escuchaste).
4. **Registro:** añade o actualiza una fila de `skills/nexo/references.md` (estado aprobada/rechazada/pendiente, medido, qué funciona, qué evitar, no analizado). Principios sí; recursos, historias o identidad de otros creadores, no.
5. Resume al usuario en pocas líneas qué principios se incorporaron.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; extrae principios de gancho, retención, ritmo, sonido y miniatura (§1–§5) y regístralos como **hipótesis** en `skills/nexo/learning/learnings.md`; sin copiar recursos ni historias; sin atribuir cifras de rendimiento que no tengas.**

Referencia: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
