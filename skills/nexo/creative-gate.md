# Compuerta creativa y de cumplimiento (Studio 3.0 · obligatoria en Shorts y documentales)

Un MP4 técnicamente válido **no** es un video creativamente aprobado. Este archivo hace efectivo lo ya prometido en `studio3.md` y `standard.md`; no crea otro estándar.

## 0. Nivel creativo único
Short y documental comparten el mismo nivel de elaboración: **microsecuencias conectadas con mecanismos, material auténtico, objetos con acción y datos sincronizados con la voz**. Formato y duración cambian la cadencia (Short: algo nuevo cada 2–4 s; documental: una microsecuencia horizontal por idea, sin entornos > ~20 s), nunca la ambición artística. Quien produce un documental parte del nivel de los mejores Shorts (`componentes.md`).

## 1. Preflight (antes de CADA producción)
`python3 cloud-x/tools/nexo_preflight.py --project projects/<id>` → rama, commit, SHA-256 del estándar y si está integrado en `main`. Rc 2 = **BLOQUEO**: el checkout no contiene el estándar; no se produce hasta resolverlo (rama/PR correcto o autorización del usuario). El `PREFLIGHT.json` se conserva en el proyecto y se cita en el reporte final.

## 2. Flujo obligatorio y prohibición de pipelines alternativos
Orden fijo: preflight → `nexo_doctor.sh` → `nexo_narration.py` → `beats.json` con **`kind` y `engine_planned` en cada beat** → `nexo_select.py` → intermedios (`/nexo-real`, `/nexo-science`, `/nexo-motion`, `/nexo-cinema`, Flow vía `/nexo-assets`) → `nexo_assemble.py` → QA técnico → QA creativo → `/nexo-render`.
- Prohibido construir un pipeline propio que reemplace a estos pasos (scripts ffmpeg/cairo sueltos como motor principal). Se pueden escribir **intermedios** y utilidades; el montaje y la selección pasan por las herramientas existentes.
- Si una herramienta no basta, se registra en `decision_log` («bloqueo» o «extensión») **antes** de usar otra. Una extensión conserva las entradas/salidas del flujo (EDL, `beats.json`).
- Prohibido degradar en silencio: cambiar animación planificada por foto con zoom, o un motor por otro, exige entrada en `substitutions` (`decision_log_id`) y aviso al usuario. **Si los recursos impiden alcanzar el estándar, se registra el bloqueo y se informa; no se entrega un MP4 «suficiente».**
- Herramientas a comprobar con el doctor y usar cuando sean pertinentes: Remotion (+plugin oficial), HyperFrames, Manim, Three.js, Playwright MCP, FFmpeg/FFprobe, Faster-Whisper, Sharp, FLUX, Depth Anything, ANGLE. Lo no operativo se declara como límite en el reporte; no se sustituye callando.

## 3. QA en dos informes separados
**A. QA TÉCNICO (medido, automatizable):** `nexo_qc.py` (resolución, fps, LUFS −14±1, pico ≤ −1 dBFS, duración = MP3), `nexo_frames.py` (parpadeos, duplicados, PTS). Dice «técnicamente válido» y nada más.
**B. QA CREATIVO (dos partes, nunca mezcladas con A):**
1. *Estructural automático* — `python3 cloud-x/qa/nexo_creative_lint.py edl.json --profile short|documentary [--reference <capítulo>]` sobre el manifiesto de montaje (`nexo_assemble.py` o el EDL del proyecto: id, t0, t1, capítulo, beat, tipo, movimiento, motor planificado/usado, asset, `transformation`). Umbrales por defecto (documental / Short): fotos consecutivas ≤ 2 / 1 · foto y zoom-paneo ≤ 25 % / 15 % del tiempo · mismo asset ≤ 2 / 1 usos por capítulo · 100 % de beats con `kind` y `engine_planned` · 0 sustituciones sin registro · ningún tramo > 8 s / 4 s sin **transformación declarada** · densidad de transformaciones de cada capítulo ≥ 70 % de la del capítulo de referencia (piloto vs. resto).
2. *Revisión visual obligatoria (no automatizable)* — hojas de contactos por capítulo (≥ 1 cada 10 s) y revisión de: correspondencia semántica voz↔imagen, si cada animación **explica** (no decora), dirección de arte (sin figuras geométricas infantiles, fondos planos ni texto como sustituto), honestidad de etiquetas (REAL/ESQUEMA/RECREACIÓN), paridad con la referencia.
**Regla de transformación:** el zoom, el paneo, el parallax y la diferencia entre fotogramas **no** son transformación ni acción narrativa. Solo cuenta lo que el plano **declara** (qué cambia y qué explica: capas que se abren, magnitudes que se comparan, objeto deformado, flujo de dinero, cuenta atrás ligada a la voz) y un revisor humano confirma.
El script nunca imprime «aprobado»: la aprobación creativa es del usuario y se registra en `decision_log`.

## 4. Fuentes editables y componentes reutilizables (sin media pesada en git)
`python3 cloud-x/tools/nexo_snapshot.py projects/<id>` copia a `productions/<id>/` solo fuentes ligeras (scripts, composiciones, beats, EDL, decision_log, manifiestos ≤ 256 KiB) y escribe `production.manifest.json` con SHA-256 de todo (lo pesado queda referenciado, no copiado). Los componentes de mecanismo que funcionen (corte de planeta, comparación de esferas, deformación, cuenta atrás, cadena de dependencias) se extraen a `cloud-x/components/<nombre>/` con un `README` de parámetros; los recursos públicos grandes se recuperan por manifiesto (`nexo_library.py` y biblioteca NASA SVS de la rama de «La tormenta solar», aún no integrada). Se consulta `componentes.md` antes de animar.
