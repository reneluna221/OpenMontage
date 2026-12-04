---
name: nexo-doctor
description: Comprueba que el entorno de Archivo Nexo está listo para producir: skills, rutas, herramientas, QC y el flujo de recursos de Google Flow. No pide credenciales ni toca servicios externos. Úsalo al iniciar una sesión o ante un fallo.
argument-hint: '[proyecto]'
---

Diagnóstico ligero (≈1 min), sin consumir créditos ni credenciales: Google Flow y ElevenLabs los usa el usuario fuera de Claude.

1. `bash cloud-x/nexo_check.sh` (estructura de skills, rutas citadas, perfiles, QC y capacidades compartidas; `--smoke` añade las 9 integraciones, ≈40 s).
2. `python3 cloud-x/tools/nexo_assets.py doctor [--project projects/<id>]`: ffmpeg/ffprobe y una prueba real de recepción con archivos sintéticos (formato, caché por hash, aprobación con identificación, `asset_manifest` válido, registro y declaración sintética). Con proyecto: recursos recibidos y pendientes de revisión.
3. Si un proyecto tiene `assets/flow/`, ejecuta `nexo_assets.py report --project …` y resume: pendientes, aprobados sin identificar, beats sin recurso.
4. Informa en formato `qc.md`: `Medido · Revisado · No comprobado · Problemas · Decisión`. Solo reporta fallos reales; no reinstales lo que funciona (`standard.md`).

Fuera de alcance por decisión (2026-12-04): autenticación, saldo o disponibilidad de Google Flow/ElevenLabs. Si el usuario necesita saber su saldo, lo consulta en su cuenta.

Alcance: $ARGUMENTS
