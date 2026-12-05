# Control de calidad

Usa primero los validadores existentes; las alertas **orientan** la revisión creativa, no imponen cortes.

1. **Medido (automático, ligero):** `python3 cloud-x/qa/nexo_qc.py video.mp4 short|documentary [--lint]` → formato/resolución/códec/faststart, negros involuntarios, planos congelados, cadencia de cortes, audio (LUFS, pico, silencios), y opcionalmente `mp lint` (zona segura, gancho, sonido). Textos empalmados/márgenes: `validate_text*.mjs` del proyecto (Chromium real). Escenas Idea-to-3D: `cine-qa.mjs`. HyperFrames: `npx hyperframes check`.
2. **Revisado (perceptual):** hojas de contactos cada 5–10 s (`ffmpeg … fps=1/5,scale=…,tile=…`) y mirar los fotogramas del gancho, empalmes, cambios de herramienta y cierre; en Short, a tamaño de celular. Contrastar con las 5 preguntas del espectador (`standard.md`). Recursos repetidos, planos largos sin acción y fotos con zoom como sustituto de acción se juzgan aquí.
3. **No comprobado:** declara siempre lo que no pudiste medir ni ver (p. ej. audio escuchado, sincronía voz–imagen fina, verificación de cifras).

Informe de QC (formato fijo): `Medido:` … · `Revisado:` … · `No comprobado:` … · `Problemas por gravedad:` (con tiempos) · `Decisión:` entregar / corregir X. Sin notas numéricas de gusto.

Studio 3.0: añade la lista de `studio3.md` §8 y `python3 cloud-x/qa/nexo_frames.py <mp4> [--audio mp3]` (comparación espacial de fotogramas consecutivos: fragmentación/franjas, parpadeos, duplicados; continuidad de PTS; duración = MP3; estados OK/ALERTA/ERROR/NO COMPROBADO). Orienta la revisión visual, no la sustituye.

PySceneDetect: integrado en Studio 2.0 (`cloud-x/qa/nexo_scenes.py`, probado: detecta cortes exactos y guarda procedencia). Úsalo para referencias, segmentar metraje y revisar empalmes; `nexo_qc.py` sigue siendo el QC ligero.
Nuevas técnicas: una prueba corta; técnicas aprobadas: producir y revisar sin cadenas de pilotos.
