# Decisiones aprobadas (persisten entre sesiones)

Registro cronológico; añade una línea al aprobar algo nuevo. No contradigas una decisión sin avisar y registrar el cambio.

| Fecha | Decisión |
|---|---|
| 2026-12-01 | **Cloud First**; la PC local solo con ventaja demostrable. Presupuesto incremental $0 MXN. |
| 2026-12-01 | Los MP3 de narración los entrega el usuario. *(Ampliada el 2026-12-03: ver la decisión de narración más abajo.)* |
| 2026-12-01 | Elegir motor/herramienta **por función** del beat; el usuario autoriza elegir entre motores instalados (registrar en `decision_log`). Three.js y cada integración son capacidades adicionales, no estilo obligatorio. |
| 2026-12-01 | Perfiles NEXO SHORT (1080×1920) y NEXO DOCUMENTARY (1920×1080), `profiles.md`. Zona segura Shorts x 60–960 / y 140–1540; masterizar a −14 LUFS ±1. |
| 2026-12-01 | `industrial_test` aprobada como referencia creativa/de capacidad; **no volver a renderizarla** ni hacer más pruebas industriales. |
| 2026-12-01 | Integraciones aprobadas y fijadas por versión (`cloud-x/ext/external.lock`): motion-pack (solo sonido, linter, patrones; su renderizador exige GPU), Idea-to-3D, HyperFrames, Cinematic 3D Video, What If Video Kit, Poly Haven, Khronos glTF. Quaternius UAL pendiente de que el usuario aporte el GLB (no bloquea). Motion Canvas pospuesto. **No instalar más repositorios por ahora.** |
| 2026-12-01 | El remaster de China con fotos 2.5D es un ejemplo negativo permanente. |
| 2026-12-01 | Git: rama `feat/archivo-nexo-cloud-x`; sin force push, sin modificar commits publicados, sin fusionar con `main`/rama base. **Pedir autorización antes de cada push.** |
| 2026-12-01 | Recreaciones realistas: identificarlas con discreción; sin avisos repetidos de «IA» en animaciones conceptuales. Publicación nunca automática. |
| 2026-12-01 | Fase de infraestructura cerrada: la siguiente producción es contenido real para publicar. |
| 2026-12-03 | **Studio 2.0**: integrados Manim CE (Cairo/CPU) y PySceneDetect; HyperFrames fijado en 0.10.4; `nexo_doctor.sh` (prueba real), `nexo_select.py` (selector por beat: propone, no cambia el motor aprobado) y 10 comandos nuevos. FireRed OpenStoryline y Video-Use: solo principios (requieren claves/servicios de pago). Motion Canvas sigue sin integrarse. |
| 2026-12-03 | **Narración = MP3 que entrega el usuario al iniciar cada producción** (generado por él en ElevenLabs Creator). Es la fuente oficial: se analiza (duración, pausas, frases) y manda sobre el montaje; la voz original se preserva sin regenerar, sin procesar (solo ganancia final de masterización) y sin tocar su configuración. **ElevenLabs no está integrado por API y su ausencia no es un error**: no se piden claves, no se consulta cuota, no se gastan créditos de voz automáticamente, y `/nexo-doctor` no lo evalúa. No se harán más pruebas de generación de voz. Sin MP3 todavía → se prepara todo salvo el sincronizado final y se pide el MP3. |
| 2026-12-03 | **Google Flow** (web, Veo): el usuario lo opera con sus propios créditos; Claude prepara el paquete de prompts (`/nexo-flow`) y registra/valida los clips que el usuario devuelve (`nexo_flow.py`). Todo clip de Flow es **recreación generativa**: se etiqueta, lleva SynthID invisible de Google, y no entra al montaje sin que el usuario confirme los derechos de uso comercial según su plan. Claude no gasta créditos de Flow ni intenta automatizar su interfaz. |
