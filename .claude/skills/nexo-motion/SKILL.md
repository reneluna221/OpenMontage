---
name: nexo-motion
description: Animaciones editoriales y explicativas de Archivo Nexo (tipografía, mapas SVG, diagramas, cifras, lemas) con HyperFrames/GSAP y, si el motor aprobado es Remotion, con sus componentes; salida como intermedio con alfa o composición. Úsalo para rótulos y gráficos con propósito narrativo.
argument-hint: '<beat o texto/dato a animar> [short|documentary]'
---

Lee `skills/nexo/standard.md`, `skills/nexo/studio2.md` y `skills/meta/animation-runtime-selector.md`.

1. Elige runtime de animación con `animation-runtime-selector.md` (GSAP/HyperFrames vs Remotion vs Manim para magnitud científica). No cambies el motor de render aprobado del proyecto.
2. Mapas: que evolucionen (zoom con sentido, trazo de ruta, capas que se suman); nunca el mismo mapa repetido. Cifras: una sola por plano, jerarquía clara, fuente visible.
3. Cada animación responde a un verbo o transformación del guion. Sin transiciones sin motivo ni whooshes repetidos.
4. Renderiza con alfa (WebM) y valida: `hyperframes lint`, fotogramas de entrada/salida, márgenes de zona segura.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; los rótulos y gráficos respetan carga cognitiva baja y jerarquía (§1.4), una idea por plano, legibles en móvil y dentro de la zona segura; sin animaciones repetitivas.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
