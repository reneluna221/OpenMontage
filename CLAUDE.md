# OpenMontage

**MANDATORY: Read [`AGENT_GUIDE.md`](AGENT_GUIDE.md) before responding to ANY user message.**

Do not act on the user's request until you have read AGENT_GUIDE.md.
It contains routing rules that determine your first action based on what the user asked.
Skipping it WILL cause you to take the wrong action.

## Local tools in Claude Code

The project-level MCP server exposes native OpenMontage production tools. Use `/openmontage` to work on an existing project, check the installed engines, or review a render. Follow `AGENT_GUIDE.md` and the stage skills for production. See [local setup](docs/claude-code-local.md).

In the renemonster01 edition, use `image_cutout` to prepare transparent layers and `shot_similarity` to flag stills for human review. See [editing examples and optional tools](docs/renemonster01.md).

Cloud X (escenas 3D en la nube con Three.js, sin GPU): see [Archivo Nexo Cloud X](docs/archivo-nexo-cloud-x.md).

## Archivo Nexo Studio

Estándar permanente de producción (factor WOW, perfiles, beats, herramientas, QC, rigor, referencias, decisiones): [`skills/nexo/README.md`](skills/nexo/README.md). Comandos: `/nexo-short`, `/nexo-documental`, `/nexo-reference`, `/nexo-review`, `/nexo-refine`, `/nexo-thumbnail`, `/nexo-publish`. No pidas al usuario preferencias ya registradas ahí. **Studio 3.0** (evolución editorial: psicología y retención, gancho, beats con función emocional, sonido, CTR, verificación, registro histórico de métricas/experimentos/aprendizajes): [`skills/nexo/studio3.md`](skills/nexo/studio3.md); contrato íntegro: [`skills/nexo/contrato-studio3.md`](skills/nexo/contrato-studio3.md); registro: [`skills/nexo/learning/`](skills/nexo/learning/README.md). Todos los `/nexo-*` lo consultan; no reemplaza Studio 2.0 ni Cloud X. Studio 2.0 (flujo automático, selector por beat, Manim, PySceneDetect, diagnóstico): [`skills/nexo/studio2.md`](skills/nexo/studio2.md), [`docs/nexo-studio-2.md`](docs/nexo-studio-2.md); comandos adicionales `/nexo-cinema`, `/nexo-science`, `/nexo-real`, `/nexo-motion`, `/nexo-remaster`, `/nexo-qa`, `/nexo-doctor`, `/nexo-render`, `/nexo-sync` (analiza el MP3 del usuario y sincroniza escenas), `/nexo-flow` (Google Flow, lo genera el usuario), `/nexo-assets` (recepción, revisión e incorporación de imágenes/videos de Flow: `skills/nexo/flow.md`). La narración siempre es el MP3 que entrega el usuario: sin API de voz, sin claves, sin créditos. Verificación: `bash cloud-x/nexo_check.sh`.
