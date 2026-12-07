---
name: nexo-retention
description: Neuroretention Engine de Archivo Nexo (Studio 3.0): diseña gancho 0/1/3/5 s, promesa, microsecuencias con recompensas, sonido emocional, resolución y CTA orgánico, y audita con las 7 preguntas antes del render. Obligatorio en todo Short y documental.
argument-hint: '<proyecto o guion> [short|documentary]'
---

Lee `skills/nexo/neuroretention.md` (módulo completo), `skills/nexo/standard.md`, `skills/nexo/beats.md` y `skills/nexo/rigor.md`. Presupuesto $0 MXN: solo herramientas instaladas.

1. **Insumos.** Duración y frases reales del MP3 (`/nexo-sync` → `projects/<id>/narration.json`). Sin MP3 todavía: diseña con la duración estimada y márcalo como provisional.
2. **Arranque primero.** Define fotograma 0, pregunta mental a 1 s, curiosidad a 3 s, promesa y primera revelación a 5 s (documental ≤ 15 s). Sin logotipo, saludo ni introducción lenta. Promesa auténtica: debe poder cumplirse con material verificado.
3. **Microsecuencias.** Contexto → acción → consecuencia → descubrimiento, cada una con una microrecompensa (evidencia/dato/revelación/contraste) y una emoción objetivo para el sonido. Rompe la previsibilidad (no repitas patrón tres veces).
4. **Plan.** `python3 cloud-x/tools/nexo_retention.py --template <perfil> > projects/<id>/retention.json`, rellénalo y enlaza `beats` de cada secuencia; los beats heredan de aquí.
5. **Valida.** `python3 cloud-x/tools/nexo_retention.py projects/<id>/retention.json --narration projects/<id>/narration.json`. Corrige ERRORES; interpreta las ALERTAS con criterio creativo.
6. **Poda y resolución.** Elimina todo plano sin función. La resolución cumple la promesa; CTA orgánico, breve y posterior a la resolución.
7. **Compuerta previa al render:** responde las 7 preguntas de control con tiempos y beats. Si una secuencia falla, rediséñala (`/nexo-refine`) antes del render definitivo. Informe `Medido / Revisado / No comprobado / Problemas / Decisión`; no declares retención real: solo la analítica posterior la mide.

Prohibido: clickbait engañoso, falsa evidencia, sobreestimulación, transiciones excesivas, sensacionalismo injustificado. Mantén todos los estándares de Archivo Nexo (científicos, éticos, documentales, branding).

Encargo: $ARGUMENTS
