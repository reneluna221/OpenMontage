# Selección de herramientas por beat (costes y límites reales)

Elige por **función narrativa**, sin porcentajes obligatorios y sin imponer un estilo. Primero lo que ya existe: pipelines de `pipeline_defs/` (`cinematic`, `hybrid`, `animation`, `character-animation`, `documentary-montage`, `animated-explainer`), Remotion, HyperFrames, FFmpeg y lo integrado en `cloud-x/`. Detalle de comandos: `docs/archivo-nexo-cloud-x.md`.

| Necesidad del beat | Herramienta | Coste / límite medido |
|---|---|---|
| Visualización científica/de magnitud (tiempos, escalas, ondas, mecanismos) | Manim CE (`cloud-x/studio2/manim/`), Cairo/CPU | 6,5 s de animación ≈ 6 s de render |
| Análisis de escenas/planos de referencias y metraje | PySceneDetect (`cloud-x/qa/nexo_scenes.py`) | segundos por minuto de video, CPU |
| Rótulos, datos, títulos, tarjeta final con transparencia | HyperFrames (`cloud-x/hf/`), o Remotion | 4 s en ≈20 s (CPU, sin WebGL) |
| Texto, mapas, fotos, composición multicapa, montaje, subtítulos | Remotion + FFmpeg | estándar del proyecto; render por bloques en paralelo |
| Acción 3D a medida (maquinaria, macro, objetos desensamblados) | Three.js (`cloud-x/render.mjs`, referencia `scenes/industrial_test`) | ≈0,45 fotogramas/s a 1080×1920 con 4 núcleos: úsalo donde la acción lo justifique |
| Personas/personajes que caminan, ciudad, cámara dirigida, rápido | Idea-to-3D (`render.mjs --driver i3d`) | ligero (6 fotogramas a 540×960 en ≈10 s). Estética low-poly por defecto: adáptala (luz, mood, ensamblaje de escenas propias); no la impongas |
| Revelación de logo/título, turntable de producto, fly-through | Cinematic 3D Video | WebGL por software; 3 fotogramas a 540×960 en ≈5 s |
| Fenómenos naturales, desastres, fuerzas, multitudes, destrucción | What If Video Kit | three r149 desde npm; fotograma ≈2 s a 540×960 |
| Modelos, HDRI, texturas | Poly Haven (CC0), Khronos glTF (filtro de licencia), Kenney/RobotExpressive (en Idea-to-3D) | descarga selectiva; nada de bibliotecas completas |
| Animación 2D/ilustración vectorial, mocap de puppet | `ink-theater`, `animation`, `character-animation` (ya en el repo) | según su skill |
| Metraje y fotos auténticos | Wikimedia/NASA/archive.org (Pexels/Pixabay devuelven 403 a clientes automáticos) | Wikimedia limita descargas (429): rondas pacientes, un archivo cada vez |
| Sonido | `cloud-x/audio/mp_sfx.py` (CC0) + síntesis propia (`cloud-x/audio/*.py`) | −14 LUFS ±1 |
| IA generativa de imagen/video | Solo con proveedor compatible y **$0**; si no, no se usa | no hay uno verificado: no asumirlo |

Reglas de decisión:
- Three.js y cada motor son **capacidades adicionales**. HyperFrames no es solo para títulos; Remotion/FFmpeg siguen siendo la base de montaje.
- Para cada decisión de motor, registra en `decision_log` (categoría `render_runtime_selection`) las opciones consideradas. Archivo Nexo autoriza elegir por función (ver `decisions.md`); si cambia un motor aprobado a mitad de producción, re-regístralo y avisa.
- Técnica **nueva**: una sola prueba corta y representativa antes de comprometer un render largo. Técnica **aprobada**: produce directo y haz QC interno.
- Limitaciones vigentes: el 3D por software es caro; el renderizador de ANVEAI motion-pack exige GPU (solo se usa su sonido, linter y patrones); Quaternius UAL pendiente de que el usuario aporte el GLB (no bloquea); Motion Canvas pospuesto; no hay voz sintética (el usuario aporta los MP3).
