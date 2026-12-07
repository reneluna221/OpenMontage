---
name: nexo-review
description: Revisión creativa y técnica de un video o proyecto de Archivo Nexo desde la mirada de un espectador que no conoce el canal; informa lo medido, lo revisado y lo no comprobado. Úsalo para evaluar un corte antes de entregar o publicar.
argument-hint: '<video o proyecto> [short|documentary]'
---

Lee `skills/nexo/standard.md` y `skills/nexo/qc.md`.

1. **Mide:** `python3 cloud-x/qa/nexo_qc.py <mp4> <perfil> --lint`; validador de texto del proyecto si existe; `cine-qa` (Idea-to-3D) o `npx hyperframes check` si aplica.
2. **Revisa perceptualmente:** genera hojas de contactos cada 5–10 s y mira el gancho, los empalmes, los cambios de herramienta y el cierre (en Short, a tamaño de celular). Si hay audio, revisa niveles y la intención (voz al frente, foley, silencios).
3. **Juzga como espectador nuevo** con las cinco preguntas de `standard.md`: ¿me detendría?, ¿qué descubro?, ¿por qué seguiría?, ¿sorprende o aburre?, ¿hay acción real o solo movimiento? Señala recursos repetidos, planos largos sin acción, fotos con zoom/2.5D/isométrico como sustituto de acción, mapas sin evolución.
3b. **Retención:** contrasta el corte con las 7 preguntas de `skills/nexo/neuroretention.md` (primer fotograma, 3 s, razón para seguir, aporte de cada secuencia, promesa cumplida, tramos lentos/predecibles, recompensa real).
4. **Informa** en el formato de `qc.md`: `Medido · Revisado · No comprobado · Problemas por gravedad (con tiempos y beats) · Decisión`. **Sin notas numéricas** de gusto ni «9,5/10». No cambies nada: las correcciones van por `/nexo-refine`.

Objetivo: $ARGUMENTS
