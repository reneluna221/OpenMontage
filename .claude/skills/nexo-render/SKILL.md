---
name: nexo-render
description: Renderizado y validación del entregable final de Archivo Nexo con el motor aprobado del proyecto: render incremental, codificación H.264/AAC faststart, QC medido y revisión de fotogramas. Úsalo al cerrar una producción; nunca publica ni sube nada.
argument-hint: '<proyecto> [short|documentary]'
---

Lee `skills/nexo/profiles.md`, `skills/nexo/qc.md` y `skills/nexo/studio2.md`.

1. Confirma el `render_runtime` aprobado (`edit_decisions`). Si no está disponible: bloqueo estructurado, **no** cambies de motor sin aprobación (`AGENT_GUIDE.md`).
2. Si el runtime aprobado es FFmpeg (o para ensamblar intermedios), `python3 cloud-x/tools/nexo_assemble.py edl.json` arma el montaje desde `narration.json` (planos que empiezan en las frases, voz sin procesar, fondos con ducking, clips de Flow solo con derechos confirmados). Render incremental: recicla bloques con hash idéntico; renderiza el resto en paralelo prudente (≤ núcleos−1). Intermedios (Manim/HyperFrames/Three.js) ya validados.
3. Codificación del perfil (Short 1080×1920 / Documental 1920×1080, 30 fps, H.264 yuv420p, AAC 48 kHz, faststart); audio −14 LUFS ±1, pico ≤ −1 dBTP (referencia: `cloud-x/studio2/build_demo.sh`).
4. Valida con `nexo_qc.py` y revisa hoja de contactos (gancho, empalmes, cierre). Si algo falla, corrige y re-mide solo lo afectado.
5. Entrega: ruta del MP4, informe `Medido / Revisado / No comprobado`, `REGISTRO_RECURSOS.md`. No publiques; pide autorización antes de cualquier push.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; cierra con `python3 cloud-x/qa/nexo_frames.py <mp4> --audio <mp3>` (fotogramas fragmentados, flashes, FPS constante, duración = MP3) y revisión visual de cortes y empalmes de segmentos; entrega según §9 (MP4, miniaturas, SRT, registro, editables, reporte QA, enlace/ruta).**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
