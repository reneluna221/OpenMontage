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
