---
name: nexo-publish
description: Prepara el paquete de publicación de un video de Archivo Nexo (créditos, licencias, declaración de contenido sintético, descripción, checklist) sin subir nada. Úsalo antes de publicar.
argument-hint: '<proyecto o video> [plataforma]'
---

**Nunca publiques ni subas automáticamente.** Lee `skills/nexo/rigor.md` y `skills/nexo/profiles.md`.

1. **Puerta de calidad:** ejecuta `python3 cloud-x/qa/nexo_qc.py <mp4> <perfil>` y confirma que no hay alertas de formato/audio sin resolver (o que están justificadas).
2. **Licencias y fuentes:** revisa `REGISTRO_RECURSOS.md` (y `cloud-x/out/*_used.json`): cada recurso con autor, fuente, fecha y licencia compatible con monetización (sin NC ni EULA restrictivos). Lista lo no verificado.
3. **Hechos:** reúne las cifras y afirmaciones del video con su fuente; marca las no verificadas para que el usuario decida.
4. **Genera `projects/<id>/publish/`:** `descripcion.md` (título y descripción en español, con créditos CC BY/CC BY-SA obligatorios), `creditos.md`, `declaracion_sintetica.md` (qué es recreación/animación generada y qué es evidencia real), `checklist.md` (formato de la plataforma, portada/miniatura, SRT si es documental).
5. Entrega un resumen corto con lo pendiente. La subida y el momento de publicación los decide el usuario.

Video: $ARGUMENTS

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; el paquete incluye `FACT_CHECK.md`, SRT, miniaturas/portada y, para cada título/miniatura/gancho probado, la fila de experimento; deja pendientes las filas de `skills/nexo/learning/metrics.csv` (24 h, 48 h, 7 d, 28 d) y recuerda al usuario aportar los datos reales de YouTube Studio (`nexo_learn.py add-metric`). Nunca se publica ni se inventan métricas.**

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
