# decision_log
- render_runtime_selection · Motor visual: Three.js propio (WebGL por software) a 720×1280 internos, reescalado a 1080×1920 con capa Canvas2D nativa (texto/HUD a 1080×1920). Considerados: Idea-to-3D (low-poly, no sirve para astrofísica), What If Kit (fenómenos terrestres), Remotion (sin 3D), HyperFrames (solo rótulos). Motivo: calidad por beat y ≈1.2 fotogramas/s en 4 núcleos.
- asset_selection · Material NASA SVS 13792 solo como ventanas rotuladas de 3.5 s y 5.1 s, sin audio (música con derechos de terceros).
- voice_selection · MP3 del usuario; ElevenLabs no configurado.
- music_selection · Síntesis propia + CC0 ANVEAI; sin música de terceros.
- scope · Sin instalar herramientas nuevas (se usó faster-whisper local para transcribir; dependencia ya listada en el proyecto).
