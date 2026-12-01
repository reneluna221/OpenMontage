# Control de calidad

Usa primero los validadores existentes; las alertas **orientan** la revisión creativa, no imponen cortes.

1. **Medido (automático, ligero):** `python3 cloud-x/qa/nexo_qc.py video.mp4 short|documentary [--lint]` → formato/resolución/códec/faststart, negros involuntarios, planos congelados, cadencia de cortes, audio (LUFS, pico, silencios), y opcionalmente `mp lint` (zona segura, gancho, sonido). Textos empalmados/márgenes: `validate_text*.mjs` del proyecto (Chromium real). Escenas Idea-to-3D: `cine-qa.mjs`. HyperFrames: `npx hyperframes check`.
2. **Revisado (perceptual):** hojas de contactos cada 5–10 s (`ffmpeg … fps=1/5,scale=…,tile=…`) y mirar los fotogramas del gancho, empalmes, cambios de herramienta y cierre; en Short, a tamaño de celular. Contrastar con las 5 preguntas del espectador (`standard.md`). Recursos repetidos, planos largos sin acción y fotos con zoom como sustituto de acción se juzgan aquí.
3. **No comprobado:** declara siempre lo que no pudiste medir ni ver (p. ej. audio escuchado, sincronía voz–imagen fina, verificación de cifras).

Informe de QC (formato fijo): `Medido:` … · `Revisado:` … · `No comprobado:` … · `Problemas por gravedad:` (con tiempos) · `Decisión:` entregar / corregir X. Sin notas numéricas de gusto.

PySceneDetect/OpenCV: solo si aportan una mejora concreta sobre `nexo_qc.py` (ffmpeg `select scene` ya detecta cortes). No los instales por defecto.
Nuevas técnicas: una prueba corta; técnicas aprobadas: producir y revisar sin cadenas de pilotos.
