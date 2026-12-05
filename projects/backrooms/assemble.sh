#!/bin/bash
# Montaje final: base (clips Flow) + 8 bloques HyperFrames (webm alfa) + grano analógico + mezcla de audio. Voz sin procesar (solo ganancia de masterización).
set -euo pipefail
cd "$(dirname "$0")/out"
T=(0 15.6 31.0 47.3 58.3 77.9 92.4 112.6); D=(15.6 15.4 16.3 11.0 19.6 14.5 20.2 9.4)
for i in 0 1 2 3 4 5 6 7; do n=$((i+1)); (
 ffmpeg -v error -y -ss ${T[$i]} -t ${D[$i]} -i base.mp4 -c:v libvpx-vp9 -i c$n.webm -filter_complex "[0:v][1:v]overlay=format=auto:eof_action=pass,noise=alls=7:allf=t,vignette=PI/5:mode=forward:eval=init,format=yuv420p[o]" -map "[o]" -r 30 -c:v libx264 -crf 14 -preset fast -an part$n.mp4 ) & 
 if (( (i+1) % 4 == 0 )); then wait; fi
done; wait
printf "file 'part%s.mp4'\n" 1 2 3 4 5 6 7 8 > parts.txt
ffmpeg -v error -y -f concat -safe 0 -i parts.txt -c copy video_noaudio.mp4
echo video ok
