# Cloud X · decisiones (prueba industrial)

## render_runtime_selection — escena `industrial_test`
Autorizado por el usuario en el encargo ("te autorizo a elegir el motor instalado que demuestre que puede renderizar esta escena en Cloud"). Disponibles según `video_compose.get_info()`: ffmpeg, remotion, hyperframes (`provider_menu_summary`).

| Opción | Veredicto |
|---|---|
| Three.js directo + Chromium headless (SwiftShader) + FFmpeg | **Elegida.** Necesita geometría 3D con sombras, IK de brazo robótico y cámara que pasa de macro a plano general. Verificado en la sesión: WebGL2 por software, ~0,5 fotogramas/s a 1080×1920. |
| Remotion (`@remotion/three`) | No elegida para esta escena: requiere instalar `@react-three/fiber` y encadenar el render por `--gl=swangle`; no aportaba nada que el render directo no resolviera. Sigue siendo el motor para texto, mapas, fotos y montaje. |
| HyperFrames + Three.js World (`threejs_world`) | No elegida: esa herramienta modela paisajes/monolitos; esta escena es maquinaria interior y su captura WebGL no se verificó. |
| FFmpeg solo | Descartada: no genera 3D. |

Repositorios del catálogo: ninguno incorporado en esta entrega (ver `CREDITS.md`).
Desviaciones del AGENT_GUIDE: no se recorrió el pipeline etapa por etapa (encargo de prueba acotada de una sola escena); la elección de motor quedó autorizada por escrito y se registra aquí.
