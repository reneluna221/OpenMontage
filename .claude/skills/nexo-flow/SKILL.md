---
name: nexo-flow
description: Integración con Google Flow (Veo) para recreaciones generativas puntuales de Archivo Nexo: prepara el paquete de prompts por beat, el usuario genera los clips con sus créditos y Claude los valida, registra y monta con rotulado y derechos confirmados. Úsalo solo cuando no haya material auténtico ni animación propia que resuelva el beat.
argument-hint: '<proyecto o beats.json> [short|documentary]'
---

Lee `skills/nexo/standard.md`, `skills/nexo/rigor.md`, `skills/nexo/studio2.md` y la decisión de Flow en `skills/nexo/decisions.md`.

**Principios:** Flow se opera en la web por el usuario con sus créditos; Claude **no** lo automatiza ni gasta créditos. Un clip de Flow es una **recreación generativa**: acento breve (planos de 3–8 s), nunca evidencia, nunca el grueso del documental, nada de personas reales identificables, texto o logos; lleva SynthID invisible de Google.

1. Selecciona beats con el selector (`kind: recreation`, o alternativas `flow` marcadas). Pregunta al usuario solo si dudas de que haga falta Flow; antes agota `/nexo-real`, `/nexo-motion`, `/nexo-science`.
2. `python3 cloud-x/tools/nexo_flow.py pack beats.json --profile short|documentary --out projects/<id>/flow_pack.md`; **afina cada prompt** (sujeto + acción + cámara + luz + ambiente; estilo Nexo carbón/crema/rojo; continuidad con el plano previo; negativos). Entrega el paquete al usuario con la lista de nombres de archivo esperados (`flow_<shot>_v<N>.mp4`). Termina el turno: espera sus clips.
3. Al recibirlos: `python3 cloud-x/tools/nexo_flow.py import <clip> --shot <id> --prompt "…" --rights-confirmed "<plan y fecha que el usuario confirme>"`. Sin esa confirmación del usuario el clip queda `PENDIENTE` y el montaje lo rechaza. Revisa avisos (orientación, resolución < perfil → acento, cortes internos, audio descartado).
4. Elige variante por continuidad y claridad de la acción; recorta al plano útil; descarta artefactos (manos, anatomía, intersecciones, texto ilegible). Si ninguna variante sirve, pide otra ronda concreta o degrada a composición propia, sin sustituir en silencio.
5. Montaje con `nexo_assemble.py` (campo `flow_registry` de la EDL): rotula «recreación» de forma discreta y registra el uso en `REGISTRO_RECURSOS.md` (herramienta, fecha, prompt, plan declarado por el usuario). Declara contenido sintético al publicar (`/nexo-publish`).

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; los clips originales que adjunta el usuario se aprovechan primero; no se generan clips ni se consumen créditos sin autorización; toda recreación que pueda confundirse con evidencia se identifica (§0, §6).**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
