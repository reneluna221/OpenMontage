# Cloud X · Registro de recursos, licencias y divulgación

## Escena `industrial_test` (prueba industrial 9:16, 13 s)
Toda la imagen es **generada por código** (geometría procedural y texturas de lienzo con semilla fija). No usa fotografía, video ni modelos de terceros. Es una **recreación 3D original**; en pantalla aparece el aviso discreto "Recreación original · animación 3D" (0,3–2,3 s). Divulgación al publicar: contenido sintético/animación por computadora.

| Recurso | Uso | Autor / fuente | Versión | Licencia |
|---|---|---|---|---|
| Three.js (`three`) | Motor 3D, `RoundedBoxGeometry`, `EffectComposer`, `UnrealBloomPass`, `BokehPass`, `RoomEnvironment` | mrdoob y colaboradores · https://github.com/mrdoob/three.js | 0.170.0 (fijada en package-lock.json) | MIT |
| Playwright | Chromium headless para renderizar fotogramas | Microsoft · https://github.com/microsoft/playwright | 1.63.0 (fijada) | Apache-2.0 |
| FFmpeg | Codificación H.264/AAC | https://ffmpeg.org | 6.1.1 (sistema) | LGPL/GPL según build |
| Manrope (700) | Rótulo "ENCAJE" | Mikhail Sharanda · fonts/Manrope_LICENSE_OFL.txt | @fontsource | SIL OFL 1.1 |
| Inter (Regular) | Subrótulos y aviso | Rasmus Andersson · fonts/Inter_COPYRIGHT.txt | 4.x | SIL OFL 1.1 |
| Audio (ambiente, servos, clic, música mínima) | Sintetizado con numpy/scipy (`audio/industrial_test.py`) | Archivo Nexo Studio | — | Sin material de terceros |

## Catálogo evaluado y NO incorporado en esta primera entrega
HyperFrames, ANVEAI Motion Pack, Idea-to-3D, What If Video Kit, Cinematic 3D Video, Motion Canvas, Quaternius Universal Animation Library, Poly Haven, Khronos glTF-Sample-Assets. Ninguno hizo falta para esta escena (sin personajes, HDRI ni modelos externos). Antes de incorporar cualquiera: revisar licencia del proyecto y de cada recurso, fijar versión/commit y aislarlo en `cloud-x/`.

## Verificación del MP4 de prueba (`CLOUD_X_PRUEBA_INDUSTRIAL_9x16.mp4`)
1080×1920, 30 fps, 390 fotogramas, H.264 High yuv420p, AAC 48 kHz estéreo, 13,000 s, faststart (moov antes de mdat). Mezcla −17,3 LUFS integrado, pico −1,3 dBFS. Ubicación pesada (no versionada): `projects/cloud-x-prueba-industrial/` y `cloud-x/out/`.

## Integraciones externas (ver `ext/external.lock` para commits)
| Integración | Licencia del código | Licencia de los recursos que se usan | Notas |
|---|---|---|---|
| ANVEAI/motion-pack @33f36b3 | MIT | Sonidos y música CC0 1.0 (LICENSE-MEDIA); fuentes OFL | Registro de uso: `out/sfx_used.json` (lo escribe `audio/mp_sfx.py`). Terceros en su THIRD_PARTY.md. |
| jackywest/idea-to-3d @9bb6749 | MIT | Kenney (ciudad, coches, personajes, kit espacial) CC0; RobotExpressive (T. Laulhé/Quaternius, D. McCurdy) CC0 | three r181 vendorizado MIT. Las escenas se generan en `work/` (no versionado). |
| cumalibilgic/cinematic-3d-video @b23ca1e | MIT | — | three r170 vendorizado MIT; 0 dependencias npm. |
| SnoochiMink/what-if-video-kit @13c1337 | MIT | — | Usa three r149 (MIT) desde npm (`ext/npm`). Las guías de "eventos reales" exigen cotejar hechos antes de publicar. |
| heygen-com/hyperframes (instalado) v0.10.4 | Apache-2.0 (según el paquete) | — | GSAP 3.13.0: "Standard no charge license" (https://gsap.com/standard-license), copiado desde npm al preparar el entorno, no versionado. Manrope/Inter OFL. |
| Poly Haven | — | Todo CC0 1.0 | Cada descarga queda en `out/polyhaven_used.json` con fuente y autor. |
| KhronosGroup/glTF-Sample-Assets @e124e8d | por modelo | **CC0**: WaterBottle, Lantern, ToyCar, BoomBox, Avocado, FlightHelmet, Fox (modelo). **CC-BY 4.0 (atribución obligatoria)**: Fox (animación, @tomkranis), CesiumMan y RiggedFigure (Cesium; CesiumMan lleva marca registrada), MaterialsVariantsShoe (Shopify), ChronographWatch, CommercialRefrigerator. **Excluidos**: BrainStem (EULA de Poser), DamagedHelmet (parte CC BY-NC) | `ext/fetch_gltf.sh` rechaza los excluidos. |
| Quaternius Universal Animation Library | — | CC0 (según su página) | No descargada: distribución por itch.io/Patreon. |
| Motion Canvas | — | — | No integrado (ver docs). |
