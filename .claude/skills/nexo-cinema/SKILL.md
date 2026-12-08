---
name: nexo-cinema
description: Composición cinematográfica avanzada de Archivo Nexo con HyperFrames/GSAP (atelier), Three.js solo si la acción lo justifica y luz dramática controlada; devuelve intermedios listos para el motor aprobado. Úsalo para planos hero, aperturas, revelaciones y transiciones motivadas.
argument-hint: '<beat, escena o proyecto> [short|documentary]'
---

Lee `skills/nexo/standard.md`, `skills/nexo/studio2.md`, `skills/meta/taste-direction.md`, `skills/meta/bespoke-composition.md`, `skills/core/hyperframes.md` y `.agents/skills/hyperframes*/`.

1. Ejecuta el flujo de `studio2.md` (doctor → beats → selector). El motor principal ya aprobado no cambia; esta skill produce intermedios.
2. **Atelier por defecto**: composición propia para esta pieza (HTML/CSS/SVG/Canvas + GSAP). Prohibido reutilizar la apariencia de `cloud-x/hf/` o de `cloud-x/studio2/hf/`; sí su mecánica (`data-composition-id`, `window.__timelines`, sin animar letterSpacing/propiedades que reflujan).
3. Paleta carbón #14171a · crema #f1e9d9 · rojo #db6757; Manrope/Inter; zona segura del perfil; un único acento fuerte; variar composición entre planos.
4. Valida con `npx --yes hyperframes@0.10.4 lint` y una prueba corta; renderiza WebM con alfa; revisa fotogramas clave.
5. Three.js (`cloud-x/render.mjs`) solo para acción 3D justificada y con rótulo de recreación; sin personajes humanos 3D.
6. Informa con el formato de `qc.md`.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; los planos hero y revelaciones sirven al gancho y a la curva T/D/C (§1–§3); sin parpadeos, glitches ni transiciones gratuitas.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
