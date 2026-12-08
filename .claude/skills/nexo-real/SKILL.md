---
name: nexo-real
description: Búsqueda, verificación, extracción y montaje de material auténtico (metraje y fotografías) para Archivo Nexo, con procedencia y licencia de cada recurso y análisis de escenas con PySceneDetect. Úsalo antes de recurrir a animación o stock.
argument-hint: '<tema, beat o carpeta de metraje> [URL de referencia]'
---

Lee `skills/nexo/rigor.md`, `skills/nexo/studio2.md` (Material auténtico) y `skills/pipelines/documentary-montage/` si el proyecto usa ese pipeline.

1. Por cada beat, qué *acción* debe verse; busca en fuentes con licencia clara (DVIDS, NASA, Wikimedia, archive.org, Library of Congress). No uses stock solo porque coincide una palabra.
2. Verifica: autor, URL de la ficha, licencia **leída en la fuente**, restricciones (audio oficial, marcas, personas identificables). Regístralo en `REGISTRO_RECURSOS.md`.
3. Analiza con `python3 cloud-x/qa/nexo_scenes.py <video> --frames --source <URL> --license '<texto>'`; elige planos por acción/continuidad; descarta carteles, marcas de agua y planos de otros canales. Copiar assets o identidad de otros canales está prohibido.
4. Monta secuencias contexto → acción → consecuencia. Marca lo que sea ilustrativo y lo que sea evidencia; distingue fecha del archivo vs fecha del hecho en pantalla.
5. Si no hay material útil y autorizado, **dilo** y propón la alternativa (`/nexo-motion`, `/nexo-science`), sin sustituir en silencio.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; cada plano lleva autor, URL, licencia y atribución, estatus factual (§6) y correspondencia semántica/temporal con lo narrado; sin stock genérico que contradiga la historia; si la licencia no es verificable, se sustituye.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
