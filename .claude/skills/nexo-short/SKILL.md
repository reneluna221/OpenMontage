---
name: nexo-short
description: Produce un Short/Reel/TikTok de Archivo Nexo (1080×1920) a partir de un MP3 de narración del usuario y un tema o guion. Úsalo cuando pidan un Short, Reel, TikTok o video vertical.
argument-hint: '<MP3 de la narración> <tema o guion>'
---

Procedimiento NEXO SHORT. Lee primero `AGENT_GUIDE.md`, luego `skills/nexo/standard.md`, `skills/nexo/profiles.md` (columna SHORT), `skills/nexo/decisions.md` y `skills/nexo/rigor.md`. No pidas al usuario preferencias ya registradas ahí.

1. **Intake.** El MP3 que entrega el usuario es la narración oficial (no generes voz, no pidas claves, no toques su configuración). **Analízalo y sincroniza con `/nexo-sync`** (`cloud-x/tools/nexo_narration.py`: duración, SHA-256, pausas, frases con tiempos; usa el guion o el SRT del usuario si existen; faster-whisper solo si hace falta y bajo demanda). Su duración, frases y pausas mandan; cada beat hereda el inicio/fin de lo narrado.
2. **Beats.** Construye `projects/<id>/beats.md` con `skills/nexo/beats.md`: verbos, acciones, transformaciones y causas; el gancho se entiende sin sonido. Marca recreación vs evidencia.
3. **Herramientas por beat** con `skills/nexo/tools.md` (primero lo existente: pipelines `cinematic`/`hybrid`/`animation`, Remotion, HyperFrames, `cloud-x/`). Técnica nueva → una única prueba corta; técnica aprobada → producir directo. Registra la elección de motor en `decision_log`. **Recursos generativos:** si un beat gana con recreación/fenómeno cinematográfico que el material auténtico no da, aplica `/nexo-assets` (`skills/nexo/flow.md`): tabla de pedido para que el usuario genere en Google Flow, recepción con `cloud-x/tools/nexo_assets.py`, revisión visual y solo aprobados en el montaje. Complementan, no sustituyen.
4. **Construcción vertical nativa.** Márgenes seguros del perfil, Manrope/Inter, sin textos empalmados. Reutiliza componentes (`skills/nexo/library.md`), no reprogrames desde cero. Renders por bloques en paralelo.
5. **Sonido.** Voz dominante, ambiente por lugar, foley ligado a acciones reales (`cloud-x/audio/mp_sfx.py` + síntesis), −14 LUFS ±1, sin whooshes/risers molestos.
6. **QC** (`skills/nexo/qc.md`): `python3 cloud-x/qa/nexo_qc.py <mp4> short --lint`, validador de texto del proyecto y revisión perceptual de hojas de contactos. Corrige y vuelve a medir solo lo afectado.
7. **Entrega:** `<NOMBRE>_1080x1920.mp4` (H.264/AAC faststart), `REGISTRO_RECURSOS.md` (incluye la sección «Flow» si hubo recursos generativos, y `publish/declaracion_sintetica.md`), portada (`/nexo-thumbnail`) y, si se pide, SRT. Informe breve: qué se hizo, `Medido / Revisado / No comprobado`, problemas reales, ruta del proyecto editable. **No publiques ni subas nada.** Pide autorización antes de cualquier push.

**Studio 2.0 (automático, sin pedir cada herramienta):** al elegir herramientas por beat sigue `skills/nexo/studio2.md`: `bash cloud-x/nexo_doctor.sh --json` → `beats.json` (con tiempos de `nexo_narration.py`) → `cloud-x/tools/nexo_select.py` (propone; el motor aprobado no cambia) → intermedios con `/nexo-real`, `/nexo-science`, `/nexo-motion`, `/nexo-cinema` según el beat → para recreaciones sin material auténtico, `/nexo-flow` (Google Flow: lo genera el usuario) → montaje con `cloud-x/tools/nexo_assemble.py` (voz intacta, ducking) → `/nexo-qa` y `/nexo-render`. Voz: solo el MP3 del usuario, sin procesar.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; gancho en el fotograma 1 ligado a la primera frase (§2), mapa de beats con los campos del §3 (info, función, curva T/D/C, acción, transición, sonido, fuente, estatus), `FACT_CHECK.md`, portada externa + composición seleccionable dentro del video (§5), SRT independiente siempre, y al cerrar `python3 cloud-x/qa/nexo_frames.py <mp4> --audio <mp3>` (fotogramas fragmentados/flashes/duración = MP3). Consulta `skills/nexo/learning/learnings.md` antes de proponer gancho y título.**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
