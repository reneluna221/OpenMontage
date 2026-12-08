# Archivos editables · La tormenta solar

| Qué | Dónde |
|---|---|
| Composición Remotion (7 escenas + portada), TSX | `remotion/src/` (`Root.tsx` ordena las escenas por tiempos de la voz) |
| Plano de ciudad/apagón/cielo → Sol | `build/plate_city.py` |
| Plano Sol + Tierra (cierre y portada) | `build/plate_earth.py` |
| Mezcla y masterización de audio | `build/audio.py`, `build/master.sh` |
| SRT | `build/make_srt.py` (parte de `work/whisper.json`) → `out/LA_TORMENTA_SOLAR_es.srt` |
| Beats, registro de recursos, declaración sintética | `beats.md`, `REGISTRO_RECURSOS.md`, `publish/` |
| Narración original | `audio/narracion.mp3` (SHA-256 en `qa_report.md`) |

Reconstrucción (sin reinstalar nada):
1. Descargar el metraje NASA a `assets/real/` (URLs en `REGISTRO_RECURSOS.md`).
2. `python3 build/plate_city.py` y `python3 build/plate_earth.py video 0 9.8`; copiar los MP4 a `remotion/public/`.
3. `cd remotion && npx remotion render src/index.tsx Short ../work/video_noaudio.mp4 --codec=h264 --crf=15` (necesita `node_modules` de `remotion-composer`; enlazado).
4. `python3 build/audio.py && bash build/master.sh`.
