#!/usr/bin/env bash
# Mezcla final: base 3D (render.mjs) + ventanas NASA + audio masterizado a −14 LUFS → ARCHIVO_NEXO_MAGNETAR_2004_FINAL.mp4
set -euo pipefail
P="$(cd "$(dirname "$0")" && pwd)"; C="$P/../../cloud-x"; O="$C/out"
python3 "$C/audio/magnetar_2004.py" "$P/audio/narracion.mp3" "$O/magnetar_raw.wav"
J=$(ffmpeg -hide_banner -y -i "$O/magnetar_raw.wav" -af loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$J" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -v error -i "$O/magnetar_raw.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 "$O/magnetar_master.wav"
ffmpeg -y -v error -i "$O/magnetar_base.mp4" -i "$P/work/nasa_campo.mp4" -i "$P/work/nasa_naves.mp4" -i "$O/magnetar_master.wav" -filter_complex \
"[1:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st=3.2:d=0.35:alpha=1,setpts=PTS+44.85/TB[a];[2:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st=4.75:d=0.35:alpha=1,setpts=PTS+74.4/TB[b];[0:v][a]overlay=90:170:eof_action=pass[v1];[v1][b]overlay=90:170:eof_action=pass,format=yuv420p[v]" \
-map "[v]" -map 3:a -c:v libx264 -preset slow -crf 17 -r 30 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$P/ARCHIVO_NEXO_MAGNETAR_2004_FINAL.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration -of default=nw=1 "$P/ARCHIVO_NEXO_MAGNETAR_2004_FINAL.mp4"
