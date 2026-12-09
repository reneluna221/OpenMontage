# OpenMontage

**MANDATORY: Read `AGENT_GUIDE.md` before responding to ANY user message.**

Do not act on the user's request until you have read AGENT_GUIDE.md.
It contains routing rules that determine your first action based on what the user asked.
Skipping it WILL cause you to take the wrong action.

All operating instructions are in AGENT_GUIDE.md; the binding Archivo Nexo default below only points there and to `skills/nexo/`.

## Archivo Nexo Studio 3.0 — estándar predeterminado (siempre vigente)

**ESTÁNDAR PREDETERMINADO Y OBLIGATORIO — Archivo Nexo Studio 3.0.** Rige **siempre** y de forma automática, sin que el usuario escriba «Studio 3.0», mencione su versión, use un comando `/nexo-*` ni vuelva a entregar el contrato. En este repositorio toda producción o actividad editorial se asume de Archivo Nexo, salvo que el usuario indique expresamente otro proyecto. Aplica a: documentales, Shorts, tráileres y minidocumentales; guiones, investigación y selección de temas; psicología del espectador y análisis de datos; narración, retención y diseño sonoro; animaciones, imágenes y producción cinematográfica; miniaturas, títulos, CTR y conversión; correcciones, remasterizaciones y control de calidad; publicación, métricas y aprendizaje continuo. Una petición en lenguaje natural («hazme un documental sobre…», «mejora este título», «¿qué tema sigue?») se enruta igual: **antes de actuar** lee `skills/nexo/README.md` → `standard.md` → `studio3.md` (contrato íntegro en `contrato-studio3.md`), consulta `skills/nexo/decisions.md` y `skills/nexo/learning/`, y aplica el procedimiento del comando `/nexo-*` equivalente (`.claude/skills/nexo-*/SKILL.md`) como guía aunque no se haya invocado. Studio 3.0 **complementa** Studio 2.0 y Cloud X: no elimina ninguna capacidad ni decisión previa. No pidas preferencias ya registradas. Las decisiones, aprendizajes y métricas se acumulan en esos archivos (se registran al aprobarse, sin recordatorios) y se heredan en cada sesión. Límites que no cambian: presupuesto $0, narración = MP3 del usuario, sin inventar métricas/citas/estudios, push solo con autorización, nunca merge a `main` sin aprobación. Antes de producir, ejecuta `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` y cumple `skills/nexo/creative-gate.md` (sin pipelines alternativos; `nexo_assemble.py` ejecuta la compuerta; lint creativo + revisión visual obligatoria): aplica a Shorts, documentales, minidocumentales, tráileres y remasterizaciones, también si el usuario lo pide en lenguaje natural, en Claude o en Codex.

Archivo Nexo Studio: lee `skills/nexo/README.md` (estándar creativo, perfiles, QC, decisiones aprobadas; **Studio 3.0**: `skills/nexo/studio3.md`, contrato íntegro en `contrato-studio3.md`, registro de métricas/experimentos/aprendizajes en `skills/nexo/learning/`) antes de producir contenido para el canal.
