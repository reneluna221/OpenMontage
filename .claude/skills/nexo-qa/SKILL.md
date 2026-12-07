---
name: nexo-qa
description: Evaluación audiovisual, narrativa, factual, técnica y legal de un video o proyecto de Archivo Nexo; informa lo medido, lo revisado y lo no comprobado, con problemas por gravedad y tiempos. Úsalo antes de entregar o publicar.
argument-hint: '<video o proyecto> [short|documentary]'
---

Extiende `/nexo-review` (lee la skill `/nexo-review`, `skills/nexo/qc.md`, `skills/nexo/rigor.md`). No repitas su procedimiento perceptual; cubre además:

1. **Técnica (medido)**: `python3 cloud-x/qa/nexo_qc.py <mp4> short|documentary --lint`. Nota: un fondo carbón con contenido escaso puede disparar «NEGRO» (falso positivo): confírmalo mirando el fotograma. Escenas: `python3 cloud-x/qa/nexo_scenes.py <mp4> --frames` y hoja de contactos en cada corte (técnica «render y mira el empalme»).
2. **Audiovisual**: ¿cada plano corresponde semántica y temporalmente a la narración? ¿contexto→acción→consecuencia? ¿variedad real (auténtico/animación/gráfico)? ¿zooms o transiciones sin motivo? ¿anatomías o intersecciones 3D extrañas?
3. **Factual**: cada cifra/fecha/nombre contra su fuente (`FACT_CHECK.md` si existe). Lista lo no verificado.
4. **Legal**: cada recurso con autor/licencia en `REGISTRO_RECURSOS.md`; recreaciones identificadas; contenido sintético declarado; sin assets ni identidad de otros canales.
5. **Sonido**: LUFS/pico medidos; voz dominante; si no se pudo escuchar, dilo en `No comprobado`.
6. **Retención (Neuroretention)**: `python3 cloud-x/tools/nexo_retention.py <retention.json> --narration <narration.json>` y las 7 preguntas de `skills/nexo/neuroretention.md` con tiempos; ¿el video cumple la promesa del gancho? ¿hay tramos lentos, redundantes o predecibles? No declares retención real (solo la analítica la mide).
Cierra con el formato fijo de `qc.md` y decisión: entregar / corregir X.

Encargo: $ARGUMENTS
