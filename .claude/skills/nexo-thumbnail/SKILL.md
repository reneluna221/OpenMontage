---
name: nexo-thumbnail
description: Crea la portada vertical de un Short o la miniatura horizontal de un documental de Archivo Nexo con Manrope/Inter, desde un fotograma con acción o una composición propia. Úsalo para portadas o miniaturas.
argument-hint: '<video o proyecto> [short|documentary] [idea de título]'
---

Lee `skills/nexo/standard.md` y `skills/nexo/profiles.md`.

1. **Elige el fotograma con más acción y curiosidad** (extrae candidatos con `ffmpeg` cada 1–2 s y mira una hoja de contactos); si ninguno sirve, compón desde una escena del propio video (HyperFrames `snapshot`, Remotion still o Pillow con las fuentes de `cloud-x/fonts/`).
2. **Texto:** 2–5 palabras de alto contraste (Manrope 700–800), sin contornos negros gruesos, dentro de márgenes seguros (Short 1080×1920: x 60–960, y 140–1540; documental 1920×1080 con ≈5 %). El texto promete lo que el video entrega: sin clickbait falso, sin cifras no verificadas.
3. **Una propuesta** (máximo dos si dudas entre dos ideas realmente distintas). Verifica que el texto no se corta ni se empalma y que se lee a tamaño pequeño (reduce a 270×480 / 320×180 y míralo).
4. **Entrega:** `PORTADA_1080x1920.png` o `MINIATURA_1920x1080.png`, más una línea con el recurso base y su licencia en `REGISTRO_RECURSOS.md`. No publiques nada.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; Short: portada externa 1080×1920 + una composición seleccionable dentro del video que no perjudique el gancho; documental largo: **tres alternativas** con hipótesis visuales distintas (§5). Un protagonista, una idea, 2–4 palabras, tipografía compuesta (nunca texto de IA), coherente con el título. Registra cada hipótesis en `skills/nexo/learning/experiments.md` (`nexo_learn.py add-experiment`) y compara con `metrics.csv` solo con datos reales.**

Material: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
