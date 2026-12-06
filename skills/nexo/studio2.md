# Studio 2.0 · flujo compartido de producción (fuente única para los comandos `/nexo-*`)

Las skills no repiten estas reglas: las citan. Complementa `standard.md` (qué es calidad), `tools.md` (herramientas) y `rigor.md` (hechos/licencias). Nada aquí sustituye a OpenMontage: los pipelines, artefactos canónicos, `decision_log`, checkpoints y la elección de runtime del usuario (`AGENT_GUIDE.md`) siguen mandando.

## Flujo automático (los comandos principales lo ejecutan sin pedir al usuario cada herramienta)
0. **Sesión nueva** → `bash cloud-x/nexo_bootstrap.sh` (recupera lo que no persiste; gratuito, tolerante).
1. **Doctor** → `bash cloud-x/nexo_doctor.sh --json > projects/<id>/doctor.json` (≈7 s). Solo lo `OK` es elegible; lo demás se declara como límite. Repite solo si el entorno cambió.
1b. **Narración** → `/nexo-sync`: `python3 cloud-x/tools/nexo_narration.py <mp3> [--script|--srt] --beats beats.json --out projects/<id>/narration.json`. El MP3 del usuario es la fuente oficial (no se regenera ni se procesa).
2. **Beats** → `projects/<id>/beats.md` y `beats.json` (`beats.md` explica verbos/acciones; el JSON alimenta al selector y a la sincronización: cada beat hereda `start/end` de lo narrado).
3. **Selector** → `python3 cloud-x/tools/nexo_select.py projects/<id>/beats.json --main-engine <remotion|hyperframes|ffmpeg> --doctor projects/<id>/doctor.json --md`. Es una **propuesta**: confirma los `kind` inferidos, resuelve banderas y registra en `decision_log` (`render_runtime_selection`) las opciones. El motor principal lo aprobó el usuario en la propuesta (se presentan ambos runtimes, `AGENT_GUIDE.md`); **no lo cambies en silencio**.
4. **Intermedios** (se renderizan aparte y se incorporan al motor aprobado):
   - Manim → MP4: `MANIM=<ruta> ` `manim --renderer cairo --resolution W,H --fps 30 --format mp4 -o x.mp4 escena.py Clase` (plantilla: `cloud-x/studio2/manim/treinta_y_ocho.py`).
   - HyperFrames → WebM con alfa: `cd <proyecto-hf> && npx --yes hyperframes@0.10.4 render --format webm -o x.webm -f 30 -w 3` (plantilla de mecánica: `cloud-x/studio2/hf/index.html`; **no reutilices su apariencia**: cada pieza lleva composición propia, atelier).
   - Three.js / What If → `cloud-x/render.mjs`, `cloud-x/whatif/` solo donde la acción lo justifique.
   - Metraje real → ver "Material auténtico".
   - **Google Flow** (recreaciones generativas puntuales) → `/nexo-flow`: paquete de prompts → **el usuario genera** → `nexo_flow.py import` valida y registra; sin derechos confirmados por el usuario el clip no entra.
5. **Montaje** en el motor aprobado. Si es FFmpeg (o para ensamblar intermedios): `python3 cloud-x/tools/nexo_assemble.py edl.json` — planos que empiezan en las frases (`"beat":"b3"`), voz sin procesar, fondos con ducking, overlays con alfa, clips de Flow validados contra su registro (referencia previa: `cloud-x/studio2/build_demo.sh`). Render por bloques, caché por hash de entrada (no regenerar lo que no cambió).
6. **QA** → `/nexo-qa` (o `nexo_qc.py` + revisión perceptual). **Render final** → `/nexo-render`.

## Material auténtico (procedencia obligatoria)
Primero **`python3 cloud-x/tools/nexo_library.py list`** (biblioteca permanente `cloud-x/library/nasa_svs/`): reutiliza y recupera por hash antes de buscar o descargar duplicados.
Buscar → verificar licencia y hecho → registrar en `REGISTRO_RECURSOS.md` (autor, URL, licencia, modificaciones) → analizar con `python3 cloud-x/qa/nexo_scenes.py <video> --frames --source <URL> --license <texto>` (PySceneDetect; guarda `scenes.json` con SHA-256 y procedencia) → elegir planos por acción, no por palabra clave. Fuentes con acceso automatizado comprobado: DVIDS/NASA/Wikimedia/archive.org (Pexels/Pixabay devuelven 403 a clientes automáticos; usar solo piezas ya descargadas con ficha). Sin licencia verificada, el plano no entra.

## Sonido
**Narración = MP3 del usuario** (decisión vigente en `decisions.md`): se analiza con `python3 cloud-x/tools/nexo_narration.py <mp3> --script guion.txt` (duración, SHA-256, pausas, frases con tiempos; opcional SRT o faster-whisper) y los beats heredan sus tiempos. No se regenera, no se piden claves, no se gasta cuota; la voz no se procesa (solo la ganancia de la masterización final). Sin MP3 aún: todo se prepara salvo el sincronizado y se pide el MP3. Pista de voz siempre separada de música/ambiente/efectos. Capas: ambiente por lugar → música atmosférica baja → foley ligado a acción → silencios intencionales (como el hueco de 0,2 s antes del golpe) → un solo acento fuerte. Los fondos bajan automáticamente bajo la voz (ducking) en `nexo_assemble.py`. Reutiliza stems (`cloud-x/audio/mp_sfx.py`, `cloud-x/studio2/audio_demo.py`). Máster −14 LUFS ±1.

## Etiquetado y honestidad
Recreaciones que puedan confundirse con evidencia → rótulo discreto («imagen ilustrativa», «recreación»). Un gráfico propio cita su fuente. Un storyboard no es un video: no se presenta como entregable.

## Lo que se aprendió de las referencias externas (principios, sin dependencias)
- **Video-Use** (MIT, panel del repositorio): edición guiada por transcripción con marcas por palabra; candidatos de corte en silencios y límites de frase; fundidos de audio cortos en cada corte; **QA «renderizar y mirar el empalme»** (tira de fotogramas en cada corte, hasta 3 correcciones). Aplicado: `nexo_qc.py` + hoja de contactos en cada corte. Su transcripción exige ElevenLabs Scribe (de pago) → no se instala.
- **FireRed OpenStoryline** (Apache-2.0, panel del repositorio): agente LangChain/MCP; segmentación y comprensión de clips; sincronía de cortes con el pulso musical; «Style Skills» reutilizables; transiciones IA de pago. Aplicado como principio: cortes sobre pulso/silencio y estilos guardados como skills. No se instala (necesita claves de LLM y servicios AIGC).
- **Motion Canvas** (MIT): no justificado (ver `decisions.md`).
