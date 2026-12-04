#!/usr/bin/env bash
# Superpone un WebM con alfa sobre un video vertical. uso: bash hf/composite.sh base.mp4 overlay.webm salida.mp4 [inicio_s]
set -euo pipefail
ffmpeg -v error -y -i "$1" -itsoffset "${4:-0}" -c:v libvpx-vp9 -i "$2" -filter_complex "[0:v][1:v]overlay=format=auto:eof_action=pass,format=yuv420p[o]" -map "[o]" -map 0:a? -c:v libx264 -crf 15 -preset medium -c:a copy -movflags +faststart "$3" && echo "→ $3"
