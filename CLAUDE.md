# OpenMontage

**MANDATORY: Read [`AGENT_GUIDE.md`](AGENT_GUIDE.md) before responding to ANY user message.**

Do not act on the user's request until you have read AGENT_GUIDE.md.
It contains routing rules that determine your first action based on what the user asked.
Skipping it WILL cause you to take the wrong action.

## Archivo Nexo Studio 3.0 — estándar predeterminado (siempre vigente)

**ESTÁNDAR PREDETERMINADO Y OBLIGATORIO — Archivo Nexo Studio 3.0.** Rige **siempre** y de forma automática, sin que el usuario escriba «Studio 3.0», mencione su versión, use un comando `/nexo-*` ni vuelva a entregar el contrato. En este repositorio toda producción o actividad editorial se asume de Archivo Nexo, salvo que el usuario indique expresamente otro proyecto. Aplica a: documentales, Shorts, tráileres y minidocumentales; guiones, investigación y selección de temas; psicología del espectador y análisis de datos; narración, retención y diseño sonoro; animaciones, imágenes y producción cinematográfica; miniaturas, títulos, CTR y conversión; correcciones, remasterizaciones y control de calidad; publicación, métricas y aprendizaje continuo. Una petición en lenguaje natural («hazme un documental sobre…», «mejora este título», «¿qué tema sigue?») se enruta igual: **antes de actuar** lee `skills/nexo/README.md` → `standard.md` → `studio3.md` (contrato íntegro en `contrato-studio3.md`), consulta `skills/nexo/decisions.md` y `skills/nexo/learning/`, y aplica el procedimiento del comando `/nexo-*` equivalente (`.claude/skills/nexo-*/SKILL.md`) como guía aunque no se haya invocado. Studio 3.0 **complementa** Studio 2.0 y Cloud X: no elimina ninguna capacidad ni decisión previa. No pidas preferencias ya registradas. Las decisiones, aprendizajes y métricas se acumulan en esos archivos (se registran al aprobarse, sin recordatorios) y se heredan en cada sesión. Límites que no cambian: presupuesto $0, narración = MP3 del usuario, sin inventar métricas/citas/estudios, push solo con autorización, nunca merge a `main` sin aprobación.

## Local tools in Claude Code

The project-level MCP server exposes native OpenMontage production tools. Use `/openmontage` to work on an existing project, check the installed engines, or review a render. Follow `AGENT_GUIDE.md` and the stage skills for production. See [local setup](docs/claude-code-local.md).

In the renemonster01 edition, use `image_cutout` to prepare transparent layers and `shot_similarity` to flag stills for human review. See [editing examples and optional tools](docs/renemonster01.md).

Cloud X (escenas 3D en la nube con Three.js, sin GPU): see [Archivo Nexo Cloud X](docs/archivo-nexo-cloud-x.md).

## Archivo Nexo Studio

Estándar permanente de producción (factor WOW, perfiles, beats, herramientas, QC, rigor, referencias, decisiones): [`skills/nexo/README.md`](skills/nexo/README.md). Comandos: `/nexo-short`, `/nexo-documental`, `/nexo-reference`, `/nexo-review`, `/nexo-refine`, `/nexo-thumbnail`, `/nexo-publish`. No pidas al usuario preferencias ya registradas ahí. **Studio 3.0** (evolución editorial: psicología y retención, gancho, beats con función emocional, sonido, CTR, verificación, registro histórico de métricas/experimentos/aprendizajes): [`skills/nexo/studio3.md`](skills/nexo/studio3.md); contrato íntegro: [`skills/nexo/contrato-studio3.md`](skills/nexo/contrato-studio3.md); registro: [`skills/nexo/learning/`](skills/nexo/learning/README.md). Todos los `/nexo-*` lo consultan; no reemplaza Studio 2.0 ni Cloud X. Studio 2.0 (flujo automático, selector por beat, Manim, PySceneDetect, diagnóstico): [`skills/nexo/studio2.md`](skills/nexo/studio2.md), [`docs/nexo-studio-2.md`](docs/nexo-studio-2.md); comandos adicionales `/nexo-cinema`, `/nexo-science`, `/nexo-real`, `/nexo-motion`, `/nexo-remaster`, `/nexo-qa`, `/nexo-doctor`, `/nexo-render`, `/nexo-sync` (analiza el MP3 del usuario y sincroniza escenas), `/nexo-flow` (Google Flow, lo genera el usuario), `/nexo-assets` (recepción, revisión e incorporación de imágenes/videos de Flow: `skills/nexo/flow.md`). La narración siempre es el MP3 que entrega el usuario: sin API de voz, sin claves, sin créditos. Verificación: `bash cloud-x/nexo_check.sh`.
