# Archivo Nexo Studio · estándar de producción (Cloud X)

Punto de entrada único de la metodología permanente. Todos los comandos `/nexo-*` leen estos archivos; no repitas aquí lo que ya vive en `AGENT_GUIDE.md` ni en `docs/archivo-nexo-cloud-x.md` (herramientas).

| Archivo | Contenido |
|---|---|
| [standard.md](standard.md) | Estándar creativo central: factor WOW, prohibiciones, identidad, autonomía. **Léelo primero.** |
| [profiles.md](profiles.md) | Perfiles NEXO SHORT (1080×1920) y NEXO DOCUMENTARY (1920×1080) |
| [beats.md](beats.md) | De narración a beats audiovisuales (verbos, acciones, causas) |
| [tools.md](tools.md) | Qué herramienta resuelve cada beat, costes y límites reales |
| [qc.md](qc.md) | Control de calidad ligero y cómo informar (medido / revisado / no comprobado) |
| [rigor.md](rigor.md) | Hechos, licencias, recreaciones, contenido sintético, voz |
| [references.md](references.md) | Biblioteca de referencias aprobadas y rechazadas, con notas concretas |
| [library.md](library.md) | Biblioteca creativa reutilizable y cómo incorporar recursos |
| [flow.md](flow.md) | Recursos generativos de Google Flow que genera el usuario: pedido, nombres, recepción, revisión, uso |
| [decisions.md](decisions.md) | Decisiones aprobadas que persisten entre sesiones |
| [studio3.md](studio3.md) | **Studio 3.0 (léelo tras `standard.md`)**: psicología y retención, gancho, beats con función emocional, sonido, CTR/conversión, verificación, QC de fotogramas, mejora continua |
| [contrato-studio3.md](contrato-studio3.md) | Contrato maestro Studio 3.0, texto íntegro (fuente de autoridad; no se edita) |
| [learning/](learning/README.md) | Registro histórico: `metrics.csv`, `experiments.md`, `learnings.md` (solo datos reales) |
| [studio2.md](studio2.md) | **Flujo compartido Studio 2.0**: doctor → beats → selector → intermedios → QA → render; material auténtico, sonido, etiquetado |

## Comandos (skills de Claude Code en `.claude/skills/`)
`/nexo-short` · `/nexo-documental` · `/nexo-reference` · `/nexo-review` · `/nexo-refine` · `/nexo-thumbnail` · `/nexo-publish`
Studio 2.0: `/nexo-cinema` · `/nexo-science` · `/nexo-real` · `/nexo-motion` · `/nexo-remaster` · `/nexo-qa` · `/nexo-doctor` · `/nexo-render` · `/nexo-sync` (narración → tiempos) · `/nexo-flow` (pack de prompts, opcional) · `/nexo-assets` (recepción/revisión de lo generado en Flow) (ver `docs/nexo-studio-2.md`)

Iniciar un Short: `/nexo-short <MP3 de la narración> <tema o guion>`. Iniciar un documental: `/nexo-documental <MP3(s) por capítulo> <tema>`.
**Studio 3.0 es el estándar predeterminado de todo lo de Archivo Nexo, sin necesidad de invocarlo** (ver `studio3.md`, «Aplicación predeterminada»). Es una capa editorial sobre Studio 2.0/Cloud X: el flujo técnico no cambia. Registrar/consultar aprendizajes: `python3 cloud-x/tools/nexo_learn.py summary|validate`. Verificar que todo está en su sitio: `bash cloud-x/nexo_check.sh`. Herramientas de Cloud X: `docs/archivo-nexo-cloud-x.md`.
Codex y otros agentes sin comandos: leer `standard.md`, `profiles.md` y el `SKILL.md` del comando equivalente como procedimiento.
