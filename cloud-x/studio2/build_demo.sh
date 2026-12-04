#!/usr/bin/env bash
# Prueba integrada Archivo Nexo Studio 2.0 (≈14 s, 1920×1080): metraje real + HyperFrames + Manim + diseño sonoro. Sin voz (no hay locución aprobada).
# Requisitos: ffmpeg, node 22 (npx hyperframes@0.10.4), venv de Manim (MANIM=/ruta/manim). Medios fuente: ver media/PROCEDENCIA.md
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p out
MANIM="${MANIM:-manim}"; HF="npx --yes hyperframes@0.10.4"
[ -f out/nexo_38min.mp4 ] || "$MANIM" --renderer cairo --resolution 1920,1080 --fps 30 --format mp4 --media_dir media_manim -o nexo_38min.mp4 --progress_bar none -v ERROR manim/treinta_y_ocho.py TreintaYOcho && cp media_manim/videos/treinta_y_ocho/1080p30/nexo_38min.mp4 out/
[ -f out/nexo_demo_overlay.webm ] || (cd hf && $HF render --format webm -o ../out/nexo_demo_overlay.webm -f 30 -w 3 --quiet)
python3 audio_demo.py media out/demo_mix.wav
GRADE="eq=saturation=.82:contrast=1.06:brightness=-.03,colorbalance=rs=.03:bs=-.04,format=yuv420p,fps=30,setsar=1"
ffmpeg -v error -y -i media/waikiki-2018.mp4 -i media/cafe-movil.mp4 -i out/nexo_38min.mp4 -c:v libvpx-vp9 -i out/nexo_demo_overlay.webm -i out/demo_mix.wav \
 -filter_complex "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,trim=0:4.3333,setpts=PTS-STARTPTS,$GRADE[a];\
[1:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,trim=0:3.1667,setpts=PTS-STARTPTS,$GRADE[b];\
[2:v]fps=30,format=yuv420p,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[base];\
[3:v]format=yuva420p[ov];[base][ov]overlay=format=auto:eof_action=pass,format=yuv420p[v];\
[4:a]loudnorm=I=-15:TP=-1.5:LRA=7,aresample=48000[a]" \
 -map "[v]" -map "[a]" -t 14 -c:v libx264 -crf 16 -preset medium -r 30 -c:a aac -b:a 192k -movflags +faststart out/NEXO_STUDIO2_DEMO_1920x1080.mp4
echo "→ out/NEXO_STUDIO2_DEMO_1920x1080.mp4"
