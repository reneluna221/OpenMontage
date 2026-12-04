# Archivo Nexo · Cloud X (escenas 3D en la nube)

Cloud X renderiza escenas 3D originales **sin GPU ni PC local**: Three.js en Chromium headless (WebGL2 por software, SwiftShader) → fotogramas JPEG → FFmpeg. Sirve para acciones, cambios de escala y revelaciones que no se logran con fotos 2.5D ni con isométrico. Remotion y FFmpeg siguen siendo el camino para texto, mapas, fotos y montaje.

## Estado y criterio de uso
- `industrial_test` está **aprobada** por Archivo Nexo como componente reutilizable y referencia creativa (acción en primer plano → macro con clic sincronizado → apertura a la línea completa). No se vuelve a renderizar ni a probar; se reutiliza como base para escenas nuevas.
- Three.js es una **capacidad adicional**, no el estilo obligatorio: se elige por función en el plano, junto a Remotion, FFmpeg, HyperFrames, fotos, mapas y metraje real.

## Arranque y render (Cloud, sesión Linux limpia)
```bash
bash cloud-x/bootstrap.sh                                    # npm ci (three 0.170.0, playwright 1.63.0) + prueba WebGL2
python3 cloud-x/audio/industrial_test.py cloud-x/out/industrial_test_raw.wav
ffmpeg -y -i cloud-x/out/industrial_test_raw.wav -af loudnorm=I=-16:TP=-1.5:LRA=7 -ar 48000 cloud-x/out/industrial_test.wav
cd cloud-x && npm run render:industrial                      # → out/CLOUD_X_PRUEBA_INDUSTRIAL_9x16.mp4 (1080×1920, H.264/AAC, faststart)
```
Pruebas rápidas de fotogramas: `node render.mjs industrial_test --test 0.2,5.0,12.9 --workers 3` (JPEG en `frames/industrial_test/`). Consulta de valores de la escena: `node render.mjs industrial_test --eval "window.TLinfo.palletAt(1.2)"`.
Coste medido: unos 0,4–0,5 fotogramas/s con 4 trabajadores a 1080×1920 (13 s ≈ 15–18 min en 4 núcleos). Los MP4 y los fotogramas no se versionan (`cloud-x/out/`, `cloud-x/frames/` están en `.gitignore`); los entregables pesados van a `projects/<nombre>/`.

## Estructura
- `cloud-x/render.mjs`: renderizador determinista por fotograma (`window.renderAt(t)`), paralelo, con mezcla de audio opcional.
- `cloud-x/scenes/<escena>/{index.html, scene.js, timeline.json}`: escena editable; `timeline.json` es la fuente única de tiempos para imagen y sonido.
- `cloud-x/audio/<escena>.py`: audio sintetizado (sin muestras de terceros) con eventos tomados de `timeline.json`.
- `cloud-x/CREDITS.md`: autor, fuente y licencia de cada recurso; `cloud-x/DECISIONS.md`: elección de motor.

## Reglas para escenas nuevas
Vertical nativo, acción desde el primer segundo, cámara que explica (detalle → conjunto), clic/efecto sincronizado con la acción real, ambiente por lugar, voz al frente cuando exista narración (MP3 del usuario). Manrope/Inter, rótulos dentro de la zona segura y aviso discreto de recreación. Antes de incorporar un repositorio externo: revisar licencia, dependencias y scripts, fijar versión y aislarlo en `cloud-x/`.

## Integraciones externas (estado, Cloud, $0)
Todas fijadas por commit en `cloud-x/ext/external.lock` (se descargan con `bash cloud-x/ext/fetch.sh`, sin ejecutar sus scripts) y verificadas en una sola pasada con `bash cloud-x/smoke.sh` (≈40 s, 9 comprobaciones). Nada de esto sustituye a Remotion ni a FFmpeg.

| # | Integración | Estado | Qué aporta a Archivo Nexo | Cómo usarla |
|---|---|---|---|---|
| 1 | **ANVEAI motion-pack** (MIT; medios CC0) | Integrada parcialmente | 356 sonidos CC0 (clic de encaje `snd.hw.click_latch`, ambientes, metal, hum), linter de reglas de gancho/zona segura/sonido/ritmo. **No** su renderizador: exige GPU real y se niega a renderizar con WebGL por software. | `python3 cloud-x/audio/mp_sfx.py list --q latch` · `place(buf, sr, id, at, gain_db)` en mezclas · `bash cloud-x/qa/mp_lint.sh render.mp4 proof-clip` |
| 2 | **Idea-to-3D** (MIT; activos CC0 Kenney/Quaternius) | Integrada | Escenas 3D con personajes que caminan, robot animado, ciudad, coches y cámara dirigida (Director) + auditoría de cinematografía. Vertical nativo. | `node ext/vendor/idea-to-3d/skills/idea-to-3d/scripts/scaffold.mjs work/mi_escena --scene scene.js` · `node render.mjs work/mi_escena --driver i3d --duration 19 --fps 30 --size 1080x1920` |
| 3 | **HyperFrames** (instalado, v0.10.4) | Integrada con paquete propio | Superposiciones de marca en HTML+GSAP con **transparencia** (rótulo de dato, título cinético, tarjeta final), sin WebGL: 4 s en ≈20 s. | `bash cloud-x/hf/render_overlay.sh lower-third` · `bash cloud-x/hf/composite.sh base.mp4 overlay.webm salida.mp4 1.5` |
| 4 | **Quaternius Universal Animation Library** | Pendiente de descarga manual | Se distribuye solo por itch.io/Patreon (descarga interactiva); no se automatiza ni se elude. Hosts `quaternius.com` ya permitidos en el entorno. | Descargar el GLB "Standard" (CC0) y revisarlo con `python3 cloud-x/tools/glb_info.py archivo.glb` |
| 5 | **Poly Haven** (CC0) y **Khronos glTF-Sample-Assets** | Integrados | HDRI, texturas PBR y modelos (Poly Haven); modelos animados y de producto con **filtro de licencia** (Khronos). | `python3 cloud-x/ext/polyhaven.py list --type hdris --q factory` / `get <id> --res 1k` · `bash cloud-x/ext/fetch_gltf.sh Fox ToyCar` |
| 6 | **What If Video Kit** (MIT) | Integrada | Simulaciones de fenómenos (tornado, tsunami, sismo, volcán, incendio, impacto…), fuerzas, destrucción, ciudades y multitudes, HUD 9:16, exportador. Requiere three r149, que se toma de npm (no de CDN). | `bash cloud-x/whatif/scaffold.sh tsunami "Tsunami"` y luego `cd cloud-x/work/tsunami && node tools/shoot.mjs 5 12 --w=540 --h=960` |
| 7 | **Cinematic 3D Video** (MIT) | Integrada | Renderizador determinista (WebGL por software, trabajadores en paralelo, supersampling, alfa), plantilla `starter` y recetas de cámara: revelaciones de logo/título, turntable de producto, fly-through. | `node ext/vendor/cinematic-3d-video/scripts/render.mjs ESCENA.html --root DIR --gl software --size 1080x1920 --workers 4 --out salida.mp4` |
| 8 | **Motion Canvas** | No integrada | Sin capacidad diferenciada: Remotion/HyperFrames ya cubren la animación 2D narrada, y el laboratorio de motion-pack midió que no aporta frente a ellos. Se reevalúa si surge una necesidad concreta (p. ej. su editor para animación vectorial interactiva). | — |

### Qué usar cuándo
- **Rótulos, datos, títulos, tarjeta final** → HyperFrames (alfa) o Remotion. **Fotos, mapas, montaje** → Remotion/FFmpeg.
- **Maquinaria, macro, acción a medida** → Three.js directo (`render.mjs <escena>`; caro: ≈0,45 fotogramas/s a 1080×1920 con 4 núcleos).
- **Ciudad/personajes/cámara dirigida, rápido** → Idea-to-3D (low-poly; 6 fotogramas a 540×960 en ≈10 s).
- **Logo reveal, turntable, fly-through** → Cinematic 3D Video. **Fenómenos naturales y simulación** → What If Video Kit.
- **Sonido** → `mp_sfx.py` (CC0) + síntesis propia (`audio/*.py`). **Control de calidad** → `qa/mp_lint.sh`.
- Ningún motor 3D es obligatorio: se elige por función en el plano; el 3D por software es lento, úsese donde la acción lo justifique.

### Aprendizajes del linter (aplicar de aquí en adelante)
Zona segura de Shorts medida por motion-pack: x 60–960 y y 140–1540 (y 269–1248 si el video irá a varias plataformas); masterizar a −14 LUFS ±0,5 (la prueba industrial aprobada quedó en −17,3); en el primer fotograma el sujeto debe contrastar ≥3:1 con el fondo. Estos criterios aplican a producciones nuevas; la prueba industrial aprobada no se toca.

### Cambios de entorno hechos en esta sesión
Se añadieron al entorno `archivo-nexo` los hosts `quaternius.com`, `polyhaven.com`, `api.polyhaven.com` y `dl.polyhaven.org` (aprobado por el usuario). Los renders de HyperFrames descargan Manrope/Inter de Google Fonts a su caché en el primer uso.
