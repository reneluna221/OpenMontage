# Perfiles de producción

Ambos perfiles comparten bibliotecas, herramientas y el estándar de `standard.md`. Se diseñan **nativamente** para su formato: nunca recortes ni estirados del otro.

| | **NEXO SHORT** | **NEXO DOCUMENTARY** |
|---|---|---|
| Lienzo | 1080×1920, 9:16, 30 fps | 1920×1080, 16:9, 30 fps |
| Duración | la fija la narración | la fijan la historia y la narración |
| Apertura | gancho inmediato (acción desde el primer fotograma) | gancho inicial poderoso |
| Ritmo | dinámico; algo nuevo cada 2–4 s | desarrollo cinematográfico; suspenso y curiosidad sostenidos; variedad entre capítulos |
| Texto | rótulos breves; subtítulos selectivos si aportan | sin subtítulos permanentes; rótulos puntuales; **SRT independiente** |
| Márgenes | zona segura Shorts x 60–960, y 140–1540 (multiplataforma: y 269–1248) | márgenes de título seguros (≈5 %) |
| Render | directo o por bloques en paralelo | **por capítulos o segmentos**, concatenados con FFmpeg |
| Entrega | MP4 H.264/AAC faststart + portada + registro de recursos (+ SRT si se pide) | MP4 H.264/AAC faststart + SRT + registro de recursos + miniatura |
| Audio | −14 LUFS ±1, pico ≤ −1 dBFS | igual |
| QC | `python3 cloud-x/qa/nexo_qc.py v.mp4 short` | `python3 cloud-x/qa/nexo_qc.py v.mp4 documentary` |

Mismo nivel creativo en Short y documental (`creative-gate.md` §0): cambian formato y cadencia, no la elaboración.

Notas del documental: planifica la **variedad por capítulo** (técnica, escala y escenario distintos al capítulo anterior), con secuencias explicativas elaboradas para los procesos y las causas; evita mantener el mismo entorno más de ~20 s. Los documentales reutilizan componentes aprobados; no hay que reconstruir cada recurso por capítulo.
Studio 3.0: el SRT se entrega siempre (archivo independiente, también en Shorts); Short = portada externa + composición seleccionable dentro del video; documental largo = tres miniaturas con hipótesis distintas; duración final = MP3 (`studio3.md`).
Tipografía: Manrope (títulos) e Inter (texto) con licencias OFL en `cloud-x/fonts/`.
