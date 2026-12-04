---
name: nexo-documental
description: Produce un minidocumental o documental largo de Archivo Nexo (1920×1080) por capítulos, con MP3(s) de narración del usuario, SRT independiente y variedad audiovisual entre capítulos. Úsalo para documentales o minidocumentales horizontales.
argument-hint: '<MP3(s) por capítulo> <tema o guion>'
---

Procedimiento NEXO DOCUMENTARY. Lee `AGENT_GUIDE.md`, `skills/nexo/standard.md`, `skills/nexo/profiles.md` (columna DOCUMENTARY), `skills/nexo/decisions.md`, `skills/nexo/rigor.md` y el director de `pipeline_defs/documentary-montage.yaml` (o `cinematic`/`hybrid` según el caso).

1. **Intake y estructura.** Narración = MP3 del usuario (nunca regenerar). Transcribe por capítulo con marcas por palabra. Define gancho inicial, capítulos y cierre; no hay subtítulos permanentes: genera un **SRT independiente** desde la transcripción.
2. **Verificación de hechos** antes de producir: fuentes primarias y registro (`rigor.md`). Marca lo no verificado.
3. **Beats por capítulo** (`skills/nexo/beats.md`) y un **plan de variedad**: técnica, escala y escenario distintos al capítulo anterior; secuencias explicativas elaboradas para procesos y causas; ningún entorno > ~20 s sin cambio de perspectiva. Prohibido el collage de fotos y el 2.5D/isométrico como solución por defecto (`standard.md`).
4. **Herramientas por beat** (`skills/nexo/tools.md`). Reutiliza componentes aprobados; técnica nueva → una sola prueba corta. Registra motores en `decision_log`. **Recursos generativos:** `/nexo-assets` por capítulo (`skills/nexo/flow.md`): pedido por beat (16:9) al usuario, recepción con `cloud-x/tools/nexo_assets.py --profile documentary`, revisión visual y solo aprobados; la continuidad de paleta/luz se juzga dentro del capítulo y entre capítulos (`nexo_assets.py report`). Complementan material auténtico, Manim, Remotion, HyperFrames y Three.js.
5. **Render por capítulos o segmentos** en paralelo (patrón: bloques de fotogramas + concat/mux con FFmpeg, ver `cloud-x/render.mjs` y los renders por bloques de `projects/`). Vistas previas ligeras a resolución reducida antes del render final; no compares rendimientos de distintas resoluciones.
6. **Sonido por capítulo:** voz dominante, música cinematográfica adecuada, ambientes, foley, silencios intencionales; −14 LUFS ±1.
7. **QC por capítulo y del conjunto:** `python3 cloud-x/qa/nexo_qc.py <mp4> documentary --lint` + validación de texto + hojas de contactos. Informe `Medido / Revisado / No comprobado`.
8. **Entrega:** MP4 final + SRT + `REGISTRO_RECURSOS.md` (con sección «Flow» y `publish/declaracion_sintetica.md` si aplica) + miniatura (`/nexo-thumbnail`). Sin publicar; autorización antes de cualquier push.

Encargo: $ARGUMENTS
