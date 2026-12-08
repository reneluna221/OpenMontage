---
name: nexo-science
description: Visualizaciones científicas y de magnitud de Archivo Nexo con Manim Community (Cairo, CPU) y herramientas complementarias, con identidad cinematográfica (sin estética escolar ni fórmulas innecesarias). Úsalo para ondas, escalas, tiempos, astronomía, mecanismos y geometría.
argument-hint: '<fenómeno o dato a visualizar> [duración] [short|documentary]'
---

Lee `skills/nexo/standard.md`, `skills/nexo/studio2.md`, la skill `manimce-best-practices` (Layer 3, carpeta de skills de agentes) y `manim-composer` (planificación).

1. Verifica hechos y cifras con fuente (`rigor.md`) **antes** de animar; la fuente aparece en pantalla o créditos.
2. Plantilla de identidad: `cloud-x/studio2/manim/treinta_y_ocho.py` (fondo carbón, crema/rojo, Manrope Nexo + Inter, una sola idea visual por escena, contador que sigue a la magnitud). Fuentes: `cloud-x/fonts/` (Manrope es variable: instánciala a 700 con fontTools y registra en ~/.fonts; ver `docs/nexo-studio-2.md`).
3. Render CPU: `manim --renderer cairo --resolution 1920,1080 --fps 30 --format mp4 …` (Short: 1080,1920). Sin LaTeX instalado: usa `Text`, no `MathTex`.
4. Pensar en el espectador: la magnitud se *siente* (un reloj que se consume, una escala que se abre), no se explica con ecuaciones.
5. Entrega MP4 intermedio + fuente + tiempos clave (para sincronizar foley; ver `cloud-x/studio2/audio_demo.py`). Revisa fotogramas del inicio, medio y final (texto cortado, solapes).

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; las visualizaciones reducen carga cognitiva (una magnitud por vez, §1.4) y citan su fuente de datos en `FACT_CHECK.md`.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
