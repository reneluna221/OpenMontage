# Cloud X · qué herramienta usar (integraciones externas verificadas)

Guía de decisión y comandos: `docs/archivo-nexo-cloud-x.md` (sección "Integraciones externas"). Verificación en una pasada: `bash cloud-x/smoke.sh`.

1. Elige la técnica por función en el plano, no por novedad. Three.js (cualquiera de sus variantes) es una capacidad adicional: el 3D por software es lento (≈0,45 fotogramas/s a 1080×1920).
2. Rótulos y tarjetas con transparencia → `cloud-x/hf/` (HyperFrames); acciones 3D dirigidas con personajes → Idea-to-3D; revelaciones/turntable → Cinematic 3D Video; fenómenos → What If Video Kit; maquinaria a medida → `cloud-x/scenes/industrial_test` como referencia.
3. Sonido: busca primero en `audio/mp_sfx.py` (CC0, p. ej. `snd.hw.click_latch` para un encaje) y sincroniza con la acción real. Voz al frente cuando haya narración (MP3 del usuario).
4. Antes de entregar: `bash cloud-x/qa/mp_lint.sh render.mp4 <formato>`; zona segura de Shorts x 60–960 / y 140–1540; −14 LUFS ±0,5.
5. Licencias: `ext/fetch_gltf.sh` rechaza modelos no comerciales; los CC-BY exigen crédito; registra todo en `cloud-x/CREDITS.md` y revisa `out/*_used.json`.
