---
name: nexo-sync
description: Analiza el MP3 de narración que entrega el usuario (duración, pausas, frases con tiempos, huella SHA-256, loudness) y sincroniza cada beat/escena con lo narrado, sin modificar la voz ni usar APIs. Úsalo al iniciar una producción con MP3 y siempre que cambie la narración.
argument-hint: '<MP3> [guion.txt | SRT] [beats.json]'
---

Lee `skills/nexo/studio2.md` y `skills/nexo/decisions.md` (decisión de narración).

1. **No** pidas claves ni generes voz: el MP3 es la fuente oficial. Conserva el original intacto y anota su SHA-256.
2. `python3 cloud-x/tools/nexo_narration.py <mp3> [--script guion.txt | --srt x.srt | --whisper tiny] --beats beats.json --out projects/<id>/narration.json`. Prioridad de método: SRT del usuario (exacto) > guion alineado a pausas (1:1 si coincide el nº de frases) > faster-whisper (instalación gratuita bajo demanda, modelo pequeño) > reparto estimado (se marca `estimado`: confirma los empalmes).
3. Revisa avisos: `beats≠frases`, método estimado, pico ≈ 0 dBFS (no se corrige). Cada beat conserva `start/end`; las escenas **empiezan en el inicio de la frase que ilustran** y los cambios de herramienta caen en pausas o en verbos de acción.
4. Con `narration.json` listo, continúa con el selector (`studio2.md`) y el montaje (`nexo_assemble.py`). Si cambia el MP3 (otro SHA-256), vuelve a sincronizar y re-renderiza solo los bloques afectados.
5. Informa: duración, nº de frases/pausas, método, advertencias y qué beats quedaron sincronizados 1:1.

**Studio 3.0 (automático): consulta `skills/nexo/studio3.md` (contrato íntegro en `skills/nexo/contrato-studio3.md`) además de lo anterior; alinea **cada frase** con su tiempo exacto (SRT/guion del usuario primero, whisper solo a demanda), conserva el SHA-256 y verifica que la duración final del montaje = la del MP3 (§0, §8). Los beats heredan `start/end` y reciben los campos del §3; marca la curva T/D/C y el gancho (primeros 3 s / 30 s).**

Encargo: $ARGUMENTS

**Paso 0 obligatorio (Studio 3.0):** `python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` (rc 2 = bloqueo) y sigue `skills/nexo/creative-gate.md`: sin pipelines alternativos, `kind`/`engine_planned` por beat, `nexo_creative_lint.py` + revisión visual, QA técnico y creativo por separado.
