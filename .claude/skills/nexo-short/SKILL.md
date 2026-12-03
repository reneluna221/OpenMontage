---
name: nexo-short
description: Produce un Short/Reel/TikTok de Archivo Nexo (1080×1920) a partir de un MP3 de narración del usuario y un tema o guion. Úsalo cuando pidan un Short, Reel, TikTok o video vertical.
argument-hint: '<MP3 de la narración> <tema o guion>'
---

Procedimiento NEXO SHORT. Lee primero `AGENT_GUIDE.md`, luego `skills/nexo/standard.md`, `skills/nexo/profiles.md` (columna SHORT), `skills/nexo/decisions.md` y `skills/nexo/rigor.md`. No pidas al usuario preferencias ya registradas ahí.

1. **Intake.** El MP3 es la narración definitiva (no generes voz). Transcríbelo con marcas por palabra (herramienta `transcriber` / `faster-whisper`, local). Su duración, frases y pausas mandan.
2. **Beats.** Construye `projects/<id>/beats.md` con `skills/nexo/beats.md`: verbos, acciones, transformaciones y causas; el gancho se entiende sin sonido. Marca recreación vs evidencia.
3. **Herramientas por beat** con `skills/nexo/tools.md` (primero lo existente: pipelines `cinematic`/`hybrid`/`animation`, Remotion, HyperFrames, `cloud-x/`). Técnica nueva → una única prueba corta; técnica aprobada → producir directo. Registra la elección de motor en `decision_log`.
4. **Construcción vertical nativa.** Márgenes seguros del perfil, Manrope/Inter, sin textos empalmados. Reutiliza componentes (`skills/nexo/library.md`), no reprogrames desde cero. Renders por bloques en paralelo.
5. **Sonido.** Voz dominante, ambiente por lugar, foley ligado a acciones reales (`cloud-x/audio/mp_sfx.py` + síntesis), −14 LUFS ±1, sin whooshes/risers molestos.
6. **QC** (`skills/nexo/qc.md`): `python3 cloud-x/qa/nexo_qc.py <mp4> short --lint`, validador de texto del proyecto y revisión perceptual de hojas de contactos. Corrige y vuelve a medir solo lo afectado.
7. **Entrega:** `<NOMBRE>_1080x1920.mp4` (H.264/AAC faststart), `REGISTRO_RECURSOS.md`, portada (`/nexo-thumbnail`) y, si se pide, SRT. Informe breve: qué se hizo, `Medido / Revisado / No comprobado`, problemas reales, ruta del proyecto editable. **No publiques ni subas nada.** Pide autorización antes de cualquier push.

**Studio 2.0 (automático, sin pedir cada herramienta):** al elegir herramientas por beat sigue `skills/nexo/studio2.md`: `bash cloud-x/nexo_doctor.sh --json` → `beats.json` → `cloud-x/tools/nexo_select.py` (propone; el motor aprobado no cambia) → intermedios con `/nexo-real`, `/nexo-science`, `/nexo-motion`, `/nexo-cinema` según el beat → `/nexo-qa` y `/nexo-render`. Voz: solo el MP3 del usuario; si hay que generar, verifica clave y cuota antes y reutiliza cachés.

Encargo: $ARGUMENTS
